# Improvement report: AI and Growth: Where Do We Stand?

| | |
|---|---|
| Study | AI and Growth: Where Do We Stand? |
| Authors | Philippe Aghion and Simon Bunel, 2024 |
| Version used | Note of June 2024, 16 pages, https://www.frbsf.org/wp-content/uploads/AI-and-Growth-Aghion-Bunel.pdf |
| Census score before | 2 of 6: method described in detail; no code or data published |
| Census score after | 3 of 6 (our code): code exists and gives the printed number, and all four inputs are taken as printed |
| Date | 22 December 2026 |
| Done by | Fable 5.2 (plan, 21 November 2026) and Claude Opus 5.6 (code, checks and report by one agent, second check by another), under the census project's improvement protocol |
| Cost | 3.34 dollars at API list prices: 2.21 for the code and its checks and 1.13 for the second check, both of 22 December |

## 1. Summary
The authors print the calculation behind their estimate but published no code. This work adds code that multiplies the four
values printed in the note and gives 0.684 percentage points of extra TFP growth a year, against 0.68 in print (page 11). No
input is computed from data, so the match shows that the printed arithmetic is right and nothing more.

## 2. What the authors published
The note, on the site of the San Francisco Fed. No code, no data, no spreadsheet. The slides of a talk on 8 April 2024, on
the same site, do not hold this calculation. Its pages that are pictures were looked at too.

Places searched on 22 December 2026:

- **Nothing found:** the San Francisco Fed pages, OSF, Zenodo, Hugging Face, GitHub, DataCite, Crossref, OpenAlex, HAL, and the
  authors' pages at the Collège de France, the LSE and the Banque de France. DataCite lists two packages by the same authors,
  for other papers.
- **No later version found.** The file on the Fed's site is the one that was scored.
- **The report of the French AI Commission** (March 2024), which the note cites for an effect of the same order (page 11).
  Aghion co-chaired it. It holds only the note's first approach, 0.8 and 1.3 points a year. It does not hold the
  product.
- **Not looked at:** Aghion's pages at Harvard and INSEAD, which refused the script, and his personal page, which was not
  found. No personal page of Bunel is known. Harvard Dataverse answered with an error, and the search page of ICPSR was not
  tried. Both register their data sets with DataCite.

## 3. What was improved
**The product** (`code/01_tfp.py`). It multiplies the share of tasks exposed to AI (0.60), the share of those worth automating
(0.50), the average saving in labor cost (0.40) and the labor share (0.57). The result, 0.0684, is a gain over ten years. Times
100 for percent and divided by 10 years, it is 0.684 points a year. The same code gives the two ends of the printed range, and
the average of three studies behind the 0.40.

**The typed values** (`inputs/inputs.csv`). All 13 values are typed as the note prints them. Most are
results of other studies. The 0.50 is the authors' own reading of a figure, and the 0.40 is their average. Each value has its
page in the note and the words or the figure printed there.

**The curves behind the 0.50** (`code/02_figure5_reading.py`). The note reads "around 50%" off its Figure 5, for a yearly cost
decline of 22 percent (page 9). The figure has curves for 10, 20 and 50 percent only. It is a picture of Figure 10 of Svanberg
and co-authors (2024, page 22), where the curves are exact lines that a script can read.

## 4. How it was checked
The agent that wrote the code ran all checks. A second agent ran everything again from a copy, with the same outputs, and
reread the pages of the note. The expected results were known before the work, so this was not a blind test.

| | This work | Printed | Result |
|---|---|---|---|
| **Baseline, points a year (page 11)** | **0.684** | **0.68** | **passed** |
| Low end of the range (page 11) | 0.0655 | 0.07 | passed |
| High end of the range (page 11) | 1.240 | 1.24 | passed |
| Average gain in three studies, percent (page 10) | 40.3 | 40 | passed |

The rule for the main number is that it rounds to 0.68. A looser rule of 4 percent (0.653 to 0.707) would also pass wrong
inputs, so it was not used.

- **Typed values: passed.** A script finds all 13 values and the four printed results on their pages. The second agent added a
  check that each of the four baseline values stands under its own term in the equation of page 11. Without it, two values
  could have been swapped and the product would not have shown it.
