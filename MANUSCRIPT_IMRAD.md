# Bridging Rural Hospital Deserts and Cardiovascular-Kidney-Metabolic (CKM) Risk in Texas: Statewide Landscape Analysis and Digital Navigation Architecture of LoneStar CareMap (v2.4)

**Author:** Dhruv Gambhirrao (Texas Academy of Mathematics and Science, University of North Texas, Class of 2027)  
**Version:** 3.0 (Preprint Submission Draft — December 25, 2026)  
**Target Venues:** medRxiv (Health Informatics / Public and Global Health) | Texas Public Health Association (TPHA) Student Poster Showcase | *Journal of Emerging Investigators* (JEI) | UNT Scholars Day  
**Data & Platform Release:** LoneStar CareMap v2.4 (125 Verified Safety-Net Clinics, 18 340B/Free Pharmacies, 7 Regional 24/7 LMHAs, 2 Texas HHSC Maternal Programs, Zero-PII 2026 Eligibility Triage Wizard, and 58-County CDC PLACES CKM Scorecard)

---

## Abstract

* **Background:** Texas records the highest uninsured rate in the United States at 16.7% overall (~5.1 million residents, including 21.6% of working-age adults ages 19–64) ([U.S. Census Bureau ACS 2024](https://www2.census.gov/library/publications/2025/demo/acsbr-024.pdf)), compounded by 75 zero-hospital counties out of 254 ([RHT Compass TX, Oct 2026](https://rhtcompass.com/tx)) and 26 rural hospital closures across 22 communities since 2010 ([TORCH](https://www.torchnet.org/advocacy--rural-hospital-closure.html)). Nationally, 89.4% of U.S. adults meet criteria for Cardiovascular-Kidney-Metabolic (CKM) syndrome Stage 1 or higher, with 14.6% in advanced Stages 3–4 ([Aggarwal et al., JAMA 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11079779/)).
* **Objective:** To design, validate, and evaluate **LoneStar CareMap**, an open-source, zero-PII web navigation and county care-desert analytics platform connecting uninsured and rural Texans to verified sliding-fee clinics, 340B pharmacies, behavioral/maternal safety-net programs, and 2026 eligibility triage, while quantifying CKM disparities across all 58 covered Texas counties.
* **Methods:** Across 23 iterative verification sprints, primary-source records were audited across all 9 Texas regions for exact street address, direct phone number, operating hours, sliding-fee policy, and live official URL, enforced by automated CI validation (`scripts/validate_dataset.py`, 14 JSON datasets, 249 records, 0 errors). County-level crude adult prevalence estimates for uninsurance (18–64), diagnosed diabetes, hypertension, obesity, coronary heart disease (CHD), and stroke were retrieved from the [CDC PLACES Texas County GIS API](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX) for all 58 unique LoneStar CareMap counties. Zero-hospital desert counties (*n* = 14) were compared against hospital-served counties (*n* = 44) using Welch's two-sample *t*-tests and Mann-Whitney *U* tests, alongside Pearson/Spearman correlations and ordinary least squares (OLS) regression.
* **Results:** LoneStar CareMap indexes **125 verified safety-net clinics**—99 FQHCs (79.2%), 15 Rural Health Clinics (12.0%), and 11 charity clinics (8.8%)—plus **18 verified 340B/free pharmacies**, **7 regional 24/7 Local Mental Health Authorities (LMHAs)**, and **2 Texas HHSC maternal coverage programs** across **58 unique Texas counties**. Across all 58 counties, every CKM indicator was statistically significantly higher in zero-hospital deserts (*n* = 14) than hospital-served counties (*n* = 44): adult uninsurance **29.4% vs. 21.3%** (+8.1 pp, Welch *p* = 0.029), diagnosed diabetes **17.9% vs. 13.9%** (+4.0 pp, *p* = 0.00023), hypertension **39.8% vs. 35.2%** (+4.6 pp, *p* = 0.0011), obesity **40.5% vs. 37.5%** (+3.0 pp, *p* = 0.016), CHD **8.7% vs. 6.5%** (+2.2 pp, *p* = 4.7×10⁻⁵), stroke **4.6% vs. 3.6%** (+1.1 pp, *p* = 0.00011), and unweighted 5-metric CKM Composite Index **22.3% vs. 19.3%** (+3.0 pp, *p* = 7.2×10⁻⁵). Adult uninsurance correlated strongly with diagnosed diabetes (**Pearson *r* = 0.712, *p* = 3.60×10⁻¹⁰**; **Spearman *ρ* = 0.662**; OLS `Diabetes = 0.231 × Uninsured + 9.50`, *R²* = 0.507), spanning a **2.51× diabetes disparity** (Zavala County 22.6% vs. Travis County 9.0%) and **4.31× uninsurance disparity** (Starr County 43.5% vs. Collin County 10.1%).
* **Conclusions:** Texas zero-hospital deserts bear a statistically significant, compounding CKM and uninsurance burden. Combining verified clinic/340B pharmacy indexing, client-side Haversine proximity sorting, bilingual UI localization (`EN | ES`), trilingual (`EN | ES | TE`) visit preparation, and zero-PII 2026 FPL eligibility triage provides an immediately deployable civic-health infrastructure for arresting early CKM progression.

---

## 1. Introduction

Texas occupies a uniquely acute intersection of uninsurance, rural acute-care contraction, and cardiometabolic morbidity. According to the 2024 U.S. Census Bureau American Community Survey (ACS), **16.7% of Texans (~5.1 million residents)** lack health insurance—more than double the national average (8.0%–8.2%)—including **21.6% of working-age adults (19–64)** and **13.6% of children** ([U.S. Census Bureau ACS 2024](https://www2.census.gov/library/publications/2025/demo/acsbr-024.pdf); [Texas Uninsured Analysis, 2026](https://wisehealthins.com/texas-uninsured-rate-2026-houston-coverage-options/)). Statewide, **75 of 254 Texas counties have zero acute-care hospitals** ([RHT Compass TX, Oct 2026](https://rhtcompass.com/tx)), **26 rural hospitals have closed across 22 communities since 2010** ([TORCH](https://www.torchnet.org/advocacy--rural-hospital-closure.html)), and roughly **70% of Texas's remaining 156 rural hospitals have discontinued core clinical services** ([KERA, Oct 2025](https://www.kera.org/2025/10/14/rural-hospital-leaders-lack-of-support-local-input-could-mean-more-hospital-closures-in-texas/)).

This geographic and financial access gap directly accelerates **Cardiovascular-Kidney-Metabolic (CKM) syndrome**, defined by the American Heart Association (AHA) and the June 2026 AHA/ACC comprehensive clinical guideline as a progressive, interconnected spectrum linking excess adiposity, metabolic risk factors (Stage 2: hypertension, type 2 diabetes, dyslipidemia, moderate-to-high-risk CKD), subclinical cardiovascular disease (Stage 3), and clinical cardiovascular events or kidney failure (Stage 4) ([AHA CKM Presidential Advisory](https://professional.heart.org/en/science-news/cardiovascular-kidney-metabolic-health-a-presidential-advisory); [AHA/ACC June 2026 CKM Guideline](https://www.tctmd.com/news/ahaacc-release-first-comprehensive-guideline-ckm-syndrome)). Nationally, **89.4% of U.S. adults meet CKM Stage 1+ criteria** and **14.6% present in advanced Stages 3–4**, with no population-level improvement from 2011 to 2020 ([Aggarwal et al., JAMA 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11079779/)).

Although Texas contains **782 FQHC delivery sites** ([RHT Compass TX](https://rhtcompass.com/tx)), statutory county indigent programs ([Texas CIHCP](https://www.hhs.texas.gov/services/health/county-indigent-health-care-program)), and [HRSA 340B](https://www.hrsa.gov/opa) pharmacies, uninsured patients face fragmented directories, undocumented sliding-fee thresholds, opaque medication assistance rules, and language barriers. **LoneStar CareMap** was built to close this last-mile navigation gap through a zero-PII, open-source web platform paired with statewide county-level CKM surveillance.

---

## 2. Methods

### 2.1 Primary-Source Safety-Net Verification & CI Governance
Across Sprints 1–23, safety-net clinics were systematically verified across all **9 Texas regions** (East Texas, South Texas, Central Texas, Coastal Bend & Gulf Coast, Panhandle & Plains, North Texas, Permian Basin & Concho Valley, West Texas, and Greater Houston), prioritizing zero-hospital counties (*n* = 14: Briscoe, Brooks, Donley, Duval, Foard, Hudspeth, Kent, La Salle, Newton, Presidio, San Jacinto, Willacy, Zapata, and Zavala). Every facility required primary-source confirmation of: (1) street address, (2) direct phone number, (3) weekly hours, (4) sliding-fee or charity eligibility policy, and (5) live official URL. Automated validation (`scripts/validate_dataset.py` via `.github/workflows/validate.yml`) enforces JSON schema compliance, duplicate detection, and URL integrity across all **14 JSON files (249 records)** and embedded application arrays on every commit.

### 2.2 Platform Architecture & Zero-PII Patient Navigation
LoneStar CareMap runs as a single-file, zero-backend static web application (`index.html`, zero external tracking or PII storage) designed for low-bandwidth rural mobile browsers:
* **Geospatial Proximity & Regional Filtering:** Interactive SVG Texas regional map, 9-region filter dropdown, service-attribute toggles (On-Site/340B Pharmacy, Walk-In/Extended Hours, Saturday, Behavioral/Telehealth, Maternal), and client-side Haversine distance sorting.
* **Multilingual & Accessibility Layer:** One-click `EN | ES` UI localization with WCAG 2.1 AA keyboard navigation and focus indicators, plus a printable **trilingual (`English | Español | తెలుగు`) Visit & Sliding-Fee Prep Sheet** and single-clinic referral cards.
* **Zero-PII 2026 Eligibility & Coverage Triage Wizard:** Client-side calculator grounded in the [2026 HHS Federal Poverty Guidelines](https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines) ($15,960/yr for 1 person; +$5,680 per additional member) and March 2026 Texas HHSC income thresholds ([Healthy Texas Women](https://www.healthytexaswomen.org/healthcare-programs/healthy-texas-women/htw-who-can-apply), [Texas FPP](https://www.healthytexaswomen.org/healthcare-programs/family-planning-program/fpp-who-can-apply), [Medicaid for Pregnant Women / CHIP Perinatal](https://www.hhs.texas.gov/services/health/medicaid-chip/medicaid-chip-programs-services/medicaid-pregnant-women-chip-perinatal), [Texas CIHCP](https://www.hhs.texas.gov/services/health/county-indigent-health-care-program), [Lilly Insulin Value Program](https://insulins.lilly.com/lilly-insulin-value-program), and [NovoCare PAP](https://www.novocare.com/diabetes/help-with-costs/pap.html)).

### 2.3 Statewide 58-County CDC PLACES Epidemiological Analysis
County-level crude adult prevalence estimates were programmatically extracted from the [CDC PLACES Texas County GIS API](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX) (`access2_crudeprev`, `diabetes_crudeprev`, `bphigh_crudeprev`, `obesity_crudeprev`, `chd_crudeprev`, `stroke_crudeprev`) for all **58 unique Texas counties** in LoneStar CareMap (`Nacogdoches / Angelina Area` mapped to `Nacogdoches County`). An unweighted **CKM Composite Index** was computed as the mean of diabetes, hypertension, obesity, CHD, and stroke crude prevalence. Group comparisons between zero-hospital deserts (*n* = 14) and hospital-served counties (*n* = 44) used two-sided Welch's *t*-tests and Mann-Whitney *U* tests (`scipy.stats`, α = 0.05); ecological associations were evaluated via Pearson *r*, Spearman *ρ*, and OLS linear regression.

---

## 3. Results

### 3.1 Statewide Safety-Net Registry Coverage (125 Clinics, 58 Counties, 9 Regions)
LoneStar CareMap v2.4 indexes **125 verified safety-net clinics**—**99 FQHCs (79.2%)**, **15 Rural Health Clinics (12.0%)**, and **11 charity clinics (8.8%)**—alongside **18 verified 340B/free pharmacies**, **7 regional 24/7 Texas LMHAs**, and **2 Texas HHSC maternal coverage programs**. Across the 125 clinics, **46/125 (36.8%)** advertise extended evening, Saturday, or after-hours access (**29/125 [23.2%]** explicit Saturday hours), **27/125 (21.6%)** highlight on-site or 340B pharmacy/Rx links, and **60/125 (48.0%)** explicitly note bilingual/multilingual services.

**Table 1. Regional Distribution of LoneStar CareMap v2.4 Clinics and 58-County CDC PLACES CKM Averages**

| Texas Region | Counties (Zero-Hosp Deserts) | Verified Clinics | Avg. Uninsured 18–64 (%) | Avg. Adult Diabetes (%) | Avg. CKM Composite (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| East Texas | 13 (2) | 23 | 16.5% | 14.7% | 20.9% |
| South Texas | 10 (6) | 17 | 39.2% | 18.8% | 21.9% |
| Central Texas | 5 (0) | 16 | 16.2% | 11.6% | 17.2% |
| Coastal Bend & Gulf Coast | 5 (0) | 16 | 19.9% | 14.2% | 19.9% |
| Panhandle & Plains | 13 (4) | 14 | 22.8% | 15.2% | 20.7% |
| North Texas | 4 (0) | 13 | 14.7% | 10.9% | 16.7% |
| Permian Basin & Concho Valley | 4 (0) | 13 | 20.8% | 11.9% | 17.9% |
| West Texas | 3 (2) | 9 | 34.1% | 17.3% | 20.7% |
| Greater Houston | 1 (0) | 4 | 21.3% | 13.2% | 18.4% |
| **Statewide Total / Mean** | **58 (14)** | **125** | **23.2%** | **14.9%** | **20.0%** |

*Source: LoneStar CareMap verified clinic registry (`index.html`) and [CDC PLACES Texas County GIS API](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX).*

### 3.2 Zero-Hospital Desert vs. Hospital-Served CKM Disparities
Across all 58 counties, zero-hospital deserts (*n* = 14) exhibited statistically significantly higher prevalence across every single uninsurance and CKM indicator (Table 2, Figure 2).

**Table 2. County Adult Uninsurance and CKM Burden: Zero-Hospital Deserts vs. Hospital-Served Texas Counties (*n* = 58)**

| CDC PLACES Metric (Crude Adult %) | Zero-Hospital Deserts (*n* = 14) | Hospital-Served (*n* = 44) | Gap (pp) | Welch's *t* *p*-value | Mann-Whitney *U* *p*-value |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Adult Uninsurance (Ages 18–64) | 29.4% | 21.3% | **+8.1** | 0.029 | 0.039 |
| Diagnosed Adult Diabetes | 17.9% | 13.9% | **+4.0** | 0.00023 | 8.3×10⁻⁵ |
| High Blood Pressure (Hypertension) | 39.8% | 35.2% | **+4.6** | 0.0011 | 0.00083 |
| Adult Obesity | 40.5% | 37.5% | **+3.0** | 0.016 | 0.011 |
| Coronary Heart Disease (CHD) | 8.7% | 6.5% | **+2.2** | 4.7×10⁻⁵ | 3.1×10⁻⁵ |
| Stroke | 4.6% | 3.6% | **+1.1** | 0.00011 | 5.0×10⁻⁵ |
| Unweighted CKM Composite Index | 22.3% | 19.3% | **+3.0** | 7.2×10⁻⁵ | 9.3×10⁻⁵ |

*Source: [CDC PLACES Texas County GIS API](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX) (`data/tx_58county_ckm_scorecard_sprint23.json`).*

### 3.3 Ecological Correlation and Extremes
Across all 58 counties, adult uninsurance (18–64) correlated strongly with diagnosed adult diabetes (**Pearson *r* = 0.712, *p* = 3.60×10⁻¹⁰**; **Spearman *ρ* = 0.662, *p* = 1.51×10⁻⁸**), with OLS regression `Diabetes (%) = 0.231 × Uninsured (%) + 9.50` (*R²* = 0.507)—indicating that each +10 percentage-point increase in county uninsurance aligns with +2.31 percentage points higher adult diabetes prevalence. Uninsurance also correlated significantly with the 5-metric CKM Composite Index (**Pearson *r* = 0.448, *p* = 0.00043**). Extreme diabetes burdens clustered in South and West Texas zero-hospital deserts—**Zavala (22.6%)**, **Presidio (22.2%)**, **Zapata (20.8%)**, **Starr (20.0%)**, and **Brooks (19.8%)**—versus urban/suburban benchmarks **Travis (9.0%)**, **Collin (9.5%)**, and **Williamson (9.8%)**, representing a **2.51× diabetes disparity** and **4.31× uninsurance disparity** (Starr 43.5% vs. Collin 10.1%) (Figure 2).

![Figure 2: Statewide 58-County Texas CKM & Uninsurance Disparity Analysis](docs/figures/manuscript_figure_2_v3.png)

---

## 4. Discussion & Limitations

These statewide 58-county results provide quantitative ecological evidence that Texas's zero-hospital rural counties are not merely acute-care deserts—they are simultaneous **cardiometabolic and uninsurance epicenters**. Every measured CKM domain (diabetes, hypertension, obesity, CHD, and stroke) is significantly elevated where local hospital infrastructure is absent, magnifying the urgency of early Stage 1–2 primary care and affordable outpatient pharmacotherapy under the [2026 AHA/ACC CKM Guideline](https://www.tctmd.com/news/ahaacc-release-first-comprehensive-guideline-ckm-syndrome).

By pairing a verified 125-clinic and 18-pharmacy safety-net registry with a zero-PII 2026 eligibility triage wizard, bilingual (`EN | ES`) navigation, and trilingual (`EN | ES | TE`) visit preparation, LoneStar CareMap complements state rural stabilization initiatives including [Texas HB 18](https://www.tha.org/issues/rural-health-care/) and [Texas HHSC Rural Texas Strong](https://pfd.hhs.texas.gov/sites/default/files/documents/rural-hlth-prgm/bdgt-prd-1-rvsd-prjt-narr.pdf).

### Limitations
1. **Ecological Study Design:** County-level CDC PLACES small-area model estimates cannot establish individual-level causal inference and reflect crude rather than age-adjusted prevalence (intentionally retained to capture true local clinical demand in older rural counties).
2. **Geodesic vs. Road-Network Distance:** Client-side Haversine distances provide zero-API privacy but may underestimate drive times across rural West and East Texas highway networks.
3. **Operational Drift:** Clinic hours, sliding-fee policies, and staffing evolve over time; automated CI link checks mitigate broken URLs, but periodic primary-source re-audits remain necessary.

---

## 5. Ethics, Data & Code Availability
All data analyzed in this study are publicly available, aggregate, non-identifiable facility records and federal/state public-health datasets (exempt from IRB human-subjects review; zero PII is collected or transmitted by the web application). All 14 validated JSON datasets, the automated validation suite (`scripts/validate_dataset.py`), Figure 2 generation script, and single-file web application (`index.html`) are maintained in the LoneStar CareMap repository (`v2.4`).

## 6. References
1. U.S. Census Bureau. *Health Insurance Coverage Status and Type by Geography: 2024 ACS*. [ACSBR-024](https://www2.census.gov/library/publications/2025/demo/acsbr-024.pdf).
2. RHT Compass Texas. *Texas Rural Hospital & FQHC Safety-Net Landscape* (Oct 2026). [rhtcompass.com/tx](https://rhtcompass.com/tx).
3. Texas Organization of Rural & Community Hospitals (TORCH). *Rural Hospital Closures in Texas*. [torchnet.org](https://www.torchnet.org/advocacy--rural-hospital-closure.html).
4. KERA News. *Rural hospital leaders warn lack of support could mean more closures in Texas* (Oct 2025). [kera.org](https://www.kera.org/2025/10/14/rural-hospital-leaders-lack-of-support-local-input-could-mean-more-hospital-closures-in-texas/).
5. Aggarwal R, Ostrominski JW, Vaduganathan M. *Prevalence of Cardiovascular-Kidney-Metabolic Syndrome Stages in US Adults, 2011–2020*. JAMA. 2024. [PMC11079779](https://pmc.ncbi.nlm.nih.gov/articles/PMC11079779/).
6. American Heart Association. *Cardiovascular-Kidney-Metabolic Health: A Presidential Advisory*. [professional.heart.org](https://professional.heart.org/en/science-news/cardiovascular-kidney-metabolic-health-a-presidential-advisory).
7. TCTMD. *AHA/ACC Release First Comprehensive Guideline on CKM Syndrome* (June 2026). [tctmd.com](https://www.tctmd.com/news/ahaacc-release-first-comprehensive-guideline-ckm-syndrome).
8. CDC PLACES. *County Data (GIS Friendly Format) — Texas*. [data.cdc.gov](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX).
9. U.S. Department of Health and Human Services (HHS ASPE). *2026 Poverty Guidelines*. [aspe.hhs.gov](https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines).
10. Texas Hospital Association. *Rural Health Care & Texas HB 18*. [tha.org](https://www.tha.org/issues/rural-health-care/).
11. Texas HHSC. *Rural Texas Strong Project Narrative* (Jan 2026). [pfd.hhs.texas.gov](https://pfd.hhs.texas.gov/sites/default/files/documents/rural-hlth-prgm/bdgt-prd-1-rvsd-prjt-narr.pdf).
12. HRSA Office of Pharmacy Affairs. *340B Drug Pricing Program*. [hrsa.gov/opa](https://www.hrsa.gov/opa).
---

## Version 4.0 Year-End Update — 155-Clinic / 74-County Statewide Directory, 69-County CDC PLACES Cohort & Automated E2E CI (December 25, 2026 — LoneStar CareMap v3.3.0)

### Expanded Statewide Safety-Net Scope (74 Unique Texas Counties & 9 Regions)
Through Sprints 25–30, LoneStar CareMap expanded from 125 to **155 verified safety-net clinics**—**121 FQHCs (78.1%)**, **19 Rural Health Clinics (12.3%)**, and **15 charity clinics (9.7%)**—spanning **74 unique Texas counties across all 9 Texas regions**, alongside **18 verified 340B/free pharmacies**, **7 regional 24/7 Texas LMHAs**, **2 Texas HHSC maternal coverage programs**, a zero-PII 2026 Eligibility Triage Wizard, a zero-PII bilingual (EN | ES) **340B & Sliding-Fee CKM Medication Cost Estimator**, and a print-ready 1-page bilingual waiting-room QR flyer (`docs/LONESTAR_CAREMAP_WAITING_ROOM_FLYER_BILINGUAL.pdf`). Across the 155 verified clinics, **77/155 (49.7%)** offer extended/evening/walk-in/Saturday hours (**31/155 [20.0%]** explicit Saturday hours), **35/155 (22.6%)** advertise on-site or 340B pharmacy access, and **75/155 (48.4%)** are bilingual-tagged.

### 69-County CDC PLACES CKM & Uninsurance Analysis
Expanding the live [CDC PLACES Texas County GIS API](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX) scorecard from 58 to **69 Texas counties** (16 zero-hospital deserts vs. 53 hospital-served counties) strengthened the ecological association between adult uninsurance (18–64) and diagnosed adult diabetes to **Pearson r = 0.727 (p = 1.53e-12)**, **Spearman rho = 0.677 (p = 1.72e-10)**, and **OLS Diabetes (%) = 0.236 * Uninsured (%) + 9.47 (R² = 0.528)**. Every CKM and uninsurance metric remained statistically significantly elevated in zero-hospital deserts (Welch *p* < 0.05): Adult Uninsurance 28.3% vs. 21.6% (+6.7 pp, *p* = 0.044), Diagnosed Diabetes 17.6% vs. 14.1% (+3.5 pp, *p* = 0.00027), Hypertension 39.9% vs. 35.6% (+4.3 pp, *p* = 0.00049), Obesity 40.0% vs. 37.4% (+2.6 pp, *p* = 0.025), CHD 8.7% vs. 6.6% (+2.0 pp, *p* = 1.50e-5), Stroke 4.6% vs. 3.6% (+1.0 pp, *p* = 4.79e-5), and CKM Composite Index 22.2% vs. 19.5% (+2.7 pp, *p* = 4.86e-5). **Dimmit County** (South Texas) recorded the highest burden across all 69 counties (23.4% diabetes, 41.1% uninsured, 25.6% CKM composite). See `docs/figures/manuscript_figure_3_v4.png`.

### Automated Verification & End-to-End CI Regression Suite
GitHub Actions CI (`.github/workflows/validate.yml`) now enforces both `python3 scripts/validate_dataset.py` (**18 JSON files, 353 records, 0 errors**) and `python3 scripts/test_e2e_dom.py` (6 automated headless-Chromium DOM regression checks covering zero runtime errors, 155 clinic cards, region filtering, EN/ES localization, 69-county scorecard rendering, and Tab 4 interactive tools).


---
## Version 5.0 Cohort Update (Sprint 34 — v4.0.0 GA, 81-County / 167-Clinic Cohort)
- **Directory Scope:** 167 verified safety-net clinics (126 FQHCs [75.4%], 24 Rural Health Clinics [14.4%], 17 Charity Clinics [10.2%]) across 81 unique Texas counties and 9 regions, paired with 18 verified 340B pharmacies, 7 regional 24/7 LMHAs, 2 Texas HHSC maternal coverage programs, and 18 verified rural medical transportation (Medicaid MTP + 11 demand-response transit districts), mobile/telehealth, and CHW/Promotora lifelines (79 clinic-card ride badges).
- **81-County CDC PLACES Statistical Analysis (19 Zero-Hospital Deserts vs. 62 Hospital-Served Counties):**
  - Uninsured (18–64): 26.56% vs. 21.67% (+4.89 pp, Welch t = 1.735, p = 0.095448)
  - Diagnosed Diabetes: 17.31% vs. 14.23% (+3.07 pp, Welch t = 3.778, p = 0.000822)
  - Hypertension: 39.96% vs. 35.68% (+4.28 pp, Welch t = 3.61, p = 0.001238)
  - Obesity: 39.39% vs. 37.35% (+2.04 pp, Welch t = 2.041, p = 0.050159)
  - Coronary Heart Disease (CHD): 8.62% vs. 6.67% (+1.95 pp, Welch t = 4.482, p = 0.000134)
  - Stroke: 4.56% vs. 3.65% (+0.91 pp, Welch t = 4.151, p = 0.00031)
  - CKM Composite Index: 21.96% vs. 19.51% (+2.45 pp, Welch t = 4.179, p = 0.000246)
- **Ecological Regression (n = 81):** Uninsurance vs. Diabetes Pearson r = 0.6958 (p = 5.588e-13), Spearman rho = 0.6611 (p = 1.853e-11), OLS Diabetes = 0.2322 * Uninsured + 9.6551 (R² = 0.4842). Uninsurance vs. CKM Composite Pearson r = 0.4490 (p = 2.617e-05), R² = 0.2016.
- **Publication Figure 4:** `docs/figures/manuscript_figure_4_v5.png` (300 DPI two-panel figure).

---

## Version 6.0 Addendum (Sprint 43 — v5.0.0 GA Phase 11 Complete & Figure 5)

**Multi-Layer Equity Architecture (Phases 10–11):** Building on 81/81-county [CDC PLACES Texas County GIS API](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX) parity across all **167 verified safety-net clinics** (126 FQHCs [75.4%], 24 Rural Health Clinics [14.4%], 17 charity clinics [10.2%]) and **19 zero-hospital deserts**, LoneStar CareMap `v5.0.0` GA integrates **87 verified statewide and regional equity lifelines** across 9 non-clinic domains: 18 340B/free pharmacies, 18 rural transit/telehealth/CHW lifelines (with 79 live clinic-card ride badges), 15 pediatric/dental/vision programs, 8 rural maternal/OB-GYN desert lifelines, 7 regional 24/7 LMHAs, 7 Migrant & Seasonal Agricultural Worker (MSAW) health and heat/pesticide safety lifelines, 6 disaster/STEAR/CKM continuity lifelines, 6 veterans/rural older adults (28 Texas AAAs & HICAP)/caregiver lifelines, and 2 Texas HHSC maternal coverage programs.

**Policy Decision-Support & Offline Zero-PII Tools:** Phase 10–11 engineering added an interactive **Weighted 81-County Gap-Priority Policy Scorer** (0–100 scale: 8 Critical [>=70], 14 High [50–69.9], 59 Moderate [<50]; Top 3: Zavala 88.0, Zapata 86.5, Willacy 83.3), a **Side-by-Side County Comparison Drawer**, a **Zero-PII Printable Emergency Medical & CKM Wallet Card**, a **Power-Outage CKM Go-Bag Checklist**, and full **Offline-Ready PWA** support (`manifest.webmanifest`, `sw.js` cache `lonestar-caremap-v5.0.0`) for low-connectivity rural clinics.

**Automated Verification & Link-Health Audit v6:** All **28 JSON datasets (674 verified records)** pass `scripts/validate_dataset.py` with **0 errors**, **13/13 headless-Chromium E2E DOM regression tests** pass (`scripts/test_e2e_dom.py`), and Live HTTP Link-Health Audit v6 (`docs/LINK_HEALTH_AUDIT_V6.md`) confirmed **218/220 (99.1%) unique external URLs live (HTTP 2xx/3xx)** with **0 dead 404/410 links** and **0 timeouts** (2 WAF/403 human-accessible official portals).

*Figure 5 (`docs/figures/manuscript_figure_5_v6.png`): Regional safety-net clinic taxonomy, zero-hospital desert counts, and mean Gap-Priority Scores across all 9 Texas regions (Panel A) alongside LoneStar CareMap v5.0.0 GA's 9-domain multi-layer equity architecture (Panel B).*


## v6.0.0 GA Milestone (Sprint 47 — Phase 12 Finale, December 26, 2026)

- **Statewide Scale:** **206 verified Texas safety-net clinics** across **102 unique Texas counties (40.2% of Texas's 254 counties)** and **9 regions**, including **23 zero-hospital desert counties** (+87 verified multi-layer equity lifelines across 340B pharmacy, LMHA crisis, maternal/OB-GYN, pediatric/dental/vision, rural transit/telehealth/CHW, disaster/STEAR, MSAW farmworker, and veterans/AAA/caregiver domains).
- **102-County CDC PLACES CKM Disparities (23 Zero-Hospital Deserts vs. 79 Hospital-Served Counties):**
  - CKM Composite Index: **22.04% vs. 19.65%** (+2.39 pp, Welch *p* = 2.35e-5)
  - Diagnosed Adult Diabetes: **17.17% vs. 14.25%** (+2.92 pp, Welch *p* = 0.00015)
  - Adult Hypertension: **40.53% vs. 36.05%** (+4.48 pp, Welch *p* = 0.00015)
  - Coronary Heart Disease: **8.69% vs. 6.81%** (+1.88 pp, Welch *p* = 1.48e-5)
  - Stroke: **4.61% vs. 3.72%** (+0.90 pp, Welch *p* = 3.72e-5)
- **Live HTTP Link-Health Audit v7 (`docs/LINK_HEALTH_AUDIT_V7.md`):** **248/250 unique external URLs live (99.2% HTTP 2xx/3xx)**, 2 WAF-protected official portals, **0 dead 404/410 links**, **0 timeouts**.
- **Publication Figure 6:** `docs/figures/manuscript_figure_6_v6.png` (300 DPI).
- **Automated QA Gate:** 37 JSON files / 1,283 records (0 validator errors) | 13/13 headless-Chromium E2E DOM tests passing | PWA cache `lonestar-caremap-v6.0.0`.


## v7.0.0 GA Statewide 50%+ Milestone Update (Sprint 52, December 26, 2026)
- **Statewide Scale:** **252 verified safety-net clinics** across **130 unique Texas counties (51.2% of Texas's 254 counties)** and **24 zero-hospital care deserts** (including Shelby County added as Desert #24).
- **130-County [CDC PLACES](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX) Disparity Analysis:** Across 24 zero-hospital deserts vs. 106 hospital-served counties, CKM Composite Index is **22.07% vs. 19.79%** (Welch p = 2.02e-05), Diabetes p = 8.21e-05, Hypertension p = 2.03e-04, and uninsured-to-diabetes correlation r = 0.633.
- **Link-Health Audit v8:** 270/275 unique URLs (98.2%) HTTP 2xx/3xx live across 49 JSON files (4 WAF-protected, 0 dead 404/410 links). See `docs/LINK_HEALTH_AUDIT_V8.md` and `docs/figures/manuscript_figure_7_v7.png`.


## v8.0.0 GA Statewide 60%+ Milestone Update (Sprint 57, December 26, 2026)
- **Statewide Scale:** **290 verified safety-net clinics** across **157 unique Texas counties (61.8% of Texas's 254 counties)** and **27 zero-hospital care deserts** (including Robertson, Lee, and Milam counties added as Deserts #25–#27).
- **157-County [CDC PLACES](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX) Disparity Analysis:** Across 27 zero-hospital deserts vs. 130 hospital-served counties, CKM Composite Index is **21.98% vs. 19.91%** (Welch p = 1.14e-05), Diabetes p = 8.27e-05, Hypertension p = 1.08e-04, and uninsured-to-diabetes correlation r = 0.602.
- **Link-Health Audit v9:** 294/298 unique URLs (98.7%) HTTP 2xx/3xx live across 61 JSON files (4 WAF-protected, 0 dead 404/410 links). See `docs/LINK_HEALTH_AUDIT_V9.md` and `docs/figures/manuscript_figure_8_v8.png`.
