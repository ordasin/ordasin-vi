# "Marea lunar": cancion original de ORDASIN VI, hecha desde cero. Reggae lento con eco, 76 pulsos por minuto, Mi menor, 32 compases que se repiten sin corte
import numpy as np, wave, sys
F=44100; BPM=76; S=int(F*60/BPM/4); C=16*S; NC=32; N=NC*C; az=np.random.default_rng(76)
hz=lambda m: 440*2**((m-69)/12)
pist={k:np.zeros((2,N)) for k in ('pad','bajo','gui','voz','bom','aro','plato')}
def pon(k,c,s,x,vol=1,pan=0):
    i=int(c*C+s*S); n=x.shape[-1]; ix=np.arange(i,i+n)%N; a=(pan+1)*np.pi/4; x=np.atleast_2d(x); pist[k][0][ix]+=x[0]*vol*np.cos(a)*1.414; pist[k][1][ix]+=x[-1]*vol*np.sin(a)*1.414
def banda(x,lo,hi): X=np.fft.rfft(x); f=np.fft.rfftfreq(x.shape[-1],1/F); return np.fft.irfft(X/(1+(f/hi)**6)*(1-1/(1+(f/lo)**6)),x.shape[-1])
def armon(f,n,br,cae,pot=1,mx=30):
    t=np.arange(n)/F; y=np.zeros(n)
    for h in range(1,int(min(mx,8000/f))+1): y+=np.sin(2*np.pi*f*h*(1+.00012*h*h)*t+h)/h**pot/(1+(f*h/br)**4)**.5*np.exp(-t*cae*(1+.22*h))
    return y
def fin(n,r=.03): t=np.arange(n)/F; return np.minimum(t/.003,1)*np.clip((n/F-t)/r,0,1)
Em,Cm,Am,Bm,G,D=(55,59,62,66),(55,59,60,64),(55,57,60,64),(54,57,59,62),(54,55,59,62),(54,57,62,64)
P=[Em,Em,Cm,Cm]*2+[Em,Cm,Am,Bm]*2+[G,D,Am,Em,G,D,Cm,Bm]+[Em,Cm,Am,Bm]*2; ra={Em:40,Cm:36,Am:45,Bm:47,G:43,D:38}
for c,ac in enumerate(P):
    r=ra[ac]; r=r if r>=40 or c%2==0 else r+0; q5=r+7; oc=r+12
    if c>=2:
        dib=[(0,r,3),(4,r,1.6),(6,q5,2),(10,oc,1.7),(12,q5,1.6),(14,r+10 if ac in(Em,Am,Bm) else r+9,1.8)] if c%2==0 else [(2,r,2),(6,oc,1.7),(8,q5,3),(13,q5-2,1.2),(14,r,2)]
        for s,m,d in dib: n=int(d*S); t=np.arange(n)/F; pon('bajo',c,s,(armon(hz(m),n,420,1.3)+.9*np.sin(2*np.pi*hz(m)*t)*np.exp(-t*1.2))*fin(n),.42)
    for s in ((4,12) if c>=4 else (4,)):                                   # guitarra a contratiempo
        for j,m in enumerate(ac): n=int(S*1.5); pon('gui',c,s+j*.045,armon(hz(m+12),n,3400,5,.8)*fin(n,.05),.085,-.35+j*.1)
    if c>=8 and c%4==3: 
        for j,m in enumerate(ac): n=int(S*8); pon('gui',c,8+j*.10,armon(hz(m+12),n,3000,1.1,.9)*fin(n,.3),.08,.3)
    for j,m in enumerate(ac):
        n=int(C*1.2); t=np.arange(n)/F; e=np.clip(t/.9,0,1)*np.clip((n/F-t)/.8,0,1); y=[sum(np.sin(2*np.pi*hz(m)*h*(1+de)*t+h*j+de*9e3)/h**1.7 for h in range(1,7) for de in l) for l in ((-.0022,.0011),(.0022,-.0011))]; pon('pad',c,0,np.array(y)*e,.055)
    if c>=4:
        t=np.arange(int(.4*F))/F; bo=np.sin(2*np.pi*(50*t+70*(1-np.exp(-t*30))/30))*np.exp(-t*9); pon('bom',c,8,bo,.62)
        if c>=16: pon('bom',c,0,bo,.34)
        t=np.arange(int(.12*F))/F; ar=(np.sin(2*np.pi*1650*t)+.6*np.sin(2*np.pi*820*t))*np.exp(-t*75)+banda(az.standard_normal(len(t)),900,6000)*np.exp(-t*110)*.6; pon('aro',c,8,ar,.30,.1)
        if c%4==3: pon('aro',c,14,ar,.22,-.3); pon('aro',c,15,ar,.16,.3)
        for s in range(0,16,2): n=int(.22*F); t=np.arange(n)/F; pon('plato',c,s+(.16 if s%4==2 else 0),banda(az.standard_normal((2,n)),7000,14500)*np.exp(-t*(22 if s==14 else 60)),.075 if s%4==0 else .045,.25)
