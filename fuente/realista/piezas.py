# Crea las imagenes del fondo realista: olas+nubes, ciudad, luces y palmera
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
rng=np.random.default_rng(11); N=512
def fft_field(spec):
    k=np.fft.fftfreq(N)*N; kx,ky=np.meshgrid(k,k); kk=np.hypot(kx,ky); kk[0,0]=1
    a=spec(kx,ky,kk); a[0,0]=0; ph=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)); return ph*np.sqrt(a),kx,ky
# olas: espectro de mar con viento
F,kx,ky=fft_field(lambda x,y,k: np.exp(-(5/k)**2)/k**4.0*(0.18+np.abs((x*.35+y*.94)/k)**3)*np.exp(-(k/110)**2))
sx=np.real(np.fft.ifft2(1j*kx*F)); sy=np.real(np.fft.ifft2(1j*ky*F)); s=max(np.percentile(abs(sx),99.7),np.percentile(abs(sy),99.7))
# nubes: ruido con mucho detalle, algo hinchado
C,_,_=fft_field(lambda x,y,k: 1/(k**3.1+6)*np.exp(-(k/170)**2)); c=np.real(np.fft.ifft2(C)); c=(c-c.mean())/c.std()
C2,_,_=fft_field(lambda x,y,k: np.exp(-((k-14)/9)**2)); c2=np.real(np.fft.ifft2(C2)); c2=np.abs(c2/c2.std())
c=c-.33*c2; r=np.argsort(np.argsort(c.ravel())).reshape(N,N)/(N*N); c=r*.6+.4*np.clip((c-c.min())/(c.max()-c.min()),0,1)
im=np.stack([np.clip(sx/s*.5+.5,0,1),np.clip(sy/s*.5+.5,0,1),c],-1); im=np.pad(im,((1,1),(1,1),(0,0)),mode='wrap'); Image.fromarray((im*255+.5).astype('uint8')).save('olas.png',optimize=True)
# ciudad
W,H,S=3072,384,2; rr=np.random.default_rng(5)
dia=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); luz=Image.new('RGB',(W*S,H*S),0)
def torre(x,w,h,capa):
    global dia,luz
    g=ImageDraw.Draw(dia); l=ImageDraw.Draw(luz); y=H*S-h; tono=rr.choice([0,1,2,3]); base=[(196,190,182),(150,166,182),(214,204,190),(112,132,150)][tono]; hz=[.62,.34,.0][capa]
    def col(k,b=base): return tuple(int(v*k*(1-hz)+q*hz) for v,q in zip(b,(176,190,206)))+(255,)
    lado=int(w*rr.uniform(.18,.38)); g.rectangle([x,y,x+w,H*S],fill=col(.80)); g.rectangle([x+w-lado,y,x+w,H*S],fill=col(1.02)); l.rectangle([x,y,x+w,H*S],fill=(0,0,0))
    piso=int(rr.integers(9,13)); vert=rr.random()<.3; vid=(70,92,112)
    for yy in range(y+8,H*S-4,piso):
        if vert: continue
        g.rectangle([x+3,yy,x+w-lado-3,yy+piso*.55],fill=col(.92,vid)); g.rectangle([x+w-lado+2,yy,x+w-3,yy+piso*.55],fill=col(1.25,vid))
    if vert:
        for xx in range(x+4,x+w-4,10): g.rectangle([xx,y+8,xx+5,H*S],fill=col(.95 if xx<x+w-lado else 1.3,vid))
    p=[.30,.42,.5][capa]*rr.uniform(.35,1.15)
    for yy in range(y+8,H*S-4,piso):
        fila=rr.random()<.06
        for xx in range(x+4,x+w-6,8):
            if fila or rr.random()<p:
                k=rr.uniform(.25,1)*[.45,.7,1][capa]; c=[(255,196,120),(255,222,170),(210,228,255),(255,170,96)][rr.choice(4,p=[.4,.3,.18,.12])]; l.rectangle([xx,yy+1,xx+4,yy+piso*.5],fill=tuple(int(v*k) for v in c))
    t=rr.random()
    if t<.35: a=int(w*.25); hh=int(rr.integers(10,34)); g.rectangle([x+a,y-hh,x+w-a,y],fill=col(.86)); y-=hh
    elif t<.5: g.polygon([(x,y),(x+w*.5,y-w*.35),(x+w,y)],fill=col(.9)); y-=int(w*.35)
    if h>H*S*.55 and rr.random()<.8: m=int(rr.integers(26,64)); xm=x+w//2; g.rectangle([xm-1,y-m,xm+1,y],fill=col(.6)); l.ellipse([xm-4,y-m-4,xm+4,y-m+4],fill=(255,60,50))
    if capa==2 and rr.random()<.16:
        c=[(255,60,170),(60,220,255),(255,120,60)][rr.integers(3)]; l.rectangle([x,H*S-h,x+w,H*S-h+4],fill=c)
        if rr.random()<.5: l.rectangle([x,H*S-h,x+3,H*S],fill=c)
def perfil(u): return .20+.55*np.exp(-((u-.70)/.10)**2)+.42*np.exp(-((u-.24)/.13)**2)+.20*np.exp(-((u-.47)/.05)**2)
for capa in range(3):
    x=-20
    while x<W*S:
        w=int(rr.integers([44,50,46][capa],[96,116,120][capa])); u=x/(W*S); h=int(H*S*min(.86,perfil(u)*[1.0,.86,.52][capa]*rr.uniform(.45,1.12)));
        if capa<2 or rr.random()<.8: torre(x,w,max(26,h),capa)
        x+=int(w*[.8,.95,1.0][capa])+int(rr.integers(0,[10,40,34][capa]))
