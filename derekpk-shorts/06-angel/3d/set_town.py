# verse 2: the old town at blue hour. Film 78.1 - 114.9 s. A T. rex hunts him through the Christmas street; at the manger everything stops
from film import *
from rex import Rex
import rex as RX,touch
LANE=-1.9; T0,T1=78.1,114.9; H2=B2/2
_g=np.arange(76.,118.,1/240); _v=np.array([keys(float(t),(76.,14.),(97.6,14.),(101.1,0.),(112.9,0.),(115.6,14.)) for t in _g]); _x=np.cumsum(_v)/240
X=lambda t:float(np.interp(t,_g,_x)); VEL=lambda t:float(np.interp(t,_g,_v)); XS=X(102.); TBALL=hb(round((96.3-.5445)/H2))
def snowroof(m,lit=1.,side=False):
    """snow on everything that points up, warm light in the windows (the bluish glass in the photos)"""
    if not m.node_tree or m.get('sn'): return
    m['sn']=1; N,L=nodes(m); p=next((n for n in N if n.type=='BSDF_PRINCIPLED'),None)
    if not p: return
    k=p.inputs['Base Color']; src=k.links[0].from_socket if k.is_linked else None; col=sidewall(N,L,src,p) if side and src else src; g=N.new('ShaderNodeNewGeometry'); z=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],z.inputs[0]); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=1.1; nt.inputs['Detail'].default_value=6; L.new(g.outputs['Position'],nt.inputs['Vector']); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; L.new(nt.outputs[0],a.inputs[0]); a.inputs[1].default_value=.7; L.new(z.outputs[2],a.inputs[2]); f=N.new('ShaderNodeMapRange'); L.new(a.outputs[0],f.inputs[0]); f.inputs[1].default_value=.72; f.inputs[2].default_value=.92; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(f.outputs[0],mx.inputs['Factor'])
    if src: L.new(col,mx.inputs[6])
    else: mx.inputs[6].default_value=k.default_value
    mx.inputs[7].default_value=(.84,.88,.95,1); L.new(mx.outputs[2],k); [L.remove(l) for l in list(p.inputs['Emission Color'].links)]
    if src and lit:
        s=N.new('ShaderNodeSeparateColor'); L.new(src,s.inputs[0]); d=N.new('ShaderNodeMath'); d.operation='SUBTRACT'; L.new(s.outputs[2],d.inputs[0]); L.new(s.outputs[0],d.inputs[1]); w=N.new('ShaderNodeMapRange'); L.new(d.outputs[0],w.inputs[0]); w.inputs[1].default_value=.025; w.inputs[2].default_value=.09; w.inputs[4].default_value=lit*2.4; bw=N.new('ShaderNodeRGBToBW'); L.new(src,bw.inputs[0]); dk=N.new('ShaderNodeMapRange'); L.new(bw.outputs[0],dk.inputs[0]); dk.inputs[1].default_value=.42; dk.inputs[2].default_value=.24; mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; L.new(w.outputs[0],mm.inputs[0]); L.new(dk.outputs[0],mm.inputs[1]); oi=N.new('ShaderNodeObjectInfo'); vm=N.new('ShaderNodeVectorMath'); vm.operation='MULTIPLY'; L.new(g.outputs['Position'],vm.inputs[0]); vm.inputs[1].default_value=(.42,.42,.33); fl=N.new('ShaderNodeVectorMath'); fl.operation='FLOOR'; L.new(vm.outputs[0],fl.inputs[0]); wn=N.new('ShaderNodeTexWhiteNoise'); L.new(fl.outputs[0],wn.inputs['Vector']); on=N.new('ShaderNodeMath'); on.operation='GREATER_THAN'; L.new(wn.outputs[0],on.inputs[0]); on.inputs[1].default_value=.38; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(mm.outputs[0],mu.inputs[0]); L.new(on.outputs[0],mu.inputs[1]); hz_=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],hz_.inputs[0]); lo_=N.new('ShaderNodeMapRange'); L.new(hz_.outputs[2],lo_.inputs[0]); lo_.inputs[1].default_value=.62; lo_.inputs[2].default_value=.80; fr_=N.new('ShaderNodeMath'); fr_.operation='ABSOLUTE'; L.new(hz_.outputs[1],fr_.inputs[0]); f2_=N.new('ShaderNodeMapRange'); L.new(fr_.outputs[0],f2_.inputs[0]); f2_.inputs[1].default_value=11.4; f2_.inputs[2].default_value=11.0; m2_=N.new('ShaderNodeMath'); m2_.operation='MULTIPLY'; L.new(mu.outputs[0],m2_.inputs[0]); L.new(lo_.outputs[0],m2_.inputs[1]); m3_=N.new('ShaderNodeMath'); m3_.operation='MULTIPLY'; L.new(m2_.outputs[0],m3_.inputs[0]); L.new(f2_.outputs[0],m3_.inputs[1]); L.new(m3_.outputs[0],p.inputs['Emission Strength']); p.inputs['Emission Color'].default_value=(1,.55,.20,1)
def sidewall(N,L,src,p):
    """the photos show only the fronts: the sides were one flat colour. Old plaster with rain streaks, here and there the bricks look through; below a grey stone base"""
    n=lambda k,**q:[(lambda o:[setattr(o,a,b) for a,b in q.items()] and o or o)(N.new('ShaderNode'+k))][0]
    def mth(op,a,b=None,c=None):
        o=n('Math',operation=op)
        for i,x in enumerate((a,b,c)):
            if x is None: continue
            if isinstance(x,(int,float)): o.inputs[i].default_value=x
            else: L.new(x,o.inputs[i])
        return o.outputs[0]
    def ramp(x,a,b): o=n('MapRange'); L.new(x,o.inputs[0]); o.inputs[1].default_value=a; o.inputs[2].default_value=b; return o.outputs[0]
    def mix(f,a,b,t='MIX'):
        o=n('Mix',data_type='RGBA',blend_type=t); [L.new(x,o.inputs[i]) if not isinstance(x,(tuple,float,int)) else setattr(o.inputs[i],'default_value',x) for i,x in ((0,f),(6,a),(7,b))]; return o.outputs[2]
    def noise_(v,s,d=5,r=.6): o=n('TexNoise'); o.inputs['Scale'].default_value=s; o.inputs['Detail'].default_value=d; o.inputs['Roughness'].default_value=r; L.new(v,o.inputs['Vector']); return o.outputs[0]
    g=n('NewGeometry'); P=n('SeparateXYZ'); L.new(g.outputs['Position'],P.inputs[0]); Q=n('SeparateXYZ'); L.new(g.outputs['True Normal'],Q.inputs[0]); oi=n('ObjectInfo')
    yz=n('CombineXYZ'); L.new(P.outputs[1],yz.inputs[0]); L.new(P.outputs[2],yz.inputs[1]); L.new(oi.outputs['Random'],yz.inputs[2]); st=n('CombineXYZ'); L.new(mth('MULTIPLY',P.outputs[1],1.5),st.inputs[0]); L.new(mth('MULTIPLY',P.outputs[2],.45),st.inputs[1]); L.new(oi.outputs['Random'],st.inputs[2])
    br=n('TexBrick'); L.new(yz.outputs[0],br.inputs['Vector']); br.inputs['Scale'].default_value=1.; br.inputs['Brick Width'].default_value=.30; br.inputs['Row Height'].default_value=.095; br.inputs['Mortar Size'].default_value=.011; br.inputs['Color1'].default_value=(.120,.046,.034,1); br.inputs['Color2'].default_value=(.200,.088,.060,1); br.inputs['Mortar'].default_value=(.21,.19,.175,1)
    tone=n('ValToRGB'); e_=tone.color_ramp.elements; e_[0].color=(.30,.235,.165,1); e_[1].color=(.235,.225,.215,1); q=e_.new(.35); q.color=(.32,.285,.225,1); q=e_.new(.65); q.color=(.225,.140,.105,1); tone.color_ramp.interpolation='CONSTANT'; L.new(oi.outputs['Random'],tone.inputs[0])
    pl=mix(ramp(noise_(st.outputs[0],1.0),.35,.75),tone.outputs[0],(.74,.72,.70,1),'MULTIPLY'); pl=mix(ramp(noise_(yz.outputs[0],.9),.30,.80),pl,(.70,.68,.66,1),'MULTIPLY'); bare=ramp(noise_(yz.outputs[0],.42,7,.68),.555,.585); wall=mix(bare,pl,br.outputs[0])
    side=mth('MULTIPLY',ramp(mth('ABSOLUTE',Q.outputs[0]),.86,.92),ramp(mth('ABSOLUTE',P.outputs[1]),10.25,10.40)); base=mth('MULTIPLY',ramp(P.outputs[2],.66,.60),ramp(mth('ABSOLUTE',Q.outputs[2]),.5,.4)); c=mix(side,src,wall); c=mix(base,c,(.115,.112,.110,1))
    bu=n('Bump'); bu.inputs['Distance'].default_value=.02; L.new(mth('MULTIPLY',side,.6),bu.inputs['Strength']); L.new(mth('ADD',mth('MULTIPLY',mth('SUBTRACT',1.,br.outputs[1]),bare),mth('MULTIPLY',mth('SUBTRACT',1.,bare),1.3)),bu.inputs['Height'])
    if p.inputs['Normal'].is_linked: L.new(p.inputs['Normal'].links[0].from_socket,bu.inputs['Normal'])
    L.new(bu.outputs[0],p.inputs['Normal']); return c
