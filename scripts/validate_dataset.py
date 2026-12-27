#!/usr/bin/env python3
"""Automated schema, duplicate, and URL validator for LoneStar CareMap v1.0."""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
INDEX_HTML = os.path.join(ROOT, "index.html")

errors = []

def check_url(val, ctx):
    if not isinstance(val, str) or not re.match(r'^https?://\S+$', val.strip()):
        errors.append(f"Invalid URL in {ctx}: {val!r}")

# Validate all JSON files under data/
json_files = sorted(f for f in os.listdir(DATA_DIR) if f.endswith(".json"))
total_json_records = 0
for fname in json_files:
    fpath = os.path.join(DATA_DIR, fname)
    try:
        with open(fpath, "r", encoding="utf-8") as f:
            obj = json.load(f)
    except Exception as e:
        errors.append(f"JSON parse error in {fname}: {e}")
        continue
    # Walk lists of dicts to verify URLs and names
    def scan(node, path):
        global total_json_records
        if isinstance(node, list):
            for idx, item in enumerate(node):
                if isinstance(item, dict):
                    total_json_records += 1
                    if "url" in item:
                        check_url(item["url"], f"{fname}:{path}[{idx}]")
                    if "name" in item and not str(item["name"]).strip():
                        errors.append(f"Empty name in {fname}:{path}[{idx}]")
                else:
                    scan(item, f"{path}[{idx}]")
        elif isinstance(node, dict):
            for k, v in node.items():
                scan(v, f"{path}.{k}")
    scan(obj, "$")

# Extract embedded arrays from index.html via Node
node_script = """
const fs = require('fs');
const html = fs.readFileSync(process.argv[1], 'utf8');
function extract(varName) {
  const marker = 'const ' + varName + ' = [';
  const start = html.indexOf(marker);
  if (start === -1) return null;
  let i = html.indexOf('[', start), depth = 0, inStr = false, q = '', esc = false;
  for (; i < html.length; i++) {
    const ch = html[i];
    if (inStr) {
      if (esc) esc = false;
      else if (ch === '\\\\') esc = true;
      else if (ch === q) inStr = false;
    } else {
      if (ch === '"' || ch === "'" || ch === '`') { inStr = true; q = ch; }
      else if (ch === '[') depth++;
      else if (ch === ']') { depth--; if (depth === 0) break; }
    }
  }
  return eval('(' + html.slice(html.indexOf('[', start), i + 1) + ')');
}
console.log(JSON.stringify({
  clinics: extract('CLINICS') || [],
  pharmacies: extract('TX_PHARMACIES') || [],
  lmhas: extract('TX_LMHAS') || [],
  maternal: extract('TX_MATERNAL') || [],
  ckmScorecard: extract('TX_CKM_SCORECARD') || [],
  ruralTransit: extract('TX_RURAL_TRANSIT_TELEHEALTH') || []
}));
"""
res = subprocess.run(["node", "-e", node_script, INDEX_HTML], capture_output=True, text=True, check=True)
embedded = json.loads(res.stdout)

clinics = embedded["clinics"]
pharmacies = embedded["pharmacies"]
lmhas = embedded["lmhas"]
maternal = embedded["maternal"]
ckm_scorecard = embedded["ckmScorecard"]
rural_transit = embedded["ruralTransit"]

seen_names = set()
counties = set()
for idx, c in enumerate(clinics):
    name = (c.get("name") or "").strip()
    if not name:
        errors.append(f"Clinic[{idx}] missing name")
    elif name.lower() in seen_names:
        errors.append(f"Duplicate clinic name: {name}")
    seen_names.add(name.lower())
    for req in ("type", "region", "address", "phone", "url"):
        if not str(c.get(req, "")).strip():
            errors.append(f"Clinic '{name}' missing {req}")
    check_url(c.get("url", ""), f"CLINICS[{name}]")
    if c.get("county"):
        counties.add(c["county"].replace(" County", "").strip())

for p in pharmacies:
    check_url(p.get("url", ""), f"TX_PHARMACIES[{p.get('name')}]")
    if p.get("county"):
        counties.add(p["county"].replace(" County", "").strip())

for l in lmhas:
    check_url(l.get("url", ""), f"TX_LMHAS[{l.get('name')}]")
for m in maternal:
    check_url(m.get("url", ""), f"TX_MATERNAL[{m.get('name')}]")
for sc in ckm_scorecard:
    check_url(sc.get("url", ""), f"TX_CKM_SCORECARD[{sc.get('county')}]")
for rt in rural_transit:
    check_url(rt.get("url", ""), f"TX_RURAL_TRANSIT_TELEHEALTH[{rt.get('name')}]")

print(f"Validated {len(json_files)} JSON files ({total_json_records} records)")
print(f"Embedded index.html -> Clinics: {len(clinics)}, 340B Pharmacies: {len(pharmacies)}, LMHAs: {len(lmhas)}, Maternal Programs: {len(maternal)}, CKM Scorecard Counties: {len(ckm_scorecard)}, Rural Transit/Telehealth: {len(rural_transit)}, Unique TX Counties: {len(counties)}")

if errors:
    print("VALIDATION FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print("ALL SCHEMA, DUPLICATE & URL CHECKS PASSED (0 errors).")
