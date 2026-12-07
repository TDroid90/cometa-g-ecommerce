"""Build COMETA G stream ads as SVG artboards (rasterised later with resvg)."""
from __future__ import annotations

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
OUT = ROOT / "build"

INK = "#08070C"
RED = "#E5264E"
FUCH = "#E143A6"
VIO = "#7A4DFF"
WHITE = "#FFFFFF"
MUTED = "#DCD6E6"

WHATSAPP = "+54 9 2964 696717"
WEB = "www.cometag.store"
IG = "@cometagtdf"

PC = ASSETS / "product" / "pc-photo.png"
COOLER = ASSETS / "product" / "cooler-hero-lit.png"
LOGO = ASSETS / "logo-cometa.jpg"

_uid = 0


def uid(prefix="u"):
    global _uid
    _uid += 1
    return f"{prefix}{_uid}"


def b64(path: Path) -> str:
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


def esc(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size, weight=400, fill=WHITE, tracking=0, anchor="start", opacity=1.0):
    return (
        f'<text x="{x}" y="{y}" font-family="Inter" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" letter-spacing="{tracking}" text-anchor="{anchor}" opacity="{opacity}">'
        f"{esc(s)}</text>"
    )


def logo_badge(x, y, size, glow=0.14):
    cid = uid("lg")
    cx, cy, r = x + size / 2, y + size / 2, size / 2
    return f"""
    <circle cx="{cx}" cy="{cy}" r="{r + 3}" fill="rgba(229,38,78,{glow})" filter="url(#logoGlow)"/>
    <clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
    <image x="{x}" y="{y}" width="{size}" height="{size}" href="{b64(LOGO)}" clip-path="url(#{cid})" preserveAspectRatio="xMidYMid slice"/>
    <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="1.6"/>
    """


def pill(x, y, w, h, label, size, *, weight=900, fill="url(#brand)", text_fill=WHITE,
         stroke=None, tracking=-0.5, opacity=1.0):
    stroke_attr = f'stroke="{stroke}" stroke-width="1.5"' if stroke else ""
    return f"""
    <g opacity="{opacity}">
      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}" {stroke_attr}/>
      {text(x + h/2, y + h/2 + size*0.35, label, size, weight, text_fill, tracking)}
    </g>
    """


def defs(w, h):
    return f"""
  <defs>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FF3D63"/>
      <stop offset="0.5" stop-color="{FUCH}"/>
      <stop offset="1" stop-color="#9B6BFF"/>
    </linearGradient>
    <radialGradient id="gRed" gradientUnits="userSpaceOnUse" cx="{w*0.02}" cy="{h*0.16}" r="{max(w,h)*0.62}">
      <stop offset="0" stop-color="{RED}" stop-opacity="0.62"/>
      <stop offset="0.45" stop-color="{RED}" stop-opacity="0.22"/>
      <stop offset="1" stop-color="{RED}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gVio" gradientUnits="userSpaceOnUse" cx="{w*0.97}" cy="{h*0.88}" r="{max(w,h)*0.60}">
      <stop offset="0" stop-color="{VIO}" stop-opacity="0.58"/>
      <stop offset="0.45" stop-color="{VIO}" stop-opacity="0.20"/>
      <stop offset="1" stop-color="{VIO}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gFuch" gradientUnits="userSpaceOnUse" cx="{w*0.58}" cy="{h*0.04}" r="{max(w,h)*0.50}">
      <stop offset="0" stop-color="{FUCH}" stop-opacity="0.26"/>
      <stop offset="1" stop-color="{FUCH}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="64" height="64" patternUnits="userSpaceOnUse">
      <path d="M64 0H0V64" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="1"/>
    </pattern>
    <radialGradient id="fadeMask" gradientUnits="userSpaceOnUse" cx="{w*0.5}" cy="{h*0.42}" r="{max(w,h)*0.66}">
      <stop offset="0" stop-color="#fff" stop-opacity="0.95"/>
      <stop offset="0.6" stop-color="#fff" stop-opacity="0.30"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </radialGradient>
    <mask id="gridMask"><rect width="{w}" height="{h}" fill="url(#fadeMask)"/></mask>
    <radialGradient id="vig" gradientUnits="userSpaceOnUse" cx="{w*0.5}" cy="{h*0.44}" r="{max(w,h)*0.78}">
      <stop offset="0" stop-color="#000" stop-opacity="0"/>
      <stop offset="0.58" stop-color="#000" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#000" stop-opacity="0.86"/>
    </radialGradient>
    <radialGradient id="productGlow" gradientUnits="userSpaceOnUse" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{FUCH}" stop-opacity="0.5"/>
      <stop offset="0.5" stop-color="{VIO}" stop-opacity="0.22"/>
      <stop offset="1" stop-color="{VIO}" stop-opacity="0"/>
    </radialGradient>
    <filter id="logoGlow" x="-70%" y="-70%" width="240%" height="240%">
      <feGaussianBlur stdDeviation="20"/>
    </filter>
    <filter id="softShadow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="18" result="blur"/>
      <feOffset in="blur" dx="0" dy="26" result="off"/>
      <feFlood flood-color="#000000" flood-opacity="0.9" result="col"/>
      <feComposite in="col" in2="off" operator="in" result="shadow"/>
      <feMerge>
        <feMergeNode in="shadow"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  """


