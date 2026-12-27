# LoneStar CareMap — Live HTTP Link-Health Audit v8 (v7.0.0 GA)

- **Audit Date:** 2026-12-26
- **Dataset Scope:** 49 JSON files, 275 unique external URLs
- **Live (HTTP 2xx/3xx):** 270/275 (98.2%)
- **WAF / Bot-Protected (HTTP 403/406/429/503):** 4
- **Dead (HTTP 404/410):** 0
- **Other / Network Errors:** 1

## WAF / Bot-Protected URLs
- `503` — https://goodsamfbg.org/mobile/0007.html
- `503` — https://mchb.hrsa.gov/programs-impact/national-maternal-mental-health-hotline
- `403` — https://www.coastalhw.org/location-hours
- `403` — https://www.coastalhw.org/location-hours/contact-us

## Flagged URLs
- `0` (ERR:TimeoutError) — https://npin.cdc.gov/organization/community-health-center-lubbock-4
