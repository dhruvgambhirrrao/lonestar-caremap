# LoneStar CareMap — Texas 254-County Rural & Uninsured Healthcare Access Navigator

**LoneStar CareMap** is an open-source, zero-PII, offline-capable public health geospatial platform mapping healthcare access deserts and verified safety-net pathways across **all 254 Texas counties**.

## Platform Highlights (`v15.0.0` GA Staged)
* **100.0% Statewide Texas Coverage:** All **254 / 254 Texas counties** integrated with [CDC PLACES County Data](https://data.cdc.gov/resource/i46a-9kgh.json?stateabbr=TX).
* **400 Verified Safety-Net Clinics & Access Points** and **52 Verified Zero-Hospital Care Deserts**.
* **31 Specialty, Policy, Workforce & SDOH Overlay Layers:** Covering cancer screening (BCCS/MBCC/CPRIT), maternal/pediatric care (CHIP Perinatal, Texas Health Steps, WIC, NFP, Texas Home Visiting), HIV medication (THMP/ADAP & TIAP-PLUS), free vaccines (TVFC & Adult Safety Net), behavioral health & SUD (39 LMHAs, `9-8-8`, HHSC OSAR, TCHATT, CPAN/PeriPAN), 4 Texas dental schools, telepharmacy & prescription assistance (TSBP §291.121, S.B. 827 insulin cap, Cost Plus Drugs, NeedyMeds), senior long-term care (28 AAAs, STAR+PLUS HCBS, 3 PACE sites), disability/assistive devices (STAP, TWC OIB), transit/NEMT (`877-MED-TRIP`, 36 TxDOT Rural Transit Districts), food security (Feeding Texas 20-Food-Bank Network), civil legal aid MLPs (LANWT, LSLA, TRLA), rural trauma transfer (22 DSHS RACs / TSAs A–V), and disaster/utility medical protections (TDEM STEAR, ESRD Network 14, PUCT Critical Care, TDHCA CEAP).
* **Zero-PII & Offline-First:** 100% client-side eligibility screener, [W3C WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/) mobile targets (`≥24×24px` min / `44×44px` touch target), Cache-First PWA shell, and [IETF RFC 7946](https://geojson.org/) GeoJSON endpoints.
* **4-State South Central Replication Blueprint:** Parameterizable via `config/state_profile.json` for Oklahoma (77 counties), New Mexico (33 counties), Louisiana (64 parishes), and Arkansas (75 counties).

## Architecture Overview
```mermaid
flowchart LR
  A[CDC PLACES API + Primary State/Federal Portals] --> B[Staged Verified JSON Modules data/*.json]
  B --> C[RFC 7946 GeoJSON & Regional Shards <150KB]
  C --> D[WCAG 2.2 AA Static PWA + Zero-PII Client Screener]
  D --> E[Rural Residents, CHWs/Promotoras, Policymakers & Researchers]
```

## Quickstart & Validation
```bash
# Validate all JSON datasets
python3 -c "import glob, json; files=sorted(glob.glob('data/*.json')); [json.load(open(f)) for f in files]; print(f'Validated {len(files)} JSON files!')"

# Serve locally as static site
python3 -m http.server 8000
```

## Documentation & Governance
* See `DATA_DICTIONARY.md` for dataset schemas and RFC 7946 GeoJSON property definitions.
* See `CONTRIBUTING.md` for primary-source verification rules and zero-PII PR guidelines.

## License
Code is dual-licensed under MIT; curated public-health datasets and documentation are released under CC BY 4.0.
