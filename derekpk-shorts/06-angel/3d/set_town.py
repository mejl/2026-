# verse 2: the old town at blue hour. Film 78.1 - 114.9 s. A T. rex hunts him through the Christmas street; at the manger everything stops
from film import *
from rex import Rex
import rex as RX,touch
LANE=-1.9; T0,T1=78.1,114.9; H2=B2/2
_g=np.arange(76.,118.,1/240); _v=np.array([keys(float(t),(76.,14.),(97.6,14.),(101.1,0.),(112.9,0.),(115.6,14.)) for t in _g]); _x=np.cumsum(_v)/240
X=lambda t:float(np.interp(t,_g,_x)); VEL=lambda t:float(np.interp(t,_g,_v)); XS=X(102.)
def snowroof(m,lit=1.):
    """snow on everything that points up, warm light in the windows (the bluish glass in the photos)"""
    if not m.node_tree or m.get('sn'): return
    m['sn']=1; N,L=nodes(m); p=next((n for n in N if n.type=='BSDF_PRINCIPLED'),None)
    if not p: return
    k=p.inputs['Base Color']; src=k.links[0].from_socket if k.is_linked else None; g=N.new('ShaderNodeNewGeometry'); z=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],z.inputs[0]); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=1.1; nt.inputs['Detail'].default_value=6; L.new(g.outputs['Position'],nt.inputs['Vector']); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; L.new(nt.outputs[0],a.inputs[0]); a.inputs[1].default_value=.7; L.new(z.outputs[2],a.inputs[2]); f=N.new('ShaderNodeMapRange'); L.new(a.outputs[0],f.inputs[0]); f.inputs[1].default_value=.72; f.inputs[2].default_value=.92; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(f.outputs[0],mx.inputs['Factor'])
    if src: L.new(src,mx.inputs[6])
    else: mx.inputs[6].default_value=k.default_value
    mx.inputs[7].default_value=(.84,.88,.95,1); L.new(mx.outputs[2],k); [L.remove(l) for l in list(p.inputs['Emission Color'].links)]
    if src and lit:
        s=N.new('ShaderNodeSeparateColor'); L.new(src,s.inputs[0]); d=N.new('ShaderNodeMath'); d.operation='SUBTRACT'; L.new(s.outputs[2],d.inputs[0]); L.new(s.outputs[0],d.inputs[1]); w=N.new('ShaderNodeMapRange'); L.new(d.outputs[0],w.inputs[0]); w.inputs[1].default_value=.025; w.inputs[2].default_value=.09; w.inputs[4].default_value=lit*2.4; bw=N.new('ShaderNodeRGBToBW'); L.new(src,bw.inputs[0]); dk=N.new('ShaderNodeMapRange'); L.new(bw.outputs[0],dk.inputs[0]); dk.inputs[1].default_value=.42; dk.inputs[2].default_value=.24; mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; L.new(w.outputs[0],mm.inputs[0]); L.new(dk.outputs[0],mm.inputs[1]); oi=N.new('ShaderNodeObjectInfo'); vm=N.new('ShaderNodeVectorMath'); vm.operation='MULTIPLY'; L.new(g.outputs['Position'],vm.inputs[0]); vm.inputs[1].default_value=(.42,.42,.33); fl=N.new('ShaderNodeVectorMath'); fl.operation='FLOOR'; L.new(vm.outputs[0],fl.inputs[0]); wn=N.new('ShaderNodeTexWhiteNoise'); L.new(fl.outputs[0],wn.inputs['Vector']); on=N.new('ShaderNodeMath'); on.operation='GREATER_THAN'; L.new(wn.outputs[0],on.inputs[0]); on.inputs[1].default_value=.38; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(mm.outputs[0],mu.inputs[0]); L.new(on.outputs[0],mu.inputs[1]); L.new(mu.outputs[0],p.inputs['Emission Strength']); p.inputs['Emission Color'].default_value=(1,.55,.20,1)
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
def houses(x0,x1,gap=None,front=9.6,seed=2):
    with bpy.data.libraries.load(A+'lib/town.blend',link=False) as (a,b): b.objects=[n for n in a.objects]
    H={o.name.split('.')[0]:o for o in b.objects}; W={k:max(v.co.x for v in o.data.vertices)-min(v.co.x for v in o.data.vertices) for k,o in H.items()}; r=random.Random(seed); use=['house_01','house_02','house_04','house_05','house_06','house_07','house_09','house_12','house_13','house_14','house_15','house_16']
    for m in {m for o in H.values() for m in o.data.materials if m and m.name.startswith('auto_40.')}:          # one side wall was bright red: old brick is darker and browner
        N,L=nodes(m); p=bsdf(m); l=p.inputs['Base Color'].links[0].from_socket; hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Hue'].default_value=.525; hs.inputs['Saturation'].default_value=.50; hs.inputs['Value'].default_value=.62; L.new(l,hs.inputs['Color']); L.new(hs.outputs[0],p.inputs['Base Color'])
    for o in H.values(): [snowroof(m) for m in o.data.materials if m]
    CV={k:signcover(v_,i,H[k]) for i,(k,v_) in enumerate(SIGNS.items())}
    for q in (1,-1):
        x=x0; last=[]
        while x<x1:
            k=r.choice([u for u in use if u not in last[-5:]]); last.append(k); w=W[k]
            if gap and q==gap[2] and x+w>gap[0] and x<gap[1]: x=gap[1]; continue
            o=link(bpy.data.objects.new('house',H[k].data)); o.location=(x+w/2,q*(front+r.uniform(0,.5)),.05); o.rotation_euler=(0,0,pi if q<0 else 0)
            if k in CV: s_=link(bpy.data.objects.new('signcover',CV[k])); s_.location=o.location; s_.rotation_euler=o.rotation_euler
            x+=w+(.15 if r.random()<.86 else 4.6)
    return H
