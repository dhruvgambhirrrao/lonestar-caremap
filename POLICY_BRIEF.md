# Bridging the Cardiometabolic Care Gap in Rural & Uninsured Texas: Evidence from LoneStar CareMap

**Author:** Dhruv Gambhirrao (Texas Academy of Mathematics and Science, University of North Texas)  
**Date:** December 24, 2026

## Executive Summary
Texas combines the nation's highest uninsurance rate (16.5%, ~5M residents, #50 nationally) with 75 zero-hospital desert counties out of 254 and 14 rural hospital closures over the past decade (~70% of Texas's 156 rural hospitals have lost services). Under the AHA/ACC Cardiovascular-Kidney-Metabolic (CKM) syndrome framework (Stages 0–4), early Stage 1–2 primary care screening is critical to prevent progression to irreversible cardiovascular and kidney disease. LoneStar CareMap demonstrates a zero-cost civic-health platform unifying 36 verified safety-net clinics across 5 Texas regions, multilingual (English/Spanish/Telugu) intake preparation, and 6 verified Rx/340B programs.

## Key Recommendations
1. Pair Texas House Bill 18 / federal Rural Health Transformation (~$1.4B over 5 years) capital grants with standardized multilingual sliding-fee and 340B navigation tools.
2. Replicate extended-evening, Saturday, and telepsychiatry clinic models (e.g., PCHS Presidio, HCSET Cleveland, Project Vida Dell City) across high-SVI hospital deserts.
3. Co-enroll uninsured Stage 1–2 CKM patients across Healthy Texas Women, County Indigent Health Care (CIHCP), and FQHC sliding-fee tiers during a single intake visit.
4. Publish open, machine-readable JSON directories of verified Texas FQHC/RHC hours, walk-in windows, languages, and 340B pharmacy status.


---

## v2.0.0 Statewide Milestone Update (December 25, 2026)
- **Expanded Verified Safety-Net Directory:** Scaled from 36 initial clinics to **112 verified safety-net clinics across 54 unique Texas counties and 8 regions** (87 FQHCs, 15 Rural Health Clinics, 10 Charity Clinics), alongside **18 verified 340B/free pharmacies**, **7 regional 24/7 Texas LMHAs**, and **2 Texas HHSC maternal coverage programs**.
- **Access Capacity Metrics:** 41/112 (36.6%) offer extended evening or Saturday hours (26/112 [23.2%] open Saturdays), 24/112 (21.4%) connect directly to on-site/340B pharmacy or medication assistance, and 52/112 (46.4%) carry explicit bilingual/multilingual access tags.
- **25-County CDC PLACES CKM Evidence:** Zero-hospital counties (*n* = 7) experience **+11.1 pp higher adult uninsurance** (33.3% vs. 22.2%) and **+3.9 pp higher adult diabetes** (18.5% vs. 14.6%) compared to hospital-served counties (*n* = 18), with adult uninsurance strongly correlated with diagnosed diabetes across all 25 counties (**Pearson *r* = 0.727**).


---

## v3.0.0 Statewide Public Release Milestone (December 25, 2026)

