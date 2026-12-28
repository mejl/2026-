# repl.py <set> <rep 0/1> : builds a set once, then runs every file t/repl/<set>.cmd that appears (python in the namespace of the set). Output: t/repl/<set>.out. Stops by itself after 25 idle minutes or with the word QUIT.
import sys,os,time,math,traceback,io,contextlib
D='/tmp/claude-0/s/249187554767/scratchpad/3d'; os.chdir(D); P='/home/user/2026-/derekpk-shorts/06-angel/3d'; sys.path.insert(0,P); sys.path.append(D+"/t/studio"); name=sys.argv[1]; rep=int(sys.argv[2]); sys.argv=[name]
import importlib,film,cast
M=importlib.import_module(name); g=vars(M); film.REP[0]=bool(rep); T0_=time.time(); g['build'](); KEEP_={k:v for k,v in g.items() if not k.startswith('__') and not callable(v) and not isinstance(v,type(sys))}; print('built',round(time.time()-T0_),flush=True)
import bpy
os.makedirs('t/repl',exist_ok=True); cams={}
def reload(*mods):
    for n in mods:
        m=sys.modules[n]; importlib.reload(m) if n!=name else exec(compile(open(f'{P}/{n}.py').read(),n,'exec'),g)
        if n!=name: g.update({k:v for k,v in vars(m).items() if not k.startswith('__')})
def shoot(frames,out='t/repl/p',w=640,h=360,smp=3,look=None,tag=''):
    """poses and renders the film frames"""
    F,RT,FPS=film.F,film.RT,film.FPS; C=g['CUTS']; tm=g.get('TIME'); f2s_,s2f_=(tm[:2] if tm else (lambda t:t,lambda t:t)); os.makedirs(out,exist_ok=True); r_=[]
    for f in frames:
        for i,c in enumerate(C):
            fa,fb=c.k.get('film') or (s2f_(c.a),s2f_(c.b))
            if math.ceil(fa*FPS-1e-6)<=f<math.ceil(fb*FPS-1e-6) and bool('film' in c.k)==bool(rep): break
        else: print('no shot for',f); continue
        if i not in cams: cams[i]=g['Cam'](); cams[i].c.clip_start=c.k.get('clip',.03)
        la,lb=c.k.get('film') or (c.a,c.b); tt_=lambda q:min(max(q/FPS if 'film' in c.k else f2s_(q/FPS),la),lb-1e-5); ts=lambda q:c.warp(tt_(q))
        for q in (f-1,f,f+1): F[0]=q+i*4+10; RT[0]=q/FPS; t=tt_(q); film.INSIDE[0]=bool(c.k.get('inside')); g['seat'](c.k); r=g['pose'](ts(q),c,t) or {}; k_={**c.cam(ts(q),t),**r}; g['mirror'](c.k,k_['p']); cams[i].set(t,**k_)
        film.linear() if hasattr(film,'linear') else None; s=bpy.context.scene; s.camera=cams[i].o; s.frame_set(f+i*4+10)
        for hk in film.HOOKS: RT[0]=f/FPS; hk(ts(f),c,cams[i].o.matrix_world.translation.copy(),cams[i].o)
        p=f'{out}/{f:05d}{tag}.jpg'; film.render_one(p,f+i*4+10,w,h,max(c.k.get('smp',smp),smp),**{**(g.get('LOOK') or dict(exposure=0.)),**(look or {}),**c.k.get('look',{})}); r_.append(p)
    return r_
import re as _re
_m=_re.search(r"__main__': main\(build,pose,CUTS,(dict\([^)]*\))",open(g.get('__file__') or f'{P}/{name}.py').read()); g.setdefault('LOOK',eval(_m.group(1)) if _m else None); print('look like in the film:',g['LOOK'],flush=True)
g['shoot']=shoot; g['reload']=reload; g['film']=film; last=time.time()
while time.time()-last<1500:
    c=f't/repl/{name}.cmd'
    if not os.path.exists(c): time.sleep(.5); continue
    s=open(c).read(); os.replace(c,c+'.last'); last=time.time()
    if s.strip()=='QUIT': break
    b=io.StringIO()
    with contextlib.redirect_stdout(b):
        try: exec(compile(s,'cmd','exec'),g)
        except BaseException: traceback.print_exc(file=b)
    g.update({k:v for k,v in KEEP_.items() if type(g.get(k)) is not type(v)})          # a careless name in a command must not destroy the set
    open(f't/repl/{name}.out.tmp','w').write(b.getvalue()+f'\nDONE {time.time()-last:.0f}s\n'); os.replace(f't/repl/{name}.out.tmp',f't/repl/{name}.out'); last=time.time()
