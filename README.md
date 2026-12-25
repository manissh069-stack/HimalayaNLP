# HimalayaNLP

Open pilot artifact for Nepali → Maithili machine translation evaluation with NLLB-200 distilled 600M, Gemma 3 4B, a rule-based error checker, and dual-rubric native speaker verification.

## Results Summary

### Strict Author Audit (provisional, error-penalizing)
- **Gemma 3 4B (Easy, n=20):** 0/20 exact match (frequent invented words, foreign-script chars, repetition loops, meaning shifts).
- **NLLB-200 600M (Easy, n=20):** 6/20 (30%) exact match; strict human score **13.5/20 (67.5%)** [grades: 11 / 5 / 4].
- **NLLB-200 600M (Hard, n=30):** strict human score **21.5/30 (71.7%)** [grades: 16 / 11 / 3].

### Independent Native Reviewer Check (comprehensibility rubric)
- **Neha Kumari Yadav** (B.Tech Cyber Security, 2nd Year, Shoolini University):
  - Easy: **19.0/20 (95.0%)** [18 / 2 / 0]; flagged Easy #3 and #12 references (`थिक`) for dialectal preference (`अछि`/`छी`).
  - Hard: **28.5/30 (95.0%)** [27 / 3 / 0; 0.5 on #5, #6, #14].
- **Anit Kumar Mandal** (B.Tech CSE Data Science, 2nd Year, Shoolini University):
  - Easy: **16.0/20 (80.0%)** [13 / 6 / 1; 0 on #4; 0.5 on #3, #8, #12, #14, #17, #18].
  - Hard: **27.0/30 (90.0%)** [25 / 4 / 1; 0.5 on #7, #14, #21, #22; 0 on #6].
- **Agreement (Easy, n=20):**
  - Native vs Native (Neha vs Anit): **15/20 (75.0%), Cohen's κ = 0.35**.
  - Author vs Neha: **9/20 (45.0%), κ = -0.15**.
  - Author vs Anit: **7/20 (35.0%)**.

## Rule-Based Checker (`check.py`)
- Flags Hindi-aligned/shared markers (`है, हैं, हफ्ता, महंगी, अच्छी, लेकिन, और, नहीं, क्या`) and dropped glossary terms (`दशैं, तिहार, हिमाल`).
- Output on Hard (n=30): **flagged 5 of 30** (IDs: 3, 5, 14, 17, 30).
- In-sample precision: **5/5 = 100%**; in-sample recall: **5/14 = 35.7%**.
- Native cross-check shows shared Indo-Aryan/dialectal forms (`हफ्ता`, `महंगी`) were accepted by both natives (`1`), while dropped cultural terms (`दशैं → दशक`, `तिहार → उत्सव`) were penalized (`0.5`).

## Files
- `testset.csv`: 20 easy Nepali sentences + author-written Maithili references
- `results_nllb.csv`: NLLB easy outputs + author grades
- `testset_hard.csv`: 30 hard Nepali sentences
- `results_nllb_hard.csv`: NLLB hard outputs + author grades
- `native_review_neha.csv`: Complete 50-item native review by Neha Kumari Yadav
- `native_review_anit.csv`: Complete 50-item native review by Anit Kumar Mandal
- `native_review_agreement_summary.csv`: Scores and Cohen's κ
- `check.py`: Rule-based error checker
- `failures.md`: Gemma 3 4B / Qwen 2.5 qualitative transcripts

Note: Early author grades are provisional single-reader strict scores; native grades reflect lenient/moderate comprehensibility and dialectal/register acceptability.


## Additional Measured Metrics
- NLLB Easy-20 chrF++: **66.36** (SacreBLEU CHRF word_order=2 against initial author-drafted references)
- Easy-20 weighted Cohen's kappa: Neha vs Anit linear 0.30 / quad 0.23; Author vs Neha linear -0.14 / quad -0.13; Author vs Anit linear -0.19 / quad -0.21.
