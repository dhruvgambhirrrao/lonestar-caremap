# Deploying LoneStar CareMap v1.0.0 (Private GitHub + Public Vercel)

## Option A: Git Push with Fine-Grained Personal Access Token (PAT)
1. Create a **private** repository named `lonestar-caremap` on GitHub.
2. Push your local `main` branch and `v1.0.0` release tag:
   ```bash
   git remote add origin https://github.com/<your-username>/lonestar-caremap.git
   git push -u origin main --tags
   ```
3. In [Vercel](https://vercel.com/new), import the private `lonestar-caremap` repo, leave Framework Preset as **Other** (static `index.html` + `vercel.json`), and click **Deploy** to get a live public HTTPS URL.

## Option B: Direct Drag-and-Drop Archive
Unzip `lonestar-caremap-v1.0.zip` and upload the folder directly via Vercel CLI (`vercel --prod`) or GitHub's web uploader.

## Pre-Deploy Verification
Run `python3 scripts/validate_dataset.py` to confirm all 64 clinics, 18 pharmacies, 7 LMHAs, and 2 maternal programs pass schema, duplicate, and URL validation with 0 errors.
