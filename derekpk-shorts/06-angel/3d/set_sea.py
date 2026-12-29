# chorus 2: the bridge over the wild sea. Film 114.9 - 152.5 s. The bridge falls down right behind him, and everything that lives in the sea comes along
from sea import *
LANE=-1.9; SP=22.; T0,T1=114.9,152.5; END_=768.
_g=np.arange(112.,156.,1/240); _r=np.array([keys(float(t),(145.75,1.),(146.05,.5),(149.45,.5),(149.85,1.)) for t in _g]); _s=112.+np.cumsum(_r)/240; _s+=114.9-np.interp(114.9,_g,_s)
f2s=lambda t:float(np.interp(t,_g,_s)); s2f=lambda s:float(np.interp(s,_s,_g)); TIME=(f2s,s2f)
X=lambda t:(t-T0)*SP; Q=lambda n:f2s(hb(n)); hn=lambda t:Q(round((t-.5445)/(B2/2)))
TOW=[225-360,225,585,945]
SHK=hn(124.1); WHI=hn(130.45); CAN=[hn(132.3)+B2/2*i for i in range(4)]; TEN=[(hn(134.52),1),(hn(135.43),-1),(hn(136.33),1)]; SUB=hn(137.25); SUBT=f2s(4101.4/30); DUK=hn(140.0); TOP=hn(144.48); WAV=f2s(hb(334))
ARMY=[-46.,44.,-27.,34.]; ARMX=[13.5,10.5,8.,1.]                              # where the four arms hang out of the big wave, across the road (measured with t/findx.txt: none in front of the car, none through duck, whale, shark or ship)
WIN=f2s(147.85)-1e-4                              # from this cut on everything rides in the big wave (it used to jump there two pictures before the cut)
JUMP=(684.,720.)                                # the hole in the bridge; the whale is the bridge there
WX=702.; WA=f2s(147.6)                          # where and when the whale is highest
AIR=(.20,.155,.20); lerp_=lp
def falls():
    """second at which every piece of the bridge breaks off"""
    f={}; gap=lambda t:keys(t,(115.6,62.),(117.6,24.),(119.0,-3.),(119.3,-6.),(121.7,-6.),(122.6,9.),(126.,14.),(128.5,20.),(130.4,24.),(131.2,12.),(131.6,18.),(134.2,15.),(134.4,10.),(136.9,9.),(139.,12.),(140.9,16.),(141.2,40.),(144.35,68.),(144.75,7.),(146.,-2.))
    ts=np.arange(115.4,156,.01); fr=np.array([X(t)-2.4-gap(float(t)) for t in ts]); fr=np.maximum.accumulate(fr)
    for n in range(-34,int(END_//SEG)):
        k=np.searchsorted(fr,(n+1)*SEG); 
        if k<len(ts): f[n]=float(ts[k])
    xi=X(WHI)-13
    for n in (int(xi//SEG)-1,int(xi//SEG)): f[n]=min(f.get(n,99999),WHI-.30+.06*(n%2))
    for T,s in TEN: n=int((X(T)-9)//SEG); f[n]=min(f[n],T+.02)
    n=int((X(SUB)-10)//SEG); f[n]=min(f[n],SUB-.05)
    for n in range(49,53): f[n]=min(f[n],TOP+.42+.06*(52-n))
    for n in (53,54,55,56): f[n]=max(f.get(n,0.),147.3+.1*(n-53))          # the last piece before the hole hangs together until the wave takes it (it floated in the air, broken at both ends)
    for n in range(int(JUMP[0]//SEG),int(JUMP[1]//SEG)): f[n]=143.0+.3*(n%3)
    return f
def carz(x):
    """how high the car is: over the hole he bounces over the back of the whale"""
    return keys(x,(684.,0.),(687.,-.10),(690.,-.36),(692.5,-.60),(693.8,-.66),(694.8,-.42),(695.5,-.14),(696.3,.07),(697.,.18),(697.8,.21),(698.5,.13),(699.3,.02),(700.5,-.05),(701.4,-.08),(702.2,-.10),(703.6,-.09),(704.4,-.02),(705.3,.07),(706.5,.22),(708.,.38),(710.,.52),(712.4,.56),(716.,.40),(718.4,.20),(720.5,0.),(724.,0.)) if 684<x<724 else 0.
def slope(x):
    """how far the nose points up (measured on the back of the whale: the wheels stay on the skin)"""
    return keys(x,(684.,0.),(688.,-.05),(692.,-.10),(694.,-.07),(695.5,-.04),(696.3,.02),(697.,.11),(697.8,.17),(698.5,.17),(699.3,.13),(700.,.09),(700.7,.10),(701.4,.13),(702.2,.17),(702.9,.20),(703.6,.24),(704.4,.23),(705.3,.19),(706.5,.16),(709.,.10),(712.5,0.),(717.,-.07),(720.5,-.09),(722.,0.),(724.,0.)) if 684<x<724 else 0.
def ridge(x,y,t):
    """giant waves: (height, foam, forward)"""
    dz=np.zeros_like(x); fo=np.zeros_like(x); dx=np.zeros_like(x); dy=np.zeros_like(x)
    global RG; RG=None
    def add(u,v,A,w,side,ax,big=False,web=False):
        """u = distance in front of the crest, v = along it"""
        nonlocal dz,fo,dx,dy
        g=np.exp(-np.where(u>0,(u/(w*.55))**2,(u/(w*1.25))**2))*np.exp(-(v/side)**4); n_=.95+.05*np.sin(v*.047+1)+.018*np.sin(v*.23+t); dz=dz+A*g*n_; c=np.clip((g-(.80 if big else .90+.05*np.sin(v*.9+t*2)))/(.18 if big else .09),0,1); fo=np.maximum(fo,c*((.50+.22*np.sin(v*.13+u*.4)) if big else (.30+.20*np.sin(v*1.1+u*.8+2*np.sin(v*.37+t))*np.sin(u*1.7+v*.5)))+.42*np.clip(g*1.3-.35,0,1)*np.clip(np.sin(v*.9+np.sin(v*.31)*2+u*.05)*.5+.5+.25*np.sin(v*2.3),0,1)**1.5); f=A*(.58 if big else .42)*np.clip((g-.45)/.55,0,1)**(2.5 if big else 1.6); dx=dx+f*ax[0]; dy=dy+f*ax[1]
        if big or web: global RG; q=np.clip(g*n_,0,1.1); qc=q if big or t<137. else np.exp(-np.where(u>0,(u/(w*.55))**2,(u/(w*1.25))**2)); RG=(np.clip(q*2.2-.25,0,1)*min(1,A/14),q,np.stack([np.where(u>0,qc,2.-qc)*A*.115-t*1.5,v*.62+.35*np.sin(q*7+v*.4),np.full_like(q,t*.30)],1))
    if 129.5<t<137.5: a=cl(min((t-130.2)/1.2,(136.8-t)/1.5)); xs,ys=ship(t); add(-(y-ys)+2,x-xs,9.0*a,24.,55.,(0,-1),web=True) if a>0 else None
    if 137.5<t<143.5: a=cl(min((t-137.9)/1.0,(143.2-t)/1.4)); yw=8-(t-DUK)*13.; add(-(y-yw)-2,x-(X(DUK)-22),15.5*a,22.,18.,(0,-1),web=True) if a>0 else None
    if t>143.: a=amp(t); xw=wave(t); add(x-xw,y,36.*a,30.,210.,(1,0),True) if a>0 else None
    return dz,fo,dx,dy,RG
wave=lambda t:min(END_-14,END_-14-max(0,WAV-t)*27.,X(t)-5.4-20.5*amp(t))          # its lip always stays 3 m behind the bumper (it had cut the car in half)
amp=lambda t:cl((t-143.2)/2.6)*(1-.8*sm((t-WAV-.05)/1.5))
lip=lambda t:wave(t)+20.5*amp(t)                 # the crest curls forward: here is its edge
rid=lambda t:LEVEL+33*amp(t)                    # how high the back of the wave is
def face(z,t):
    """x of the front side of the last wave at height z: what bursts out of it stands there"""
    b_=suck(t); t=WT(t); A=max(.01,36*amp(t)); g=cl((z-LEVEL)/A,.02,1.); return -b_+wave(t)+16.5*math.sqrt(-math.log(g))+A*.58*cl((g-.45)/.55)
sink=lambda t:40.*max(0,t-WAV-.05)**2; suck=lambda t:7.*max(0,t-WAV)+40.*max(0,t-WAV)**2; WT=lambda t:min(t,WAV)                # when the wave breaks at the end of the bridge it takes the monsters down with it
def ship(t): return X(hn(132.7))-34+(t-132.7)*9.,26.-(t-130.9)*11.5
def subpaint(h):
    """a yellow submarine out of steel plates: its own picture gives dirt and lines, round windows on both sides"""
    for o in parts(h):
        for sl in o.material_slots:
            m=sl.material; 
            if not m or m.get('yel'): continue
            m['yel']=1; p=bsdf(m); N,L=nodes(m); l=[l_ for l_ in L if l_.to_node==p and l_.to_socket.name=='Base Color']; src=l[0].from_socket if l else None; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.20,.085,.008,1); mx.inputs[7].default_value=(.90,.52,.02,1); tc=N.new('ShaderNodeTexCoord'); n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=7.; n1.inputs['Detail'].default_value=9; L.new(tc.outputs['Generated'],n1.inputs['Vector']); r=N.new('ShaderNodeMapRange'); L.new(n1.outputs[0],r.inputs[0]); r.inputs[1].default_value=.30; r.inputs[2].default_value=.48; r.inputs[3].default_value=.35; k_=r.outputs[0]
            if src:
                bw=N.new('ShaderNodeRGBToBW'); L.new(src,bw.inputs[0]); r2=N.new('ShaderNodeMapRange'); L.new(bw.outputs[0],r2.inputs[0]); r2.inputs[1].default_value=.0; r2.inputs[2].default_value=.10; r2.inputs[3].default_value=.35; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(k_,mu.inputs[0]); L.new(r2.outputs[0],mu.inputs[1]); k_=mu.outputs[0]
            L.new(k_,mx.inputs['Factor']); L.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Metallic'].default_value=0; [L.remove(l_) for l_ in list(L) if l_.to_node==p and l_.to_socket.name in ('Metallic','Roughness')]; p.inputs['Roughness'].default_value=.30; p.inputs['Coat Weight'].default_value=.6
    bpy.context.view_layer.update(); I=h.matrix_world.inverted(); W=np.concatenate([np.array([tuple(I@(o.matrix_world@v.co)) for v in o.data.vertices]) for o in parts(h) if len(o.data.vertices)>500]); br=mat('subring',(.30,.20,.07),.3,.9); gl=mat('subglass',(.02,.03,.035),.04,0.,Emission_Color=(1,.62,.25,1),Emission_Strength=.9); st=mat('substripe',(.30,.015,.012),.35); L_=W[:,0].max()-W[:,0].min(); xm=(W[:,0].max()+W[:,0].min())/2
    from mathutils.bvhtree import BVHTree
    pv=[]; pf=[]
    for o in parts(h):
        M_=I@o.matrix_world; k_=len(pv); pv+=[M_@v.co for v in o.data.vertices]; pf+=[tuple(k_+i for i in q.vertices) for q in o.data.polygons]
    tr=BVHTree.FromPolygons(pv,pf); side=lambda x,z,s:(lambda q:None if q is None else q.y)(tr.ray_cast(V((x,s*12,z)),V((0,-s,0)))[0]); zc=max(np.arange(-6.5,3.,.2),key=lambda z:sum((side(xm+dx,float(z),1) or 0.) for dx in (-7,-3,2,6))); print('SUB hull middle',round(float(zc),2)); zw=float(zc)+.7
    for s in (1,-1):
        for i in range(8):
            x=xm+L_*(-.27+.085*i); y=side(x,zw,s)
            if y is None: continue
            bpy.ops.mesh.primitive_torus_add(major_radius=.50,minor_radius=.10,major_segments=36,minor_segments=10,location=(x,y,zw),rotation=(pi/2,0,0)); q=bpy.context.object; q.data.materials.append(br); q.data.shade_smooth(); q.parent=h; q.matrix_parent_inverse=Matrix.Identity(4); g=cyl('subwin',.48,.14,(x,y,zw),gl,axis='Y',parent=h,n=32); h['parts']=list(h['parts'])+[q.name,g.name]
def build():
    global car,man,O,W,B,D,ang
    reset('fire_sky',1.0,rad(-68),((.93,.27,.13),3.4,(1,.38,.13),1.2),soft=True); O={}; HOOKS.append(foam); W=Sea(hs=6.6,extra=ridge,air=AIR); car=Car(); man=Driver(); ang=Angel(.55) if REP[0] else None; B=Bridge(-900,END_,tower0=225.,air=AIR); plain=next(o.data for n,o in B.o.items() if n%3); [setattr(B.o[n],'data',plain) for q in (-.9,-.6,-.3,0,.3,.6,.9,1.2) for n in (int((X(SHK+q)-6)//12)+d for d in (-1,0,1)) if n in B.o]; D=Drops(44000); B.fall=falls(); B.tfall=(585.,50.,topple,TOP); P=puffmat((.62,.66,.74),.55,.72); O['P']=P; fi=firemat(); sk=smokemat(.42,.6); dark=mat('sub',(.02,.022,.025),.35); flakes(-40,END_+90,n=9000,h=9,w=10)
    bpy.context.scene.cycles.sample_clamp_direct=12.          # the sun mirrored in the water: without a limit its few very bright sparks made glowing patches that flickered from picture to picture
    # the land at the other side
    ground(END_,END_+420,half=30); forest(END_+14,END_+420,seed=31,near=9.5,dens=.55,far=26); xs=END_+np.concatenate([np.linspace(0,60,31),np.geomspace(64,2600,90)]); ys=np.concatenate([-np.geomspace(26,2600,90)[::-1],np.geomspace(26,2600,90)]); 
    def hh(x,y):
        d=x-END_; a=abs(y); return height(x,30 if a<30 else min(a,34))+sm((a-26)/40)*(2.6*noise.noise(V((x*.021,y*.021,3)))+1.1*noise.noise(V((x*.06,y*.06,7)))+5.*sm((a-60)/260)*sm(d/90+.2))
    MT=mountains(END_+16,END_+1150,y0=62,y1=1900,h=330,haze=(.52,.52,.60),hz=.30,seed=5,step=7.,front=250.); rock=MT[0].data.materials[0]
    v=[(x+(5*noise.noise(V((y*.03,1,2))) if x==xs[0] and abs(y)>30 else 0),y,hh(x,y)) for x in xs for y in ys]; m=len(ys); f=[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(len(xs)-1) for j in range(m-1) if not (ys[j]<0<ys[j+1])]; o=mesh('coast',v,f,rock,smooth=True); a_=o.data.attributes.new('snow','FLOAT','POINT'); a_.data.foreach_set('value',np.full(len(v),1.25,np.float32))
    v=[];f=[]; yy=np.concatenate([-np.geomspace(26,2600,230)[::-1],np.linspace(-25,25,60),np.geomspace(26,2600,230)]); ny=len(yy); NR=22; sn=[]
    for j in range(NR):
        for y in yy:
            y=float(y); u=j/(NR-1); top=hh(END_,y) if abs(y)>=26 else height(END_,y); z=lerp_(top,LEVEL-6,u); far=1+min(3.,abs(y)/320); q=noise.ridged_multi_fractal(V((y*.045/far**.5,z*.075,2.)),.9,2.1,5,1.,2.)-1.1; bk=noise.noise(V((y*.013,z*.045,9.))); led=(.5+.5*math.sin(z*(.9+.5*bk)+y*.021+9.*noise.noise(V((y*.011,z*.03,5.)))))*sm(.5+1.7*noise.noise(V((y*.028,z*.06,2.)))); gul=noise.ridged_multi_fractal(V((y*.020,z*.012,6.)),.9,2.1,4,1.,2.)-1.1      # broken ledges and steep gullies in the rock (straight ledges looked like stripes)
            x=END_+.15+(5*noise.noise(V((y*.03,1,2))) if abs(y)>30 else 0)-((1.8+2.3*max(-.6,q)+.9*led+3.2*max(-.5,gul))*min(1,u*7)*(1.+.25*far)+7.5*u); v.append((x,y,z+(.0 if j==0 else .35*noise.noise(V((y*.5,z*.9,1)))))); sn.append(1.1 if j==0 else .50+.30*led-.62*u+.75*noise.noise(V((y*.035,z*.05,4.)))+.45*noise.noise(V((y*.13,z*.16,8.)))-.25*max(0.,gul))
    for j in range(NR-1):
        for i in range(ny-1): a=j*ny+i; f.append((a,a+1,a+ny+1,a+ny))
    o=mesh('cliff',v,f,rock,smooth=True); a_=o.data.attributes.new('snow','FLOAT','POINT'); a_.data.foreach_set('value',np.array(sn,np.float32))
    # the tower that falls: the upper part comes loose
    import bmesh; o=B.tw[585]; rj=random.Random(8)
    def half(side):
        b=bmesh.new(); b.from_mesh(o.data); g=bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,CUTZ),plane_no=(0,0,1),clear_inner=side>0,clear_outer=side<0); ed=[e_ for e_ in g['geom_cut'] if isinstance(e_,bmesh.types.BMEdge)]; pts=[(e_.verts[0].co.copy(),e_.verts[1].co.copy()) for e_ in ed]
        try: bmesh.ops.edgenet_fill(b,edges=ed)
        except Exception as x_: print('no lid',x_)
        for p,q in pts:                                       # torn steel along the edge
            n=max(2,int((q-p).length/.42))
            for i in range(n): a,c=p.lerp(q,i/n),p.lerp(q,(i+1)/n); w=[b.verts.new(a),b.verts.new(c),b.verts.new(a.lerp(c,rj.uniform(.1,.9))+V((rj.uniform(-.22,.22),rj.uniform(-.22,.22),-side*rj.uniform(.15,1.0))))]; b.faces.new(w)
        d=bpy.data.meshes.new('half'); b.to_mesh(d); b.free(); d.materials.append(B.st); d.materials.append(B.st); return d
    top,low=half(1),half(-1); top.transform(Matrix.Translation((0,0,-CUTZ))); [setattr(c,'location',(0,c.location.y,52.8-CUTZ)) for c in o.children]; o.data=top; q=link(bpy.data.objects.new('stump',low)); q.location=(585,0,0); O['tower']=o
    O['shark']=Shark(.62); O['whale']=load('d24d1902',scale=.0195,turn=pi/2,ground=False); play(O['whale'],speed=1.6,offset=48)
    for m in [s.material for p in parts(O['whale']) for s in p.material_slots]: bsdf(m).inputs['Roughness'].default_value=.2; bsdf(m).inputs['Specular IOR Level'].default_value=.7
    O['ship']=load('fe0ea2ce',scale=.0105,turn=-pi/2); O['sub']=load('abd6a2cd',scale=.0078,turn=-pi/2,ground=False); canvas(O['ship']); subpaint(O['sub'])
    # tentacles: the movement of the model, each at another place in it
    O['ten']=[]
    for i in range(5): h=load('d286a33b',scale=1.25,ground=True); play(h,speed=1.5,offset=i*47,pong=(1,1,0,0,0)[i]); O['ten'].append(h); [setattr(bsdf(s.material).inputs['Roughness'],'default_value',.18) for p in parts(h) for s in p.material_slots if s.material]
    b0=set(bpy.data.objects)
    with bpy.data.libraries.load(A+'ph/rubber_duck_toy/rubber_duck_toy.blend',link=False) as (a,c): c.objects=[n for n in a.objects]
    L=[o for o in c.objects if o and o.type=='MESH']; h=empty('duck'); bpy.context.view_layer.update(); PQ=np.concatenate([np.array([v.co for v in o.data.vertices]) for o in L]); print('DUCK',PQ.min(0).round(3),PQ.max(0).round(3),[o.name for o in L]); k=13./float((PQ.max(0)-PQ.min(0)).max())
    for im in bpy.data.images:
        if im.source=='FILE' and not os.path.exists(bpy.path.abspath(im.filepath)): q=A+'ph/rubber_duck_toy/textures/'+os.path.basename(im.filepath.replace('\\','/')); im.filepath=q if os.path.exists(q) else im.filepath
    for o in L: link(o); o.parent=h; o.matrix_local=Matrix.Rotation(DTURN,4,'Z')@Matrix.Scale(k,4)@Matrix.Translation((0,0,-float(PQ[:,2].min())))
    ey=mat('duckeye',(.006,.006,.008),.04); ew=mat('duckwhite',(.80,.80,.78),.25)
    for s in (1,-1):
        n_=V((s*.60,-.72,.33)).normalized(); c_=V((0,-.025,.213))*k
        for r_,d_,m_ in ((.0225,.0690,ew),(.0155,.0750,ey)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r_*k,segments=32,ring_count=20); q=bpy.context.object; q.data.materials.append(m_); q.data.shade_smooth(); q.parent=h; q.matrix_local=Matrix.Rotation(DTURN,4,'Z')@Matrix.Translation(c_+n_*d_*k)@n_.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((1,1.12,.42,1)); L.append(q)
    O['duck']=h
    ball=mat('iron',(.02,.02,.022),.5,.6); O['balls']=[cyl('ball',.01,.01,(0,0,0),ball) for _ in range(8)]
    for o in O['balls']: bpy.ops.mesh.primitive_uv_sphere_add(radius=.21,segments=20,ring_count=12); q=bpy.context.object; me=q.data; me.materials.append(ball); me.shade_smooth(); bpy.data.objects.remove(q); o.data=me
    O['muz']=[(Cloud(7,sk,seed=200+i),Cloud(4,fi,seed=230+i)) for i in range(4)]
    # water: one pillar for each piece that hits the sea, and big ones for the animals
    O['pc']=[Cloud(9,P,seed=300+i) for i in range(9)]; r=random.Random(4)
    for n,T in B.hits():
        if T>114.5: D.go(T,(n*SEG+6+r.uniform(-1,1),r.uniform(-1,1),LEVEL),n=520,v=8.,up=17.,line=(12,11,0),size=(.05,.24),seed=n,life=3.6)
    xs=lambda t:X(t)-5; O['ev']=[]
    def ev(T,at,h,r_,n=1800,drift=(0,0,0),v=9.,up=19.,cards=16,size=(.05,.28)): D.go(T,(at[0],at[1],at[2]),n=n,v=v,up=up,drift=drift,size=size,seed=len(O['ev'])+900,life=4.2); O['ev'].append((T,at,h,r_,drift,Cloud(cards,P,seed=400+len(O['ev']))))
    ev(SHK-2.15,(X(SHK-2.0)-2,-19,LEVEL),17,4.5,2600,(14,5,0)); ev(SHK+2.1,(X(SHK+1.7),20,LEVEL),16,5,2400,(9,2,0)); ev(126.6,(X(127.0),13,LEVEL),19,4.5,2600,(19,-1,0)); ev(WHI-3.2,(X(WHI)-13-44,27,LEVEL),18,5,2400,(12,-5,0)); ev(WHI+.02,(X(WHI)-13,-1,-.5),7,6,1800,(5,0,0),11.,9.); ev(WHI+1.7,(X(WHI)-9,-4,LEVEL),22,8,3200,(4,0,0)); 
    for T,s in TEN: ev(T-1.35,(X(T)-9,s*13,LEVEL),15,4,1500,(3,0,0))
    ev(SUB-.75,(X(SUB)-10,0,LEVEL),12,5,1800); ev(DUK+.0,(X(DUK)-19,7,0),3.2,6,2200,(2,3,0),10.,8.); ev(DUK+1.6,(X(DUK)-13,-22,LEVEL),20,7,2600,(0,-3,0)); ev(TOP+1.75,(615,0,LEVEL),20,12,3000); ev(WA-1.5,(WX-8,0,LEVEL),12,6,2600,(6,0,0)); ev(WA+1.55,(WX+6,0,LEVEL),14,6,2200); 
    O['surf']=Cloud(64,P,seed=877)
    for i in range(34): T=143.84+i*.17; D.go(T,(lip(T)+2,0,rid(T)+1),n=330,v=5.,up=6.,drift=(20,0,0),line=(3,90,2),size=(.08,.36),seed=700+i,life=1.5)
    for i in range(7): T=WAV+.03*abs(i-3); D.go(T,(END_-4,-54+18*i,-1.),n=5200,v=11.,up=21.,drift=(5,0,1),size=(.02,.14),line=(5,24,1.),seed=950+i,life=4.2); O['ev'].append((T,(END_-4,-54+18*i,-2),13,9,(4,0,0),Cloud(12,P,seed=460+i)))
    # the shark brings the sea with it: water that rises beside the bridge and flies along, streams off its body, and a second fountain where it dives in again
    sp_=lambda q:(X(SHK+q)-6.0+.8*q+2.2*max(0,-q-.2),q*9.0+LANE*.5,8.2-4.9*.84*q*q)
    wm_=puffmat((.95,.97,1.),1.0,.7); evw=lambda T,at,h,r_,n,drift,v,up,cards,size: (D.go(T,(at[0],at[1],at[2]),n=n,v=v,up=up,drift=drift,size=size,seed=len(O['ev'])+900,life=4.2),O['ev'].append((T,at,h,r_,drift,Cloud(cards,wm_,seed=400+len(O['ev'])))))          # white mist (the other one looked like smoke against the light)
    for q,dx,y,z0,h,r_,n,up in ((-2.40,1.0,-19.5,-8.,18,4.2,4200,26.),(-2.16,0.,-18.,-7.,17,4.4,4200,24.),(-1.94,-1.5,-16.,-6.,13,3.6,3000,20.),(1.24,-1.,12.5,-4.5,16,5.,3800,25.),(1.40,-3.5,14.,-5.,18,5.5,3800,27.),(1.56,-6.,15.,-6.,14,4.5,2400,24.)): evw(SHK+q,(X(SHK+q)+dx,y,z0),h,r_,n,(22.5,3.5,0),8.,up,18,(.06,.30))
    for i in range(34): q=-1.95+i*.055; D.go(SHK+q,sp_(q),n=int(460*(1-.62*i/33)),v=2.8,up=3.2,drift=(21.5,6.5,max(-2,-2*4.9*.84*q*.6)),line=(9,2.4,3.4),size=(.06,.26),seed=1000+i,life=1.6)
    ic=[mat('brokenc',(.125,.135,.145),.95),mat('brokend',(.075,.080,.086),.95),mat('asphc',(.030,.030,.032),.9)]; O['ch']=[Chunks(30,ic,(.12,.55),seed=500+i) for i in range(6)]; O['tch']=[Chunks(50,ic,(.10,.55),seed=561),Chunks(30,ic,(.45,.95),seed=562)]; O['tsp']=Chunks(90,[mat('spark',(1,.55,.18),.5,Emission_Color=(1,.48,.13,1),Emission_Strength=38.)],(.03,.075),seed=563,long=2.8); O['tdu']=[Cloud(46,puffmat((.56,.50,.47),.62),seed=564),Cloud(26,puffmat((.86,.90,.97),.92),seed=565)]; O['rim']=[slab(.72+.09*(i*5%7),ic[i%2],ic[2],930+i) for i in range(13)]; O['dust']=[Cloud(14,puffmat((.55,.48,.47),.5),seed=520+i) for i in range(6)]; O['gulp']=[Cloud(n_,puffmat((.80,.87,.93),.60,.75),seed=660+i) for i,n_ in enumerate((44,36,40))]; gulpdrops(D); O['wsp']={}; O['ws']=[Cloud(16,puffmat((.80,.86,.92),.62,.8),seed=640+i) for i in range(7)]; O['mist']=Cloud(84,puffmat((.72,.78,.88),.60,.62),seed=600); O['cj']=[Chunks(7,ic,(.06,.3),seed=540+i) for i in range(6)]
TOWX=637.6                                 # where the front of the fallen tower lies on the road
def topple(t):
    """angle of the falling tower"""
    return (pi/2+.02)*(math.sinh(cl((t-140.7)/(TOP-140.7))*3.1)/math.sinh(3.1))
DTURN=0.; CUTZ=-1.0                       # where the tower breaks: just under the road
def hide(h,on): show(h,on)
def drops(t,cam):
    H_=[h for h in B.hits() if 0<=t-h[1]<3.4]
    for i,c in enumerate(O['pc']):
        m=[h for h in H_ if h[0]%9==i]
        if m: n,T=m[-1]; c.set(t-T,cam,column((n*SEG+6,9. if abs(t-WA)<2.4 else 0,LEVEL),12,5.5,2.6))
        else: c.set(-1,cam,lambda i,q,s:((0,0,-300),.1,0))
    for T,at,h,r_,dr,c in O['ev']: q=t-T; c.set(q if 0<=q<3.6 else -1,cam,column((at[0],at[1]+(8.5 if abs(T-WA)<2. else 0),at[2]),h,r_,3.0,(dr[0]*.5,dr[1]*.5,0))          # (behind the whale: the soft cards cut through it with a hard edge)
        if 0<=q<3.6 else (lambda i,q,s:((0,0,-300),.1,0)))
GULP=lambda:((.15,-4.5+2*math.sin(WAV*1.3),4.5,1.),(.16,9.1,3.5,.8),(.12,-22.5,4.,1.))          # duck, shark, whale: when (after the wave breaks), where across the road, how high, how wide
def gulpdrops(D):
    for i,(q0,y,up_,wide) in enumerate(GULP()):
        z=rid(WAV)-(14.5,13.5,10.5)[i]-.8; D.go(WAV+q0+.02,(face(z,WAV)+4.6,y,z+1.),n=650,v=6.5*wide,up=10.,size=(.05,.24),drift=(8.,0,0),line=(1.5,5.*wide,3.5),seed=980+i,life=2.2)
def gulp(t,cam):
    """the wave swallows duck, shark and whale: where each of them goes under the water shoots up (the duck was simply gone from one picture to the next)"""
    T=WAV
    for i,(q0,y,up_,wide) in enumerate(GULP()):
        q=t-T-q0; on=0<=q<1.6; z=rid(T)-(14.5,13.5,10.5)[i]-.8; x=face(z,T)
        def fn(j,q,s,x=x,y=y,z=z,up_=up_,wide=wide): a=s[0]*6.283; e_=1-math.exp(-q*4.5); r=(.25+.75*s[1])*3.4*wide*(.35+1.5*e_); return (x+3.4+2.2*s[2]+(2.+6.5*s[3])*e_+3.*q,y+math.cos(a)*r,z+1.6+math.sin(a)*r*(.95 if math.sin(a)>0 else 1.5)+up_*(.05+1.1*s[2]*s[2])*e_-(9+9*s[4])*q*q),(.5+1.5*(1-math.exp(-q*5)))*(.45+1.*s[3]**2),cl(q*13)*cl(1-q/(.45+.75*s[1]))**1.3
        O['gulp'][i].set(q if on else -1,cam,fn if on else (lambda i,q,s:((0,0,-300),.1,0)))
def wsplash(t,cam):
    """white water round everything that sticks out of the last wave"""
    on=WAV-3<t<WAV+1.; a=max(amp(t),.5) if t>WAV else amp(t)
    for j,c in enumerate(O['ws']):
        p=O['wsp'].get(j)
        if not on or not p: c.set(-1,cam,lambda i,q,s:((0,0,-300),.1,0)); continue
        r=(3.6,6.,7.,3.,3.,7.,2.6)[j]
        if j==5: r=4.4; p=(p[0]+1.2,p[1],p[2]-8.2)          # the duck: the spray stays low in front of it, it had cut through beak and neck
        def fn(i,q,s): k=(t*(1.3+.7*s[0])+s[1])%1; b=s[2]*6.283; return (p[0]+abs(math.cos(b))*r*(.35+.8*k)+2,p[1]+math.sin(b)*r*(.5+.8*k),p[2]-1.2+(3.4+3*s[3])*k*(1.35-k)*2),(.9+1.9*k)*(.7+.6*s[4 if len(s)>4 else 0])*r*.30,.95*math.sin(pi*min(1,k*1.05))*cl(a*2)
        c.set(1,cam,fn)
def mist(t,cam):
    # white mist that blows off the last wave
    on=t>143.5; a=amp(t); xw=wave(t); th=sm((t-WAV)/.5)
    past=lambda x:1-sm((x-X(t)+8.)/4.5)*sm((t-WAV-.33)/.2)          # it stays behind the car: cards in front of it cut the road with a straight edge
    def fn(i,q,s): k=(t*(.55+.3*s[0])+s[1])%1; y=-95+190*((i*.618)%1)+4*s[4]; return (lip(t)+1+10*k+th*16*s[2],y,LEVEL+33*a*(1-th*.45*s[2])+3.2*math.sin(k*3.1)+1-5*k),(3.2+4.6*k)*(.7+.6*s[3])*(.4+.6*a),.85*a**.3*math.sin(pi*min(1,k*1.02))*(1-sm((t-WAV-1.6)/1.5))*past(lip(t)+1+10*k+th*16*s[2])
    O['mist'].set(1 if on else -1,cam,fn)
LEAP=(145.55,f2s(149.95)-1e-4)
def surf(t,cam):
    """where the big wave runs over the bridge the water boils (it slid over road and lamps like a knife)"""
    gone=1-sm((t-146.62)/.14)          # after that the last piece of road is under water
    def fn(i,q,s): k=(t*(2.4+1.2*s[0])+s[1])%1; up_=(.5+2.3*s[3]**2)*k*(1.35-k)*2; return (face(.6+up_,t)+.3+2.2*k,-9.6+19.2*((i*.618)%1)+.5*s[4],-1.3+up_),(.45+1.15*k)*(.6+.7*s[3]),.95*math.sin(pi*min(1,k*1.05))*gone
    O['surf'].set(1 if LEAP[0]<t<WIN else -1,cam,fn if LEAP[0]<t<WIN else (lambda i,q,s:((0,0,-300),.1,0)))
def foam(t,cut,cam,co):
    for n,T in B.hits():
        q=t-T; thin=1-.62*sm((q-.25)/.8) if LEAP[0]<t<LEAP[1] else 1.
        if 0<q<6:                                                  # every piece hits at another place and makes its own ring that grows
            r=random.Random(n*7+1)
            for i in range(2): k=r.uniform(.55,1.2); W.foams.append((n*SEG+6+r.uniform(-4.5,4.5),r.uniform(-5.5,5.5),(1.+(7.5*(1-math.exp(-1.5*max(0,q-.10*i)))))*k,(1-q/6)*min(1,q*5)*r.uniform(.75,1.)*thin))
    for T,at,h,r_,dr,c in O['ev']:
        q=t-T
        if 0<q<7 and at[2]<-8: W.foams.append((at[0]+dr[0]*.4*min(q,1),at[1],r_*(1.1+2.0*(1-math.exp(-q))),(1-q/7)*(.50 if at[1]==-22 else .85)*(1-.56*sm((q-.4)/1.2) if LEAP[0]<t<LEAP[1] else 1.)))
    for x in TOW:
        for q in (1,-1): W.foams.append((x,q*8.4,3.6,.75))
    sx,sy=ship(t); [W.foams.append((sx,sy+d,5.5,.8)) for d in (-14,-6,3,12)] if 130<t<137 else None
def EYE(wh,t,q):
    z=2.2-1.1*q*q; R=rz(WE[0]+.05*q)@ry(WE[1]-.06*q)@rx(WE[2]+.10*q); place(wh,V((X(t)+WE[3],WE[4],z+WE[5]))-R@V(WE[6]),R,1.)
WE=(0.,-.42,-.16,-1.85,3.3,-.8,(7.65,-2.5,1.6))             # turn of the whale, where its eye is (car), the eye in the whale
def animals(t,cam,c):
    k=c.k; sh,wh=O['shark'],O['whale']
    # megalodon: over the car, from right to left; later under the hole
    if 121<t<127:
        q=t-SHK; vz=-2*4.9*.84*q; p=(X(t)-6.0+.8*q+2.2*max(0,-q-.2),q*9.0+LANE*.5,8.2-4.9*.84*q*q); bite=max(0,1-abs(q+.75)/.62)*1.15 if q<-.05 else max(0,1-abs(q-.42)/.33); sh.set(t,p,rz(math.atan2(9.,SP+.8-1.4*0))@ry(-math.atan2(vz,24)*.95)@rx(.30*math.sin(q*1.4)),jaw=cl(bite),sw=.30,sp=9,bend=-.22*cl(1-abs(q)/1.6)); show(sh.h,True)
    elif t>WIN: q=t-WAV; z=rid(WT(t))-13.5+2.2*math.sin(t*2.6); y=9.5-2.*q; x=face(z,t); z-=sink(t); O['wsp'][0]=(x,y,z-1.2); sh.set(t,(x+4.2+1.2*math.sin(t*2.6),y,z),rz(-.30+.12*math.sin(t*1.9))@ry(.22-.22*math.cos(t*2.6))@rx(.16*math.sin(t*1.3)),jaw=.62+.38*math.sin(t*7),sw=.42,sp=9,bend=.20*math.sin(t*2.6)); show(sh.h,t<WAV+1.1)
    else: place(sh.h,(0,0,-60)); show(sh.h,False)
    # whale: looks through his window, falls on the bridge behind him, and is the bridge in the end
    on=True
    if 126<t<129 and k.get('inside'): q=t-127.35; z=1.0-4.9*.95*q*q-1.5*q; EYE(wh,t,q)
    elif WHI-3.6<t<WHI+4:
        q=WHI-t; xi=X(WHI)-13
        if q>0: v=12.9-9.81*q; place(wh,(xi-q*13,q*8.6-1.0,2.6+12.9*q-4.905*q*q),rz(-math.atan2(8.6,13))@ry(lerp_(.17,math.atan2(v,15.6)*.9,sm((q-.04)/.62)))@rx(.35*q-.2),1.)
        else: f=max(0,-q-.12); place(wh,(xi+2.*-q,-1.-2.6*-q,2.6-4.905*f*f),rz(-math.atan2(8.6,13)-.12*-q)@ry(.17+.05*sm(-q/.3)+.10*-q)@rx(-.2+.5*q*-1),1.)
    elif WA-2.4<t<WA+2.4 and t<=WIN: q=t-WA; place(wh,(WX+1.5+q*2.0,LANE-1.15,-3.35-4.905*1.1*q*q),ry(-.10+.10*q)@rx(.05*math.sin(t*3)),1.)
    elif t>WIN: z=rid(WT(t))-10.5+1.8*math.sin(t*1.5); x=face(z,t); z-=sink(t); O['wsp'][1]=(x,-24,z-2.); place(wh,(x-1.,-24,z),rz(.26)@ry(-.34+.14*math.sin(t*1.9))@rx(.25),1.); on=t<WAV+1.1
    else: on=False; place(wh,(0,0,-90),rx(0),1.)
    show(wh,on)
def ships(t,cam,c):
    s=O['ship']; xs,ys=ship(t)
    if 127.9<t<137.4: z=W.z(xs,ys,t); place(s,(xs,ys,z-2.6),rz(-pi/2+.04*math.sin(t))@rx(.10*math.sin(t*1.5))@ry(.13*math.sin(t*1.15+1)),1.); show(s,True)
    elif t>WIN: z=rid(WT(t))-5.+1.2*math.sin(t*1.3)-sink(t); xl=lip(WT(t))-suck(t); O['wsp'][2]=(xl+2,24,z); place(s,(xl-1,24,z),rz(-.30)@ry(.70+.08*math.sin(t*1.6))@rx(.14*math.sin(t*2)),1.); show(s,t<WAV+1.1)
    else: place(s,(0,0,-90)); show(s,False)
    for i,T in enumerate(CAN):
        q=t-T; X0,Y0=ship(T); gy=Y0+(-9,-3.5,2,7.5)[(i*3)%4]; gz=1.2; act=0<=q<3; a,b=O['muz'][i]
        a.set(q if act else -1,cam,lambda j,qq,z:((X0+4.8+(1.2+7*z[0])*(1-math.exp(-qq*3)),gy+(z[1]-.5)*3*(.3+qq),gz+(z[2]-.4)*2+1.1*qq),.8+2.6*(1-math.exp(-qq*2.4))*(.6+z[3]*.6),.85*cl(1-qq/2.4)*cl(qq*30+.3))); b.set(q if act and q<.22 else -1,cam,lambda j,qq,z:((X0+4.8+2.2*z[0],gy+(z[1]-.5),gz+(z[2]-.5)),1.3*(.6+z[3]),cl(1-qq/.2)))
        for j in range(2): o=O['balls'][i*2+j]; vx=58.; y1=(LANE+(1.9,-1.6,.5,2.6)[i]) if j==0 else LANE+(5,-5.5,7,-3)[i]; tt=(X(T)+0-X0)/(vx-SP); on=act and q<2.2; place(o,(X0+5+vx*max(q-.03*j,0),lp(gy+j,y1,q/max(tt,.1)),gz+(3.0+j*.8)*4*(q/tt)*(1-q/tt)*.35+lp(0,2.15+j*.8-gz,q/tt)) if on else (0,0,-60)); show(o,on)
def kraken(t,cam,c):
    for i,h in enumerate(O['ten']):
        if i<3:
            T,s=TEN[i]; q=t-T; on=T-1.25<t<T+5.5; qs=max(0.,t-max(T+1.6,136.95)); x=X(T)-9; up=e(t,T-1.2,T-.5); sl=cl((t-(T-.36))/.36)**2.2; back=e(t,T+.35,T+2.); z=LEVEL-34+32*up-34*e(t,T+1.0,T+3.)-9.*qs*qs; tilt=-.32*up+1.02*sl*(1-back*.75)+.16*math.sin(qs*4.2)*sm(qs/.4)
        else: T,s=(135.2,1) if i==3 else (136.2,-1); on=133.8<t<(142. if i==3 else 136.95); qs=max(0.,t-137.05); x=X(T)+(34 if i==3 else 46); z=LEVEL-30+27*e(t,T-1.6,T-.2)-7.*qs*qs; tilt=.12*math.sin(t*1.7+i)+.20*math.sin(qs*4.2)*sm(qs/.4)
        if t>WIN and i<4: on=t<WAV+1.1; y=ARMY[i]-(12. if i==2 and t<LEAP[1] else 0.); x=lip(WT(t))-suck(t)-ARMX[i]; z=LEVEL-1.-sink(t); O['wsp'].update({3+i:(face(z+22,t),y,z+21)} if i!=2 else {}); place(h,(x,y+10.,z),rz(pi+(.10,-.08,.2,-.2)[i]+.06*math.sin(t*1.7+i*2))@ry(.05+.09*math.sin(t*2.3+i*1.7)),1.); show(h,on); continue          # the thick end stays deep in the wave, the arm comes out of its front and beats down beside the car
        # the model curls towards -X; turned so that it reaches over the road
        place(h,(x,s*(13.5),z) if on else (0,0,-120),rz((pi/2 if s>0 else -pi/2)+.12*math.sin(t*1.3+i))@ry(-tilt),1.); show(h,on)
def heavy(t,cam,c):
    # submarine: straight up through the road
    s=O['sub']; q=t-SUB; on=-1.2<q<3.2; k=-26+33*(1-(1-cl((q+.75)/1.55))**2)-7.*max(0,q-.9)**2; a=1.02-.55*max(0,q-.75); place(s,(X(SUB)-15+.62*k+2.*max(0,q),1.2*max(0,q-.6)**2,k) if on else (0,0,-120),rz(.10+.10*q)@ry(-a+.04*math.sin(t*3))@rx(.10*math.sin(t*2.2)),1.); show(s,on)
    # rubber duck: surfs over the bridge, sits down on the road for a moment and slides off
    d=O['duck']; q=t-DUK; on=136.9499<t<143.4 or t>WIN; 
    if t>WIN: z=rid(WT(t))-14.5+1.2*math.sin(t*2.1); y=-4.5+2*math.sin(t*1.3); x=face(z,t); z-=sink(t); O['wsp'][5]=(x+3.,y,z+1.6); place(d,(x+2.2,y,z),rz(pi/2-.10+.25*math.sin(t*1.7))@rx(.30+.12*math.sin(t*2.3))@ry(.14*math.sin(t*1.9)),1.); on=t<WAV+1.1
    else: y=9.-(q)*13.; zz=max(-.4+1.6*abs(math.sin(max(0,q)*4.2))*math.exp(-max(0,q)*1.2),0) if abs(y)<11 else None; w=W.z(X(DUK)-15,y,t) if on else 0; z=(w-3.7) if zz is None else max(zz,w-3.7*cl((abs(y)-6)/6)); sq=1-.16*math.exp(-max(0,q)*7)*(q>0); place(d,(X(DUK)-15+q*3,y,z) if on else (0,0,-120),rz(.95+.22*q)@rx(.18*math.sin(t*3.1))@ry(.14*math.sin(t*2.4)),(1.+(1-sq)*.6,1.+(1-sq)*.6,sq))
    show(d,on)
    # the tower
    tw=O['tower']; q=t-TOP; a0=140.7; u=cl((t-a0)/(TOP-a0)); th=topple(t); f=max(0,q-.50); Hx=2.05; RT=ry(th+.05*f)@rx(.012*math.sin(t*2)*u); place(tw,V((585+Hx,0,CUTZ-4.905*f*f+.25*u))-RT@V((Hx,0,0)),RT); show(tw,q<4)
    # pieces of road that fly
    E=[(WHI,(X(WHI)-12,0,0),9,9),(TEN[0][0],(X(TEN[0][0])-9,0,0),9,10),(TEN[1][0],(X(TEN[1][0])-9,0,0),9,10),(SUBT,(X(SUB)-12.4,.4,0),9,13),(DUK,(X(DUK)-15,0,0),8,7),(TOP,(636,0,0),12,12)]
    for (T,at,v,up),ch,du in zip(E,O['ch'],O['dust']): q=t-T; ch.set(q if 0<=q<3 else -1,at if 0<=q<3 else (0,0,0),v=v,up=up,drift=(6,0,0),floor=.05,gone=1.1); du.set(q if 0<=q<2.6 else -1,cam,spray(at,v=11,up=3.2,size=(.8,3.2),life=1.5,drift=(5,0,0)) if 0<=q<2.6 else (lambda i,q,s:((0,0,-300),.1,0)))
    # the top of the tower hits the road (picture 4334): pieces, sparks, a wall of dust and the snow of the road, over the whole width
    q=t-TOP; on_=0<=q<1.13; xh=TOWX; qh=q if on_ else -1
    O['tch'][0].set(qh,(xh+.6,0,.7),v=8.,up=14.,drift=(17,0,0),floor=.05,line=18.); O['tch'][1].set(qh,(xh+.4,0,.6),v=5.,up=10.5,drift=(14,0,0),floor=.2,line=16.); O['tsp'].set(qh,(xh+1.,0,.5),v=12.,up=9.,drift=(19,0,0),floor=.03,line=18.,burn=.5)
    wall=lambda sp,up,s0,s1,life,z0:(lambda i,q,s:((xh+(.4+.9*s[1])*sp*(1-math.exp(-q*2.2))/2.2+.4*s[2],(s[0]-.5)*18.5*(1+.35*q),z0+s1*.25+up*(s[2]**.8)*(1-math.exp(-q*7.5))-.9*q*q),lp(s0,s1,1-math.exp(-q*5.5))*(.65+.7*s[3]),cl(1-q/life/(.7+.6*s[2]))**1.2*cl(q*22+.25)))
    O['tdu'][0].set(qh,cam,wall(19.,7.,1.7,5.2,1.9,0.)); O['tdu'][1].set(qh,cam,wall(26.,2.2,1.,3.2,1.5,-.1))
    q=t-SUBT; fq=max(0.,t-B.fall.get(int((X(SUB)-10.5)//SEG),SUB))          # the submarine pushes the road up from below: a ring of broken plates opens around it and falls with the road
    for i,o in enumerate(O['rim']):
        if not -.1<q<2.6: place(o,(0,0,-300)); continue
        w=2*pi*i/13+.2*math.sin(i*7.); qi=q-.02*(i%3)-.32*sm(-1.7*math.sin(w)+.05); k=1-(1-cl(qi/.26))**2; rr=.5+(2.25+.35*math.sin(i*4.3))*k; sz=.72+.09*(i*5%7); ti=(.75+.28*math.sin(i*2.9))*k; place(o,(X(SUB)-12.7+2.5*k+math.cos(w)*rr*1.18,.2+math.sin(w)*rr,-.42+(.40+math.sin(ti)*sz*.8)*k-4.9*fq*fq),rz(w)@ry(ti)@rx(.25*math.sin(i*3.7)*k),1.)
    A_=[(T+.34,n) for n,T in B.fall.items() if 0<=t-T-.34<2.2]          # a third of a second later the car has passed the crack
    for i,ch in enumerate(O['cj']):
        m=[a for a in A_ if a[1]%6==i]
        if m: T,n=m[-1]; ch.set(t-T,((n+1)*SEG-.3,0,-.1),v=2.6,up=3.6,drift=(5,0,0),free=True,line=9.)
        else: ch.set(-1,(0,0,0))
def pose(t,c,ft):
    x=X(t); z=carz(x); pz=slope(x); st=(ft-.5445)/(B2/2); air=1 if 686<x<720 else 0; land=hit(t,(X_(720.6),1.)); y=LANE+.10*nz(t,3,.35)
    thr=.010*nz(t,71,9)*cl(1-abs(x-700)/600)+.010*hit(t,WHI,TOP,DUK,*[T for T,s in TEN],SUBT); car.cy=c.k.get('cy',0.); car.set(t,(x,y,z),yaw=.010*nz(t,4,.4),pitch=-pz+thr+.012*land*math.sin((t-X_(720.6))*16),dist=x,steer=.03*nz(t,5,.5),hand=.10*math.sin(ft*1.7)+.06*nz(ft,6,1.),bounce=(1.2+2.*hit(t,WHI,TOP,DUK,SUBT)) if not air else .1,swing=.35*hit(t,WHI,TOP,DUK)*math.sin(t*21)+(.9*air)); C=c.cam(t,ft)['p']
    l_=bpy.data.lights['sun']; l_.energy=3.4*c.k.get('sun',1.); l_.keyframe_insert('energy',frame=F[0])          # less sun where it stands right in his face
    tu=.38*math.sin((ft-20)*.55)*(1-c.k.get('front',0)); fm=s2f(ft) if 'film' not in c.k and ft<LEAP[1] else ft; f=singer(fm,look=(.5*tu,.05)); nd=.05; gr=1.          # fm: the clock of the song: in the slow motion his head and body had moved at half speed (the mouth was right: sing() reads the real film time)
    if c.k.get('fly'): kf=cl((fm-147.87)/.93); bf=math.sin(pi*kf); shut=sm((kf-.34)/.12)*(1-sm((kf-.64)/.12)); tu=-.16+.42*sm(kf); nd=.09-.46*bf; gr=1.7; f=singer(fm,look=(.3*tu,.10*bf),brow=.15+.80*bf,eyes=lp(1.,.03,shut))          # he floats: head back, eyebrows up, eyes shut in bliss (he had sat there like a wax figure)
    man.sit(fm,car,turn=tu,nod=nd,beat=beat(fm),tap=1,groove=gr,f=f); show(car.o['B_glass'],not c.k.get('inside')); B.pose(t); animals(t,C,c); ships(t,C,c); kraken(t,C,c); heavy(t,C,c); drops(t,C); wsplash(t,C); gulp(t,C); mist(t,C); surf(t,C)
    if c.k.get('rep') and ang: q=t-SHK; z0=SA-4.9*.84*q*q; hz=belly(O['shark'].h,[car.at((-3.6+.8*q+.12,2.0+q*9.+.30*s_,ROOF+.01+z0)) for s_ in (1,-1)]); hold(ang,ft,car,at=(-3.6+.8*q,2.0+q*9.,z0),hs=[2.05 if z is None else z for z in hz],load=1.0,yaw=.05,wing=(.10,.25+.50*math.sin(ft*8),.75+.25*math.cos(ft*8)))
X_=lambda x:T0+x/SP
def belly(h,ps):
    """how high the skin of the animal really is over each place in ps, as it is bent at this very keyframe: a ray straight up"""
    from mathutils.bvhtree import BVHTree
    bpy.context.scene.frame_set(int(F[0])); dg=bpy.context.evaluated_depsgraph_get(); r=[None]*len(ps)
    for o in parts(h):
        if o.type!='MESH': continue
        e=o.evaluated_get(dg); I=e.matrix_world.inverted(); I3=I.to_3x3(); T=BVHTree.FromObject(o,dg)
        for k,p in enumerate(ps):
            for dx in (-.07,0.,.07):
                a=V(p)+V((dx,0,.6)); hit_=T.ray_cast(I@a,(I3@V((0,0,1))).normalized())[0]
                if hit_ is not None: z=(e.matrix_world@hit_).z-p[2]; r[k]=z if r[k] is None else min(r[k],z)
    return r
at=lambda t,p:V((X(t),LANE,0))+V(p)
SA=2.35                                    # how high the angel flies under the belly of the shark (over the roof)
def under(t):
    """where the angel is while he carries the shark over the road"""
    q=t-SHK; return at(t,(-3.6+.8*q,2.0+q*9.,1.48+SA-4.116*q*q))
CUTS=[
 # the bridge from the air; behind him it starts to fall
 Shot(114.90,119.05,lambda t,f:dict(p=at(t,keys(t,(114.9,(-30,-25,15)),(117.0,(-13.5,-13,5.2)),(119.05,(-3.5,-10.2,2.3)))),to=at(t,keys(t,(114.9,(14,4,1.)),(117.0,(-1,1,.6)),(119.05,(-4.2,.5,.7)))),lens=24,f=11,focus=keys(t,(114.9,40.),(117.,17.),(119.05,10.)),hand=.4)),
 # the back wheel: the road breaks off right behind it
 Shot(119.05,121.75,lambda t,f:dict(p=at(t,keys(t,(119.05,(4.5,1.15,1.90)),(121.75,(3.5,.80,1.55)))),to=at(t,(-4.6,1.65,.42)),lens=23,f=9,focus=5.,hand=.5,shake=.6),front=1,sun=.55,smp=6,look=dict(exposure=.36,look='AgX - Medium High Contrast')),
 # megalodon
 Shot(121.75,126.30,lambda t,f:dict(p=at(t,keys(t,(121.75,(8.6,3.0,.85)),(126.3,(6.4,2.3,.70)))),to=at(t,keys(t,(121.75,(-4,-1.5,1.6)),(123.9,(-3,.6,4.4)),(126.3,(-2,2.4,2.0)))),lens=20,f=8,focus=7,hand=.5,shake=.5+1.1*hit(t,SHK)),front=1),
 # inside: an eye at the window
 Shot(126.30,128.55,lambda t,f:dict(p=car.at((.60,-.20,1.09)),to=car.at((-.25,.62,1.07)),lens=25,f=9,focus=.95,hand=.3,shake=.35),front=1,inside=1,look=dict(exposure=.1)),
 # the whale falls on the bridge
 Shot(128.55,131.60,lambda t,f:dict(p=at(t,keys(t,(128.55,(4.5,-13.0,4.6)),(131.6,(6,-10.2,3.6)))),to=at(t,keys(t,(128.55,(-10,6,5.0)),(130.4,(-7,0,2.4)),(131.6,(-5,0,0)))),lens=19,f=11,focus=12,hand=.5,shake=1.8*hit(t,WHI))),
 # pirates
 Shot(131.60,134.20,lambda t,f:dict(p=at(t,keys(t,(131.6,(9.2,-5.0,2.3)),(134.2,(6.6,-3.4,1.7)))),to=at(t,(-13,3.6,4.0)),lens=22,f=9,focus=9,hand=.5,shake=1.1*hit(t,*CAN))),
 # tentacles: left, right, left
 Shot(134.20,136.95,lambda t,f:dict(p=at(t,keys(t,(134.2,(-20.5,3.6,13.4)),(136.95,(-17.5,3.0,13.0)))),to=at(t,(1.5,1.0,.6)),lens=21,f=11,focus=17,hand=.5,shake=1.6*hit(t,*[T for T,s in TEN]))),
 # the submarine
 Shot(136.95,139.10,lambda t,f:dict(p=at(t,keys(t,(136.95,(1.5,-9.8,2.5)),(139.1,(5.0,-9.4,2.3)))),to=at(t,keys(t,(136.95,(-3.5,.5,1.3)),(137.7,(-4.5,.5,3.6)),(139.1,(-5.5,.5,3.2)))),lens=20,f=8,focus=10,hand=.5,shake=1.6*hit(t,SUBT)),nocab=-1),
 # a rubber duck (no cut here: the camera goes on from where it was, a cut to almost the same view looked like a hiccup)
 Shot(139.10,141.05,lambda t,f:dict(p=at(t,keys(t,(139.1,(5.0,-9.4,2.3)),(141.05,(4.2,-7.9,2.3)))),to=at(t,keys(t,(139.1,(-5.5,.5,3.2)),(140.1,(-7,2.6,3.2)))),lens=20,f=8,focus=10,hand=.5,shake=1.4*hit(t,DUK)),nocab=-1,join=1),
 # the tower leans
 Shot(141.05,142.90,lambda t,f:dict(p=at(t,keys(t,(141.05,(18,-14,8)),(142.9,(11,-9.,3.6)))),to=at(t,(-13,2,14)),lens=19,f=11,focus=45,hand=.5)),
 # and comes down behind him
 Shot(142.90,145.62,lambda t,f:dict(p=at(t,keys(t,(142.9,(8.2,2.6,.55)),(145.85,(6.8,2.2,.60)))),to=at(t,keys(t,(142.9,(-9,.9,9.)),(144.45,(-5,.8,3.4)),(145.8,(-4,.6,1.5)))),lens=19,f=9,focus=10,hand=.5,shake=2.4*hit(t,TOP)),front=1),
 # the hole
 Shot(145.62,f2s(147.85),lambda t,f:dict(p=at(t,keys(f,(145.85,(5.5,-10.5,1.5)),(147.85,(2.6,-8.2,.6)))),to=at(t,keys(f,(145.85,(.6,0,-.4)),(147.85,(-.2,0,-.5)))),lens=22,f=9,focus=9,hand=.4),nocab=2),
 # inside he floats a little
 Shot(f2s(147.85),f2s(148.80),lambda t,f:dict(p=car.at((.60,.10,1.215)),to=car.at((-.5,.29,1.17)),lens=30,f=9,focus=.9,hand=.3),front=1,inside=1,fly=1,cy=-.12,look=dict(exposure=.1)),
 # and lands on the other side
 Shot(f2s(148.80),f2s(149.95),lambda t,f:dict(p=(735.,1.7,.55),to=(X(t),LANE,.9+carz(X(t))),lens=22,f=8,focus=max(4,(V((735,1.7,.5))-V((X(t),LANE,1))).length),hand=.4,shake=1.2*hit(t,X_(720.6)))),
 # everything together in one wave; it stops at the end of the bridge
 Shot(f2s(149.95),f2s(152.5),lambda t,f:dict(p=at(t,keys(f,(149.95,(7.6,2.9,.50)),(152.5,(7.2,2.6,.75)))),to=at(t,keys(f,(149.95,(-14.,.6,15.5)),(150.7,(-13.,.6,11.5)),(151.5,(-10.,.5,5.6)),(152.5,(-6.,.2,2.4)))),lens=keys(f,(149.95,18.),(151.0,20.),(152.5,28.)),f=9,focus=8.,hand=.5,shake=2.2*hit(t,WAV))),
# ---- much later in the film: who pushed the shark
 Memory(164.00,166.36,SHK-.42,SHK+.40,lambda t,f:dict(p=at(t,(4.6,-5.6,1.9)).lerp(under(t)+keys(f,(164.6,V((6.0,-2.6,-.2))),(166.36,V((3.9,-1.25,-.45)))),e(f,164.05,165.15)),to=under(t).lerp(at(t,(-2.0,.9,4.2)),keys(f,(164.,.8),(165.,.12),(166.36,0.)))+V((0,0,1.55))+V((1.25,0,.95))*e(f,164.4,165.4),lens=keys(f,(164.,21.),(165.,22.),(166.36,21.)),f=8,focus=5,hand=.3,shake=.4),'shark'),
]

if __name__=='__main__': main(build,pose,CUTS,dict(exposure=.42,look='AgX - Medium High Contrast'),TIME)
