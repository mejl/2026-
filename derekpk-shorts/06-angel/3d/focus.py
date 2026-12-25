# focus.py <set> [shots|all|mem] [pictures per shot] : is the camera focused on the right thing? (without rendering) Says how many pixels the eyes and the car are blurred in full HD
import sys,importlib,math,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
name=sys.argv[1]; which=sys.argv[2] if len(sys.argv)>2 else 'all'; N_=int(sys.argv[3]) if len(sys.argv)>3 else 5; sys.argv=['x','t/none',which,'2','64','36','1']
import film,kit; from film import *
M=importlib.import_module(name); f2s,s2f=(getattr(M,'TIME',None) or (lambda t:t,lambda t:t))[:2]; CUTS=M.CUTS
sel=[i for i in range(len(CUTS)) if ('film' in CUTS[i].k)==(which=='mem')] if which in('all','mem') else [int(x) for x in which.split(',')]
film.REP[0]=which=='mem' or any('rep' in CUTS[i].k for i in sel); M.build(); car=getattr(M,'car',None)
def blur(c,d): f=c.lens/1000; s=c.dof.focus_distance; return abs(1/d-1/s)*f*f/c.dof.aperture_fstop/(1-f/s)/.036*1080 if d>.05 else 0
for i in sel:
    c=CUTS[i]; fa,fb=c.k.get('film') or (s2f(c.a),s2f(c.b)); fr=[f for f in range(math.ceil(fa*FPS-1e-6),math.ceil(fb*FPS-1e-6))]; cam=Cam(); out=[]
    for j in range(N_):
        f=fr[int(len(fr)*(j+.5)/N_)]; F[0]=f+i*4+10; RT[0]=f/FPS; t=f/FPS if 'film' in c.k else f2s(f/FPS); q=c.warp(f/FPS) if 'film' in c.k else c.warp(t); INSIDE[0]=bool(c.k.get('inside')); kit.EYES.clear(); r=M.pose(q,c,t) or {}; cam.set(t,**{**c.cam(q,t),**r}); bpy.context.scene.frame_set(F[0]); I=cam.o.matrix_world.inverted(); k=cam.c; L=[]
        T=dict(kit.EYES); 
        if car and getattr(car,'M',None): T['car']=car.at((0,0,.8))
        for n,p in T.items():
            v=I@V(p); d=-v.z
            if d<.05: continue
            x,y=v.x/d*k.lens/18*9/16,v.y/d*k.lens/18; big=(.24 if n!='car' else 1.5)*k.lens/d/36*1080
            if abs(x)<1.05 and abs(y)<1.05 and big>(45 if n!='car' else 120): L.append(f'{n}: {d:.2f} m, {big:.0f} px big, blur {blur(k,d):.1f}')
        out.append(f'   {f/30:7.2f}s lens {k.lens:.0f} f/{k.dof.aperture_fstop:.1f} focus {k.dof.focus_distance:.2f} | '+' | '.join(L))
    print('shot',i,'\n'+'\n'.join(out),flush=True)
