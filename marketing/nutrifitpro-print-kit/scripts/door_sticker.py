#!/usr/bin/env python3
# Türaufkleber "WIR SIND PARTNER VON HANSEFIT" - Hinterglasaufkleber 50x30cm, eckige Kanten
import base64, os
from PIL import ImageFont
import cairosvg
HERE=os.path.dirname(os.path.abspath(__file__))
def P(n): return os.path.join(HERE,n)
# Endformat 500x300mm + 2mm Beschnitt rundum -> Datenformat 504x304, Sicherheit 5mm ab Datenrand
EW,EH=500.0,300.0; BL=2.0
W,H=EW+2*BL,EH+2*BL              # Datenformat 504x304
SAFE=5.0
NAVY,WHITE="#16223f","#FFFFFF"
FB="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
_c={}
def _f():
    if 0 not in _c:_c[0]=ImageFont.truetype(FB,200)
    return _c[0]
def tw(t,s): return _f().getlength(t)*s/200.0
def fit(t,mw,b):
    w=tw(t,b); return b if w<=mw else b*mw/w
def b64(p):
    with open(p,"rb") as f: return base64.b64encode(f.read()).decode()
HF=b64(P("hf_logo.png")); HF_W,HF_H=735,165

def build(mirror=False):
    el=[]
    def add(s): el.append(s)
    def text(x,y,s,sz,fill,anchor="middle",spacing=None):
        ls=f' letter-spacing="{spacing}"' if spacing is not None else ''
        add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Liberation Sans" font-weight="700" font-size="{sz:.1f}" fill="{fill}" text-anchor="{anchor}"{ls}>{s}</text>')
    cx=W/2
    # Hintergrund weiss (Vollbeschnitt, eckige Kanten)
    add(f'<rect width="{W}" height="{H}" fill="{WHITE}"/>')
    # Navy-Band oben (laeuft in den Beschnitt)
    navy_h=190.0
    add(f'<rect x="0" y="0" width="{W}" height="{navy_h}" fill="{NAVY}"/>')
    # Headline
    m=SAFE+42
    s1=fit("WIR SIND",W-2*m,64); s2=fit("PARTNER VON",W-2*m,64)
    hs=min(s1,s2)
    text(cx, 88, "WIR SIND", hs, WHITE, spacing=3)
    text(cx, 158, "PARTNER VON", hs, WHITE, spacing=3)
    # Hansefit-Logo im weissen Bereich
    hw=300.0; hh=hw*HF_H/HF_W
    hy=navy_h+((H-navy_h)-hh)/2
    add(f'<image x="{cx-hw/2:.1f}" y="{hy:.1f}" width="{hw:.1f}" height="{hh:.1f}" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{HF}"/>')
    body="\n".join(el)
    if mirror:
        body=f'<g transform="translate({W},0) scale(-1,1)">{body}</g>'
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n{body}\n</svg>'
    return svg,el

# Leserichtung (Standard)
svg,el=build(mirror=False)
cairosvg.svg2pdf(bytestring=svg.encode(), write_to=P("door_sticker_RGB.pdf"))
# gespiegelt (falls Datenblatt spiegelverkehrt fordert)
svgm,_=build(mirror=True)
cairosvg.svg2pdf(bytestring=svgm.encode(), write_to=P("door_sticker_mirror_RGB.pdf"))
# Vorschau auf Glas-Optik (heller Rahmen), Leserichtung
prev=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W+80}mm" height="{H+80}mm" viewBox="0 0 {W+80} {H+80}"><rect width="{W+80}" height="{H+80}" fill="#dfe3e6"/><g transform="translate(40,40)">'+"\n".join(el)+'</g></svg>'
cairosvg.svg2png(bytestring=prev.encode(), write_to=P("door_sticker_preview.png"), output_width=1000)
print("OK", W, "x", H)