def lamps(x0,x1,step=18.,gap=None):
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
            if gap and q==gap[2] and gap[0]<xx<gap[1]: continue
            for o in L: n=link(bpy.data.objects.new('lamp',o.data)); n.matrix_world=Matrix.Translation((xx,q*6.4,.2))@Matrix.Rotation(-pi/2*q,4,'Z')@Matrix.Scale(k,4)@Matrix.Translation((-(lo[0]+hi[0])/2*0,0,-lo[2]))@o.matrix_world
            r.append((xx,q*6.4,4.7))
    return r,g
def garland(x0,x1,step=15.,h=7.6,sag=1.5,half=9.4,r=.055,gap=None):
    """strings of warm bulbs over the street, one mesh"""
    v=[];f=[];cv=[];cf=[]; ico=[(0,0,1),(.894,0,.447),(.276,.851,.447),(-.724,.526,.447),(-.724,-.526,.447),(.276,-.851,.447),(.724,.526,-.447),(-.276,.851,-.447),(-.894,0,-.447),(-.276,-.851,-.447),(.724,-.526,-.447),(0,0,-1)]; tri=[(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,6,2),(2,7,3),(3,8,4),(4,9,5),(5,10,1),(2,6,7),(3,7,8),(4,8,9),(5,9,10),(1,10,6),(11,7,6),(11,8,7),(11,9,8),(11,10,9),(11,6,10)]
    for x in np.arange(x0,x1,step):
        if gap and gap[0]<x<gap[1]: continue                      # nothing to hang it on at the square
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
def build():
    global car,man,O,rx_,LP,ang
    reset('belfast_sunset_puresky',.5,0,((.55,-.35,.55),1.25,(.52,.66,1.),5.)); dusk(low=(.62,.40,.36),mid=(.16,.25,.50),top=(.020,.045,.15),strength=.80,gdir=(1,.05,.02)); O={}; car=Car(); man=Driver(); ang=Angel(.6) if REP[0] else None; rx_=Rex(4.2); x0,x1=-70,X(115)+210; gap=(XS-13,XS+17,1); field(x0-200,x1+300,half=160,amp=.2); mountains(x0-900,x1+1500,haze=(.16,.22,.38),hz=.5,h=300); O['H']=houses(x0,x1,gap); O['lamps'],O['lg']=lamps(x0,x1,gap=gap); garland(x0+6,x1,gap=(XS-13,XS+17)); flakes(-40,x1,n=16000,h=13,w=9,r=.010)
    SOFTZ[0]=.40; P=puffmat((.62,.70,.88),.42); O['P']=P
    L_=O['lamps']; v=[]
    # one glowing globe in every lamp (one mesh) + four real lights that follow the car from lamp to lamp
    for p in L_: n=link(bpy.data.objects.new('globe',O['lg'].data)); n.location=p
    LP=[]; [setattr(l,'energy',l.energy*.42) for l in car.L]
    l=bpy.data.lights.new('rexl','AREA'); l.size=5; l.energy=1500; l.color=(1,.74,.46); O['rl']=link(bpy.data.objects.new('rexl',l)); l=bpy.data.lights.new('rexr','AREA'); l.size=4; l.energy=1300; l.color=(.45,.62,1); O['rr']=link(bpy.data.objects.new('rexr',l)); O['rl'].visible_camera=O['rr'].visible_camera=False; O['rl'].visible_glossy=O['rr'].visible_glossy=False
    for i in range(5): l=bpy.data.lights.new('lamp','POINT'); l.color=(1,.60,.28); l.shadow_soft_size=.25; o=link(bpy.data.objects.new('lamp',l)); LP.append((o,l))
    # Christmas trees with lights along the pavement
    b=set(bpy.data.objects); t=load('037e1ac7',size=4.6); bulbs=mat('tb',(1,.7,.3),.3,Emission_Color=(1,.58,.2,1),Emission_Strength=16); r=random.Random(5); cone=[]; ico=[]; 
    v=[];f=[]
    for i in range(150):
        z=.55+3.85*(1-r.random()**.55); rad_=(4.75-z)*.36*r.uniform(.92,1.06); a=r.random()*6.28; q=.035; c=(rad_*math.cos(a),rad_*math.sin(a),z); n=len(v); v+=[(c[0]+q,c[1],c[2]),(c[0]-q,c[1],c[2]),(c[0],c[1]+q,c[2]),(c[0],c[1]-q,c[2]),(c[0],c[1],c[2]+q),(c[0],c[1],c[2]-q)]; f+=[(n+a_,n+b_,n+c_) for a_ in(0,1) for b_ in(2,3) for c_ in(4,5)]
    bb=mesh('tb',v,f,bulbs); bb.parent=t; st=star(.34,mat('ts',(1,.7,.3),.3,Emission_Color=(1,.62,.25,1),Emission_Strength=9),5,.45); st.parent=t; st.location=(0,0,4.75); st.rotation_euler=(pi/2,0,pi/2); T=[t]
    for i,x in enumerate(np.arange(x0+9,x1,18.)):
        for q in (1,-1):
            if q>0 and gap[0]<x<gap[1]: continue
            n=copy(t,'xt'); n.location=(x+(0 if q>0 else 9),q*7.6,.18); n.rotation_euler=(0,0,r.random()*6.28); n.scale=(r.uniform(.7,1.05),)*3
    t.location=(XS+13.5,11.5,.2); t.scale=(1.5,)*3; n=copy(t,'xt'); n.location=(XS-9.5,13,.2); n.scale=(1.25,)*3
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
    nv=load('72094b10',size=4.7); nv.location=(c[0],c[1]+.55,.48); nv.rotation_euler=(-.05,0,0); O['nat']=nv; manger(nv,c)
    l=bpy.data.lights.new('mang','AREA'); l.size=2.4; l.energy=230; l.color=(1,.66,.32); o=link(bpy.data.objects.new('mang',l)); o.location=(c[0],c[1]-1.0,3.2); o.rotation_euler=(V((0,.9,-1))).to_track_quat('-Z','Y').to_euler(); O['ml']=l; o.visible_camera=False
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
    shard=[ice,mat('snowbit',(.80,.86,.95),.7)]; O['icd']=[]
    for n in range(ICE0,ICE1):
        i=n-ICE0; T=hb(n); o=link(bpy.data.objects.new('icicle',O['ice'][i%3].data)); dx,y=((-4.4,-1.5),(4.6,1.0),(-4.7,-3.0),(2.0,-4.0),(-4.2,-2.1),(5.2,.6))[i%6]; O['icd'].append((o,T,X(T)+dx,y,Chunks(22,shard,(.06,.24) if T<82.4 else (.03,.085),seed=200+n,long=2.2 if T<82.4 else 1.5),Cloud(7,P,seed=300+n),i))
    # one white feather sails down beside the child (whose is it?), and a lantern that swings in the wind
    from feather import feather
    O['fe']=feather(.56,name='mangerfeather'); fr=mat('iron',(.03,.028,.025),.5,.8); gl_=mat('lglow',(1,.75,.4),.4,Emission_Color=(1,.62,.24,1),Emission_Strength=14); h=empty('lantern'); O['lan']=h
    for o in (cyl('l1',.10,.025,(0,0,-.50),fr,n=20),cyl('l2',.115,.02,(0,0,-.235),fr,n=20),cyl('l3',.11,.09,(0,0,-.18),fr,n=20,r2=.03),cyl('l4',.055,.20,(0,0,-.37),gl_,n=20),cyl('l5',.006,.16,(0,0,-.07),fr,n=6),*[cyl('lp',.007,.26,(.092*math.cos(a),.092*math.sin(a),-.37),fr,n=6) for a in (.4,1.97,3.54,5.11)]): o.parent=h
    sn=mat('sn',(.80,.86,.95),.85); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1.); b=bpy.context.object
    for v_ in b.data.vertices: q=v_.co.copy(); v_.co=V((q.x*3.9*(1+.10*noise.noise(V((q.y*2,1,7)))),q.y*(.80+.30*noise.noise(V((q.x*4,3,1)))),max(0,q.z)*(.20+.10*noise.noise(V((q.x*5,q.y*1.5,2)))+.035*noise.noise(V((q.x*16,q.y*5,3))))-.05))
    b.data.shade_smooth(); b.data.materials.append(snow_mat()); b.location=(c[0],fy+c[1]+.52,.17)
    O['foot']=Cloud(20,P,seed=12); O['slam']=Chunks(18,[mat('ic',(.72,.78,.88),.6),mat('asp',(.05,.05,.055),.9)],(.04,.14),seed=3)
