# 99 Nights in the Forest Script (v3.2.7) — Portable Workspace Helper (build 28ca0c27)
import json
import os
import platform

APP_METADATA = {
    "name": "99 Nights in the Forest Script",
    "version": "v3.2.7",
    "build_id": "28ca0c27",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
