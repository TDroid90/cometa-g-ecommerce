"""Compose a contact sheet with the four finished ads for quick review."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PNG = ROOT / "png3"
FONT = ROOT / "assets" / "fonts" / "static" / "Inter-Medium.ttf"
FONT_B = ROOT / "assets" / "fonts" / "static" / "Inter-SemiBold.ttf"

ADS = [
    ("v3_main_banner_stream_1600x900.png", "main_banner_stream · 1600 × 900"),
    ("v3_stream_left_stack_600x1080.png", "stream_left_stack · 600 × 1080"),
    ("v3_stream_top_horizontal_1200x120.png", "stream_top_horizontal · 1200 × 120"),
    ("v3_banner_grid_800x900.png", "banner_grid · 800 × 900"),
]

CELL_W, CELL_H = 760, 500
PAD, GAP, HEAD = 32, 32, 96
COLS, ROWS = 2, 2
W = PAD * 2 + CELL_W * COLS + GAP * (COLS - 1)
H = HEAD + PAD + (CELL_H + 40) * ROWS + GAP * (ROWS - 1) + PAD

BG = (9, 8, 14)
sheet = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(sheet)

title = ImageFont.truetype(str(FONT_B), 30)
sub = ImageFont.truetype(str(FONT), 17)
label = ImageFont.truetype(str(FONT), 16)
label_b = ImageFont.truetype(str(FONT_B), 16)

d.text((PAD, 30), "COMETA G · propuesta 3 · alto contraste", font=title, fill=(255, 255, 255))
d.text((PAD, 68), "WhatsApp +54 9 2964 696717  ·  @cometagtdf  ·  www.cometag.store", font=sub, fill=(150, 142, 165))


def paste(ad: str, col: int, row: int, caption: str) -> None:
    img = Image.open(PNG / ad).convert("RGB")
    scale = min(CELL_W / img.width, CELL_H / img.height)
    size = (round(img.width * scale), round(img.height * scale))
    img = img.resize(size, Image.Resampling.LANCZOS)
    x = PAD + col * (CELL_W + GAP) + (CELL_W - size[0]) // 2
    y = HEAD + PAD + row * (CELL_H + 40 + GAP) + (CELL_H - size[1]) // 2
    d.rectangle([x - 1, y - 1, x + size[0], y + size[1]], outline=(48, 42, 62))
    sheet.paste(img, (x, y))
    ty = HEAD + PAD + row * (CELL_H + 40 + GAP) + CELL_H + 10
    d.text((PAD + col * (CELL_W + GAP), ty), caption, font=label_b, fill=(226, 220, 236))
    d.text((PAD + col * (CELL_W + GAP) + 360, ty), "PNG · RGB", font=label, fill=(120, 112, 138))


for i, (ad, caption) in enumerate(ADS):
    paste(ad, i % COLS, i // COLS, caption)

out = ROOT / "preview" / "cometa-g_ads_v3_preview.png"
out.parent.mkdir(parents=True, exist_ok=True)
sheet.save(out, optimize=True)
print(out, sheet.size)