ICE0,ICE1=172,186                          # half beats 78.4 - 84.3 s
def icicles(t,cam):
    for o,T,x,y,ch,cd,i in O['icd']:
        q=t-T; on=-1.6<q<.04; z=(-q*6.5+4.9*q*q) if q<0 else 0; show(o,on); place(o,(x,y,z) if on else (0,0,-30),rz(i*1.3)@rx(.05*math.sin(i*2.1+q*3))@ry(.05*math.cos(i*1.7+q*2)),1.55)
        ch.set(q if q<2.5 else -1,(x,y,.4),v=5.5,up=5.5,drift=(5,0,0)); cd.set(q if q<2 else -1,cam,spray((x,y,0),v=3.2,up=1.5,size=(.25,1.0),life=.9,drift=(4,0,0)))
GAP=lambda t:keys(t,(80.5,60.),(83.2,24.),(83.6,21.),(85.0,12.),(86.0,10.4),(87.6,13.6),(89.6,10.2),(90.4,7.75),(90.9,8.8),(91.32,7.7),(92.0,8.9),(92.68,7.65),(93.3,8.8),(93.98,7.6),(95.2,11.5),(97.8,15.),(101.5,12.6),(112.6,12.6),(114.9,13.5))
SNAP=[hb(round((q-.5445)/H2)) for q in (90.45,91.35,92.7,94.0)]
def rexpose(t,cam,c):
    v=VEL(t); gk=c.k.get('gap'); gp=keys(t,*gk) if gk else GAP(t); peek=c.k.get('peek',0); x=X(t)-gp; y=LANE+keys(t,(86,.9),(89.5,-.2),(97.,.8),(101.,2.6))+.35*math.sin(t*1.3); y=lp(y,LANE-2.95,peek); on=80.4<t<116 and not c.k.get('norex'); w=sm(v/9.); ph=(t-.5445)/B2*40+6; bow=(.30*e(t,103.6,107.)+.38*e(t,110.75,112.1))*(1-e(t,113.2,114.4)); sn=sum(math.exp(-((t-q+.10)/.17)**2) for q in SNAP); cls=sum(math.exp(-((t-q-.05)/.07)**2) for q in SNAP); rr=e(t,87.1,87.7)*(1-e(t,89.1,89.7))+e(t,114.0,114.6); low=lp(e(t,89.6,90.3)*(1-e(t,94.6,95.4)),0.,peek)
    jaw=.10+.07*math.sin(t*5)+.75*rr+.85*cl(sn)*(1-.0)-.95*cl(cls)*cl(sn)-.12*bow; jaw=max(-.02,jaw); jaw=lp(jaw,.10+.16*max(0,math.sin(t*2.4)),peek)
    if c.k.get('rep'): jaw=.86+.07*math.sin(t*31)+.05*nz(t,33,9); low=.55; y=LANE+.05; x+=.35
    nod={'Spine1':.10*low+.14*bow,'Spine2':.16*low+.16*bow-.10*rr,'Neck':.26*low+.22*bow-.26*rr,'Neck1':.10*low+.12*bow-.10*rr,'Neck2':-.10*low+.12*bow,'Head':-.40*low+.34*bow+.10*rr+.05*nz(t,31,1.2)}; ah=.15 if c.k.get('ahead') else 1.; yaw={'Neck':.10*nz(t,32,.7)+.30*ah*e(t,100.5,103)*(1-e(t,113.,114.))*1.,'Head':.10*nz(t,33,.9)+.18*ah*e(t,100.5,103)*(1-e(t,113.,114.))}
    if peek:                                # he looks in through the passenger window, straight into the car
        sn_=V((X(t)-.92+.10*math.sin(t*1.9),LANE-keys(t,(92.25,4.2),(92.95,2.25),(93.9,1.75),(94.75,2.0)),1.16+.06*math.sin(t*2.7))); R=rz(pi/2+.10*math.sin(t*1.4))@rx(.16*math.sin(t*1.7)); q=sn_-R@rx_.lip; rx_.set(t,q,R,[('idle',9+8*math.sin(t*2.3),1.)],jaw=jaw,nod={'Head':.05*math.sin(t*2.2)},yaw={'Head':.12*math.sin(t*1.6)},tail=1.,lid=.9*math.exp(-((t-93.55)/.07)**2)); show(rx_.h,on)
        for o,q_ in ((O['rl'],(4.6,1.2,3.6)),(O['rr'],(-5.,-1.,4.2))): p=sn_+V(q_); place(o,p,(sn_+V((0,-1.2,.2))-p).to_track_quat('-Z','Y'))
        O['foot'].set(-1,cam,lambda i,q,s:((0,0,-50),.1,0)); O['slam'].set(-1,(0,0,0)); return
    lid=(.35*e(t,104.6,107.0)+.65*e(t,111.2,111.9))*(1-e(t,113.1,113.5)); rx_.set(t,(x,y,-1.0*peek),rz(.05*math.sin(t*1.3)+.10*e(t,99,102)*(1-e(t,113,115))),[('run',ph%40,w),('idle',(t*24)%340,1-w+1e-4)],jaw=jaw,nod=nod,yaw=yaw,pray=e(t,110.6,111.5)*(1-e(t,113.2,114.0)),tail=1.,lid=lid); show(rx_.h,on)
    for o,q in ((O['rl'],(5.6,-7.4,4.4) if c.k.get('face')==2 else (9.5,-4.4,3.2) if c.k.get('face') else (8.5,-1.2,2.6) if peek else (9.,-5.5,7.5)),(O['rr'],(-7.5,5.5,8.))): p=V((x,y,0))+V(q); place(o,p if on else (0,0,-40),(V((x+2.,y,2.8))-p).to_track_quat('-Z','Y'))
    # snow and asphalt fly up where a foot lands, every half beat
    n=math.floor((t-.5445)/H2); tn=hb(n); q=t-tn; xx=X(tn)-GAP(tn)+1.6; yy=y+(.95 if n%2 else -.95); act=on and v>6 and t>82
    O['foot'].set(q if act else -1,cam,spray((xx,yy,0),v=4.2,up=1.7,size=(.25,.85),life=.7,drift=(4,0,0))); O['slam'].set(q if act and q<.45 else -1,(xx,yy,.1),v=5,up=4.5,drift=(6,0,0))
