"""COMETA G — propuesta 2: póster retail (bloques duros, stickers, ticker)."""
from __future__ import annotations

import math
from pathlib import Path

from PIL import ImageFont

import svgads as S

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build2"
OUT = ROOT / "png2"

INK = S.INK
WHITE = "#FFFFFF"
MUTED = "#E4DEEE"
DARK = "#0A0810"

FRAME = ROOT / "assets" / "product" / "pc-frame.png"
F_BLACK = str(ROOT / "assets" / "fonts" / "static" / "Inter-Black.ttf")
F_XBOLD = str(ROOT / "assets" / "fonts" / "static" / "Inter-ExtraBold.ttf")


def measure(s: str, size: int, weight: int = 900, tracking: float = 0.0) -> float:
    path = F_BLACK if weight >= 900 else (F_XBOLD if weight >= 800 else F_BLACK)
    font = ImageFont.truetype(path, size)
    return font.getlength(s) + tracking * max(0, len(s) - 1)


def marker(x: int, y: int, label: str, size: int, *, pad_x=18, pad_y=10, rot=-1.4,
           tracking=-2.4, block="url(#brand)", color=WHITE):
    """Solid gradient block behind a word (baseline y is the text baseline)."""
    w = measure(label, size, 900, tracking)
    h = size * 0.96
    bx = x - pad_x
    by = y - size * 0.79 - pad_y
    return f"""
    <rect x="{bx}" y="{by}" width="{w + pad_x*2}" height="{h + pad_y*2}" fill="{block}"
          transform="rotate({rot} {bx} {by + (h+pad_y*2)/2})" rx="6"/>
    {S.text(x, y, label, size, 900, color, tracking)}
    """


def slab(points: str, opacity=0.92, rot=0, cx=0, cy=0):
    tr = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return f'<polygon points="{points}" fill="url(#brand)" opacity="{opacity}"{tr}/>'


def grid_bg(w, h, *, red=0.55, vio=0.5):
    return f"""
    <rect width="{w}" height="{h}" fill="{INK}"/>
    <rect width="{w}" height="{h}" fill="url(#gRed)"/>
    <rect width="{w}" height="{h}" fill="url(#gVio)"/>
    <rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#gridMask)"/>
    <rect width="{w}" height="{h}" fill="url(#vig)"/>
    """


def star(cx, cy, r, *, points=14, inner=0.74, fill="url(#brand)", rot=0, stroke=None, sw=0):
    pts = []
    for i in range(points * 2):
        ang = math.pi * i / points - math.pi / 2 + math.radians(rot)
        rad = r if i % 2 == 0 else r * inner
        pts.append(f"{cx + rad*math.cos(ang):.1f},{cy + rad*math.sin(ang):.1f}")
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"{st}/>'


def sticker(cx, cy, r, lines, *, rot=-9, sub_size=15):
    body = star(cx, cy, r, rot=rot, inner=0.80)
    out = [body]
    n = len(lines)
    line_h = r * 0.42
    top = cy - (n - 1) * line_h / 2
    for i, (txt, size, color) in enumerate(lines):
        out.append(S.text(cx, top + i * line_h + size * 0.34, txt, size, 900, color, -0.4, "middle"))
    return "".join(out)


def frame_photo(path: Path, x, y, w, h, *, rot=0, r=26, sw=3):
    cid = S.uid("fp")
    gid = S.uid("fpg")
    cx, cy = x + w / 2, y + h / 2
    inner = f"""
    <clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>
    <image x="{x}" y="{y}" width="{w}" height="{h}" href="{S.b64(path)}"
           preserveAspectRatio="xMidYMid slice" clip-path="url(#{cid})"/>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="url(#brand)" stroke-width="{sw}"/>
    """
    return f'<g transform="rotate({rot} {cx} {cy})">{inner}</g>'