def sidewindows(H_,M=[]):
    """two rows of real windows on every side wall that can be seen (the neighbour stands further than a metre away)"""
    if not M: M+=[mat('winframe',(.52,.50,.46),.6),mat('winglass',(.012,.016,.022),.04),mat('winlit',(.9,.6,.3),.3,Emission_Color=(1,.56,.22,1),Emission_Strength=2.6),mat('winsnow',(.80,.86,.95),.85)]
    v=[];f=[];mi=[]; r=random.Random(8); n=0
    def box(a,b,m): k=len(v); v.extend([(x,y,z) for x in (a[0],b[0]) for y in (a[1],b[1]) for z in (a[2],b[2])]); f.extend([(k,k+1,k+3,k+2),(k+4,k+6,k+7,k+5),(k,k+4,k+5,k+1),(k+2,k+3,k+7,k+6),(k,k+2,k+6,k+4),(k+1,k+5,k+7,k+3)]); mi.extend([m]*6)
    bpy.context.view_layer.update(); B=[(min(q[0] for q in c),max(q[0] for q in c),o) for o,c in ((o,[o.matrix_world@V(q) for q in o.bound_box]) for o in H_)]
    for a,b,o in B:
        s_=1 if o.location.y>0 else -1; I=o.matrix_world.inverted(); I3=I.to_3x3()
        for x,d in ((a,-1),(b,1)):
            if any(o2 is not o and o2.location.y*s_>0 and ((x-1.2<b2<=x+.6) if d<0 else (x-.6<=a2<x+1.2)) for a2,b2,o2 in B): continue
            for y0 in (12.5,15.1,17.7):
                for z0 in (1.75,4.75,7.75):
                    y=s_*y0; z=z0; hs=[o.ray_cast(I@V((x+d*1.5,y+q,z+w)),I3@V((-d,0,0))) for q,w in ((-.6,-.9),(.6,-.9),(-.6,1.1),(.6,1.1))]
                    if not all(h[0] for h in hs): continue
                    X_=[(o.matrix_world@h[1]).x for h in hs]
                    if max(X_)-min(X_)>.05 or abs(X_[0]-x)>1.6 or r.random()<.18: continue
                    x_=X_[0]; n+=1; g=2 if r.random()<.45 else 1; box((x_-.03,y-.46,z-.72),(x_+.03*d+.0,y+.46,z+.72),g) if d>0 else box((x_+.03*d,y-.46,z-.72),(x_+.03,y+.46,z+.72),g)
                    for p,q in (((-.54,-.80),(-.44,.80)),((.44,-.80),(.54,.80)),((-.44,.70),(.44,.80)),((-.44,-.80),(.44,-.70)),((-.03,-.70),(.03,.70)),((-.44,.18),(.44,.23)),((-.44,-.30),(.44,-.26))): x0_,x1_=sorted((x_-.02*d,x_+(.075 if abs(p[0])>.4 and abs(q[0])>.4 and (p[0]*q[0]>0 or p[1]>.6 or q[1]<-.6) else .05)*d)); box((x0_,y+p[0],z+p[1]),(x1_,y+q[0],z+q[1]),0)
                    x0_,x1_=sorted((x_-.02*d,x_+.17*d)); box((x0_,y-.62,z-.90),(x1_,y+.62,z-.80),0); box((x0_+.01,y-.60,z-.80),(x1_-.01,y+.60,z-.74),3)
    d_=bpy.data.meshes.new('sidewin'); d_.from_pydata(v,[],f); [d_.materials.append(m) for m in M]; d_.polygons.foreach_set('material_index',np.array(mi,np.int32)); d_.update(); d_.validate(); bm_=__import__('bmesh').new(); bm_.from_mesh(d_); __import__('bmesh').ops.recalc_face_normals(bm_,faces=bm_.faces); bm_.to_mesh(d_); bm_.free(); print('side windows',n); return link(bpy.data.objects.new('sidewin',d_))
# real shop names and beer advertising on the photographed fronts: (from x, to x, from z, to z) on each house, covered with fir branches and lights
SIGNS={'house_01':[(-1.35,1.85,3.32,4.22)],'house_05':[(-3.75,3.75,2.50,2.92)],'house_06':[(-4.10,4.15,2.82,4.06)],'house_07':[(1.35,4.45,10.05,10.80),(.5,8.1,3.10,3.72)],'house_12':[(-2.3,2.3,3.38,4.0)],'house_13':[(-3.3,2.7,3.10,3.85)],'house_14':[(-3.2,-1.25,5.80,6.55),(-4.0,-.6,2.75,3.55)],'house_15':[(-1.6,1.35,2.75,4.25)]}
def signcover(R_,seed,house=None,M=[]):
    """a thick band of fir branches with warm bulbs and red balls over a sign"""
    if not M: M+=[mat('firband',(.022,.050,.020),.8),mat('firlight',(1,.75,.4),.3,Emission_Color=(1,.62,.25,1),Emission_Strength=14),mat('firball',(.42,.012,.012),.16),mat('firtip',(.42,.48,.50),.9)]
    g=np.random.default_rng(seed); v=[];f=[];mi=[]; ico=[(0,0,1),(.894,0,.447),(.276,.851,.447),(-.724,.526,.447),(-.724,-.526,.447),(.276,-.851,.447),(.724,.526,-.447),(-.276,.851,-.447),(-.894,0,-.447),(-.276,-.851,-.447),(.724,-.526,-.447),(0,0,-1)]; tri=[(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,6,2),(2,7,3),(3,8,4),(4,9,5),(5,10,1),(2,6,7),(3,7,8),(4,8,9),(5,9,10),(1,10,6),(11,7,6),(11,8,7),(11,9,8),(11,10,9),(11,6,10)]
    def ball(p,r,m): k=len(v); v.extend([(p[0]+a*r,p[1]+b*r,p[2]+c*r) for a,b,c in ico]); f.extend([tuple(k+i for i in q) for q in tri]); mi.extend([m]*20)
    if house:
        from mathutils.bvhtree import BVHTree; tr=BVHTree.FromPolygons([q.co for q in house.data.vertices],[tuple(q.vertices) for q in house.data.polygons])
    for x0,x1,z0,z1 in R_:
        n0=len(v); Y0=0.
        if house: hs=[tr.ray_cast(V((lp(x0,x1,(i+.5)/7),-8.,lp(z0,z1,(j+.5)/3))),V((0,1,0)))[0] for i in range(7) for j in range(3)]; hs=[h_.y for h_ in hs if h_]; Y0=float(np.median(hs)) if hs else 0.; print('SIGN',house.name,(x0,z0),'wall at',round(Y0,2))          # some fronts stand back behind their terrace
        k=len(v); v.extend([(x,y,z) for y in (-.06,.02) for x,z in ((x0,z0),(x1,z0),(x1,z1),(x0,z1))]); f.extend([(k,k+1,k+2,k+3),(k+4,k+7,k+6,k+5),(k,k+4,k+5,k+1),(k+3,k+2,k+6,k+7),(k,k+3,k+7,k+4),(k+1,k+5,k+6,k+2)]); mi.extend([0]*6); h=z1-z0
        for _ in range(int((x1-x0)*h*620)+int((x1-x0)*220)):
            x,z=g.uniform(x0-.05,x1+.05),g.uniform(z0-.06,z1+.06); b=.30*math.sin(pi*cl((z-z0)/h))**.6+.04; y=-g.uniform(.3,1)*b; d=V((g.normal(0,.7),-abs(g.normal(.3,.5)),g.normal(-.25,.6))).normalized(); l=g.uniform(.07,.17); s=d.cross(V((g.normal(),g.normal(),g.normal()))).normalized()*g.uniform(.006,.012); p=V((x,y,z)); q=p+d*l; k=len(v); v.extend([tuple(p-s),tuple(p+s),tuple(q+s*.4),tuple(q-s*.4)]); f.append((k,k+1,k+2,k+3)); mi.append(3 if d.z>.1 and g.random()<.34 else 0)
        n=int((x1-x0)/.24)
        for i in range(n+1): u=i/max(n,1); ball((lp(x0,x1,u),-.36-g.uniform(0,.05),(z0+z1)/2+(h*.36)*math.sin(u*(x1-x0)*2.4)+g.uniform(-.04,.04)),.030,1)
        for i in range(int((x1-x0)/.62)): ball((g.uniform(x0+.1,x1-.1),-.34,g.uniform(z0+.08,z1-.08)),g.uniform(.05,.085),2)
        v[n0:]=[(p[0],p[1]+Y0,p[2]) for p in v[n0:]]
    d=bpy.data.meshes.new('signcover'); d.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(map(int,q)) for q in f]); [d.materials.append(m) for m in M]; d.polygons.foreach_set('material_index',np.array(mi,np.int32)); d.update(); return d
def houses(x0,x1,gap=None,front=9.6,seed=2,street=None):
    with bpy.data.libraries.load(A+'lib/town.blend',link=False) as (a,b): b.objects=[n for n in a.objects]
    H={o.name.split('.')[0]:o for o in b.objects}; W={k:max(v.co.x for v in o.data.vertices)-min(v.co.x for v in o.data.vertices) for k,o in H.items()}; r=random.Random(seed); use=['house_01','house_02','house_04','house_05','house_06','house_07','house_09','house_12','house_13','house_14','house_15','house_16']
    for m in {m for o in H.values() for m in o.data.materials if m and m.name.startswith('auto_40.')}:          # one side wall was bright red: old brick is darker and browner
        N,L=nodes(m); p=bsdf(m); l=p.inputs['Base Color'].links[0].from_socket; hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Hue'].default_value=.525; hs.inputs['Saturation'].default_value=.50; hs.inputs['Value'].default_value=.62; L.new(l,hs.inputs['Color']); L.new(hs.outputs[0],p.inputs['Base Color'])
    for o in H.values(): [snowroof(m,side=True) for m in o.data.materials if m]
    CV={k:signcover(v_,i,H[k]) for i,(k,v_) in enumerate(SIGNS.items())}
    L_=[]
    for q in (1,-1):
        x=x0; last=[]
        while x<x1:
            k=r.choice([u for u in use if u not in last[-5:]]); last.append(k); w=W[k]
            if gap and q==gap[2] and x+w>gap[0] and x<gap[1]: x=gap[1]; continue
            dy=r.uniform(0,.5); cut=street and x<street[q][1] and x+w>street[q][0]          # no house in the side street
            if cut: x+=w+(.15 if r.random()<.86 else 4.6); continue
            o=link(bpy.data.objects.new('house',H[k].data)); o.location=(x+w/2,q*(front+dy),.05); o.rotation_euler=(0,0,pi if q<0 else 0); L_.append(o)
            if k in CV: s_=link(bpy.data.objects.new('signcover',CV[k])); s_.location=o.location; s_.rotation_euler=o.rotation_euler
            x+=w+(.15 if r.random()<.86 else 4.6)
    sidewindows(L_)
    if street:                                                    # each lane ends at a house, not in an empty field
        for q in (1,-1): o=link(bpy.data.objects.new('house',H['house_09'].data)); o.location=(sum(street[q])/2+q*2.5,q*38.,.05); o.rotation_euler=(0,0,pi if q<0 else 0)
    return H
