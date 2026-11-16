# IC10-2-1 — Data Preparation with Case 31

## Completed files
- `IC10-2-1_Case31_Data_Preparation.qmd` — completed English assignment, containing the narrative, answers, R code, and Appendix.
- `IC10-2-1_Case31_Data_Preparation.html` — standalone, readable HTML report showing Python-verified results from the original SAV. R code is displayed but **not executed** in this HTML build because R/Quarto were unavailable in the file-generation environment. Re-render with Quarto for native R outputs.
- `Case 31 Data_efcu_1.sav` — supplied unchanged SPSS source data (renamed to match R read_sav path).
- `Case 31 - Employees Federal Credit Union.PDF` — questionnaire and case description.
- `YL_Case31_cleaned_preview.csv` — cleaned-analysis preview (generated from the source data), useful for comparing recode results. The QMD writes the formal `YL_Case31_cleaned.sav` after Quarto runs.

## In Positron (important)
1. Unzip all files into a single project folder.
2. Install packages in the **R Console** as needed: `install.packages(c("tidyverse", "haven", "labelled", "psych", "skimr", "knitr"))`.
3. Open `IC10-2-1_Case31_Data_Preparation.qmd`.
4. Run `quarto render IC10-2-1_Case31_Data_Preparation.qmd` from the project folder.
5. Confirm the report and the generated `YL_Case31_cleaned.sav` file. The local R calculations will recalculate reliability and MINRES factor loadings; they may show minor differences from the independently computed static preview.
6. Publish the report to your own GitHub repository (proposed: `IC10-2-1-Case31`) and GitHub Pages; check the two Appendix links in a browser. These targets have **not** been created or verified by this package.
7. Submit the QMD and rendered HTML on Canvas (per instructor instructions).

## Findings
- Source: 128 rows, 34 columns; questionnaire analysis copy: 32 source question fields.
- Missing: q7=10, q8=21, q37=7, plus 22 response-code-3 cases recoded to missing on q12.
- Employee-proficiency alpha=0.866 — justified mean index.
- Operational-effectiveness alpha=0.539 — no combined index recommended.

## Method transparency
The standalone HTML was authored using the original R workflow and independent numeric checks from the supplied SPSS bytes. It is a preview, not proof that the Quarto R chunks were executed. Make the official rendered version in Positron as directed above.
