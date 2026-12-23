"""Offline structural checks for the public static portfolio."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import sys
import subprocess
import unittest
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OWNER = "amirnasresfahani01"
LINKEDIN_PROFILE = "https://www.linkedin.com/in/amirnasresfahani/"
PROJECTS = {
    "mental-health-activity-analysis",
    "ecommerce-customer-analytics",
    "house-price-prediction",
    "titanic-ml-project",
    "local-file-indexing-and-search-engine",
}


class PortfolioParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.elements = []
        self.ids = []
        self.urls = []
        self.images = []

    def handle_starttag(self, tag, attrs):
        self.elements.append(tag)
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        for attr in ("href", "src"):
            if attr in a:
                self.urls.append(a[attr])
        if tag == "img":
            self.images.append(a)
        if any(k.startswith("on") for k in a):
            raise ValueError("Inline event handlers are not allowed")


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        self.page = PortfolioParser()
        self.page.feed(self.html)
        self.page.close()

    def test_structure(self):
        for tag in ("html", "head", "title", "main", "h1", "nav", "footer"):
            self.assertEqual(self.page.elements.count(tag), 1, tag)
        self.assertEqual(self.page.elements.count("article"), 5)
        self.assertEqual(len(self.page.ids), len(set(self.page.ids)))
        self.assertIn('name="viewport"', self.html)
        self.assertIn('lang="en"', self.html)

    def test_local_links_and_allowed_hosts(self):
        for url in self.page.urls:
            with self.subTest(url=url):
                p = urlsplit(url)
                if url.startswith("#"):
                    self.assertIn(p.fragment, self.page.ids)
                elif p.scheme:
                    self.assertEqual(p.scheme, "https")
                    if p.netloc == f"{OWNER}.github.io":
                        self.assertEqual(url, f"https://{OWNER}.github.io/{OWNER}/")
                    elif p.netloc == "www.linkedin.com":
                        self.assertEqual(url, LINKEDIN_PROFILE)
                    else:
                        self.assertIn(p.netloc, ("github.com", "raw.githubusercontent.com"))
                        self.assertEqual(p.path.split("/")[1], OWNER)
                else:
                    self.assertFalse(p.netloc)
                    target = (ROOT / "docs" / p.path).resolve()
                    self.assertTrue(target.is_relative_to(ROOT / "docs"))
                    self.assertTrue(target.is_file())

    def test_professional_profile_link(self):
        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f'<a href="{LINKEDIN_PROFILE}"><img src="assets/linkedin-link.svg"', profile)
        row = profile.split("</p>", 1)[0]
        self.assertTrue(row.startswith("[![Amir Nasr Esfahani"))
        for label, url in [
            ("Portfolio", f"https://{OWNER}.github.io/{OWNER}/"),
            ("LinkedIn", LINKEDIN_PROFILE),
            ("Resume", "docs/Amir-Nasr-Esfahani-CV.pdf"),
        ]:
            image = f"assets/{label.lower()}-link.svg"
            self.assertIn(f'<a href="{url}"><img src="{image}" width="144" alt="{label}"></a>', row)
            self.assertEqual(ET.parse(ROOT / image).getroot().get("viewBox"), "0 0 144 38")
        self.assertTrue((ROOT / "docs/Amir-Nasr-Esfahani-CV.pdf").read_bytes().startswith(b"%PDF-"))
        self.assertIn(LINKEDIN_PROFILE, self.page.urls)
        self.assertFalse(any(i.get("src") == LINKEDIN_PROFILE for i in self.page.images))

    def test_live_report_navigation(self):
        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"https://{OWNER}.github.io/{OWNER}/", profile)
        for number in range(1, 6):
            name = f"report-{number}.html"
            self.assertIn(name, self.page.urls)
            report = (ROOT / "docs" / name).read_text(encoding="utf-8")
            self.assertIn('href="index.html#reports"', report)
            self.assertIn(f'href="report-{number % 5 + 1}.html"', report)

    def test_reports_match_their_data(self):
        result = subprocess.run([sys.executable, "-B", "scripts/build_reports.py", "--check"],
                                cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        for number in range(1, 6):
            report = (ROOT / f"docs/report-{number}.html").read_text(encoding="utf-8")
            self.assertEqual(report.count("<h1>"), 1)
            self.assertNotIn("<script", report)
            self.assertIn("default-src 'none'", report)
            self.assertEqual(report.count("<svg"), report.count('role="img" aria-label='))

    def test_project_evidence_and_images(self):
        self.assertEqual(len(self.page.images), 5)
        for img in self.page.images:
            self.assertTrue(img.get("alt", "").strip())
        for project in PROJECTS:
            base = f"https://github.com/{OWNER}/{project}"
            self.assertIn(base, self.page.urls)
            self.assertIn(base + "/actions", self.page.urls)
            self.assertTrue(any(u.startswith(base + "/blob/main/docs/") for u in self.page.urls))
            self.assertTrue(any(i["src"].startswith(f"https://raw.githubusercontent.com/{OWNER}/{project}/main/") for i in self.page.images))

    def test_public_content_guard(self):
        for tag in ("script", "iframe", "form", "object", "embed"):
            self.assertNotIn(tag, self.page.elements)
        for path in ("README.md", "docs/index.html", "assets/portfolio-banner.svg"):
            content = (ROOT / path).read_text(encoding="utf-8").casefold()
            for term in ("university", "student", "academic background", "education history"):
                self.assertNotIn(term, content, path)

    def test_metadata_and_resource_policy(self):
        for marker in ('name="description"', 'name="referrer" content="no-referrer"',
                       'property="og:title"', 'property="og:description"',
                       'href="favicon.svg"'):
            self.assertIn(marker, self.html)
        self.assertIn('http-equiv="Content-Security-Policy"', self.html)
        self.assertIn("script-src 'none'", self.html)
        self.assertIn("object-src 'none'", self.html)

    def test_profile_and_website_reference_same_reports(self):
        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        reports = {u for u in self.page.urls if "/blob/main/docs/" in u}
        self.assertEqual(len(reports), 5)
        for report in reports:
            self.assertIn(report, profile)
        self.assertIn("assets/portfolio-banner.svg", profile)

    def test_profile_graphics(self):
        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        for name in ("portfolio-banner.svg", "evidence-overview.svg",
                     "technical-toolkit.svg", "project-architecture.svg", "engineering-activity.svg"):
            path = ROOT / "assets" / name
            self.assertIn("assets/" + name, profile)
            svg = ET.parse(path).getroot()
            self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg")
            self.assertIn("viewBox", svg.attrib)
            self.assertIsNotNone(svg.find("{http://www.w3.org/2000/svg}title"))
            for node in svg.iter():
                self.assertNotIn(node.tag.split("}")[-1], ("script", "foreignObject"))
                self.assertFalse(any(k.startswith("on") for k in node.attrib))

    def test_project_cover_collection(self):
        gallery = (ROOT / "COVERS.md").read_text(encoding="utf-8")
        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("COVERS.md", profile)
        covers = sorted((ROOT / "assets/covers").glob("*.svg"))
        self.assertEqual(len(covers), 5)
        for path in covers:
            self.assertIn("assets/covers/" + path.name, gallery)
            svg = ET.parse(path).getroot()
            self.assertEqual(svg.attrib["viewBox"], "0 0 1280 640")
            self.assertIsNotNone(svg.find("{http://www.w3.org/2000/svg}title"))
            for node in svg.iter():
                self.assertNotIn(node.tag.split("}")[-1], ("script", "foreignObject"))
                self.assertFalse(any(k.startswith("on") for k in node.attrib))

    def test_gallery_local_targets(self):
        for name in ("README.md", "VISUALS.md", "COVERS.md", "EVIDENCE.md", "ACTIVITY.md"):
            page = ROOT / name
            content = page.read_text(encoding="utf-8")
            anchors = set()
            for heading in re.findall(r"^#{1,6} (.+)$", content, re.M):
                anchors.add(re.sub(r"[^\\w -]", "", heading.lower()).replace(" ", "-"))
            for target in re.findall(r"\\]\\(([^)]+)\\)", content):
                with self.subTest(page=name, target=target):
                    if target.startswith("#"):
                        self.assertIn(target[1:], anchors)
                    elif not urlsplit(target).scheme:
                        resolved = (page.parent / urlsplit(target).path).resolve()
                        self.assertTrue(resolved.is_relative_to(ROOT))
                        self.assertTrue(resolved.is_file())
            self.assertEqual(content.count("<details>"), content.count("</details>"))

    def test_website_evidence_library(self):
        self.assertIn("evidence", self.page.ids)
        self.assertIn("#evidence", self.page.urls)
        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        for name in ("VISUALS.md", "COVERS.md", "ACTIVITY.md", "EVIDENCE.md"):
            self.assertTrue((ROOT / name).is_file())
            self.assertIn(name, profile)
            self.assertIn(f"https://github.com/{OWNER}/{OWNER}/blob/main/{name}", self.page.urls)


if __name__ == "__main__":
    unittest.main()