- **The rule can fail: passed.** With 0.576 as the labor share (Acemoglu's unadjusted share, May 2024), or 0.48 as the share worth automating, the result no longer
  rounds to 0.68.
- **A second computation that shares no code with the first: passed.** Equal at six decimals.
- **The curves against the picture in the note: passed.** Read pixel by pixel, 51 points agree within 0.1 percentage points.
  The first run of this check failed at one point, by 2.7. The check had taken faded edge pixels of one curve for another
  curve. The check was corrected, not the reading. The second agent read the picture in another way, by the pixels
  closest to each curve's colour, and found a largest gap of 0.14.
- **The curves against the words: passed.** They start at 23.5 percent (the note says 23, page 7). At a 50 percent decline they
  are at 49.5 in 2026 ("half", Svanberg and co-authors, page 21) and at 82.8 in 2032 ("approximately 80%", the note, page 8).
- **A run in a clean copy: passed.** All files are identical.

**What the curves give at a 22 percent decline.**

| Year | Straight line between the 20 and 50 percent curves | Line in the logarithm of cost | Product, points a year |
|---|---|---|---|
| 2032 | 46.8 | 46.3 | 0.640 and 0.634 |
| 2033 | 49.0 | 48.5 | 0.671 and 0.664 |
| 2034 | 51.2 | 50.7 | 0.700 and 0.693 |

- All six are close to "around 50%", and all six round to 50 at the nearest ten.
- None gives a product that rounds to 0.68. With the curves in place of the round 0.50, the number would be 0.63 to 0.70.
- The note does not say which year "within 10 years" ends in, or how it goes from the curves to 22 percent. No variant was
  chosen, and the printed 0.50 stays.

## 5. What it does not do
- It does not test the four values. They rest on other studies, and some are readings or round numbers.
- **It does not update the labor share of 0.57, which comes from an early draft.** The note takes it from Acemoglu (2024) as
  adjusted for exposure to AI. The draft of 5 April 2024 prints 0.57 (printed page 28). The version of 12 May 2024, issued as
  NBER working paper 32487, prints 0.535 on the same printed page. The note is dated June 2024. With 0.535 its baseline would
  be 0.642. The 0.57 stays, because this work computes the note's own number.
- It does not cover the note's other estimate, 0.8 to 1.3 points a year, from past technological revolutions.
- It does not settle which country the number is for. The 60 percent is a share for the United States on page 6 and for
  developed countries on page 11.
- The abstract calls 0.68 a median. The note computes no median. It is the result of one set of values, which page 11 calls a
  baseline.

## 6. Choices the paper does not state
All are in `out/choices.tsv`. The calculation itself needs none: the formula and its values are printed on page 11.

- **The match rule:** the product rounds to 0.68. The project lead has not confirmed it.
- **The range:** the low end takes the four low values and the high end the four high ones. The note says that it uses "all the
  value intervals" (page 11), and this gives its numbers. The labor share is 0.57 at both ends.
- **The year and the interpolation** for the 22 percent decline: six variants, none chosen.

## 7. How to get the data
There is no data. The two PDFs are public, with no sign-in. Addresses and checksums are in `inputs/SOURCES.tsv`, with those of
the two versions of Acemoglu's paper, which the code does not use. They are not in
this repository.

## 8. How to run it
From the folder `improved/`. Python 3 with PyMuPDF. Run with Python 3.11.11 and PyMuPDF 1.27.2. It takes a few seconds.

```
sh run_all.sh <AI-and-Growth-Aghion-Bunel.pdf> "<2024-01-18 Beyond_AI_Exposure.pdf>"
```

`python3 code/01_tfp.py` alone gives the main number and needs neither the PDFs nor PyMuPDF.

## 9. Files
- The authors published no files, so there are no original materials to point to but the note.
- improved/ (the files of this work): `README.md`; `run_all.sh`; `code/`, the two scripts; `inputs/`, the typed values, the
  printed results and the list of sources; `test/`, the checks and the second computation; `out/`, the results, the curves, the
  six variants, the choices and the output of the checks.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 3 of 6, does not change.
