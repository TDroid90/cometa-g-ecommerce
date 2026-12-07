"""Mock de página: los anuncios v3 colocados en un layout de stream."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PNG = ROOT / "png3"
FONT_B = str(ROOT / "assets" / "fonts" / "static" / "Inter-SemiBold.ttf")
FONT = str(ROOT / "assets" / "fonts" / "static" / "Inter-Medium.ttf")

W, H = 1600, 1060
PAGE = (10, 13, 18)
PANEL = (16, 20, 27)
LINE = (36, 42, 54)

sheet = Image.new("RGB", (W, H), PAGE)
d = ImageDraw.Draw(sheet)

# top chrome
d.rectangle([0, 0, W, 34], fill=(14, 18, 24))
d.rectangle([0, 34, 220, H], fill=(12, 15, 21))
d.text((16, 10), "stream · vista de anuncios", font=ImageFont.truetype(FONT_B, 13), fill=(120, 130, 150))

# ---- header slot (bar 1200x120)
bar = Image.open(PNG / "v3_stream_top_horizontal_1200x120.png").convert("RGB")
bw = 1180
bar = bar.resize((bw, round(bar.height * bw / bar.width)), Image.Resampling.LANCZOS)
sheet.paste(bar, (300, 44))

# ---- sidebar slot (vertical 600x1080)
side = Image.open(PNG / "v3_stream_left_stack_600x1080.png").convert("RGB")
sw = 280
side = side.resize((sw, round(side.height * sw / side.width)), Image.Resampling.LANCZOS)
sheet.paste(side, (8, 44))

# ---- main slot (1600x900)
main = Image.open(PNG / "v3_main_banner_stream_1600x900.png").convert("RGB")
mw = 1260
main = main.resize((mw, round(main.height * mw / main.width)), Image.Resampling.LANCZOS)
sheet.paste(main, (300, 190))

# frame lines
d.rectangle([300, 44, 300 + bw, 44 + bar.height], outline=LINE)
d.rectangle([8, 44, 8 + sw, 44 + side.height], outline=LINE)
d.rectangle([300, 190, 300 + mw, 190 + main.height], outline=LINE)

out = ROOT / "preview" / "cometa-g_v3_contexto.png"
sheet.save(out, optimize=True)
print(out, sheet.size)
