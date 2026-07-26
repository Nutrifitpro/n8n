#!/usr/bin/env python3
# NUTRIFITPRO Fensterfolie - 7 Fenster = F I T N E S S (ein Buchstabe pro Scheibe)
import base64, os
from PIL import ImageFont
import cairosvg
HERE=os.path.dirname(os.path.abspath(__file__))
def P(n): return os.path.join(HERE,n)
INK,WHITE,TEAL="#1C2128","#FFFFFF","#51E9DC"
FB="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
def b64(p):
    with open(p,"rb") as f: return base64.b64encode(f.read()).decode()
NF=b64(P("nf_logo.png")); NF_W,NF_H=3778,2683
WORD="FITNESS"

# ================= 1) FASSADEN-MOCKUP (7 Fenster) =================
def facade():
    Wd,Hd=1540,520
    el=[f'<rect width="{Wd}" height="{Hd}" fill="#c9c6c0"/>']  # Wandputz
    # dezente Wandstruktur
    el.append(f'<rect width="{Wd}" height="26" y="0" fill="#000000" opacity="0.06"/>')
    el.append(f'<rect width="{Wd}" height="30" y="{Hd-30}" fill="#000000" opacity="0.10"/>')
    n=7; sm=54; gap=26
    ww=(Wd-2*sm-gap*(n-1))/n; wh=300; wy=84
    # Fensterbank
    el.append(f'<rect x="{sm-10}" y="{wy+wh}" width="{Wd-2*sm+20}" height="16" fill="#a8a49d"/>')
    defs=(f'<defs><linearGradient id="glass" x1="0" y1="0" x2="0.3" y2="1">'
          f'<stop offset="0" stop-color="#20323a"/><stop offset="0.5" stop-color="#16242b"/>'
          f'<stop offset="1" stop-color="#0e181d"/></linearGradient></defs>')
    el.insert(0,defs)
    for i,ch in enumerate(WORD):
        x=sm+i*(ww+gap)
        # Rahmen (Alu dunkel)
        el.append(f'<rect x="{x-5:.1f}" y="{wy-5}" width="{ww+10:.1f}" height="{wh+10}" rx="4" fill="#2a2d31"/>')
        # Glas
        el.append(f'<rect x="{x:.1f}" y="{wy}" width="{ww:.1f}" height="{wh}" fill="url(#glass)"/>')
        # Reflexstreifen
        el.append(f'<polygon points="{x:.1f},{wy} {x+ww*0.42:.1f},{wy} {x+ww*0.16:.1f},{wy+wh} {x:.1f},{wy+wh}" fill="#ffffff" opacity="0.05"/>')
        # untere Hälfte Milchglas/Frost (Sichtschutz)
        el.append(f'<rect x="{x:.1f}" y="{wy+wh/2:.1f}" width="{ww:.1f}" height="{wh/2:.1f}" fill="#ffffff" opacity="0.70"/>')
        el.append(f'<rect x="{x:.1f}" y="{wy+wh/2-1.5:.1f}" width="{ww:.1f}" height="3" fill="#ffffff" opacity="0.30"/>')
        # Buchstabe (türkis, freigestellt/opak) - darüber
        cxx=x+ww/2; cyy=wy+wh/2
        el.append(f'<text x="{cxx:.1f}" y="{cyy:.1f}" font-family="Liberation Sans" font-weight="700" '
                  f'font-size="{wh*0.72:.0f}" fill="{TEAL}" text-anchor="middle" dominant-baseline="central">{ch}</text>')
    # kleines NUTRIFITPRO-Schild an der Wand (unter der Fensterbank)
    nf_w=126; nf_h=nf_w*NF_H/NF_W; nx=Wd/2-nf_w/2; ny=Hd-nf_h-12
    el.append(f'<rect x="{nx-10:.1f}" y="{ny-8:.1f}" width="{nf_w+20:.1f}" height="{nf_h+16:.1f}" rx="8" fill="#ffffff"/>')
    el.append(f'<image x="{nx:.1f}" y="{ny:.1f}" width="{nf_w:.1f}" height="{nf_h:.1f}" xlink:href="data:image/png;base64,{NF}"/>')
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{Wd}" height="{Hd}" viewBox="0 0 {Wd} {Hd}">'+"".join(el)+"</svg>"
    cairosvg.svg2png(bytestring=svg.encode(), write_to=P("fenster_mockup.png"), output_width=1540)