g=ImageDraw.Draw(dia) # arboles y orilla
for i in range(2600):
    x=rr.integers(0,W*S); r=rr.integers(5,13); v=rr.uniform(.6,1.1); g.ellipse([x-r,H*S-r*1.2-rr.integers(0,8),x+r,H*S+r],fill=(int(48*v),int(72*v),int(50*v),255))
g.rectangle([0,H*S-5,W*S,H*S],fill=(120,112,100,255))
l=ImageDraw.Draw(luz)
for x in range(0,W*S,46): l.ellipse([x,H*S-12,x+5,H*S-7],fill=(255,190,110))
dia=dia.resize((W,H),Image.LANCZOS); luz=luz.resize((W,H),Image.LANCZOS)
a=np.asarray(luz).astype(float); b=np.asarray(luz.filter(ImageFilter.GaussianBlur(5))).astype(float); luz=Image.fromarray(np.clip(a*1.1+b*1.0,0,255).astype('uint8'))
dia.save('ciudad.png',optimize=True); luz.save('luces.png',optimize=True)
# palmera: tronco y copa por separado
def bez(p,t): a,b,c=[np.array(q,float) for q in p]; return (1-t)**2*a+2*t*(1-t)*b+t*t*c
R=2; TW,TH=420,1300; tr=Image.new('RGBA',(TW*R,TH*R),(0,0,0,0)); g=ImageDraw.Draw(tr); P=[(110,1300),(120,650),(300,30)]
for i in range(1500):
    t=i/1500; q=bez(P,t); an=(30*(1-t)**1.6+15+ (18*max(0,1-t*9)))/1; an*=.62; anillo=(t*62)%1; k=.62+.38*anillo; g.line([(q[0]-an)*R,q[1]*R,(q[0]+an)*R,(q[1]+1.5)*R],fill=(0,0,0,255),width=4)
    n=10
    for j in range(n):
        u=j/n; s=.30+.95*u**1.4; c=(np.array([150,122,96])*k*s).clip(0,255).astype(int); g.line([(q[0]-an+2*an*u)*R,q[1]*R,(q[0]-an+2*an*(u+1/n))*R,(q[1]+1.5)*R],fill=tuple(c)+(255,),width=4)
tr.resize((TW,TH),Image.LANCZOS).save('tronco.png',optimize=True)
Q=1400; co=Image.new('RGBA',(Q*R,Q*R),(0,0,0,0)); g=ImageDraw.Draw(co); cx=cy=Q/2
hojas=[(an,rr.uniform(.72,1.1)) for an in np.linspace(-205,25,17)+rr.uniform(-7,7,17)]; hojas+=[(a,rr.uniform(.6,.8)) for a in (28,52,128,152,78,104)]
rr.shuffle(hojas)
g.ellipse([(cx-30)*R,(cy-34)*R,(cx+30)*R,(cy+44)*R],fill=(74,70,38,255))
for idx,(an,l) in enumerate(hojas):
    a=np.radians(an); L=590*l; dx,dy=np.cos(a),np.sin(a); cae=300*(.35+.65*abs(dx))*l
    p0=(cx,cy); p1=(cx+dx*L*.55,cy+dy*L*.62-60*(dy<.2)); p2=(cx+dx*L*.98,cy+dy*L*.55+cae*.8); prof=.55+.45*idx/len(hojas)
    n=80
    for i in range(4,n):
        t=i/n; q=bez((p0,p1,p2),t); q2=bez((p0,p1,p2),min(1,t+.01)); tg=(q2-q); tg/=np.hypot(*tg)+1e-9; no=np.array([-tg[1],tg[0]])
        lar=104*np.sin(np.pi*min(1,t*.90+.13))**.7*l*rr.uniform(.7,1.12)
        for sg in (-1,1):
            d=tg*.62+no*sg*.80; d/=np.hypot(*d); f1=q+d*lar*.55; f2=q+d*lar+np.array([0,lar*(.38+.45*t)*rr.uniform(.7,1.2)]); w=5.6*(1-.45*t)
            up=-(no*sg)[1]; luzk=(.55+.50*max(0,up)+.12*rr.uniform(-1,1))*prof; am=rr.random()<.07
            c=(np.array([132,128,58] if am else [74,112,48])*luzk*1.25).clip(0,255).astype(int); m=np.array([-d[1],d[0]])*w/2
            g.polygon([tuple((v*R).tolist()) for v in (q-m,f1-m*.9,f2,f1+m*.9,q+m)],fill=tuple(int(v) for v in c)+(255,))
    pts=[tuple((bez((p0,p1,p2),t)*R).tolist()) for t in np.linspace(0,1,40)]; g.line(pts,fill=(int(120*prof),int(124*prof),int(66*prof),255),width=5)
for i in range(9): x=cx+rr.uniform(-34,34); y=cy+rr.uniform(8,48); r=17; g.ellipse([(x-r)*R,(y-r)*R,(x+r)*R,(y+r)*R],fill=(70,66,34,255)); g.ellipse([(x-r*.5)*R,(y-r*.7)*R,(x+r*.3)*R,(y)*R],fill=(104,98,54,255))
co.resize((Q,Q),Image.LANCZOS).save('copa.png',optimize=True)
