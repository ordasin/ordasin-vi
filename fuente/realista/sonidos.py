# Hace los sonidos de la 1.5 (truenos e intro) desde cero, con ruido y senos
import numpy as np, wave, os
F=44100; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','sonidos'))
def filtro(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/F); X*=1/(1+(f/hi)**4)*(1-1/(1+(f/lo)**4)); return np.fft.irfft(X,len(x))
def guarda(n,l,r,p):
    m=max(abs(l).max(),abs(r).max()); d=np.stack([l,r],1)/m*p; k=int(F*.05); d[-k:]*=np.linspace(1,0,k)[:,None]
    with wave.open(n,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(F); w.writeframes((d*32767).astype('<i2').tobytes())
for i,(s,d) in enumerate(((11,6.5),(23,7.5),(37,5.5))):
    g=np.random.default_rng(s); n=int(F*d); t=np.arange(n)/F; c=[]
    for lado in (0,1):
        base=filtro(g.standard_normal(n),28,150); base/=base.std(); env=np.zeros(n)
        for _ in range(7): a=g.uniform(0,d*.45); env+=g.uniform(.3,1)*np.where(t>a,(1-np.exp(-(t-a)*9))*np.exp(-(t-a)*g.uniform(.9,1.9)),0)
        chas=filtro(g.standard_normal(n),200,1500); chas/=chas.std(); c.append(base*env+chas*.16*np.exp(-t*3.2)*(1-np.exp(-t*40)))
    guarda(f'trueno{i+1}.wav',c[0]*.8+c[1]*.35,c[1]*.8+c[0]*.35,.8)
g=np.random.default_rng(5); d=6.6; n=int(F*d); t=np.arange(n)/F; gol=1.95; c=[]
for lado in (0,1):
    aire=filtro(g.standard_normal(n),180,2600); aire/=aire.std(); sube=np.clip(t/gol,0,1)**3*np.where(t<gol,1,np.exp(-(t-gol)*5)); u=np.clip(t-gol,0,None); on=t>=gol
    gr=np.sin(2*np.pi*(44*u+18*(1-np.exp(-u*7))/7))*np.exp(-u*1.5)*on; bri=sum(np.sin(2*np.pi*fr*(1+(.0015 if lado else -.0015))*u+k)*a for k,(fr,a) in enumerate(((130.8,.5),(196,.42),(261.6,.34),(329.6,.26),(392,.2),(523.3,.12))))*(1-np.exp(-u*3))*np.exp(-u*.75)*on
    c.append(aire*.10*sube+gr*.95+bri*.26)
guarda('intro.wav',c[0],c[1],.75)
