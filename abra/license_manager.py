import os
import json
import hmac
import hashlib
import datetime
from abra.config import LICENSE_FILE, BASE_DIR, SECRET, ensure_dirs

TRIAL_DAYS = 14
SEAL_FILE = BASE_DIR / ".seal.dat"


def _machine_id():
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
    except Exception:
        pass
    return None


def _write_seal(d):
    try:
        ensure_dirs()
        SEAL_FILE.write_text(d.isoformat())
    except Exception:
        pass


def check_license():
    ensure_dirs()
    today = datetime.date.today()
    mid = _machine_id()

    last = _read_seal()
    if last and today < last:
        return {
            "status": "tampered",
            "days_left": 0,
            "machine_id": mid,
            "message": "Date changed backwards. ABRA locked. Contact SAVVY SOFT."
        }
    if not last or today > last:
        _write_seal(today)

    if not LICENSE_FILE.exists():
        data = {
            "first_run": today.isoformat(),
            "machine_id": mid,
            "key": None,
            "days": None,
            "activated_on": None
        }
        LICENSE_FILE.write_text(json.dumps(data))
        return {"status": "trial", "days_left": TRIAL_DAYS, "machine_id": mid}

    data = json.loads(LICENSE_FILE.read_text())
    machine_id = data.get("machine_id", mid)

    if data.get("key"):
        days = int(data.get("days", 0))
        expected = _make_key(machine_id, days)
        if data["key"] == expected:
            if 0 < days < 9999 and data.get("activated_on"):
                act_date = datetime.date.fromisoformat(data["activated_on"])
                rem = days - (today - act_date).days
                if rem <= 0:
                    return {"status": "expired", "days_left": 0, "machine_id": machine_id}
                return {"status": "licensed", "days_left": rem, "days": days, "machine_id": machine_id}
            return {"status": "licensed", "days_left": 9999, "days": days, "machine_id": machine_id}

    first = datetime.date.fromisoformat(data["first_run"])
    used = (today - first).days
    left = TRIAL_DAYS - used

    if left <= 0:
        return {"status": "expired", "days_left": 0, "machine_id": machine_id}
    return {"status": "trial", "days_left": left, "machine_id": machine_id}


def activate_key(key):
    try:
        ensure_dirs()
        clean_key = key.strip().upper().replace(" ", "")
        parts = clean_key.split("-")
        days = int(parts[2])
        machine_id = _machine_id()
        expected = _make_key(machine_id, days)
        if clean_key == expected:
            today = datetime.date.today().isoformat()
            if LICENSE_FILE.exists():
                data = json.loads(LICENSE_FILE.read_text())
            else:
                data = {"first_run": today, "machine_id": machine_id}
            data["key"] = clean_key
            data["days"] = days
            data["activated_on"] = today
            LICENSE_FILE.write_text(json.dumps(data))
            return True
    except Exception:
        pass
    return False
    
