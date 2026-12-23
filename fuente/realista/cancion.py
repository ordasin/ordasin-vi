# "Costa de neon": cancion original de ORDASIN VI, hecha desde cero. 100 pulsos por minuto, La menor, 40 compases que se repiten sin corte
import numpy as np, wave, sys
F=44100; BPM=100; S=int(F*60/BPM/4); C=16*S; NC=40; N=NC*C; az=np.random.default_rng(80)
hz=lambda m: 440*2**((m-69)/12)
pist={k:np.zeros((2,N)) for k in ('pad','bajo','arp','voz','eco','bom','caja','plato','golpe')}
def pon(k,c,s,x,vol=1,pan=0):
    i=int(c*C+s*S); n=x.shape[-1]; ix=np.arange(i,i+n)%N; a=(pan+1)*np.pi/4; x=np.atleast_2d(x)
    pist[k][0][ix]+=x[0]*vol*np.cos(a)*1.414; pist[k][1][ix]+=x[-1]*vol*np.sin(a)*1.414
def sierra(f,n,brillo,des=0,impar=False):
    # brillo: hasta donde llega el filtro (Hz), puede cambiar con el tiempo
    t=np.arange(n)/F; b=np.broadcast_to(brillo,(n,)); y=np.zeros(n); f=f*2**(des/1200); fa=az.uniform(0,6.28)
    for h in range(1,int(min(48,9000/f))+1,2 if impar else 1): y+=np.sin(2*np.pi*f*h*t+fa*h)/h/(1+(f*h/b)**4)**.5
    return y
def env(n,a,d,s,r):
    t=np.arange(n)/F; T=n/F; e=np.minimum(t/a,1)*(s+(1-s)*np.exp(-np.maximum(t-a,0)/d)); return e*np.clip((T-t)/r,0,1)
A,Fa,Do,So,Re,Mi=(57,60,64,69),(53,60,65,69),(55,60,64,67),(55,59,62,67),(57,62,65,69),(56,59,64,68)
bas={A:45,Fa:41,Do:48,So:43,Re:38,Mi:40}
V=[A,A,Fa,Fa,Re,Re,Mi,Mi]; E=[Fa,So,A,Do,Fa,So,Re,Mi]
P=[A,A,Fa,Mi]+V+V+E+[Re,Fa,A,Mi]+E                                   # 4 intro, 8 ritmo, 8 melodia, 8 estribillo, 4 respiro, 8 final
for c,ac in enumerate(P):
    fuerte=20<=c<28 or c>=32
    for j,m in enumerate(ac):                                             # colchon
        n=int(C*1.12); br=900+700*np.sin(np.pi*np.arange(n)/n)+(500 if fuerte else 0); e=env(n,.35,2,.8,.45)
        pon('pad',c,0,np.stack([sierra(hz(m),n,br,-8)+sierra(hz(m),n,br,3),sierra(hz(m),n,br,8)+sierra(hz(m),n,br,-3)])*e,.085)
    if 4<=c<28 or c>=32:                                                  # bajo a corcheas con saltos de octava
        for s in range(0,16,2):
            m=bas[ac]+(12 if s in (6,14) else 0); n=int(S*1.75); t=np.arange(n)/F; br=260+1500*np.exp(-t*16)
            pon('bajo',c,s,(sierra(hz(m),n,br)+.55*np.sin(2*np.pi*hz(m-12 if m>40 else m)*t))*env(n,.004,.16,.55,.03),.34)
    if c<4 or c>=8:                                                       # arpegio
        ord_=[0,2,1,3,2,1,3,2]; oc=[12,12,24,12,24,12,24,24]
        for s in range(16):
            k=(s+c%2*3)%8; m=ac[ord_[k]]+oc[k]; n=int(S*1.6); t=np.arange(n)/F; v=.5+.5*min(1,c/3) if c<4 else 1
            pon('arp',c,s,sierra(hz(m),n,700+3800*np.exp(-t*20),0,True)*env(n,.003,.07,.18,.03),.105*v*(1 if s%4==0 else .72),(-1)**s*.45)