def lamps(x0,x1,step=18.,gap=None,street=None):
    b=set(bpy.data.objects)
    with bpy.data.libraries.load(A+'ph/street_lamp_01/street_lamp_01.blend',link=False) as (a,c): c.objects=[n for n in a.objects]
    L=[o for o in c.objects if o and o.type=='MESH']; 
    for im in bpy.data.images:
        if im.source=='FILE' and not os.path.exists(bpy.path.abspath(im.filepath)): q=A+'ph/street_lamp_01/textures/'+os.path.basename(im.filepath.replace('\\','/')); im.filepath=q if os.path.exists(q) else im.filepath
    P_=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in L]); lo,hi=P_.min(0),P_.max(0); print('LAMP',lo.round(2),hi.round(2),[o.name for o in L]); glow=mat('lampglow',(1,.7,.4),.4,Emission_Color=(1,.60,.26,1),Emission_Strength=26); r=[]; bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,segments=16,ring_count=8); g=bpy.context.object; g.data.materials.append(glow); g.data.shade_smooth(); g.location=(0,0,-50)
    k=5.2/(hi[2]-lo[2])
    for i,x in enumerate(np.arange(x0,x1,step)):
        for q in (1,-1):
            xx=x+(step/2 if q>0 else 0)
            if gap and q==gap[2] and gap[0]<xx<gap[1] or street and street[q][0]<xx<street[q][1]: continue
            for o in L: n=link(bpy.data.objects.new('lamp',o.data)); n.matrix_world=Matrix.Translation((xx,q*6.4,.2))@Matrix.Rotation(-pi/2*q,4,'Z')@Matrix.Scale(k,4)@Matrix.Translation((-(lo[0]+hi[0])/2*0,0,-lo[2]))@o.matrix_world
            r.append((xx,q*6.4,4.7))
    return r,g
def garland(x0,x1,step=15.,h=7.6,sag=1.5,half=9.4,r=.055,gap=None,street=None):
    """strings of warm bulbs over the street, one mesh"""
    v=[];f=[];cv=[];cf=[]; ico=[(0,0,1),(.894,0,.447),(.276,.851,.447),(-.724,.526,.447),(-.724,-.526,.447),(.276,-.851,.447),(.724,.526,-.447),(-.276,.851,-.447),(-.894,0,-.447),(-.276,-.851,-.447),(.724,-.526,-.447),(0,0,-1)]; tri=[(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,6,2),(2,7,3),(3,8,4),(4,9,5),(5,10,1),(2,6,7),(3,7,8),(4,8,9),(5,9,10),(1,10,6),(11,7,6),(11,8,7),(11,9,8),(11,10,9),(11,6,10)]
    for x in np.arange(x0,x1,step):
        if gap and gap[0]<x<gap[1] or street and street[1][0]<x<street[-1][1]: continue                      # nothing to hang it on at the square and in the side street
        for zz in (0,): 
            pr=None
            for y in np.arange(-half,half+.01,.42):
                z=h-sag*(1-(y/half)**2); n=len(v); v+=[(x+a*r,y+b*r,z-.10+c*r) for a,b,c in ico]; f+=[tuple(n+i for i in t) for t in tri]; m=len(cv); cv+=[(x-.012,y,z),(x+.012,y,z),(x,y,z+.02)]
                if pr is not None: cf+=[(pr,pr+1,m+1,m),(pr+1,pr+2,m+2,m+1),(pr+2,pr,m,m+2)]
                pr=m
        for s_ in (1,-1):                                        # both ends hang on a thin iron pole
            k=len(cv); Y=s_*(half-.03); w_=.045; cv+=[(x+a*w_,Y+b*w_,z) for z in (0.,h+.16) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; cf+=[(k+i,k+(i+1)%4,k+4+(i+1)%4,k+4+i) for i in range(4)]+[(k+4,k+5,k+6,k+7)]
    mesh('bulbs',v,f,mat('bulb',(1,.75,.4),.3,Emission_Color=(1,.62,.25,1),Emission_Strength=14)); mesh('wire',cv,cf,mat('wire',(.02,.02,.02),.8))
def star(size,m,n=4,thin=.30):
    v=[(0,0,.09*size),(0,0,-.09*size)]; 
    for i in range(2*n): a=i*pi/n+pi/2; q=size*(1 if i%2==0 else thin)*(1. if i%4==0 or n!=4 else (.62 if i%2==0 else 1)); v.append((q*math.cos(a),q*math.sin(a),0))
    f=[]
    for i in range(2*n): a,b=2+i,2+(i+1)%(2*n); f+=[(0,a,b),(1,b,a)]
    o=mesh('star',v,f,m); return o
def ornament(r):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=96,ring_count=48); o=bpy.context.object; o.data.shade_smooth(); m=mat('ball',(.62,.012,.02),.08,1.); N,L=nodes(m); tc=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],s.inputs[0]); w=N.new('ShaderNodeMath'); w.operation='MULTIPLY'; L.new(s.outputs[2],w.inputs[0]); w.inputs[1].default_value=5.2/r; c=N.new('ShaderNodeMath'); c.operation='COSINE'; L.new(w.outputs[0],c.inputs[0]); f=N.new('ShaderNodeMapRange'); L.new(c.outputs[0],f.inputs[0]); f.inputs[1].default_value=.70; f.inputs[2].default_value=.76; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(f.outputs[0],mx.inputs['Factor']); mx.inputs[6].default_value=(.62,.012,.02,1); mx.inputs[7].default_value=(1.,.66,.22,1); L.new(mx.outputs[2],bsdf(m).inputs['Base Color']); o.data.materials.append(m); cyl('cap',r*.14,r*.16,(0,0,r*1.04),mat('gold',(1,.66,.25),.2,1.),parent=o,n=32); return o
def grain(m):
    """old weathered boards: long dark and light fibres, a few knots, rough to the touch"""
    N,L=nodes(m); p=bsdf(m); g=N.new('ShaderNodeAttribute'); g.attribute_name='board'; mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.1,30.,30.); L.new(g.outputs['Vector'],mp.inputs['Vector']); a=N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=1.6; a.inputs['Detail'].default_value=7; a.inputs['Roughness'].default_value=.62; a.inputs['Distortion'].default_value=.5; L.new(mp.outputs[0],a.inputs['Vector']); b=N.new('ShaderNodeTexNoise'); b.inputs['Scale'].default_value=1.3; b.inputs['Detail'].default_value=3; L.new(g.outputs['Vector'],b.inputs['Vector'])
    k=N.new('ShaderNodeValToRGB'); e_=k.color_ramp.elements; e_[0].position=.30; e_[0].color=(.022,.011,.006,1); e_[1].position=.72; e_[1].color=(.190,.118,.068,1); q=e_.new(.50); q.color=(.066,.036,.019,1); L.new(a.outputs[0],k.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=.55; L.new(k.outputs[0],mx.inputs[6]); L.new(b.outputs[0],mx.inputs[7]); hv=N.new('ShaderNodeMix'); hv.data_type='RGBA'; hv.blend_type='MULTIPLY'; hv.inputs['Factor'].default_value=1; hv.inputs[7].default_value=(1.35,1.35,1.35,1); L.new(mx.outputs[2],hv.inputs[6]); L.new(hv.outputs[2],p.inputs['Base Color'])
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.012; L.new(a.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],p.inputs['Normal'])
def crisp(im):
    """the denoiser wipes out faint carved lines: make them stronger in the picture itself (local contrast)"""
    if im.get('crisp'): return
    import numpy as np; from catpaint import blur
    im['crisp']=1; w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(h,w,4); L=a[:,:,:3].mean(2)+.02; b1,b2=blur(L,4),blur(L,16); g=np.clip((L/b1)**1.0*(b1/b2)**.7,.35,1.6); a[:,:,:3]=np.clip(a[:,:,:3]*g[...,None],0,1); im.pixels.foreach_set(a.ravel()); im.update(); im.pack()
