# LoneStar CareMap — 48" × 36" Academic Research Poster Blueprint

**Title:** *LoneStar CareMap: Mapping Texas Rural Hospital Deserts, Safety-Net Clinics, and 340B Pharmacy Access to Mitigate Cardiovascular-Kidney-Metabolic (CKM) Disparities*  
**Presenter:** Dhruv Gambhirrao (TAMS / University of North Texas, Class of 2027)  
**Recommended Layout:** 3-Column Landscape (48 in × 36 in), High-Contrast Clinical Teal (`#0f766e`) & Navy (`#0f172a`) Palette

## Column 1 — The Texas Care-Desert & CKM Crisis
* **Headline KPI Callout Strip:**
  * **16.7%** Texas uninsured rate (~5.1M residents; #1 highest in U.S., >2× national 8.0%–8.2% average) — [U.S. Census Bureau ACS 2024](https://www2.census.gov/library/publications/2025/demo/acsbr-024.pdf)
  * **75 of 254** Texas counties have **zero hospitals** — [RHT Compass TX, Oct 2026](https://rhtcompass.com/tx)
  * **26** Texas rural hospital closures since 2010 across 22 communities — [TORCH](https://www.torchnet.org/advocacy--rural-hospital-closure.html)
  * **89.4%** of U.S. adults meet CKM Syndrome Stage 1+ criteria (14.6% advanced Stages 3–4) — [Aggarwal et al., JAMA 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11079779/)
* **Problem Statement:** Rural East Texas (Angelina 14.5%, Sabine 12.4% adult diabetes) and urban uninsured corridors (Harris 21.3% adult uninsurance) face compounding geographic, cost, and language barriers to early CKM screening and medication adherence.

## Column 2 — Platform Architecture & Key Quantitative Findings
* **Central Visual:** Embed `docs/figures/manuscript_figure_1.png` (2-panel bar chart: Regional Clinic vs. 340B Pharmacy Distribution & Facility Taxonomy/Access Attributes).
* **Platform Innovations (v0.9):**
  1. **50 Verified Safety-Net Clinics** (32 FQHCs [64%], 15 RHCs [30%], 3 Charity Clinics [6%]) across **6 Texas regions**.
  2. **18 Verified 340B, Class A & Free Pharmacies** across **10 Texas counties** (combined **36 unique counties**).
  3. **Interactive 6-Region SVG Map & Haversine Distance Sorter** (12 Texas origins; instant `Rx / 340B` and `Walk-In / Extended Hrs` filters).
  4. **Trilingual Visit & Sliding-Fee Prep Sheet** (English, Spanish, Telugu) + 6 verified Texas Rx/coverage programs.
* **Key Dataset Insight:** While **13/50 (26.0%)** clinics offer extended/Saturday/after-hours access, only **8/50 (16.0%)** explicitly advertise on-site/340B pharmacy services—demonstrating why integrating standalone 340B pharmacies is essential for CKM medication adherence.

## Column 3 — Impact, Policy Alignment & Next Steps
* **Policy Alignment:** Supports early CKM Stage 0–2 intervention under the [AHA/ACC CKM Framework](https://professional.heart.org/en/science-news/cardiovascular-kidney-metabolic-health-a-presidential-advisory) and complements Texas's rural health transformation investments ([Texas HHSC Rural Texas Strong](https://pfd.hhs.texas.gov/sites/default/files/documents/rural-hlth-prgm/bdgt-prd-1-rvsd-prjt-narr.pdf); [THA HB 18](https://www.tha.org/issues/rural-health-care/)).
* **QR Code Placement:** Bottom-right box linking to the live public Vercel deployment of LoneStar CareMap (`lonestar-caremap`) for instant live demo by poster judges.
* **Phase 3 Roadmap (Sprints 11–14):** El Paso / Far West & Rio Grande Valley expansion, full Spanish UI translation, automated HRSA data-refresh pipeline, and community clinic pilot feedback.
