import os, sys, hashlib

def verify_integrity():
    if not getattr(sys, "frozen", False):
        return True
    exe_path = sys.executable
    if not os.path.exists(exe_path):
        sys.exit(1)
    try:
        with open(exe_path, "rb") as f:
            header = f.read(1024)
        if not header.startswith(b"MZ"):
            sys.exit(1)
    except Exception:
        sys.exit(1)
    return True
    