def stuff(t,cam):
    # a giant Christmas ball rolls out of the side street, in front of his bumper, and on under the T. rex
    TB=hb(round((96.3-.5445)/H2)); q=t-TB; r=2.3; yb=LANE-q*9.5; xb=X(TB)+2.2+r+1.2+q*3.0; on=94.<t<99.5 and abs(yb)<30; place(O['ball'],(xb if on else 0,yb if on else 0,r+.12*abs(math.sin(q*6)) if on else -20),rx(.35)@Matrix.Rotation(q*9.5/r,3,'X')@ry(.5)); O['ballc'].set(1 if on else -1,cam,lambda i,qq,s:((xb+(s[1]-.5)*3-1.5*((t*1.6+s[0])%1),yb+1.2+((t*1.6+s[0])%1)*4.5,.2+s[2]*1.2*((t*1.6+s[0])%1)),.4+1.1*((t*1.6+s[0])%1),.7*(1-((t*1.6+s[0])%1))))
    # the gingerbread man waddles after them all
    on=92.<t<116; w=sm(VEL(t)/6.); bow=e(t,104.2,107.8)*(1-e(t,113.2,114.4))
    for i,g in enumerate(O['ging']):
        gx=X(t)-keys(t,(92,60.),(94.,22.),(94.9,12.),(96.8,8.5),(98.4,13.),(99.9,19.5),(112.8,19.5),(115,22.))-i*2.6; place(g.o,(0,0,-30)) if not on else g.set(t,(gx,LANE+(keys(t,(99.6,-1.9),(101.4,-1.3)) if i==0 else keys(t,(99.6,5.5),(101.4,5.2))),-.02),rz(.10*math.sin(t*1.3+i)),ph=(t-.5445)/B2*2*pi+i*1.3,run=w,bow=bow,seed=20+i*5); show(g.o,on)
