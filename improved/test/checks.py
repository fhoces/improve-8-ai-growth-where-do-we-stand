"""Checks of the two scripts. Usage: python3 test/checks.py <note.pdf>   (after code/01 and code/02 have run)

1. Every typed value and printed result is on the page of the note that inputs/ names, in the words quoted, and each
   baseline value stands under its own term in the equation of page 11.
2. A changed input makes the match rule fail (the rule can fail).
3. The curves agree with the printed words about them.
4. The curves agree with the picture in the note itself (Figure 5, page 8), read pixel by pixel.
"""
import csv
import importlib.util
import re
import sys
from decimal import Decimal
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("tfp", ROOT / "code" / "01_tfp.py")
tfp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tfp)

failed = 0


def report(name, ok, detail=""):
    global failed
    failed += not ok
    print(("PASS  " if ok else "FAIL  ") + name + (f"  ({detail})" if detail else ""))


def rows(path):
    with open(ROOT / path, newline="") as f:
        return list(csv.DictReader(f))


note = fitz.open(sys.argv[1])
pages = [re.sub(r"\s+", " ", p.get_text()) for p in note]

# 1
inputs, printed = rows("inputs/inputs.csv"), rows("inputs/printed_results.csv")
missing = [r for r in inputs + printed if r["quote"] not in pages[int(r["note_page"]) - 1]]
report("1. quotes found on their pages", not missing, f"{len(inputs)} inputs, {len(printed)} results, missing {len(missing)}")
wrong = [r for r in inputs if not re.search(r"(?<![\d.])" + re.escape(str(Decimal(r["value"]).normalize().__format__("f"))) + r"0?(?!\d)", r["quote"])]
report("1. typed value is in its quote", not wrong, f"{len(inputs) - len(wrong)} of {len(inputs)}")

data = tfp.load_inputs()
equation = {t: re.search(r"\b" + t + r"\W*\{z \} (0\.\d+)", pages[10]) for t in tfp.TERMS}
wrong = [t for t, v in zip(tfp.TERMS, tfp.scenario(data, "baseline")) if not equation[t] or Decimal(equation[t].group(1)) != v]
report("1. each baseline value is under its own term in the equation", not wrong, f"{4 - len(wrong)} of 4")

# 2
report("2. rule passes with the printed inputs", tfp.rounds_to(tfp.compute(data)["baseline"], "0.68", 2))
for term, value in (("LaborShareAI", "0.576"), ("ProfitableAI", "0.48")):
    changed = dict(data)
    changed[(term, "all" if term == "LaborShareAI" else "baseline")] = Decimal(value)
    v = tfp.compute(changed)["baseline"]
    report(f"2. rule fails with {term} at {value}", not tfp.rounds_to(v, "0.68", 2), f"product {v:.3f}")

# 3
curves = {(int(r["rate_percent"]), int(r["year"])): float(r["share_percent"]) for r in rows("out/curves.csv")}
report("3. all curves start near the printed 23 percent", all(round(curves[r, 2022]) in (23, 24) for r in (10, 20, 50)), f"{curves[10, 2022]}")
report("3. 50 percent curve is near half in 2026", abs(curves[50, 2026] - 50) < 1, f"{curves[50, 2026]}")
report("3. 50 percent curve is near 80 in 2032", abs(curves[50, 2032] - 80) < 5, f"{curves[50, 2032]}")
report("3. 10 percent curve is under half in 2042", curves[10, 2042] < 50, f"{curves[10, 2042]}")

# 4: Figure 5 is the upper of the two pictures on page 8
page = note[7]
info = min((i for i in page.get_image_info(xrefs=True) if i["width"] > 100), key=lambda i: i["bbox"][1])
pix = fitz.Pixmap(note, info["xref"])
if pix.n - pix.alpha != 3:
    pix = fitz.Pixmap(fitz.csRGB, pix)
W, H = pix.width, pix.height
px = lambda x, y: pix.pixel(x, y)[:3]
dark = lambda c: max(c) < 110
# frame: the two longest dark rows and the two longest dark columns
rows_dark = sorted(range(H), key=lambda y: -sum(dark(px(x, y)) for x in range(W)))
cols_dark = sorted(range(W), key=lambda x: -sum(dark(px(x, y)) for y in range(H)))
def two_groups(order):
    first = order[0]
    second = next(v for v in order if abs(v - first) > 50)
    def centre(v):
        g = [u for u in order[:12] if abs(u - v) <= 2]
        return sum(g) / len(g)
    return sorted((centre(first), centre(second)))
top, bottom = two_groups(rows_dark)
left, right = two_groups(cols_dark)
scale = 100 / (bottom - top)
colour = {10: (253, 127, 111), 20: (126, 176, 213), 50: (178, 224, 97)}
others = lambda r: [c for k, c in colour.items() if k != r]
dist = lambda a, b: sum((p - q) ** 2 for p, q in zip(a, b)) ** 0.5
gaps, used = [], 0
for rate, target in colour.items():
    for year in range(2025, 2042):
        x = round(left + (right - left) * (year - 2022) / 20)
        hits = []
        for y in range(int(top) + 3, int(bottom) - 2):
            c = px(x, y)
            if 255 * 3 - sum(c) > 60 and dist(c, target) < min(dist(c, o) for o in others(rate)) and dist(c, target) < 130:
                hits.append((y, 255 * 3 - sum(c)))
        # A curve is one unbroken run of pixels. A faded edge pixel of another curve can pass for this colour, so keep
        # only the darkest run.
        runs = []
        for h in hits:
            if runs and h[0] - runs[-1][-1][0] == 1:
                runs[-1].append(h)
            else:
                runs.append([h])
        if hits:
            hits = max(runs, key=lambda r: sum(b for _, b in r))
            y = sum(a * b for a, b in hits) / sum(b for _, b in hits)
            gaps.append(((bottom - y) * scale - curves[rate, year], rate, year))
            used += 1
worst = max(gaps, key=lambda g: abs(g[0])) if gaps else (99, 0, 0)
report("4. picture in the note, 51 points, within 1.5", used == 51 and abs(worst[0]) <= 1.5,
       f"{used} points, picture {W} x {H} pixels, one pixel is {scale:.2f} points, largest gap {worst[0]:.2f} at {worst[1]} percent, {worst[2]}")

print("ALL PASS" if not failed else f"{failed} FAILED")
sys.exit(bool(failed))