def manger(nv,c):
    """the holy family: no blue paint stain on the donkey, a warm skin of light, and loose straw over the hard edge of the model"""
    bpy.context.view_layer.update(); top={}
    for o in parts(nv):
        for sl in o.material_slots:
            m=sl.material; N,L=nodes(m); p=bsdf(m); k=p.inputs['Base Color']
            if not k.is_linked or m.get('clean'): continue
            m['clean']=1; src=k.links[0].from_socket; [crisp(n.image) for n in N if n.type=='TEX_IMAGE' and n.image]; sp=N.new('ShaderNodeSeparateColor'); L.new(src,sp.inputs[0]); d=N.new('ShaderNodeMath'); d.operation='SUBTRACT'; L.new(sp.outputs[2],d.inputs[0]); L.new(sp.outputs[0],d.inputs[1]); u=N.new('ShaderNodeMath'); u.operation='MULTIPLY'; u.inputs[1].default_value=14.; u.use_clamp=True; L.new(d.outputs[0],u.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(u.outputs[0],mx.inputs['Factor']); L.new(src,mx.inputs[6]); mx.inputs[7].default_value=(.050,.040,.030,1); gm=N.new('ShaderNodeGamma'); gm.inputs[1].default_value=1.0; bw=N.new('ShaderNodeRGBToBW'); L.new(src,bw.inputs[0]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=.05; L.new(bw.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],p.inputs['Normal']); L.new(mx.outputs[2],gm.inputs[0]); dm=N.new('ShaderNodeVectorMath'); dm.operation='SCALE'; dm.inputs['Scale'].default_value=.55; L.new(gm.outputs[0],dm.inputs[0]); L.new(dm.outputs[0],k); L.new(gm.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.60; p.inputs['Roughness'].default_value=.85; p.inputs['Specular IOR Level'].default_value=.06; p.inputs['Sheen Weight'].default_value=0; p.inputs['Coat Weight'].default_value=0
        for v in o.data.vertices:
            q=o.matrix_world@v.co; key=(round(q.x*8),round(q.y*8)); top[key]=max(top.get(key,-9),q.z)
    r=random.Random(5); lo=min(top.values()); K=[k for k,z in top.items() if z<lo+.55]; X0=[k[0]/8 for k in top]; Y0=[k[1]/8 for k in top]; x0,x1,y0,y1=min(X0),max(X0),min(Y0),max(Y0); vs=[[],[],[]]; fs=[[],[],[]]
    for i in range(5200):
        if i%3: k=r.choice(K); x,y,z=k[0]/8+r.uniform(-.07,.07),k[1]/8+r.uniform(-.07,.07),top[k]+r.uniform(-.01,.035)
        else:                                                             # over the rim and onto the boards
            a=r.uniform(0,2*math.pi); g=r.uniform(.86,1.10); x=(x0+x1)/2+(x1-x0)/2*g*math.copysign(abs(math.cos(a))**.6,math.cos(a)); y=(y0+y1)/2+(y1-y0)/2*g*math.copysign(abs(math.sin(a))**.6,math.sin(a)); z=top.get((round(x*8),round(y*8)),lo)+r.uniform(.005,.05)
            z=min(z,lo+.6)
        L_=r.uniform(.10,.30); h=r.uniform(0,2*math.pi); d=V((math.cos(h),math.sin(h),r.uniform(-.18,.30))).normalized()*L_/2; w=V((-math.sin(h),math.cos(h),0))*r.uniform(.0022,.0042); n=V((0,0,.0035)); j=i%3; b=len(vs[j]); m_=V((x,y,z)); bend=V((0,0,r.uniform(-.02,.03)))
        for e_,q in ((-1,V()),(0,bend),(1,V())): vs[j]+=[tuple(m_+d*e_+q-w),tuple(m_+d*e_+q+n),tuple(m_+d*e_+q+w)]
        fs[j]+=[(b+z_,b+z_+1,b+z_+4,b+z_+3) for z_ in (0,1,3,4)]
    for j,cl_ in enumerate(((.52,.34,.11),(.62,.44,.18),(.36,.22,.07))): mesh(f'straw{j}',vs[j],fs[j],mat(f'straw{j}',cl_,.55))
def child(c):
    """the face of the child was a brown smear in the scanned figures. A new one: a sleeping newborn, wrapped in white cloth"""
    H_=V((c[0]+.017,c[1]+.462,1.068)); f_=V((-.10,-.80,.60)).normalized(); x_=V((1,.0,.0)); x_=(x_-f_*x_.dot(f_)).normalized(); u_=f_.cross(x_).normalized(); u_=u_ if u_.y>0 else -u_; M_=Matrix((x_,u_,f_)).transposed()
    G=lambda a,b,s,t_=None:math.exp(-(a/s)**2-(b/(t_ or s))**2)
    def make(name,nu,nv_,rad_,col):
        v=[];C=[];fs=[]
        for j in range(nv_+1):
            for i in range(nu):
                th=pi*j/nv_; ph=2*pi*i/nu; d=V((math.sin(th)*math.cos(ph),math.cos(th),math.sin(th)*math.sin(ph))); p,k=rad_(d),col(d); v.append(tuple(H_+M_@p)); C.append(k)
        for j in range(nv_):
            for i in range(nu): fs.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
        o=mesh(name,v,fs,None,smooth=True); a=o.data.color_attributes.new('kol','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.array([(*k,1) for k in C],np.float32).ravel()); return o
    def face_(d):
        x,y,z=d; r=.074
        if z>0: r*=1+.075*(G(abs(x)-.50,y+.30,.27))+.035*G(x,y-.55,.55,.35)+.135*G(x,y+.13,.085,.075)+.05*G(x,y-.02,.07,.13)-.045*G(abs(x)-.34,y-.06,.17,.10)+.040*G(abs(x)-.34,y-.03,.13,.075)+.050*G(x,y+.42,.17,.055)-.03*G(x,y+.42,.16,.016)+.055*G(x,y+.66,.18,.12)
        return V((d.x*r*1.02,d.y*r*1.13,d.z*r*.98))
    def skin_(d):
        x,y,z=d; b=np.array((.66,.375,.265))
        if z>0:
            b=b*(1-.0)+np.array((.10,-.055,-.05))*G(abs(x)-.52,y+.26,.24); lip=G(x,y+.42,.17,.055); b=b*(1-lip*.75)+np.array((.52,.150,.125))*lip*.75; b*=1-.75*G(x,y+.42,.15,.024)
            ex=(abs(x)-.34)/.145; ey=y-(.005-.055*(1-ex*ex)); b*=1-.90*(abs(ex)<1.05)*math.exp(-(ey/.034)**2); by=y-(.215+.035*(1-((abs(x)-.35)/.19)**2)); b*=1-.45*(abs(abs(x)-.35)<.19)*math.exp(-(by/.036)**2); b*=1-.45*G(abs(x)-.055,y+.205,.036,.026)
        return tuple(np.clip(b*.235,0,1))
    k=make('childface',160,120,face_,skin_); m=mat('childskin',(.66,.38,.27),.50); N,L=nodes(m); a=N.new('ShaderNodeAttribute'); a.attribute_name='kol'; L.new(a.outputs[0],bsdf(m).inputs['Base Color']); bsdf(m).inputs['Subsurface Weight'].default_value=.18; bsdf(m).inputs['Subsurface Scale'].default_value=.006; k.data.materials.append(m)
    def hood(d):
        x,y,z=d; o_=((x/.80)**2+((y+.02)/.88)**2)**.5; r=.089*(1+.030*math.sin(9*math.atan2(y,x)+3*z)*(1-max(0,z)*.5)+.020*noise.noise(V((x*4,y*4,z*4)))); r+=.010*math.exp(-((o_-.98)/.10)**2)*(z>0); r=lp(r,.058,sm((.90-o_)/.13)) if z>0 else r; return V((d.x*r*1.03,d.y*r*1.14,d.z*r*.94))
    h=make('childhood',160,120,hood,lambda d:(.80,.76,.68)); h.data.materials.append(mat('swaddle',(.115,.102,.082),.88))
    bpy.context.view_layer.update(); r=random.Random(9); v=[];f=[]; E={}          # straw hangs over the front edge, so that nobody sees the pale rim of the scan
    for o in parts(O['nat']):
        for q in o.data.vertices:
            w=o.matrix_world@q.co; k=round(w.x*10)
            if w.z<.86 and (k not in E or w.y<E[k][0]): E[k]=(w.y,w.z)
    for i in range(2600):
        k=r.choice(list(E)); y,z=E[k]; x=k/10+r.uniform(-.06,.06); a=r.gauss(0,.55); d=V((math.sin(a),-math.cos(a)*r.uniform(.25,.9),-r.uniform(.05,1.1))).normalized(); l=r.uniform(.08,.24); p=V((x,y+r.uniform(-.015,.07),z+r.uniform(-.01,.045))); w=V((math.cos(a),math.sin(a),0))*r.uniform(.0024,.0044); m_=p+d*l*.5+V((0,0,.012)); b=len(v); v+=[tuple(p-w),tuple(p+w),tuple(m_-w),tuple(m_+w),tuple(p+d*l-w*.6),tuple(p+d*l+w*.6)]; f+=[(b,b+1,b+3,b+2),(b+2,b+3,b+5,b+4)]
    mesh('fringe',v,f,mat('fringe',(.44,.29,.10),.6))
    r=random.Random(3); v=[];f=[]                                   # a heap of straw at the legs of the donkey, where the scan has grey webs
    B_=(c[0]-.44,c[1]+1.22,.95)
    for i in range(4200): a=r.uniform(0,6.283); q=r.random()**.5; x,y=B_[0]+q*.62*math.cos(a),B_[1]+q*.34*math.sin(a); z=.80+.52*(1-q*q)**.6-r.uniform(0,.05); L_=r.uniform(.10,.26); h_=r.uniform(0,6.283); d=V((math.cos(h_),math.sin(h_),r.uniform(-.5,.25)-.3*q)).normalized()*L_/2; w=V((-math.sin(h_),math.cos(h_),0))*r.uniform(.0022,.0040); m_=V((x,y,z)); b=len(v); v+=[tuple(m_-d-w),tuple(m_-d+w),tuple(m_+d+w),tuple(m_+d-w)]; f.append((b,b+1,b+2,b+3))
    mesh('heap',v,f,mat('heapstraw',(.50,.33,.12),.6)); bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=32,ring_count=16); o=bpy.context.object; o.location=(B_[0],B_[1],.78); o.scale=(.60,.33,.47); o.data.shade_smooth(); o.data.materials.append(mat('heapin',(.095,.055,.018),.95))
def build():
    global car,man,O,rx_,LP,ang
    reset('belfast_sunset_puresky',.5,0,((.55,-.35,.55),1.25,(.52,.66,1.),5.)); dusk(low=(.62,.40,.36),mid=(.16,.25,.50),top=(.020,.045,.15),strength=.80,gdir=(1,.05,.02)); O={}; GLASS[0]=(.24,.28,.27); car=Car(); man=Driver(); ang=Angel(.6) if REP[0] else None; rx_=Rex(4.2); x0,x1=-70,X(115)+210; gap=(XS-13,XS+17,1); field(x0-200,x1+300,half=160,amp=.2); mountains(x0-900,x1+1500,haze=(.16,.22,.38),hz=.5,h=300); street={1:(X(TBALL)-1.5,X(TBALL)+5.3),-1:(X(TBALL)+4.,X(TBALL)+14.)}; O['H']=houses(x0,x1,gap,street=street); O['lamps'],O['lg']=lamps(x0,x1,gap=gap,street=street); garland(x0+6,x1,gap=(XS-13,XS+17),street=street); flakes(-40,x1,n=16000,h=13,w=9,r=.0075); car.headlights()
    SOFTZ[0]=.40; P=puffmat((.62,.70,.88),.42); O['P']=P
    L_=O['lamps']; v=[]
    # one glowing globe in every lamp (one mesh) + four real lights that follow the car from lamp to lamp
    for p in L_: n=link(bpy.data.objects.new('globe',O['lg'].data)); n.location=p
    LP=[]; [setattr(l,'energy',l.energy*.42) for l in car.L]
    l=bpy.data.lights.new('rexl','AREA'); l.size=5; l.energy=1500; l.color=(1,.74,.46); O['rl']=link(bpy.data.objects.new('rexl',l)); l=bpy.data.lights.new('rexr','AREA'); l.size=4; l.energy=1300; l.color=(.45,.62,1); O['rr']=link(bpy.data.objects.new('rexr',l)); O['rl'].visible_camera=O['rr'].visible_camera=False; O['rl'].visible_glossy=O['rr'].visible_glossy=False
    for i in range(5): l=bpy.data.lights.new('lamp','POINT'); l.color=(1,.60,.28); l.shadow_soft_size=.25; o=link(bpy.data.objects.new('lamp',l)); LP.append((o,l))
    # Christmas trees with lights along the pavement
    b=set(bpy.data.objects); t=load('037e1ac7',size=4.6); bulbs=mat('tb',(1,.7,.3),.3,Emission_Color=(1,.58,.2,1),Emission_Strength=16); r=random.Random(5); cone=[]; ico=[]; 
    v=[];f=[]; bpy.context.view_layer.update(); from mathutils.bvhtree import BVHTree; bv_=[]; bf_=[]
    for o in parts(t): k=len(bv_); bv_+=[t.matrix_world.inverted()@o.matrix_world@q.co for q in o.data.vertices]; bf_+=[tuple(k+i for i in q.vertices) for q in o.data.polygons]
    BT=BVHTree.FromPolygons(bv_,bf_); TV,TF=ROUND
    for i in range(400):
        if len(v)>=170*len(TV): break
        z=.45+3.95*(1-r.random()**.55); a=r.random()*6.28; d=V((math.cos(a),math.sin(a),0)); h=BT.ray_cast(d*4+V((0,0,z)),(V((0,0,0))-d).normalized(),3.95)
        if not h[0]: continue
        c=h[0]+d*.012+V((0,0,-.012)); q=.034; n=len(v); v+=[tuple(c+V(p_)*q) for p_ in TV]; f+=[tuple(n+i_ for i_ in q_) for q_ in TF]
    bb=mesh('tb',v,f,bulbs,smooth=True); bb.parent=t; st=star(.34,mat('ts',(1,.7,.3),.3,Emission_Color=(1,.62,.25,1),Emission_Strength=9),5,.45); st.parent=t; st.location=(0,0,4.75); st.rotation_euler=(pi/2,0,pi/2); T=[t]
    for i,x in enumerate(np.arange(x0+9,x1,18.)):
        for q in (1,-1):
            if q>0 and gap[0]<x<gap[1] or street[q][0]-1.2<x+(0 if q>0 else 9)<street[q][1]+1.2: r.random(); r.random(); continue
            n=copy(t,'xt'); n.location=(x+(0 if q>0 else 9),q*7.6,.18); n.rotation_euler=(0,0,r.random()*6.28); n.scale=(r.uniform(.7,1.05),)*3
    t.location=(XS+13.5,11.5,.2); t.scale=(1.5,)*3; n=copy(t,'xt'); n.location=(XS-9.5,13,.2); n.scale=(1.25,)*3
    # snowy spruces in front of the bare side wall at the end of the lane (it looked like a painted board)
    f0=load('037e1ac7',size=9.5); f0.location=(XS-22.2,37.,.15)
    for x_,y_,k_,a_ in ((-20.4,41.2,1.12,1.3),(-22.6,45.,1.05,2.9),(-19.6,49.,1.2,4.4),(-22.,53.4,1.0,.6),(-17.2,44.6,.72,5.2),(-15.6,51.5,.8,2.2)): n=copy(f0,'sq'); n.location=(XS+x_,y_,.15); n.rotation_euler=(0,0,a_); n.scale=(k_,)*3
    # the square with the manger
    c=(XS+2.0,13.2); wd=mat('oldwood',(.055,.032,.018),.9); grain(wd); s=load('821a9ed1',size=8.2,turn=0)
    for o in parts(s):
        for sl in o.material_slots: k=sl.material.name.lower(); sl.material=wd
    import bmesh
    bpy.context.view_layer.update(); P0=[(o.matrix_world@v.co) for o in parts(s) for v in o.data.vertices]; mx=(min(p.x for p in P0)+max(p.x for p in P0))/2; fy=min(p.y for p in P0); by=max(p.y for p in P0); n=0
    for o in parts(s):
        b=bmesh.new(); b.from_mesh(o.data); gr=b.verts.layers.float_vector.new('board'); kn=0; b.verts.ensure_lookup_table(); seen=set(); dead=[]
        for v0 in b.verts:
            if v0 in seen: continue
            st_=[v0]; isl=[]; seen.add(v0)
            while st_:
                q=st_.pop(); isl.append(q)
                for e_ in q.link_edges:
                    w_=e_.other_vert(q)
                    if w_ not in seen: seen.add(w_); st_.append(w_)
            W=[o.matrix_world@q.co for q in isl]; a=[min(p[i] for p in W) for i in range(3)]; z=[max(p[i] for p in W) for i in range(3)]
            kn+=1; ax=max(range(3),key=lambda i:z[i]-a[i]); od=[ax]+[i for i in range(3) if i!=ax]
            for q,w_ in zip(isl,W): q[gr]=(w_[od[0]]+kn*7.31,w_[od[1]]+kn*3.17,w_[od[2]])
            if z[0]-a[0]<.6 and z[2]-a[2]>1.2 and abs((a[0]+z[0])/2-mx)<.7: dead+=isl; n+=1
        bmesh.ops.delete(b,geom=dead,context='VERTS'); b.to_mesh(o.data); b.free()
    print('posts gone',n); snowroof(wd,0); s.location=(c[0],c[1]+.8,.15); s.rotation_euler=(0,0,0)
    nv=load('72094b10',size=4.7); nv.location=(c[0],c[1]+.55,.48); nv.rotation_euler=(-.05,0,0); O['nat']=nv; manger(nv,c); child(c)
    l=bpy.data.lights.new('mang','AREA'); l.size=2.4; l.energy=230; l.color=(1,.66,.32); o=link(bpy.data.objects.new('mang',l)); o.location=(c[0],c[1]-.55,3.12); o.rotation_euler=(V((0,.55,-1))).to_track_quat('-Z','Y').to_euler(); O['ml']=l; o.visible_camera=False
    l=bpy.data.lights.new('manf','POINT'); l.energy=170; l.color=(1,.60,.26); l.shadow_soft_size=.3; o=link(bpy.data.objects.new('manf',l)); o.location=(c[0],c[1]-.4,1.1); o.visible_camera=False; O['mf']=o
    l=bpy.data.lights.new('baby','SPOT'); l.energy=420; l.color=(1,.84,.58); l.spot_size=rad(26); l.spot_blend=.8; o=link(bpy.data.objects.new('baby',l)); o.location=(c[0]+.05,c[1]-.3,3.1); o.rotation_euler=(V((0,.35,-2.2))).to_track_quat('-Z','Y').to_euler()
    st=star(2.0,mat('bigstar',(1,.9,.7),.3,Emission_Color=(1,.86,.60,1),Emission_Strength=30),4,.13); st.scale=(.4,)*3; import set_church as SCH; b4=set(bpy.data.objects); SCH.star((c[0],c[1]+1.7,11.2),(XS+6,LANE-2.2,1.2),4.6); O['sglow']=next(iter(set(bpy.data.objects)-b4)); st.location=(c[0],c[1]+1.5,11.2); st.rotation_euler=(pi/2,0,0); O['star']=st; l=bpy.data.lights.new('starl','SPOT'); l.energy=5200; l.color=(1,.88,.66); l.spot_size=rad(52); l.spot_blend=.9; l.shadow_soft_size=.5; o=link(bpy.data.objects.new('starl',l)); o.location=(c[0],c[1]+.2,10.8); o.rotation_euler=(V((0,-.10,-1))).to_track_quat('-Z','Y').to_euler(); O['c']=c
    tw=link(bpy.data.objects.new('tower',O['H']['house_08'].data)); tw.location=(XS-3,27,0)
    # the giant Christmas ball and the gingerbread man
    O['ball']=ornament(2.3); O['ballc']=Cloud(18,P,seed=9); O['ging']=[Cookie(5.2,0),Cookie(4.6,1)]
    # giant icicles: they fall from the garlands on every half beat, always just where he is not
    ice=mat('ice',(.80,.91,.97),.06,Transmission_Weight=.86,IOR=1.31,Emission_Color=(.45,.70,1.,1),Emission_Strength=.07); capm=mat('icecap',(.84,.89,.96),.85); r=random.Random(77); O['ice']=[]
    for i in range(3):
        v=[];f=[]; M=22; K=12; L_=(3.4,2.7,3.0)[i]
        for a in range(M+1):
            u=a/M; R_=.34*(u**.72)*(1+.13*math.sin(u*31+i)+.06*math.sin(u*67+2*i))*(1-max(0,(u-.90)/.10)**2*.93)+.004
            for k in range(K): h=k/K*2*pi; j=1+.16*noise.noise(V((math.cos(h)*1.4+i*5,math.sin(h)*1.4,u*4))); v.append((R_*j*math.cos(h)+.05*math.sin(u*5+i),R_*j*math.sin(h),u*L_+max(0,(u-.86)/.14)*.30*noise.noise(V((math.cos(h)*2.1+i*3,math.sin(h)*2.1,4.)))))
        for a in range(M):
            for k in range(K): f.append((a*K+k,a*K+(k+1)%K,(a+1)*K+(k+1)%K,(a+1)*K+k))
        f.append(tuple(M*K+k for k in range(K))); q=mesh('icicle',v,f,ice,smooth=True); q.data.materials.append(capm); [setattr(z_,'material_index',1) for z_ in q.data.polygons if min(v[k_][2] for k_ in z_.vertices)>L_*(.945+.02*math.sin(z_.index*2.3))]; O['ice'].append(q)
    shard=[ice,mat('milkice',(.66,.84,.96),.16,Transmission_Weight=.55,IOR=1.31)]; O['icd']=[]; O['icp']=[icepieces(q,i) for i,q in enumerate(O['ice'])]; [setattr(q,'hide_render',True) for q in O['ice']]
    for n in range(ICE0,ICE1):
        i=n-ICE0; T=hb(n); o=link(bpy.data.objects.new('icicle',O['ice'][i%3].data)); dx,y=((-4.4,-1.5),(4.6,1.0),(-4.7,-3.0),(2.0,-4.0),(-4.2,-2.1),(5.2,.6))[i%6]; O['icd'].append((o,T,X(T)+dx,y,Chunks(22,shard,(.06,.24) if T<82.4 else (.03,.085),seed=200+n,long=2.2 if T<82.4 else 1.5),Cloud(7,P,seed=300+n),i,[link(bpy.data.objects.new('icepiece',m_)) for m_,_,_ in O['icp'][i%3]]))
    # one white feather sails down beside the child (whose is it?), and a lantern that swings in the wind
    from feather import feather
    O['fe']=feather(.56,name='mangerfeather'); fr=mat('iron',(.03,.028,.025),.5,.8); gl_=mat('lglow',(1,.75,.4),.4,Emission_Color=(1,.62,.24,1),Emission_Strength=14); h=empty('lantern'); O['lan']=h
    for o in (cyl('l1',.10,.025,(0,0,-1.53),fr,n=20),cyl('l2',.115,.02,(0,0,-1.265),fr,n=20),cyl('l3',.11,.09,(0,0,-1.21),fr,n=20,r2=.03),cyl('l4',.055,.20,(0,0,-1.40),gl_,n=20),cyl('l5',.008,1.20,(0,0,-.58),fr,n=8),*[cyl('lp',.007,.26,(.092*math.cos(a),.092*math.sin(a),-1.40),fr,n=6) for a in (.4,1.97,3.54,5.11)]): o.parent=h
    sn=mat('sn',(.80,.86,.95),.85); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1.); b=bpy.context.object
    for v_ in b.data.vertices: q=v_.co.copy(); v_.co=V((q.x*3.9*(1+.10*noise.noise(V((q.y*2,1,7)))),q.y*(.80+.30*noise.noise(V((q.x*4,3,1)))),max(0,q.z)*(.20+.10*noise.noise(V((q.x*5,q.y*1.5,2)))+.035*noise.noise(V((q.x*16,q.y*5,3))))-.05))
    b.data.shade_smooth(); b.data.materials.append(snow_mat()); b.location=(c[0],fy+c[1]+.52,.17)
    Pf=puffmat((.84,.88,.96),.50); O['foot']=[Cloud(26,Pf,seed=12+j) for j in (0,1)]; O['slam']=[Chunks(22,[mat('ic',(.80,.85,.93),.75)],(.018,.065),seed=3+j) for j in (0,1)]
ICE0,ICE1=172,186                          # half beats 78.4 - 84.3 s
def icepieces(o,i):
    """the icicle cut into five pieces with slanted breaks. (mesh around its own middle, height of the middle, length)"""
    import bmesh; L_=max(v.co.z for v in o.data.vertices); r=random.Random(40+i); C=[-1.]+[L_*u for u in (.13,.31,.52,.76)]+[L_+1]; N=[V((r.uniform(-.5,.5),r.uniform(-.5,.5),1)).normalized() for _ in C]; R=[]
    for a in range(5):
        b=bmesh.new(); b.from_mesh(o.data)
        for z,n,q in ((C[a],N[a],-1),(C[a+1],N[a+1],1)):
            g=bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,z),plane_no=n*q,clear_outer=True); ed=[e_ for e_ in g['geom_cut'] if isinstance(e_,bmesh.types.BMEdge)]
            if ed: f=bmesh.ops.contextual_create(b,geom=ed); [setattr(f_,'smooth',False) for f_ in f['faces']]
        z=[v.co.z for v in b.verts]; m=(min(z)+max(z))/2; bmesh.ops.translate(b,verts=b.verts,vec=(0,0,-m)); me=bpy.data.meshes.new('icepiece'); b.to_mesh(me); b.free(); [me.materials.append(s_.material) for s_ in o.material_slots]; R.append((me,m,max(z)-min(z)))
    return R
