"""COMETA G — propuesta 3: alto contraste, colores saturados, acento amarillo."""
from __future__ import annotations

import math
from pathlib import Path

from PIL import ImageFont

import svgads as S

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build3"
OUT = ROOT / "png3"

INK = "#060309"
RED = "#FF0A3C"
MAG = "#FF0A7A"
VIO = "#6A00FF"
YEL = "#FFD400"
WHITE = "#FFFFFF"
GREY = "#C9C1D6"

HOT = ROOT / "assets" / "product" / "pc-hot.png"
F_BLACK = str(ROOT / "assets" / "fonts" / "static" / "Inter-Black.ttf")


def measure(s: str, size: int, tracking: float = 0.0) -> float:
    font = ImageFont.truetype(F_BLACK, size)
    return font.getlength(s) + tracking * max(0, len(s) - 1)


def t(x, y, s, size, fill=WHITE, tracking=0, anchor="start", weight=900):
    return S.text(x, y, s, size, weight, fill, tracking, anchor)


def defs3(w, h):
    return f"""
  <defs>
    <linearGradient id="hot" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{RED}"/>
      <stop offset="0.52" stop-color="{MAG}"/>
      <stop offset="1" stop-color="{VIO}"/>
    </linearGradient>
    <linearGradient id="hotv" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{MAG}"/>
      <stop offset="1" stop-color="{VIO}"/>
    </linearGradient>
    <radialGradient id="glowRed" gradientUnits="userSpaceOnUse" cx="{w*0.74}" cy="{h*0.56}" r="{max(w,h)*0.62}">
      <stop offset="0" stop-color="{RED}" stop-opacity="0.85"/>
      <stop offset="0.42" stop-color="{MAG}" stop-opacity="0.42"/>
      <stop offset="1" stop-color="{VIO}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowVio" gradientUnits="userSpaceOnUse" cx="{w*1.02}" cy="{h*0.05}" r="{max(w,h)*0.55}">
      <stop offset="0" stop-color="{VIO}" stop-opacity="0.85"/>
      <stop offset="1" stop-color="{VIO}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="3" cy="3" r="2.1" fill="rgba(255,255,255,0.16)"/>
    </pattern>
    <filter id="soft" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
  </defs>
  """


def star(cx, cy, r, *, points=12, inner=0.78, fill="url(#hot)", rot=0, stroke=None, sw=0):
    pts = []
    for i in range(points * 2):
        ang = math.pi * i / points - math.pi / 2 + math.radians(rot)
        rad = r if i % 2 == 0 else r * inner
        pts.append(f"{cx + rad*math.cos(ang):.1f},{cy + rad*math.sin(ang):.1f}")
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"{st}/>'


def chip(x, y, w, h, label, size, *, bg=YEL, fg=INK, tracking=1.6, rot=0):
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{bg}"/>'
            f'{t(x + h*0.62, y + h/2 + size*0.35, label, size, fg, tracking, weight=900)}</g>')


def cta(x, y, w, h, label, size, *, bg=YEL, fg=INK):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{bg}"/>'
            f'{t(x + h*0.62, y + h/2 + size*0.35, label, size, fg, -0.8)}'
            f'<path d="M{x+w-h*0.7} {y+h/2} h{h*0.36} m0 0 -{h*0.14} -{h*0.14} m{h*0.14} {h*0.14} -{h*0.14} {h*0.14}" '
            f'stroke="{fg}" stroke-width="{h*0.05}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def contact(x, y, number_size, meta_size, *, meta=True):
    s = (f'<circle cx="{x+number_size*0.42}" cy="{y-number_size*0.28}" r="{number_size*0.42}" fill="#25D366"/>'
         f'<circle cx="{x+number_size*0.42}" cy="{y-number_size*0.28}" r="{number_size*0.19}" fill="#062A12"/>'
         f'{t(x + number_size*1.05, y, S.WHATSAPP, number_size, WHITE, -0.9)}')
    if meta:
        s += t(x, y + meta_size * 1.9, f"{S.IG}   ·   {S.WEB}", meta_size, GREY, -0.1, weight=700)
    return s