def crib(t):
    # the feather swings from side to side like a real one, slower and lower, and lies still in the straw; the lantern swings and flickers
    c=O['c']; on=104.5<t<109; T_,TL=104.55,108.30; k=cl((t-T_)/(TL-T_)); dc=(1-k)**.7; ph=2*pi*(t-T_)/1.62+.4; land=V((c[0]+.12,c[1]-.66,.93)); p=land+V((-.17*math.sin(ph)*dc-.10*(1-k),-.35*(1-k)+.10*math.sin(ph*.5)*dc,1.75*(1-k)+.07*(1-math.cos(2*ph))*dc+.003*nz(t,5,3.)))
    place(O['fe'],p if on else (0,0,-30),rz(.45+.5*(1-k)*math.sin(ph*.5)+.02*nz(t,6,3.))@rx(.62*(1-.45*k)+.15*math.sin(ph*.7)*dc)@ry(-.62*math.cos(ph)*dc-.10+.03*nz(t,7,4.)*k)); show(O['fe'],on)
    w=.10*math.sin(t*2.35)+.04*math.sin(t*3.7+1); u=.05*math.sin(t*1.9+.7); a=V((c[0]+.35,c[1]+.10,2.74)); place(O['lan'],a,rx(u)@ry(w)); m=O['mf']; place(m,a+V((-.75*w*3,.75*u*2-.45,-1.45)) if on else V((c[0],c[1]-.4,1.1))); m.data.energy=170*(1+.10*nz(t,41,7.)+.05*math.sin(t*23)); m.data.keyframe_insert('energy',frame=F[0])
