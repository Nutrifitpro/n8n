#!/usr/bin/env python3
# NUTRIFITPRO Kursplan A1 (Stopper-Rueckseite) - Datenformat 614x861, klemmsicher, minimalistisch
import base64, os
from PIL import ImageFont
import cairosvg
HERE=os.path.dirname(os.path.abspath(__file__))
def P(n): return os.path.join(HERE,n)
INK,WHITE,TEAL,TEAL_DK="#1C2128","#FFFFFF","#51E9DC","#0E9B8D"
FB="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
_c={}
def _f(p,s):
    k=(p,round(s,1))
    if k not in _c:_c[k]=ImageFont.truetype(p,max(1,int(s*10)))
    return _c[k]
def tw(t,s,bold=True): return _f(FB if bold else FR,s).getlength(t)/10.0
def fit(t,mw,b,bold=True):
    w=tw(t,b,bold); return b if w<=mw else b*mw/w
def esc(s): return s.replace("&","&amp;")
def b64(p):
    with open(p,"rb") as f: return base64.b64encode(f.read()).decode()
NF=b64(P("nf_logo.png")); NF_W,NF_H=3778,2683
HF=b64(P("hf_logo.png")); HF_W,HF_H=735,165
QR=b64(P("qr.png"))

W,H=614.0,861.0; M=44.0; cx=W/2      # Datenformat (Endformat 594x841 + 10mm Beschnitt)
SR=W-M; TOP=60.0; BOT=800.0          # klemmsicherer Bereich
el=[]
def add(s): el.append(s)
def text(x,y,t,sz,fill,anchor="start",bold=True,ls=0):
    lsa=f' letter-spacing="{ls}"' if ls else ''
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Liberation Sans" font-weight="{"700" if bold else "400"}" font-size="{sz:.1f}" fill="{fill}" text-anchor="{anchor}"{lsa}>{esc(t)}</text>')
def ctext(cx,y,t,maxsz,maxw,fill,bold=True,ls=0):
    sz=fit(t,maxw,maxsz,bold); text(cx,y,t,sz,fill,anchor="middle",bold=bold,ls=ls)
def rect(x,y,w,h,fill,r=0,stroke=None,sw=0):
    st=f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" ry="{r}" fill="{fill}"{st}/>')
def grect(x,y,w,h,r,fc,fo,sc,so,sw=1.4):
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" ry="{r}" fill="{fc}" fill-opacity="{fo}" stroke="{sc}" stroke-opacity="{so}" stroke-width="{sw}"/>')
def circle(cx,cy,r,fill,stroke=None,sw=0,so=1.0):
    st=f' stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{so}"' if stroke else ''
    add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"{st}/>')
def img(x,y,w,h,d):
    add(f'<image x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{d}"/>')