def ticker(y, h, w, text, size=19, *, rot=0, cx=None, cy=None):
    unit = measure(text, size, 800, 1.2)
    reps = int(w / unit) + 2
    content = "".join(
        S.text(20 + i * unit, y + h / 2 + size * 0.35, text, size, 800, WHITE, 1.2)
        for i in range(reps)
    )
    tr = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return f"""
    <g{tr}>
      <rect x="-40" y="{y}" width="{w+80}" height="{h}" fill="{DARK}"/>
      <rect x="-40" y="{y}" width="{w+80}" height="3" fill="url(#brand)"/>
      {content}
    </g>
    """


def chevrons(x, y, size, count=3, color="url(#brand)", opacity=0.9):
    out = []
    for i in range(count):
        xo = x + i * size * 0.55
        out.append(
            f'<path d="M{xo} {y} l{size*0.42} {size*0.5} l{-size*0.42} {size*0.5}" fill="none" '
            f'stroke="{color}" stroke-width="{size*0.19}" stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}"/>'
        )
    return "".join(out)


def contact_row(x, y, *, number_size=34, meta_size=18, gap=0):
    return (
        f'<circle cx="{x+13}" cy="{y-number_size*0.24}" r="13" fill="#25D366"/>'
        f'<circle cx="{x+13}" cy="{y-number_size*0.24}" r="6.5" fill="{WHITE}"/>'
        + S.text(x + 38, y, S.WHATSAPP, number_size, 900, WHITE, -0.8)
        + S.text(x + 38 + measure(S.WHATSAPP, number_size, 900, -0.8) + 34 + gap, y,
                 f"{S.IG}  ·  {S.WEB}", meta_size, 700, MUTED, -0.2)
    )


def cta(x, y, w, h, label="Tu consulta no molesta", size=28, *, dark_text=True):
    color = DARK if dark_text else WHITE
    return f"""
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{WHITE}"/>
    {S.text(x + h/2, y + h/2 + size*0.35, label, size, 900, color, -0.8)}
    <path d="M{x+w-h*0.62} {y+h/2} h{h*0.34} m0 0 -{h*0.13} -{h*0.13} m{h*0.13} {h*0.13} -{h*0.13} {h*0.13}"
          stroke="{DARK}" stroke-width="{h*0.045}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    """


def wrap(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f"{S.defs(w, h)}{body}</svg>")


# --------------------------------------------------------------------------- 1600x900
def ad_main():
    w, h = 1600, 900
    b = grid_bg(w, h)
    b += slab("640,900 1600,300 1600,900", opacity=0.26)
    b += slab("900,900 1600,540 1600,900", opacity=0.34)
    b += frame_photo(FRAME, 906, 214, 626, 512, rot=-2.0, r=28)
    b += S.logo_badge(64, 50, 138)
    b += f'<rect x="64" y="228" width="452" height="40" rx="20" fill="rgba(8,7,12,0.72)" stroke="rgba(240,90,180,0.5)" stroke-width="1.5"/>'
    b += S.text(84, 255, "COMPUTACIÓN GAMER · TIERRA DEL FUEGO", 15, 800, "#FF7CC8", 3.6)
    b += S.text(60, 380, "ARMÁ TU", 104, 900, WHITE, -3.2)
    b += marker(60, 494, "PC GAMER", 104, tracking=-3.2)
    b += S.text(66, 566, "Elegí los componentes, nosotros la armamos.", 25, 600, MUTED, -0.3)
    b += S.text(66, 600, "Stock local, preventa y envíos a toda la provincia.", 25, 600, MUTED, -0.3)
    b += cta(66, 650, 468, 76)
    b += contact_row(66, 792, number_size=34, meta_size=18)
    b += sticker(986, 706, 84, [("STOCK", 24, WHITE), ("LOCAL", 24, WHITE)], rot=-10)
    b += ticker(846, 54, w, "ARMÁ TU PC  ·  ENVÍOS A TODA LA PROVINCIA  ·  STOCK LOCAL  ·  PREVENTA  ·  ", 19)
    return wrap(w, h, b)


