# sound.py - music and sound effects for the 22 s film, all synthesised. 120 bpm, D major. Writes sound.wav
import numpy as np, wave
SR=48000; D=22.0; N=int(SR*D); rng=np.random.default_rng(7); T=np.arange(N)/SR
dry=np.zeros((N+SR*4,2)); wet=np.zeros((N+SR*4,2))
def add(sig,t,g=1,pan=0,rev=.25):
    i=int(t*SR); sig=np.asarray(sig); st=sig if sig.ndim==2 else np.stack([sig*np.cos((pan+1)*np.pi/4),sig*np.sin((pan+1)*np.pi/4)],1)*1.2
    n=min(len(st),len(dry)-i); 
    if n>0 and i>=0: dry[i:i+n]+=st[:n]*g*(1-rev*.4); wet[i:i+n]+=st[:n]*g*rev
def tt(d): return np.arange(int(d*SR))/SR
def env(d,a,r,p=1): t=tt(d); return np.clip(t/a,0,1)**p*np.clip((d-t)/r,0,1)
def filt(x,lo=0,hi=1e9,sl=1.0):   # smooth FFT band filter
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)+1e-6; g=1/(1+(lo/f)**(4*sl))*1/(1+(f/hi)**(4*sl)); return np.fft.irfft(F*g,len(x))
def noise(d): return rng.standard_normal(int(d*SR))
def sweep(d,f0,f1,q=.5,curve=1.0): # noise through a moving band: crossfade between fixed bands
    n=noise(d); t=np.linspace(0,1,len(n))**curve; K=9; fs=np.geomspace(f0,f1,K); o=np.zeros(len(n))
    for k,f in enumerate(fs): o+=filt(n,f*(1-q*.5),f*(1+q))*np.clip(1-np.abs(t*(K-1)-k),0,1)
    return o/ (np.abs(o).max()+1e-9)