def backdrop(w, h, *, streak=0.45):
    return f"""
    <rect width="{w}" height="{h}" fill="{INK}"/>
    <rect width="{w}" height="{h}" fill="url(#gRed)"/>
    <rect width="{w}" height="{h}" fill="url(#gVio)"/>
    <rect width="{w}" height="{h}" fill="url(#gFuch)"/>
    <rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#gridMask)"/>
    <g opacity="0.5">
      <line x1="{-w*0.1}" y1="{h*streak}" x2="{w*1.2}" y2="{h*(streak-0.30)}" stroke="url(#brand)" stroke-width="1.4" opacity="0.55"/>
      <line x1="{-w*0.1}" y1="{h*streak+30}" x2="{w*1.2}" y2="{h*(streak-0.30)+30}" stroke="url(#brand)" stroke-width="1" opacity="0.3"/>
    </g>
    <rect width="{w}" height="{h}" fill="url(#vig)"/>
    """


def product(path: Path, x, y, w, h, glow_scale=1.0, shade=0.62, opacity=1.0):
    gid = uid("ps")
    gcx, gcy = x + w * 0.42, y + h * 0.5
    grx, gry = w * 0.78 * glow_scale, h * 0.72 * glow_scale
    return f"""
    <radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{x+w/2}" cy="{y+h*0.42}" r="{max(w,h)*0.58}">
      <stop offset="0" stop-color="{INK}" stop-opacity="0"/>
      <stop offset="0.60" stop-color="{INK}" stop-opacity="0"/>
      <stop offset="0.86" stop-color="{INK}" stop-opacity="{shade*0.45:.2f}"/>
      <stop offset="1" stop-color="{INK}" stop-opacity="{shade:.2f}"/>
    </radialGradient>
    <ellipse cx="{gcx}" cy="{gcy}" rx="{grx}" ry="{gry}" fill="url(#productGlow)" opacity="0.9"/>
    <image x="{x}" y="{y}" width="{w}" height="{h}" href="{b64(path)}"
           filter="url(#softShadow)" opacity="{opacity}" preserveAspectRatio="xMidYMid meet"/>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{gid})" opacity="0.95"/>
    """