def build(t,outfile):
    global el; el=[]
    rect(0,0,W,H,t["bg"])
    if t.get("glow"):
        gc,go=t["glow"]
        add(f'<defs><radialGradient id="glow" cx="0.5" cy="0.06" r="0.9"><stop offset="0" stop-color="{gc}" stop-opacity="{go}"/><stop offset="1" stop-color="{gc}" stop-opacity="0"/></radialGradient></defs>')
        add(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')
    # ---- header: NF logo (links) + HF logo (rechts) ----
    nf_h=44.0; nf_w=nf_h*NF_W/NF_H; pad=8
    rect(M,TOP,nf_w+2*pad,nf_h+2*pad,WHITE,r=8,stroke=t.get("plate_str"),sw=1.2 if t.get("plate_str") else 0)
    img(M+pad,TOP+pad,nf_w,nf_h,NF)
    hf_h=32.0; hf_w=hf_h*HF_W/HF_H
    hf_x=SR-(hf_w+2*pad)
    rect(hf_x,TOP+6,hf_w+2*pad,hf_h+2*pad,WHITE,r=8,stroke=t.get("plate_str"),sw=1.2 if t.get("plate_str") else 0)
    img(hf_x+pad,TOP+6+pad,hf_w,hf_h,HF)
    # ---- eyebrow + Titel (leichter) + sub ----
    ctext(cx,TOP+112,"KLEINE GRUPPEN · 3–6 PERSONEN",25,W-2*M,t["accent"],ls=1.5)
    ctext(cx,TOP+176,"KURSPLAN",58,W-2*M,t["title"],bold=False,ls=6)
    ctext(cx,TOP+212,"Yoga · Rücken-Fit · FitMix — mit Fabio",22,W-2*M,t["sub"],bold=False)
    # ---- Raster (mehr Luft) ----
    cols=["DIENSTAG","DONNERSTAG"]; rows=["17:30","18:45"]
    grid=[[(["Yoga"],"yoga"),(["Yoga"],"yoga")],
          [(["Rücken","Fit"],"ruck"),(["FitMix"],"fit")]]
    gx=M; gy=TOP+250; gw=W-2*M; labw=90.0; gap=16.0
    colw=(gw-labw-gap*len(cols))/len(cols)
    for j,d in enumerate(cols):
        dx=gx+labw+gap+j*(colw+gap); text(dx+colw/2,gy,d,26,t["title"],anchor="middle")
    rowh=112.0; ry0=gy+20; iw=colw-24; rgap=14.0
    words=[w for row in grid for (lines,_) in row for w in lines]
    NSZ=min(fit(w,iw,44) for w in words)
    def cell(dx,y,lines,cat):
        fc,fo,sc,so=t["cat"][cat]; grect(dx,y,colw,rowh,16,fc,fo,sc,so)
        n=len(lines); lh=NSZ*1.04; top=y+rowh/2-(n*lh)/2
        for k,ln in enumerate(lines): text(dx+colw/2,top+NSZ+k*lh,ln,NSZ,t["name"],anchor="middle")
    for i,tm in enumerate(rows):
        yy=ry0+i*(rowh+rgap); text(gx,yy+rowh/2+8,tm,34,t["accent"],anchor="start")
        for j,(lines,cat) in enumerate(grid[i]):
            dx=gx+labw+gap+j*(colw+gap); cell(dx,yy,lines,cat)
    gbot=ry0+2*rowh+rgap
    # ---- Preis-Stoerer (runder Kreis, links) + Preisdetails ----
    by=gbot+58
    bx=M+56; r=54
    add(f'<g transform="rotate(-7 {bx} {by})">')
    circle(bx,by,r,t["pill_fill"])
    circle(bx,by,r-5,"none",stroke=t["pill_txt"],sw=1.6,so=0.30)
    text(bx,by-r*0.34,"ab",r*0.26,t["pill_txt"],anchor="middle")
    text(bx,by+r*0.12,"12,50 €",fit("12,50 €",r*1.5,r*0.46),t["pill_txt"],anchor="middle")
    text(bx,by+r*0.56,"pro Kurs",r*0.24,t["pill_txt"],anchor="middle")
    add('</g>')
    tx=bx+r+26; tw2=SR-tx
    text(tx,by-10,"1:1 Personal Training",fit("1:1 Personal Training",tw2,30),t["title"])
    text(tx,by+24,"flexible Termine",fit("flexible Termine",tw2,30),t["accent"])
    # ---- Hansefit-Vorteil (zentral) ----
    ctext(cx,by+80,"Hansefit-Mitglieder trainieren dauerhaft kostenfrei",24,W-2*M,t["accent"])
    # ---- QR + Anmeldung ----
    qs=54.0; qy=by+96
    rect(M,qy,qs+14,qs+14,WHITE,r=8,stroke=t.get("plate_str"),sw=1.2 if t.get("plate_str") else 0)
    img(M+7,qy+7,qs,qs,QR)
    tx2=M+qs+30
    text(tx2,qy+28,"Kursplan & Anmeldung:",22,t["title"])
    text(tx2,qy+58,"nutrifitpro.de/hansefit",fit("nutrifitpro.de/hansefit",SR-tx2,26),t["accent"])
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n'+"\n".join(el)+"\n</svg>"
    cairosvg.svg2png(bytestring=svg.encode(), write_to=P(outfile), output_width=820)
    cairosvg.svg2pdf(bytestring=svg.encode(), write_to=P(outfile.replace('.png','_RGB.pdf')))

GLd={"yoga":(TEAL,0.16,TEAL,0.60),"fit":(WHITE,0.10,WHITE,0.42),"ruck":(TEAL_DK,0.26,TEAL_DK,0.75)}
themes={
"A_anthrazit":dict(bg="#1C2128",glow=(TEAL,0.18),title=WHITE,sub="#8A939C",accent=TEAL,name=WHITE,
    pill_fill=TEAL,pill_txt=INK,cat=GLd,panel_fc=WHITE,panel_fo=0.07,panel_sc=WHITE,panel_so=0.30),
"D_hell":dict(bg="#F3F6F8",glow=(TEAL,0.16),title=INK,sub="#5A6672",accent=TEAL_DK,name=INK,
    pill_fill=TEAL,pill_txt=INK,plate_str="#DCE1E6",
    cat={"yoga":(TEAL,0.22,TEAL_DK,0.8),"fit":(INK,0.05,INK,0.22),"ruck":(TEAL_DK,0.16,TEAL_DK,0.7)},
    panel_fc=INK,panel_fo=0.05,panel_sc=INK,panel_so=0.22),
}
for name,t in themes.items():
    build(t,f"kurs_{name}.png"); print(name,"ok")