def lights(t,cam):
    x=X(t); S_=sorted(O['lamps'],key=lambda p:abs(p[0]-x-3)); 
    use=sorted(S_[:5],key=lambda p:round(p[0]/9)%5)
    for i in range(5):
        k=round((x+3)/9.)+i-2; k=k-((k-i)%5) if False else k; 
        j=next((p for p in S_[:9] if round(p[0]/9.)==k),None); 
    for o,l in LP: l['used']=0
    for p in S_[:5]:
        s=int(round(p[0]/9.))%5; o,l=LP[s]; w=cl(1.35-abs(p[0]-x-3)/22.); place(o,(p[0],p[1]*.93,p[2]-.1)); l.energy=430*w*w; l.keyframe_insert('energy',frame=F[0]); l['used']=1
    gl=O['sglow']; gp_=gl.location.copy(); place(gl,gp_,(V(cam)-gp_).to_track_quat('Z','Y'),4.6*(1+.06*math.sin(t*5.1)+.04*math.sin(t*8.3)))
    st=O['star']; place(st,st.location.copy(),rx(pi/2)@rz(.05*math.sin(t*1.3)),(1+.10*math.sin(t*5.1)+.06*math.sin(t*8.3))*.35)
def pose(t,c,ft):
    x=X(t); v=VEL(t); br=cl(-(VEL(t+.05)-VEL(t-.05))/.1/9); y=LANE+.10*nz(t,3,.35); st=(t-.5445)/H2; thump=sum(math.exp(-((t-hb(n))*9)) for n in [math.floor(st)] if 81.5<t<99)*cl(1.6-GAP(t)/30); car.cy=c.k.get('cy',0.); car.set(t,(x,y,0),yaw=.012*nz(t,4,.4),pitch=.018*br-.010*cl((t-112.9)*3)*(1-e(t,113.4,114.6))+.006*thump,dist=x,steer=.03*nz(t,5,.5),hand=.10*math.sin(t*1.7)+.06*nz(t,6,1.),bounce=.35+v/14*.8+2.2*thump,swing=.25*thump*math.sin(t*23)); C=c.cam(t,ft)['p']
    pr=e(t,102.2,103.6)*(1-e(t,112.0,112.9)); lk=e(t,99.8,100.8)*(1-e(t,102.3,103.4)); tu=.38*math.sin((t-20)*.55)*(1-c.k.get('front',0))*(1-pr)+1.05*lk+.35*pr*1.
    f=singer(ft,look=(.5*tu,.08)); 
    if pr>.01: f=singer(ft,look=(0,-.2),eyes=1-pr*.98,smile=.6)
    man.sit(ft,car,pray=pr,turn=tu,nod=.05+.02*pr,beat=beat(ft),tap=1-pr,groove=1-.85*pr,f=f); show(car.o['B_glass'],not c.k.get('inside')); rexpose(t,C,c); stuff(t,C); icicles(t,C); crib(t); lights(t,C)
    if c.k.get('rep') and ang:
        bpy.context.view_layer.update(); W=rx_.arm.matrix_world; q=[(W@b.matrix).to_translation() for b,n in zip(rx_.pb,rx_.n) if n in ('LeftInnerLip','RightInnerLip')]; S=(q[0]+q[1])*.5+V((.16,0,.30)); hs=touch.skinray(parts(rx_.h),[S+V((1.1,-k_*.16,.04*k_)) for k_ in (1,-1)],(-1,0,0),.04); hs=[(x[0]+V((.035,0,0))) if x else S+V((0,-k_*.16,0)) for x,k_ in zip(hs,(1,-1))]; w_=ft*10          # both palms lie flat on the skin of the snout; the wings are seen from the broad side
        brace(ang,ft,car,(hs[0]+hs[1])*.5,hands=hs,wing=(-1.10+.08*math.sin(w_),-.35+.20*math.sin(w_-.9),.80+.18*math.sin(w_-.3)))
