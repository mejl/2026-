# mouth.py : a real inside of the mouth. The free people models only have a flat ring with painted teeth; zoomed in that looks like one white band.
# Takes away the painted ring and the old tongue and puts in 28 separate teeth, gums and a tongue. They move exactly as the old ones did (jaw, all mouth shapes), because they learn it from them.
import bpy,bmesh,math,numpy as np
from mathutils import Vector as V
def read(o):
    """all points of a mesh in all its face shapes, as the world sees them"""
    d=o.data; K=d.shape_keys.key_blocks; M=np.array(o.matrix_world); R,T=M[:3,:3],M[:3,3]; Ri=np.linalg.inv(R); co={}
    for k in K: a=np.empty(len(d.vertices)*3,np.float32); k.data.foreach_get('co',a); co[k.name]=a.reshape(-1,3).astype(float)@R.T+T
    return d,K,co,(lambda c:(np.asarray(c,float)-T)@Ri.T)
def graft(o,X,F,groups,mats,mi=None,name='part',tone=None):
    """grows new geometry onto the mesh. X: {face shape: points}, groups: [(old point whose bones the new points follow, new points)]"""
    d,K,co,Lc=read(o); nk=len(K); me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in Lc(X[K[0].name])],[],F); ul=me.uv_layers.new(name=d.uv_layers[0].name);
    if tone is not None: ul.data.foreach_set('uv',np.asarray(tone,np.float32)[[j for f in F for j in f]].ravel())
    l=bpy.data.objects.new(name,me); [c.objects.link(l) for c in o.users_collection]; l.parent=o.parent; l.matrix_parent_inverse=o.matrix_parent_inverse.copy(); l.matrix_basis=o.matrix_basis.copy()
    [me.materials.append(m) for m in mats]; me.polygons.foreach_set('use_smooth',[True]*len(F))
    if mi: me.polygons.foreach_set('material_index',mi)
    for k in K: s=l.shape_key_add(name=k.name,from_mix=False); s.data.foreach_set('co',Lc(X[k.name]).astype(np.float32).ravel())
    for v,r in groups:
        for e in d.vertices[v].groups: nm=o.vertex_groups[e.group].name; (l.vertex_groups.get(nm) or l.vertex_groups.new(name=nm)).add(list(map(int,r)),e.weight,'REPLACE')
    bpy.context.view_layer.update()
    with bpy.context.temp_override(object=o,active_object=o,selected_objects=[o,l],selected_editable_objects=[o,l]): bpy.ops.object.join()
    assert len(o.data.shape_keys.key_blocks)==nk
