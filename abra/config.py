import os
from pathlib import Path

APP_NAME = "ABRA FINANCES"
VERSION = "4.1"
COMPANY = "SAVVY SOFT"

BASE_DIR = Path.home() / "Documents" / "ABRA"
DB_PATH = BASE_DIR / "data.db"
BACKUP_DIR = BASE_DIR / "backups"
LICENSE_FILE = BASE_DIR / "license.json"

try:
    from abra._secret import SECRET
except ImportError:
    SECRET = os.environ.get("ABRA_SECRET", "CHANGE-ME-ON-BUILD")


def ensure_dirs():
    BASE_DIR.mkdir(parents=True, exist_ok=True)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    
