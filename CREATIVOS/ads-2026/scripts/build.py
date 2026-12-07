"""Build the COMETA G ad artboards (HTML) for the four stream formats."""
from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
OUT = ROOT / "build"

WHATSAPP = "+54 9 2964 696717"
WEB = "cometag.store"
IG = "@cometagtdf"

BASE_CSS = """
@font-face {
  font-family: 'Inter';
  src: url('../assets/fonts/inter-latin.woff2') format('woff2');
  font-weight: 100 900;
  font-style: normal;
  font-display: block;
}
* { margin:0; padding:0; box-sizing:border-box; }
html, body { background:#07070A; }
body {
  font-family:'Inter', 'Segoe UI', Arial, sans-serif;
  color:#fff;
  overflow:hidden;
  -webkit-font-smoothing:antialiased;
  text-rendering:geometricPrecision;
}
.ad { position:relative; overflow:hidden; background:#07070A; }
.bg { position:absolute; inset:0; }
.bg::before {
  content:''; position:absolute; inset:-20%;
  background:
    radial-gradient(48% 62% at 8% 12%, rgba(229,38,78,.55) 0%, rgba(229,38,78,0) 60%),
    radial-gradient(55% 70% at 92% 88%, rgba(122,77,255,.50) 0%, rgba(122,77,255,0) 62%),
    radial-gradient(40% 50% at 62% 22%, rgba(225,67,166,.28) 0%, rgba(225,67,166,0) 65%);
  filter: blur(18px);
}
.bg::after {
  content:''; position:absolute; inset:0;
  background-image:
    linear-gradient(to right, rgba(255,255,255,.045) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(255,255,255,.035) 1px, transparent 1px);
  background-size: 64px 64px;
  mask-image: radial-gradient(120% 100% at 50% 40%, #000 20%, transparent 78%);
}
.vignette { position:absolute; inset:0; background: radial-gradient(120% 90% at 50% 45%, rgba(0,0,0,0) 30%, rgba(0,0,0,.72) 100%); }
.streak {
  position:absolute; width:160%; height:1px; transform:rotate(-14deg);
  background:linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(225,67,166,.55) 40%, rgba(122,77,255,.5) 60%, rgba(255,255,255,0) 100%);
  opacity:.5;
}
.glowline { position:absolute; height:4px; background:linear-gradient(90deg,#E5264E,#E143A6 50%,#7A4DFF); }

.logo { position:relative; border-radius:50%; overflow:hidden; box-shadow:0 0 0 1px rgba(255,255,255,.14), 0 18px 48px rgba(229,38,78,.28), 0 0 90px rgba(122,77,255,.25); }
.logo img { width:100%; height:100%; display:block; object-fit:cover; }

.grad { background:linear-gradient(92deg,#FF3D63 0%,#E143A6 46%,#9B6BFF 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.eyebrow { font-weight:800; letter-spacing:.2em; text-transform:uppercase; color:#F05AB4; }
.head { font-weight:900; text-transform:uppercase; letter-spacing:-.028em; line-height:.9; }
.sub { color:#D9D3E2; font-weight:500; }

.chip { display:inline-flex; align-items:center; gap:10px; border-radius:999px; background:rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.16); backdrop-filter:blur(8px); font-weight:800; letter-spacing:.02em; white-space:nowrap; }
.chip .dot { width:8px; height:8px; border-radius:50%; background:linear-gradient(135deg,#E5264E,#7A4DFF); box-shadow:0 0 12px rgba(225,67,166,.9); }
.cta { display:inline-flex; align-items:center; gap:12px; border-radius:999px; background:linear-gradient(96deg,#E5264E,#E143A6 52%,#7A4DFF); font-weight:900; color:#fff; box-shadow:0 16px 40px rgba(225,67,166,.38), inset 0 1px 0 rgba(255,255,255,.35); }
.row { display:flex; align-items:center; }
.mono { font-variant-numeric:tabular-nums; }
.icon { flex:0 0 auto; display:block; }
"""

