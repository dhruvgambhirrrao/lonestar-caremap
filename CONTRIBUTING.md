# Contributing to LoneStar CareMap

Thank you for helping keep Texas rural and uninsured healthcare safety-net information accurate, accessible, and free!

## Mandatory Grounding & Verification Rules
1. **Primary-Source URLs Only:** Every new clinic, program, phone number, eligibility threshold, or statutory citation MUST include a live official URL (`.gov`, `.edu`, `.org`, or verified health-system portal). Unverified estimates or dead links will not be merged.
2. **Zero-PII Guardrail:** Never commit personal health information (PHI), patient names, private personal phone numbers, or non-public email addresses. All datasets in `data/` must contain exclusively public institutional and county-level ecological data.
3. **JSON & RFC 7946 GeoJSON Validation:** Before opening a pull request, validate all JSON files locally:
   ```bash
   python3 -c "import glob, json; [json.load(open(f)) for f in sorted(glob.glob('data/*.json'))]; print('OK')"
   ```
4. **Accessibility & Multilingual Integrity:** Any UI or printable template contribution must preserve [W3C WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/) touch targets (`≥24×24 CSS px` minimum) and keep English/Spanish (`EN`/`ES`) labels synchronized.

## Submitting Clinic or Program Corrections
* **Clinic/CHW Maintainers:** Open a GitHub Issue with the clinic name, county FIPS (`48xxx`), updated phone/hours/sliding-fee policy, and official webpage URL.
* **Developers & Researchers:** Fork the repo, add or update the target JSON file in `data/`, update `DATA_DICTIONARY.md` if adding a new schema, and submit a pull request.