# melodias: (compas, paso, nota, duracion en pasos)
m1=[(0,0,76,6),(0,6,74,2),(0,8,72,4),(0,12,69,4),(1,0,71,3),(1,3,72,3),(1,6,69,10),(2,0,72,6),(2,6,74,2),(2,8,77,6),(2,14,76,2),(3,0,74,3),(3,3,72,3),(3,6,72,10),
    (4,0,77,6),(4,6,76,2),(4,8,74,4),(4,12,69,4),(5,0,72,3),(5,3,74,3),(5,6,74,10),(6,0,71,4),(6,4,74,4),(6,8,76,8),(7,0,80,6),(7,6,76,2),(7,8,71,8)]
m2=[(0,0,81,8),(0,8,79,3),(0,11,77,3),(0,14,79,2),(1,0,79,6),(1,6,74,2),(1,8,83,8),(2,0,84,6),(2,6,83,2),(2,8,81,4),(2,12,76,4),(3,0,79,10),(3,10,76,2),(3,12,79,4),
    (4,0,81,6),(4,6,84,6),(4,12,81,4),(5,0,83,6),(5,6,79,2),(5,8,74,8),(6,0,77,4),(6,4,81,4),(6,8,86,6),(6,14,84,2),(7,0,83,6),(7,6,80,2),(7,8,76,8)]
def canta(ini,l,v,k='voz',tr=0):
    for c,s,m,d in l:
        n=int(d*S*.98)+int(.10*F); t=np.arange(n)/F; f=hz(m+tr); vib=1+.0045*np.sin(2*np.pi*5.3*t)*np.clip((t-.28)*3,0,1); fa=2*np.pi*np.cumsum(f*vib)/F; y=np.zeros((2,n)); br=1500+2400*np.exp(-t*5)
        for h in range(1,int(9000/f)+1):
            g=1/h/(1+(f*h/br)**4)**.5; y[0]+=np.sin(fa*h)*g+.6*np.sin(fa*h*1.0045+h)*g; y[1]+=np.sin(fa*h)*g+.6*np.sin(fa*h*.9955+2*h)*g
        pon(k,ini+c,s,y*env(n,.018,.5,.72,.10),v)
