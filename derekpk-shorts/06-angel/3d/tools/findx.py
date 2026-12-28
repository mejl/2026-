def findx(a,confs,XS=(0,5,10),YR=(-38,42,4),frames=(4501,4508,4515,4522,4530,4538,4544,4550,4556)):
    """arm a: for every movement (pong, offset) and every place across the road: smallest distance to shark, duck, whale, ship; how much of the car it hides; how much of it one sees"""
    import film,bpy,math,time,numpy as np; from mathutils.bvhtree import BVHTree; from mathutils import Vector as V_
    g=globals(); F,RT,FPS=film.F,film.RT,film.FPS; C=g['CUTS']; f2s_,s2f_=g['TIME'][:2]; sc=bpy.context.scene; S=g.setdefault('_pops_state',{}); t0=time.time()
    ms=lambda h:[o for o in h.children_recursive if o.type=='MESH' and not o.hide_render]; YS=[(X_,Y_) for X_ in XS for Y_ in range(*YR)]; st=g.setdefault('_static',{}); res={}
    def geo(o,dg):
        ev=o.evaluated_get(dg); me=ev.to_mesh(); M=np.array(ev.matrix_world); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); w=(np.c_[co.reshape(-1,3),np.ones(len(co)//3)]@M.T)[:,:3]; P=[tuple(p.vertices) for p in me.polygons]; ev.to_mesh_clear(); return w,P
    for cf in confs:
        play(O['ten'][a],speed=1.5,offset=cf[1],pong=cf[0]); R=[[9.,'',0.,0.] for y in YS]
        for f in frames:
            for i,c in enumerate(C):
                if math.ceil(s2f_(c.a)*FPS-1e-6)<=f<math.ceil(s2f_(c.b)*FPS-1e-6) and 'film' not in c.k: break
            t=min(max(f2s_(f/FPS),c.a),c.b-1e-5); ts=c.warp(t); fr=f+i*4+10; F[0]=fr; RT[0]=f/FPS; r=g['pose'](ts,c,t) or {}
            if i not in S: S[i]=g['Cam']()
            S[i].set(t,**{**c.cam(ts,t),**r}); sc.camera=S[i].o; sc.frame_set(fr); dg=bpy.context.evaluated_depsgraph_get(); cam=S[i].o; MI=np.array(cam.matrix_world.inverted()); L=cam.data.lens/36.*480
            def pr(w): b=np.c_[w,np.ones(len(w))]@MI.T; z=-b[:,2]; z=np.where(z>.1,z,1e9); return 240+b[:,0]/z*L,135-b[:,1]/z*L,z
            if f not in st:
                T={}
                for k,h in dict(shark=O['shark'].h,duck=O['duck'],whale=O['whale'],ship=O['ship']).items():
                    vv=[]; pp=[]
                    for o in ms(h): w,P=geo(o,dg); n=len(vv); vv+=[tuple(q) for q in w]; pp+=[[n+k_ for k_ in p] for p in P]
                    if pp: T[k]=BVHTree.FromPolygons(vv,pp)
                cw=np.vstack([geo(o,dg)[0] for o in car.root.children_recursive if o.type=='MESH' and not o.hide_render]); x,y,z=pr(cw); st[f]=(T,(np.percentile(x,1),np.percentile(x,99),np.percentile(y,1),np.percentile(y,99),np.median(z)))
            T,(x0,x1,y0,y1,zc)=st[f]; w=np.vstack([geo(o,dg)[0] for o in ms(O['ten'][a])]); w=w[::max(1,len(w)//260)]; y00=ARMY[a]
            for j,Y in enumerate(YS):
                q=w+np.array([Y[0],Y[1]-y00,0]); x,y,z=pr(q); vis=(x>0)&(x<480)&(y>0)&(y<270); R[j][3]+=vis.mean()/len(frames); hid=vis&(x>x0)&(x<x1)&(y>y0)&(y<y1)&(z<zc); R[j][2]=max(R[j][2],hid.sum())
                for k,tr in T.items():
                    for p in q[::2]:
                        lo,no,ix,d=tr.find_nearest(V_(p),6.)
                        if lo is None: continue
                        if (V_(p)-lo).dot(no)<0 and d<3: d=-d
                        if d<R[j][0]: R[j][0]=d; R[j][1]='%s@%d'%(k,f)
        print(a,cf,'%.0f s'%(time.time()-t0)); print(' |'.join(['  x%d y%d %.1f %s seen %.2f'%(*Y,*r[:2],r[3]) for Y,r in zip(YS,R) if r[0]>.4 and r[2]==0 and r[3]>.17]))
globals()['findx']=findx