ICONS = {
    "wa": """<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" aria-hidden="true">
<circle cx="12" cy="12" r="11" fill="#25D366"/>
<path d="M8.4 7.4c.2-.3.5-.3.7-.3h.6c.2 0 .4 0 .6.5l.8 1.9c.1.3 0 .5-.1.6l-.5.6c-.2.2-.3.4-.1.7.5.9 1.3 1.7 2.2 2.2.3.2.5.1.7-.1l.6-.7c.2-.2.4-.2.7-.1l1.9.9c.3.1.4.2.4.4v.7c0 .2 0 .4-.3.6-.7.6-1.7.9-2.7.6-2.4-.6-4.6-2.7-5.3-5.2-.3-1 0-2 .6-2.7z" fill="#fff"/>
</svg>""",
    "ig": """<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" aria-hidden="true">
<rect x="2.5" y="2.5" width="19" height="19" rx="5.5" stroke="#F05AB4" stroke-width="2"/>
<circle cx="12" cy="12" r="4.6" stroke="#fff" stroke-width="2"/>
<circle cx="17.6" cy="6.4" r="1.3" fill="#fff"/>
</svg>""",
    "globe": """<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" aria-hidden="true">
<circle cx="12" cy="12" r="9.2" stroke="#fff" stroke-width="1.8"/>
<ellipse cx="12" cy="12" rx="4" ry="9.2" stroke="#fff" stroke-width="1.6"/>
<path d="M3.2 9h17.6M3.2 15h17.6" stroke="#fff" stroke-width="1.6"/>
</svg>""",
    "bolt": """<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" aria-hidden="true">
<path d="M13.5 2.5 5 13.2h5.2l-1.1 8.3L18.6 10h-5.4l.3-7.5Z" fill="url(#bg1)"/>
<defs><linearGradient id="bg1" x1="5" y1="3" x2="19" y2="21" gradientUnits="userSpaceOnUse"><stop stop-color="#FF3D63"/><stop offset=".5" stop-color="#E143A6"/><stop offset="1" stop-color="#8A5BFF"/></linearGradient></defs>
</svg>""",
}


def icon(name: str, size: int = 24) -> str:
    return ICONS[name].format(s=size)


