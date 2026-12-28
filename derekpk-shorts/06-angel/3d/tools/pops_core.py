# pops_core.py : (runs in a bench) goes through the pictures of a scene without drawing them and lists what pops up, vanishes or jumps while the camera sees it
def pops(first,last,budget=50,minpx=1500,jump=9.):
    import bpy,math,time,film,numpy as np
    g=globals(); F,RT,FPS=film.F,film.RT,film.FPS; C=g['CUTS']; tm=g.get('TIME'); f2s_,s2f_=(tm[:2] if tm else (lambda t:t,lambda t:t)); rep=film.REP[0]; t0=time.time(); sc=bpy.context.scene; S=g.setdefault('_pops_state',{}); out=[]
    def root(o):
        while o.parent is not None: o=o.parent
        return o
    f=first; prev=None; ps=None
    while f<last and time.time()-t0<budget:
        for i,c in enumerate(C):
            fa,fb=c.k.get('film') or (s2f_(c.a),s2f_(c.b))
            if math.ceil(fa*FPS-1e-6)<=f<math.ceil(fb*FPS-1e-6) and bool('film' in c.k)==bool(rep): break
        else: f+=1; prev=None; continue
        la,lb=c.k.get('film') or (c.a,c.b); t=min(max(f/FPS if 'film' in c.k else f2s_(f/FPS),la),lb-1e-5); ts=c.warp(t); fr=f+i*4+10
        F[0]=fr; RT[0]=f/FPS; film.INSIDE[0]=bool(c.k.get('inside')); g['seat'](c.k); r=g['pose'](ts,c,t) or {}; g['mirror'](c.k,{**c.cam(ts,t),**r}['p'])
        if i not in S: S[i]=g['Cam']()
        S[i].set(t,**{**c.cam(ts,t),**r}); sc.camera=S[i].o; sc.frame_set(fr); cam=S[i].o; MI=np.array(cam.matrix_world.inverted()); L=cam.data.lens/36.*1080
        now={}
        for o in sc.objects:
            if o.type!='MESH' or o.hide_render: continue
            M=MI@np.array(o.matrix_world); b=np.c_[np.array(o.bound_box),np.ones(8)]@M.T; z=-b[:,2]
            if z.max()<.05: continue
            z=np.maximum(z,.05); x=960+b[:,0]/z*L; y=540-b[:,1]/z*L; x0,x1,y0,y1=x.min(),x.max(),y.min(),y.max(); w=min(x1,1920)-max(x0,0); h=min(y1,1080)-max(y0,0)
            now[o.name]=(w*h if w>0 and h>0 else 0,int((max(x0,0)+min(x1,1920))/2),int((max(y0,0)+min(y1,1080))/2),np.array(o.matrix_world.translation),float(z.min()))
        if prev is not None and ps==i:
            E={}
            for n,(a,x,y,p,z) in now.items():
                if a<minpx: continue
                r_=root(sc.objects[n]).name
                if n not in prev: E.setdefault(('APPEARS',r_),[]).append((a,x,y,n,z))
                elif np.linalg.norm(p-prev[n][3])>jump and prev[n][0]>minpx: E.setdefault(('JUMPS',r_),[]).append((a,x,y,n,z))
            for n,(a,x,y,p,z) in prev.items():
                if a>=minpx and n not in now and n in sc.objects: E.setdefault(('VANISHES',root(sc.objects[n]).name),[]).append((a,x,y,n,z))
            for (k,r_),v in E.items(): q=max(v); out.append((f,i,k,r_,len(v),int(q[0]),q[1],q[2],q[3],round(q[4],1)))
        prev,ps=now,i; f+=1
    for e in out: print(*e)
    print('NEXT',f,'%.0f s'%(time.time()-t0))
globals()['pops']=pops
