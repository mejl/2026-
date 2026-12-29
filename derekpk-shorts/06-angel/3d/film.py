# film.py : the film machine. A "set" is one place with everything that happens there: build() makes it, pose(t,cut) moves it, CUTS = cameras
#   run:  python set_forest.py <out folder> [cut numbers or all] [step] [w h samples]
from cast import *
import time as _tm
SONG=os.environ.get('SONG','/tmp/claude-0/s/249187554767/scratchpad/angel3d/song2/'); FPS=30; END=249.57
BEAT=.5262; bt=lambda n:.06+BEAT*n                                  # the grid the first two sets were built on ("set time")
B2=.90525; hb=lambda n:.5445+B2/2*n                                # the song itself: 66.28 beats a minute; hb = half beats (film time)
RT=[None]                                                          # the real film time of the picture that is being made
rt=lambda t:t if RT[0] is None else RT[0]
def beat(t):
    """1 on the beat, falls off; the four pictures before the beat lead into it (without them his head jumped from one picture to the next)"""
    p=((rt(t)-.5445)/B2)%1; v=math.exp(-p*2.6); return v+(1-v)*sm((p-.80)/.20)
def fit(f0,s0,f1,s1,hits=(),lo=.80,hi=1.27):
    """film time -> set time: from f0 to f1 the set runs from s0 to s1, bent a little so that every crash lands exactly on a beat of the song"""
    A=[(f0,s0)]
    for h in sorted(hits):
        n=f0+(h-s0)*(f1-f0)/(s1-s0); g=hb(round((n-hb(0))/(B2/2))); 
        for q in sorted((g,g-B2/2,g+B2/2),key=lambda q:abs(q-n)):
            r=(h-A[-1][1])/max(q-A[-1][0],1e-3); r2=(s1-h)/max(f1-q,1e-3)
            if lo<=r<=hi and lo<=r2<=hi: A.append((q,h)); break
    A.append((f1,s1)); from scipy.interpolate import PchipInterpolator; F_=PchipInterpolator(*zip(*A)); d0=(A[1][1]-A[0][1])/(A[1][0]-A[0][0]); d1=(A[-1][1]-A[-2][1])/(A[-1][0]-A[-2][0]); f=lambda t:s0+(t-f0)*d0 if t<f0 else s1+(t-f1)*d1 if t>f1 else float(F_(t)); g=np.arange(f0,f1+.004,.004); v=np.array([f(x) for x in g]); inv=lambda q:float(np.interp(q,v,g)); return f,inv,A
_j=json.load(open(SONG+'sing.json')); _A=_j['A']; WORDS=_j['W']
VO=[(6.60,'pray1'),]
def sing(t): i=rt(t)*FPS; k=int(i); return 0 if k<0 or k+1>=len(_A) else lp(_A[k],_A[k+1],i-k)
_v=json.load(open(SONG+'voice.json')) if os.path.exists(SONG+'voice.json') else None
def voice(t):
    """how loud his spoken lines are"""
    if not _v: return .35+.35*math.sin(t*17)*math.sin(t*5.3)
    i=rt(t)*FPS; k=int(i); return 0 if k<0 or k+1>=len(_v['A']) else lp(_v['A'][k],_v['A'][k+1],i-k)
def singer(t,**k):
    a=sing(t); q=rt(t); w=next((w for s,e_,w in WORDS if s-.05<=q<=e_+.05),''); o=.8 if any(c in w.lower() for c in ('o','u')) else 0; d=dict(talk=min(1,a*1.15),smile=.92,brow=.25*a+.12*math.sin(t*1.3),oo=o*a); d.update(k); return face(t,**d)
REP=[False]                                                       # True when one of the pictures to make is a memory (then the angel is needed)
NEAR={}                                                           # how far away the sharp thing is in every shot: close-ups (faces) get 8 rays instead of 3, there you see skin and wool
HOOKS=[]                                                          # things that make their shape anew right before a picture: fn(t, cut, camera position, camera object)
class Shot:
    """a: film second it starts, b: ends. cam(t)-> dict for Cam.set. warp: film time -> time in the set. on: things only seen in this shot"""
    def __init__(s,a,b,cam,warp=None,**k): s.a,s.b,s.cam,s.warp,s.k=a,b,cam,warp or (lambda t:t),k