def canta(ini,l,v):
    for c,s,m,d in l:
        n=int(d*S*.96)+int(.16*F); t=np.arange(n)/F; f=hz(m); vib=1+.005*np.sin(2*np.pi*4.8*t)*np.clip((t-.25)*3,0,1); fa=2*np.pi*np.cumsum(f*vib)/F; so=sum(np.sin(fa*h)/h**(1.15 if h%2 else 1.9) for h in range(1,12)); y=so*np.clip(t/.05,0,1)*np.clip((n/F-t)/.16,0,1)*(.8+.2*np.exp(-t*3))+banda(az.standard_normal(n),1500,5000)*.03*np.exp(-t*8); pon('voz',ini+c,s,y,v,-.1)
m1=[(0,2,71,2),(0,4,74,4),(0,8,76,6),(1,2,79,2),(1,4,76,3),(1,8,74,2),(1,10,71,5),(2,2,72,2),(2,4,76,4),(2,8,74,2),(2,10,72,2),(2,12,69,4),(3,2,71,3),(3,6,74,2),(3,8,66,7),
    (4,2,67,2),(4,4,71,4),(4,8,74,6),(5,2,76,2),(5,4,79,5),(5,10,78,2),(5,12,76,4),(6,2,72,3),(6,6,69,2),(6,8,76,7),(7,2,74,3),(7,6,73,2),(7,8,71,7)]
m2=[(0,0,83,6),(0,8,81,2),(0,10,79,5),(1,0,78,6),(1,8,81,7),(2,0,79,4),(2,4,76,3),(2,8,72,7),(3,2,71,2),(3,4,74,2),(3,6,76,9),(4,0,83,6),(4,8,86,2),(4,10,83,5),(5,0,81,6),(5,8,78,7),(6,0,79,4),(6,6,76,2),(6,8,84,7),(7,0,83,5),(7,6,78,2),(7,8,74,7)]
canta(8,m1,.15); canta(16,m2,.14); canta(24,m1,.15)
def eco(x,d,g,v,lo=300,hi=3200):
    y=np.zeros_like(x); z=x
    for i in range(1,v+1): z=banda(np.roll(z[::-1],d,1),lo,hi)*g; y+=z
    return y
def sala(x,T):
    n=int(T*1.4*F); t=np.arange(n)/F; r=banda(az.standard_normal((2,n)),250,4800)*np.exp(-t*6.9/T)*np.minimum(t/.01,1); r/=np.sqrt((r**2).sum(1,keepdims=True)); return np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(r,N),N)
for k,g in dict(bajo=.50,gui=2.3,voz=1.35,bom=1.5,aro=2.4,plato=3,pad=.9).items(): pist[k]*=g
eg=eco(pist['gui'],3*S,.62,7); ev=eco(pist['voz'],3*S,.46,5); ea=eco(pist['aro'],3*S,.60,7,500,4000)
mez=sum(pist.values())+eg*.9+ev*.6+ea*.65+sala(pist['pad']*.5+(pist['gui']+eg*.6)*.5+(pist['voz']+ev*.4)*.5+pist['aro']*.6,3.2)*.5
fr=np.fft.rfftfreq(N,1/F); mez=np.fft.irfft(np.fft.rfft(mez)*(1-1/(1+(fr/28)**4))*(1+.35/(1+(3200/np.maximum(fr,1))**2)),N)
mez/=np.percentile(abs(mez),99.7); mez=np.clip(np.tanh(mez*.95)/np.tanh(1.35)*.80,-.89,.89)
with wave.open(sys.argv[1],'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(F); w.writeframes((mez.T*32767).astype('<i2').tobytes())
print('segundos',round(N/F,1)); print('fuerza por tramo dB',[round(20*np.log10(np.sqrt((mez[:,a*C:(a+4)*C]**2).mean())),1) for a in range(0,NC,4)]); print('pico',abs(mez).max().round(2),'salto al repetir',abs(mez[:,0]-mez[:,-1]).max().round(3),'salto tipico',np.percentile(abs(np.diff(mez)),99).round(3))
for k,x in pist.items(): print(k,round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1),end='  ')
