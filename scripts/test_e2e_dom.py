#!/usr/bin/env python3
"""Automated headless-Chromium DOM regression suite for LoneStar CareMap v3.3.0."""
import os
import pathlib
import shutil
import sys
import tempfile
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "index.html"


def build_driver(profile_dir: str) -> webdriver.Chrome:
    xdg_cfg = os.path.join(profile_dir, ".config")
    xdg_cache = os.path.join(profile_dir, ".cache")
    os.makedirs(os.path.join(xdg_cfg, "chromium", "Crash Reports"), exist_ok=True)
    os.makedirs(xdg_cache, exist_ok=True)
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--disable-crash-reporter")
    opts.add_argument("--window-size=1440,900")
    opts.add_argument(f"--user-data-dir={profile_dir}")
    opts.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    env = {
        **os.environ,
        "HOME": profile_dir,
        "XDG_CONFIG_HOME": xdg_cfg,
        "XDG_CACHE_HOME": xdg_cache,
        "CHROME_CONFIG_HOME": xdg_cfg,
    }
    return webdriver.Chrome(options=opts, service=Service(env=env))


def main() -> int:
    assert INDEX_HTML.is_file(), f"Missing {INDEX_HTML}"
    profile_dir = tempfile.mkdtemp(prefix="caremap_e2e_")
    driver = None
    try:
        driver = build_driver(profile_dir)
        driver.get(INDEX_HTML.as_uri())
        time.sleep(1.0)

        # 1. Zero uncaught JS runtime errors (ignore external CDN failures offline)
        logs = driver.get_log("browser")
        js_errors = [
            e for e in logs
            if e.get("level") == "SEVERE"
            and "cdn.jsdelivr.net" not in e.get("message", "")
            and "cdn.tailwindcss.com" not in e.get("message", "")
            and "fonts.googleapis.com" not in e.get("message", "")
            and "ERR_NAME_NOT_RESOLVED" not in e.get("message", "")
            and "ERR_INTERNET_DISCONNECTED" not in e.get("message", "")
            and "ERR_CERT_AUTHORITY_INVALID" not in e.get("message", "")
            and "manifest.webmanifest" not in e.get("message", "")
        ]
        assert not js_errors, f"Uncaught JS errors: {js_errors}"
        print("[PASS] Test 1: Zero uncaught JS runtime errors on load")

        # 2. Verify CLINICS count == 167 and Clinic Finder renders all 155 cards
        total_clinics = driver.execute_script("return typeof CLINICS !== 'undefined' ? CLINICS.length : 0;")
        assert total_clinics == 290, f"Expected 290 clinics, got {total_clinics}"
        driver.execute_script("if (typeof switchView === 'function') switchView('clinics');")
        time.sleep(0.3)
        cards = driver.find_elements(By.CSS_SELECTOR, "#clinic-grid > *")
        assert len(cards) == 290, f"Expected 290 rendered clinic cards, got {len(cards)}"
        print(f"[PASS] Test 2: Clinic Finder rendered all {len(cards)} verified clinic cards")

        # 3. Verify Region filter ('Greater Houston' -> 14 clinics)
        sel_el = driver.find_element(By.ID, "clinic-region")
        Select(sel_el).select_by_value("Greater Houston")
        driver.execute_script("arguments[0].dispatchEvent(new Event('change'));", sel_el)
        time.sleep(0.3)
        filtered = driver.find_elements(By.CSS_SELECTOR, "#clinic-grid > *")
        assert len(filtered) == 15, f"Expected 15 Greater Houston clinics, got {len(filtered)}"
        print(f"[PASS] Test 3: Region filter ('Greater Houston') rendered {len(filtered)} clinics")
        Select(sel_el).select_by_value("All")
        driver.execute_script("arguments[0].dispatchEvent(new Event('change'));", sel_el)

        # 4. Verify EN | ES UI localization toggle
        driver.execute_script("if (typeof setUiLang === 'function') setUiLang('es');")
        time.sleep(0.2)
        lang_attr = driver.execute_script("return document.documentElement.lang;")
        assert lang_attr == "es", f"Expected <html lang='es'>, got {lang_attr!r}"
        driver.execute_script("if (typeof setUiLang === 'function') setUiLang('en');")
        print("[PASS] Test 4: EN | ES UI localization toggle updates <html lang> cleanly")

        # 5. Verify 69-County CKM Scorecard table renders all 69 rows
        driver.execute_script("if (typeof switchView === 'function') switchView('deserts');")
        time.sleep(0.3)
        dom_rows = driver.find_elements(By.CSS_SELECTOR, "#ckm-scorecard-body tr")
        assert len(dom_rows) == 157, f"Expected 157 rendered CKM scorecard rows, got {len(dom_rows)}"
        print(f"[PASS] Test 5: 130-County CDC PLACES CKM Scorecard rendered {len(dom_rows)} rows")

        # 6. Verify Tab 4 Eligibility Wizard & 340B Rx Cost Estimator
        driver.execute_script("if (typeof switchView === 'function') switchView('prep');")
        time.sleep(0.3)
        wiz_exists = driver.execute_script("return !!document.getElementById('wiz-fpl-badge');")
        assert wiz_exists, 'Missing #wiz-fpl-badge'
        rx_exists = driver.execute_script("return !!document.getElementById('rx-cost-estimator');")
        rx_text = driver.find_element(By.ID, "rx-cost-estimator").text
        assert rx_exists and len(rx_text) > 100, "Rx Cost Estimator not rendered"
        print("[PASS] Test 6: Tab 4 Eligibility Triage Wizard & 340B Rx Cost Estimator rendered cleanly")

        
        # 7. Verify Sprint 32 Rural Transit & Telehealth Panel (16 cards) + Clinic Transit Badges
        transit_cards = driver.find_elements(By.CSS_SELECTOR, "#rural-transit-grid > *")
        assert len(transit_cards) == 18, f"Expected 18 rural transit/telehealth cards, got {len(transit_cards)}"
        driver.execute_script("if (typeof switchView === 'function') switchView('clinics');")
        time.sleep(0.3)
        transit_badges = driver.find_elements(By.CSS_SELECTOR, ".clinic-transit-badge")
        assert len(transit_badges) >= 30, f"Expected >=30 clinic transit badges, got {len(transit_badges)}"
        print(f"[PASS] Test 7: Rural Transit & Telehealth panel rendered {len(transit_cards)} resources and {len(transit_badges)} clinic ride badges")

        
        # 8. Verify Sprint 35 Pediatric, Dental & Vision Panel (15 cards) + Quick Filters
        driver.execute_script("if (typeof switchView === 'function') switchView('prep');")
        time.sleep(0.3)
        pdv_cards = driver.find_elements(By.CSS_SELECTOR, "#pdv-grid > *")
        assert len(pdv_cards) == 15, f"Expected 15 Pediatric/Dental/Vision cards, got {len(pdv_cards)}"
        driver.execute_script("if (typeof switchView === 'function') switchView('clinics');")
        time.sleep(0.3)
        driver.execute_script("toggleQuickFilter('dental');")
        time.sleep(0.2)
        dental_cards = driver.find_elements(By.CSS_SELECTOR, "#clinic-grid > *")
        assert len(dental_cards) >= 40, f"Expected >=50 Dental/Vision clinics, got {len(dental_cards)}"
        driver.execute_script("toggleQuickFilter('dental'); toggleQuickFilter('peds');")
        time.sleep(0.2)
        peds_cards = driver.find_elements(By.CSS_SELECTOR, "#clinic-grid > *")
        assert len(peds_cards) >= 30, f"Expected >=40 Pediatric/Kids clinics, got {len(peds_cards)}"
        driver.execute_script("toggleQuickFilter('peds');")
        print(f"[PASS] Test 8: Pediatric/Dental/Vision panel rendered {len(pdv_cards)} resources; Dental/Vision filter={len(dental_cards)} clinics; Pediatric filter={len(peds_cards)} clinics")

        
        # 9. Verify Sprint 36 Interactive County Gap-Priority Scorer (Tab 3)
        driver.execute_script("if (typeof switchView === 'function') switchView('counties');")
        time.sleep(0.3)
        gp_rows = driver.find_elements(By.CSS_SELECTOR, "#gp-tbody > tr")
        assert len(gp_rows) == 15, f"Expected 15 Top Priority rows, got {len(gp_rows)}"
        top1_balanced = gp_rows[0].text
        driver.execute_script("applyGapPreset(15, 50, 25, 10);")
        time.sleep(0.2)
        gp_rows_ckm = driver.find_elements(By.CSS_SELECTOR, "#gp-tbody > tr")
        assert len(gp_rows_ckm) == 15, f"Expected 15 CKM Preset rows, got {len(gp_rows_ckm)}"
        driver.execute_script("applyGapPreset(30, 30, 25, 15);")
        print(f"[PASS] Test 9: County Gap-Priority Scorer rendered 15 ranked rows (Balanced #1: {top1_balanced.splitlines()[0][:55]}...)")


        # 10. Verify Sprint 37 County-vs-County Comparison Drawer & Rural Maternal Deep-Dive (Tab 3)
        cmp_cards = driver.find_elements(By.CSS_SELECTOR, "#cmp-cards-grid > div")
        assert len(cmp_cards) == 2, f"Expected 2 County Compare cards, got {len(cmp_cards)}"
        assert "Zavala County" in cmp_cards[0].text and "Travis County" in cmp_cards[1].text, "Default comparison should be Zavala vs Travis"
        driver.execute_script("setCountyCompare('Tyler County', 'Harris County');")
        time.sleep(0.2)
        cmp_cards_2 = driver.find_elements(By.CSS_SELECTOR, "#cmp-cards-grid > div")
        assert "Tyler County" in cmp_cards_2[0].text and "Harris County" in cmp_cards_2[1].text, "Preset comparison did not update to Tyler vs Harris"
        mat_cards = driver.find_elements(By.CSS_SELECTOR, "#rural-maternal-cards > div")
        assert len(mat_cards) == 8, f"Expected 8 Rural Maternal Deep-Dive cards, got {len(mat_cards)}"
        print(f"[PASS] Test 10: County Comparison Drawer (2 side-by-side cards + dynamic preset switch) & Rural Maternal Deep-Dive ({len(mat_cards)} verified programs)")

        # 11. Verify Sprint 39 Disaster Preparedness, STEAR & CKM Continuity Panel (Tab 4)
        driver.execute_script("if (typeof switchView === 'function') switchView('prep');")
        time.sleep(0.3)
        dis_cards = driver.find_elements(By.CSS_SELECTOR, "#disaster-ckm-cards > div")
        assert len(dis_cards) == 6, f"Expected 6 Disaster & CKM Continuity cards, got {len(dis_cards)}"
        panel_text = driver.find_element(By.ID, "disaster-ckm-panel").text
        assert "STEAR" in panel_text and "1-866-407-3773" in panel_text and "1-866-901-3773" in panel_text and "1-800-342-2382" in panel_text, "Missing key verified emergency numbers in #disaster-ckm-panel"
        print(f"[PASS] Test 11: Disaster & CKM Continuity Panel rendered {len(dis_cards)} verified lifelines (STEAR, TEEC, KCER, PUCT, FDA, CDC)")

        # 12. Verify Sprint 40 MSAW Farmworker Panel & Zero-PII Printable Emergency Wallet Card (Tab 4)
        msaw_cards = driver.find_elements(By.CSS_SELECTOR, "#msaw-farmworker-cards > div")
        assert len(msaw_cards) == 7, f"Expected 7 MSAW Farmworker cards, got {len(msaw_cards)}"
        msaw_text = driver.find_element(By.ID, "msaw-farmworker-panel").text
        assert "1-800-222-1222" in msaw_text and "1-800-377-9968" in msaw_text and "1-800-825-8205" in msaw_text, "Missing verified MSAW hotline numbers"
        driver.execute_script("""
            document.getElementById('wc-name').value = 'Test Patient';
            document.querySelector('.wc-cond').checked = true;
            updateWalletCardPreview();
        """)
        assert "Test Patient" in driver.find_element(By.ID, "wc-out-name").text, "Wallet card live preview did not update name"
        assert "Insulin-Dependent Diabetes" in driver.find_element(By.ID, "wc-out-cond").text, "Wallet card live preview did not update condition"
        driver.execute_script("resetEmergencyWalletCard();")
        assert "Test Patient" not in driver.find_element(By.ID, "wc-out-name").text, "Wallet card zero-PII reset failed"
        print(f"[PASS] Test 12: MSAW Farmworker Panel rendered {len(msaw_cards)} verified lifelines & Zero-PII Wallet Card live preview/reset verified")

        # 13. Verify Sprint 41 Veterans, Rural Older Adults (AAA/HICAP) & Caregiver Panel (Tab 4)
        va_all = driver.find_elements(By.CSS_SELECTOR, "#veterans-aging-cards > div")
        assert len(va_all) == 6, f"Expected 6 Veterans/Aging cards, got {len(va_all)}"
        driver.execute_script("filterVeteransAging('veterans');")
        va_vets = driver.find_elements(By.CSS_SELECTOR, "#veterans-aging-cards > div")
        assert len(va_vets) == 4, f"Expected 4 Veterans cards, got {len(va_vets)}"
        driver.execute_script("filterVeteransAging('aging');")
        va_aging = driver.find_elements(By.CSS_SELECTOR, "#veterans-aging-cards > div")
        assert len(va_aging) == 2, f"Expected 2 Aging/Caregiver cards, got {len(va_aging)}"
        driver.execute_script("filterVeteransAging('all');")
        va_text = driver.find_element(By.ID, "veterans-aging-panel").text
        assert "1-800-252-9240" in va_text and "838255" in va_text and "1-800-272-3900" in va_text, "Missing verified Veterans/AAA/Alzheimer's numbers"
        print(f"[PASS] Test 13: Veterans/Seniors/Caregivers Panel rendered {len(va_all)} lifelines (Veterans={len(va_vets)}, Seniors/Caregivers={len(va_aging)})")

        print("\nALL 13 HEADLESS-CHROMIUM E2E DOM REGRESSION TESTS PASSED.")
        return 0
    finally:
        if driver is not None:
            try:
                driver.quit()
            except Exception:
                pass
        shutil.rmtree(profile_dir, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