def main(build,pose,cuts,look={},time=None):
    f2s,s2f=time[:2] if time else (lambda t:t,lambda t:t)
    ar=sys.argv; out=ar[1]; which=[i for i in range(len(cuts)) if 'film' not in cuts[i].k] if len(ar)<3 or ar[2]=='all' else [i for i in range(len(cuts)) if 'film' in cuts[i].k] if ar[2]=='mem' else [int(x) for x in ar[2].split(',')]; only={int(x) for x in open(ar[3][1:]).read().split()} if len(ar)>3 and ar[3][0]=='@' else None; step=1 if only is not None else int(ar[3]) if len(ar)>3 else 1; w,h,smp=(int(x) for x in ar[4:7]) if len(ar)>6 else (1920,1080,3);      # real full HD: 3 rays per point + denoiser
    os.makedirs(out,exist_ok=True); jobs=[]; at=ar[7] if len(ar)>7 else None
    for i in which:
        c=cuts[i]; fa,fb=c.k.get('film') or (s2f(c.a),s2f(c.b)); fr=[f for f in range(math.ceil(fa*FPS-1e-6),math.ceil(fb*FPS-1e-6))]
        if step<0: fr=[fr[int(len(fr)*(q+.5)/-step)] for q in range(-step)]          # a few pictures spread over the shot
        elif step>1: fr=sorted(set(fr[::step])|{fr[-1]})      # the pictures in between come from tween.py
        if only is not None: fr=[f for f in fr if f in only]          # step = @file: only the pictures named in that file
        fr=[f for f in fr if not os.path.exists(f'{out}/{f:05d}.jpg')]
        if fr: jobs.append((i,fr))
    if not jobs: print('nothing to do'); return
    REP[0]=any('rep' in cuts[i].k for i,_ in jobs); t0=_tm.time(); build(); cams={}; tset=lambda c,f:c.warp(f/FPS) if 'film' in c.k else c.warp(f2s(f/FPS))
    for i,fr in jobs:
        c=cuts[i]; cams[i]=Cam(); cams[i].c.clip_start=c.k.get('clip',.03); need=sorted({f+d for f in fr for d in (-1,0,1)})
        fa,fb=c.k.get('film') or (c.a,c.b); cl_=lambda v,fa=fa-(.05 if c.k.get('join') else 0.),fb=fb:min(max(v,fa),fb-1e-5)          # the motion blur never looks over the cut into the next or the last shot (join: no real cut, the take goes on)
        for f in need: F[0]=f+i*4+10; RT[0]=f/FPS; t=cl_(f/FPS if 'film' in c.k else f2s(f/FPS)); q=c.warp(t); INSIDE[0]=bool(c.k.get('inside')); seat(c.k); r=pose(q,c,t) or {}; k_={**c.cam(q,t),**r}; mirror(c.k,k_['p']); cams[i].set(t,**k_); NEAR.setdefault(i,[]).append(k_.get('focus') or 99.)
    linear(); print(f'built {_tm.time()-t0:.0f}s',flush=True); s=bpy.context.scene
    for i,fr in jobs:
        s.camera=cams[i].o
        for f in fr:
            if HOOKS:
                s.frame_set(f+i*4+10); RT[0]=f/FPS; t=tset(cuts[i],f); m=cams[i].o.matrix_world.copy()
                for hk in HOOKS: hk(t,cuts[i],m.translation,cams[i].o)
            near=sorted(NEAR[i])[len(NEAR[i])//2]<2.7 and smp==3; render_one(f'{out}/{f:05d}.jpg',f+i*4+10,w,h,max(cuts[i].k.get('smp',smp),8 if near else 0),**{**look,**cuts[i].k.get('look',{})})
def setup(w,h,samples,blur=.3,exposure=0.,look='AgX - Medium High Contrast',gi=6.,bounces=3):
    s=bpy.context.scene; c=s.cycles; r=s.render; r.engine='CYCLES'; c.device='CPU'; c.samples=samples; c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='ACCURATE'; c.denoising_quality='BALANCED'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.max_bounces=bounces; c.diffuse_bounces=2; c.glossy_bounces=2; c.transmission_bounces=2; c.transparent_max_bounces=64; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3; c.use_light_tree=False; c.use_fast_gi=True; c.fast_gi_method='REPLACE'; c.ao_bounces_render=1; s.world.light_settings.distance=gi; s.world.cycles.sampling_method='MANUAL'; s.world.cycles.sample_map_resolution=512; r.use_persistent_data=True; r.use_motion_blur=blur>0; r.motion_blur_shutter=max(blur,.01); r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100; r.image_settings.file_format='JPEG'; r.image_settings.quality=96; s.view_settings.view_transform='AgX'; s.view_settings.look=look; s.view_settings.exposure=exposure; c.seed=0; c.use_animated_seed=True
_ST=[0,0.,None]
def _stat(*a):
    """time log of pictures 2 and 3 of a job: which step takes how long (stat.log)"""
    if _ST[2] is None: return
    q=' '.join(str(x) for x in a if isinstance(x,str)); q=q.split('|',1)[1] if '|' in q else q
    _ST[2].write(f'{_tm.time()-_ST[1]:7.2f} {q.strip()[:150]}\n')
def render_one(p,f,w,h,samples,**k):
    _ST[0]+=1; t=_tm.time(); setup(w,h,samples,**k); s=bpy.context.scene
    if _ST[0] in (2,3) and w>1900:
        try: _ST[1]=t; _ST[2]=open('stat.log','a'); _ST[2].write(f'== {p} samples {samples}\n'); bpy.app.handlers.render_stats.append(_stat) if _stat not in bpy.app.handlers.render_stats else None
        except Exception as e: print('no stat',e); _ST[2]=None
    s.frame_set(f); s.render.filepath=p+'.tmp.jpg'
    if _ST[2]: _ST[2].write(f'{_tm.time()-t:7.2f} scene is set\n')
    bpy.ops.render.render(write_still=True); os.replace(p+'.tmp.jpg',p); print('FRAME',os.path.basename(p),round(_tm.time()-t,1),'s',flush=True)
    if _ST[2]: _ST[2].write(f'{_tm.time()-t:7.2f} done\n'); _ST[2].close(); _ST[2]=None
# ---- small camera helpers
def orbit(c,r,a,z): return V((c[0]+r*math.cos(a),c[1]+r*math.sin(a),z))
def keys(t,*k):
    """keys(t,(t0,v0),(t1,v1),...) smooth between"""
    if t<=k[0][0]: return V(k[0][1]) if hasattr(k[0][1],'__len__') else k[0][1]
    for (a,u),(b,v) in zip(k,k[1:]):
        if t<=b: q=sm((t-a)/(b-a)); return V(u).lerp(V(v),q) if hasattr(u,'__len__') else lp(u,v,q)
    return V(k[-1][1]) if hasattr(k[-1][1],'__len__') else k[-1][1]
def hit(t,*T):
    """camera shake: sum of decaying kicks at the times T (or (time,strength))"""
    r=0
    for q in T:
        a,s=(q if isinstance(q,tuple) else (q,1.)); 
        if t>=a: r+=s*math.exp(-(t-a)*4.2)
    return r

def Memory(fa,fb,q0,q1,cam,rep,pin=None,**k):
    """a shot that shows an older moment again, slowly, now with the angel. fa..fb film seconds, q0..q1 set seconds; pin=(film,set): this moment lands on this film second"""
    v=(q1-q0)/(fb-fa); w=(lambda f:pin[1]+(f-pin[0])*v) if pin else (lambda f:q0+(f-fa)*v); return Shot(fa,fb,cam,w,film=(fa,fb),rep=rep,**k)
