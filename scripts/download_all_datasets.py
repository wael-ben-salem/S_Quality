#!/usr/bin/env python3
"""
S-Quality - Industrial Dataset Downloader (FINAL VERSION)

✔ Kaggle datasets
✔ GitHub datasets
✔ UCI datasets
✔ NASA datasets
✔ BIM IFC samples
✔ Auto structure + manifest

Usage:
    python scripts/download_datasets.py
"""

import os
import json
import time
import shutil
import subprocess
import requests
import zipfile
import io
import urllib.parse
from pathlib import Path

# ============================================================
# BASE STRUCTURE
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

RAW = DATA_DIR / "raw"
EXTERNAL = DATA_DIR / "external"
STANDARDS = DATA_DIR / "standards"
CATALOG = DATA_DIR / "catalog"

for p in [RAW, EXTERNAL, STANDARDS, CATALOG]:
    p.mkdir(parents=True, exist_ok=True)

# ============================================================
# UTILITIES
# ============================================================

def run_cmd(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, check=True)
        if r.stdout:
            print(r.stdout.strip())
        return r
    except subprocess.CalledProcessError as e:
        print("❌ Command failed:", " ".join(cmd))
        if e.stdout:
            print("stdout:", e.stdout)
        if e.stderr:
            print("stderr:", e.stderr)
        return None


MAX_RETRIES = 3
RETRY_DELAY = 5


def is_command_available(cmd):
    return shutil.which(cmd) is not None


def kaggle_download(dataset, folder):
    print(f"\n📦 Kaggle: {dataset}")
    if not is_command_available("kaggle"):
        print("⚠️ 'kaggle' CLI not found - skipping. Install CLI and authenticate to enable kaggle downloads.")
        return False

    target = RAW / folder
    target.mkdir(parents=True, exist_ok=True)

    for attempt in range(1, MAX_RETRIES + 1):
        result = run_cmd([
            "kaggle", "datasets", "download",
            "-d", dataset,
            "-p", str(target),
            "--unzip"
        ])

        if result is not None:
            return True

        print(f"Retry {attempt}/{MAX_RETRIES} in {RETRY_DELAY} seconds...")
        time.sleep(RETRY_DELAY)

    return False


def _extract_zip_to_target(zip_path, target):
    try:
        with zipfile.ZipFile(zip_path, 'r') as z:
            z.extractall(target)
        return True
    except Exception as e:
        print('❌ Zip extraction failed:', e)
        return False


def _download_github_archive(repo_url, target):
    parsed = urllib.parse.urlparse(repo_url)
    path = parsed.path.rstrip('/')
    # try main then master
    for branch in ("main", "master"):
        archive_url = f"https://github.com{path}/archive/refs/heads/{branch}.zip"
        tmp_zip = target.with_suffix('.zip')
        ok = download_file(archive_url, tmp_zip)
        if ok:
            target.mkdir(parents=True, exist_ok=True)
            if _extract_zip_to_target(tmp_zip, target):
                try:
                    tmp_zip.unlink()
                except Exception:
                    pass
                return True

    return False


def github_clone(repo, folder):
    print(f"\n📦 GitHub: {repo}")
    target = EXTERNAL / folder

    if target.exists():
        shutil.rmtree(target)

    if is_command_available("git"):
        for attempt in range(1, MAX_RETRIES + 1):
            result = run_cmd(["git", "clone", repo, str(target)])
            if result is not None:
                return True
            print(f"Retry {attempt}/{MAX_RETRIES} in {RETRY_DELAY} seconds...")
            time.sleep(RETRY_DELAY)
        # fallthrough to zip fallback

    print("⚠️ 'git' not available or clone failed - attempting archive download fallback")
    return _download_github_archive(repo, target)


def download_file(url, path):
    print(f"\n🌐 Download: {url}")
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            with requests.get(url, stream=True, timeout=60) as r:
                r.raise_for_status()
                path_parent = Path(path).parent
                path_parent.mkdir(parents=True, exist_ok=True)
                with open(path, 'wb') as f:
                    for chunk in r.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)
            return True
        except Exception as e:
            print(f"❌ Failed (attempt {attempt}):", e)
            if attempt < MAX_RETRIES:
                backoff = RETRY_DELAY * attempt
                print(f"Retrying in {backoff} seconds...")
                time.sleep(backoff)
            else:
                return False

# ============================================================
# DATASETS CONFIG
# ============================================================

DATASETS = {

    # ================= QUALITY =================
    "quality": [
        "ngshiheng/manufacturing-quality-control-data"
    ],

    # ================= MAINTENANCE =================
    "maintenance": [
        "shivamb/machine-predictive-maintenance-classification",
        "behrad3d/nasa-cmaps"
    ],

    # ================= SECOM =================
    "secom": {
        "uci": "https://archive.ics.uci.edu/static/public/179/secom.zip"
    },

    # ================= VISION =================
    "vision": [
        "arunrk7/surface-crack-detection",
        "mhskjelvareid/dagm-2007-dataset"
    ],

    # ================= NLP =================
    "nlp": [
        "promptcloudhq/incident-management",
        "suraj520/customer-support-ticket-dataset"
    ]
}

