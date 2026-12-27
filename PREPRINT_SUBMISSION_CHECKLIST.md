# LoneStar CareMap v2.4 — Preprint & Student Journal Submission Package

## Target Submission Tracks
1. **medRxiv Preprint** (Primary Category: *Health Informatics* or *Public and Global Health*)
2. **Journal of Emerging Investigators (JEI)** (Peer-reviewed student science journal — requires faculty/mentor endorsement)
3. **Texas Public Health Association (TPHA) Annual Conference / UNT Scholars Day** (48" x 36" Research Poster)

## Submission Metadata
* **Title:** Bridging Rural Hospital Deserts and Cardiovascular-Kidney-Metabolic (CKM) Risk in Texas: Statewide Landscape Analysis and Digital Navigation Architecture of LoneStar CareMap
* **Author:** Dhruv Gambhirrao (Texas Academy of Mathematics and Science, University of North Texas, Class of 2027)
* **Keywords:** Rural Health, Hospital Deserts, Cardiovascular-Kidney-Metabolic Syndrome, Federally Qualified Health Centers, 340B Pharmacy, Health Informatics, Texas, Uninsured Access
* **Ethics / IRB Declaration:** Exempt from IRB human-subjects review; utilizes exclusively public aggregate county surveillance data ([CDC PLACES](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX)) and public facility directories. The web platform collects, stores, and transmits zero Protected Health Information (PHI) or Personally Identifiable Information (PII).
* **Funding & Competing Interests:** No external funding received; the author declares no competing financial or non-financial interests.

## Pre-Submission Verification Checklist
- [x] Full IMRaD manuscript updated to v3.0 (125 verified clinics, 58 Texas counties, 9 regions, Welch's *t* & Mann-Whitney *U* tests, OLS regression)
- [x] High-resolution 300 DPI Figure 2 generated (`docs/figures/manuscript_figure_2_v3.png`) with zero overlapping labels
- [x] Automated dataset validator passes with 0 errors (`scripts/validate_dataset.py`: 14 JSON files, 249 records, 58 CKM scorecard counties)
- [x] Complete reference list with verified clickable URLs
- [ ] Optional faculty/mentor review & endorsement (for JEI or medRxiv co-sign if desired)
- [ ] Public Vercel deployment URL added to Data & Code Availability prior to final upload

## Included Preprint Bundle Files (`lonestar-caremap-v2.4-preprint-bundle.zip`)
1. `MANUSCRIPT_IMRAD.md` — Full v3.0 IMRaD manuscript
2. `RESEARCH_POSTER_BLUEPRINT.md` — 48" x 36" symposium poster specification
3. `PREPRINT_SUBMISSION_CHECKLIST.md` — Submission metadata & verification checklist
4. `docs/figures/manuscript_figure_1.png` — Figure 1 (Regional coverage overview)
5. `docs/figures/manuscript_figure_2_v3.png` — Figure 2 (58-County CKM regression & zero-hospital desert comparison, 300 DPI)
6. `data/tx_58county_ckm_scorecard_sprint23.json` — Complete 58-county verified CDC PLACES dataset
