"""Baseline and range of the extra yearly TFP growth from AI, Aghion and Bunel (June 2024), section 3.5.

The code multiplies values that the note prints. No input is computed from data.

    share of tasks exposed to AI            (ExpAI)
  x share of those worth automating         (ProfitableAI)
  x average saving in labor cost            (LaborCostSavingsAI)
  x labor share, adjusted for AI exposure   (LaborShareAI)
  = TFP gain over ten years, as a share

The note multiplies that share by 10 (page 11): 100 to make it percent, divided by 10 years.

Usage: python3 code/01_tfp.py      (reads inputs/, writes out/results.csv)
"""
import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TERMS = ["ExpAI", "ProfitableAI", "LaborCostSavingsAI", "LaborShareAI"]
SHARE_TO_POINTS_A_YEAR = Decimal(100) / Decimal(10)


def read(name):
    with open(ROOT / "inputs" / name, newline="") as f:
        return list(csv.DictReader(f))


def load_inputs():
    return {(r["term"], r["role"]): Decimal(r["value"]) for r in read("inputs.csv")}


def points_a_year(values):
    """Product of the four terms, in percentage points of TFP growth a year."""
    product = Decimal(1)
    for v in values:
        product *= v
    return product * SHARE_TO_POINTS_A_YEAR


def scenario(inputs, role):
    """The four values of one scenario. The labor share is the same in all three."""
    return [inputs.get((t, role), inputs.get((t, "all"))) for t in TERMS]


def compute(inputs):
    gains = [v for (term, _), v in inputs.items() if term == "study_gain"]
    return {
        "baseline": points_a_year(scenario(inputs, "baseline")),
        "low_end": points_a_year(scenario(inputs, "low")),
        "high_end": points_a_year(scenario(inputs, "high")),
        "average_of_three_studies": sum(gains) / len(gains),
    }


def rounds_to(value, printed, decimals):
    return value.quantize(Decimal(1).scaleb(-decimals), ROUND_HALF_UP) == Decimal(printed)


def main():
    results = compute(load_inputs())
    (ROOT / "out").mkdir(exist_ok=True)
    with open(ROOT / "out" / "results.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["result", "this_work", "printed", "note_page", "rounds_to_printed"])
        for r in read("printed_results.csv"):
            v = results[r["result"]]
            ok = rounds_to(v, r["printed"], int(r["decimals"]))
            w.writerow([r["result"], f"{v:.6f}", r["printed"], r["note_page"], "yes" if ok else "no"])
            print(f"{r['result']:26s} {v:.4f}   printed {r['printed']:>5s}   {'rounds to it' if ok else 'MISS'}")


if __name__ == "__main__":
    main()