def mat(name,col,rough,sss=.1,rad=(.004,.0015,.001),coat=0.,bump=0.,glow=0.):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; p=N['Principled BSDF']; p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Subsurface Weight'].default_value=sss; p.inputs['Subsurface Radius'].default_value=(1,.4,.25); p.inputs['Subsurface Scale'].default_value=rad[0]; p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=.12; import kit; p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=glow*kit.MOUTH[0]       # stands for the light that bounces around in a mouth
    if bump: t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=900; c=N.new('ShaderNodeTexCoord'); L.new(c.outputs['Object'],t.inputs['Vector']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.0006; L.new(t.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    if name=='tooth': u=N.new('ShaderNodeUVMap'); x=N.new('ShaderNodeSeparateXYZ'); L.new(u.outputs[0],x.inputs[0]); w=N.new('ShaderNodeMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=100; L.new(x.outputs[0],w.inputs[0]); mx=N.new('ShaderNodeVectorMath'); mx.operation='SCALE'; mx.inputs[0].default_value=col; L.new(w.outputs[0],mx.inputs['Scale']); L.new(mx.outputs[0],p.inputs['Base Color']); L.new(mx.outputs[0],p.inputs['Emission Color'])
    if name=='tongue':                                                    # darker at the back and in the line in the middle, paler at the tip and the sides
        u=N.new('ShaderNodeUVMap'); x=N.new('ShaderNodeSeparateXYZ'); L.new(u.outputs[0],x.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.25; r.color_ramp.elements[0].color=(col[0]*.16,col[1]*.10,col[2]*.10,1); r.color_ramp.elements[1].position=1.; r.color_ramp.elements[1].color=(*col,1); a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; a.inputs[1].default_value=2; L.new(x.outputs[0],a.inputs[0]); L.new(a.outputs[0],r.inputs[0])
        a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; a.inputs[1].default_value=2.5; L.new(x.outputs[1],a.inputs[0]); b=N.new('ShaderNodeMath'); b.operation='ABSOLUTE'; L.new(a.outputs[0],b.inputs[0]); q=N.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'; q.inputs[1].default_value=0; q.inputs[2].default_value=.16; q.inputs[3].default_value=.55; q.inputs[4].default_value=1.; L.new(b.outputs[0],q.inputs[0]); t2=N.new('ShaderNodeTexNoise'); t2.inputs['Scale'].default_value=260; c2=N.new('ShaderNodeTexCoord'); L.new(c2.outputs['Object'],t2.inputs['Vector']); q2=N.new('ShaderNodeMapRange'); q2.inputs[1].default_value=.3; q2.inputs[2].default_value=.7; q2.inputs[3].default_value=.72; q2.inputs[4].default_value=1.18; L.new(t2.outputs[0],q2.inputs[0]); w=N.new('ShaderNodeMath'); w.operation='MULTIPLY'; L.new(q.outputs[0],w.inputs[0]); L.new(q2.outputs[0],w.inputs[1]); mx=N.new('ShaderNodeVectorMath'); mx.operation='SCALE'; L.new(r.outputs[0],mx.inputs[0]); L.new(w.outputs[0],mx.inputs['Scale']); L.new(mx.outputs[0],p.inputs['Base Color']); L.new(mx.outputs[0],p.inputs['Emission Color'])
    return m
WU=(8.4,6.5,7.4,6.8,6.6,9.6,9.0); HU=(9.6,8.6,9.6,8.0,7.4,6.6,6.2); WL=(5.4,6.0,6.8,6.9,7.0,10.2,9.6); HL=(8.4,8.6,9.4,8.0,7.4,6.6,6.2)          # real sizes of teeth in mm, from the middle outwards
RISE=(0,.0007,.0017,.0036,.0052,.0066,.0076)          # how much higher the upper teeth sit further back (m): seen from below, when he sings with his head up, they hung down like the teeth of a vampire
def mouth(o,seed=5):
    d,K,co,Lc=read(o); b0=co[K[0].name]; uv=np.empty(len(d.loops)*2,np.float32); d.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2); px=np.c_[uv[:,0]/.21*1000,((1-uv[:,1])-.595)/.21*1000]; hi=[i for i,m in enumerate(d.materials) if m and 'head' in m.name.lower()]; kind={}; g=np.random.default_rng(seed)
    for p in d.polygons:
        q=px[list(p.loop_indices)]
        if p.material_index not in hi or q[:,0].max()>980 or q[:,1].min()<0: continue
        x0,x1,y0,y1=q[:,0].min(),q[:,0].max(),q[:,1].min(),q[:,1].max()
        if x0>178 and x1<470 and y0>888 and y1<1172: kind[p.index]='tongue'
        elif 640<y0 and y1<1430 and x1<300: kind[p.index]='low'
        elif 640<y0 and y1<1430 and x0>355 and x1<662: kind[p.index]='up'
    S={k:sorted({v for i,kk in kind.items() if kk==k for v in d.polygons[i].vertices}) for k in ('up','low','tongue')}
    if min(len(S['up']),len(S['low']))<20: return False
    def fit(ids):
        """how the old teeth move in every face shape: a small turn and shift, the same for the whole jaw"""
        A=np.c_[b0[ids],np.ones(len(ids))]; c=A[:,:3].mean(0); A[:,:3]-=c; Q=np.linalg.pinv(A,rcond=1e-3); r={k.name:Q@(co[k.name][ids]-b0[ids]) for k in K}; return lambda P,n:P+np.c_[P-c,np.ones(len(P))]@r[n]
    TT=[];FF=[];MI=[];GR=[];XX={k.name:[] for k in K}; n0=0
    def add(P,F,m,ids,tt=None):
        nonlocal n0; P=np.asarray(P,float); TT.extend(tt or [(1.5,1.5)]*len(P)); mv=fit(ids); FF.extend([tuple(n0+j for j in f) for f in F]); MI.extend([m]*len(F)); [XX[k.name].append(mv(P,k.name)) for k in K]; I=np.array(ids); near=I[np.argmin(((P[:,None]-b0[I][None])**2).sum(2),1)]; [GR.append((int(v),n0+np.where(near==v)[0])) for v in np.unique(near)]; n0+=len(P)
    info={}
    for J,W_,H_,s in (('up',WU,HU,1),('low',WL,HL,-1)):
        ids=S[J]; Q=b0[ids]; zb=Q[:,2].min() if s>0 else Q[:,2].max(); E=Q[abs(Q[:,2]-zb)<.0022]; E=E[abs(E[:,1])<.026]; c=np.linalg.lstsq(np.c_[np.ones(len(E)),E[:,1]**2,E[:,1]**4],E[:,0],rcond=None)[0]; info[J]=(zb,c); zb+=-.0021 if s>0 else .0006                          # a real overbite: the upper teeth reach 2 mm lower, so they show when he sings
        if J=='low': c=c.copy(); c[0]=min(c[0],info['up'][1][0]-.0022)
        yy=np.linspace(0,.030,900); xx=c[0]+c[1]*yy**2+c[2]*yy**4; ss=np.r_[0,np.cumsum(np.hypot(np.diff(xx),np.diff(yy)))]; at=lambda q:(np.interp(abs(q),ss,xx),np.interp(abs(q),ss,yy)*np.sign(q))
        def frame(q): p=np.array([*at(q),0.]); e=1e-3; a,b=np.array([*at(q-e),0.]),np.array([*at(q+e),0.]); T=b-a; T/=np.linalg.norm(T); return p,T,np.array([T[1],-T[0],0.])
        edges=[0.]; [edges.append(edges[-1]+w/1000) for w in W_]; gum=lambda q:np.interp(abs(q),[(edges[i]+edges[i+1])/2 for i in range(7)],H_)/1000
        for side in (1,-1):
            for i in range(7):
                q=(edges[i]+edges[i+1])/2*side; p,T,Nn=frame(q); w=W_[i]/1000*(.995 if s>0 else .975); h=H_[i]/1000; a=g.normal()*.035; T,Nn=T*math.cos(a)+Nn*math.sin(a),Nn*math.cos(a)-T*math.sin(a); p=p+Nn*g.normal()*.00018; dz=s*(g.normal()*.00010+(RISE if s>0 else (0,.0002,.0002,.0012,.0019,.0026,.0032))[i]); P=[];F=[]; LV=(0.,.035,.10,.22,.40,.62,.82,1.12); KK=14
                for u in LV:
                    if i<2: ww=np.interp(u,(0,.035,.1,.3,.7,1.12),(.74,.88,.955,1.,.92,.76) if i==0 else (.62,.80,.93,1.,.92,.76)); out=np.interp(u,(0,.1,.5,1.12),(-.35,.1,.75,.35)); inn=np.interp(u,(0,.1,.4,1.12),(.75,1.5,3.0,6.0) if s>0 else (.5,1.1,2.0,3.4))
                    elif i==2: ww=np.interp(u,(0,.035,.1,.3,.7,1.12),(.46,.64,.82,1.,.92,.76)); out=np.interp(u,(0,.1,.5,1.12),(-.5,.2,.9,.4)); inn=np.interp(u,(0,.1,.4,1.12),(.6,1.6,3.8,6.6) if s>0 else (.5,1.3,2.8,4.4))
                    else: D=(7.6 if i<5 else 9.2)*(1 if s>0 else .84); ww=np.interp(u,(0,.035,.1,.3,.7,1.12),(.62,.82,.93,1.,.93,.80)); out=np.interp(u,(0,.1,.5,1.12),(-1.7,-.2,.7,.2)); inn=np.interp(u,(0,.1,.4,1.12),(D-2.2,D-.7,D,D-.8))
                    for j in range(KK):
                        t=2*math.pi*j/KK; e=2/2.7; cx=abs(math.cos(t))**e*np.sign(math.cos(t)); cy=abs(math.sin(t))**e*np.sign(math.sin(t)); n_=(out-inn)/2+(out+inn)/2*cy; P.append(p+T*(cx*w/2*ww*(1-(.42 if i<3 else .14)*max(0,-cy)))+Nn*n_/1000+np.array([0,0,zb+dz+s*(u*h)]))
                L_=len(LV); F=[(a*KK+j,a*KK+(j+1)%KK,(a+1)*KK+(j+1)%KK,(a+1)*KK+j) for a in range(L_-1) for j in range(KK)]; P.append(np.mean(P[:KK],0)); F+=[(len(P)-1,(j+1)%KK,j) for j in range(KK)]
                if s>0: F=[f[::-1] for f in F]
                add(P,F,0,ids,[(.01*(1.,.96,.78,.46,.32,.24,.20)[i]*(1 if s>0 else .88),1.5)]*len(P))            # further back = in the shadow of the mouth
        # the gum: a soft roll along the teeth that comes down between them
        Smax=edges[-1]-.001; n=110; KK=12; P=[]
        for a in range(n):
            q=-Smax+2*Smax*a/(n-1); p,T,Nn=frame(q); pap=max(math.exp(-((abs(q)-e)/.0011)**2) for e in edges[:-1]); hh=gum(q)-.0013*pap+(np.interp(abs(q),[(edges[i]+edges[i+1])/2 for i in range(7)],RISE)*.9 if s>0 else 0.); dp=np.interp(abs(q),(0,.02,.05),(3.7,4.4,5.6)); mid=np.interp(abs(q),(0,.02,.05),(-2.5,-2.9,-4.0))
            for j in range(KK): t=2*math.pi*j/KK; up=math.cos(t); z=hh+.0040-.0040*up*(1 if up>0 else 1.4); P.append(p+Nn*(mid+dp*abs(math.sin(t))**.8*np.sign(math.sin(t)))/1000+np.array([0,0,zb+s*z]))
        F=[(a*KK+j,a*KK+(j+1)%KK,(a+1)*KK+(j+1)%KK,(a+1)*KK+j) for a in range(n-1) for j in range(KK)]; F=F if s>0 else [f[::-1] for f in F]; add(P,F,1,ids)
        if J=='low':
            # the tongue rests behind the lower teeth: broad, a line in the middle, the tip a little lower
            tip=c[0]-.0024; back=.058; nu,KK=20,18; P=[]
            for a in range(nu):
                u=a/(nu-1); x=back+(tip-back)*(1-(1-u)**1.15) if 0 else back+(tip-back)*u; r=math.sqrt(max(0,1-max(0,(u-.62)/.38)**2.3)); hw=(.0178+.0016*math.sin(u*3))*max(.03,r); top=zb+.0016+.0044*math.sin(math.pi*min(1,u*1.05))**.8-.0030*u**4-.004*(1-r)*u; th=(.0105-.003*u)*max(.05,r**.7)
                for j in range(KK): t=2*math.pi*j/KK; cy,sz=math.cos(t),math.sin(t); y=hw*np.sign(cy)*abs(cy)**.85; z=(top-.0013*math.exp(-(y/.0022)**2)-.0016*(abs(y)/max(hw,1e-4))**2.5 if sz>0 else top-.0016)-(1-abs(sz)**.6)*th*.45-(th if sz<0 else 0)*abs(sz)**.8; P.append((x,y,z))
            P+= [tuple(np.mean(P[:KK],0)),tuple(np.mean(P[-KK:],0))]; F=[(a*KK+j,a*KK+(j+1)%KK,(a+1)*KK+(j+1)%KK,(a+1)*KK+j) for a in range(nu-1) for j in range(KK)]; e=nu*KK; F+=[(e,(j+1)%KK,j) for j in range(KK)]+[(e+1,(nu-1)*KK+j,(nu-1)*KK+(j+1)%KK) for j in range(KK)]; add(P,F,2,ids,[(2+a/(nu-1),2+.5+.5*math.cos(2*math.pi*j/KK)) for a in range(nu) for j in range(KK)]+[(2,2.5),(3,2.5)])
    bm=bmesh.new(); bm.from_mesh(d); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in kind],context='FACES_ONLY'); bm.to_mesh(d); bm.free()
    graft(o,{k:np.concatenate(v) for k,v in XX.items()},FF,GR,[mat('tooth',(.84,.74,.60),.22,.25,(.002,),glow=.06),mat('gum',(.50,.16,.15),.32,.2,(.003,),.4,glow=.12),mat('tongue',(.60,.21,.19),.40,.25,(.004,),.5,.8,glow=.34)],MI,'mouth',TT); return True
import sys
if 'set_sea' in sys.argv[0] and sys.argv[2:3]==['3']: from mouth_a import mouth          # bridge shot 3 was half drawn when the teeth got their new shape: it is finished with the old ones, so that nothing jumps