# --------------------------------------------------------------------------- 600x1080
def ad_left():
    w, h = 600, 1080
    b = grid_bg(w, h, red=0.6)
    b += '<rect width="600" height="8" fill="url(#brand)"/>'
    b += slab("280,1080 600,690 600,1080", opacity=0.30)
    b += frame_photo(FRAME, 52, 556, 520, 318, rot=-1.6, r=24)
    b += S.logo_badge(40, 40, 118)
    b += sticker(506, 96, 64, [("STOCK", 16, WHITE), ("TDF", 16, WHITE)], rot=-12)
    b += S.text(40, 306, "ARMÁ TU PC", 76, 900, WHITE, -2.6)
    b += marker(40, 420, "GAMER", 84, tracking=-2.8)
    b += S.text(42, 472, "Componentes, periféricos y notebooks.", 20, 600, MUTED, -0.2)
    b += S.text(42, 500, "Asesoramiento real y stock local.", 20, 600, MUTED, -0.2)
    b += cta(40, 900, 392, 66, size=24)
    b += f'<circle cx="53" cy="1004" r="12" fill="#25D366"/><circle cx="53" cy="1004" r="5.6" fill="{WHITE}"/>'
    b += S.text(78, 1014, S.WHATSAPP, 28, 900, WHITE, -0.7)
    b += S.text(40, 1052, f"{S.IG}   ·   {S.WEB}", 16, 700, MUTED, -0.1)
    return wrap(w, h, b)


# --------------------------------------------------------------------------- 800x900
def ad_grid():
    w, h = 800, 900
    b = grid_bg(w, h)
    b += slab("360,900 800,560 800,900", opacity=0.30)
    b += frame_photo(FRAME, 60, 470, 690, 292, rot=-1.4, r=22)
    b += S.logo_badge(38, 32, 88)
    b += f'<g transform="rotate(4 690 66)"><rect x="566" y="44" width="196" height="44" rx="6" fill="url(#brand)"/>' \
         f'{S.text(664, 74, "PREVENTA ABIERTA", 13, 900, WHITE, 1.0, "middle")}</g>'
    b += S.text(36, 288, "ARMÁ TU", 74, 900, WHITE, -2.4)
    b += marker(36, 386, "PC GAMER", 74, tracking=-2.4)
    b += S.text(38, 442, "Asesoramiento real y envíos a toda la provincia.", 18, 600, MUTED, -0.2)
    b += sticker(726, 754, 60, [("ENVÍOS", 14, WHITE), ("A TDF", 16, WHITE)], rot=10)
    b += cta(38, 782, 330, 58, size=21)
    b += contact_row(38, 872, number_size=24, meta_size=14)
    b += '<rect x="0" y="894" width="800" height="6" fill="url(#brand)"/>'
    return wrap(w, h, b)


# --------------------------------------------------------------------------- 1200x120
def ad_top():
    w, h = 1200, 120
    b = grid_bg(w, h)
    b += S.logo_badge(26, 27, 66)
    b += S.text(110, 74, "ARMÁ TU", 30, 900, WHITE, -1.2)
    off = 140 + measure("ARMÁ TU ", 30, 900, -1.2)
    b += marker(off, 74, "PC GAMER", 30, tracking=-1.2, pad_x=12, pad_y=7, rot=-1.2)
    pill_w = 300
    px = 1168 - pill_w
    b += f'<rect x="{px}" y="30" width="{pill_w}" height="60" rx="30" fill="{WHITE}"/>'
    b += f'<circle cx="{px+30}" cy="60" r="12" fill="#25D366"/><circle cx="{px+30}" cy="60" r="5.8" fill="{WHITE}"/>'
    b += S.text(px + 52, 69, S.WHATSAPP, 21, 900, DARK, -0.7)
    b += S.text(px - 24, 74, S.WEB, 17, 800, MUTED, -0.2, "end")
    b += '<rect x="0" y="0" width="1200" height="5" fill="url(#brand)"/>'
    return wrap(w, h, b)


if __name__ == "__main__":
    BUILD.mkdir(parents=True, exist_ok=True)
    for name, fn in {
        "v2_main_banner_stream_1600x900": ad_main,
        "v2_stream_left_stack_600x1080": ad_left,
        "v2_banner_grid_800x900": ad_grid,
        "v2_stream_top_horizontal_1200x120": ad_top,
    }.items():
        (BUILD / f"{name}.svg").write_text(fn(), encoding="utf-8")
        print(name)
