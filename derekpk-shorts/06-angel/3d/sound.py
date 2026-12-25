# sound.py: all sound effects of the film, mixed with the song and his voice. python sound.py <out.wav>
# samples: CC0 packs by rubberduck (opengameart.org). Everything called syn_... is made here with numpy
import sys,json,os,glob,subprocess,zlib,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt,sosfiltfilt,resample_poly
R_='/tmp/claude-0/s/249187554767/scratchpad/'; S2=R_+'angel3d/song2/'; SX=R_+'sfx/'; SR=48000; END=249.57; N=int(END*SR)
E=json.load(open(R_+'3d/ev.json')); g_=np.random.default_rng(7)
T=lambda d:np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=2):
    if lo and hi: s=butter(o,[lo,min(hi,SR*.49)],'band',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'high',fs=SR,output='sos')
    else: s=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x)
ns=lambda d:g_.standard_normal(int(d*SR))
def norm(x):
    """the loudest 60 ms get rms 1"""
    k=int(.06*SR); e=np.sqrt(np.convolve(x*x,np.ones(k)/k,'same').max()+1e-12); return x/e
_c={}
def smp(n,sp=1.,cut=None,lo=None,hi=None):
    """a sample from the packs; sp = speed (below 1 = slower and deeper)"""
    k=(n,sp,cut,lo,hi)
    if k in _c: return _c[k]
    p=(glob.glob(SX+f'dl/{n}.ogg') or glob.glob(SX+f'oga/**/{n}.ogg',recursive=True))[0]; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    if sp!=1: a=np.interp(np.arange(0,len(a)-1,sp),np.arange(len(a)),a)
    if cut: a=a[:int(cut*SR)]*np.clip((cut-T(cut)[:len(a[:int(cut*SR)])])/.08,0,1)
    if lo or hi: a=bp(a,lo,hi)
    _c[k]=norm(a); return _c[k]
def sweepnoise(d,F,q=.5,amp=None):
    """noise whose colour moves: F = function of 0..1 -> Hz"""
    x=ns(d); n=len(x); W=2048; H=512; win=np.hanning(W); out=np.zeros(n+W); fr=np.fft.rfftfreq(W,1/SR)
    for i in range(0,n-W,H): f=F(i/n); S=np.fft.rfft(x[i:i+W]*win); S*=np.exp(-.5*(np.log2(np.maximum(fr,20)/f)/q)**2); out[i:i+W]+=np.fft.irfft(S)*win
    out=out[:n]; return out*(amp(np.linspace(0,1,n)) if amp else 1)
