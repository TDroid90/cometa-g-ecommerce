"""COMETA G — v4: una sola pieza, 1200x720, solo colores de marca."""
from __future__ import annotations

from pathlib import Path

import svgads as S

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build4"
OUT = ROOT / "png4"

INK = "#07060C"
WHITE = "#FFFFFF"
MUTED = "#CFC7DC"
HOT = "#F5169C"

STAGE = ROOT.parent / "IMAGENES" / "Armá tu PC (1).png"
PC_NAT = ROOT / "assets" / "product" / "pc-neon.png"
COOLER = ROOT / "assets" / "product" / "cooler-hero.png"
INSIDE = ROOT / "assets" / "product" / "pc-inside.png"
PC_GRADED = ROOT / "assets" / "product" / "pc-photo.png"


def defs(w, h):
    return f"""
  <defs>
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FF2E63"/>
      <stop offset="0.5" stop-color="#E143A6"/>
      <stop offset="1" stop-color="#8A5BFF"/>
    </linearGradient>
    <radialGradient id="gRed" gradientUnits="userSpaceOnUse" cx="{w*0.02}" cy="{h*0.2}" r="{w*0.72}">
      <stop offset="0" stop-color="#E5264E" stop-opacity="0.55"/>
      <stop offset="0.5" stop-color="#E5264E" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#E5264E" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gVio" gradientUnits="userSpaceOnUse" cx="{w*0.98}" cy="{h*0.92}" r="{w*0.6}">
      <stop offset="0" stop-color="#7A4DFF" stop-opacity="0.55"/>
      <stop offset="0.5" stop-color="#7A4DFF" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#7A4DFF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gPink" gradientUnits="userSpaceOnUse" cx="{w*0.62}" cy="{h*0.06}" r="{w*0.5}">
      <stop offset="0" stop-color="#E143A6" stop-opacity="0.30"/>
      <stop offset="1" stop-color="#E143A6" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="60" height="60" patternUnits="userSpaceOnUse">
      <path d="M60 0H0V60" fill="none" stroke="rgba(255,255,255,0.055)" stroke-width="1"/>
    </pattern>
    <radialGradient id="fadeMask" gradientUnits="userSpaceOnUse" cx="{w*0.5}" cy="{h*0.45}" r="{w*0.62}">
      <stop offset="0" stop-color="#fff" stop-opacity="0.95"/>
      <stop offset="0.6" stop-color="#fff" stop-opacity="0.3"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </radialGradient>
    <mask id="gm"><rect width="{w}" height="{h}" fill="url(#fadeMask)"/></mask>
    <radialGradient id="vig" gradientUnits="userSpaceOnUse" cx="{w*0.5}" cy="{h*0.44}" r="{w*0.78}">
      <stop offset="0" stop-color="#000" stop-opacity="0"/>
      <stop offset="0.58" stop-color="#000" stop-opacity="0.14"/>
      <stop offset="1" stop-color="#000" stop-opacity="0.86"/>
    </radialGradient>
    <radialGradient id="pglow" gradientUnits="userSpaceOnUse" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#E143A6" stop-opacity="0.55"/>
      <stop offset="0.55" stop-color="#7A4DFF" stop-opacity="0.22"/>
      <stop offset="1" stop-color="#7A4DFF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="stageFade" gradientUnits="userSpaceOnUse" cx="{(w*0.72):.0f}" cy="{(h*0.55):.0f}" r="{w*0.42}">
      <stop offset="0" stop-color="#fff" stop-opacity="0.9"/>
      <stop offset="0.62" stop-color="#fff" stop-opacity="0.35"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </radialGradient>
    <mask id="sm"><rect width="{w}" height="{h}" fill="url(#stageFade)"/></mask>
    <filter id="logoGlow" x="-70%" y="-70%" width="240%" height="240%">
      <feGaussianBlur stdDeviation="16"/>
    </filter>
    <filter id="softShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="16" result="b"/>
      <feOffset in="b" dx="0" dy="22" result="o"/>
      <feFlood flood-color="#000" flood-opacity="0.9" result="c"/>
      <feComposite in="c" in2="o" operator="in" result="s"/>
      <feMerge><feMergeNode in="s"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  """


