# LoneStar CareMap — Data Dictionary (`v15.0.0` GA)

## 1. Core Geospatial Endpoints (IETF RFC 7946 GeoJSON)
* **`/api/v12/tx_counties_254.geojson`** (`Polygon` / `MultiPolygon` `FeatureCollection`, WGS 84 / CRS84):
  * `fips` (string): 5-digit county FIPS code (`48001`–`48507`, state prefix `48`).
  * `county_name` (string): Official Texas county name.
  * `region` (string): Texas geographic/public-health region.
  * `zero_hospital_desert` (boolean): `true` for the 52 verified zero-hospital desert counties.
  * `verified_clinic_count` (integer): Count of verified FQHCs, RHCs, and charity clinics.
  * `uninsured_rate_pct` (number): County adult uninsured prevalence from [CDC PLACES](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX).
* **`/api/v12/tx_clinics_400.geojson`** (`Point` `FeatureCollection`, `[lon, lat]` 6-decimal precision):
  * `clinic_id`, `name`, `clinic_type` (`FQHC`, `RHC`, `Charity`, `DentalSchool`), `county_fips`, `address`, `phone`, `sliding_fee_available`, `official_url`, `last_verified`.

## 2. Staged Overlay Module Families (`data/*.json` — 66 Staged Modules, Sprints 58–141)
| Domain Category | Representative Staged Modules | Primary Agencies / Sources |
| :--- | :--- | :--- |
| **Statewide Clinics & Deserts** | Regional clinic expansion JSONs (Sprints 58–102) | HRSA, TX DSHS, TORCH, CDC PLACES |
| **Maternal, Pediatric & Nutrition** | `texas_rural_pediatric_perinatal_sprint105.json`, `texas_rural_food_wic_feeding_texas_sprint120.json`, `texas_hhsc_home_visiting_nfp_sprint134.json` | Texas HHSC (CHIP Perinatal, THSteps, WIC, NFP, THV), Feeding Texas |
| **Cancer, HIV, Diabetes & Vaccines** | `texas_rural_cancer_screening_bccs_cprit_sprint104.json`, `texas_dshs_diabetes_prevention_dpp_sprint129.json`, `texas_dshs_thmp_adap_tiap_sprint133.json`, `texas_dshs_tvfc_asn_vaccines_sprint135.json` | Texas HHSC BCCS/MBCC, CPRIT, Texas DSHS (DPP, THMP/ADAP, TVFC, ASN) |
| **Behavioral Health, SUD & Youth** | `texas_hhsc_osar_sud_directory_sprint115.json`, `texas_tcmhcc_tchatt_cpan_peripan_sprint128.json` | Texas HHSC OSAR, 39 LMHAs, `9-8-8`, TCMHCC (TCHATT, CPAN, PeriPAN) |
| **Dental, Pharmacy & Workforce** | `texas_rural_pharmacy_desert_telepharmacy_sprint108.json`, `texas_dental_school_safety_net_sprint118.json`, `texas_rural_workforce_loan_repayment_sprint123.json`, `texas_rural_project_echo_mobile_hubs_sprint124.json` | TSBP §291.121, Cost Plus Drugs, NeedyMeds, 4 TX Dental Schools, THECB PELRP, NHSC, Project ECHO |
| **Senior, Disability, Transit & Legal** | `texas_rural_senior_ltc_pace_aaa_sprint109.json`, `texas_rural_vision_hearing_assistive_sprint114.json`, `texas_rural_legal_aid_mlp_sprint119.json`, `texas_rural_nemt_txdot_transit_sprint125.json` | HHSC AAA/STAR+PLUS/PACE/STAP/NEMT, TWC OIB, TxDOT 36 Transit Districts, LANWT/LSLA/TRLA |
| **Emergency, Trauma & Utility** | `texas_disaster_medical_shelter_stear_dialysis_sprint110.json`, `texas_dshs_22_rac_trauma_service_areas_sprint140.json`, `texas_puct_critical_care_ceap_utility_sprint141.json` | TDEM STEAR, CMS ESRD Network 14, DSHS 22 RACs (TSAs A–V), PUCT §25.497, TDHCA CEAP |
| **Replication, UX, Screener & CI** | `multistate_replication_blueprint_sprint103.json`, `academic_partner_outreach_kit_sprint106.json`, `open_data_api_geojson_spec_sprint111.json`, `texas_dshs_chw_promotora_network_sprint113.json`, `county_one_pager_template_sprint116.json`, `interactive_eligibility_screener_tree_sprint121.json`, `bilingual_chw_training_workshop_sprint126.json`, `github_actions_link_health_governance_sprint130.json`, `college_application_impact_dossier_sprint131.json`, `public_launch_docs_spec_sprint136.json` | W3C WCAG 2.2, IETF RFC 7946, EQUATOR RECORD, Texas DSHS CHW |
