#!/usr/bin/env python3
# NUTRIFITPRO Flyer A6 Vorderseite (Anthrazit) - linksbündig, Header NF|Pille|HF, Fabio gespiegelt/groß
import base64, os
from PIL import ImageFont
import cairosvg
HERE=os.path.dirname(os.path.abspath(__file__))
def P(n): return os.path.join(HERE,n)
INK,WHITE,TEAL,GREY="#1C2128","#FFFFFF","#51E9DC","#C9D2DA"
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
FA=b64(P("fabio_m_hi.png")); FA_W,FA_H=2099,2503
W,H=111.0,154.0; BL=3.0
SL,SR,SB=7.0,104.0,147.0
el=[]
def add(s): el.append(s)
def text(x,y,t,sz,fill,anchor="start",bold=True):
    add(f'<text x="{x:.2f}" y="{y:.2f}" font-family="Liberation Sans" font-weight="{"700" if bold else "400"}" font-size="{sz:.2f}" fill="{fill}" text-anchor="{anchor}">{esc(t)}</text>')
def rect(x,y,w,h,fill,r=0):
    add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" ry="{r}" fill="{fill}"/>')
def img(x,y,w,h,d):
    add(f'<image x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{d}"/>')

add(f'<defs><radialGradient id="g" cx="0.28" cy="0.12" r="0.95"><stop offset="0" stop-color="{TEAL}" stop-opacity="0.15"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient></defs>')
rect(0,0,W,H,INK); rect(0,0,W,H,"url(#g)")

# Fabio (mirrored, bigger + shifted right) bottom-right, bleeds bottom+right
fw=68.0; fh=fw*FA_H/FA_W
img(W-fw+18, H-fh, fw, fh, FA)

# ---- header: NF logo (left) + HF logo (right) ----
nf_h=8.5; nf_w=nf_h*NF_W/NF_H; p=1.5
rect(SL,8,nf_w+2*p,nf_h+2*p,WHITE,r=1.6); img(SL+p,8+p,nf_w,nf_h,NF)
hf_h=6.5; hf_w=hf_h*HF_W/HF_H
hf_x=SR-(hf_w+2*p)
rect(hf_x,9,hf_w+2*p,hf_h+2*p,WHITE,r=1.6); img(hf_x+p,9+p,hf_w,hf_h,HF)

# ---- pill ABOVE eyebrow (left) + headline ----
ptxt="HANSEFIT-PARTNER"; psz=4.4; pw=tw(ptxt,psz)+psz*1.5; ph=psz*1.7
rect(SL,27,pw,ph,TEAL,r=ph/2); text(SL+pw/2,27+ph/2+psz*0.34,ptxt,psz,INK,anchor="middle")
text(SL,45,"KLEINE GRUPPEN · KONSTANZ",5.0,TEAL)
hs=min(fit("YOGA · FITNESS",SR-SL,14),fit("RÜCKEN-FIT",SR-SL,14))
text(SL,45+hs,"YOGA · FITNESS",hs,WHITE)
text(SL,45+2*hs+hs*0.05,"RÜCKEN-FIT",hs,TEAL)
text(SL,86,"in Kleinstgruppen (3–6)",6.2,WHITE,bold=False)
text(SL,95,"— mit Fabio —",6.2,GREY,bold=False)

# ---- CTA bottom-left (safe, clear of photo) ----
colw=(W-fw+18)-SL-4
text(SL,106,"Probetraining & Kursplan:",fit("Probetraining & Kursplan:",colw,6.2),WHITE)
qs=19.0; qy=109.0
rect(SL,qy,qs+5,qs+5,WHITE,r=2); img(SL+2.5,qy+2.5,qs,qs,QR)
text(SL,qy+qs+5+6,"nutrifitpro.de/hansefit",fit("nutrifitpro.de/hansefit",colw,6.0),TEAL)
text(SL,146,"Max-Stromeyer-Str. 53a · 3. OG",fit("Max-Stromeyer-Str. 53a · 3. OG",colw,4.6),GREY,bold=False)

svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n'+"\n".join(el)+"\n</svg>"
cairosvg.svg2png(bytestring=svg.encode(), write_to=P("flyer_front_preview.png"), output_width=900)
cairosvg.svg2pdf(bytestring=svg.encode(), write_to=P("flyer_front_RGB.pdf"))
print("OK")