def ad(w=1200, h=720):
    b = f'<rect width="{w}" height="{h}" fill="{INK}"/>'
    b += f'<rect width="{w}" height="{h}" fill="url(#gRed)"/>'
    b += f'<rect width="{w}" height="{h}" fill="url(#gVio)"/>'
    b += f'<rect width="{w}" height="{h}" fill="url(#gPink)"/>'
    b += f'<image x="{w*0.42:.0f}" y="0" width="{w*0.66:.0f}" height="{h}" href="{S.b64(STAGE)}" preserveAspectRatio="xMidYMid slice" mask="url(#sm)" opacity="0.72"/>'
    b += f'<rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#gm)"/>'
    b += f'<rect width="{w}" height="{h}" fill="url(#vig)"/>'

    # product
    b += f'<image x="470" y="-40" width="860" height="800" href="{S.b64(INSIDE)}" preserveAspectRatio="xMidYMid slice" opacity="0.98"/>'
    b += ('<linearGradient id="ifade" x1="470" y1="0" x2="980" y2="0" gradientUnits="userSpaceOnUse">'
          f'<stop offset="0" stop-color="{INK}" stop-opacity="0.98"/>'
          f'<stop offset="0.35" stop-color="{INK}" stop-opacity="0.55"/>'
          f'<stop offset="1" stop-color="{INK}" stop-opacity="0"/>'
          '</linearGradient>')
    b += '<rect x="470" y="0" width="510" height="720" fill="url(#ifade)"/>'
    b += ('<linearGradient id="ifade2" x1="0" y1="560" x2="0" y2="720" gradientUnits="userSpaceOnUse">'
          f'<stop offset="0" stop-color="{INK}" stop-opacity="0"/>'
          f'<stop offset="1" stop-color="{INK}" stop-opacity="0.85"/>'
          '</linearGradient>')
    b += '<rect x="470" y="560" width="730" height="160" fill="url(#ifade2)"/>'
    b += f'<ellipse cx="960" cy="300" rx="330" ry="260" fill="url(#pglow)" opacity="0.55"/>'

    # left fade for legibility
    b += ('<linearGradient id="lf" x1="0" y1="0" x2="640" y2="0" gradientUnits="userSpaceOnUse">'
          f'<stop offset="0" stop-color="{INK}" stop-opacity="0.97"/>'
          f'<stop offset="0.55" stop-color="{INK}" stop-opacity="0.82"/>'
          f'<stop offset="1" stop-color="{INK}" stop-opacity="0"/>'
          '</linearGradient>')
    b += f'<rect x="0" y="0" width="640" height="{h}" fill="url(#lf)"/>'

    # logo + copy
    b += S.logo_badge(46, 42, 104)
    b += S.text(44, 226, "COMPUTACIÓN GAMER · TIERRA DEL FUEGO", 13, 800, "#F05AB4", 3.6)
    b += S.text(40, 316, "ARMÁ TU", 84, 900, WHITE, -2.6)
    b += S.text(40, 404, "PC GAMER", 84, 900, "url(#brand)", -2.6)
    b += S.text(44, 456, "Componentes, periféricos y notebooks.", 21, 500, MUTED, -0.2)
    b += S.text(44, 484, "Asesoramiento real y envíos a toda la provincia.", 21, 500, MUTED, -0.2)

    # CTA
    b += ('<rect x="44" y="530" width="392" height="64" rx="32" fill="url(#brand)"/>'
          + S.text(74, 570, "Tu consulta no molesta", 23, 900, WHITE, -0.7)
          + '<path d="M392 562h18m0 0-7-7m7 7-7 7" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

    # contact
    b += f'<circle cx="59" cy="645" r="11" fill="#25D366"/><circle cx="59" cy="645" r="5" fill="{WHITE}"/>'
    b += S.text(80, 654, S.WHATSAPP, 28, 900, WHITE, -0.7)
    b += S.text(44, 692, f"{S.IG}   ·   {S.WEB}", 15, 700, MUTED, -0.1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f"{defs(w, h)}{b}</svg>")




def ad_main_stream(w=1270, h=830):
    """Main banner del /stream (1270x830), misma familia visual que 1200x720."""
    split = 496
    b = f'<rect width="{w}" height="{h}" fill="{INK}"/>'
    b += f'<rect width="{w}" height="{h}" fill="url(#gRed)"/>'
    b += f'<rect width="{w}" height="{h}" fill="url(#gVio)"/>'
    b += f'<image x="{split}" y="-40" width="{w-split+70}" height="{h+80}" href="{S.b64(INSIDE)}" preserveAspectRatio="xMidYMid slice"/>'
    b += f'<ellipse cx="{w*0.80:.0f}" cy="{h*0.32:.0f}" rx="{w*0.26:.0f}" ry="{h*0.30:.0f}" fill="url(#pglow)" opacity="0.5"/>'
    b += (f'<linearGradient id="if1" x1="{split}" y1="0" x2="{split+250}" y2="0" gradientUnits="userSpaceOnUse">'
          f'<stop offset="0" stop-color="{INK}" stop-opacity="1"/>'
          f'<stop offset="0.40" stop-color="{INK}" stop-opacity="0.60"/>'
          f'<stop offset="1" stop-color="{INK}" stop-opacity="0"/>'
          '</linearGradient>')
    b += f'<rect x="{split}" y="0" width="250" height="{h}" fill="url(#if1)"/>'
    b += f'<rect x="0" y="0" width="{split}" height="{h}" fill="{INK}"/>'
    b += (f'<linearGradient id="if2" x1="0" y1="{h-210}" x2="0" y2="{h}" gradientUnits="userSpaceOnUse">'
          f'<stop offset="0" stop-color="{INK}" stop-opacity="0"/>'
          f'<stop offset="1" stop-color="{INK}" stop-opacity="0.9"/></linearGradient>')
    b += f'<rect x="0" y="{h-210}" width="{w}" height="210" fill="url(#if2)"/>'
    b += f'<rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#gm)"/>'
    b += f'<rect width="{w}" height="{h}" fill="url(#vig)"/>'

    b += S.logo_badge(46, 44, 110)
    b += S.text(44, 274, "COMPUTACIÓN GAMER · TIERRA DEL FUEGO", 13, 800, "#F05AB4", 3.6)
    b += S.text(40, 372, "ARMÁ TU", 90, 900, WHITE, -2.8)
    b += S.text(40, 464, "PC GAMER", 90, 900, "url(#brand)", -2.8)
    b += S.text(44, 518, "Componentes, periféricos y notebooks.", 22, 500, MUTED, -0.2)
    b += S.text(44, 548, "Asesoramiento real y envíos a toda la provincia.", 22, 500, MUTED, -0.2)

    b += ('<rect x="44" y="596" width="404" height="66" rx="33" fill="url(#brand)"/>'
          + S.text(76, 637, "Tu consulta no molesta", 24, 900, WHITE, -0.7)
          + '<path d="M402 629h18m0 0-7-7m7 7-7 7" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

    b += f'<circle cx="60" cy="719" r="11.5" fill="#25D366"/><circle cx="60" cy="719" r="5.2" fill="{WHITE}"/>'
    b += S.text(82, 729, S.WHATSAPP, 30, 900, WHITE, -0.7)
    b += S.text(44, 772, f"{S.IG}   ·   {S.WEB}", 15, 700, MUTED, -0.1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f"{defs(w, h)}{b}</svg>")


if __name__ == "__main__":
    BUILD.mkdir(parents=True, exist_ok=True)
    (BUILD / "v4_main_banner_1200x720.svg").write_text(ad(), encoding="utf-8")
    (BUILD / "v5_main_stream_1270x830.svg").write_text(ad_main_stream(), encoding="utf-8")
    print("ok")
