# Bambu Studio (v2.7.9) — Portable Workspace Helper (build 167fe930)
import json
import os
import platform

APP_METADATA = {
    "name": "Bambu Studio",
    "version": "v2.7.9",
    "build_id": "167fe930",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