def icicles(t,cam,away=0):
    """away: second of the cut. What broke before it lies further out on the road, not in front of the lens"""
    for o,T,x,y,ch,cd,i,pc in O['icd']:
        q=t-T; on=-1.75<q<=0; VI=17.; z=(-q*VI-1.*q*q) if q<0 else 0
        for j,(p_,(_,zc,ln)) in enumerate(zip(pc,O['icp'][i%3])):          # the lower pieces hit first, the upper ones come down after them; each one jumps up, tips over and lies still
            s_=random.Random(i*31+j); a=s_.uniform(0,6.283); ax=V((-math.sin(a),math.cos(a),0)); vq=12.5; h0=(zc-ln/2)*1.55; tj=h0/vq; zz=zc*1.55-vq*q; X0=V((x,y,0)); tip=0.; k=0.
            if q>tj: qq=q-tj; up=s_.uniform(1.6,3.2); fl=.16*1.55; hq=ln/2*1.55; T2=2*up/9.81+.22; tip=min(1.,qq/T2); tip=tip*(2-tip)*1.45; zz=max(fl+(hq-fl)*abs(math.cos(tip)),hq+up*qq-4.9*qq*qq); k=(1-math.exp(-qq*2.6))/2.6*s_.uniform(1.6,4.2)
            show(p_,0<q<3.2); c_=X0+V((math.cos(a)*k+3.6*(1-math.exp(-max(0,q-tj)*2.6))/2.6,math.sin(a)*k*.7,zz)) if -.1<q<3.3 else V((0,0,-30)); c_.y=cam[1]+math.hypot(max(0.,c_.y-cam[1]),2.7) if away and T<away and c_.z>-20 else c_.y; near=(c_-V(cam)).length<1.3; place(p_,c_,Matrix.Rotation(tip,3,ax)@rz(i*1.3+k*.4)@rx(.05*math.sin(i*2.1)),1.55 if not near else .0001)
        show(o,on); place(o,(x,y,z) if -1.9<q<.1 else (0,0,-30),rz(i*1.3)@rx(.05*math.sin(i*2.1+q*3))@ry(.05*math.cos(i*1.7+q*2)),1.55)
        ch.set(q if q<2.5 else -1,(x,y,.4),v=5.5,up=5.5,drift=(5,0,0)); [setattr(p_,'scale',(.0001,)*3) or p_.keyframe_insert('scale',frame=F[0]) for p_ in ch.o if q>=0 and (p_.location-V(cam)).length<1.6]; cd.set(q if q<2 else -1,cam,spray((x,y,0),v=3.2,up=1.5,size=(.25,1.0),life=.9,drift=(4,0,0)))
