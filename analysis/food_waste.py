"""Food waste: total tonnes against kilograms per person.

Run:    python analysis/food_waste.py
        python analysis/food_waste.py --full path/to/food-waste-2019.csv
Reads:  data/nine-countries.csv (and, with --full, the table for every country)
Writes: outputs/*.csv, outputs/summary.md and outputs/chart.html, then runs the tests.

Standard library only. Figures are UNEP estimates for 2019.
"""
import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"
SECTORS = ["Household", "Out of home", "Retail"]
FOCUS = "India"


def load(path):
    """country -> sector -> (tonnes, kg per person); only countries with all three sectors."""
    table = defaultdict(dict)
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            table[row["country"]][row["sector"]] = (float(row["tonnes"]), float(row["kg_per_person"]))
    return {c: s for c, s in table.items() if all(name in s for name in SECTORS)}


def totals(table):
    tonnes = {c: sum(s[name][0] for name in SECTORS) for c, s in table.items()}
    per_person = {c: sum(s[name][1] for name in SECTORS) for c, s in table.items()}
    return tonnes, per_person


def ranks(values):
    order = sorted(values, key=values.get, reverse=True)
    return {country: place for place, country in enumerate(order, start=1)}


def write_csv(name, header, rows):
    OUT.mkdir(exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def bars(title, values, unit, digits):
    top = max(values.values())
    rows = []
    for country in sorted(values, key=values.get, reverse=True):
        cls = "row on" if country == FOCUS else "row"
        rows.append(
            '<div class="%s"><span>%s</span><i style="width:%.1f%%"></i><b>%s %s</b></div>'
            % (cls, country, 100 * values[country] / top, format(values[country], ",.%df" % digits), unit)
        )
    return "<section><h2>%s</h2>%s</section>" % (title, "".join(rows))


def chart(tonnes, per_person):
    million = {c: v / 1e6 for c, v in tonnes.items()}
    html = """<!doctype html><html lang="en"><meta charset="utf-8">
<title>Food waste: total against per person</title>
<style>
body{margin:0;padding:28px;background:#fbf8f1;color:#102f27;font:16px/1.45 system-ui,sans-serif}
h1{margin:0 0 4px;font-size:26px} p{margin:0 0 22px;max-width:760px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:22px}
section{background:#fff;border:1px solid #e2dccb;border-radius:12px;padding:18px 20px}
h2{margin:0 0 12px;font-size:18px}
.row{display:grid;grid-template-columns:120px 1fr 110px;gap:10px;align-items:center;margin:7px 0;font-size:14px}
.row i{height:14px;border-radius:3px;background:#b9c8bc}
.row b{font-weight:600;text-align:right} .on span,.on b{font-weight:700} .on i{background:#185844}
small{display:block;margin-top:18px;color:#4c5e56}
@media(max-width:760px){.grid{grid-template-columns:1fr}}
</style>
<h1>Second by total, second from last per person</h1>
<p>Food waste in nine countries, 2019. The left chart ranks by total tonnes. The right chart ranks the same
countries by kilograms per person.</p>
<div class="grid">%s%s</div>
<small>Source: United Nations Environment Programme (2021), Food Waste Index Report 2021. Estimates for 2019:
household, out of home and retail added together.</small></html>""" % (
        bars("Total, million tonnes", million, "Mt", 1),
        bars("Per person, kilograms", per_person, "kg", 1),
    )
    (OUT / "chart.html").write_text(html, encoding="utf-8")


def main():
    table = load(ROOT / "data" / "nine-countries.csv")
    tonnes, per_person = totals(table)
    by_total, by_person = ranks(tonnes), ranks(per_person)
    n = len(table)

    write_csv(
        "comparison.csv",
        ["country", "million_tonnes", "rank_by_total", "kg_per_person", "rank_per_person"],
        [[c, "%.2f" % (tonnes[c] / 1e6), by_total[c], "%.2f" % per_person[c], by_person[c]]
         for c in sorted(table, key=by_total.get)],
    )
    focus_total = tonnes[FOCUS]
    write_csv(
        "india-by-sector.csv",
        ["sector", "million_tonnes", "share_of_total", "kg_per_person"],
        [[s, "%.2f" % (table[FOCUS][s][0] / 1e6), "%.1f%%" % (100 * table[FOCUS][s][0] / focus_total),
          "%.2f" % table[FOCUS][s][1]] for s in SECTORS],
    )
    chart(tonnes, per_person)

    lines = [
        "# Summary",
        "",
        "## Nine countries",
        "",
        "- %s: %.1f million tonnes, rank %d of %d by total." % (FOCUS, focus_total / 1e6, by_total[FOCUS], n),
        "- %s: %.1f kg per person, rank %d of %d per person." % (FOCUS, per_person[FOCUS], by_person[FOCUS], n),
        "- Household waste is %.1f%% of the %s total." % (100 * table[FOCUS]["Household"][0] / focus_total, FOCUS),
    ]

    checks = [
        ("T1 nine countries, each with three sectors", n == 9),
        ("T2 ranks by total run 1 to 9 with no gaps", sorted(by_total.values()) == list(range(1, 10))),
        ("T3 ranks per person run 1 to 9 with no gaps", sorted(by_person.values()) == list(range(1, 10))),
        ("T4 India is 2nd of 9 by total and 8th of 9 per person",
         by_total[FOCUS] == 2 and by_person[FOCUS] == 8),
        ("T5 India sector tonnes add up to 127.91 million", round(focus_total / 1e6, 2) == 127.91),
        ("T6 India sector shares add up to 100%",
         abs(sum(table[FOCUS][s][0] for s in SECTORS) / focus_total - 1) < 1e-9),
    ]

    if "--full" in sys.argv:
        world = load(sys.argv[sys.argv.index("--full") + 1])
        w_tonnes, w_person = totals(world)
        w_total, w_pp = ranks(w_tonnes), ranks(w_person)
        count = len(world)
        median = statistics.median(w_person.values())
        share = w_tonnes[FOCUS] / sum(w_tonnes.values())
        retail_band = sum(1 for s in world.values() if 15 <= s["Retail"][1] < 16)
        top = sorted(w_tonnes, key=w_tonnes.get, reverse=True)[:10]
        write_csv(
            "world-top-ten.csv",
            ["country", "million_tonnes", "rank_by_total", "kg_per_person", "rank_per_person", "countries"],
            [[c, "%.1f" % (w_tonnes[c] / 1e6), w_total[c], "%.1f" % w_person[c], w_pp[c], count] for c in top],
        )
        lines += [
            "",
            "## Every country with all three estimates",
            "",
            "- Countries: %d." % count,
            "- %s: rank %d by total, rank %d per person." % (FOCUS, w_total[FOCUS], w_pp[FOCUS]),
            "- %s holds %.1f%% of the tonnes in the table." % (FOCUS, 100 * share),
            "- Median country: %.1f kg per person. %s: %.1f kg." % (median, FOCUS, w_person[FOCUS]),
            "- Retail waste is between 15 and 16 kg per person in %d of %d countries." % (retail_band, count),
        ]
        checks += [
            ("T7 full table has 189 countries", count == 189),
            ("T8 India is 2nd by total and 181st per person", w_total[FOCUS] == 2 and w_pp[FOCUS] == 181),
            ("T9 nine-country figures match the full table",
             all(abs(tonnes[c] - w_tonnes[c]) < 0.5 for c in table)),
        ]

    lines.append("")
    (OUT / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    for name, ok in checks:
        print(("PASS  " if ok else "FAIL  ") + name)
    sys.exit(0 if all(ok for _, ok in checks) else 1)


if __name__ == "__main__":
    main()