at=lambda t,p:V((X(t),LANE,0))+V(p)
thud=lambda t:sum(math.exp(-(t-hb(n))*8) for n in [math.floor((t-.5445)/H2)])
RA=(-.95,.0,1.62,.30)                          # the angel in the jaws: place on the roof, height, how high his hands are, how far they reach
CUTS=[
 # the town: the camera sinks from the roofs down to the car
 Shot(78.10,80.75,lambda t,f:dict(p=at(t,keys(t,(78.1,(-14.5,4.6,8.6)),(80.75,(-7.0,2.5,2.4)))),to=at(t,keys(t,(78.1,(10,1.0,1.8)),(80.75,(8,.7,1.5)))),lens=24,f=5.6,focus=keys(t,(78.1,16.),(80.75,7.5)),hand=.45,shake=.7*hit(t,*[hb(n) for n in range(ICE0,ICE1)])),norex=1),
 # inside: he sings. In the back window something big comes closer
 Shot(80.75,83.35,lambda t,f:dict(p=car.at((.60,.11,1.215)),to=car.at((-.45,.25,1.17)),lens=33,f=11.,focus=1.0,hand=.25,shake=.8*thud(t)),front=1,inside=1,gap=((80.75,27.),(82.0,17.),(83.35,12.8)),cy=-.42),
 # low behind the car: two enormous feet. The camera runs between the road and the lamps (7 m out it drove through the Christmas trees: black pictures)
 Shot(83.35,85.95,lambda t,f:dict(p=at(t,keys(t,(83.35,(-11.5,-3.3,.42)),(85.95,(-9.2,-3.5,.80)))),to=at(t,keys(t,(83.35,(-6.5,.2,1.0)),(84.1,(-7.6,.3,1.4)),(85.1,(-7.6,.4,2.9)),(85.95,(-6.4,.4,2.8)))),lens=keys(t,(83.35,24.),(84.2,19.),(85.95,19.)),f=8,focus=6.,hand=.5,shake=1.4*thud(t))),
 # from the front: it stands over him and roars, the lights swing
 Shot(85.95,89.75,lambda t,f:dict(p=at(t,keys(t,(85.95,(7.6,2.6,.50)),(89.75,(5.0,2.0,.60)))),to=at(t,keys(t,(85.95,(-2,.5,2.2)),(89.75,(-3,.5,2.5)))),lens=26,f=6.3,focus=8.,hand=.5,shake=.9*thud(t))),
 # from the pavement: the jaws snap one centimetre behind the car
 Shot(89.75,92.25,lambda t,f:dict(p=at(t,keys(t,(89.75,(-.4,-3.7,1.15)),(92.25,(-1.6,-3.5,1.0)))),to=at(t,(-3.1,.2,1.65)),lens=17,f=6.3,focus=4.2,hand=.5,shake=.8*thud(t)+1.0*hit(t,*SNAP))),
 # inside: teeth in the back window
 Shot(92.25,94.75,lambda t,f:dict(p=car.at((.55,.50,1.205)),to=car.at((-.62,-.12,1.02)),lens=30,f=13.,focus=.90,hand=.3,shake=.6*thud(t)),front=1,inside=1,gap=((92.25,8.4),(92.9,5.8),(94.75,5.2)),peek=1,cy=-.24),
 # the giant ball and the gingerbread man
 Shot(94.75,98.45,lambda t,f:dict(p=at(t,keys(t,(94.75,(9.5,1.6,10.5)),(96.4,(9.0,1.4,8.6)),(98.45,(8.4,3.2,2.0)))),to=at(t,keys(t,(94.75,(-3.2,.6,.4)),(96.4,(-1.2,.5,.6)),(98.45,(-3.,.3,2.1)))),lens=24,f=8,focus=11.,hand=.5,shake=.5*thud(t))),
 # warm light falls on the car, he stops
 Shot(98.45,101.15,lambda t,f:dict(p=(XS+7.2,LANE-2.6,1.0),to=(X(t)+.3,LANE+.3,1.25),lens=30,f=4.,focus=max(3.,(V((XS+7.2,LANE-2.6,1.))-V((X(t)+1.5,LANE,1.))).length),hand=.35,shake=.3*thud(t)*(1-e(t,99,100.5)))),
 # one bright star, way up high
 Shot(101.15,104.75,lambda t,f:dict(p=(XS+keys(t,(101.15,3.2),(104.75,2.8)),LANE-2.9,keys(t,(101.15,1.05),(104.75,1.5))),to=(XS+2.2,13.,keys(t,(101.15,9.6),(102.4,9.4),(104.75,4.6))),lens=24,f=5.6,focus=14.,hand=.2)),
 # shining down on a quiet child
 Shot(104.75,108.85,lambda t,f:dict(p=(O['c'][0]+keys(t,(104.75,-1.5),(108.85,-.15)),O['c'][1]-keys(t,(104.75,5.4),(108.85,2.75)),keys(t,(104.75,1.55),(108.85,1.75))),to=(O['c'][0]+.05,O['c'][1]+.4,keys(t,(104.75,1.25),(108.85,1.12))),lens=33,f=2.8,focus=keys(t,(104.75,5.6),(108.85,3.0)),hand=.15)),
 # he bows his head. Behind him the T. rex does the same
 Shot(108.85,110.55,lambda t,f:dict(p=car.at(keys(t,(108.85,(1.16,1.90,1.40)),(110.55,(1.02,1.78,1.37)))),to=car.at((-1.67,.53,1.46)),lens=30,f=9,focus=1.8,hand=.2),front=1,face=1,ahead=1),
 # tiny arms, folded; behind it two gingerbread men, very quiet
 Shot(110.55,112.45,lambda t,f:dict(p=(X(t)-GAP(t)+keys(t,(110.55,9.0),(112.45,8.4)),LANE+2.6-keys(t,(110.55,4.3),(112.45,3.7)),keys(t,(110.55,.95),(112.45,.85))),to=(X(t)-GAP(t)+2.7,LANE+2.6,keys(t,(110.55,2.45),(112.45,2.15))),lens=33,f=5.6,focus=5.6,hand=.2),face=1,ahead=1),
 # everybody. Then one eye opens
 Shot(112.45,114.90,lambda t,f:dict(p=(XS+keys(t,(112.45,8.0),(114.9,9.0)),LANE+2.0,1.0),to=(XS-4.,LANE+1.9,2.5),lens=25,f=5.6,focus=12.,hand=.3,shake=1.2*e(t,114.,114.5)),face=2),
# ---- much later in the film: who stood in the jaws
 Memory(169.92,171.72,91.10,91.60,lambda t,f:dict(p=at(t,keys(f,(169.92,(.15,-4.15,1.36)),(171.72,(-.20,-3.45,1.28)))),to=at(t,(-1.35,.0,2.12)),lens=25,f=6.3,focus=3.4,hand=.3,shake=.6),'jaws'),
]
if __name__=='__main__': main(build,pose,CUTS,dict(exposure=.35,look='AgX - Medium High Contrast'))