GAP=lambda t:keys(t,(80.5,60.),(83.2,24.),(83.6,21.),(85.0,12.),(86.0,10.4),(87.6,13.6),(89.6,10.2),(90.4,7.75),(90.9,8.8),(91.32,7.7),(92.0,8.9),(92.68,7.65),(93.3,8.8),(93.98,7.6),(95.2,11.5),(97.8,15.),(101.5,12.6),(112.6,12.6),(114.9,13.5))
SNAP=[hb(round((q-.5445)/H2)) for q in (90.45,91.35,92.7,94.0)]
def rexpose(t,cam,c):
    v=VEL(t); gk=c.k.get('gap'); gp=keys(t,*gk) if gk else GAP(t); peek=c.k.get('peek',0); x=X(t)-gp; y=LANE+keys(t,(86,.9),(89.5,-.2),(97.,.8),(101.,2.6))+.35*math.sin(t*1.3); y=lp(y,LANE-2.95,peek); y+=keys(t,*c.k['side']) if c.k.get('side') else 0.; on=80.4<t<116 and not c.k.get('norex'); w=sm(v/9.); ph=(t-.5445)/B2*32+3.5; bow=(.30*e(t,103.6,107.)+.38*e(t,110.75,112.1))*(1-e(t,113.2,114.4)); sn=sum(math.exp(-((t-q+.10)/.17)**2) for q in SNAP); cls=sum(math.exp(-((t-q-.05)/.07)**2) for q in SNAP); rr=e(t,87.1,87.7)*(1-e(t,89.1,89.7))+e(t,114.0,114.6); low=lp(e(t,89.6,90.3)*(1-e(t,94.6,95.4)),0.,peek)
    jaw=.10+.07*math.sin(t*5)+.75*rr+.85*cl(sn)*(1-.0)-.95*cl(cls)*cl(sn)-.12*bow; jaw=max(-.02,jaw); jaw=lp(jaw,.10+.16*max(0,math.sin(t*2.4)),peek)
    if c.k.get('rep'): jaw=.86+.07*math.sin(t*31)+.05*nz(t,33,9); low=.55; y=LANE+.05; x+=.35
    nod={'Spine1':.10*low+.14*bow,'Spine2':.16*low+.16*bow-.10*rr,'Neck':.26*low+.22*bow-.26*rr,'Neck1':.10*low+.12*bow-.10*rr,'Neck2':-.10*low+.12*bow,'Head':-.40*low+.34*bow+.10*rr+.05*nz(t,31,1.2)}; ah=.15 if c.k.get('ahead') else 1.; yaw={'Neck':.10*nz(t,32,.7)+.30*ah*e(t,100.5,103)*(1-e(t,113.,114.))*1.,'Head':.10*nz(t,33,.9)+.18*ah*e(t,100.5,103)*(1-e(t,113.,114.))}
    if peek:                                # he looks in through the passenger window, straight into the car
        sn_=V((X(t)-.92+.10*math.sin(t*1.9),LANE-keys(t,(92.25,4.2),(92.95,2.25),(93.9,1.75),(94.75,2.0)),1.16+.06*math.sin(t*2.7))); R=rz(pi/2+.10*math.sin(t*1.4))@rx(.16*math.sin(t*1.7)); q=sn_-R@rx_.lip; rx_.set(t,q,R,[('idle',9+8*math.sin(t*2.3),1.)],jaw=jaw,nod={'Head':.05*math.sin(t*2.2)},yaw={'Head':.12*math.sin(t*1.6)},tail=1.,lid=.9*math.exp(-((t-93.55)/.07)**2)); show(rx_.h,on)
        for o,q_ in ((O['rl'],(4.6,1.2,3.6)),(O['rr'],(-5.,-1.,4.2))): p=sn_+V(q_); place(o,p,(sn_+V((0,-1.2,.2))-p).to_track_quat('-Z','Y'))
        [q.set(-1,cam,lambda i,q,s:((0,0,-50),.1,0)) for q in O['foot']]; [q.set(-1,(0,0,0)) for q in O['slam']]; return
    lid=(.35*e(t,104.6,107.0)+.65*e(t,111.2,111.9))*(1-e(t,113.1,113.5)); rx_.set(t,(x,y,-1.0*peek),rz(.05*math.sin(t*1.3)+.10*e(t,99,102)*(1-e(t,113,115))),[('run',ph,w*.84),('idle',t*24,1-w*.84+1e-4)]          # 84 %: then a step is as long as the way he runs, and the feet do not slide
        ,jaw=jaw,nod=nod,yaw=yaw,pray=e(t,110.6,111.5)*(1-e(t,113.2,114.0)),tail=1.,lid=lid); show(rx_.h,on)
    for o,q in ((O['rl'],(5.6,-7.4,4.4) if c.k.get('face')==2 else (9.5,-4.4,3.2) if c.k.get('face') else (8.5,-1.2,2.6) if peek else (9.,-5.5,7.5)),(O['rr'],(-7.5,5.5,8.))): p=V((x,y,0))+V(q); place(o,p if on else (0,0,-40),(V((x+2.,y,2.8))-p).to_track_quat('-Z','Y'))
    # snow flies up where a foot lands, every half beat: the right one on the even, the left one on the odd. Each foot has its own burst, so that the old one can settle
    n=math.floor((t-.5445)/H2); act=on and v>6 and t>82
    for j in (0,1):
        m=n if n%2==j else n-1; tn=hb(m); q=t-tn; gq=keys(tn,*gk) if gk else GAP(tn); yq=y+(.70 if j else -.44); xq=X(tn)-gq+2.35
        O['foot'][j].set(q if act else -1,cam,spray((xq,yq,-.05),v=5.4,up=1.25,size=(.10,.62),life=.62,drift=(3.2,0,0))); O['slam'][j].set(q if act else -1,(xq,yq,.05),v=4.6,up=3.6,drift=(4.5,0,0))
