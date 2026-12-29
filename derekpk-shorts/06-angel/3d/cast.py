# cast.py : the driver and the angel
from kit import *
def face(t,talk=0.,smile=.5,eyes=1.,brow=0.,seed=0,look=(0,0),worry=0.,oo=0.,wide=0.):
    """talk 0..1 how open the mouth is, eyes 1 open 0 closed, look (left+, up+), always a little alive"""
    hp=cl(smile/.3); talk=lp(talk,talk*(.25+.75*sm((talk-.03)/.22)),hp); g_=lp(1,sm(talk/.55),hp); ld=.62*hp*sm(talk/.22)*(1-.55*sm((talk-.35)/.5))          # a happy mouth closes between the words; half open, the lower lip goes down and not over the teeth
    b=(t*.37+seed*.61)%1; bl=math.sin(cl(b/.055)*pi) if b<.055 else 0; b=((t+.13)*.23+seed)%1; bl=max(bl,math.sin(cl(b/.04)*pi) if b<.04 else 0); c=max(1-eyes,bl*eyes); m=.06*nz(t,40+seed,1.3); S_=smile*(1-.10*talk)*(1-.30*oo); r={'AK_25_JawOpen':cl(talk*.66),'AA_VI_10_aa':cl(talk*.6*(1-oo)),'SR_34_Mouth_Smile_Left':cl(S_*.95+m),'SR_35_Mouth_Smile_Right':cl(S_*.95-m*.7),'AU_12_LipCornerPuller':cl(S_*(.62+.28*g_)),'AU_06_CheekRaiser':cl(S_*1.0),'AK_09_EyeBlinkLeft':c,'AK_10_EyeBlinkRight':c,'AK_03_BrowInnerUp':cl(brow*.75+worry+.36*smile+.12*nz(t,41+seed,.9)),'AK_04_BrowOuterUpLeft':cl(brow*.8+.56*smile+.1*nz(t,42+seed,.8)),'AK_05_BrowOuterUpRight':cl(brow*.8+.56*smile+.1*nz(t,43+seed,.8)),'AK_07_CheekSquintLeft':smile*.66,'AK_08_CheekSquintRight':smile*.66,'AA_VI_13_O':cl(oo*.8),'AK_48_MouthUpperUpLeft':cl(S_*(.10+.35*g_)+talk*.2),'AK_49_MouthUpperUpRight':cl(S_*(.10+.35*g_)+talk*.2),'AU_25_LipsPart':cl(S_*(.02+.43*g_)),'AK_34_MouthLowerDownLeft':ld,'AK_35_MouthLowerDownRight':ld,'AK_21_EyeWideLeft':wide,'AK_22_EyeWideRight':wide,'AK_30_MouthFrownLeft':worry*.5,'AK_31_MouthFrownRight':worry*.5}
    x,y=look; x+=.10*nz(t,44+seed,.7); y+=.06*nz(t,45+seed,.6); r.update({'AK_15_EyeLookOutLeft':cl(x),'AK_14_EyeLookInRight':cl(x),'AK_13_EyeLookInLeft':cl(-x),'AK_16_EyeLookOutRight':cl(-x),'AK_17_EyeLookUpLeft':cl(y),'AK_18_EyeLookUpRight':cl(y),'AK_11_EyeLookDownLeft':cl(-y),'AK_12_EyeLookDownRight':cl(-y)}); return r
def mixp(a,b,k): return tuple(V(x).lerp(V(y),k) for x,y in zip(a,b))
def beltguide(car,q):
    """the plastic guide on the door post that the belt comes out of (the car model only had a black hole). q: 1 his side, -1 the other"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); sc=bpy.context.scene; BM=car.body.matrix_world.copy(); I=BM.inverted(); m=None; Y=[]
    for z in (1.150,1.172,1.196):
        o=BM@V((-.250,q*.45,z)); d=((BM@V((-.250,q*1.3,z)))-o).normalized()
        for _ in range(8):
            h=sc.ray_cast(dg,o,d,distance=.5)
            if not h[0]: break
            if h[4].name.split('_')[0]=='prius' and abs((I@h[1]).y)>.55:
                Y.append((abs((I@h[1]).y),z)); ms=h[4].material_slots
                if z==1.196 and len(ms): m=ms[h[4].data.polygons[h[3]].material_index].material
                break
            o=h[1]+d*.002
    k=(Y[-1][0]-Y[0][0])/(Y[-1][1]-Y[0][1]) if len(Y)>1 else -.3; y0=min(y for y,_ in Y) if Y else .608; up=V((0,k,1)).normalized(); nn=V((0,-up.z,up.y)); C_=V((-.243,y0+.004,1.174)); v=[];f=[]; nu,nv_=44,18; pw=lambda x,p:math.copysign(abs(x)**p,x)
    for j in range(nv_+1):
        for i in range(nu): b=-pi/2+pi*j/nv_; a=2*pi*i/nu; p=C_+V((1,0,0))*(.063*pw(math.cos(b),.55)*pw(math.cos(a),.50))+up*(.040*pw(math.cos(b),.55)*pw(math.sin(a),.50))+nn*(.0135*pw(math.sin(b),.55)); v.append((p.x,p.y*q,p.z))
    for j in range(nv_):
        for i in range(nu): f.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
    o=mesh('beltguide',v,f,m or mat('beltguide',(.42,.38,.33),.5),smooth=True); o.parent=car.body; o.matrix_parent_inverse=Matrix();
    if q>0:                                                             # the slot: a dark ring in the guide that turns with the belt (follow()), as in a real car. Before, the belt just ended in the air
        v=[];f=[]; nu=48; m_=10; rk=mat('beltslot',(.016,.016,.018),.38)
        for i in range(nu):
            a=2*pi*i/nu; ca,sa=math.cos(a),math.sin(a); px=math.copysign(abs(ca)**.62,ca); py=math.copysign(abs(sa)**.62,sa); g_=V((math.copysign(abs(ca)**1.4,ca)/.0245,math.copysign(abs(sa)**1.4,sa)/.0068,0)).normalized()
            for j in range(m_): b=2*pi*j/m_; v.append(tuple(V((.0245*px,.0068*py,0))+g_*(.0036*math.cos(b))+V((0,0,.0030*math.sin(b)))))
        for i in range(nu):
            for j in range(m_): f.append((i*m_+j,((i+1)%nu)*m_+j,((i+1)%nu)*m_+(j+1)%m_,i*m_+(j+1)%m_))
        k_=len(v); v+=[(.0245*math.copysign(abs(math.cos(a))**.62,math.cos(a)),.0068*math.copysign(abs(math.sin(a))**.62,math.sin(a)),.0006) for a in (2*pi*i/nu for i in range(nu))]; car.slot=mesh('beltslot',v,f,rk,smooth=True); d_=mesh('beltslot',v[k_:],[tuple(range(nu))],mat('beltgap',(.002,.002,.002),.9)); d_.parent=car.slot; car.gn=nn; car.gp=C_+nn*.0135
    return y0
def sparebelt(car,m):
    """the belt of the empty seat beside him: it hangs down flat on the door post (its slot was an empty black hole)"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); sc=bpy.context.scene; I=car.M.inverted(); P=[]
    for i in range(24):
        z=1.170-.80*i/23; o=car.at((-.262,-.45,z)); d_=(car.at((-.262,-1.3,z))-o).normalized(); y=-.66
        for _ in range(8):
            h=sc.ray_cast(dg,o,d_,distance=.5)
            if not h[0]: break
            if h[4] and h[4].name.split('_')[0]=='prius' and (I@h[1]).y<-.55: y=(I@h[1]).y; break
            o=h[1]+d_*.002                                   # through the seat and through him
        P.append((min(max(y,-.70),-.56),z))
    P[0]=(-beltguide(car,-1),1.176); car.gy=beltguide(car,1); Q=[P[0]]; k=0
    while k<len(P)-1:                                              # pulled tight: it only touches where the post stands out
        j=max(range(k+1,len(P)),key=lambda j:(P[j][0]-P[k][0])/(P[k][1]-P[j][1])); Q.append(P[j]); k=j
    v=[];f=[]
    for i in range(41):
        z=1.176-(1.176-P[-1][1])*i/40; n=next(n for n in range(1,len(Q)) if Q[n][1]<=z+1e-6); a,b=Q[n-1],Q[n]; u=(a[1]-z)/max(1e-6,a[1]-b[1]); y=a[0]+(b[0]-a[0])*u+.006; tw=.012*math.sin(z*7.)
        for q in (-1,1): v.append((-.262+q*.0235,y+q*tw*.4,z)); 
        for q in (1,-1): v.append((-.262+q*.0235,y+q*tw*.4-.0016,z))
    for i in range(40):
        for q in range(4): a=i*4; f.append((a+q,a+(q+1)%4,a+4+(q+1)%4,a+4+q))
    o=mesh('belt2',v,f,m); o.parent=car.body; return o

