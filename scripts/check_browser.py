"""Render public portfolio in a selected Playwright browser; verify responsive layout and capture evidence."""
import json
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser()
parser.add_argument("--browser", choices=("chromium", "firefox", "webkit"), default="chromium")
engine = parser.parse_args().browser
OUT = Path("browser-evidence") / engine
OUT.mkdir(parents=True, exist_ok=True)
URL = "http://127.0.0.1:8000/"
results = []
with sync_playwright() as p:
    browser = getattr(p, engine).launch()
    print(engine, browser.version)
    for width, height in [(320, 800), (390, 844), (768, 1024), (1440, 1000)]:
        for theme in ("light", "dark"):
            page = browser.new_page(viewport={"width": width, "height": height},
                                    color_scheme=theme, reduced_motion="reduce")
            errors = []
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            page.goto(URL, wait_until="load")
            page.locator("footer").scroll_into_view_if_needed()
            page.evaluate("window.scrollTo(0, 0)")
            page.locator("img").evaluate_all(
                "(imgs) => Promise.all(imgs.map(i => {i.loading='eager'; return i.decode()}))")
            assert page.locator("h1").count() == 1
            assert page.locator("article").count() == 5
            assert page.locator(".library-card").count() == 4
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, theme)
            assert page.locator("img").evaluate_all("(imgs) => imgs.every(i => i.complete && i.naturalWidth > 0)")
            contrast = page.evaluate("""() => {
                const rgb = value => value.match(/[\\d.]+/g).slice(0,3).map(Number);
                const lum = c => rgb(c).map(x => x/255).map(x => x <= .04045 ? x/12.92 : ((x+.055)/1.055)**2.4)
                    .reduce((sum,x,i) => sum + x*[.2126,.7152,.0722][i],0);
                const background = el => {
                    for (let node=el; node; node=node.parentElement) {
                        const c=getComputedStyle(node).backgroundColor;
                        if (c !== 'rgba(0, 0, 0, 0)' && c !== 'transparent') return c;
                    }
                    throw Error('No opaque background');
                };
                const nodes=[...document.querySelectorAll('h1,h2,h3,p,a')].filter(el=>el.textContent.trim());
                return nodes.map(el => {
                    const a=lum(getComputedStyle(el).color), b=lum(background(el));
                    return {tag:el.tagName,ratio:(Math.max(a,b)+.05)/(Math.min(a,b)+.05)};
                });
            }""")
            assert contrast and min(x["ratio"] for x in contrast) >= 4.5, (width, theme, contrast)
            page.keyboard.press("Tab")
            assert page.evaluate("document.activeElement.classList.contains('skip')")
            page.keyboard.press("Enter")
            assert page.evaluate("location.hash") == "#main"
            assert not errors, errors
            page.screenshot(path=str(OUT / f"{width}-{theme}.png"), full_page=True)
            result = {"browser": engine, "browser_version": browser.version, "width": width, "height": height, "theme": theme,
                      "images_loaded": 5, "no_horizontal_overflow": True,
                      "skip_link": True, "page_errors": errors,
                      "text_contrast_elements": len(contrast),
                      "minimum_text_contrast": round(min(x["ratio"] for x in contrast), 3)}
            results.append(result)
            print(json.dumps(result))
            page.close()
            for number in range(1, 6):
                report = browser.new_page(viewport={"width": width, "height": height}, color_scheme=theme)
                report.goto(f"{URL}report-{number}.html", wait_until="load")
                assert report.evaluate("document.documentElement.scrollWidth <= innerWidth"), (number, width, theme)
                clipped = report.evaluate("""() => [...document.querySelectorAll('svg')]
                    .filter(svg => svg.getBoundingClientRect().width)
                    .flatMap(svg => [...svg.querySelectorAll('text')].filter(t => {
                        const a = t.getBoundingClientRect(), b = svg.getBoundingClientRect();
                        return a.left < b.left - 1 || a.right > b.right + 1 || a.top < b.top - 1 || a.bottom > b.bottom + 1;
                    }).map(t => t.textContent))""")
                assert not clipped, (number, width, theme, clipped)
                report.screenshot(path=str(OUT / f"report-{number}-{width}-{theme}.png"), full_page=True)
                report.close()
    browser.close()
(OUT / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