- **Statewide Safety-Net Directory (v3.0.0):** Scaled LoneStar CareMap to **142 source-verified safety-net clinics across 69 unique Texas counties and 9 regions** (111 FQHCs/Mobile FQHCs [78.2%], 17 Rural Health Clinics [12.0%], 14 Charity Clinics [9.9%]), paired with **18 verified 340B/free pharmacies**, **7 regional 24/7 Texas LMHAs**, and **2 Texas HHSC maternal coverage programs**.
- **Operational Access Metrics:** **78/142 (54.9%)** offer extended evening, walk-in, or Saturday hours (**29/142 [20.4%]** explicit Saturday hours), **31/142 (21.8%)** link directly to on-site/340B pharmacy or medication assistance, and **111/142 (78.2%)** carry bilingual/multilingual access tags.
- **58-County CDC PLACES CKM Statistical Evidence:** Across 58 counties from the [CDC PLACES Texas County GIS API](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX), zero-hospital deserts (*n* = 14) exhibit statistically significantly higher burdens than hospital-served counties (*n* = 44) across all 7 metrics (Welch *t* & Mann-Whitney *U*, all *p* < 0.05): Adult Uninsurance **29.4% vs. 21.3% (+8.1 pp, *p* = 0.029)**, Diagnosed Diabetes **17.9% vs. 13.9% (+4.0 pp, *p* = 0.00023)**, Hypertension **39.8% vs. 35.2% (+4.6 pp, *p* = 0.0011)**, Obesity **40.5% vs. 37.5% (+3.0 pp, *p* = 0.016)**, CHD **8.7% vs. 6.5% (+2.2 pp, *p* = 0.000047)**, Stroke **4.6% vs. 3.6% (+1.1 pp, *p* = 0.00011)**, and CKM Composite **22.3% vs. 19.3% (+3.0 pp, *p* = 0.000072)**. Adult uninsurance strongly predicts diagnosed diabetes (**Pearson *r* = 0.712**, *p* = 3.60×10⁻¹⁰; OLS `Diabetes = 0.231 × Uninsured + 9.50`, *R²* = 0.507).
- **2026 Patient Navigation Tools:** Added a zero-PII bilingual (`EN | ES`) **2026 Eligibility & Coverage Triage Wizard** ([HHS ASPE 2026 FPL](https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines)) and **Interactive 340B & Sliding-Fee CKM Medication Cost Estimator** covering Insulin ($35/mo caps across [Lilly](https://insulins.lilly.com/lilly-insulin-value-program), [NovoCare MyInsulinRx](https://www.novocare.com/diabetes/help-with-costs/help-with-insulin-costs/myinsulinrx.html), [Sanofi](https://www.lantus.com/sign-up-for-savings); $0 [NovoCare PAP](https://www.novocare.com/diabetes/help-with-costs/pap.html)), Metformin/ACEi/ARB/Statins ([Walmart $4/$9/$15](https://www.walmart.com/cp/4-prescriptions/1078664)), and SGLT2i ($0 Jardiance via [Boehringer Cares PAP](https://www.boehringer-ingelheim.com/us/about-us/sustainable-development/our-commitment/boehringer-cares-patient-assistance-portal) with a live clinical alert for the May 1, 2026 [AZ&Me](https://www.azandmeapp.com/) Farxiga enrollment closure).
- **Automated QA & Live Link-Health Audit:** 16 JSON files (271 records) pass `scripts/validate_dataset.py` with **0 errors** and **0 dead 404 links** across 134 unique dataset URLs (`docs/LINK_HEALTH_AUDIT_V3.md`).

---

## v5.0.0 GA Statewide & Phase 11 Equity Milestone (December 26, 2026)

- **Statewide Safety-Net & 81-County CKM Parity:** Scaled to **167 source-verified safety-net clinics** (126 FQHCs, 24 RHCs, 17 Charity Clinics) across **81 unique Texas counties and 9 regions**, including **19 zero-hospital deserts**, achieving **100% 81/81-county** [CDC PLACES Texas County GIS API](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX) CKM Scorecard parity (Uninsurance vs. Diagnosed Diabetes **Pearson *r* = 0.6958**, *p* = 5.59×10⁻¹³, OLS *R²* = **0.4842**; Welch *p* < 0.05 across Diabetes, Hypertension, CHD, Stroke, and CKM Composite).
- **Phase 10 Policy & Maternal/Pediatric Access Tools (`v4.1`–`v4.4.0`):** Added **15** Pediatric/Dental/Vision safety-net programs, an interactive **Weighted 81-County Gap-Priority Policy Scorer** (4 weights, 3 presets, CSV export), a **Side-by-Side County Comparison Drawer**, **8** Rural Maternal & OB-GYN Desert lifelines, a printable **Community Partner Pilot Verification Kit** (`docs/LONESTAR_CAREMAP_PARTNER_PILOT_KIT.pdf`), and full offline installable PWA support (`manifest.webmanifest`, `sw.js`).
- **Phase 11 High-Vulnerability Equity & Resilience Layers (`v4.5`–`v5.0.0` GA):**
  - **Disaster Preparedness & CKM Continuity (Sprint 39):** 6 verified Texas lifelines (STEAR Registry, 2-1-1 Texas, FEMA, Critical Care Utility Designation, Emergency Rx Refills, Dialysis/Insulin Continuity) + Zero-PII Chronic-Care Go-Bag Checklist.
  - **Migrant & Seasonal Agricultural Worker (MSAW) Health & Zero-PII Wallet Card (Sprint 40):** 7 verified MSAW/farmworker health and heat-safety lifelines + client-side printable bilingual Zero-PII Emergency Medical & CKM Wallet Card.
  - **Veterans, Rural Older Adults & Caregivers (Sprint 41):** 6 verified Texas lifelines spanning VA Rural Health/Community Care, Texas HHS 28 Area Agencies on Aging (AAAs), HICAP Medicare Counseling, and Lifespan Respite Care.
- **Automated Verification & Live Link-Health Audit v6 (Sprint 42):** All **28 JSON datasets (674 verified records)** pass `scripts/validate_dataset.py` with **0 errors**, **13/13 headless-Chromium E2E DOM regression tests** pass (`scripts/test_e2e_dom.py`), and Live HTTP Link-Health Audit v6 (`docs/LINK_HEALTH_AUDIT_V6.md`) verified **218/220 (99.1%) unique external URLs live (HTTP 2xx/3xx)** with **0 dead 404/410 links** and **0 timeouts** (2 WAF/bot-protected official portals).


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
