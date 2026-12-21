import os
import sys
import json
import shutil
import sqlite3
import datetime
import webview
from pathlib import Path
from savvy_license import check_license, activate_key, get_machine_id, APP_DATA_DIR

try:
    import savvy_guard
except ImportError:
    savvy_guard = None

APP_NAME = "ABRA FINANCES"
DB_FILE = APP_DATA_DIR / "abra.db"
BACKUP_DIR = APP_DATA_DIR / "backups"

def resource_path(rel_path):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, rel_path)

def init_storage():
    APP_DATA_DIR.mkdir(parents=True, exist_ok=True)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_FILE)
    con.execute("PRAGMA journal_mode=WAL;")
    con.execute("CREATE TABLE IF NOT EXISTS kv_store (k TEXT PRIMARY KEY, v TEXT)")
    con.commit()
    con.close()
    today_bak = BACKUP_DIR / f"abra_auto_{datetime.date.today().isoformat()}.db"
    if DB_FILE.exists() and not today_bak.exists():
        shutil.copy2(DB_FILE, today_bak)
        baks = sorted(BACKUP_DIR.glob("abra_auto_*.db"))
        for old in baks[:-14]:
            old.unlink(missing_ok=True)
            class Api:
    def get_license(self):
        return check_license()

    def activate_license(self, key):
        ok = activate_key(key)
        st = check_license()
        return {"ok": ok, "status": st}

    def get_machine_id(self):
        return get_machine_id()

    def load_all_data(self):
        con = sqlite3.connect(DB_FILE)
        rows = con.execute("SELECT k, v FROM kv_store").fetchall()
        con.close()
        return {k: v for k, v in rows}

    def save_all_data(self, payload_dict):
        con = sqlite3.connect(DB_FILE)
        for k, v in payload_dict.items():
            val = v if isinstance(v, str) else json.dumps(v)
            con.execute("INSERT OR REPLACE INTO kv_store(k, v) VALUES (?, ?)", (str(k), val))
        con.commit()
        con.close()
        return True
            def clear_all_data(self):
        con = sqlite3.connect(DB_FILE)
        con.execute("DELETE FROM kv_store")
        con.commit()
        con.close()
        return True

if __name__ == "__main__":
    if savvy_guard and hasattr(savvy_guard, "verify_integrity"):
        savvy_guard.verify_integrity()
    init_storage()
    api = Api()
    html_file = resource_path("index.html")
    webview.create_window(APP_NAME, url=html_file, js_api=api, width=1280, height=820)
    webview.start()
    