class Driver(Man):
    """the man with the Santa hat. sit(): in the Prius, hands on the wheel <-> folded in prayer"""
    def __init__(s,hat=True):
        super().__init__('Adults/Male_Adult_13','driver'); s.lean=0
        if hat: s.hat=load('b44d66b1',scale=1,ground=False); s.hat.children[0].matrix_local=Matrix.Rotation(rad(-135),4,'Z')@Matrix.Scale(.86,4)@Matrix.Translation(V((.037,0,.047))); s.nodisc(); s.attach(s.hat,'Head',Matrix.Translation(V((.024,.012,.118)))@Matrix.Rotation(rad(-12),4,'Y')@Matrix.Diagonal((1.30,1.20,1.24,1))); s.under_hat(); s.tip(); [setattr(n.inputs['Strength'],'default_value',n.inputs['Strength'].default_value*.42) for o in parts(s.hat) for q in o.material_slots if q.material and q.material.use_nodes for n in q.material.node_tree.nodes if n.type=='NORMAL_MAP']          # the relief of the fur was so strong that the noise filter smoothed it away in one picture and not in the next
        s.belt()
    def nodisc(s):
        """the hat model is closed inside with a black disc; it showed above his forehead"""
        import bmesh
        for o in parts(s.hat):
            b=bmesh.new(); b.from_mesh(o.data); seen=set(); dead=[]
            for v0 in b.verts:
                if v0 in seen: continue
                st=[v0]; seen.add(v0); I=[]
                while st:
                    q=st.pop(); I.append(q)
                    for e in q.link_edges:
                        w=e.other_vert(q)
                        if w not in seen: seen.add(w); st.append(w)
                if len(I)==51: dead+=I
            bmesh.ops.delete(b,geom=dead,context='VERTS'); bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=2e-4); [setattr(f_,'smooth',True) for f_ in b.faces]; [setattr(e_,'smooth',True) for e_ in b.edges]; b.to_mesh(o.data); b.free(); s.disc=len(dead); o.data.normals_split_custom_set_from_vertices([(0,0,0)]*len(o.data.vertices)) if o.data.has_custom_normals else 0; m_=o.modifiers.new('round','SUBSURF'); m_.levels=m_.render_levels=2          # round cloth instead of corners, and no seam in the fur
    def under_hat(s):
        """hair and skin that would come out through the hat are pressed in under it: the head gets narrower and lower from 1 cm above the edge of the hat"""
        bpy.context.view_layer.update(); M=s.att[-1][2]; H=np.array([tuple(M@(s.hat.matrix_world.inverted()@o.matrix_world@v.co)) for o in parts(s.hat) for v in o.data.vertices]); c=(.015,0.); hr=np.hypot(H[:,0]-c[0],H[:,1]-c[1]); ha=np.arctan2(H[:,1]-c[1],H[:,0]-c[0]); ok=hr<.155; A_=[-pi+i*pi/18 for i in range(36)]; edge=[]
        for a in A_: k=ok&(abs((ha-a+pi)%(2*pi)-pi)<.22); edge.append(float(np.percentile(H[k,2],2)) if k.any() else .11)
        for o in s.ms:
            K=o.data.shape_keys; T_=s.root.matrix_world.inverted()@o.matrix_world; Ti=T_.inverted().to_3x3(); h0=s.h0['Bip01 Head']
            for i,v in enumerate(o.data.vertices):
                q=T_@v.co-h0
                if q.z<.05 or abs(q.x)>.2 or abs(q.y)>.2: continue
                w=((math.atan2(q.y-c[1],q.x-c[0])+pi)/(pi/18))%36; i0=int(w); u=w-i0; lo=edge[i0%36]*(1-u)+edge[(i0+1)%36]*u; bk=cl((c[0]-.01-q.x)/.07); lo-=.040*bk; g=sm((q.z-lo-.010)/.030)
                if g>0:
                    d=Ti@V(((c[0]-q.x)*(.24+.10*bk)*g,(c[1]-q.y)*.24*g,-max(0,q.z-lo-.03)*.45)); v.co+=d
                    if K: [setattr(k.data[i],'co',k.data[i].co+d) for k in K.key_blocks]
        s.lining(M,H,hr,ha,ok,c)
    def lining(s,M,H,hr,ha,ok,c,n=72):
        """white fur between the edge of the hat and his skin, all the way round: without it one looks into a black hole when he looks up"""
        from mathutils.bvhtree import BVHTree
        h0=s.h0['Bip01 Head']; Q=[]; F_=[]
        for o in s.ms:
            T_=s.root.matrix_world.inverted()@o.matrix_world; b=len(Q); Q+=[T_@v.co-h0 for v in o.data.vertices]; F_+=[tuple(b+i for i in f.vertices) for f in o.data.polygons]
        B=BVHTree.FromPolygons(Q,F_); R=[]
        E=[]                                                              # the real lower edge of the fur, point by point
        for i in range(24):
            a=-pi+2*pi*i/24; k=np.where(ok&(hr>.088)&(H[:,2]<.16)&(abs((ha-a+pi)%(2*pi)-pi)<.21))[0]
            if len(k): lo=H[k,2].min(); k=k[H[k,2]<lo+.006]; E.append((float(ha[k].mean()) if np.ptp(ha[k])<3 else a,float(H[k,2].mean()),float(hr[k].min())))
        E=np.array(sorted(E)); g=np.linspace(-pi,pi,n,endpoint=False); R=[(z,r_) for z,r_ in zip(np.interp(g,E[:,0],E[:,1],period=2*pi),np.interp(g,E[:,0],E[:,2],period=2*pi))]
        R=np.array(R); R=sum(np.roll(R,j,0)*w for j,w in ((-2,.1),(-1,.2),(0,.4),(1,.2),(2,.1))); v=[]; m=mat('hatlining',(.62,.60,.57),1.); N,L=nodes(m); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=420; nt.inputs['Detail'].default_value=3; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],nt.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.004; L.new(nt.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],bsdf(m).inputs['Normal'])
        for i,(z,r_) in enumerate(R):
            a=-pi+2*pi*i/n; u=V((math.cos(a),math.sin(a),0)); C=V((c[0],c[1],0)); sk=[]
            for dz in (.004,.012,.022):
                h=B.ray_cast(C+u*.24+V((0,0,z+dz)),-u,.24); sk.append(.24-h[3] if h[0] else r_-.02)
            q=min(sk); q=min(q,r_); prof=((r_-.004,.040),(r_-.002,.022),(r_-.001,.010),(r_-.0005,.0015),(lp(r_,q,.35),-.0035),(lp(r_,q,.72),-.0025),(q-.002,.0025),(q-.008,.012))
            for rr,dz in prof: v.append(tuple(C+u*rr+V((0,0,z+dz))))
        K=len(prof); o=mesh('hatlining',v,[(i*K+j,((i+1)%n)*K+j,((i+1)%n)*K+j+1,i*K+j+1) for i in range(n) for j in range(K-1)],m,smooth=True); o.parent=s.hat; o.matrix_parent_inverse=Matrix(); o.matrix_basis=M.inverted(); s.hatlining=o
    def tip(s):
        """the tip of the hat was stiff and stood out sideways. It gets a little longer, hangs down beside his ear, and two shapes let it swing (follow())"""
        bpy.context.view_layer.update(); M=s.att[-1][2]; o=max((o for o in parts(s.hat) if o.type=='MESH' and o is not s.hatlining),key=lambda o:len(o.data.vertices)); T=M@(s.hat.matrix_world.inverted()@o.matrix_world); Ti=T.inverted(); H=np.array([tuple(T@v.co) for v in o.data.vertices]); u=np.maximum(0,-H[:,1]-.088); lo=H[:,2]<.150; u[lo&(H[:,1]>-.150)]=0.; L=.115
        ax=np.stack([-.012-.40*u,-.088-u,.207-.20*u],1); off=H-ax; W=1.45*L; d0=np.array([-.36,-.92,-.10]); d0/=np.linalg.norm(d0)
        def bend(a,f):
            """a: how far it hangs down at the end (radians), f: how far it swings to the front"""
            n=60; ss=np.linspace(0,W*1.15,n+1); R=[]; C=[np.array([-.012,-.088,.207])]
            for q in ss: k=sm(q/(W*.62)); A=Matrix.Rotation(f*k,3,'Z')@Matrix.Rotation(a*k,3,'X'); R.append(np.array(A)); C.append(C[-1]+R[-1]@d0*(ss[1]))
            i=np.clip(u*1.45/ss[1],0,n-1e-6); i0=i.astype(int); w=(i-i0)[:,None]; C=np.array(C); c=C[i0]*(1-w)+C[i0+1]*w; Rr=np.array(R)[i0]; P=c+np.einsum('nij,nj->ni',Rr,off); P[u<=0]=H[u<=0]; k=np.clip(u/.012,0,1)[:,None]; return H*(1-k)+P*k
        put=lambda P:np.array([tuple(Ti@V(x)) for x in P],np.float32).ravel(); A0=1.18; o.data.vertices.foreach_set('co',put(bend(A0,0.))); o.data.update(); o.shape_key_add(name='Basis'); s.hk={}
        for n,x in (('down',(A0+.42,0.)),('up',(A0-.55,0.)),('front',(A0,.55)),('back',(A0,-.55))): k=o.shape_key_add(name=n); k.data.foreach_set('co',put(bend(*x))); k.slider_min=0; k.slider_max=1.5; s.hk[n]=k
    def belt(s):
        """the seat belt: a band over his left shoulder and across the chest that moves with his body, and a loose piece up to the door pillar"""
        from mathutils.bvhtree import BVHTree
        o=s.ms[0]; T=s.root.matrix_world.inverted()@o.matrix_world; Ti=T.inverted(); G={g.index:g.name for g in o.vertex_groups}; core=('Spine','Neck','Clavicle','Pelvis'); ok=[]
        for v in o.data.vertices: g=max(v.groups,key=lambda g:g.weight,default=None); ok.append(g is not None and any(c in G[g.group] for c in core))
        Q=[T@v.co for v in o.data.vertices]; F_=[tuple(f.vertices) for f in o.data.polygons if all(ok[i] for i in f.vertices) and f.material_index==0]; B=BVHTree.FromPolygons(Q,F_); n=64; P=[]
        for i in range(n):                                              # rays from outside to the body, from the outer side of the shoulder over the top and down to the right hip
            k=i/(n-1); a=lp(rad(104),rad(-4),sm(k/.42)); y=lp(.128,-.175,max(0,(k-.18)/.82)**1.04)+.058*(1-sm(k/.26)); z=lp(1.375,.955,max(0,(k-.22)/.78)); c=V((-.02,y,z)); d=V((math.cos(a),0,math.sin(a))); h=B.ray_cast(c+d*.6,-d,.75); P.append(h[0] if h[0] else P[-1] if P else c+d*.12)
        P=np.array([tuple(p) for p in P]); 
        for _ in range(10): P[1:-1]=P[1:-1]*.5+(P[:-2]+P[2:])*.25
        v=[]; m=mat('belt',(.020,.020,.024),.66); N,L=nodes(m); tc=N.new('ShaderNodeUVMap'); w=N.new('ShaderNodeTexWave'); w.bands_direction='Y'; w.inputs['Scale'].default_value=9; L.new(tc.outputs[0],w.inputs['Vector']); w2=N.new('ShaderNodeTexWave'); w2.bands_direction='X'; w2.inputs['Scale'].default_value=2.2; L.new(tc.outputs[0],w2.inputs['Vector']); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.007,.007,.009,1); mx.inputs[7].default_value=(.021,.021,.025,1); L.new(w2.outputs[1],mx.inputs[0]); L.new(mx.outputs[2],bsdf(m).inputs['Base Color']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.0006; L.new(w.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],bsdf(m).inputs['Normal'])
        bsdf(m).inputs['Specular IOR Level'].default_value=.12; K=7
        for i in range(n):
            p=V(P[i]); t=(V(P[min(n-1,i+1)])-V(P[max(0,i-1)])).normalized(); q=B.find_nearest(p); nn=q[1] if q[0] else V((1,0,0)); c=V((-.02,p.y,p.z-.03)); out=(p-c); out=(out-t*out.dot(t)).normalized(); b=t.cross(out).normalized(); lift=[]
            for j in range(K): e_=(j/(K-1)-.5)*.047; h=B.ray_cast(p+b*e_+out*.10,-out,.16); lift.append((p+b*e_+out*.10-out*h[3]-p-b*e_).dot(out) if h[0] else -.02)
            top=max(lift); mean=sum(lift)/K; v+=[p+b*((j/(K-1)-.5)*.047)+out*(max(lift[j],lp(mean,top,.55))+.0045) for j in range(K)]
        X=np.array([tuple(x) for x in v]).reshape(n,K,3); X[1:-1]=X[1:-1]*.4+(X[:-2]+X[2:])*.3; X=X.reshape(-1,3); f=[(i*K+j,i*K+j+1,(i+1)*K+j+1,(i+1)*K+j) for i in range(n-1) for j in range(K-1)]
        me=bpy.data.meshes.new('belt'); me.from_pydata([tuple(Ti@V(x)) for x in X],[],f); me.materials.append(m); uv=me.uv_layers.new()
        for l in me.loops: uv.data[l.index].uv=(l.vertex_index%K/(K-1),l.vertex_index//K/(n-1)*12)
        for q in me.polygons: q.use_smooth=True
        if CARNOW[0] and not getattr(CARNOW[0],'spare',None): CARNOW[0].spare=sparebelt(CARNOW[0],m)
        b=link(bpy.data.objects.new('belt',me)); b.parent=o.parent; b.parent_type=o.parent_type; b.parent_bone=o.parent_bone; b.matrix_parent_inverse=o.matrix_parent_inverse; b.matrix_basis=o.matrix_basis; b.hide_render=False; good=[i for i,k in enumerate(ok) if k]; from mathutils.kdtree import KDTree
        kd=KDTree(len(good)); [kd.insert(Q[i],i) for i in good]; kd.balance(); WW=[]; vg={g.index:b.vertex_groups.new(name=g.name) for g in o.vertex_groups}
        for i,x in enumerate(X):
            W={}; N_=kd.find_n(V(x),8)
            for _,j,d in N_:
                for g in o.data.vertices[j].groups: W[g.group]=W.get(g.group,0)+g.weight/(d+.01)
            t=sum(W.values()); [vg[g].add([i],w_/t,'REPLACE') for g,w_ in W.items()]; WW.append([(G[g],w_/t) for g,w_ in W.items() if G[g] in s.h0])
        for md in o.modifiers:
            if md.type=='ARMATURE': a=b.modifiers.new('a','ARMATURE'); a.object=md.object; a.use_deform_preserve_volume=md.use_deform_preserve_volume
        sd=b.modifiers.new('s','SOLIDIFY'); sd.thickness=.0016/max(1e-6,T.to_scale().x); sd.offset=0; s.band=b; s.bandX=X; s.bandW=[]
        # the loose piece goes straight to where a tight belt first touches the shoulder; before that row the band is cut away
        s.bandW=WW; import bmesh; A=V((-.217,.281,1.590)); C=[V(X[K//2+K*i]) for i in range(n)]; r=max(range(2,22),key=lambda i:(C[i]-A).normalized().dot((C[i+1]-C[i-1]).normalized())); s.bandrow=r; bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[q for q in bm.faces if min(v_.index for v_ in q.verts)//K<r],context='FACES_ONLY'); bm.to_mesh(me); bm.free()
        n=24; K=7; wd=lambda x:.047*(.80+.20*sm(x/.30))                   # it hangs a little and the edges bend up
        s.strap=mesh('strap',[(i/n,(j/(K-1)-.5)*wd(i/n),-.007*math.sin(pi*i/n)+.0035*(2*j/(K-1)-1)**2*(1-i/n)) for i in range(n+1) for j in range(K)],[(i*K+j,i*K+j+1,(i+1)*K+j+1,(i+1)*K+j) for i in range(n) for j in range(K-1)],m,smooth=True); s.strap.shape_key_add(name='Basis'); s.sk={}
        for nm,ax in (('side',1),('lift',2)):                              # bends the last part so that it lies on the shoulder in the same direction as the band
            q=s.strap.shape_key_add(name=nm); q.slider_min=-2.; q.slider_max=2.; s.sk[nm]=q
            for i in range(n+1):
                for j in range(K): x_=i/n; q.data[i*K+j].co[ax]+=x_*x_*(x_-1)*.5
        s.twist(); uv=s.strap.data.uv_layers.new()
        for l in s.strap.data.loops: uv.data[l.index].uv=(l.vertex_index%K/(K-1),l.vertex_index//K/n*2.6)
        sd=s.strap.modifiers.new('s','SOLIDIFY'); sd.thickness=.0014; sd.offset=0
    def twist(s):
        """three more shapes turn the upper end of the strap, so that it goes flat into its slot in the door post (it had stood across it)"""
        d=s.strap.data; K=7; B_=d.shape_keys.key_blocks['Basis'].data
        for nm,ax in (('tx',0),('ty',1),('tz',2)):
            q=s.strap.shape_key_add(name=nm,from_mix=False); q.slider_min=-10.; q.slider_max=10.; s.sk[nm]=q
            for i in range(len(B_)): x_=(i//K)/24; q.data[i].co[ax]+=B_[i].co[1]*(1-sm(x_/.80))
    def follow(s,t,car,beat,turn,sway):
        """what hangs on him moves a little later than he does: the tip of the hat and the belt"""
        a=.30*math.sin(t*2*pi*.552-1.25)+.24*nz(t,70,1.5)+.34*beat*math.sin(t*13.9)+.10*math.sin(t*4.3); f=.42*math.sin(t*2*pi*.276-.9)+.34*nz(t,71,1.2)-.25*turn
        for n,x in (('down',max(0,a)),('up',max(0,-a)),('front',max(0,f)),('back',max(0,-f))): s.hk[n].value=min(1.4,x); s.hk[n].keyframe_insert('value',frame=F[0])
        K=7; r=s.bandrow; RB=s.root.matrix_basis
        def X(i):                                                         # where this point of the band is now, moved by his bones
            p=V(s.bandX[i]); return RB@sum(((s.H[n]+s.D[n]@(p-s.h0[n]))*w_ for n,w_ in s.bandW[i]),V())
        A=car.at(car.gp+car.gn*.0012) if getattr(car,'slot',None) else car.at((-.243,getattr(car,'gy',.612)-.002,1.176)); C=[X(K//2+K*(r+i)) for i in (0,1,2)]; T_=(C[2]-C[0]).normalized(); y=(X(K*(r+1)+K-1)-X(K*(r+1))).normalized(); nn=T_.cross(y).normalized(); E=C[1]+nn*.0012; d=E-A; x=d.normalized(); y=(y-x*y.dot(x)).normalized(); z=x.cross(y); R=Matrix((x,y,z)).transposed(); place(s.strap,A,R,(d.length,1,1)); c_=max(.3,T_.dot(x)); S_=None
        if getattr(car,'slot',None): N_=(car.MR@car.gn).normalized(); S_=N_.cross(x); S_=S_.normalized() if S_.length>.05 else None; place(car.slot,A+x*.0012,Matrix((S_,N_.cross(S_),N_)).transposed()) if S_ else None          # the belt lies flat in its slot and the slot turns with it
        S_=S_ or (car.MR@V((1.,0,-.18))).normalized(); S_=S_ if S_.dot(y)>-.05 else -S_
        for k_,v_ in (('tx',S_.dot(x)/d.length),('ty',S_.dot(y)-1.),('tz',S_.dot(z))): s.sk[k_].value=max(-10,min(10,v_)); s.sk[k_].keyframe_insert('value',frame=F[0])
        for k_,v_ in (('side',T_.dot(y)),('lift',T_.dot(z))): s.sk[k_].value=max(-2,min(2,v_/c_*d.length*2)); s.sk[k_].keyframe_insert('value',frame=F[0])
    def sit(s,t,car,pray=0.,turn=0.,look=(0,0),nod=0.,groove=1.,beat=0.,f=None,tap=0.,wheel=0.,one=0.,wave=0.):
        """pray 0..1, turn: head to the left (+), nod: head down (+). beat: 0..1 pulse on each beat, one: right arm relaxed, wave: left hand up"""
        g=groove; sway=.055*g*math.sin(t*2*pi*.552)+.025*nz(t,60,1.1); bob=.045*g*beat+.02*nz(t,61,1.6); o=car.HIP-V((0,0,.895)); hip=V((0,.012*g*math.sin(t*5.1),.006*g*beat))
        sp=rx(sway*.6)@ry(-.12+bob*.25+pray*.10+.012*math.sin(t*1.7)); hd=rz(turn*.62+.04*nz(t,62,.8))@ry(.03+bob+nod*.75+pray*.56*getattr(s,'bow',1.)+.03*nz(t,63,1.2))@rx(-sway*1.3+.03*nz(t,64,.9))
        rot={'Pelvis':ry(-.24),'Spine':ry(.05)@rx(sway*.4),'Spine1':sp@ry(.16),'Spine2':ry(.09)@rx(sway*.3),'Neck':rz(turn*.38)@ry(.05+nod*.25+pray*.26*getattr(s,'bow',1.)),'Head':hd}
        nn=car.SN; u=V((0,1,0)); v=V((.423,0,.906)); W=[]; wheel=getattr(car,'turned',0)
        for q,a in ((1,rad(157)),(-1,rad(23))):
            a-=wheel; d=(-u*math.cos(a)+v*math.sin(a)); tp=.014*max(0,math.sin(t*6.94+q))*tap; rim=car.SW-o+d*car.SR; W.append((rim+d*(.026+tp)+nn*(.082+tp),(-nn+d*.10).normalized(),-d,V((-.15,q*.75,-1))))
        P=[(V((.225+.006*nz(t,65,2),q*(.0215+.0012*nz(t,67,1.1)),1.335+.012*nz(t,66,1.5)+.014*g*beat)),V((.10+.03*nz(t,68,.7),-q*.060,.99)),V((.02,-q,0)),V((.05,q*.95,-.75))) for q in (1,-1)]; L=mixp(W[0],P[0],sm(pray)); R=mixp(W[1],P[1],sm(pray))
        if one>0: R=mixp(R,(V((.33,-.30,.93)),V((.95,.12,-.25)),V((0,.25,-1)),V((-.5,-.8,-.4))),sm(one))
        if wave>0: L=mixp(L,(V((.20,.34,1.42)),V((.05,.25,1)).normalized(),V((1,-.1,0)),V((-.2,.9,-.6))),sm(wave))
        gr=.80*(1-pray); s.pose(t,car.at(o),car.MR,rot,L,R,(V((.80,.13,.70)),V((.35,.22,1)),-.45),(V((.84,-.05,.71)),V((.35,-.10,1)),-.40),(gr*(1-wave)+.12*wave,gr*(1-one)+.2*one),hip,f or face(t),spread=.04,flat=sm(pray))
        s.follow(t,car,beat,turn,sway)
def clean_zone(ms,h=2048):
    """the part of the suit picture that covers his trousers at the top: it always stays clean"""
    p=A+'lib/clean_zone.npy'
    if os.path.exists(p): return np.load(p)
    from scipy.ndimage import gaussian_filter; m=np.zeros((h,h),np.float32); bpy.context.view_layer.update()
    for o in ms:
        me=o.data; W=o.matrix_world; uv=me.uv_layers.active.data; ok=[abs((W@v.co).y)<.20 and .50<(W@v.co).z<1.0 for v in me.vertices]
        for f in me.polygons:
            if all(ok[i] for i in f.vertices) and 'body' in o.material_slots[f.material_index].material.name.lower():
                q=np.array([uv[l].uv for l in f.loop_indices]); a=(q.min(0)*h).astype(int)-6; b=(q.max(0)*h).astype(int)+6; m[max(0,h-b[1]):max(0,h-a[1]),max(0,a[0]):b[0]]=1
    m=np.clip(gaussian_filter(m,14)*1.15,0,1); np.save(p,m); return m
def suit(dirt=0.,ms=None):
    """the business suit turned white with a gold tie; dirt 0..1: soot, burns and tears after a hard day at work"""
    p=A+f'lib/suitc_{int(dirt*100)}.png'
    if os.path.exists(p): return p
    from PIL import Image; from scipy.ndimage import gaussian_filter,zoom; a=np.asarray(Image.open(RB+'Avatars/Professions/Business_Male_03/Textures/m020_body_color.tga').convert('RGB')).astype(np.float32)/255; h,w,_=a.shape; y,x=np.mgrid[0:1:h*1j,0:1:w*1j]; lu=a.mean(2); mx,mn=a.max(2),a.min(2); sat=(mx-mn)/(mx+1e-3)
    hand=(y>.82)&((x<.25)|(x>.745))&(a[...,0]>a[...,2]*1.12)&(lu>.25); tie=(y>.84)&(x>.35)&(x<.62)&(sat>.16)&(lu>.12); shirt=(lu>.42)&(sat<.1)&~hand
    c=np.clip(.50+lu*3.1,0,.93); o=np.stack([c*.985,c*.98,c*.965],-1); o[shirt]=np.stack([lu*1.12+.1,lu*1.12+.11,lu*1.15+.13],-1)[shirt].clip(0,.97); g=np.clip(lu*2.2,0,1); o[tie]=np.stack([g*1.0,g*.68,g*.16],-1)[tie]; o[hand]=a[hand]
    if dirt: import soot; cz=clean_zone(ms); cz=zoom(cz,(h/cz.shape[0],w/cz.shape[1]),order=1)[:h,:w]; o=soot.soot(o,dirt,hand,np.clip(cz+gaussian_filter((shirt|tie).astype(np.float32),2),0,1))
    Image.fromarray((o.clip(0,1)*255).astype(np.uint8)).save(p); return p
def cabin_cut(ms,body,mid=False):
    """no feather, suit or knee of the angel may hang through the roof into the car: whatever lies inside the cabin is invisible"""
    for m in ms:
        N,L=nodes(m); ou=next(n for n in N if n.type=='OUTPUT_MATERIAL'); src=ou.inputs['Surface'].links[0].from_socket; tc=N.new('ShaderNodeTexCoord'); tc.object=body; sx=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sx.inputs[0]); x,y,z=sx.outputs
        def M(op,a_,b_=0.,c_=0.):
            n=N.new('ShaderNodeMath'); n.operation=op
            for i,v in enumerate((a_,b_,c_)):
                if isinstance(v,(int,float)): n.inputs[i].default_value=v
                else: L.new(v,n.inputs[i])
            return n.outputs[0]
        ay=M('ABSOLUTE',y); C_=[M('LESS_THAN',z,1.478),M('GREATER_THAN',z,.25),M('LESS_THAN',z,M('MULTIPLY_ADD',x,-.55,1.62)),M('LESS_THAN',z,M('MULTIPLY_ADD',x,.28,1.76)),M('LESS_THAN',ay,.84),M('LESS_THAN',ay,M('MULTIPLY_ADD',z,-.44,1.305)),M('LESS_THAN',M('ABSOLUTE',x),2.2)]; C_+=[M('LESS_THAN',x,.02),M('LESS_THAN',ay,.44),M('LESS_THAN',z,1.452)] if mid else []; k=C_[0]          # mid: not at the edge of the roof, there his fingers hold on
        for q in C_[1:]: k=M('MULTIPLY',k,q)
        tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); L.new(k,mx.inputs[0]); L.new(src,mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],ou.inputs['Surface'])
class Angel(Man):
    """the guardian angel: Business_Male_03 in a white suit, with real feather wings and a halo"""
    def __init__(s,dirt=0.,wing=1.75):
        super().__init__('Professions/Business_Male_03','angel'); m,c,p=s.mats['body']; c.image=bpy.data.images.load(suit(dirt,s.ms),check_existing=True); p.inputs['Roughness'].default_value=.75; p.inputs['Sheen Weight'].default_value=.2; s.wg=[]; sp=V((-.115,0,1.33)); hb=s.h0['Bip01 Spine2']
        N,L=nodes(s.mats['head'][0]); h_=next(n for n in N if n.type=='HUE_SAT'); h_.inputs['Saturation'].default_value=1.02; h_.inputs['Value'].default_value=.90          # his face picture is much paler than the driver's
        if dirt:                                             # soot on forehead and cheeks: he has been at it all day
            to=[l.to_socket for l in h_.outputs[0].links]; uv=N.new('ShaderNodeTexCoord'); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=6.5; nt.inputs['Detail'].default_value=5; nt.inputs['Roughness'].default_value=.62; L.new(uv.outputs['UV'],nt.inputs['Vector']); r=N.new('ShaderNodeMapRange'); L.new(nt.outputs[0],r.inputs[0]); r.inputs[1].default_value=.56; r.inputs[2].default_value=.72; r.inputs[3].default_value=1.; r.inputs[4].default_value=lp(1,.56,dirt); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs['Factor'].default_value=1; L.new(h_.outputs[0],x.inputs[6]); L.new(r.outputs[0],x.inputs[7]); [L.new(x.outputs[2],q) for q in to]
        import wings; wm=wings.material(); wo=[wings.wing(q,wm) for q in (1,-1)]; s.wk=[]; s.wl=None                # wings made feather by feather (wings.py)
        for o,q in zip(wo,(1,-1)): e_=empty('wing'); e_.parent=s.root; s.wg.append((e_,q)); o.parent=e_; o.scale=(wing,)*3; s.wk.append(o.data.shape_keys.key_blocks)
        if dirt:
            m=wm; N,L=nodes(m); k=bsdf(m).inputs['Base Color']; src=k.links[0].from_socket; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs['Factor'].default_value=1; L.new(src,x.inputs[6]); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=4; nt.inputs['Detail'].default_value=3; r=N.new('ShaderNodeMapRange'); L.new(nt.outputs[0],r.inputs[0]); r.inputs[1].default_value=.40; r.inputs[2].default_value=.62; r.inputs[3].default_value=lp(1,.66,dirt); L.new(r.outputs[0],x.inputs[7]); hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.20; hs.inputs['Value'].default_value=1.12; L.new(x.outputs[2],hs.inputs['Color']); L.new(hs.outputs[0],k); L.new(hs.outputs[0],next(n for n in N if n.type=='BSDF_TRANSLUCENT').inputs[0])
        cb=bpy.data.objects.get('carbody'); (cabin_cut({wm},cb),cabin_cut({q[0] for q in s.mats.values()},cb,True)) if cb else print('angel without car: no cabin cut')
        s.hb=hb; s.sp=sp; bpy.ops.mesh.primitive_torus_add(major_radius=.135,minor_radius=.0085,major_segments=64,minor_segments=12); h=bpy.context.object; h.data.shade_smooth(); h.data.materials.append(mat('halo',(1,.6,.1),.3,Emission_Color=(1,.50,.07,1),Emission_Strength=3.2)); s.halo=h; h.parent=s.root; HALOS.append(s)
    def loc(s,p,R,w): return (R.to_3x3() if isinstance(R,Matrix) else R).transposed()@(V(w)-V(p))
    def act(s,t,p,R,rot={},L=None,Rr=None,lL=None,lR=None,grip=(.35,.35),face_=None,wing=(.2,.0),halo=(0,0),pelvis=(0,0,0),flick=(0,0),halo_drop=None,thumb=(None,None),spread=.03,flat=0.):
        """wing: (folded: minus = back behind him, plus = forward around him, raised -1 .. lowered 1, open 0..1 = the feathers fan out) and flick: extra per wing"""
        op=cl(wing[2]) if len(wing)>2 else 0.; dt=t-s.wl[0] if s.wl else 0.; ok=1e-4<abs(dt)<.12
        s.pose(t,p,R,rot,L,Rr,lL,lR,grip,pelvis,face_ or face(t,smile=.3,seed=3),spread,thumb,flat); D=s.D['Bip01 Spine2']; H=s.H['Bip01 Spine2']
        for i,(w,q) in enumerate(s.wg):
            a,b=wing[0],wing[1]+flick[i]; X=D@ry(-getattr(s,'wtilt',0.))@rz(q*a)@rx(q*b)@ry(-.10); bk=.045*cl(-b); place(w,H+D@(s.sp-s.hb+V((-bk,-q*.045,0))),X)
            vb=(b-s.wl[1][i])/dt if ok else 0.; va=(a-s.wl[2][i])/dt if ok else 0.; oo=cl(op+.05*op*math.sin(t*2.1+i)); fx=max(-1.1,min(1.1,.10*vb+.10*va+.10*nz(t,170+i,2.2))); g_=.55+.25*nz(t,176+i,.8)          # the tips stay behind when he flaps, and the wind is always in the feathers
            for n,v_ in (('half',1-abs(2*oo-1)),('open',max(0,2*oo-1)),('flex',fx),('r1',g_*math.sin(t*11.3+i*1.7)),('r2',g_*math.sin(t*7.9+i*2.3+1))): kb=s.wk[i][n]; kb.value=v_; kb.keyframe_insert('value',frame=F[0])
        s.wl=(t,[wing[1]+flick[i] for i in (0,1)],[wing[0]]*2)
        h=s.H['Bip01 Head']; Dh=s.D['Bip01 Head']; u=(Dh@V((0,0,1))).normalized(); k_=.55*sm((u.z+.5)/.8); n=(u*(1-k_)+V((0,0,1))*k_).normalized(); hp=h+Dh@V((.012,0,.10))+n*(.254+.010*math.sin(t*3)); need=(s.sp-s.hb).x+.215-(D.transposed()@(hp-H)).x          # the ring floats a hand's breadth over the crown and stays nearly level when he bends his head; raised wings stand right behind his head: it keeps in front of them
        if need>0: hp=hp+D@V((min(need,.15)*sm((-min(wing[1]+flick[0],wing[1]+flick[1])-.15)/.45),0,0))
        place(s.halo,hp,n.to_track_quat('Z','Y').to_matrix()@rx(.10+halo[0]*.5)@ry(-.06+halo[1]*.5)@rz(t))

HALOS=[]
def halofix(k,p):
    """seen exactly from the side a halo is only a glowing stick. A shot with halo=1 (show the upper side) or halo=-1 (the lower side) tips every ring a little towards the camera, never less open than about 17 degrees"""
    S_=k.get('halo')
    if not S_: return
    for a in HALOS:
        o=a.halo; R=a.root.rotation_quaternion.to_matrix(); H_=o.rotation_quaternion.to_matrix(); n=(R@H_@V((0,0,1))).normalized(); v=(V(p)-(a.root.location+R@o.location)).normalized()*S_; s=n.dot(v); m=.30; w=.5*(s+m+math.sqrt((s-m)**2+.012)); an=min(.55,math.asin(min(1,w))-math.asin(max(-1,min(1,s)))); ax=n.cross(v)
        if ax.length>1e-4 and an>1e-4: place(o,o.location,R.transposed()@Matrix.Rotation(an,3,ax.normalized())@R@H_)
HALOFIX[0]=halofix
ROOF=1.47
def cling(a,t,car,wind=1.,look=0.,up=0.,tired=1.,f=None,slip=0.,wing=None,one=0.,lie=0.,kick=1.):
    """the angel lies flat on the roof, holds on to its front edge; lie: 1 = chest really down on the roof, legs up in the wind, and one = he wipes his real forehead (seen from the front the lifted chest looked like half a man growing out of the roof; the legs flap wide apart, left and right of his head: straight behind it one leg looked like a pipe out of the halo); look: head to the left, up: lifts his chest, one: lets go with the right hand and wipes his forehead"""
    s_=.03*math.sin(t*2*pi*.9)*tired; R0=ry(pi/2-.135-.06*up+s_*.3)@rz(0); fx=-1.44-.10*slip; p=V((fx,.10*math.sin(t*1.3)*wind*.4,ROOF-.02)); w=lambda x,y,z:R0.transposed()@(V((x,y,z))-p)
    h=lambda q:(w(.155-.02*slip,q*.50,ROOF+.012),R0.transposed()@V((.95,q*.10,-.30)),R0.transposed()@V((-.28,0,-1)),R0.transposed()@V((-.3,q*1.,.45)))          # wrists on the roof (measured), the fingers reach over the edge of the windscreen
    L,Rr=h(1),h(-1); sh=lambda q:(V((-.02+.10*max(0,math.sin(t*7.3+q*2))*wind,q*(.16+.03*math.sin(t*5.1+q)),.10+.02*math.sin(t*6+q))),V((.6,q*.3,.2)),.9)
    if lie: up-=.75*lie; sh=lambda q:(V((-.02,q*.16,.08)).lerp(V((-.36-.17*math.sin(t*7.3+q*1.6)*wind,q*(.50+.06*math.sin(t*5.1+q)),.42+.06*math.sin(t*6+q))),kick),V((.6,q*.3,.2)),.9)
    if one>0 and not lie: k=sm(one); T=(V((.17,-.10+.05*math.sin(t*9),1.66)),V((-.1,.9,.35)),V((-1,.1,0)),V((.3,-1,-.5))); Rr=tuple(V(x).lerp(V(y),k) for x,y in zip(Rr,T))
    fl=.16*wind; rot={'Spine':ry(-.13-.26*up),'Spine1':ry(-.16-.26*up)@rx(.05*math.sin(t*1.9)),'Spine2':ry(-.13-.14*up),'Neck':ry(-.34-.16*lie+.05*s_*8)@rx(-look*.2),'Head':ry(-.52-.10*lie+.10*nz(t,81,1.1)+s_*2)@rx(-look*.75)}; a.wtilt=.50*lie
    go=lambda Rr:a.act(t,car.at(p),car.MR@R0,rot,L,Rr,sh(1),sh(-1),(.55,.55 if one<.5 else .2),f or face(t,smile=.0,worry=.7*tired,talk=.25+.25*math.sin(t*2*pi*.9),seed=3,eyes=.72),wing or (-.48+fl*math.sin(t*8.1),.34+fl*math.sin(t*6.7),.28+.14*math.sin(t*6.7-.6)),(.35,.25),(0,0,0),(fl*nz(t,82,5),-.22+fl*nz(t,83,5)))
    wl_=getattr(a,'wl',None); go(Rr)
    if one>0 and lie:          # first the pose, then we know where his forehead is: the hand strokes over it, twice
        k=sm(one); h_=a.H['Bip01 Head']; Dh=a.D['Bip01 Head']; sw=math.sin(t*8.5); T=(h_+Dh@V((.125,-.150+.045*sw,.115+.012*math.sin(t*17))),Dh@V((.12,.95,.25)),Dh@V((-1,.10,-.10)),Dh@V((.35,-1,-.75))); arc=V((.10*math.sin(pi*k),0,0)); a.wl=wl_; go(tuple(V(x).lerp(V(y),k)+(arc if i==0 else V((0,0,0))) for i,(x,y) in enumerate(zip(Rr,T))))
    a.wtilt=0.
def hold(a,t,car,at=(0,0),h=2.02,load=1.,f=None,lean=0.,wing=None,yaw=0.,push=(0,0),hs=None):
    """he stands on the roof and holds something heavy over his head. h: height of the hands over his feet, load: how much he shakes, push: hands forward/side, hs: the real height of the thing over his left and right hand (over the roof): then his palms lie on it, and he takes off a little when it is too high"""
    if hs: m_=sum(hs)/2; up_=cl(m_-2.07,0,.9); at=(at[0],at[1],(at[2] if len(at)>2 else 0.)+up_+1e-4); hs=[cl(q-up_-.02,1.70,2.15) for q in hs]; h=min(hs)+.02
    j=lambda n,k=1.:.016*load*k*nz(t,n,13); sq=max(0,2.06-h); fz=at[2] if len(at)>2 else 0.; p=car.at((at[0],at[1],ROOF+.01+fz)); R=car.MR@rz(yaw); arm=lambda q:(V((.12+push[0]+j(90+q),q*.30+push[1]+j(92+q),h if not hs else hs[0] if q>0 else hs[1])),V((.10,q*.95,.16)),V((.10,-q*.10,1)),V((-.35,q*1.,-.25))); fw=sm((fz-.12)/.16) if hs else float(bool(fz)); tip_=min(fz,.12) if hs else 0.; ft=lambda q:(V((.10*q,q*.24,.09-(fz-tip_)*(1-fw))).lerp(V((-.12+.20*math.sin(t*8+q*1.5),q*.14,.12+.06*math.sin(t*7+q))),fw),V((1,q*(.35-.15*fw),0)),.8*fw+math.asin(min(.8,(tip_+.012*(hs is not None))/.150))*(1-fw))          # a little too high: he stands on tiptoe, much too high: he flies
    a.act(t,p,R,{'Pelvis':ry(.10+j(95)),'Spine':ry(-.10+lean),'Spine1':ry(-.08+lean)@rx(j(96,2)),'Neck':ry(-.12),'Head':ry(-.18+j(97,2))@rz(j(98,3))},arm(1),arm(-1),ft(1),ft(-1),(.12,.12),f or face(t,smile=.0,worry=.9,talk=.55+.3*nz(t,99,6),seed=3,eyes=.45),wing or (.25+.20*math.sin(t*9),.25+.28*math.sin(t*9-.9),.62+.25*math.sin(t*9-.3)),(.1,.1),(0,0,-sq*.92+j(94)))
def fly(a,t,p,R,flap=7.,amp=.45,arms=None,legs=.15,f=None,rot={},fold=.10,grip=(.15,.15)):
    """he flies, body in the direction of R's +X lying flat; arms: None=stretched forward or (L,R) targets in person space"""
    R0=R@ry(pi/2-.12); w=math.sin(t*flap); arm=lambda q:(V((.14,q*.22,1.98)),V((.1,0,1)),V((1,0,.1)),V((.4,q,.2))); A_=arms or (arm(1),arm(-1)); lg=lambda q:(V((-.05+legs*math.sin(t*5+q*1.5),q*.11,.06)),V((.6,q*.2,.2)),1.0)
    r={'Spine1':ry(-.10),'Neck':ry(-.30),'Head':ry(-.55)}; r.update(rot); a.act(t,p,R0,r,A_[0],A_[1],lg(1),lg(-1),grip,f or face(t,smile=.1,worry=.4,seed=3),(fold,amp*w+.05,.80+.20*math.cos(t*flap)),(.05,0),(0,0,0),(0,0))
def kneel(a,t,car,k=1.,f=None,spread_=1.,look=0.,head=0.):
    """kneels on the roof with open wings, hands together over the driver"""
    b=.02*math.sin(t*2.2); p=car.at((-.55,.10,ROOF+.01)); R=car.MR; arm=lambda q:(V((.265,q*(.0215+.0010*nz(t,121,1.1)),.855+b+.006*nz(t,122,1.4))),V((.22+.03*nz(t,123,.7),-q*.060,.97)),V((.02,-q,0)),V((-.1,q*1.,-.7)))
    a.act(t,p,R,{'Pelvis':ry(.05),'Spine1':ry(.10+b),'Neck':ry(.10+head*.4),'Head':ry(.12+head)@rz(look)},arm(1),arm(-1),(V((-.36,.17,.10)),V((1,.12,-.35)),1.1),(V((-.36,-.17,.10)),V((1,-.12,-.35)),1.1),(.05,.05),f or face(t,smile=.35,eyes=.25,seed=3),(.05,.10-(.36+.07*math.sin(t*1.7))*spread_,cl(spread_*.9-.3)),(0,0),(0,0,-.46+b),flat=1.)

def press(a,t,car,x=.55,k=1.,f=None,low=None):
    """on his back on the roof, pushes up with hands and feet. k: how far the legs are stretched"""
    j=lambda n:.014*nz(t,n,13); p=car.at((x,.02,ROOF+.14)); R=car.MR@ry(-pi/2); fh=lambda n,q,o,c,d:o if not low else cl(low(n,q)-ROOF-.14-c,*d)          # low(what,side) = height of the underside over his foot / his hand
    lg=lambda q:(V((fh('foot',q,.50+.33*k,.085,(.30,.86))+j(100+q)*(not low),q*.17,.93+j(103+q))),V((.6,q*.7,.8)),-1.45); ar=lambda q:(V((fh('hand',q,.36+.20*k,-.052,(.30,.76))+j(106+q)*(not low),q*.34,1.42)),V((.15,q*.15,1)),V((1,0,0)),V((-.1,q*1.,-.5)))
    a.act(t,p,R,{'Neck':ry(.22),'Head':ry(.30+j(109)*2)@rz(j(110)*3)},ar(1),ar(-1),lg(1),lg(-1),(.1,.1),f or face(t,smile=0.,worry=.95,talk=.6+.3*nz(t,99,6),seed=3,eyes=.35),(.10+.06*math.sin(t*6),-.85+.12*math.sin(t*7),.50+.15*math.sin(t*7-.5)),(.1,.1))          # the wings stream backwards over the roof
def shield(a,t,p,R,k=0.,flap=9.,f=None):
    """he flies upright and hits something away: k 0..1 the wings close in front of him"""
    w=math.sin(t*flap); arm=lambda q:(V((lp(.12,.42,k),q*lp(.62,.20,k),lp(1.45,1.36,k))),V((.3,q*.5,.8)),V((1,0,0)),V((-.3,q*1.,-.4))); lg=lambda q:(V((-.18+.16*math.sin(t*5+q*1.6),q*.14,.10)),V((1,q*.3,0)),.7)
    a.act(t,p,R,{'Spine1':ry(.12*k-.10),'Head':ry(.15*k)@rz(.10*w)},arm(1),arm(-1),lg(1),lg(-1),(.1,.1),f or face(t,smile=0,worry=.5,talk=.4+.4*k,seed=3,eyes=1-.6*k),(lp(.25,-1.15,k),(.40*w+.10)*(1-k)+.12*k,lp(.80+.20*math.cos(t*flap),.25,k)),(.05,0))

def swat(a,t,car,H,f=None,z=.42,at=-.30):
    """he flies upright over the roof, moves along with the car and slaps things out of the sky with his open hand. H: [(second, side: 1 = his left hand, -1 = his right)]"""
    T,s=min(H,key=lambda h:abs(t-h[0]) if t>h[0]-.62 else 9+abs(t-h[0])); q=t-T; K=lambda *k:keys(q,*k); m_=lambda v:V((v[0],s*v[1],v[2])); o_=lambda v:V((v[0],-s*v[1],v[2])); b=math.sin(t*5.2)
    P=m_(K((-.62,(.30,.50,1.34)),(-.32,(-.10,.46,1.86)),(-.12,(-.12,.48,1.92)),(0.,(.34,.66,1.98)),(.13,(.58,.34,1.62)),(.42,(.36,.40,1.28)),(.66,(.30,.50,1.34)))); G=m_(K((-.62,(.45,.25,.85)),(-.30,(-.35,.25,.90)),(-.10,(-.30,.30,.92)),(0.,(.25,.45,.86)),(.13,(.95,-.10,.20)),(.50,(.45,.25,.85)))); N=m_(K((-.62,(.9,.1,-.3)),(-.30,(.8,.3,.4)),(0.,(-.05,.62,.78)),(.13,(.25,-.30,.90)),(.50,(.9,.1,-.3)))); a1=(P,G,N,m_((-.45,1.,-.35)))
    a2=(o_(K((-.62,(.30,.50,1.34)),(-.20,(.34,.56,1.30)),(.02,(-.20,.62,1.22)),(.30,(-.05,.62,1.20)),(.66,(.30,.50,1.34))))+V((0,0,.03*b)),o_((.45,.45,.60)),o_((.75,.1,-.55)),o_((-.45,1.,-.35))); L,Rr=(a1,a2) if s>0 else (a2,a1)
    tw=s*K((-.62,0.),(-.28,.42),(-.10,.48),(.03,-.22),(.16,-.42),(.62,0.)); ln=-s*K((-.55,0.),(-.12,.06),(0.,.24),(.20,.14),(.62,0.)); up=K((-.60,0.),(-.16,-.07),(0.,.20),(.25,.10),(.62,0.)); y=s*K((-.62,-.10),(-.14,.02),(0.,.24),(.30,.18),(.62,.10))
    p=car.at((at+.05*b,y,ROOF+z+up+.05*math.sin(t*3.7))); R=car.MR@rx(ln)@ry(.10); lg=lambda g:(V((-.20+.09*math.sin(t*4.1+g*1.4)+.12*(g==s)*cl(1-abs(q)/.3),g*(.13+.05*cl(1-abs(q)/.35)),.12+.10*(g!=s)*cl(1-abs(q)/.35))),V((1.,g*.35,0)),.75)
    look=cl(1-abs(q+.10)/.45); hh=math.exp(-((q-.02)/.10)**2)
    a.act(t,p,R,{'Pelvis':rz(tw*.30),'Spine':rz(tw*.35)@ry(-.04),'Spine1':rz(tw*.45)@ry(-.06),'Neck':rz(-tw*.4+s*.12*look),'Head':rz(-tw*.5+s*.28*look)@ry(.06-.36*look)@rx(-s*.10*look)},L,Rr,lg(1),lg(-1),(.06,.06),f or face(t,smile=.10*(1-look),worry=.25,brow=-.55,talk=.25+.65*hh,seed=3,wide=.4*look),(.12-.12*hh,-.10+.34*math.sin(t*6.2)-.22*hh,.86+.12*math.cos(t*6.2)),(.03,0),flick=(.10*b,-.10*b))
def brace(a,t,car,S,f=None,wide=.17,root=None,hands=None,wing=None):
    """he leans with his whole weight against something that comes from behind the car. S: world place his hands push against"""
    j=lambda n:.015*nz(t,n,14); R=car.MR@rz(pi); L_=car.MR.transposed()@(V(S)-car.at((0,0,0))); x=cl(L_.x+.66,-1.32,.4) if root is None else root; p=car.at((x,L_.y,ROOF-.05-.10*cl((-x-.5)/.8))); I=R.transposed(); h=lambda q:I@(V(hands[0 if q>0 else 1])-p) if hands and q else I@(V(S)-p)+V((j(120+q),q*wide+j(122+q),j(124+q))); H=h(0);          # hands: the real places on the skin where his left and right palm lie
    dn=cl(1.38-H.z,.05,.62)
    arm=lambda q:(h(q),V((.12,-q*.15,1)),V((1,0,0)),V((-.3,q*1.,-.55)))
    a.act(t,p,R,{'Pelvis':ry(.16),'Spine':ry(.10+j(126)),'Spine1':ry(.10)@rx(j(127)*3),'Neck':ry(-.10),'Head':ry(-.22+j(128)*3)@rz(.30+j(129)*4)},arm(1),arm(-1),(V((.30,.19,.09)),V((1,.35,0)),0.),(V((-.56,-.20,.14)),V((1,-.35,0)),.5),(.02,.02),f or face(t,smile=0.,worry=.9,talk=.6+.35*nz(t,99,6),seed=3,eyes=.4),wing or (-.26+.08*math.sin(t*10),-.98+.20*math.sin(t*10-.9),.80+.18*math.sin(t*10-.3)),(.05,.05),(-.06,0,-dn*.62+j(130)))
def surf(a,t,car,f=None,low=.22,arms=1.,look=0.,at=-.25):
    """he stands on the roof like on a surfboard: knees bent, arms out, the whole body works to keep the balance"""
    w=math.sin(t*3.1); v=math.sin(t*2.3+1); p=car.at((at,.02,ROOF+.01)); R=car.MR@rz(.95+.10*v); arm=lambda q:(V((.16+.10*math.sin(t*2.7+q),q*(.58+.05*w*q),1.36+.20*w*q)),V((.35,q*.9,.25)),V((.2,0,-1)),V((-.4,q*.4,-.6)))
    a.act(t,p,R,{'Pelvis':rx(.07*w),'Spine':rx(-.08*w)@ry(.12),'Spine1':rx(-.08*w)@rz(-.25),'Neck':rz(-.25),'Head':rz(-.40+look)@ry(-.02+.05*v)},arm(1),arm(-1),(V((.04,.36,.09)),V((.8,.6,0)),0.),(V((-.02,-.36,.09)),V((.8,-.6,0)),0.),(.12,.12),f or face(t,smile=.0,worry=.8,talk=.35+.3*nz(t,98,4),seed=3,wide=.5),(.05,.22+.26*math.sin(t*5.5),.75+.20*math.cos(t*5.5)),(.05*w,.05*v),(0,.05*w,-low-.05*abs(v)))
def bat(a,t,car,H,f=None,at=-.25,log=None):
    """baseball on the roof: he hits something at every second in H. Moves the log too. After a hit he swings the bat back; while he waits, the bat circles, the knees spring and he winds up further"""
    T=max((h for h in H if h-.13<=t),default=None); nx=min((h for h in H if h-.13>t),default=None); q=t-T if T is not None else -9.; w=t*2*pi*1.9
    th=1.75 if T is None else lp(1.75,-1.9,sm((q+.13)/.24)) if q<.11 or nx is None else lp(-1.9,1.75,sm((q-.11)/(nx-T-.24)))
    wt=sm((nx-t-.13)/.22)*sm((th-.7)/1.) if nx else 0.; wind=.42*sm((nx-t-.13)/.12)*sm((.62-nx+t)/.30)*sm((th-1.)/.7) if nx else 0.; out=sm((q-.11)/.45) if nx is None else 0.; th+=wt*.12*math.sin(w)+wind-out*(.30+.06*math.sin(t*5.3))
    tw=.36*th; p=car.at((at,.02,ROOF+.01)); R=car.MR@rz(.35); up_=math.sin(th)**2 if abs(th)<pi/2 else 1.; d=V((math.cos(th)+wt*.24*math.cos(w),math.sin(th)+wt*.24*math.sin(w),.06+1.15*up_-.25*out)); d.normalize(); c=V((.12+.36*math.cos(th*.42)+.02*wt*math.cos(w),.40*math.sin(th*.42),1.02+.20*up_+.03*wt*math.sin(w)-.05*out)); s_=V((-math.sin(th),math.cos(th),0)); u_=d.cross(s_); u_.normalize(); s_=u_.cross(d); gw=lambda k:c-d*k+s_*.080+u_*.040; L_=(gw(.02),s_*-1,u_*-1,V((-.1,1,-.4))); Rr=(gw(.125),s_*-1,u_*-1,V((-.1,-1,-.4)))          # the handle lies in the palms, the fingers close round it
    a.act(t,p,R,{'Pelvis':rz(tw*.4)@rx(.05*wt*math.sin(w*.5)),'Spine':rz(tw*.35)@ry(.08+.05*out),'Spine1':rz(tw*.35)@ry(.03*math.sin(t*6.3)),'Neck':rz(-tw*.4),'Head':rz(-tw*.55+.08*wt*math.sin(t*3.1)+.25*out)@ry(-.10-.10*out)},L_,Rr,(V((.12+.03*wt*math.sin(w*.5),.30,.09)),V((1,.4,0)),.10*wt*(1+math.sin(w))),(V((-.10,-.30,.09)),V((1,-.4,0)),.25*out),(.95,.95),f or face(t,smile=.25*(abs(q)<.3)+.5*out,worry=.3*(1-out),talk=.3+.6*math.exp(-(q/.15)**2),brow=-.6*(1-out),seed=3),(.35-1.15*sm((1.75-th)/3.65),.10+.17*math.sin(t*6),.50+.22*math.sin(t*6-.4)),(.05,0),(.05*math.cos(th),.035*wt*math.sin(w*.5),-.12-.045*wt*(1+math.sin(w))-.02*math.sin(t*5.1)))
    if log: u=R@d; place(log,p+R@(c-d*.32),u.to_track_quat('Z','Y'))
    return p+R@(c+d*1.15)
def guard(a,t,car,k=1.,f=None,at=-.35,shake=0.,yaw=0.,press=0.,lean=0.,look=0.):
    """arms and wings wide open over the car, palms out: nothing comes through. press 0..1: something heavy pushes him down into the knees, lean: to which side"""
    j=lambda n:.02*shake*nz(t,n,12); p=car.at((at,0,ROOF+.01+.10*k*(1-press))); R=car.MR@rz(yaw); dn=.30*press; arm=lambda q:(V((lp(.25,.10,k)+.12*press+j(140+q),q*(lp(.3,.74,k)-.20*press)+lean*.55,lp(1.1,1.62,k)-dn-.10*press+q*lean*.55+j(142+q))),V((.15,q*.55,.85)),V((.55,q*.8,.1)),V((-.3,q*.6,-.7)))
    a.act(t,p,R,{'Pelvis':ry(.04+.10*press)@rx(-lean*.25),'Spine':rx(-lean*.45),'Spine1':ry(-.12*k+.10*press+.03*math.sin(t*6.7)*shake)@rx(-lean*.55),'Neck':ry(-.10)@rz(look*.4),'Head':ry(-.18*k+.12*press+j(146))@rz(j(147)*2+look*.6)@rx(lean*.5)},arm(1),arm(-1),(V((.10+.06*press,.20+.06*press,.07)),V((1,.3,0)),.2),(V((-.14-.08*press,-.20-.06*press,.10)),V((1,-.3,0)),.4),(.02,.02),f or face(t,smile=.1*(1-press),worry=.15+.75*press,talk=.55*k,seed=3,eyes=.9-.6*press),(-.10*k+.16*press,lp(.15,-.40,k)+.07*math.sin(t*3)+.22*press+.05*shake*math.sin(t*11),lp(.35,1.,k)),(0,0),(0,lean*.35,-.05-dn))
def gather(a,t,car,at=-.35,yaw=0.,f=None):
    """small and tight like a spring: fists at the chest, knees bent, wings folded: right before he opens the shield or lets it burst"""
    j=lambda n:.012*nz(t,n,12); p=car.at((at,0,ROOF+.01)); R=car.MR@rz(yaw); arm=lambda q:(V((.33+j(150+q),q*.10,1.02+j(152+q))),V((.10,-q*.45,.85)),V((-.95,-q*.15,.10)),V((-.15,q*1.,-.75)))
    a.act(t,p,R,{'Pelvis':ry(.16),'Spine':ry(.14),'Spine1':ry(.16),'Neck':ry(.10),'Head':ry(.12+j(154)*2)},arm(1),arm(-1),(V((.14,.24,.07)),V((1,.3,0)),.1),(V((-.18,-.24,.12)),V((1,-.3,0)),.5),(.95,.95),f or face(t,smile=0.,worry=.7,talk=.05,brow=-.6,eyes=.10,seed=3),(.22,.18+.03*math.sin(t*14),.30),(.04,0),(0,0,-.30))
def fling(a,t,car,at=-.35,yaw=0.,f=None):
    """everything thrown open: arms to the sky, chest out, wings as high as they go"""
    j=lambda n:.010*nz(t,n,9); p=car.at((at,0,ROOF+.03)); R=car.MR@rz(yaw); arm=lambda q:(V((.02+j(160+q),q*.50+j(162+q),1.90)),V((.02,q*.50,.88)),V((.90,q*.30,-.05)),V((-.5,q*.7,-.3)))
    a.act(t,p,R,{'Pelvis':ry(-.04),'Spine':ry(-.10),'Spine1':ry(-.16),'Neck':ry(-.12),'Head':ry(-.24+j(164))},arm(1),arm(-1),(V((.12,.22,.08)),V((1,.3,0)),.3),(V((-.14,-.22,.10)),V((1,-.3,0)),.5),(.0,.0),f or face(t,smile=.55,worry=0.,talk=.95,seed=3,eyes=.95),(-.22,-.62+.10*math.sin(t*7.5),1.),(-.05,0),(0,0,.0))
def phew(a,t,car,at=-.30,f=None):
    """the heavy thing is gone: he shakes out his hands, the wings sag, he blows"""
    j=lambda n:.010*nz(t,n,9); b=math.sin(t*2*pi*.9); p=car.at((at,.02,ROOF+.01)); R=car.MR; arm=lambda q:(V((.24+.03*math.sin(t*31+q),q*(.36+.025*math.sin(t*27+q*2)),1.00+.05*math.sin(t*29+q*1.4))),V((.45,q*.35,-.80+.25*math.sin(t*30+q))),V((-.1,-q*.75,-.5)),V((-.6,q*.7,-.3)))
    a.act(t,p,R,{'Pelvis':ry(.06),'Spine':ry(.12+.03*b),'Spine1':ry(.12+.04*b),'Neck':ry(-.02),'Head':ry(-.02+.05*b)@rz(.16*math.sin(t*4.3))},arm(1),arm(-1),(V((.08,.20,.09)),V((1,.3,0)),0.),(V((-.10,-.22,.09)),V((1,-.35,0)),0.),(.15,.15),f or face(t,smile=.25,worry=.45,talk=.55,seed=3,eyes=.45),(-.05,-.12-.05*b,.55),(.08,.05),(0,0,-.10-.02*b))
def hello(a,t,car,k=1.,f=None,look=-1.,head=0.):
    """kneels as in kneel(), but one hand goes up and waves politely (k) at what floats past on his right"""
    r=Rec(); kneel(r,t,car,look=look,head=head); v=r.v; w=math.sin(t*2*pi*2.6); W=(V((.16,-.44-.09*w,1.42-.02*abs(w))),V((.05,-.12-.55*w,.9)),V((.55,-.85,.05)),V((-.35,-.85,-.55))); X=(V((.30,.12,.80)),V((.80,-.35,.35)),V((-.2,-.4,-.9)),V((-.2,1,-.5))); m=lambda A,B:tuple(V(x).lerp(V(y),k) for x,y in zip(A,B)); rot=dict(v['rot']); rot['Spine1']=rot['Spine1']@rz(-.30*k)@rx(.06*k*w); rot['Spine']=rz(-.18*k)
    a.act(t,v['p'],v['R'].to_matrix(),rot,m(v['L'],X),m(v['Rr'],W),v['lL'],v['lR'],(lp(.05,.3,k),lp(.05,.0,k)),f or v['f'],(v['wing'][0]-.30*k,v['wing'][1]+k*(.50-.08*math.sin(t*5.2)),v['wing'][2]*(1-.6*k)),v['halo'],v['pel']+V((0,0,.05*k)),v['flick'],flat=v['flat']*(1-k))
def flop(a,t,car,f=None,k=1.,wave=0.):
    """flat on his back on the roof, completely finished, the arms on top of the feathers. wave: a weak thumbs-up (the forearm rises beside the chest, the thumb points at the sky)"""
    b=.5+.5*math.sin(t*2*pi*.55); p=car.at((.62,.02,ROOF+.13)); R=car.MR@ry(-pi/2+.03); arm=lambda q:(V((.075+.02*b,q*(.60+.02*math.sin(t*1.7+q)),1.12)),V((-.12,q*.8,-.45)),V((.9,0,.1)),V((-.15,q*.6,-.1))); Rr=arm(-1)
    if wave>0: w=sm(wave); T=(V((.42+.025*math.sin(t*9),-.33+.02*math.sin(t*7),1.17)),V((.75,.10,-.66)),V((-.07,1,.07)),V((-.6,-.6,-.7))); Rr=tuple(V(x).lerp(V(y),w) for x,y in zip(Rr,T))
    lg=lambda q:(V((-.10+.02*math.sin(t*1.3+q),q*.20,.03)),V((1,q*.3,0)),-.6)
    a.act(t,p,R,{'Spine1':ry(-.05-.05*b),'Neck':ry(.05),'Head':ry(.08+.05*math.sin(t*.9))@rz(.45+.10*math.sin(t*.7))},arm(1),Rr,lg(1),lg(-1),(.25,.9 if wave>.4 else .25),f or face(t,smile=0.,worry=.5,talk=.45+.35*b,seed=3,eyes=.25),(-.05,-.42+.02*b,.70),(.10,.05),(0,0,0),thumb=(None,-1-cl((wave-.3)/.4) if wave>.3 else None))
class Rec:
    """stands in for the angel and only remembers what a pose wanted to do"""
    def act(s,t,p,R,rot={},L=None,Rr=None,lL=None,lR=None,grip=(.35,.35),face_=None,wing=(.2,.0),halo=(0,0),pelvis=(0,0,0),flick=(0,0),halo_drop=None,thumb=(None,None),spread=.03,flat=0.): s.v=dict(p=V(p),R=(R.to_3x3() if isinstance(R,Matrix) else R).to_quaternion(),rot=dict(rot),L=L,Rr=Rr,lL=lL,lR=lR,grip=grip,f=face_ or face(t,smile=.3,seed=3),wing=(tuple(wing)+(0.,))[:3],halo=halo,pel=V(pelvis),flick=flick,thumb=thumb,flat=flat,wt=getattr(s,'wtilt',0.))
def blend(a,t,A,B,k,arc=0.):
    """moves the angel softly from pose A to pose B (functions that take the angel). arc: how high he goes on the way"""
    if k<=0: A(a); return
    if k>=1: B(a); return
    x,y=Rec(),Rec(); A(x); B(y); x,y=x.v,y.v; m=lambda u,v:tuple(lp(i,j,k) for i,j in zip(u,v)); arm=lambda u,v:tuple(V(i).lerp(V(j),k) for i,j in zip(u,v)); leg=lambda u,v:(V(u[0]).lerp(V(v[0]),k),V(u[1]).lerp(V(v[1]),k),lp(u[2],v[2],k)); I=Matrix.Identity(3); rot={b:x['rot'].get(b,I).to_quaternion().slerp(y['rot'].get(b,I).to_quaternion(),k).to_matrix() for b in set(x['rot'])|set(y['rot'])}
    q=y['R'].copy(); q=-q if x['R'].dot(q)<0 else q; th=[None if u is None and v is None else lp(g0 if u is None else u,g1 if v is None else v,k) for u,v,g0,g1 in zip(x['thumb'],y['thumb'],x['grip'],y['grip'])]; f={n:lp(x['f'].get(n,0),y['f'].get(n,0),k) for n in set(x['f'])|set(y['f'])}
    a.wtilt=lp(x['wt'],y['wt'],k)
    a.act(t,x['p'].lerp(y['p'],k)+V((0,0,arc*math.sin(pi*k))),x['R'].slerp(q,k).to_matrix(),rot,arm(x['L'],y['L']),arm(x['Rr'],y['Rr']),leg(x['lL'],y['lL']),leg(x['lR'],y['lR']),m(x['grip'],y['grip']),f,m(x['wing'],y['wing']),m(x['halo'],y['halo']),x['pel'].lerp(y['pel'],k),m(x['flick'],y['flick']),thumb=tuple(th),flat=lp(x['flat'],y['flat'],k)); a.wtilt=0.
def lie(a,t,p,R,f=None,wave=0.,head=.45,spread_=1.):
    """flat on his back; p: where his feet are, R: which way the feet point"""
    b=.5+.5*math.sin(t*2*pi*.55); arm=lambda q:(V((-.12+.02*b,q*(.72+.02*math.sin(t*1.7+q)),1.30)),V((-.55,q*.7,-.2)),V((.8,0,.1)),V((-.5,q*.6,0))); Rr=arm(-1); lg=lambda q:(V((-.10+.02*math.sin(t*1.3+q),q*.20,.03)),V((1,q*.3,0)),-.6)
    a.act(t,p,R@ry(-pi/2+.03),{'Spine1':ry(-.05-.05*b),'Neck':ry(.05),'Head':ry(.08+.05*math.sin(t*.9))@rz(head+.10*math.sin(t*.7))},arm(1),Rr,lg(1),lg(-1),(.25,.25),f or face(t,smile=0.,worry=.5,talk=.45+.35*b,seed=3,eyes=.25),(-.05,-.42+.02*b,.70*spread_),(.10,.05),(0,0,0))
def sit(a,t,p,R,f=None,lean=.28,nod=0.,turn=0.,breath=1.,thumb=0.,wave=0.,wing=(-.35,-.42),hands=0.,up=0.,flick=(0,0)):
    """he sits on the ground with straight legs and leans back. thumb 0..1: shaky thumbs-up, hands 0..1: from the snow to his knees, up: straightens"""
    b=math.sin(t*2*pi*.62)*breath; le=lean-.10*up; z=-.83
    arm=lambda q:(V((lp(.02,.34,hands)+.01*b,q*lp(.46,.17+.025*(q>0),hands),lp(.012,.298-.052*(q>0),hands)+.004*b)),V((lp(.7,.95,hands),q*lp(.6,.06,hands),lp(-.25,-.16,hands))),V((0,0,-1)),V((-.6,q*.8,.1))); L_=arm(1); Rr=arm(-1)
    if thumb>0: w=sm(thumb); T=(V((.40+.012*math.sin(t*23),-.20+.014*math.sin(t*19),.62+.012*math.sin(t*27))),V((.55,.80,.10)),V((-.7,.45,0)),V((-.2,-1,-.5))); Rr=tuple(V(x).lerp(V(y),w) for x,y in zip(Rr,T))
    if wave>0: w=sm(wave); g=math.sin(t*10.5); T=(V((.36+.02*g,-.40+.05*g,.80+.012*math.sin(t*21))),V((.10,.30*g-.05,1)),V((1,.10,0)),V((-.25,-1,-.55))); Rr=tuple(V(x).lerp(V(y),w) for x,y in zip(Rr,T))
    a.act(t,p,R,{'Pelvis':ry(-le*.8),'Spine':ry(-le*.35+.03*b),'Spine1':ry(-le*.1+.04*b)@rx(.03*math.sin(t*.9)),'Neck':ry(le*.5+nod*.4)@rz(turn*.4),'Head':ry(le*.45+nod*.6)@rz(turn*.6)@rx(.05*math.sin(t*.8))},L_,Rr,(V((.80,.20+.01*math.sin(t*1.9),.09)),V((.2,.25,1)),-1.05),(V((.76,-.16,.09)),V((.2,-.25,1)),-.95),(lp(.08,.25,hands),lp(lp(lp(.08,.25,hands),.03,wave),.95,thumb)),f or face(t,smile=0.,worry=.6,talk=.45+.35*b,seed=3,eyes=.35),wing,(.12,.05),(0,0,z),flick,thumb=(None,-1-cl((thumb-.3)/.4) if thumb>.3 else None))
def stand(a,t,p,R,f=None,thumb=0.,open_=0.,nod=0.,turn=0.,arms=0.):
    """he stands in the snow; open_: wings unfold, arms 0..1: hands lift a little to the sides, palms forward"""
    b=math.sin(t*2*pi*.32); arm=lambda q:(V((lp(.04,.20,arms),q*lp(.27,.52,arms),lp(.86,1.10,arms)+.01*b)),V((lp(.1,.4,arms),q*lp(.05,.8,arms),lp(-1,.15,arms))),V((lp(0,.9,arms),lp(-q,0,arms),lp(0,.35,arms))),V((-.6,q*.7,-.2))); Rr=arm(-1)
    if thumb>0: w=sm(thumb); T=(V((.36+.010*math.sin(t*21),-.22+.012*math.sin(t*17),1.32+.010*math.sin(t*25))),V((.45,.85,.15)),V((-.8,.4,0)),V((-.2,-1,-.6))); Rr=tuple(V(x).lerp(V(y),w) for x,y in zip(Rr,T))
    a.act(t,p,R,{'Pelvis':rx(.03*math.sin(t*1.1)),'Spine1':ry(-.05+.03*b),'Neck':ry(nod*.4)@rz(turn*.4),'Head':ry(nod*.6)@rz(turn*.6)@rx(.04*math.sin(t*.9))},arm(1),Rr,(V((0,.14,.09)),V((1,.2,0)),0.),(V((.05,-.13,.09)),V((1,-.2,0)),0.),(.25,lp(.25,.95,thumb)),f or face(t,smile=.5,seed=3),(lp(-.75,.02,open_),lp(-.18,-.42,open_)+.05*math.sin(t*1.6),.95*open_),(.05,0),(0,0,-.02),thumb=(None,-1-cl((thumb-.3)/.4) if thumb>.3 else None))
class Feathers:
    """loose feathers that sail down, swing from side to side and stay on the snow"""
    def __init__(s,n=16,seed=0,size=(.10,.19)):
        from feather import feather
        r=random.Random(seed); s.o=[]; F_=[feather(1.,seed=40+k,n=84,name='loosefeather',col=(.95,.94,.92),shaft=(.80,.74,.64),glow=.035) for k in range(3)]          # real feathers with barbs that let the light through (the simple leaves looked like black flakes from below)
        for i in range(n):
            L_=r.uniform(*size)*1.12; o=F_[i%3] if i<3 else link(bpy.data.objects.new('loosefeather',F_[i%3].data)); o.scale=(L_,)*3; s.o.append((o,[r.random() for _ in range(7)]))
    def set(s,t,q,at,floor=lambda x,y:0.,up=1.5,wide=1.6,fall=.42):
        """q: seconds since they came loose at the place `at`"""
        for o,r in s.o:
            q_=q-r[5]*.8
            if q_<0: place(o,(0,0,-90)); continue
            h=up*(.4+r[1])*(1-math.exp(-q_*3.2)); x=at[0]+math.cos(r[0]*6.283)*wide*(.2+.8*r[2])*(1-math.exp(-q_*1.6)); y=at[1]+math.sin(r[0]*6.283)*wide*(.2+.8*r[2])*(1-math.exp(-q_*1.6)); fl=floor(x,y)+.012; z=at[2]+h-fall*(.7+.6*r[3])*max(0,q_-.25); on=z<=fl; tl=min(q_,(at[2]+h-fl)/(fall*(.7+.6*r[3]))+.25); sw=math.sin(tl*2.6*(.8+.5*r[4])+r[6]*6); k=.22*(1-.0*on)
            place(o,(x+k*sw*math.cos(r[4]*6),y+k*sw*math.sin(r[4]*6),max(z+.05*abs(sw)*(not on),fl)),rz(r[6]*6.283+.6*tl)@ry((.55*sw+.2) if not on else .03)@rx((.5*math.cos(tl*2.6)) if not on else .05))