def page(name: str, w: int, h: int, body: str, css: str = "") -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    doc = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>COMETA G · {name}</title>
<style>{BASE_CSS}
.ad {{ width:{w}px; height:{h}px; }}
{css}</style></head>
<body><div class="ad">{body}</div></body></html>"""
    path = OUT / f"{name}.html"
    path.write_text(doc, encoding="utf-8")
    return path


def url(p: Path) -> str:
    return p.resolve().as_uri()


LOGO = url(ASSETS / "logo-cometa.jpg")
PC = url(ASSETS / "product" / "pc-hero.png")
COOLER = url(ASSETS / "product" / "cooler-hero.png")


# --------------------------------------------------------------------------- 120x1200
def stream_top_horizontal() -> Path:
    css = """
    .ad { background:#07070A; }
    .inner { position:absolute; inset:0; display:flex; align-items:center; gap:22px; padding:0 30px; }
    .logo { width:74px; height:74px; flex:0 0 auto; }
    .head { font-size:34px; white-space:nowrap; }
    .kicker { margin-top:6px; font-size:15px; font-weight:700; letter-spacing:.16em; text-transform:uppercase; color:#CDBBD6; }
    .right { margin-left:auto; display:flex; align-items:center; gap:20px; }
    .wa { display:flex; align-items:center; gap:11px; padding:11px 20px 11px 12px; }
    .wa .n { font-size:24px; font-weight:900; letter-spacing:-.01em; }
    .web { display:flex; align-items:center; gap:9px; font-size:21px; font-weight:800; color:#fff; }
    .web span { color:#F05AB4; }
    .glowline { left:0; right:0; bottom:0; height:5px; }
    .bg::before { opacity:.85; }
    """
    body = f"""
    <div class="bg"></div><div class="vignette"></div>
    <div class="inner">
      <div class="logo"><img src="{LOGO}" alt="COMETA G"></div>
      <div>
        <div class="head">ARMÁ TU <span class="grad">PC GAMER</span></div>
        <div class="kicker">Insumos informáticos · Tierra del Fuego</div>
      </div>
      <div class="right">
        <div class="chip wa">{icon('wa', 34)}<span class="n mono">{WHATSAPP}</span></div>
        <div class="web">{icon('globe', 26)}<span>{WEB}</span></div>
      </div>
    </div>
    <div class="glowline"></div>
    """
    return page("stream_top_horizontal_1200x120", 1200, 120, body, css)


# --------------------------------------------------------------------------- 600x1080
def stream_left_stack() -> Path:
    css = """
    .ad { width:600px; height:1080px; }
    .content { position:absolute; inset:0; padding:46px 44px 0; display:flex; flex-direction:column; }
    .logo { width:132px; height:132px; }
    .eyebrow { margin-top:30px; font-size:15px; }
    .head { margin-top:16px; font-size:86px; }
    .sub { margin-top:24px; font-size:22px; line-height:1.42; max-width:470px; }
    .product { position:absolute; right:-96px; bottom:96px; width:720px; filter:drop-shadow(0 40px 60px rgba(0,0,0,.6)) drop-shadow(0 0 90px rgba(225,67,166,.4)); }
    .fade { position:absolute; left:0; right:0; bottom:0; height:430px; background:linear-gradient(to top,#07070A 22%, rgba(7,7,10,.92) 45%, rgba(7,7,10,0) 100%); }
    .footer { position:absolute; left:44px; right:44px; bottom:40px; }
    .cta { height:66px; padding:0 30px; font-size:25px; letter-spacing:-.01em; }
    .cta .arrow { font-size:26px; }
    .data { margin-top:22px; display:flex; flex-direction:column; gap:12px; }
    .wa { display:flex; align-items:center; gap:12px; font-size:29px; font-weight:900; letter-spacing:-.015em; }
    .meta { display:flex; align-items:center; gap:16px; font-size:19px; font-weight:700; color:#D9D3E2; }
    .meta .sep { width:1px; height:18px; background:rgba(255,255,255,.22); }
    .streak { top:52%; left:-20%; }
    """
    body = f"""
    <div class="bg"></div><div class="vignette"></div>
    <div class="streak"></div>
    <img class="product" src="{PC}" alt="">
    <div class="fade"></div>
    <div class="content">
      <div class="logo"><img src="{LOGO}" alt="COMETA G"></div>
      <div class="eyebrow">Computación gamer · TDF</div>
      <div class="head">ARMÁ TU<br><span class="grad">PC A MEDIDA</span></div>
      <div class="sub">Componentes, periféricos y notebooks con asesoramiento real y stock local.</div>
    </div>
    <div class="footer">
      <div class="cta">Tu consulta no molesta <span class="arrow">→</span></div>
      <div class="data">
        <div class="wa">{icon('wa', 34)}<span class="mono">{WHATSAPP}</span></div>
        <div class="meta">{icon('ig', 24)}<span>{IG}</span><span class="sep"></span>{icon('globe', 24)}<span>{WEB}</span></div>
      </div>
    </div>
    """
    return page("stream_left_stack_600x1080", 600, 1080, body, css)


# --------------------------------------------------------------------------- 1600x900
def main_banner_stream() -> Path:
    css = """
    .ad { width:1600px; height:900px; }
    .content { position:absolute; inset:0; padding:64px 70px; display:flex; flex-direction:column; }
    .logo { width:150px; height:150px; }
    .eyebrow { margin-top:34px; font-size:17px; }
    .head { margin-top:20px; font-size:104px; }
    .sub { margin-top:26px; font-size:27px; line-height:1.4; max-width:660px; }
    .chips { margin-top:30px; display:flex; gap:12px; }
    .chip { height:44px; padding:0 20px; font-size:16px; color:#EDE7F2; }
    .product { position:absolute; right:20px; bottom:-30px; height:880px; filter:drop-shadow(0 50px 70px rgba(0,0,0,.6)) drop-shadow(0 0 120px rgba(225,67,166,.38)); }
    .fade { position:absolute; inset:0; background:linear-gradient(100deg, rgba(7,7,10,.96) 26%, rgba(7,7,10,.72) 46%, rgba(7,7,10,0) 68%); }
    .footer { margin-top:auto; display:flex; align-items:center; gap:26px; }
    .cta { height:78px; padding:0 38px; font-size:30px; }
    .wa { display:flex; align-items:center; gap:14px; font-size:34px; font-weight:900; letter-spacing:-.02em; }
    .meta { display:flex; align-items:center; gap:12px; font-size:21px; font-weight:800; color:#E7E0EC; }
    .glowline { left:70px; width:520px; bottom:0; height:5px; }
    .streak { top:20%; left:-10%; }
    """
    body = f"""
    <div class="bg"></div><div class="vignette"></div>
    <div class="streak"></div>
    <img class="product" src="{PC}" alt="">
    <div class="fade"></div>
    <div class="content">
      <div class="logo"><img src="{LOGO}" alt="COMETA G"></div>
      <div class="eyebrow">Computación gamer · Tierra del Fuego</div>
      <div class="head">ARMÁ TU<br><span class="grad">PC GAMER</span></div>
      <div class="sub">Elegí los componentes, nosotros la armamos. Asesoramiento real, stock local y envíos a toda la provincia.</div>
      <div class="chips">
        <div class="chip"><span class="dot"></span>STOCK LOCAL</div>
        <div class="chip"><span class="dot"></span>ENVÍOS A TDF</div>
        <div class="chip"><span class="dot"></span>PREVENTA</div>
      </div>
      <div class="footer">
        <div class="cta">Tu consulta no molesta <span>→</span></div>
        <div class="wa">{icon('wa', 40)}<span class="mono">{WHATSAPP}</span></div>
        <div class="meta">{icon('ig', 26)}<span>{IG}</span></div>
        <div class="meta">{icon('globe', 26)}<span>{WEB}</span></div>
      </div>
    </div>
    <div class="glowline"></div>
    """
    return page("main_banner_stream_1600x900", 1600, 900, body, css)


# --------------------------------------------------------------------------- 800x900
def banner_grid() -> Path:
    css = """
    .ad { width:800px; height:900px; }
    .content { position:absolute; inset:0; padding:38px 40px; display:flex; flex-direction:column; }
    .top { display:flex; align-items:center; justify-content:space-between; }
    .logo { width:96px; height:96px; }
    .tag { display:inline-flex; align-items:center; gap:8px; padding:9px 16px; border-radius:999px; background:rgba(229,38,78,.16); border:1px solid rgba(240,90,180,.45); font-size:14px; font-weight:900; letter-spacing:.12em; text-transform:uppercase; color:#FFC2E2; }
    .head { margin-top:26px; font-size:74px; }
    .sub { margin-top:18px; font-size:21px; line-height:1.4; max-width:430px; }
    .product { position:absolute; right:-70px; bottom:150px; width:600px; filter:drop-shadow(0 34px 50px rgba(0,0,0,.6)) drop-shadow(0 0 80px rgba(225,67,166,.35)); }
    .fade { position:absolute; left:0; right:0; bottom:0; height:330px; background:linear-gradient(to top,#07070A 30%, rgba(7,7,10,.9) 55%, rgba(7,7,10,0) 100%); }
    .footer { margin-top:auto; position:relative; }
    .cta { height:62px; padding:0 26px; font-size:23px; }
    .wa { margin-top:16px; display:flex; align-items:center; gap:10px; font-size:25px; font-weight:900; }
    .meta { margin-top:10px; display:flex; align-items:center; gap:10px; font-size:18px; font-weight:700; color:#D9D3E2; }
    .streak { top:60%; }
    """
    body = f"""
    <div class="bg"></div><div class="vignette"></div>
    <div class="streak"></div>
    <img class="product" src="{PC}" alt="">
    <div class="fade"></div>
    <div class="content">
      <div class="top">
        <div class="logo"><img src="{LOGO}" alt="COMETA G"></div>
        <div class="tag">Stock local · TDF</div>
      </div>
      <div class="head">ARMÁ TU<br><span class="grad">PC GAMER</span></div>
      <div class="sub">Asesoramiento real, componentes seleccionados y envíos a toda la provincia.</div>
      <div class="footer">
        <div class="cta">Tu consulta no molesta <span>→</span></div>
        <div class="wa">{icon('wa', 30)}<span class="mono">{WHATSAPP}</span></div>
        <div class="meta">{icon('ig', 22)}<span>{IG}</span><span style="opacity:.4">·</span>{icon('globe', 22)}<span>{WEB}</span></div>
      </div>
    </div>
    """
    return page("banner_grid_800x900", 800, 900, body, css)


if __name__ == "__main__":
    for fn in (stream_top_horizontal, stream_left_stack, main_banner_stream, banner_grid):
        print(fn())