# ================= 2) EINZELNE SCHEIBE (Druckvorlage, Muster "F") =================
def tile(letter="F", Wmm=1000.0, Hmm=1500.0, transparent=True):
    BL=0.0; SAFE=60.0
    el=[]
    if not transparent:
        # Kontroll-Vorschau auf Glas-Optik + untere Hälfte Frost
        el.append(f'<rect width="{Wmm}" height="{Hmm}" fill="#16242b"/>')
        el.append(f'<rect x="0" y="{Hmm/2:.1f}" width="{Wmm}" height="{Hmm/2:.1f}" fill="#ffffff" opacity="0.70"/>')
        el.append(f'<rect x="0" y="{Hmm/2-2:.1f}" width="{Wmm}" height="4" fill="#ffffff" opacity="0.30"/>')
    cx=Wmm/2; cy=Hmm/2
    # grosser Buchstabe, füllt Scheibe mit Sicherheitsabstand
    fs=Hmm*0.7
    el.append(f'<text x="{cx:.1f}" y="{cy:.1f}" font-family="Liberation Sans" font-weight="700" '
              f'font-size="{fs:.0f}" fill="{TEAL}" text-anchor="middle" dominant-baseline="central">{letter}</text>')
    body="".join(el)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{Wmm}mm" height="{Hmm}mm" viewBox="0 0 {Wmm} {Hmm}">{body}</svg>'
    return svg

# Druck-PDF (transparent, vektor) + Vorschau (auf Glas)
svg_print=tile("F", transparent=True)
cairosvg.svg2pdf(bytestring=svg_print.encode(), write_to=P("fenster_scheibe_F_RGB.pdf"))
svg_prev=tile("F", transparent=False)
cairosvg.svg2png(bytestring=svg_prev.encode(), write_to=P("fenster_scheibe_F_preview.png"), output_width=520)

def letter_text(cx,cy,ch,fs,fill,op):
    return (f'<text x="{cx:.1f}" y="{cy:.1f}" font-family="Liberation Sans" font-weight="700" '
            f'font-size="{fs:.0f}" fill="{fill}" fill-opacity="{op}" text-anchor="middle" dominant-baseline="central">{ch}</text>')

def styles_sheet():
    ww,wh=340,510; gap=60; mx=50; topy=100
    Wd=mx*2+3*ww+2*gap; Hd=topy+wh+40
    defs=('<defs><linearGradient id="gl" x1="0" y1="0" x2="0.3" y2="1">'
          '<stop offset="0" stop-color="#22343c"/><stop offset="0.55" stop-color="#16242b"/>'
          '<stop offset="1" stop-color="#0e181d"/></linearGradient></defs>')
    el=[f'<rect width="{Wd}" height="{Hd}" fill="#cfccc6"/>', defs]
    labels=["TÜRKIS OPAK","MILCHGLAS / FROST","TÜRKIS + FROST"]
    for i,style in enumerate(["opak","frost","combo"]):
        x=mx+i*(ww+gap)
        el.append(f'<rect x="{x-5}" y="{topy-5}" width="{ww+10}" height="{wh+10}" rx="5" fill="#2a2d31"/>')
        el.append(f'<rect x="{x}" y="{topy}" width="{ww}" height="{wh}" fill="url(#gl)"/>')
        el.append(f'<polygon points="{x},{topy} {x+ww*0.4:.0f},{topy} {x+ww*0.15:.0f},{topy+wh} {x},{topy+wh}" fill="#ffffff" opacity="0.05"/>')
        cxx=x+ww/2; cyy=topy+wh/2; fs=wh*0.62
        if style=="combo":
            el.append(f'<rect x="{x}" y="{topy}" width="{ww}" height="{wh}" fill="#ffffff" opacity="0.66"/>')
            el.append(letter_text(cxx,cyy,"F",fs,TEAL,1.0))
        elif style=="frost":
            el.append(letter_text(cxx,cyy,"F",fs,"#ffffff",0.82))
        else:
            el.append(letter_text(cxx,cyy,"F",fs,TEAL,1.0))
        el.append(f'<text x="{cxx:.1f}" y="{topy-26}" font-family="Liberation Sans" font-weight="700" font-size="27" fill="#1C2128" text-anchor="middle">{labels[i]}</text>')
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{Wd}" height="{Hd}" viewBox="0 0 {Wd} {Hd}">'+"".join(el)+"</svg>"
    cairosvg.svg2png(bytestring=svg.encode(), write_to=P("fenster_styles.png"), output_width=1240)

facade()
styles_sheet()
print("OK")
