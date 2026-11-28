import os
from pathlib import Path

APP_NAME = "ABRA FINANCES"
VERSION = "4.1"
COMPANY = "SAVVY SOFT"

BASE_DIR = Path.home() / "Documents" / "ABRA"
DB_PATH = BASE_DIR / "data.db"
BACKUP_DIR = BASE_DIR / "backups"
LICENSE_FILE = BASE_DIR / "license.json"

# --- NO SECRET IN THIS FILE ANYMORE ---
# SECRET lives ONLY in:
# 1. GitHub Secrets (name: ABRA_SECRET) - for building the EXE
# 2. Your private keygen.py on YOUR PC only - for making keys
# license_manager.py reads it with: os.environ.get("ABRA_SECRET")
# Never put the real secret here, or in any file you push to GitHub.

def ensure_dirs():
    BASE_DIR.mkdir(parents=True, exist_ok=True)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
