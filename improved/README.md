# AI and Growth: Where Do We Stand? Code for the 0.68

Philippe Aghion and Simon Bunel (June 2024) estimate that AI adds 0.68 percentage points a year to the growth of total
factor productivity (TFP) over ten years. They published no code. This repository holds code, written from the note, that
computes this number and the range around it.

**The code multiplies four values that the note prints. It computes no input from data.** The match is arithmetic. It says
nothing on whether the four values are right.

| | This work | Printed | Page |
|---|---|---|---|
| Baseline, points a year | **0.684** | 0.68 | 11 |
| Low end | 0.0655 | 0.07 | 11 |
| High end | 1.240 | 1.24 | 11 |
| Average gain in three studies, percent | 40.3 | 40 | 10 |

A second script reads the published curves behind one of the four values, the 50 percent of exposed tasks that are worth
automating. It shows what the curves give at the cost decline the note uses (46 to 51 percent). It does not feed the main
number.

## Run

From this folder (`improved/`).

Python 3 with PyMuPDF. The two PDFs are the first two rows of `inputs/SOURCES.tsv`, with addresses and checksums. It takes a few seconds.

```
sh run_all.sh <AI-and-Growth-Aghion-Bunel.pdf> "<2024-01-18 Beyond_AI_Exposure.pdf>"
```

`python3 code/01_tfp.py` alone gives the table above and needs no PDF and no package.

## Files

| File | What it is |
|---|---|
| `inputs/inputs.csv` | the 13 typed values, each with its page and the words or figure printed there, and the study the note names |
| `inputs/printed_results.csv` | the four printed results the code is compared with |
| `code/01_tfp.py` | the product, the range and the average |
| `code/02_figure5_reading.py` | the reading of the curves, and six variants |
| `test/checks.py`, `test/second_route.sh` | the checks, and a second computation that shares no code with the first |
| `out/` | results, and `choices.tsv`, the choices made |

The full account is in [../IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).
