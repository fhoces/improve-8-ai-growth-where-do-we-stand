"""Read the three curves behind the note's Figure 5, and the share they give at a 22 percent yearly cost decline.

The note takes 0.50 for the share of exposed tasks worth automating "within 10 years" at a 22 percent decline
(pages 9 and 11). Its Figure 5 is a picture of Figure 10 of Svanberg and co-authors (2024), page 22, which has curves
for 10, 20 and 50 percent only. That page holds the curves as vector lines, so they are read exactly here.

Nothing read here enters the main number: 01_tfp.py keeps the printed 0.50.

Usage: python3 code/02_figure5_reading.py <pdf of Svanberg and co-authors, version of January 2024>
Writes out/curves.csv and out/reading_variants.csv.
"""
import csv
import importlib.util
import math
import sys
from pathlib import Path

import fitz  # PyMuPDF

ROOT = Path(__file__).resolve().parent.parent
PAGE = 22
YEARS = list(range(2022, 2043))
DECLINE = 0.22                      # Besiroglu and Hobbhahn (2022), as printed in the note, page 9
VARIANT_YEARS = [2032, 2033, 2034]  # "within 10 years" has no start year in the note


def load_step1():
    spec = importlib.util.spec_from_file_location("tfp", ROOT / "code" / "01_tfp.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def close(a, b, tol=0.02):
    return all(abs(x - y) < tol for x, y in zip(a, b))


def read_curves(pdf):
    page = fitz.open(pdf)[PAGE - 1]
    drawings = page.get_drawings()
    words = page.get_text("words")

    # Axes, from the tick strokes: short vertical lines under the frame (years), short horizontal ones at its left (%).
    ticks = [d["rect"] for d in drawings if d["type"] == "fs" and len(d["items"]) == 1]
    x_ticks = sorted(r.x0 for r in ticks if r.width < 0.1 and 1 < r.height < 4)
    y_ticks = sorted((r.y0 for r in ticks if r.height < 0.1 and 1 < r.width < 4), reverse=True)
    assert len(x_ticks) == len(YEARS), f"{len(x_ticks)} year ticks"
    assert len(y_ticks) == 6, f"{len(y_ticks)} percent ticks"
    x0, x1, y0, y100 = x_ticks[0], x_ticks[-1], y_ticks[0], y_ticks[-1]

    # Curves: the coloured strokes of 20 segments, one a year.
    curves = [d for d in drawings if d["type"] == "s" and len(d["items"]) == 20]
    assert len(curves) == 3, f"{len(curves)} curves"

    # Legend: each box at the right has its curve's colour and holds the words "NN% Annual System Cost Decrease".
    out = {}
    for d in drawings:
        if d["color"] is None or d["rect"].x0 < x1 or d["rect"].width < 50:
            continue
        inside = [w[4] for w in words if fitz.Point((w[0] + w[2]) / 2, (w[1] + w[3]) / 2) in d["rect"]]
        rates = [w for w in inside if w.endswith("%")]
        match = [c for c in curves if close(c["color"], d["color"])]
        if len(rates) == 1 and len(match) == 1:
            segments = match[0]["items"]
            points = [segments[0][1]] + [s[2] for s in segments]
            for p, x in zip(points, x_ticks):
                assert abs(p.x - x) < 0.1, "a point does not sit on its year"
            assert abs(points[-1].x - x1) < 0.1 and abs(points[0].x - x0) < 0.1
            out[int(rates[0][:-1])] = [100 * (y0 - p.y) / (y0 - y100) for p in points]
    assert sorted(out) == [10, 20, 50], f"legend gives {sorted(out)}"
    return out


def between(curves, year, how):
    """Share at a 22 percent decline, between the 20 and 50 percent curves."""
    i = YEARS.index(year)
    low, high = curves[20][i], curves[50][i]
    if how == "linear in the rate":
        w = (DECLINE - 0.20) / (0.50 - 0.20)
    else:
        w = (math.log(1 - DECLINE) - math.log(1 - 0.20)) / (math.log(1 - 0.50) - math.log(1 - 0.20))
    return low + w * (high - low)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    curves = read_curves(sys.argv[1])
    (ROOT / "out").mkdir(exist_ok=True)
    with open(ROOT / "out" / "curves.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["rate_percent", "year", "share_percent"])
        for rate in sorted(curves):
            w.writerows([rate, y, f"{s:.2f}"] for y, s in zip(YEARS, curves[rate]))

    step1 = load_step1()
    exposed, _, savings, labor = map(float, step1.scenario(step1.load_inputs(), "baseline"))
    with open(ROOT / "out" / "reading_variants.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["interpolation", "year", "share_percent_at_22", "product_points_a_year", "printed_input_used_instead"])
        for how in ("linear in the rate", "linear in log(1 - rate)"):
            for year in VARIANT_YEARS:
                s = between(curves, year, how)
                product = exposed * s / 100 * savings * labor * 10
                w.writerow([how, year, f"{s:.2f}", f"{product:.4f}", "0.50"])
                print(f"{how:24s} {year}  share {s:5.1f}%  product {product:.3f}")


if __name__ == "__main__":
    main()