def photo(path: Path, cx, cy, rx, ry, *, glow=True, feather=0.55, scale=1.85):
    """Product photo blended into the dark field with an elliptical mask.

    The bitmap is drawn larger than the masked ellipse so no frame edge is visible.
    """
    rg = uid("pr")
    mask = uid("mk")
    x, y = cx - rx * scale / 2, cy - ry * scale / 2
    w, h = rx * scale, ry * scale
    body = ""
    if glow:
        body += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*1.12}" ry="{ry*1.12}" fill="url(#productGlow)" opacity="0.8"/>'
    body += f"""
    <radialGradient id="{rg}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{max(rx,ry)}">
      <stop offset="0" stop-color="#fff" stop-opacity="1"/>
      <stop offset="{feather}" stop-color="#fff" stop-opacity="0.96"/>
      <stop offset="0.78" stop-color="#fff" stop-opacity="0.34"/>
      <stop offset="0.92" stop-color="#fff" stop-opacity="0"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </radialGradient>
    <mask id="{mask}" maskUnits="userSpaceOnUse" x="0" y="0" width="4000" height="4000">
      <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{rg})"/>
    </mask>
    <image x="{x}" y="{y}" width="{w}" height="{h}" href="{b64(path)}"
           preserveAspectRatio="xMidYMid slice" mask="url(#{mask})" opacity="0.98"/>
    """
    return body


def fade_bottom(w, h, start, top=0.0):
    gid = uid("fb")
    return f"""
    <linearGradient id="{gid}" x1="0" y1="{start}" x2="0" y2="{h}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{INK}" stop-opacity="{top}"/>
      <stop offset="0.5" stop-color="{INK}" stop-opacity="0.90"/>
      <stop offset="1" stop-color="{INK}" stop-opacity="0.99"/>
    </linearGradient>
    <rect x="0" y="{start}" width="{w}" height="{h-start}" fill="url(#{gid})"/>
    """


def fade_left(w, h, end):
    gid = uid("fl")
    return f"""
    <linearGradient id="{gid}" x1="0" y1="0" x2="{end}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{INK}" stop-opacity="0.97"/>
      <stop offset="0.45" stop-color="{INK}" stop-opacity="0.80"/>
      <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
    </linearGradient>
    <rect x="0" y="0" width="{end}" height="{h}" fill="url(#{gid})"/>
    """


def wrap(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f"{defs(w, h)}{body}</svg>")


# --------------------------------------------------------------------------- 1200x120
def ad_top():
    w, h = 1200, 120
    b = backdrop(w, h, streak=1.0)
    b += logo_badge(30, 24, 72)
    b += text(124, 74, "ARMÁ TU PC GAMER", 33, 900, WHITE, -0.7)
    b += '<rect x="124" y="86" width="160" height="4" rx="2" fill="url(#brand)"/>'
    b += text(1166, 74, WEB, 20, 800, "#F2ECF7", -0.2, "end")
    b += '<line x1="940" y1="26" x2="940" y2="94" stroke="rgba(255,255,255,.18)" stroke-width="1.5"/>'
    b += text(912, 56, "WhatsApp", 16, 800, "#39E58C", 1.2, "end")
    b += text(912, 92, WHATSAPP, 26, 900, WHITE, -0.5, "end")
    return wrap(w, h, b)


# --------------------------------------------------------------------------- 600x1080
def ad_left_stack():
    w, h = 600, 1080
    b = backdrop(w, h, streak=0.40)
    b += photo(PC, 300, 828, 352, 352, feather=0.50)
    b += fade_bottom(w, h, 700)
    b += '<rect width="600" height="6" fill="url(#brand)"/>'
    b += logo_badge(44, 44, 128)
    b += text(44, 226, "COMPUTACIÓN GAMER · TDF", 14, 800, "#F05AB4", 3.2)
    b += text(42, 318, "ARMÁ TU PC", 80, 900, WHITE, -2.4)
    b += text(42, 400, "A MEDIDA", 80, 900, "url(#brand)", -2.4)
    b += text(44, 456, "Componentes, periféricos y notebooks", 20, 500, MUTED, -0.2)
    b += text(44, 484, "con asesoramiento real y stock local.", 20, 500, MUTED, -0.2)
    b += pill(44, 516, 158, 38, "STOCK LOCAL", 12, weight=800, fill="rgba(255,255,255,0.07)",
              text_fill="#EDE7F2", stroke="rgba(255,255,255,0.17)", tracking=1.4)
    b += pill(214, 516, 138, 38, "PREVENTA", 12, weight=800, fill="rgba(255,255,255,0.07)",
              text_fill="#EDE7F2", stroke="rgba(255,255,255,0.17)", tracking=1.4)
    b += pill(44, 846, 396, 66, "Tu consulta no molesta", 24, weight=900, fill="url(#brand)", tracking=-0.7)
    b += '<path d="M406 869h18m0 0-7-7m7 7-7 7" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    b += text(44, 966, "WhatsApp", 18, 800, "#39E58C", 1.2)
    b += text(44, 1004, WHATSAPP, 30, 900, WHITE, -0.7)
    b += text(44, 1044, f"{IG}   ·   {WEB}", 17, 700, MUTED, -0.2)
    return wrap(w, h, b)


# --------------------------------------------------------------------------- 1600x900
def ad_main():
    w, h = 1600, 900
    b = backdrop(w, h, streak=0.28)
    b += photo(PC, 1216, 452, 440, 452, feather=0.58)
    b += fade_left(w, h, 1010)
    b += logo_badge(70, 56, 150)
    b += text(70, 266, "COMPUTACIÓN GAMER · TIERRA DEL FUEGO", 17, 800, "#F05AB4", 4.0)
    b += text(66, 370, "ARMÁ TU", 100, 900, WHITE, -2.8)
    b += text(66, 466, "PC GAMER", 100, 900, "url(#brand)", -2.8)
    b += text(70, 526, "Elegí los componentes, nosotros la armamos.", 25, 500, MUTED, -0.3)
    b += text(70, 560, "Asesoramiento real, stock local y envíos a toda la provincia.", 25, 500, MUTED, -0.3)
    cx = 70
    for label, cw in (("STOCK LOCAL", 194), ("ENVÍOS A TDF", 206), ("PREVENTA", 174)):
        b += pill(cx, 602, cw, 44, label, 15, weight=800, fill="rgba(255,255,255,0.07)",
                  text_fill="#EDE7F2", stroke="rgba(255,255,255,0.17)", tracking=1.6)
        cx += cw + 12
    b += pill(70, 686, 472, 78, "Tu consulta no molesta", 28, weight=900, fill="url(#brand)", tracking=-0.7)
    b += '<path d="M504 725h20m0 0-8-8m8 8-8 8" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    b += text(70, 840, "WhatsApp", 19, 800, "#39E58C", 1.2)
    b += text(70, 882, WHATSAPP, 36, 900, WHITE, -0.8)
    b += text(574, 882, f"{IG}   ·   {WEB}", 20, 700, MUTED, -0.2)
    return wrap(w, h, b)


# --------------------------------------------------------------------------- 800x900
def ad_grid():
    w, h = 800, 900
    b = backdrop(w, h, streak=0.52)
    b += photo(PC, 470, 726, 396, 356, feather=0.48)
    b += fade_bottom(w, h, 600)
    b += '<rect width="800" height="6" fill="url(#brand)"/>'
    b += logo_badge(40, 34, 92)
    b += pill(556, 34, 204, 44, "STOCK LOCAL · TDF", 13, weight=800, fill="rgba(229,38,78,0.18)",
              text_fill="#FFC2E2", stroke="rgba(240,90,180,0.45)", tracking=1.2)
    b += text(38, 300, "ARMÁ TU", 70, 900, WHITE, -2.2)
    b += text(38, 366, "PC GAMER", 70, 900, "url(#brand)", -2.2)
    b += text(40, 414, "Asesoramiento real, componentes", 19, 500, MUTED, -0.2)
    b += text(40, 440, "seleccionados y envíos a toda la provincia.", 19, 500, MUTED, -0.2)
    b += pill(40, 700, 344, 60, "Tu consulta no molesta", 21, weight=900, fill="url(#brand)", tracking=-0.7)
    b += '<path d="M348 721h18m0 0-7-7m7 7-7 7" stroke="#fff" stroke-width="2.3" fill="none" stroke-linecap="round"/>'
    b += text(40, 806, "WhatsApp", 15, 800, "#39E58C", 1.2)
    b += text(40, 840, WHATSAPP, 25, 900, WHITE, -0.7)
    b += text(40, 872, f"{IG}   ·   {WEB}", 15, 700, MUTED, -0.1)
    return wrap(w, h, b)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in {
        "stream_top_horizontal_1200x120": ad_top,
        "stream_left_stack_600x1080": ad_left_stack,
        "main_banner_stream_1600x900": ad_main,
        "banner_grid_800x900": ad_grid,
    }.items():
        (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
        print(name)
