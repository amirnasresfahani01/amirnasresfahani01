"""Build the five report pages from scripts/report_data.json (standard library only).

    python scripts/build_reports.py          write docs/report-1.html ... report-5.html
    python scripts/build_reports.py --check  fail if the committed pages are out of date
"""
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "scripts/report_data.json").read_text(encoding="utf-8"))
GITHUB = "https://github.com/amirnasresfahani01/"
MINUS = "\u2212"


def num(value, digits=0):
    return f"{value:,.{digits}f}".replace("-", MINUS)


def text(x, y, content, cls="", anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" class="{cls}">{escape(content)}</text>'


def line(x1, y1, x2, y2, cls):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"/>'


def mark(shape, tip):
    return f'<g class="mark">{shape}<title>{escape(tip)}</title></g>'


def responsive(draw, label):
    """Draw once for wide and once for narrow screens so text stays readable."""
    out = []
    for width, cls in ((760, "wide"), (340, "narrow")):
        height, body = draw(width, cls == "narrow")
        out.append(f'<svg class="{cls}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}">{body}</svg>')
    return "".join(out)


def bars(rows, digits=0, unit="", muted=(), maximum=None):
    """Horizontal HTML bars: (name, value) pairs with one number at the end of each."""
    top = maximum or max(v for _, v in rows)
    out = []
    for name, value in rows:
        cls = "bar muted" if name in muted else "bar"
        out.append(f'<div class="row" title="{escape(name)}: {num(value, digits)}{unit}"><span class="name">{escape(name)}</span>'
                   f'<span class="track"><span class="{cls}" style="width:{value / top * 100:.2f}%"></span></span>'
                   f'<span class="value">{num(value, digits)}{unit}</span></div>')
    return f'<div class="bars">{"".join(out)}</div>'


def table(head, rows):
    h = "".join(f'<th scope="col">{escape(c)}</th>' for c in head)
    b = "".join("<tr>" + f'<th scope="row">{escape(str(r[0]))}</th>' + "".join(f"<td>{escape(str(c))}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<details><summary>View the data</summary><div class="scroll"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div></details>'


def figure(title, unit, chart, note, data=""):
    return (f'<section class="card"><h2>{escape(title)}</h2><p class="unit">{escape(unit)}</p>'
            f'{chart}<p class="note">{note}</p>{data}</section>')


def page(number, topic, title, summary, stats, figures, limits, links):
    tiles = "".join(f'<div><dt>{escape(k)}</dt><dd>{escape(v)}</dd></div>' for k, v in stats)
    items = "".join(f"<li>{x}</li>" for x in limits)
    refs = "".join(f'<a href="{GITHUB}{path}">{escape(name)}</a>' for name, path in links)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(topic)} | Amir Nasr Esfahani</title>
<meta name="description" content="{escape(summary)}">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self' 'unsafe-inline'; img-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="stylesheet" href="report.css">
</head>
<body>
<nav aria-label="Reports"><a href="index.html#reports">← All reports</a><a href="report-{number % 5 + 1}.html">Next report →</a></nav>
<main>
<header><p class="topic">{escape(topic)}</p><h1>{escape(title)}</h1><p>{escape(summary)}</p></header>
<dl class="stats">{tiles}</dl>
{chr(10).join(figures)}
<section class="limits"><h2>What this does not show</h2><ul>{items}</ul></section>
</main>
<footer>{refs}</footer>
</body>
</html>
'''


# ---------------------------------------------------------------- 1 retail
def retail():
    d = DATA["retail"]
    names = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    months = [(names[int(m[5:]) - 1], m[:4], v) for m, v in d["monthly"]]

    def draw(w, narrow):
        left, bottom, top, h = 44, 232, 26, 270
        slot = (w - left - 4) / len(months)
        width = min(24, slot - (4 if narrow else 14))
        y = lambda v: bottom - v / 1.2e6 * (bottom - top)
        out = [line(left, y(t), w, y(t), "grid") + text(left - 8, y(t) + 4, f"{t / 1e6:.1f}M" if t else "0", "tick", "end")
               for t in (0, 400_000, 800_000, 1_200_000)]
        for i, (name, year, v) in enumerate(months):
            x = left + slot * (i + .5)
            partial = i == len(months) - 1
            r = 4
            path = (f'<path d="M{x - width / 2:.1f} {bottom}V{y(v) + r:.1f}q0 {-r} {r} {-r}h{width - 2 * r:.1f}q{r} 0 {r} {r}V{bottom}z" '
                    f'class="{"fill-muted" if partial else "fill-1"}"/>')
            out.append(mark(path, f"{name} {year}: GBP {num(v)}" + (" (partial month)" if partial else "")))
            out.append(text(x, bottom + 18, name[0] if narrow else name, "tick", "middle"))
            if i in (0, 1):
                out.append(text(x, bottom + 34, ("’" + year[2:]) if narrow else year, "tick", "middle"))
            if name == "Nov":
                out.append(text(x, y(v) - 8, "1.16M", "label", "middle"))
        return h, "".join(out)

    r = d["rows"]
    excluded = [("Missing customer ID", r["missing_customer"]), ("Not a sale", r["non_sale"]), ("Duplicate", r["duplicate"])]
    segments = sorted(d["segments"].items(), key=lambda x: -x[1])
    return page(
        1, "Retail transactions", "Sales climbed through autumn and peaked in November",
        "One year of online retail sales, from raw invoice lines to customer segments.",
        [("Invoice lines checked", num(r["input_rows"])), ("Lines accepted", f'{r["accepted"] / r["input_rows"]:.1%}'),
         ("Customers", num(d["customers"])), ("Bought more than once", f'{d["repeat_customers"] / d["customers"]:.1%}')],
        [figure("Monthly sales rose 80% between August and November", "Accepted sales, GBP, December 2010 to December 2011",
                responsive(draw, "Monthly accepted sales. The peak is November 2011 at GBP 1.16 million."),
                "Sales rose from GBP 644,051 in August to GBP 1,156,206 in November, an increase of 80%. "
                "December 2011 is shown in grey because the data stop early in the month.",
                table(["Month", "Sales (GBP)"], [(f"{n} {y}", num(v)) for n, y, v in months])),
         figure("Most excluded lines had no customer ID", "Excluded invoice lines",
                bars(excluded),
                "Missing IDs explain 90.5% of the 149,217 excluded lines. The segments below therefore describe identifiable customers only."),
         figure("One customer in five is a Champion", "Customers in each RFM segment",
                bars(segments),
                "RFM groups customers by how recently, how often and how much they buy. Champions score at least 4 on all three; "
                "there are 911 of them among 4,338 customers.")],
        ["Accepted sales leave out returns and are not profit.",
         "The segments describe past purchases. They do not predict who will leave.",
         "One retailer and one year cannot show whether the autumn rise repeats."],
        [("Full report", "ecommerce-customer-analytics/blob/main/advanced_sql/phase8/FINAL_REPORT.md"),
         ("Code", "ecommerce-customer-analytics")])


# ---------------------------------------------------------------- 2 housing
def housing():
    d = DATA["housing"]
    top = 800_000

    def draw(w, narrow):
        left, upper, size = 48, 24, min(w - 72, 470)
        base = upper + size
        x0 = left if narrow else (w - size) / 2
        px = lambda v: x0 + v / top * size
        py = lambda v: base - v / top * size
        out = []
        for t in range(0, top + 1, 200_000):
            label = f"{t // 1000}K" if t else "0"
            out += [line(x0, py(t), x0 + size, py(t), "grid"), text(x0 - 8, py(t) + 4, label, "tick", "end"),
                    text(px(t), base + 18, label, "tick", "middle")]
        out.append(line(px(0), py(0), px(top), py(top), "reference"))
        out.append(text(px(top * .66), py(top * .69), "Exact prediction", "tick", "end"))
        for actual, predicted in d["points"]:
            out.append(mark(f'<circle cx="{px(actual):.1f}" cy="{py(max(predicted, 0)):.1f}" r="{3 if narrow else 4}" class="dot"/>',
                            f"Sold for {num(actual)}, predicted {num(predicted)}"))
        out += [text(x0 + size / 2, base + 38, "Actual sale price", "axis", "middle"),
                text(x0, upper - 8, "Predicted price", "axis")]
        return base + 48, "".join(out)

    quarters = [(f'{q["low"] / 1000:.0f}K–{q["high"] / 1000:.0f}K', q["mae"]) for q in d["quarters"]]
    q = d["quarters"]
    return page(
        2, "Ames house prices", "Six features cut the average price error by 63%",
        "A simple Ridge model, compared with a median guess and with boosted trees on the same 292 test homes.",
        [("Median guess, average error", num(d["mae"]["Median baseline"])), ("Ridge, average error", num(d["mae"]["Ridge"])),
         ("Best tree model, average error", num(d["mae"]["XGBoost"])), ("Test homes", "292")],
        [figure("Every model beats the median guess by a wide margin", "Mean absolute error on the test homes, in sale-price units (lower is better)",
                bars(list(d["mae"].items()), muted=("Median baseline",)),
                "Boosted trees improve on Ridge by about 4,500. The gap between XGBoost and CatBoost is only 51, too small to rank them."),
         figure("Ridge follows most prices but falls short on expensive homes", "Each dot is one test home",
                responsive(draw, "Predicted against actual sale price for 292 homes. Predictions fall below the exact line for the most expensive homes."),
                f"Dots below the dashed line were priced too low. In the most expensive quarter of homes the model predicts "
                f"{num(abs(q[3]['mean_error']))} too little on average."),
         figure("Errors are largest for the most expensive quarter", "Ridge mean absolute error, by actual sale price",
                bars(quarters), "Each group holds 71 to 75 test homes. A single average error hides this difference.",
                table(["Sale price", "Homes", "Average error", "Predicted minus actual"],
                      [(n, x["homes"], num(x["mae"]), num(x["mean_error"])) for (n, _), x in zip(quarters, q)])),
         figure("Living area and overall quality matter most to the tree model", "CatBoost mean absolute SHAP value, in sale-price units",
                bars(list(d["shap"].items())),
                "SHAP splits each prediction into the contribution of each feature. It explains what the model uses, not what causes prices.")],
        ["The homes come from one city, so the errors do not carry over to other markets.",
         "All models were compared on one fixed test split. A different split would change the numbers.",
         "Only six features were used. More detail about each home could reduce the error further."],
        [("Full report", "house-price-prediction/blob/main/docs/verified-baseline-evaluation.md"), ("Code", "house-price-prediction")])


# ---------------------------------------------------------------- 3 search
def search():
    d = DATA["search"]

    def draw(w, narrow):
        left, right = (92, 16) if narrow else (90, 30)
        px = lambda v: left + v / 500 * (w - left - right)
        out = [line(px(t), 14, px(t), 134, "grid") + text(px(t), 154, str(t), "tick", "middle") for t in range(0, 501, 100)]
        for i, (name, runs) in enumerate(d["runs_ms"].items()):
            y = 48 + i * 58
            out.append(text(left - 12, y + 5, name, "label", "end"))
            out.append(line(px(min(runs)), y, px(max(runs)), y, "stem"))
            for k, v in enumerate(runs, 1):
                out.append(mark(f'<circle cx="{px(v):.1f}" cy="{y}" r="6" class="dot"/>', f"{name}, run {k}: {v} ms"))
            out.append(text(px(sorted(runs)[1]), y - 14, f'{d["median_ms"][name]:.0f} ms', "label", "middle"))
        out.append(text(px(250), 176, "Milliseconds", "axis", "middle"))
        return 186, "".join(out)

    return page(
        3, "Local file search", "Every expected file was found in under half a second",
        "A search across 1,000 generated HTML files, timed three times on each of two test machines.",
        [("Expected files found", "100 of 100"), ("Files searched", num(d["files"])),
         ("Ubuntu, median time", f'{d["median_ms"]["Ubuntu"]:.0f} ms'), ("Windows, median time", f'{d["median_ms"]["Windows"]:.0f} ms')],
        [figure("Timings were consistent within each machine", "Time to search 1,000 files; each dot is one run, labels show the median",
                responsive(draw, "Search time for three runs on each machine. Ubuntu median 127 milliseconds, Windows median 406 milliseconds."),
                "The three runs differ by about 5 ms on the Ubuntu machine and 17 ms on the Windows machine.",
                table(["Machine", "Run 1 (ms)", "Run 2 (ms)", "Run 3 (ms)", "Files per second"],
                      [(n, *r, num(d["files_per_second"][n])) for n, r in d["runs_ms"].items()]))],
        ["The two machines differ in hardware and software versions, so this is not a comparison of operating systems.",
         "The files were generated for the test. Real folders vary more in size and content.",
         "The timings cover literal search only, not the BM25-ranked mode."],
        [("Full report", "local-file-indexing-and-search-engine/blob/main/docs/measured-benchmark.md"),
         ("Code", "local-file-indexing-and-search-engine")])


# ---------------------------------------------------------------- 4 wrist activity
def wrist():
    d = DATA["wrist"]
    low, mid, high = d["difference"]

    def interval(w, narrow):
        left, right = (14, 14) if narrow else (40, 40)
        px = lambda v: left + (v + 100) / 120 * (w - left - right)
        out = [line(px(t), 40, px(t), 118, "grid") + text(px(t), 138, num(t), "tick", "middle")
               for t in ((-80, -40, 0) if narrow else (-100, -80, -60, -40, -20, 0, 20))]
        out += [line(px(0), 30, px(0), 118, "reference"), text(px(0), 20, "No difference", "tick", "middle"),
                line(px(low), 84, px(high), 84, "range"),
                mark(f'<circle cx="{px(mid):.1f}" cy="84" r="8" class="dot"/>', f"Difference {num(mid, 2)}, 95% interval {num(low, 2)} to {num(high, 2)}"),
                text(px(mid), 64, num(mid, 1), "label big", "middle"),
                text(px(low), 108, num(low, 1), "label", "middle"), text(px(high) - 4, 108, num(high, 1), "label", "end"),
                text(w / 2, 160, "Depression minus control, counts per minute", "axis", "middle")]
        return 170, "".join(out)

    def spread(w, narrow):
        left, right = (106, 14) if narrow else (150, 40)
        px = lambda v: left + v / 320 * (w - left - right)
        out = [line(px(t), 14, px(t), 134, "grid") + text(px(t), 154, str(t), "tick", "middle") for t in (0, 100, 200, 300)]
        for i, (name, g) in enumerate(d["groups"].items()):
            y, cls = 50 + i * 56, ("dot-muted", "dot")[i]
            out += [text(left - 12, y + 1, name, "label", "end"), text(left - 12, y + 17, f'n = {g["n"]}', "tick", "end"),
                    line(px(g["mean"] - g["sd"]), y, px(g["mean"] + g["sd"]), y, "range" if i else "range-muted"),
                    mark(f'<circle cx="{px(g["mean"]):.1f}" cy="{y}" r="8" class="{cls}"/>',
                         f'{name}: mean {g["mean"]}, standard deviation {g["sd"]}'),
                    text(px(g["mean"]), y - 16, f'{g["mean"]:.0f}', "label", "middle")]
        out.append(text(left + (w - left - right) / 2, 176, "Activity counts per minute", "axis", "middle"))
        return 186, "".join(out)

    def missing(w, narrow):
        left, right, top, base = 44, 24, 24, 196
        px = lambda v: left + v / 100 * (w - left - right)
        py = lambda v: base - (v - .45) / .2 * (base - top)
        pts = d["synthetic_missingness_auc"]
        out = [line(left, py(t), w - right, py(t), "grid") + text(left - 8, py(t) + 4, f"{t:.2f}", "tick", "end") for t in (.45, .55, .60, .65)]
        out += [text(left - 8, py(.5) + 4, "0.50", "tick", "end"), line(left, py(.5), w - right, py(.5), "reference"),
                text(left + 6, py(.5) + 18, "Random guessing, 0.50", "tick")]
        out += [text(px(t), base + 18, f"{t}%", "tick", "middle") for t in (0, 25, 50, 75, 100)]
        out.append('<polyline points="' + " ".join(f"{px(a):.1f},{py(b):.1f}" for a, b in pts) + '" class="trend"/>')
        out += [mark(f'<circle cx="{px(a):.1f}" cy="{py(b):.1f}" r="5" class="dot"/>', f"{a}% missing: ROC AUC {b:.3f}") for a, b in pts]
        out += [text(px(0) + 6, py(pts[0][1]) - 12, "0.61", "label"),
                text((left + w - right) / 2, base + 40, "Share of input values removed", "axis", "middle")]
        return base + 50, "".join(out)

    return page(
        4, "Wrist activity and depression", "People with depression moved less on average, but the groups overlap",
        "An exploratory comparison of minute-level wrist activity in 55 people from the public Depresjon dataset.",
        [("Participants", "55"), ("Minutes analysed", num(d["minutes"])),
         ("Difference, counts per minute", num(mid, 1)), ("Effect size (Hedges’ g)", num(d["hedges_g"], 3))],
        [figure("The average gap could be large or close to zero",
                "Difference in mean activity, with 95% bootstrap interval",
                responsive(interval, "Difference in mean activity of minus 44.5 counts per minute, with a 95 percent interval from minus 85.0 to minus 2.1."),
                "The interval runs from 85.0 counts lower to only 2.1 lower. Participants, not minutes, were resampled 10,000 times.",
                table(["Measure", "Value"], [("Difference", num(mid, 2)), ("Interval, lower", num(low, 2)), ("Interval, upper", num(high, 2))])),
         figure("People vary more within each group than the groups differ", "Group mean, with a line covering one standard deviation either side",
                responsive(spread, "Control mean 211, standard deviation 89. Depression mean 166, standard deviation 71. The ranges overlap."),
                "The 44.5-count gap is smaller than the spread between people in either group. Average activity alone would not identify who has depression.",
                table(["Group", "Participants", "Mean", "Standard deviation"],
                      [(n, g["n"], g["mean"], g["sd"]) for n, g in d["groups"].items()])),
         figure("Software test: performance falls as data go missing", "Synthetic data only, 80 generated participants; ROC AUC",
                responsive(missing, "On synthetic data, ROC AUC falls from 0.61 with no missing values to 0.50 when all are missing."),
                "This checks that the code behaves sensibly when inputs degrade. It says nothing about people. "
                f'<a href="{GITHUB}mental-health-activity-analysis/blob/main/docs/verified-model-robustness.md">Read the method</a>.',
                table(["Missing", "ROC AUC"], [(f"{a}%", f"{b:.3f}") for a, b in d["synthetic_missingness_auc"]]))],
        ["The comparison is not adjusted for age, sex, medication or other differences between the groups.",
         "It cannot show that depression causes lower activity, and it is not a diagnostic test.",
         "The depression group combines unipolar and bipolar participants.",
         "The sample is small and comes from one dataset."],
        [("Full report", "mental-health-activity-analysis/blob/main/docs/depresjon-aggregate-report.md"),
         ("Code", "mental-health-activity-analysis")])


# ---------------------------------------------------------------- 5 titanic
def titanic():
    d = DATA["titanic"]
    (tn, fp), (fn, tp) = d["confusion"]

    def draw(w, narrow):
        size = min(w - 72, 420)
        x0, top = (48 if narrow else (w - size) / 2), 20
        base = top + size
        px, py = (lambda v: x0 + v * size), (lambda v: base - v * size)
        out = []
        for t in (0, .25, .5, .75, 1):
            out += [line(x0, py(t), x0 + size, py(t), "grid"), text(x0 - 8, py(t) + 4, f"{t:.0%}", "tick", "end"),
                    text(px(t), base + 18, f"{t:.0%}", "tick", "middle")]
        out += [line(px(0), py(0), px(1), py(1), "reference"), text(px(.62), py(.54), "Random guessing", "tick")]
        out.append('<polyline points="' + " ".join(f"{px(a):.1f},{py(b):.1f}" for a, b in d["roc"]) + '" class="trend"/>')
        fx, ty = fp / (tn + fp), tp / (tp + fn)
        out += [mark(f'<circle cx="{px(fx):.1f}" cy="{py(ty):.1f}" r="7" class="dot-2"/>',
                     f"At the 0.5 threshold: {ty:.1%} of survivors found, {fx:.1%} false alarms"),
                text(px(fx) + 14, py(ty) + 16, "0.5 threshold", "label"),
                text(x0, top - 6, "Survivors found", "axis"),
                text(x0 + size / 2, base + 38, "False alarms among non-survivors", "axis", "middle")]
        return base + 48, "".join(out)

    def split(name, good, bad, good_name, bad_name):
        n = good + bad
        return (f'<div class="split"><p>{escape(name)} <span>({n})</span></p><div class="parts">'
                f'<span class="part one" style="flex:{good}" title="{good_name}: {good} ({good / n:.1%})">{good}</span>'
                f'<span class="part two" style="flex:{bad}" title="{bad_name}: {bad} ({bad / n:.1%})">{bad}</span></div></div>')

    outcomes = ('<p class="legend"><span><i class="key"></i>Predicted correctly</span><span><i class="key two"></i>Predicted wrongly</span></p>'
                + split("Survived", tp, fn, "Found", "Missed")
                + split("Did not survive", tn, fp, "Correct", "False alarm"))
    return page(
        5, "Titanic survival", "The model ranks passengers well but misses one survivor in three",
        "Logistic regression on seven passenger features, tested on 179 passengers it had not seen.",
        [("Accuracy", f"{(tn + tp) / (tn + fp + fn + tp):.1%}"), ("Always guessing “did not survive”", f"{(tn + fp) / (tn + fp + fn + tp):.1%}"),
         ("ROC AUC", f'{d["roc_auc"]:.2f}'), ("F1 for survivors", f'{d["f1"]:.2f}')],
        [figure("Most mistakes are survivors the model missed", "Test passengers, by actual outcome", outcomes,
                "The model missed 23 of 69 survivors and raised 12 false alarms among 110 passengers who died. Accuracy alone hides this imbalance.",
                table(["Actual outcome", "Correct", "Wrong"], [("Survived", tp, fn), ("Did not survive", tn, fp)])),
         figure("A lower threshold would find more survivors, at a cost", "ROC curve for the 179 test passengers",
                responsive(draw, "ROC curve with an area of 0.84. At the 0.5 threshold the model finds 67 percent of survivors with 11 percent false alarms."),
                "Each point on the curve is a possible decision threshold. Moving right finds more survivors but adds false alarms. "
                "The area under the curve is 0.84, where 0.50 is random guessing.")],
        ["One historical dataset and one fixed split do not show how the model would perform elsewhere.",
         "The threshold should be chosen on training data, not from this test curve.",
         "The model finds associations, not reasons why people survived."],
        [("Full report", "titanic-ml-project/blob/main/docs/verified-baseline-evaluation.md"), ("Code", "titanic-ml-project")])


def main():
    stale = []
    for number, build in enumerate((retail, housing, search, wrist, titanic), 1):
        path, content = ROOT / f"docs/report-{number}.html", build()
        if "--check" in sys.argv:
            if path.read_text(encoding="utf-8") != content:
                stale.append(path.name)
        else:
            path.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        raise SystemExit("Out of date, run scripts/build_reports.py: " + ", ".join(stale))


if __name__ == "__main__":
    main()
