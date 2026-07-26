#!/usr/bin/env python3
# NUTRIFITPRO Flyer A6 Rueckseite - Kursplan (Anthrazit), passend zur Vorderseite
import base64, os
from PIL import ImageFont
import cairosvg
HERE=os.path.dirname(os.path.abspath(__file__))
def P(n): return os.path.join(HERE,n)
INK,WHITE,TEAL,TEAL_DK,GREY="#1C2128","#FFFFFF","#51E9DC","#0E9B8D","#8A939C"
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
W,H=111.0,154.0; BL=3.0
M=7.0; cx=W/2; SR=W-M
el=[]
def add(s): el.append(s)
def text(x,y,t,sz,fill,anchor="start",bold=True,ls=0):
    lsa=f' letter-spacing="{ls}"' if ls else ''
    add(f'<text x="{x:.2f}" y="{y:.2f}" font-family="Liberation Sans" font-weight="{"700" if bold else "400"}" font-size="{sz:.2f}" fill="{fill}" text-anchor="{anchor}"{lsa}>{esc(t)}</text>')
def ctext(cx,y,t,maxsz,maxw,fill,bold=True,ls=0):
    sz=fit(t,maxw,maxsz,bold); text(cx,y,t,sz,fill,anchor="middle",bold=bold,ls=ls)
def rect(x,y,w,h,fill,r=0,stroke=None,sw=0):
    st=f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" ry="{r}" fill="{fill}"{st}/>')
def grect(x,y,w,h,r,fc,fo,sc,so,sw=0.6):
    add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" ry="{r}" fill="{fc}" fill-opacity="{fo}" stroke="{sc}" stroke-opacity="{so}" stroke-width="{sw}"/>')
def circle(cx,cy,r,fill,stroke=None,sw=0,so=1.0):
    st=f' stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{so}"' if stroke else ''
    add(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}"{st}/>')
def img(x,y,w,h,d):
    add(f'<image x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{d}"/>')

add(f'<defs><radialGradient id="g" cx="0.5" cy="0.05" r="0.9"><stop offset="0" stop-color="{TEAL}" stop-opacity="0.16"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient></defs>')
rect(0,0,W,H,INK); rect(0,0,W,H,"url(#g)")

# ---- header: NF logo links + HF logo rechts ----
nf_h=8.5; nf_w=nf_h*NF_W/NF_H; p=1.3
rect(M,9,nf_w+2*p,nf_h+2*p,WHITE,r=1.5); img(M+p,9+p,nf_w,nf_h,NF)
hf_h=6.0; hf_w=hf_h*HF_W/HF_H
hf_x=SR-(hf_w+2*p)
rect(hf_x,9.5,hf_w+2*p,hf_h+2*p,WHITE,r=1.5); img(hf_x+p,9.5+p,hf_w,hf_h,HF)

# ---- Titel ----
ctext(cx,28,"KLEINE GRUPPEN · 3–6 PERSONEN",4.4,W-2*M,TEAL,ls=0.3)
ctext(cx,41,"KURSPLAN",13,W-2*M,WHITE,bold=False,ls=1.4)
ctext(cx,48,"Yoga · Rücken-Fit · FitMix — mit Fabio",4.2,W-2*M,GREY,bold=False)

# ---- Raster ----
cols=["DIENSTAG","DONNERSTAG"]; rows=["17:30","18:45"]
grid=[[(["Yoga"],"yoga"),(["Yoga"],"yoga")],
      [(["Rücken","Fit"],"ruck"),(["FitMix"],"fit")]]
cat={"yoga":(TEAL,0.16,TEAL,0.60),"fit":(WHITE,0.10,WHITE,0.42),"ruck":(TEAL_DK,0.26,TEAL_DK,0.75)}
gx=M; gy=56; gw=W-2*M; labw=15.0; gap=3.0
colw=(gw-labw-gap*len(cols))/len(cols)
for j,d in enumerate(cols):
    dx=gx+labw+gap+j*(colw+gap); text(dx+colw/2,gy,d,4.4,WHITE,anchor="middle")
rowh=18.0; ry0=gy+3.0; rgap=2.5; iw=colw-4
words=[w for row in grid for (lines,_) in row for w in lines]
NSZ=min(fit(w,iw,8) for w in words)
def cell(dx,y,lines,c):
    fc,fo,sc,so=cat[c]; grect(dx,y,colw,rowh,2.4,fc,fo,sc,so)
    n=len(lines); lh=NSZ*1.02; top=y+rowh/2-(n*lh)/2
    for k,ln in enumerate(lines): text(dx+colw/2,top+NSZ+k*lh,ln,NSZ,WHITE,anchor="middle")
for i,tm in enumerate(rows):
    yy=ry0+i*(rowh+rgap); text(gx,yy+rowh/2+2,tm,6.0,TEAL,anchor="start")
    for j,(lines,c) in enumerate(grid[i]):
        dx=gx+labw+gap+j*(colw+gap); cell(dx,yy,lines,c)
gbot=ry0+2*rowh+rgap

# ---- Preis-Stoerer + 1:1 PT ----
by=gbot+12; bx=M+13; r=12.0
add(f'<g transform="rotate(-7 {bx} {by})">')
circle(bx,by,r,TEAL)
circle(bx,by,r-1.1,"none",stroke=INK,sw=0.4,so=0.30)
text(bx,by-r*0.34,"ab",r*0.26,INK,anchor="middle")
text(bx,by+r*0.14,"12,50 €",fit("12,50 €",r*1.5,r*0.46),INK,anchor="middle")
text(bx,by+r*0.56,"pro Kurs",r*0.24,INK,anchor="middle")
add('</g>')
tx=bx+r+5; tw2=SR-tx
text(tx,by-2.0,"1:1 Personal Training",fit("1:1 Personal Training",tw2,6.2),WHITE)
text(tx,by+5.5,"flexible Termine",fit("flexible Termine",tw2,6.2),TEAL)

# ---- Hansefit-Vorteil ----
ctext(cx,by+22,"Hansefit-Mitglieder trainieren",5.2,W-2*M,TEAL)
ctext(cx,by+29,"dauerhaft kostenfrei",5.2,W-2*M,TEAL)

svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n'+"\n".join(el)+"\n</svg>"
cairosvg.svg2png(bytestring=svg.encode(), write_to=P("flyer_back_preview.png"), output_width=900)
cairosvg.svg2pdf(bytestring=svg.encode(), write_to=P("flyer_back_RGB.pdf"))
print("OK gbot",round(gbot,1),"by",round(by,1),"end",round(by+31,1))