# ================= GITHUB DATASETS =================

GITHUB = {
    "quality_spc": "https://github.com/Andrei-Sumin/Statistical-Process-Control-for-Quality-Monitoring",
    "quality_inspection": "https://github.com/RajdeepBiswas/Manufacturing-Quality-Inspection",
    "neu_defect": "https://github.com/siddhartamukherjee/NEU-DET-Steel-Surface-Defect-Detection",
    "kolektor": "https://github.com/Necolizer/Anomaly-Detection-Using-KolektorSDD-Dataset",
    "pcb": "https://github.com/tangsanli5201/DeepPCB",
    "magnetic_tile": "https://github.com/abin24/Magnetic-tile-defect-datasets.",
    "nasa_lessons": "https://github.com/NASADatanauts/llis_topicModel",
    "ifc_samples": "https://github.com/buildingSMART/Sample-Test-Files"
}

# ================= NASA FILES =================

NASA_FILES = {
    "failures": "https://data.nasa.gov/api/views/2j8f-g7ji/rows.csv",
    "cbm": "https://data.nasa.gov/api/views/7y9m-2xv7/rows.csv"
}

# ============================================================
# DOWNLOAD PIPELINE
# ============================================================

def download_all():

    success = 0
    failed = 0
    manifest = {}

    print("\n🚀 S-QUALITY DATASET DOWNLOAD START\n")

    # ---------- Kaggle ----------
    for cat, items in DATASETS.items():

        if cat == "secom":
            continue
        manifest[cat] = []

        target_dir = RAW / cat
        already = target_dir.exists() and any(target_dir.iterdir())

        for ds in items:
            if already:
                print(f"⚠️ Skipping Kaggle {ds}: target {target_dir} already exists")
                manifest[cat].append({"dataset": ds, "status": "skipped", "path": str(target_dir)})
                success += 1
                continue

            ok = kaggle_download(ds, cat)

            if ok:
                manifest[cat].append({"dataset": ds, "status": "downloaded", "path": str(target_dir)})
                success += 1
            else:
                manifest[cat].append({"dataset": ds, "status": "failed"})
                failed += 1

            time.sleep(1)

    # ---------- SECOM ----------
    print("\n🔬 SECOM UCI")
    secom_path = RAW / "secom.zip"
    if secom_path.exists():
        print(f"⚠️ SECOM already present at {secom_path}, skipping")
        manifest["secom"] = [{"source": DATASETS["secom"]["uci"], "status": "skipped", "path": str(secom_path)}]
        success += 1
    else:
        ok = download_file(DATASETS["secom"]["uci"], secom_path)

        if ok:
            manifest["secom"] = [{"source": DATASETS["secom"]["uci"], "status": "downloaded", "path": str(secom_path)}]
            success += 1
        else:
            manifest["secom"] = [{"source": DATASETS["secom"]["uci"], "status": "failed"}]
            failed += 1

    # ---------- GitHub ----------
    print("\n🐙 GITHUB DATASETS")

    for name, repo in GITHUB.items():
        target = EXTERNAL / name
        if target.exists() and any(target.iterdir()):
            print(f"⚠️ GitHub {name} already present at {target}, skipping")
            manifest[name] = {"repo": repo, "status": "skipped", "path": str(target)}
            success += 1
            continue

        ok = github_clone(repo, name)

        if ok:
            manifest[name] = {"repo": repo, "status": "downloaded", "path": str(target)}
            success += 1
        else:
            manifest[name] = {"repo": repo, "status": "failed"}
            failed += 1

        time.sleep(1)

    # ---------- NASA ----------
    print("\n🚀 NASA DATASETS")

    nasa_dir = RAW / "nasa"
    nasa_dir.mkdir(parents=True, exist_ok=True)

    for name, url in NASA_FILES.items():
        path = nasa_dir / f"{name}.csv"
        ok = download_file(url, path)

        if ok:
            manifest[name] = {"source": url, "status": "downloaded", "path": str(path)}
            success += 1
        else:
            manifest[name] = {"source": url, "status": "failed"}
            failed += 1

    # ---------- Save manifest ----------
    manifest_path = CATALOG / "dataset_manifest.json"
    tmp_manifest = manifest_path.with_suffix('.tmp')
    with open(tmp_manifest, "w") as f:
        json.dump(manifest, f, indent=2)
    try:
        tmp_manifest.replace(manifest_path)
    except Exception:
        shutil.copy(str(tmp_manifest), str(manifest_path))
        try:
            tmp_manifest.unlink()
        except Exception:
            pass

    # ---------- Summary ----------
    print("\n==============================")
    print("📊 DOWNLOAD COMPLETE")
    print("==============================")
    print(f"✔ Success: {success}")
    print(f"❌ Failed: {failed}")
    print(f"📁 Data: {DATA_DIR}")
    print(f"📄 Manifest: {manifest_path}")

# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    download_all()