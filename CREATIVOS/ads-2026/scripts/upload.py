"""Upload the four finished PNGs into the matching Drive folder of the ADS dropbox."""
from __future__ import annotations

import json
import mimetypes
import pathlib

import requests

ROOT = pathlib.Path(__file__).resolve().parents[1]
PNG = ROOT / "final"
TARGET_DESCRIPTION = "https://www.cometag.store"

FOLDERS = {
    "cometa-g_stream_top_horizontal_1200x120.png": "1qHSEHLxTak7o9V8hWbc4Y_OIC25xl0NZ",
    "cometa-g_stream_left_stack_600x1080.png": "1Gr8hrx-mhwsMV7J4gVsHe7xyzrB7bbDL",
    "cometa-g_main_banner_stream_1600x900.png": "1nfFmcyWl4JKs7x_dQMNwIknk4c0LYA2c",
    "cometa-g_banner_grid_800x900.png": "1QqkCNBjsWSdlV5H9IizBorHlGfe0USkY",
}


def token() -> str:
    rc = json.loads((pathlib.Path.home() / ".clasprc.json").read_text(encoding="utf-8"))
    t = rc["tokens"]["default"]
    r = requests.post(
        "https://oauth2.googleapis.com/token",
        data={
            "client_id": t["client_id"],
            "client_secret": t["client_secret"],
            "refresh_token": t["refresh_token"],
            "grant_type": "refresh_token",
        },
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["access_token"]


def main() -> None:
    tok = token()
    headers = {"Authorization": f"Bearer {tok}"}
    for name, parent in FOLDERS.items():
        path = PNG / name
        meta = {"name": name, "parents": [parent], "description": TARGET_DESCRIPTION}
        with path.open("rb") as fh:
            files = {
                "metadata": ("metadata", json.dumps(meta), "application/json; charset=UTF-8"),
                "file": (name, fh, mimetypes.guess_type(name)[0] or "image/png"),
            }
            r = requests.post(
                "https://www.googleapis.com/upload/drive/v3/files",
                headers=headers,
                params={"uploadType": "multipart", "fields": "id,name,webViewLink,description",
                        "supportsAllDrives": "true"},
                files=files,
                timeout=180,
            )
        if r.status_code not in (200, 201):
            print("FAIL", name, r.status_code, r.text[:300])
            continue
        data = r.json()
        print("OK", data["name"], data["id"], data["webViewLink"])


if __name__ == "__main__":
    main()
