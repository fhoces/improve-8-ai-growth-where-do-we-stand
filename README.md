# Improvement of "AI and Growth: Where Do We Stand?" (Aghion and Bunel)

Note of June 2024, San Francisco Fed.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the
note, that gives the note's estimate of 0.68 percentage points a year of extra TFP growth, with its range, and checks against the printed
numbers. **The code multiplies four values that the note prints. It computes no input from data.** Everything is in `improved/`. It holds
none of the authors' materials, and the authors published none.

## Where to get the original materials

- **The note**: https://www.frbsf.org/wp-content/uploads/AI-and-Growth-Aghion-Bunel.pdf. The authors published no code and no data. Section 2
  of the report lists the places searched.
- **Figure 10 of Svanberg, Li, Fleming, Goehring and Thompson (2024)**, the source of the curves behind the note's Figure 5 (public, no sign-in):
  https://futuretech-site.s3.us-east-2.amazonaws.com/2024-01-18+Beyond_AI_Exposure.pdf
- `improved/inputs/SOURCES.tsv` has the addresses and checksums of both files. It also lists the two versions of Acemoglu (2024) that the
  report discusses. The code does not use them.
- No other input exists. The four values come from the note itself.

## Running

Python 3. The first command needs no package and no file. The others need PyMuPDF and the two PDFs above. From `improved/`:

    python3 code/01_tfp.py                  # the 0.684, the range and the average, from the typed values
    sh run_all.sh <AI-and-Growth-Aghion-Bunel.pdf> "<2024-01-18 Beyond_AI_Exposure.pdf>"   # everything, with the checks

It takes a few seconds. `improved/README.md` describes each file.
