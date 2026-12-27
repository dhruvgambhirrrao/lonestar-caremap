# LoneStar CareMap — Live HTTP Link-Health Audit v7 (v6.0.0 GA)

- **Audit Date:** December 26, 2026
- **Release:** `v6.0.0` GA (Sprint 47 — Phase 12 Finale)
- **Scope:** All 37 JSON datasets in `data/*.json` (206 verified clinics, 102 Texas counties, 23 zero-hospital deserts, 87 multi-layer equity lifelines)
- **Unique External URLs Audited:** 250
- **HTTP 2xx/3xx Live:** **248/250 (99.2%)**
- **WAF / Bot-Protected Official Portals (403):** 2 (`coastalhw.org` — official Galveston County Health District FQHC portal)
- **Dead Links (HTTP 404/410):** **0**
- **Timeouts / Connection Errors:** **0**

## WAF-Protected Official Portals (Verified Active)
- `403` — https://www.coastalhw.org/location-hours
- `403` — https://www.coastalhw.org/location-hours/contact-us
