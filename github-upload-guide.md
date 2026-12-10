# GitHub Upload Guide (Beginner)

## Before you start
1. Create a free account at https://github.com.
2. Re-run the validation on **your own computer** so the log shows your run:
   `python validation/run_validation.py`
3. Do not add passwords, tokens or real personal data to any file.

## Option A – Upload in the browser (easiest)
1. Sign in to GitHub → click **+** (top right) → **New repository**.
2. Repository name: `Digital-Controller-Simulation`.
3. Choose **Public** (or Private if your mentor can be given access).
4. Do **not** tick "Add a README" (you already have one). Click **Create repository**.
5. Click **uploading an existing file**.
6. Open the unzipped `Digital-Controller-Simulation` folder and drag **its contents** (`input`, `output`, `validation`, `documentation`, `README.md`) into the browser window. Folders upload with their structure.
7. Wait until all files are listed. In "Commit changes" type: `Add digital controller specification and validation`.
8. Click **Commit changes**.

## Option B – Command line (Git)
```
cd Digital-Controller-Simulation
git init
git add .
git commit -m "Add digital controller specification and validation"
git branch -M main
git remote add origin https://github.com/<your-username>/Digital-Controller-Simulation.git
git push -u origin main
```
Replace `<your-username>`. GitHub may ask you to sign in or use a personal access token – never store that token in the project.

## After uploading – check
1. Open the repository link in a private/incognito window to confirm it opens.
2. Confirm `README.md` shows on the front page and `output/truth-table.csv` is present.
3. Click `documentation/controller-logic.md` and `validation/validation-log.txt` to confirm they are readable.
4. Copy the repository URL for your submission.
