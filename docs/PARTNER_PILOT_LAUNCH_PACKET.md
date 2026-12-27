# LoneStar CareMap (`v5.0.0` GA) — Community Partner Pilot Launch Packet

**Status:** Draft-Only Launch Packet (Never Auto-Send Without Explicit Review)  
**Platform Version:** `v5.0.0` GA (28 JSON datasets, 674 verified records, 167 clinics across 81 TX counties, 218/220 [99.1%] live URLs, 13/13 E2E DOM tests, Zero-PII Offline PWA)  
**Companion Printable Assets:**
- `docs/LONESTAR_CAREMAP_PARTNER_PILOT_KIT.pdf` (1-page Clinic Listing Verification Form & 30-Day Pilot Feedback Checklist)
- `docs/LONESTAR_CAREMAP_WAITING_ROOM_FLYER_BILINGUAL.pdf` (1-page EN | ES Waiting-Room QR Flyer)

## 1. Tier-1 Community Pilot Partner Roster (8 Priority Sites Across 4 Regions)

| Priority Site | County (Region) | Gap-Priority / Access Role | Official Source |
|---|---|---|---|
| **TCH Family Medical Clinic** | Tyler County (East TX) | Rural East TX flagship anchor (Woodville) | [TCH Family Medical Clinic](https://tchospital.us/services/family-medical-clinic/) |
| **East Texas Community Health Services (ETCHS — Lufkin)** | Angelina County (East TX) | Deep East TX FQHC sliding-fee & diabetes hub | [ETCHS Lufkin](https://www.etchc.com/locations/lakeview-community-clinic-sayers/) |
| **Indian Doctors Charity Clinic (IDCC)** | Harris County (Greater Houston) | Urban uninsured charity clinic & South Asian/multilingual care | [Indian Doctors Charity Clinic](https://www.idcccharityclinic.org/) |
| **HOPE Clinic (Alief)** | Harris County (Greater Houston) | Multilingual FQHC & on-site 340B pharmacy | [HOPE Clinic](https://www.hopechc.org/) |
| **Vida Y Salud — Crystal City Main Clinic** | Zavala County (South TX) | #1 Gap-Priority County (88.0, 0-Hospital Desert, 42.4% uninsured) | [Vida Y Salud](https://www.vidaysalud.org/locations) |
| **Gateway CHC — Zapata Clinic** | Zapata County (South TX) | #2 Gap-Priority County (86.5, 0-Hospital Desert, next-day 340B Rx) | [Gateway Zapata](https://gatewaychc.com/zapata-clinic/) |
| **PCHS — Presidio County Medical Clinic & Pharmacy** | Presidio County (West TX) | #4 Gap-Priority County (79.6, 0-Hospital Desert, evening/Sat hours) | [PCHS Presidio](https://www.pchsmedclinic.org/contact) |
| **Davis Mountain Clinic (Fort Davis)** | Jeff Davis County (West TX) | #9 Gap-Priority County (68.3, 0-Hospital Desert #18, 50.1% HTN) | [Davis Mountain Clinic](https://davismountainclinic.org/) |

## 2. 30-Day Zero-PII Clinic Pilot Launch Checklist

- **Day 0 (Pre-Launch Verification):**
  - Confirm clinic address, phone, operating hours, sliding-fee rules, and 340B pharmacy link on `docs/LONESTAR_CAREMAP_PARTNER_PILOT_KIT.pdf`.
  - Paste the live Vercel URL QR code into `docs/LONESTAR_CAREMAP_WAITING_ROOM_FLYER_BILINGUAL.pdf` and print 10–20 copies for waiting-room intake desks.
  - Test offline PWA installation ("Add to Home Screen") on one staff tablet or mobile browser in airplane mode.
- **Days 1–14 (Active Intake & CHW Trial):**
  - Front-desk staff and CHWs test three zero-PII tools with consenting patients: (1) Trilingual Visit & Sliding-Fee Prep Sheet (`EN | ES | TE`), (2) 2026 Eligibility Triage Wizard & 340B CKM Medication Cost Estimator, and (3) Printable Emergency Medical & CKM Wallet Card / Disaster STEAR Panel.
  - Log only aggregate, non-PII friction notes (e.g., outdated hours, missing local transit route, Spanish wording tweaks).
- **Days 15–30 (Feedback Loop & Dataset Patch):**
  - Collect the completed 1-page Verification Form (zero patient names, zero PHI/PII).
  - Submit corrections via GitHub Issue or email to patch the corresponding `data/*.json` file, re-run `scripts/validate_dataset.py` + `scripts/test_e2e_dom.py`, and redeploy.

## 3. Draft-Only Partner Outreach Note (Review Before Sending)

> **Subject:** Free, Zero-PII Bilingual Texas Safety-Net Navigator (`LoneStar CareMap v5.0`) — Quick Listing Verification Request  
>
> Hello [Clinic Director / Community Health Lead],  
>
> I'm Dhruv Gambhirrao, a student researcher at the Texas Academy of Mathematics and Science (UNT), and I built **LoneStar CareMap**—a free, open-source, zero-PII web app that helps uninsured and rural Texans find verified sliding-fee clinics, 340B pharmacies, medical transportation, and multilingual (English/Spanish/Telugu) visit prep checklists across 81 Texas counties.  
>
> Your clinic is currently featured in our verified directory, and I'd love to send over a 1-page listing verification sheet (plus a free bilingual waiting-room QR flyer) to confirm your hours, sliding-fee details, and phone lines are 100% up to date. No patient data is ever collected or stored.  
>
> Would you be open to a quick 2-minute listing check?  
>
> Warm regards,  
> Dhruv Gambhirrao  