def scrim(w, h, top, strength=0.72):
    gid = S.uid("sc")
    return (f'<linearGradient id="{gid}" x1="0" y1="{top}" x2="0" y2="{h}" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="{INK}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{INK}" stop-opacity="{strength}"/></linearGradient>'
            f'<rect x="0" y="{top}" width="{w}" height="{h-top}" fill="url(#{gid})"/>')


def wrap(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f"{defs3(w, h)}{body}</svg>")


def pc(x, y, height, *, glow=True):
    w = height * 812 / 833
    g = ""
    if glow:
        g = (f'<ellipse cx="{x+w/2}" cy="{y+height*0.55}" rx="{w*0.62}" ry="{height*0.52}" '
             f'fill="#000000" opacity="0.42" filter="url(#soft)"/>')
    return g + f'<image x="{x}" y="{y}" width="{w:.0f}" height="{height}" href="{S.b64(HOT)}" preserveAspectRatio="xMidYMid meet"/>'


# --------------------------------------------------------------------------- 1600x900
def ad_main():
    w, h = 1600, 900
    b = f'<rect width="{w}" height="{h}" fill="{INK}"/>'
    # right colour field
    b += f'<rect x="820" y="0" width="{w-820}" height="{h}" fill="url(#hotv)" opacity="0.92"/>'
    b += f'<rect x="820" y="0" width="{w-820}" height="{h}" fill="url(#dots)" opacity="0.55"/>'
    b += f'<rect x="820" y="0" width="{w-820}" height="{h}" fill="url(#glowRed)" opacity="0.5"/>'
    b += f'<rect x="0" y="0" width="820" height="{h}" fill="url(#dots)" opacity="0.20"/>'
    b += pc(958, 138, 648)
    b += f'<rect x="820" y="0" width="12" height="{h}" fill="url(#hot)"/>'
    # left panel
    b += S.logo_badge(58, 48, 128)
    b += chip(58, 214, 430, 42, "COMPUTACIÓN GAMER · TDF", 15, tracking=3.0)
    b += t(54, 372, "ARMÁ TU", 106, WHITE, -3.2)
    b += t(54, 486, "PC GAMER", 106, YEL, -3.2)
    b += t(58, 552, "Elegí los componentes, nosotros la armamos.", 24, GREY, -0.3, weight=600)
    b += t(58, 584, "Stock local, preventa y envíos a toda TDF.", 24, GREY, -0.3, weight=600)
    b += cta(58, 630, 452, 78, "Tu consulta no molesta", 27)
    b += contact(58, 792, 36, 18)
    b += star(892, 726, 84, fill=YEL, rot=-8, stroke=INK, sw=5)
    b += t(892, 716, "STOCK", 23, INK, -0.4, "middle")
    b += t(892, 748, "LOCAL", 23, INK, -0.4, "middle")
    b += chip(1180, 44, 300, 46, "PREVENTA ABIERTA", 16, bg=INK, fg=YEL, tracking=2.2, rot=3)
    b += f'<rect x="0" y="894" width="{w}" height="6" fill="url(#hot)"/>'
    return wrap(w, h, b)


# --------------------------------------------------------------------------- 600x1080
def ad_left():
    w, h = 600, 1080
    b = f'<rect width="{w}" height="{h}" fill="{INK}"/>'
    b += f'<rect x="0" y="640" width="{w}" height="{h-640}" fill="url(#hotv)" opacity="0.95"/>'
    b += f'<rect x="0" y="640" width="{w}" height="{h-640}" fill="url(#dots)" opacity="0.5"/>'
    b += f'<path d="M0 640 L600 640 L600 700 L0 780 Z" fill="{INK}"/>'
    b += f'<rect x="0" y="0" width="{w}" height="10" fill="url(#hot)"/>'
    b += pc(96, 596, 430)
    b += S.logo_badge(38, 38, 116)
    b += chip(38, 196, 300, 36, "COMPUTACIÓN GAMER", 12, tracking=2.6)
    b += t(36, 316, "ARMÁ TU PC", 74, WHITE, -2.8)
    b += t(36, 414, "GAMER", 96, YEL, -3.4)
    b += t(38, 462, "Componentes, periféricos y notebooks.", 19, GREY, -0.2, weight=600)
    b += t(38, 488, "Asesoramiento real y stock local.", 19, GREY, -0.2, weight=600)
    b += star(506, 96, 62, fill=RED, rot=-10, stroke=YEL, sw=4)
    b += t(506, 88, "STOCK", 15, WHITE, -0.2, "middle")
    b += t(506, 110, "TDF", 15, WHITE, -0.2, "middle")
    b += scrim(w, h, 868, 0.78)
    b += cta(36, 892, 396, 68, "Tu consulta no molesta", 23)
    b += contact(38, 1006, 28, 15)
    b += f'<rect x="0" y="1074" width="{w}" height="6" fill="{YEL}"/>'
    return wrap(w, h, b)