note=lambda s:440*2**((('C C#D D#E F F#G G#A A#B '.index((s[:-1]+' ')[:2])//2)+12*(int(s[-1])+1)-69)/12)
def formant(f): return .15+np.exp(-((f-720)/230)**2)+.7*np.exp(-((f-1150)/260)**2)+.28*np.exp(-((f-2850)/500)**2)
def choir(f,d,a=.25,r=.6,g=1):
    t=tt(d); o=np.zeros((len(t),2))
    for v in range(5):
        det=2**((rng.random()-.5)*.013); vib=1+.0045*np.sin(2*np.pi*(4.8+rng.random()*.9)*t+rng.random()*6)*np.clip(t/.5,0,1); ph=2*np.pi*np.cumsum(f*det*vib)/SR+rng.random()*6; s=np.zeros(len(t))
        for k in range(1,int(min(26,7000/f))+1): s+=np.sin(k*ph+k*rng.random())*formant(k*f)/k**.75
        p=(v-2)/2.4; o+=np.stack([s*np.cos((p+1)*np.pi/4),s*np.sin((p+1)*np.pi/4)],1)
    return o*(np.clip(t/a,0,1)**1.4*np.clip((d-t)/r,0,1))[:,None]*g*.11
def strings(f,d,a=.012,dec=None,bright=9,g=1):
    t=tt(d); o=np.zeros((len(t),2))
    for v in range(4):
        ph=2*np.pi*f*2**((rng.random()-.5)*.012)*t+rng.random()*6; s=sum(np.sin(k*ph)/k*np.exp(-k/bright) for k in range(1,int(min(30,9000/f))+1)); p=(v-1.5)/2; o+=np.stack([s*np.cos((p+1)*np.pi/4),s*np.sin((p+1)*np.pi/4)],1)
    e=np.clip(t/a,0,1)*(np.exp(-t*dec) if dec else 1)*np.clip((d-t)/.05 if dec else (d-t)/.35,0,1); return o*e[:,None]*g*.3
def bell(f,d=2.2,g=1): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for r,a,q in [(1,1,2.2),(2.01,.5,3.2),(2.99,.28,4.5),(4.2,.18,7),(6.8,.08,11)])*np.clip(t/.002,0,1)*g*.4
def piano(f,d=2.4,g=1): t=tt(d); return sum(np.sin(2*np.pi*f*k*np.sqrt(1+.0004*k*k)*t)*np.exp(-t*(1.4+.8*k))/k**1.25 for k in range(1,11))*np.clip(t/.003,0,1)*np.clip((d-t)/.2,0,1)*g*.5
def taiko(g=1,f=58,d=.9): t=tt(d); b=np.sin(2*np.pi*np.cumsum(f*(1+1.3*np.exp(-t*32)))/SR)*np.exp(-t*5.2); return (b+.32*filt(noise(d),150,1500)*np.exp(-t*38)+.18*filt(noise(d),1500,6000)*np.exp(-t*90))*g
def boom(g=1,d=2.4,f=33): t=tt(d); return (np.sin(2*np.pi*np.cumsum(f*(1+2.2*np.exp(-t*9)))/SR)*np.exp(-t*1.9)*1.15+filt(noise(d),30,240)*np.exp(-t*4)*1.3)*g
def crash(g=1,d=2.6,lo=2500): return filt(noise(d),lo,15000)*np.exp(-tt(d)*2.3)*np.clip(tt(d)/.002,0,1)*g
def splash(g=1,d=1.6,hi=6500): t=tt(d); n=filt(noise(d),260,hi,.6)*np.clip(t/.03,0,1)*np.exp(-t*3.1)+.6*filt(noise(d),2500,11000)*np.clip(t/.12,0,1)*np.exp(-t*2.6); return n*g
CH={'D':['D2','A2','D3','F#3','A3','D4'],'Bm':['B1','F#2','B2','D3','F#3','B3'],'G':['G1','D2','G2','B2','D3','G3'],'A':['A1','E2','A2','C#3','E3','A3'],'Em':['E2','B2','E3','G3','B3','E4'],'DF':['F#1','D2','A2','D3','F#3','A3']}
PRG=[(2,2,'D'),(4,2,'Bm'),(6,2,'G'),(8,1,'A'),(9,1,'Em'),(10,2,'DF'),(12,1.5,'Bm'),(13.5,.5,'G'),(14,1,'A'),(15,2.6,'D')]
# ---------- 0-2: the deep
t=tt(2.05); dr=(np.sin(2*np.pi*36.7*t)+.8*np.sin(2*np.pi*73.4*t+.6*np.sin(2*np.pi*.7*t))+.35*np.sin(2*np.pi*110*t))*np.clip(t/.12,0,1); cut=np.clip((1.93-t)/.05,0,1); add(dr*cut*.34,0,1,0,.3); add(filt(noise(2.05),60,420)*(.5+.4*np.sin(2*np.pi*.9*t))*cut*.35,0,1,0,.4)
add(sweep(1.35,250,7000,.6,1.5)*np.linspace(0,1,int(1.35*SR))**2.6*.55,.58,1,0,.3); tr=tt(1.35); add(np.sin(2*np.pi*np.cumsum(110*2**(tr/1.35*3))/SR)*(tr/1.35)**2.4*.16,.58,1,0,.35)
for k,(n,b) in enumerate([('A5',.1),('D6',.45),('E6',.8),('F#6',1.1),('A6',1.35),('D7',1.55)]): add(bell(note(n),1.6),b,.13,(-1)**k*.5,.6)
add(taiko(.9,46),0,.9,0,.4)
# ---------- pads, strings, bass, melody
for (t0,d,c) in PRG:
    soft=.55 if t0 in (9,13.5) else 1; big=1.25 if t0 in (2,15) else 1
    for i,n in enumerate(CH[c]):
        f=note(n); add(choir(f*2 if i>2 else f,d+.35,.06 if t0 in(2,15) else .16,.5),t0,.30*soft*big*(1 if i>1 else .6),0,.5); add(strings(f,d+.2,.09,None,7),t0,.115*soft*big,0,.35)
    fb=note(CH[c][0]); tb=tt(d+.1); add((np.sin(2*np.pi*fb*tb)+.4*np.sin(4*np.pi*fb*tb)+.15*np.sin(6*np.pi*fb*tb))*np.clip(tb/.02,0,1)*np.clip((d+.1-tb)/.12,0,1),t0,.22*soft,0,.08)
    if t0>=4 and t0!=15: # driving eighths / sixteenths
        A=[note(x) for x in CH[c][2:]]; st=.125 if t0>=6 and t0 not in (9,13.5) else .25; K=int(round(d/st)); pat=[0,2,1,3,2,1,3,2]
        for k in range(K): add(strings(A[pat[k%8]]*2,.24,.004,13,11),t0+k*st,(.17 if k%4 else .27)*(.6 if t0==9 else 1)*(.75+.05*(t0-4)/2),(-1)**k*.45,.25)
MEL=[(2,2,'A4'),(4,1,'F#5'),(5,1,'E5'),(6,1,'D5'),(7,.5,'B4'),(7.5,.5,'D5'),(8,1,'E5'),(9,1,'G5'),(10,1,'A5'),(11,1,'F#5'),(12,1.5,'F#5'),(13.5,.5,'G5'),(14,1,'C#6'),(15,2.6,'D6')]
for t0,d,n in MEL: add(choir(note(n),d+.2,.05,.35),t0,.52 if t0!=9 else .34,0,.55); add(strings(note(n),d+.12,.05,None,12),t0,.13,0,.4)
# ---------- drums
hits=[(2,1.25),(4,1.1),(6,1.2),(8,1.1),(10,1.1),(12,1.2),(12.5,1.1),(15,1.3)]
for h,g in hits: add(taiko(1,60),h,g*.62,0,.35); add(crash(1),h,.15*g,0,.4)
add(boom(1.25,3),2,.78,0,.25); add(boom(1,2.2,30),6,.7,0,.25); add(boom(.8,1.6),12.5,.6,0,.25); add(boom(1.05,2.8),15,.66,0,.3); add(boom(.6,1.4),8,.45); add(boom(.6,1.4),10,.4)
for t0 in (4,6,8,10,12):
    for b,g in [(0.5,.35),(.75,.28),(1,.62),(1.25,.25),(1.5,.45),(1.625,.3),(1.75,.5),(1.875,.4)]:
        if t0==8 and b>=1: continue
        if t0==12 and (b==.5 or b>1.25): continue
        add(taiko(1,74 if b%1 else 64,.5),t0+b,g*(.42+.04*(t0-4)/2),(b*7%2-1)*.35,.3)
for k in range(8): add(taiko(1,82,.35),14+k*.125,.09+.045*k,(-1)**k*.3,.3)   # roll into day 7
add(sweep(1.0,400,8000,.6,1.4)*np.linspace(0,1,SR)**2*.2,14,1,0,.4)
# ---------- effects
add(crash(1,3.2,1200),2,.34,0,.5); add(sweep(1.4,6000,300,.7)*np.exp(-tt(1.4)*2),2,.4,0,.4)
add(sweep(.95,2600,160,.7)*np.sin(np.pi*tt(.95)/.95)**.8,2.85,.42,.5,.45); add(taiko(1.1,50),3.0,.55,.3,.35); add(taiko(.8,66,.6),3.5,.3,-.3,.3); add(taiko(.9,62,.6),3.75,.35,.2,.3)
tw=tt(1.9); add(np.stack([filt(noise(1.9),180,2600,.6)*(.7+.3*np.sin(2*np.pi*3.1*tw)),filt(noise(1.9),180,2600,.6)*(.7+.3*np.sin(2*np.pi*2.7*tw+1))],1)*(np.clip(tw/.55,0,1)**1.5*np.clip((1.9-tw)/1.0,0,1))[:,None],4.05,.42,0,.35)
for k in range(26): b=4.7+rng.random()*1.1; f=700+rng.random()*1800; tb=tt(.09); add(np.sin(2*np.pi*(f*tb+f*3*tb**2))*np.exp(-tb*45),b,.05,rng.random()*2-1,.4)
tr=tt(1.25); add(filt(noise(1.25),28,170)*np.clip(tr/.03,0,1)*np.clip((1.25-tr)/.6,0,1)*(.7+.3*np.sign(np.sin(2*np.pi*17*tr))),6,1.15,0,.2); add(splash(1,1.6),6.05,.33,0,.35)
for k in range(12): add(filt(noise(.12),200,1800)*np.exp(-tt(.12)*40),6.05+k*.065+rng.random()*.03,.3*(1-k/16),rng.random()*1.6-.8,.3)
for k in range(24): b=7.02+k*.034; f=note('D5')*2**([0,2,4,7,9,12,14,16][k%8]/12)*(1+(k//8)*.5); tb=tt(.13); add(np.sin(2*np.pi*f*(tb+1.2*tb**2))*np.exp(-tb*30)*np.clip(tb/.003,0,1),b,.10,(-1)**k*.6,.35)
for k,n in enumerate(['D5','F#5','A5','D6','F#6']): add(bell(note(n),2),8+k*.045,.13,k*.3-.6,.5)
add(sweep(1.0,300,3000,.7)*np.sin(np.pi*tt(1.0)),8.05,.2,0,.3)
for k in range(17): add(bell(note(['E6','G6','B6','D7','E7','B5'][k%6]),1.6),9.0+k*.056+rng.random()*.02,.105*(1-k*.022),rng.random()*1.8-.9,.7)
for c in range(4): # crickets
    tb=tt(.22); add(np.sin(2*np.pi*4300*tb)*(np.sin(2*np.pi*36*tb)>0)*np.sin(np.pi*tb/.22),9.22+c*.2,.022,.5-(c%2),.2)
add(sweep(.4,7000,1500,.5)*np.sin(np.pi*tt(.4)/.4),9.44,.14,-.4,.5)
add(splash(1,1.5),9.99,.5,-.35,.35); tq=tt(1.25); fw=np.interp(tq,[0,.25,.6,.95,1.25],[165,265,390,300,190]); pw=2*np.pi*np.cumsum(fw*(1+.012*np.sin(2*np.pi*6*tq)))/SR; add((np.sin(pw)+.5*np.sin(2*pw)+.22*np.sin(3*pw)+.1*np.sin(5*pw))*np.sin(np.pi*tq/1.25)**.7,10.25,.17,.05,.75)
add(splash(1.3,1.9,8000),11.36,.85,.25,.4); add(boom(.8,1.3,38),11.36,.55,.2,.2)
for k in range(9): # birds
    tb=tt(.13); f=2100+rng.random()*900; add(np.sin(2*np.pi*(f*tb+900*np.sin(np.pi*tb/.13)*tb))*np.sin(np.pi*tb/.13)**2,10.75+k*.12+rng.random()*.04,.045,-.7+k*.16,.45)
tg=tt(1.35); ph=2*np.pi*np.cumsum(np.interp(tg,[0,.5,.75,1.35],[42,48,64,40])*(1+.05*filt(noise(1.35),2,30)*4))/SR; gr=np.sign(np.sin(ph))*.5+np.sin(ph*2)*.4; gr=filt(gr*(1+.7*filt(noise(1.35),20,90)*3),70,900)+.35*filt(noise(1.35),250,1400)*(.5+.5*np.sin(ph)); add(gr/np.abs(gr).max()*np.interp(tg,[0,.12,.45,.55,.8,1.35],[0,.35,.3,1,.75,0]),12.08,.50,0,.3)
add(sweep(.95,900,6500,.7)*np.sin(np.pi*tt(.95)/.95)**1.3,13.45,.26,0,.5)
for k in range(30): add(bell(note(['D6','G6','A6','B6','D7','F#7'][int(rng.integers(6))]),1.0),13.5+k*.03,.045,rng.random()*1.8-.9,.6)
add(taiko(1,48,.5),14.2,.55,0,.2); add(taiko(1,44,.5),14.38,.4,0,.2)   # a first heartbeat
tb=tt(2.3); add(np.stack([filt(noise(2.3),300,1500,.6)]*2,1)*(np.sin(np.pi*tb/2.3)*(.6+.4*np.sin(2*np.pi*.8*tb)))[:,None],15,.06,0,.3)
for k in range(10): tq=tt(.11); f=2600+rng.random()*1200; add(np.sin(2*np.pi*(f*tq+1500*tq*np.sin(np.pi*tq/.11)))*np.sin(np.pi*tq/.11)**2,15.4+k*.14+rng.random()*.05,.03,rng.random()*1.6-.8,.5)
# ---------- verse and end card
for b,n,g in [(17.0,'D3',.5),(17.0,'A3',.35),(17.1,'F#4',.5),(17.5,'A4',.45),(18.0,'D5',.5),(18.5,'E5',.35),(19.0,'F#5',.42),(19.5,'A5',.3),(20.0,'D3',.6),(20.0,'A3',.45),(20.0,'F#4',.5),(20.0,'D5',.55),(20.0,'D2',.5)]: add(piano(note(n),3 if b>=20 else 2.2),b,g*.42,0,.55)
for n in ['D3','A3','D4','F#4']: add(choir(note(n),4.7,.6,2.0),17,.13,0,.6)
add(bell(note('D6'),2.4),20.02,.10,.2,.7)
# ---------- room + master
L=int(2.6*SR); ti=np.arange(L)/SR; ir=np.stack([filt(rng.standard_normal(L),180,7000,.5)*np.exp(-ti*2.7)*np.clip(ti/.012,0,1) for _ in range(2)],1); ir/=np.sqrt((ir**2).sum(0)); n=len(wet)+L; F=lambda x:np.fft.rfft(x,n,axis=0); rv=np.fft.irfft(F(wet)*F(ir),n,axis=0)[:len(dry)]
m=(dry+rv*1.05)[:N]; m=np.stack([filt(m[:,c],26,17500) for c in(0,1)],1); m/=np.sqrt((m[2*SR:17*SR]**2).mean()); gi=np.interp(T,[0,1.9,1.96],[.50,.62,1]); m*=gi[:,None]; m=np.tanh(m*.28*1.05)/1.05; e=np.ones(N); e[-int(.7*SR):]=np.linspace(1,0,int(.7*SR))**1.3; e[:240]=np.linspace(0,1,240); m*=e[:,None]; m*=.89/np.abs(m).max()
w=wave.open('sound.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
r=lambda a,b:20*np.log10(np.sqrt((m[int(a*SR):int(b*SR)]**2).mean())+1e-9); print('level per second dB',[round(r(i,i+1),1) for i in range(22)])