canta(12,m1,.115); canta(20,m2,.115); canta(32,m2,.115); canta(32,[(c,s,{81:77,79:74,77:72,83:79,84:81,76:72,86:81,74:71,80:76}[m],d) for c,s,m,d in m2],.05)
canta(28,[(0,0,74,16),(1,0,77,16),(2,0,76,16),(3,0,71,8),(3,8,80,8)],.07)
# bateria
t=np.arange(int(.42*F))/F; bombo=np.sin(2*np.pi*(47*t+118*(1-np.exp(-t*32))/32))*np.exp(-t*8.5)+.25*np.exp(-t*420)*az.standard_normal(len(t))
def banda(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(x.shape[-1],1/F); return np.fft.irfft(X/(1+(f/hi)**6)*(1-1/(1+(f/lo)**6)),x.shape[-1])
n=int(.34*F); t=np.arange(n)/F; pue=np.where(t<.23,1,np.exp(-(t-.23)*70)); cola=banda(az.standard_normal((2,n)),350,7000); caja=cola*(.75*np.exp(-t*22)+.30*pue)+.7*np.sin(2*np.pi*(185*t+3*(1-np.exp(-t*40))))*np.exp(-t*20)
def plato(d): n=int(.3*F); t=np.arange(n)/F; return banda(az.standard_normal((2,n)),7500,15000)*np.exp(-t*d)
def tom(m): n=int(.4*F); t=np.arange(n)/F; f=hz(m); return np.sin(2*np.pi*(f*t+f*.6*(1-np.exp(-t*25))/25))*np.exp(-t*8)+banda(az.standard_normal(n),200,3000)*np.exp(-t*18)*.25
for c in range(NC):
    if c<4 or 28<=c<32: continue
    for s in ((0,4,8,12) if c>=12 else (0,8,10)): pon('bom',c,s,bombo,.62)
    if c>=6:
        for s in (4,12): pon('caja',c,s,caja,.34)
    for s in range(0,16,1 if c>=12 else 2): pon('plato',c,s,plato(16 if s%4==2 else 55),.10 if s%4==2 else .055 if s%2==0 else .035,.2)
    if c in (11,19,27,39):
        for i,s in enumerate((10,11,12,13,14,15)): pon('caja',c,s,tom([57,57,52,52,45,45][i]),.40,[-.5,-.5,0,0,.5,.5][i])
for i,s in enumerate((8,10,12,13,14,15)): pon('caja',31,s,tom([60,57,55,52,48,45][i]),.40,-.5+i*.2)
n=int(2.6*F); t=np.arange(n)/F; choque=banda(az.standard_normal((2,n)),3000,13000)*np.exp(-t*1.9)
for c in (4,12,20,32): pon('golpe',c,0,choque,.13)
n=2*C; u=np.arange(n)/n; sube=banda(az.standard_normal((2,n)),1500,9000)*u**3
for c in (10,18,30): pon('golpe',c,0,sube,.10)
# el bombo hace respirar a lo demas
pu=np.ones(N); 
for c in range(12,28): 
    for q in range(4): i=c*C+q*4*S; k=np.arange(4*S); pu[i:i+4*S]=1-.50*np.exp(-k/F*9)
for c in range(32,40):
    for q in range(4): i=c*C+q*4*S; k=np.arange(4*S); pu[i:i+4*S]=1-.50*np.exp(-k/F*9)
for k,q in (('pad',1),('bajo',.8),('arp',.6)): pist[k]*=1-(1-pu)*q
for k,g in dict(pad=.58,bajo=.85,voz=1.4,arp=2.0,caja=1.6,bom=1.3,plato=2.2,golpe=1.3).items(): pist[k]*=g
# eco a corchea con puntillo y sala, dando la vuelta: por eso no se nota el corte
def eco(x,d,g,v): 
    y=np.zeros_like(x)
    for i in range(1,v+1): y+=np.roll(x if i%2 else x[::-1],i*d,1)*g**i
    return y
def sala(x,T,pre=.02):
    n=int(T*1.4*F); t=np.arange(n)/F; r=banda(az.standard_normal((2,n)),250,5200)*np.exp(-t*6.9/T)*np.minimum(t/.012,1); r/=np.sqrt((r**2).sum(1,keepdims=True)); R=np.fft.rfft(r,N); return np.roll(np.fft.irfft(np.fft.rfft(x)*R,N),int(pre*F),1)
seco=pist['pad']+pist['bajo']+pist['arp']+pist['voz']+pist['bom']+pist['caja']+pist['plato']+pist['golpe']
e_voz=eco(pist['voz'],3*S,.42,5); e_arp=eco(pist['arp'],3*S,.38,4)
mez=seco+e_voz*.75+e_arp*.6+sala(pist['pad']*.45+pist['voz']*.55+e_voz*.3+pist['arp']*.35+pist['caja']*.30+pist['golpe']*.5,2.6)*.55
mez=np.fft.irfft(np.fft.rfft(mez)*(lambda f:(1-1/(1+(f/28)**4))*(1+.35/(1+(3500/np.maximum(f,1))**2)))(np.fft.rfftfreq(N,1/F)),N)
mez/=np.percentile(abs(mez),99.7); mez=np.tanh(mez*.95)/np.tanh(1.35)*.80; mez=np.clip(mez,-.89,.89)
with wave.open(sys.argv[1],'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(F); w.writeframes((mez.T*32767).astype('<i2').tobytes())
print('segundos',N/F); print('fuerza por tramo dB',[round(20*np.log10(np.sqrt((mez[:,a*C:b*C]**2).mean())),1) for a,b in ((0,4),(4,12),(12,20),(20,28),(28,32),(32,40))])
print('pico',abs(mez).max().round(2),'salto al repetir',abs(mez[:,0]-mez[:,-1]).max().round(3),'salto tipico',np.percentile(abs(np.diff(mez)),99).round(3))
for k,x in pist.items(): print(k,round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1),end='  ')