# --------------------------------------------------------------------------- 800x900
def ad_grid():
    w, h = 800, 900
    b = f'<rect width="{w}" height="{h}" fill="{INK}"/>'
    b += f'<rect x="0" y="470" width="{w}" height="430" fill="url(#hotv)" opacity="0.95"/>'
    b += f'<rect x="0" y="470" width="{w}" height="430" fill="url(#dots)" opacity="0.5"/>'
    b += pc(300, 470, 400)
    b += S.logo_badge(36, 30, 88)
    b += chip(556, 40, 208, 42, "PREVENTA", 14, bg=YEL, fg=INK, tracking=2.4, rot=4)
    b += t(34, 296, "ARMÁ TU", 76, WHITE, -2.6)
    b += t(34, 392, "PC GAMER", 76, YEL, -2.6)
    b += t(36, 440, "Asesoramiento real y envíos a toda la provincia.", 18, GREY, -0.2, weight=600)
    b += star(700, 660, 58, fill=RED, rot=8, stroke=YEL, sw=4)
    b += t(700, 652, "ENVÍOS", 13, WHITE, -0.2, "middle")
    b += t(700, 672, "A TDF", 15, WHITE, -0.2, "middle")
    b += scrim(w, h, 726, 0.72)
    b += cta(36, 780, 336, 60, "Tu consulta no molesta", 21)
    b += contact(38, 872, 24, 14, meta=False)
    b += t(38, 894, "", 1)
    return wrap(w, h, b)


# --------------------------------------------------------------------------- 1200x120
def ad_top():
    w, h = 1200, 120
    b = f'<rect width="{w}" height="{h}" fill="{INK}"/>'
    b += f'<rect x="0" y="0" width="{w}" height="6" fill="url(#hot)"/>'
    b += S.logo_badge(24, 26, 66)
    b += t(106, 76, "ARMÁ TU", 31, WHITE, -1.2)
    b += t(106 + measure("ARMÁ TU ", 31, -1.2), 76, "PC GAMER", 31, YEL, -1.2)
    pw = 320
    px = 1166 - pw
    b += f'<rect x="{px}" y="30" width="{pw}" height="60" rx="30" fill="{YEL}"/>'
    b += f'<circle cx="{px+30}" cy="60" r="12" fill="#0B6B2E"/><circle cx="{px+30}" cy="60" r="5.6" fill="{YEL}"/>'
    b += t(px + 52, 69, S.WHATSAPP, 21, INK, -0.7)
    b += t(px - 34, 76, S.WEB, 18, GREY, -0.2, "end", weight=800)
    b += f'<line x1="{px-208}" y1="30" x2="{px-208}" y2="90" stroke="rgba(255,255,255,.22)" stroke-width="1.5"/>'
    return wrap(w, h, b)


if __name__ == "__main__":
    BUILD.mkdir(parents=True, exist_ok=True)
    for name, fn in {
        "v3_main_banner_stream_1600x900": ad_main,
        "v3_stream_left_stack_600x1080": ad_left,
        "v3_banner_grid_800x900": ad_grid,
        "v3_stream_top_horizontal_1200x120": ad_top,
    }.items():
        (BUILD / f"{name}.svg").write_text(fn(), encoding="utf-8")
        print(name)