def stuff(t,cam):
    # a giant Christmas ball rolls out of the side street, in front of his bumper, and on under the T. rex
    TB=TBALL; q=t-TB; r=2.3; yb=LANE-q*9.5; xb=X(TB)+8.2+5.3*max(-1.15,min(q,.55))+.4*max(0,q-.55); on=94.<t<99.5 and abs(yb)<34; place(O['ball'],(xb if on else 0,yb if on else 0,r+.12*abs(math.sin(q*6)) if on else -20),Matrix.Rotation(q*10.6/r,3,V((9.5,5.3,0)).normalized())@rx(.35)@ry(.5)); O['ballc'].set(1 if on else -1,cam,lambda i,qq,s:((xb+(s[1]-.5)*3-1.5*((t*1.6+s[0])%1),yb+1.2+((t*1.6+s[0])%1)*4.5,.2+s[2]*1.2*((t*1.6+s[0])%1)),.4+1.1*((t*1.6+s[0])%1),.7*(1-((t*1.6+s[0])%1))))
    # the gingerbread man waddles after them all
    on=92.25<=t<116; w=sm(VEL(t)/6.); bow=e(t,104.2,107.8)*(1-e(t,113.2,114.4))
    for i,g in enumerate(O['ging']):
        gx=X(t)-keys(t,(92,60.),(94.,22.),(94.9,12.),(96.8,8.5),(98.4,13.),(99.9,19.5),(112.8,19.5),(115,22.))-i*2.6; place(g.o,(0,0,-30)) if not on else g.set(t,(gx,LANE+(keys(t,(99.6,-1.9),(101.4,-1.3)) if i==0 else keys(t,(99.6,5.5),(101.4,5.2))),-.02),rz(.10*math.sin(t*1.3+i)),ph=(t-.5445)/B2*4*pi+i*1.3,run=w,bow=bow,seed=20+i*5); show(g.o,on)          # two quick steps a beat: with one he skated
def crib(t):
    # the feather swings from side to side like a real one, slower and lower, and lies still in the straw; the lantern swings and flickers
    c=O['c']; on=104.5<t<109; T_,TL=104.55,108.30; k=cl((t-T_)/(TL-T_)); dc=(1-k)**.7; ph=2*pi*(t-T_)/1.62+.4; land=V((c[0]+.12,c[1]-.66,.93)); p=land+V((-.17*math.sin(ph)*dc-.10*(1-k),-.35*(1-k)+.10*math.sin(ph*.5)*dc,1.75*(1-k)+.07*(1-math.cos(2*ph))*dc+.003*nz(t,5,3.)))
    place(O['fe'],p if on else (0,0,-30),rz(.45+.5*(1-k)*math.sin(ph*.5)+.02*nz(t,6,3.))@rx(.62*(1-.45*k)+.15*math.sin(ph*.7)*dc)@ry(-.62*math.cos(ph)*dc-.10+.03*nz(t,7,4.)*k)); show(O['fe'],on)
    w=.10*math.sin(t*2.35)+.04*math.sin(t*3.7+1); u=.05*math.sin(t*1.9+.7); a=V((c[0]+.35,c[1]+.10,3.77)); place(O['lan'],a,rx(u*.55)@ry(w*.55)); m=O['mf']; place(m,a+V((-.75*w*3,.75*u*2-.45,-2.48)) if on else V((c[0],c[1]-.4,1.1))); m.data.energy=170*(1+.10*nz(t,41,7.)+.05*math.sin(t*23)); m.data.keyframe_insert('energy',frame=F[0])
def lights(t,cam):
    x=X(t); S_=sorted(O['lamps'],key=lambda p:abs(p[0]-x-3)); 
    use=sorted(S_[:5],key=lambda p:round(p[0]/9)%5)
    for i in range(5):
        k=round((x+3)/9.)+i-2; k=k-((k-i)%5) if False else k; 
        j=next((p for p in S_[:9] if round(p[0]/9.)==k),None); 
    for o,l in LP: l['used']=0
    RK={p:i for i,p in enumerate(sorted(O['lamps']))}; d6=abs(S_[5][0]-x-3)
    for p in S_[:5]:
        s=RK[p]%5; o,l=LP[s]; w=cl((d6-abs(p[0]-x-3))/9.); place(o,(p[0],p[1]*.93,p[2]-.1)); l.energy=430*w*w; l.keyframe_insert('energy',frame=F[0]); l['used']=1
    gl=O['sglow']; gp_=gl.location.copy(); place(gl,gp_,(V(cam)-gp_).to_track_quat('Z','Y'),4.6*(1+.06*math.sin(t*5.1)+.04*math.sin(t*8.3)))
    st=O['star']; place(st,st.location.copy(),rx(pi/2)@rz(.05*math.sin(t*1.3)),(1+.10*math.sin(t*5.1)+.06*math.sin(t*8.3))*.35)
