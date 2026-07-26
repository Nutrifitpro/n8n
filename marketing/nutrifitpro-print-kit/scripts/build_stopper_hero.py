#!/usr/bin/env python3
# NUTRIFITPRO Kundenstopper A1 (Hero) - gleiches Design wie Flyer, Datenformat 614x861, klemmsicher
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
# Datenformat 614x861 (Endformat 594x841 + je 10mm Beschnitt), klemmsicher TOP/BOT
W,H=614.0,861.0; BL=10.0
SL=44.0; SR=W-44.0; TOP=60.0; BOT=800.0
el=[]
def add(s): el.append(s)
def text(x,y,t,sz,fill,anchor="start",bold=True):
    add(f'<text x="{x:.2f}" y="{y:.2f}" font-family="Liberation Sans" font-weight="{"700" if bold else "400"}" font-size="{sz:.2f}" fill="{fill}" text-anchor="{anchor}">{esc(t)}</text>')
def rect(x,y,w,h,fill,r=0,stroke=None,sw=0):
    st=f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" ry="{r}" fill="{fill}"{st}/>')
def img(x,y,w,h,d):
    add(f'<image x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{d}"/>')

add(f'<defs><radialGradient id="g" cx="0.28" cy="0.10" r="0.95"><stop offset="0" stop-color="{TEAL}" stop-opacity="0.16"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient></defs>')
rect(0,0,W,H,INK); rect(0,0,W,H,"url(#g)")

# Fabio (gespiegelt, gross) unten-rechts, blutet unten+rechts aus
fw=372.0; fh=fw*FA_H/FA_W
img(W-fw+96, H-fh, fw, fh, FA)

# ---- header: NF logo (links) + HF logo (rechts), klemmsicher ab TOP ----
nf_h=46.0; nf_w=nf_h*NF_W/NF_H; p=8.0
rect(SL,TOP,nf_w+2*p,nf_h+2*p,WHITE,r=8); img(SL+p,TOP+p,nf_w,nf_h,NF)
hf_h=34.0; hf_w=hf_h*HF_W/HF_H
hf_x=SR-(hf_w+2*p)
rect(hf_x,TOP+4,hf_w+2*p,hf_h+2*p,WHITE,r=8); img(hf_x+p,TOP+4+p,hf_w,hf_h,HF)

# ---- Pille ueber Eyebrow (links) + Headline ----
ptxt="HANSEFIT-PARTNER"; psz=24.0; pw=tw(ptxt,psz)+psz*1.5; ph=psz*1.7
py=TOP+118
rect(SL,py,pw,ph,TEAL,r=ph/2); text(SL+pw/2,py+ph/2+psz*0.34,ptxt,psz,INK,anchor="middle")
text(SL,py+ph+40,"KLEINE GRUPPEN · KONSTANZ",27,TEAL)
hy=py+ph+40
hs=min(fit("YOGA · FITNESS",SR-SL,80),fit("RÜCKEN-FIT",SR-SL,80))
text(SL,hy+hs,"YOGA · FITNESS",hs,WHITE)
text(SL,hy+2*hs+hs*0.05,"RÜCKEN-FIT",hs,TEAL)
sy=hy+2*hs+hs*0.05
text(SL,sy+56,"in Kleinstgruppen (3–6)",33,WHITE,bold=False)
text(SL,sy+98,"— mit Fabio —",33,GREY,bold=False)

# ---- CTA unten-links (klemmsicher, frei vom Foto) ----
colw=(W-fw+96)-SL-10
text(SL,584,"Hansefit-Mitglieder trainieren",fit("Hansefit-Mitglieder trainieren",colw,27),TEAL)
text(SL,616,"dauerhaft kostenfrei",fit("dauerhaft kostenfrei",colw,27),TEAL)
text(SL,660,"Probetraining & Kursplan:",fit("Probetraining & Kursplan:",colw,29),WHITE)
qs=104.0; qy=674.0
rect(SL,qy,qs+16,qs+16,WHITE,r=10); img(SL+8,qy+8,qs,qs,QR)
tx=SL+qs+16+22
text(tx,qy+58,"nutrifitpro.de",fit("nutrifitpro.de",colw-qs-38,30),TEAL)
text(tx,qy+96,"/hansefit",fit("/hansefit",colw-qs-38,30),TEAL)

svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n'+"\n".join(el)+"\n</svg>"
cairosvg.svg2png(bytestring=svg.encode(), write_to=P("stopper_hero_preview.png"), output_width=820)
cairosvg.svg2pdf(bytestring=svg.encode(), write_to=P("stopper_hero_RGB.pdf"))
print("OK")