def syn_whoosh(d=.7,f0=300,f1=1800,pk=.55): return norm(sweepnoise(d,lambda u:f0*(f1/f0)**(np.sin(np.pi*min(1,u/(2*pk) if u<pk else .5+(u-pk)/(2*(1-pk))))),.75,lambda u:np.where(u<pk,(u/pk)**2.2,((1-u)/(1-pk))**1.6)))
def syn_boom(d=1.6,f0=95,f1=34,dec=3.2): t=T(d); f=f1+(f0-f1)*np.exp(-t*9); return norm(np.tanh(1.6*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*dec)*np.clip(t/.004,0,1)+.35*bp(ns(d),None,130)*np.exp(-t*dec*.8))
def voice_(f0,d,forms,amp,rough=0.,noise=.05):
    """an animal voice: buzz with formants. f0 and forms are functions of 0..1"""
    n=int(d*SR); u=np.linspace(0,1,n); f=np.array([f0(x) for x in np.linspace(0,1,200)]); f=np.interp(u,np.linspace(0,1,200),f); f*=1+rough*np.interp(np.arange(n),np.linspace(0,n,n//400+2),g_.standard_normal(n//400+2))*.12; ph=np.cumsum(f)/SR; x=2*(ph%1)-1+noise*g_.standard_normal(n)
    if rough: x*=1+rough*np.sin(2*np.pi*np.cumsum(f*.5)/SR)
    W=2048; H=512; win=np.hanning(W); out=np.zeros(n+W); fr=np.fft.rfftfreq(W,1/SR)
    for i in range(0,n-W,H): S=np.fft.rfft(x[i:i+W]*win); q=i/n; S*=sum(a*np.exp(-.5*((fr-c(q))/b)**2) for c,b,a in forms)+.01; out[i:i+W]+=np.fft.irfft(S)*win
    return norm(out[:n]*amp(u))
ad=lambda a,r:(lambda u:np.clip(u/a,0,1)*np.clip((1-u)/r,0,1))
K=lambda *p:(lambda u:float(np.interp(u,[a for a,b in p],[b for a,b in p])))
def syn_roar(d=2.2,f=62): return norm(voice_(K((0,f*.7),(.2,f*1.35),(.6,f*1.1),(1,f*.55)),d,((K((0,300),(.3,720),(1,350)),160,1.),(K((0,900),(.3,1500),(1,800)),260,.6),(K((0,2400),(1,2100)),500,.22)),ad(.10,.5),rough=1.,noise=.6)+.8*np.pad(sweepnoise(d,K((0,250),(.25,700),(1,200)),.9,ad(.08,.6)),(0,2))[:int(d*SR)])
def syn_meow(d=1.5,f=230): return voice_(K((0,f*.9),(.25,f*1.45),(.55,f*1.3),(1,f*.75)),d,((K((0,350),(.35,950),(.7,800),(1,400)),130,1.),(K((0,2300),(.35,1700),(1,950)),220,.8),(K((0,3300),(1,2900)),350,.25)),ad(.12,.35),rough=.12,noise=.08)
def syn_moo(d=1.7,f=118): return voice_(K((0,f*.8),(.2,f),(.7,f*1.05),(1,f*.7)),d,((K((0,240),(.3,560),(1,420)),110,1.),(K((0,700),(.3,1050),(1,800)),170,.5),(lambda u:2300,300,.10)),ad(.15,.25),rough=.25,noise=.05)
def syn_trumpet(d=1.4,f=390): return voice_(K((0,f*.7),(.15,f*1.35),(.6,f*1.6),(1,f*.9)),d,((lambda u:900,350,1.),(lambda u:2100,500,.8),(lambda u:3800,800,.4)),ad(.06,.3),rough=.7,noise=.25)
def syn_whale(d=3.2,f=210): return voice_(K((0,f*.6),(.35,f*1.5),(.6,f*1.25),(1,f*.5)),d,((K((0,300),(.4,700),(1,260)),220,1.),(lambda u:1300,300,.18)),ad(.25,.35),rough=.05,noise=.02)
def syn_quack(d=.42,f=520): return voice_(K((0,f*1.5),(.3,f*1.9),(1,f*.8)),d,((lambda u:1300,260,1.),(lambda u:2600,400,.7)),ad(.06,.4),rough=.05,noise=.03)
def syn_horn(d=2.2,dop=.90): t=T(d); f=np.interp(t,(0,d*.45,d*.62,d),(1.03,1.03,dop,dop)); x=sum(sum(np.sin(2*np.pi*np.cumsum(f*b*k)/SR)/k**.8 for k in range(1,9)) for b in (311,370,415,494,622)); return norm(np.tanh(x*.25)*np.clip(t/.05,0,1)*np.clip((d-t)/.4,0,1))
def syn_jet(d=3.4,pk=.45): u=lambda x:x; a=lambda q:np.where(q<pk,np.exp(-((q-pk)/.16)**2),np.exp(-((q-pk)/.24)**2)); return norm(sweepnoise(d,lambda q:1500 if q<pk else 1500*np.exp(-(q-pk)*3.6),1.1,a)+.9*bp(ns(d),None,140)*a(np.linspace(0,1,int(d*SR)))*1.8)
def syn_theremin(d,f=520,w=5.5,dep=.10): t=T(d); return norm(np.sin(2*np.pi*np.cumsum(f*(1+dep*np.sin(2*np.pi*w*t)+.25*np.sin(2*np.pi*.35*t)))/SR)+.4*np.sin(2*np.pi*np.cumsum(f*.5*(1+.5*dep*np.sin(2*np.pi*w*t)))/SR))*np.clip(t/.4,0,1)*np.clip((d-t)/.4,0,1)
def syn_wind(d,f=420,dep=.5,sp=.35): t=T(d); q=lambda u:f*2**(dep*(np.sin(2*np.pi*sp*u*d)+.6*np.sin(2*np.pi*sp*2.7*u*d+1))); return norm(sweepnoise(d,q,.8))
def syn_ping(f=1250,d=1.8): t=T(d); return norm(np.sin(2*np.pi*f*t)*np.exp(-t*2.6)*np.clip(t/.004,0,1))
def syn_shimmer(d=2.4,up=1.): 
    t=T(d); x=0
    for i in range(46): f=[1046.5,1318.5,1568,2093,2637,3136,4186][i%7]; s=g_.uniform(0,d*.7); q=np.clip(t-s,0,None); x=x+np.sin(2*np.pi*f*t+i)*np.exp(-q*5)*(t>=s)*np.clip(q/.006,0,1)*g_.uniform(.3,1)
    return norm(x*np.clip((d-t)/.5,0,1))
def syn_choir(d,fs=(261.6,329.6,392.,523.3)): 
    t=T(d); x=0
    for f in fs:
        for k in range(4): v=f*(1+g_.uniform(-.004,.004))*(1+.004*np.sin(2*np.pi*g_.uniform(4.5,6)*t+k)); x=x+voice_(lambda u:f*(1+.003*(k-1.5)),d,((lambda u:750,130,1.),(lambda u:1150,150,.6),(lambda u:2800,300,.18)),lambda u:1+0*u,noise=.10)
    return norm(x*np.clip(t/(d*.35),0,1)*np.clip((d-t)/(d*.4),0,1))
def syn_jingle(d,step=.226): 
    x=np.zeros(int(d*SR)); t=T(.22)
    for i in range(int(d/step)): 
        q=sum(np.sin(2*np.pi*f*t+k) for k,f in enumerate((5200,6100,6950,8100,9300)))*np.exp(-t*26)*(1. if i%2==0 else .6); a=int(i*step*SR); m=min(len(q),len(x)-a); x[a:a+m]+=q[:m]
    return norm(x*np.clip((d-T(d))/.6,0,1)*np.clip(T(d)/.4,0,1))
def syn_flap(n=3,step=.32): 
    x=np.zeros(int((n*step+.5)*SR)); 
    for i in range(n): q=syn_whoosh(.34,180,520,.4); a=int(i*step*SR); x[a:a+len(q)]+=q
    return norm(x)
def syn_crunch(d=.28): t=T(d); x=bp(ns(d),900,6500)*np.exp(-t*13); gr=(g_.random(len(t))<.02)*g_.standard_normal(len(t))*6; return norm(x+bp(gr,1500,8000)*np.exp(-t*9))
# ---- the buses. OUT = the world outside the car (muffled when the camera is inside), INN = always clear
OUT=np.zeros((N+SR*8,2)); INN=np.zeros((N+SR*8,2)); DUCK=np.zeros(N+SR*8); LOG=[]
song,sr0=sf.read(S2+'song.wav'); song=resample_poly(song,160,147,axis=0)[:N]; song=np.pad(song,((0,N+SR*8-len(song)),(0,0))); m_=song.mean(1); k_=int(1.2*SR); LV=np.sqrt(np.maximum(fftconvolve(m_**2,np.ones(k_)/k_,'same'),1e-9)); LV=np.maximum(LV,10**(-31/20))
ir=T(1.9); IR=np.stack([bp(g_.standard_normal(len(ir)),250,5200)*np.exp(-ir*4.2) for _ in (0,1)],1); IR/=np.sqrt((IR**2).sum(0)); WET=np.zeros_like(OUT)
def put(t,x,db=0.,pan=0.,pan1=None,rev=.18,duck=0.,inn=False,at=0.,lvl=None):
    """t = film second (at = second inside the sound that has to land there); db = against the loudness of the song at that moment; pan -1..1"""
    i=int((t-at)*SR)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(OUT)-i); x=x[:n]; L=LV[min(int(max(t,0)*SR),N-1)] if lvl is None else lvl; g=L*10**(db/20)*1.25; p=np.linspace(pan,pan if pan1 is None else pan1,n); st=np.stack([np.cos((p+1)*np.pi/4),np.sin((p+1)*np.pi/4)],1)*x[:,None]*g*1.2; (INN if inn else OUT)[i:i+n]+=st; WET[i:i+n]+=st*rev
    if duck: j=int(t*SR); q=T(1.1); DUCK[j:j+len(q)]=np.maximum(DUCK[j:j+len(q)],duck*np.exp(-q*3.4)); r=int(.03*SR); DUCK[max(0,j-r):j]=np.maximum(DUCK[max(0,j-r):j],duck*np.linspace(0,1,r)[-min(r,j):] if j else 0)
    LOG.append((round(t,2),round(db,1)))
wood=lambda i:smp('metalwood/'+('wood_breaking_01','wood_falling_03','wood_breaking_02','wood_falling_05','wood_falling_01')[i%5],.8); met=lambda i:smp('metalwood/'+('metal_slam_01','metal_hit_03','metal_falling_01','metal_sheet_03')[i%4],.75)
def crash(t,db=2.,pan=0.,big=1.,mat='snow',duck=2.5,inn=False):
    """deep thump + hard hit + bits that rain down"""
    s=zlib.crc32(f'{t:.2f}'.encode()); put(t,syn_boom(1.2+.6*big,105-22*big,40-7*big),db+1.0*big,pan*.4,duck=duck,inn=inn); put(t,smp(('bang/bang_03','bang/bang_01','scifi/explosion_02','bang/bang_09')[s%4],.85/max(.7,big)),db-1,pan,inn=inn)
    n=int(4+5*big)
    for i in range(n):
        q=t+.02+g_.exponential(.28); d=db-7-9*(q-t)+g_.uniform(-3,1)
        x={'snow':lambda:syn_crunch(g_.uniform(.15,.4)),'wood':lambda:wood(int(g_.integers(5))),'metal':lambda:met(int(g_.integers(4))),'glass':lambda:smp(f"sfx2/sfx100v2_glass_0{g_.integers(1,7)}",g_.uniform(.8,1.1)),'stone':lambda:smp(f"sfx2/sfx100v2_stones_0{g_.integers(1,4)}",g_.uniform(.5,.9)),'water':lambda:smp(f"water/splash_{int(g_.integers(1,16)):02d}",g_.uniform(.5,.9))}[mat](); put(q,x,d,np.clip(pan+g_.uniform(-.5,.5),-1,1),inn=inn)
def splash(t,db=1.,pan=0.,sp=.55,duck=1.5): put(t,syn_boom(1.3,80,36),db-1,pan*.4,duck=duck); [put(t+.05*i,smp(n,sp*(1+.1*i)),db-1-1.5*i,pan+.25*(i-1),rev=.3) for i,n in enumerate(('water/splash_04','water/splash_07','water/splash_01'))]; put(t,norm(sweepnoise(2.0,K((0,900),(.15,2600),(1,700)),1.,lambda u:np.clip(u/.05,0,1)*np.exp(-u*4))),db-4,pan,rev=.3)
def whoosh(t,db=0.,p0=-.8,p1=.8,d=.7,f0=250,f1=1700,**k): put(t,syn_whoosh(d,f0,f1),db,p0,p1,at=d*.55,**k)
def fallwhistle(t,db=-6,pan=0,d=1.0): q=T(d); put(t-d,norm(np.sin(2*np.pi*np.cumsum(1500-900*(q/d)**1.4)/SR)*np.clip(q/.2,0,1)*np.clip((d-q)/.03,0,1)+.25*bp(ns(d),700,3000)*q/d),db,pan)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sound_events.py')).read())
# ---- mix
t_=np.arange(len(OUT))/SR; ins=np.zeros(len(OUT))
for a,b in E['inside']+[(0,2.35),(195.8,197.9)]+CH_IN: ins=np.maximum(ins,np.clip((t_-a)/.03,0,1)*np.clip((b-t_)/.03,0,1))
for c in (0,1): OUT[:,c]+=0
wet=np.stack([fftconvolve(WET[:,c],IR[:,c])[:len(OUT)] for c in (0,1)],1)*.55; dry=OUT+wet; muf=np.stack([sosfilt(butter(2,620,'low',fs=SR,output='sos'),dry[:,c]) for c in (0,1)],1)*.80; fx=dry*(1-ins)[:,None]+muf*ins[:,None]+INN; vo=np.zeros(len(OUT))
for q0,q1,_w in json.load(open(S2+'words.json')): vo[int(max(0,q0-.05)*SR):int((q1+.10)*SR)]=1
vo=np.convolve(vo[::48],np.ones(120)/120,'same'); vo=np.interp(np.arange(len(OUT)),np.arange(len(vo))*48,vo); lowv=np.clip((-19-20*np.log10(LV[:len(OUT)] if len(LV)>=len(OUT) else np.pad(LV,(0,len(OUT)-len(LV)),mode='edge')))/6,0,1)      # the effects step back while he sings, more in the quiet parts
fx=fx*(10**(-(1.5+3.0*lowv)*vo/20))[:,None]; fx=np.tanh(fx*FX/.42)*.42/FX
v,_=sf.read(S2+'voice.wav'); v=v if v.ndim==1 else v.mean(1); v=np.pad(v,(0,max(0,len(OUT)-len(v))))[:len(OUT)]; k=int(.25*SR); ve=np.sqrt(np.maximum(fftconvolve(v**2,np.ones(k)/k,'same'),0)); on=np.clip(ve/.02,0,1); vg=10**(VOICE/20); duckv=10**(-5.0*on/20)
sg=song*(10**(-DUCK/20)*duckv)[:,None]; mix=sg+fx*FX*(10**(-4*on/20))[:,None]+(v*vg)[:,None]; mix=mix[:N]
from scipy.ndimage import minimum_filter1d,uniform_filter1d
# master: a little louder (YouTube plays at -14 LUFS), then a limiter that looks 5 ms ahead, so nothing cracks
mix*=10**(GAIN/20); pk=np.abs(resample_poly(mix,2,1,axis=0)).max(1).reshape(-1,2).max(1)[:N]; g=np.minimum(1,.84/np.maximum(pk,1e-6)); w_=int(.010*SR); g=minimum_filter1d(g,w_); rel=np.exp(-1/(.09*SR)); q=g.copy(); step=32; gs=minimum_filter1d(g,step)[::step]; r=1.; rr=rel**step
for i in range(len(gs)): r=min(gs[i],1-(1-r)*rr); gs[i]=r
q=np.interp(np.arange(N),np.arange(len(gs))*step,gs); q=uniform_filter1d(np.minimum(q,g),w_//2); mix*=q[:,None]; print('limiter: strongest',round(20*np.log10(q.min()),1),'dB, more than 3 dB for',round((q<.708).mean()*100,1),'% of the time')
fade=np.clip((END-t_[:N])/.5,0,1)[:,None]; mix*=fade; out=sys.argv[1] if len(sys.argv)>1 else S2+'mix.wav'; sf.write(out,mix.astype(np.float32),SR,subtype='FLOAT'); sf.write(S2+'fx.wav',(fx[:N]*FX).astype(np.float32),SR,subtype='FLOAT')
rm=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
print('events',len(LOG),'peak',np.abs(mix).max()); print('second  song  effects'); print(' | '.join(f'{a}: {rm(sg,a,a+6):.0f} {rm(fx*FX,a,a+6):.0f}' for a in range(0,246,6)))
