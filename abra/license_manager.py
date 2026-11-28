import os
import json
import hmac
import hashlib
import datetime
from pathlib import Path
from abra.config import LICENSE_FILE, BASE_DIR, ensure_dirs

TRIAL_DAYS = 14

# --- SAFE SECRET: Not in code, not in GitHub ---
# Comes from GitHub Secrets during build, or your PC when you make keys.
# Old SAVVY_SECRET from config.py is NOT used anymore.
SECRET = os.environ.get("ABRA_SECRET", "CHANGE-ME-ON-BUILD")
SEAL_FILE = BASE_DIR / ".seal.dat"  # hidden anti-date diary

def _machine_id():
    # Keep your original method - so old Machine IDs don't change
    user = os.environ.get("USERNAME", "user")
    pc = os.environ.get("COMPUTERNAME", "pc")
    raw = f"{user}-{pc}-ABRA".encode()
    return hashlib.sha256(raw).hexdigest()[:12].upper()

def _make_key(machine_id, days):
    msg = f"{machine_id}:{days}".encode()
    sig = hmac.new(SECRET.encode(), msg, hashlib.sha256).hexdigest()[:16].upper()
    return f"ABRA-{machine_id}-{days}-{sig}"

def _read_seal():
    try:
        if SEAL_FILE.exists():
            return datetime.date.fromisoformat(SEAL_FILE.read_text().strip())
    except:
        pass
    return None

def _write_seal(d):
    try:
        ensure_dirs()
        SEAL_FILE.write_text(d.isoformat())
    except:
        pass

def check_license():
    ensure_dirs()
    today = datetime.date.today()
    mid = _machine_id()

    # --- UPGRADE 3: ANTI-DATE TRICK ---
    # If user moves PC date backwards, lock immediately
    last = _read_seal()
    if last and today < last:
        return {"status": "tampered", "days_left": 0, "machine_id": mid,
                "message": "Date changed backwards. ABRA locked. Contact SAVVY SOFT."}
    # Only move seal forward, never backwards
    _write_seal(today)

    # First run - start trial (silent, no popup - popup is handled in main.py)
    if not LICENSE_FILE.exists():
        data = {
            "first_run": today.isoformat(),
            "machine_id": mid,
            "key": None,
            "days": None
        }
        LICENSE_FILE.write_text(json.dumps(data))
        return {"status": "trial", "days_left": TRIAL_DAYS, "machine_id": mid}

    data = json.loads(LICENSE_FILE.read_text())
    machine_id = data.get("machine_id", mid)

    # Has a key? Check if key is real
    if data.get("key"):
        days = data.get("days", 0)
        expected = _make_key(machine_id, days)
        if data["key"] == expected:
            return {"status": "licensed", "days": days, "machine_id": machine_id}

    # No key - count trial days
    first = datetime.date.fromisoformat(data["first_run"])
    used = (today - first).days
    left = TRIAL_DAYS - used

    if left < 0:
        return {"status": "expired", "days_left": 0, "machine_id": machine_id}
    return {"status": "trial", "days_left": left, "machine_id": machine_id}

def activate_key(key):
    # Key format: ABRA-XXXX-365-XXXX (your format: ABRA-{machine_id}-{days}-{sig})
    try:
        parts = key.strip().split("-")
        days = int(parts[2])
        machine_id = _machine_id()
        expected = _make_key(machine_id, days)
        if key.strip() == expected:
            data = json.loads(LICENSE_FILE.read_text())
            data["key"] = key.strip()
            data["days"] = days
            LICENSE_FILE.write_text(json.dumps(data))
            return True
    except:
        pass
    return False
