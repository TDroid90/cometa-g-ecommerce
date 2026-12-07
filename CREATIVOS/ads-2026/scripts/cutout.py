"""Remove the flat white studio background from product photos.

Flood-fills pure-white regions connected to the image border, then rebuilds
soft edges and drops the light neutral drop-shadow so the product composites
cleanly over dark artwork.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "product"


def cutout(source: Path, target: Path, *, feather: float = 1.2) -> None:
    rgb = Image.open(source).convert("RGB")
    w, h = rgb.size
    arr = np.array(rgb)

    # work on a copy where pure white is marked, then flood fill from the frame
    marker = rgb.copy()
    magic = (255, 0, 255)
    seeds = [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1),
             (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2)]
    for seed in seeds:
        ImageDraw.floodfill(marker, seed, magic, thresh=8)
    m = np.array(marker)
    bg = np.all(m == np.array(magic), axis=2)

    # alpha: transparent where flooded, then feather the boundary
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    alpha_img = Image.fromarray(alpha, "L").filter(ImageFilter.GaussianBlur(feather))
    a = np.array(alpha_img).astype(np.float32)

    # kill the soft neutral shadow that the flood fill could not reach
    f = arr.astype(np.float32)
    mx = f.max(axis=2)
    mn = f.min(axis=2)
    neutral = (mx - mn) < 16
    light = mx > 205
    shadow = neutral & light & ~bg
    # ramp so mid greys of real hardware are untouched
    ramp = np.clip((mx - 205) / 50.0, 0, 1)
    a = np.where(shadow, a * (1 - ramp), a)

    out = np.dstack([arr, a.astype(np.uint8)])
    img = Image.fromarray(out, "RGBA")
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)
    target.parent.mkdir(parents=True, exist_ok=True)
    img.save(target, optimize=True)
    print(f"{target.name}: {img.size}")


if __name__ == "__main__":
    cutout(ASSETS / "case_tt_363.webp", ASSETS / "pc-hero.png")
    cutout(ASSETS / "cooler_prime.png", ASSETS / "cooler-hero.png")
