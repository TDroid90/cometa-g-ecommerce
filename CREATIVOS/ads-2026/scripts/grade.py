"""Colour-grade the product cutouts so they sit inside the dark neon scene."""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "product"


def grade(name: str, gain: float = 0.86, tint=(0.035, 0.008, 0.075), desat: float = 0.12) -> None:
    img = Image.open(ASSETS / name).convert("RGBA")
    arr = np.array(img).astype(np.float32)
    rgb = arr[..., :3] / 255.0
    # gentle s-curve for contrast, then pull the highlights down
    rgb = np.clip((rgb - 0.5) * 1.06 + 0.5, 0, 1) * gain
    grey = rgb.mean(axis=2, keepdims=True)
    rgb = rgb * (1 - desat) + grey * desat
    rgb = rgb + np.array(tint, dtype=np.float32)
    arr[..., :3] = np.clip(rgb, 0, 1) * 255
    out = ASSETS / name.replace(".png", "-lit.png")
    Image.fromarray(arr.astype(np.uint8), "RGBA").save(out, optimize=True)
    print(out.name, img.size)


if __name__ == "__main__":
    grade("pc-hero.png")
    grade("cooler-hero.png")
