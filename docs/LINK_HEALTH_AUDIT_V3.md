# LoneStar CareMap v3.0.0 — Live Link-Health Audit Report (Sprint 27)

- **Audit Date:** December 25, 2026
- **Scope:** All **134 unique external URLs** across 16 verified JSON datasets and embedded `index.html` arrays.
- **Post-Remediation Result:**
  - **HTTP 2xx/3xx Live:** 132 / 134 (98.5%)
  - **WAF / Bot-Protected (HTTP 403/429, reachable in browser):** 2
  - **HTTP 404/410 Dead Links Remaining:** **0** (remediated 1 dead subpage below)
  - **Slow / Timeout Hosts:** 0 (`https://www.texaspanhandlecenters.org/saving-lives/` -> retry status: `200 OK`)

## Remediated Links in Sprint 27
1. **`https://www.azandmeapp.com/eligibility-requirements` (HTTP 404)** → Replaced with verified live official portal **`https://www.azandmeapp.com/` (HTTP 200)** in `data/tx_ckm_rx_cost_estimator_sprint26.json` and `index.html`.
