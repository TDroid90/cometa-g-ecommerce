"""Render the ad artboards to PNG with headless Chrome at exact pixel sizes."""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
OUT = ROOT / "png"
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

ADS = [
    ("stream_top_horizontal_1200x120", 1200, 120),
    ("stream_left_stack_600x1080", 600, 1080),
    ("main_banner_stream_1600x900", 1600, 900),
    ("banner_grid_800x900", 800, 900),
]


def render(name: str, w: int, h: int) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    src = BUILD / f"{name}.html"
    dst = OUT / f"{name}.png"
    with tempfile.TemporaryDirectory() as profile:
        cmd = [
            str(CHROME),
            "--headless=new",
            "--no-sandbox",
            "--disable-crash-reporter",
            "--disable-breakpad",
            "--disable-dev-shm-usage",
            "--disable-gpu",
            "--hide-scrollbars",
            "--no-first-run",
            "--no-default-browser-check",
            "--allow-file-access-from-files",
            "--force-device-scale-factor=1",
            "--disable-lcd-text",
            f"--user-data-dir={profile}",
            "--virtual-time-budget=4000",
            f"--window-size={w},{h}",
            f"--screenshot={dst}",
            src.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
        if not dst.exists():
            print(res.stdout[-2000:], res.stderr[-2000:], file=sys.stderr)
            raise SystemExit(f"render failed: {name}")
    actual = Image.open(dst).size
    status = "ok" if actual == (w, h) else f"MISMATCH {actual}"
    print(f"{dst.name}: {actual[0]}x{actual[1]} {status}")
    return dst


if __name__ == "__main__":
    for ad in ADS:
        render(*ad)