def pose(t,c,ft):
    x=X(t); v=VEL(t); br=cl(-(VEL(t+.05)-VEL(t-.05))/.1/9); y=LANE+.10*nz(t,3,.35); st=(t-.5445)/H2; thump=sum(math.exp(-((t-hb(n))*9)) for n in [math.floor(st)] if 81.5<t<99)*cl(1.6-GAP(t)/30); car.cy=c.k.get('cy',0.); car.set(t,(x,y,0),yaw=.012*nz(t,4,.4),pitch=.018*br-.010*cl((t-112.9)*3)*(1-e(t,113.4,114.6))+.006*thump,dist=x,steer=.03*nz(t,5,.5),hand=.10*math.sin(t*1.7)+.06*nz(t,6,1.),bounce=.35+v/14*.8+2.2*thump,swing=.25*thump*math.sin(t*23)); C=c.cam(t,ft)['p']
    pr=e(t,102.2,103.6)*(1-e(t,112.0,112.9)); lk=e(t,99.8,100.8)*(1-e(t,102.3,103.4)); tu=.38*math.sin((t-20)*.55)*(1-c.k.get('front',0))*(1-pr)+1.05*lk+.35*pr*1.
    f=singer(ft,look=(.5*tu,.08)); 
    if pr>.01: f=singer(ft,look=(0,-.2),eyes=1-pr*.98,smile=.6)
    man.sit(ft,car,pray=pr,turn=tu,nod=.05-.30*pr,beat=beat(ft),tap=1-pr,groove=1-.85*pr,f=f); show(car.o['B_glass'],not c.k.get('inside')); rexpose(t,C,c); stuff(t,C); icicles(t,C,c.k.get('away',0)); crib(t); lights(t,C)
    if c.k.get('rep') and ang:
        bpy.context.view_layer.update(); W=rx_.arm.matrix_world; q=[(W@b.matrix).to_translation() for b,n in zip(rx_.pb,rx_.n) if n in ('LeftInnerLip','RightInnerLip')]; S=(q[0]+q[1])*.5+V((.16,0,.30)); hs=touch.skinray(parts(rx_.h),[S+V((1.1,-k_*.16,.04*k_)) for k_ in (1,-1)],(-1,0,0),.04); hs=[(x[0]+V((.035,0,0))) if x else S+V((0,-k_*.16,0)) for x,k_ in zip(hs,(1,-1))]; w_=ft*10          # both palms lie flat on the skin of the snout; the wings are seen from the broad side
        brace(ang,ft,car,(hs[0]+hs[1])*.5,hands=hs,wing=(-1.10+.08*math.sin(w_),-.35+.20*math.sin(w_-.9),.80+.18*math.sin(w_-.3)))
at=lambda t,p:V((X(t),LANE,0))+V(p)
thud=lambda t:sum(math.exp(-(t-hb(n))*8) for n in [math.floor((t-.5445)/H2)])
RA=(-.95,.0,1.62,.30)                          # the angel in the jaws: place on the roof, height, how high his hands are, how far they reach
CUTS=[
 # the town: the camera sinks from the roofs down to the car
 Shot(78.10,80.75,lambda t,f:dict(p=at(t,keys(t,(78.1,(-14.5,4.6,8.6)),(80.75,(-7.0,2.5,2.4)))),to=at(t,keys(t,(78.1,(10,1.0,1.8)),(80.75,(8,.7,1.5)))),lens=24,f=5.6,focus=keys(t,(78.1,16.),(80.75,7.5)),hand=.45,shake=.7*hit(t,*[hb(n) for n in range(ICE0,ICE1)])),norex=1,clip=.8),
 # inside: he sings. In the back window something big comes closer
 Shot(80.75,83.35,lambda t,f:dict(p=car.at((.60,.11,1.215)),to=car.at((-.45,.25,1.17)),lens=33,f=11.,focus=1.0,hand=.25,shake=.8*thud(t)),front=1,inside=1,gap=((80.75,27.),(82.0,17.),(83.35,12.8)),cy=-.42),
 # low behind the car: two enormous feet. The camera runs between the road and the lamps (7 m out it drove through the Christmas trees: black pictures)
 Shot(83.35,85.95,lambda t,f:dict(p=at(t,keys(t,(83.35,(-11.5,-3.3,.42)),(85.95,(-9.2,-3.5,.80)))),to=at(t,keys(t,(83.35,(-6.5,.2,1.0)),(84.1,(-7.6,.3,1.4)),(85.1,(-7.6,.4,2.9)),(85.95,(-6.4,.4,2.8)))),lens=keys(t,(83.35,24.),(84.2,19.),(85.95,19.)),f=8,focus=6.,hand=.5,shake=1.4*thud(t)),clip=.4,away=83.35),
 # from the front: it stands over him and roars, the lights swing
 Shot(85.95,89.75,lambda t,f:dict(p=at(t,keys(t,(85.95,(7.6,2.6,.50)),(89.75,(5.0,2.0,.60)))),to=at(t,keys(t,(85.95,(-2,.5,2.2)),(89.75,(-3,.5,2.5)))),lens=26,f=6.3,focus=8.,hand=.5,shake=.9*thud(t)),clip=.8),
 # from the pavement: the jaws snap one centimetre behind the car
 Shot(89.75,92.25,lambda t,f:dict(p=at(t,keys(t,(89.75,(-.4,-3.7,1.15)),(92.25,(-1.6,-3.5,1.0)))),to=at(t,(-3.1,.2,1.65)),lens=17,f=6.3,focus=4.2,hand=.5,shake=.8*thud(t)+1.0*hit(t,*SNAP)),clip=.8),
 # inside: teeth in the back window
 Shot(92.25,94.75,lambda t,f:dict(p=car.at((.55,.50,1.205)),to=car.at((-.62,-.12,1.15)),lens=30,f=13.,focus=.90,hand=.3,shake=.6*thud(t)),front=1,inside=1,gap=((92.25,8.4),(92.9,5.8),(94.75,5.2)),peek=1,cy=-.24),
 # the giant ball and the gingerbread man
 Shot(94.75,98.45,lambda t,f:dict(p=at(t,keys(t,(94.75,(9.5,1.6,10.5)),(96.4,(9.0,1.4,8.6)),(98.45,(8.4,3.2,2.0)))),to=at(t,keys(t,(94.75,(-3.2,.6,.4)),(96.4,(-1.2,.5,.6)),(98.45,(-3.,.3,2.1)))),lens=24,f=8,focus=11.,hand=.5,shake=.5*thud(t)),gap=((94.75,6.0),(95.3,8.4),(96.0,11.6),(97.8,15.),(98.45,14.2)),side=((94.75,-2.6),(95.2,-2.4),(96.7,0.)),clip=.8),
 # warm light falls on the car, he stops
 Shot(98.45,101.15,lambda t,f:dict(p=(XS+7.2,LANE-2.6,1.0),to=(X(t)+.3,LANE+.3,1.25),lens=30,f=4.,focus=max(3.,(V((XS+7.2,LANE-2.6,1.))-V((X(t)+1.5,LANE,1.))).length),hand=.35,shake=.3*thud(t)*(1-e(t,99,100.5))),clip=.8),
 # one bright star, way up high
 Shot(101.15,104.75,lambda t,f:dict(p=(XS+keys(t,(101.15,3.2),(104.75,2.8)),LANE-2.9,keys(t,(101.15,1.05),(104.75,1.5))),to=(XS+2.2,13.,keys(t,(101.15,9.6),(102.4,9.4),(104.75,4.6))),lens=24,f=5.6,focus=14.,hand=.2),clip=.8),
 # shining down on a quiet child
 Shot(104.75,108.85,lambda t,f:dict(p=(O['c'][0]+keys(t,(104.75,-1.5),(108.85,-.15)),O['c'][1]-keys(t,(104.75,5.4),(108.85,2.75)),keys(t,(104.75,1.55),(108.85,1.75))),to=(O['c'][0]+.05,O['c'][1]+.4,keys(t,(104.75,1.25),(108.85,1.12))),lens=33,f=2.8,focus=keys(t,(104.75,5.6),(108.85,3.0)),hand=.15),clip=.8),
 # he bows his head. Behind him the T. rex does the same
 Shot(108.85,110.55,lambda t,f:dict(p=car.at(keys(t,(108.85,(1.16,1.90,1.40)),(110.55,(1.02,1.78,1.37)))),to=car.at((-1.67,.53,1.46)),lens=30,f=9,focus=1.8,hand=.2),front=1,face=1,ahead=1,clip=.4),
 # tiny arms, folded; behind it two gingerbread men, very quiet
 Shot(110.55,112.45,lambda t,f:dict(p=(X(t)-GAP(t)+keys(t,(110.55,9.0),(112.45,8.4)),LANE+2.6-keys(t,(110.55,4.3),(112.45,3.7)),keys(t,(110.55,.95),(112.45,.85))),to=(X(t)-GAP(t)+2.7,LANE+2.6,keys(t,(110.55,2.45),(112.45,2.15))),lens=33,f=5.6,focus=5.6,hand=.2),face=1,ahead=1,clip=.8),
 # everybody. Then one eye opens
 Shot(112.45,114.90,lambda t,f:dict(p=(XS+keys(t,(112.45,8.0),(114.9,9.0)),LANE+2.0,1.0),to=(XS-4.,LANE+1.9,2.5),lens=25,f=5.6,focus=12.,hand=.3,shake=1.2*e(t,114.,114.5)),face=2,clip=.8),
# ---- much later in the film: who stood in the jaws
 Memory(169.92,171.72,91.10,91.60,lambda t,f:dict(p=at(t,keys(f,(169.92,(.15,-4.15,1.36)),(171.72,(-.20,-3.45,1.28)))),to=at(t,(-1.35,.0,2.12)),lens=25,f=6.3,focus=3.4,hand=.3,shake=.6),'jaws',clip=.8),
]
if __name__=='__main__': main(build,pose,CUTS,dict(exposure=.35,look='AgX - Medium High Contrast'))
