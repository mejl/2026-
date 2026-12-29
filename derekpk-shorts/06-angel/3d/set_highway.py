# chorus 1: the open road. Film 38.8 - 78.1 s (set time 53.3 - 92.5). Truck, jet, train, meteors, UFO, tornado
from film import *
import touch
from cast import ROOF
V0=52.; SP=24.; X=lambda t:(t-V0)*SP; LANE=-1.9
TM=56.05                                  # the truck is right above him (time in the set)
TT=bt(130.0); XC=X(TT)-3.6                 # the train crosses just behind him
NOSE=1.75                                 # its nose wheel goes past right beside him, then it slides over the car
PL=64.6                                   # the jet is right above him
HB=.45262; MET=[(69.8+HB*i,(1,-1,-1,1)[i%4]) for i in range(18)]        # meteors: one on every half beat, left, right, left...
UF=79.4
WING=27.                                  # no trees nearer than this where the jet flies low: its wings went through them
def shutdoor(h):
    """the plane model stands at the airport with its stairs out and the front door open: the stairs go, the door is shut"""
    import bmesh; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    bpy.context.view_layer.update()
    for o in parts(h):
        nm={s.material.name for s in o.material_slots if s.material}; ins='DefaultWhite_interior.png' in nm; gls='transparentExt' in nm          # the inside panel of the open door goes, its window moves with it
        if not ('DefaultWhite' in nm or ins or gls): continue
        w=np.array([o.matrix_world@v.co for v in o.data.vertices])*(-1,-1,1)
        if w[:,1].min()>-1.95 or not len(o.data.edges): continue
        e=np.array([d.vertices[:] for d in o.data.edges]); k=np.unique((w*500).round().astype(int),axis=0,return_inverse=True)[1].ravel(); n=k.max()+1; c=connected_components(coo_matrix((np.ones(len(e)),(k[e[:,0]],k[e[:,1]])),shape=(n,n)))[1][k]; kill=np.zeros(len(w),bool); inv=o.matrix_world.to_3x3().inverted()
        for q in range(c.max()+1):
            m=c==q; a,b=w[m].min(0),w[m].max(0)
            if ins: kill|=m&(a[0]>-13.95 and b[0]<-12.7 and a[1]<-2.45)
            elif gls: [setattr(o.data.vertices[i],'co',o.data.vertices[i].co+inv@V((-1.06,.12,0))) for i in np.nonzero(m)[0]] if -13.7<a[0]<-13.4 and b[1]<-1.9 else None
            elif a[0]>-13.2 and b[0]<-11.4 and a[1]<-2.05 and b[1]<1.6: kill|=m
            elif -14.1<a[0]<-13.7 and b[0]<-12.6 and b[1]<-1.8 and a[2]<-3.4:                     # the door
                for i in np.nonzero(m)[0]: o.data.vertices[i].co+=inv@V((-1.07,-.20,0))
        if kill.any():
            bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.nonzero(kill)[0]],context='VERTS'); bm.to_mesh(o.data); bm.free(); print('stairs gone',o.name,int(kill.sum()))
def spinners(h):
    """the wheels and the big fans of the jet were one piece with the rest and stood still: now they are own parts that can turn. Gives [(object, middle, radius, axis)]"""
    import bmesh; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    bpy.context.view_layer.update(); I=h.matrix_world.inverted(); out=[]
    for o in list(parts(h)):
        T=I@o.matrix_world; w=np.array([T@v.co for v in o.data.vertices])
        if len(w)<400 or w[:,2].min()>-4.5: continue
        ed=np.array([d.vertices[:] for d in o.data.edges]); k=np.unique((w*500).round().astype(int),axis=0,return_inverse=True)[1].ravel(); n=k.max()+1; c=connected_components(coo_matrix((np.ones(len(ed)),(k[ed[:,0]],k[ed[:,1]])),shape=(n,n)))[1][k]; gone=np.zeros(len(w),bool)
        for q in range(c.max()+1):
            m=c==q; a,b=w[m].min(0),w[m].max(0); d=b-a
            if m.sum()>1000 and .7<d[0]<1.6 and abs(d[0]-d[2])<.02 and a[2]<-7.: ax='Y'
            elif m.sum()>400 and 3.4<a[0]<3.5 and d[0]<.2 and 1.4<d[2]<1.7: ax='X'
            else: continue
            if gone[m].any(): continue
            z=o.copy(); z.data=o.data.copy(); z.animation_data_clear(); link(z); bm=bmesh.new(); bm.from_mesh(z.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.nonzero(~m)[0]],context='VERTS'); bm.to_mesh(z.data); bm.free(); mid=V((a+b)/2)
            if 'custom_normal' in z.data.attributes: z.data.attributes.remove(z.data.attributes['custom_normal'])
            z.data.transform(Matrix.Translation(-mid)@T); z.data.shade_smooth(); z.data.set_sharp_from_angle(angle=rad(35)); z.parent=h; z.matrix_parent_inverse=Matrix(); z.matrix_basis=Matrix.Translation(mid); gone|=m; out.append((z,mid,d[2]/2,ax))
        if gone.any(): bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.nonzero(gone)[0]],context='VERTS'); bm.to_mesh(o.data); bm.free()
    print('turning parts',len(out),[(a,round(q,2)) for _,_,q,a in out]); return out
def poles(x0,x1,hh):
    """a real power line, far enough from the road for the wings of the jet: grey poles, two arms, insulators and hanging wires (bare poles with one arm looked like crosses on graves)"""
    w=mat('pole',(.15,.135,.12),.95); g=mat('insul',(.55,.60,.58),.2); b=mat('wire',(.03,.03,.032),.5,.6); Y=27.; X_=np.arange(x0,x1,42.); T=[(-1.05,8.75),(-.42,8.75),(.42,8.75),(1.05,8.75),(-.75,7.75),(.75,7.75)]; v=[]; f=[]
    for x in X_:
        z=hh(x,Y); cyl('pole',.15,9.8,(x,Y,z+4.4),w,r2=.105)
        for h,l in((8.55,2.5),(7.55,1.9)): box('arm',(.11,l,.13),(x+.12,Y,z+h),w); [box('stay',(.03,.85,.05),(x+.15,Y+q*.36,z+h-.33),w,rot=(q*-.75,0,0)) for q in(1,-1)]
        for q,h in T: cyl('ins',.045,.16,(x+.12,Y+q,z+h-.06),g,r2=.03)
    for q,h in T:
        for k in range(len(X_)-1):
            a,c=X_[k],X_[k+1]; za,zc=hh(a,Y)+h+.02,hh(c,Y)+h+.02; n=len(v)
            for i in range(13): u=i/12; z=za+(zc-za)*u-(.95+.12*q)*4*u*(1-u); v+=[(a+(c-a)*u+.12,Y+q+.016*math.cos(o),z+.016*math.sin(o)) for o in(0,2.094,4.189)]
            f+=[(n+i*3+m,n+i*3+(m+1)%3,n+i*3+3+(m+1)%3,n+i*3+3+m) for i in range(12) for m in range(3)]
    mesh('wires',v,f,b)
def timber(h):
    """the load of the model was smooth plastic beams: they go, three stacks of real trunks lie there now"""
    import bmesh; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    bpy.context.view_layer.update(); o=parts(h)[0]; I=h.matrix_world.inverted()@o.matrix_world; w=np.array([I@v.co for v in o.data.vertices]); e=np.array([d.vertices[:] for d in o.data.edges]); k=np.unique((w*1000).round().astype(int),axis=0,return_inverse=True)[1].ravel(); n=k.max()+1; c=connected_components(coo_matrix((np.ones(len(e)),(k[e[:,0]],k[e[:,1]])),shape=(n,n)))[1][k]; kill=np.zeros(len(w),bool)
    for q in range(c.max()+1):
        m=c==q; a,b=w[m].min(0),w[m].max(0)
        if b[0]-a[0]>10 and a[2]>1.5: kill|=m
    bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.nonzero(kill)[0]],context='VERTS'); bm.to_mesh(o.data); bm.free(); print('beams gone',int(kill.sum()))
    r=random.Random(12); O['load']=[]; st=mat('stake',(.05,.05,.055),.45,.8)
    for g,x in enumerate((-8.7,-3.25,2.2)):
        for i,(y,z) in enumerate(((-1.18,2.08),(-.40,2.06),(.38,2.09),(1.17,2.07),(-.80,2.74),(-.02,2.73),(.78,2.75),(-.42,3.40),(.37,3.41),(-.02,4.05))): q=empty('load'); q.parent=h; log_(.352+.026*r.random(),5.0+.35*r.random(),q,seed=40+g*10+i); place(q,(x+r.uniform(-.12,.12),y+r.uniform(-.03,.03),z+r.uniform(-.02,.03)),rz(pi/2+r.uniform(-.012,.012)+(pi if r.random()<.5 else 0))); O['load'].append((q,i))
        for d in(-1.5,1.5):
            box('bunk',(.16,3.3,.16),(x+d,0,1.62),st,parent=h)
            for y in(-1.66,1.66): box('stake',(.12,.09,2.3),(x+d,y,2.75),st,parent=h)
def smooth_(h,a=38):
    """round things of a model with hard flat faces get a round shine: double points go, only real edges stay sharp"""
    import bmesh
    for o in parts(h):
        me=o.data; bm=bmesh.new(); bm.from_mesh(me); n=len(bm.verts); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bm.to_mesh(me); print('smooth',o.name,n,'->',len(bm.verts)); bm.free()
        if 'custom_normal' in me.attributes: me.attributes.remove(me.attributes['custom_normal'])
        me.shade_smooth(); me.set_sharp_from_angle(angle=rad(a))
def photo(name,scale,sat=1.,val=1.,snow=None,k=1.):
    """real ground (Poly Haven, CC0) laid on a thing in its own space from three sides, scale = metres per picture. snow=(from,to): so much of it lies under snow"""
    m=mat('photo_'+name,(.1,.08,.06),.95); N,L=nodes(m); p=bsdf(m); tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeVectorMath'); mp.operation='SCALE'; mp.inputs['Scale'].default_value=k/scale; L.new(tc.outputs['Object'],mp.inputs[0])
    for f,cs in (('Diffuse','sRGB'),('nor_gl','Non-Color')):
        i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(A+f'ph/soil/{f}.jpg',check_existing=True); i.image.colorspace_settings.name=cs; i.projection='BOX'; i.projection_blend=.3; L.new(mp.outputs[0],i.inputs[0])
        if f=='Diffuse': hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=val; L.new(i.outputs[0],hs.inputs['Color']); L.new(hs.outputs[0],p.inputs['Base Color'])
        else: bw=N.new('ShaderNodeRGBToBW'); L.new(i.outputs[0],bw.inputs[0]); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=1.; bu.inputs['Distance'].default_value=.05/k; L.new(bw.outputs[0],bu.inputs['Height']); L.new(bu.outputs[0],p.inputs['Normal'])
    if snow:
        g=N.new('ShaderNodeNewGeometry'); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=1.7; nt.inputs['Detail'].default_value=7; nt.inputs['Roughness'].default_value=.66; L.new(g.outputs['Position'],nt.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value,mr.inputs[2].default_value=snow; L.new(nt.outputs[0],mr.inputs[0]); p2=N.new('ShaderNodeBsdfPrincipled'); snow_on(m,p2); sh=N.new('ShaderNodeMixShader'); ou=next(n for n in N if n.type=='OUTPUT_MATERIAL'); L.new(mr.outputs[0],sh.inputs[0]); L.new(p.outputs[0],sh.inputs[1]); L.new(p2.outputs[0],sh.inputs[2]); L.new(sh.outputs[0],ou.inputs[0])
    return m
def rails():
    """a real railway: rusty rails with a foot and a bright worn top, dark sleepers in gravel with snow, flush with the road where the cars drive over it"""
    ru=mat('rust',(.060,.036,.026),.85,.2); st=mat('railtop',(.62,.62,.64),.22,1.); ti=mat('sleeper',(.040,.030,.024),.95); gr=mat('groove',(.010,.010,.011),.9); pn=mat('panel',(.040,.040,.042),.8); g_=lambda y:.018+.125*sm((abs(y)-4.4)/5.); h_=lambda y:.10*sm((abs(y)-5.)/9.); top=lambda y:g_(y)+h_(y)
    Y=np.concatenate([np.linspace(-136,-16,30),np.linspace(-15.8,15.8,159),np.linspace(16,136,30)]); K=((-.036,0),(-.036,-.036),(-.010,-.052),(-.010,-.142),(-.070,-.156),(-.070,-.172),(.070,-.172),(.070,-.156),(.010,-.142),(.010,-.052),(.036,-.036),(.036,0)); n=len(K); r=random.Random(5)
    for q in (-.72,.72):
        mesh('rail',[(XC+q+a,y,top(y)+b) for y in Y for a,b in K],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(Y)-1) for j in range(n)],ru); mesh('railtop',[(XC+q+a,y,top(y)+.0025) for y in Y for a in (-.027,.027)],[(i*2,i*2+1,i*2+3,i*2+2) for i in range(len(Y)-1)],st)
        for a,b in ((-.085,-.036),(.036,.085)): mesh('groove',[(XC+q+a,-4.3,.006),(XC+q+b,-4.3,.006),(XC+q+b,4.3,.006),(XC+q+a,4.3,.006)],[(0,1,2,3)],gr)
    for a,b in ((-1.38,-.81),(-.63,.63),(.81,1.38)):
        for y in np.arange(-3.6,3.5,1.8): box('panel',(b-a,1.78,.02),(XC+(a+b)/2,y+.9,.001),pn)          # rubber plates between and beside the rails
    X_=np.concatenate([[-3.6,-3.1,-2.6,-2.2],np.linspace(-1.9,1.9,33),[2.2,2.6,3.1,3.6]]); bm=photo('ballast',1.7,.30,.95,snow=(.50,.60))
    for sg in (1,-1):
        ys=np.concatenate([np.linspace(4.0,30,175),np.linspace(30.6,136,120)]); v=[]
        for y in ys:
            z0=lp(-.02,top(y)-.158,sm((y-4.5)/1.3))
            for x in X_: d=abs(x); v.append((XC+x,sg*y,z0-(.55*((d-1.75)/1.85)**1.2 if d>1.75 else 0)+.030*noise.noise(V((x*2.6,sg*y*2.6,1.)))+.022*noise.noise(V((x*8,sg*y*8,4.)))))
        m=len(X_); mesh('bed',v,[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) if sg<0 else (i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(len(ys)-1) for j in range(m-1)],bm,smooth=True)
        for y in np.arange(5.3,90,.62): z=top(y)-.158; o=box('tie',(2.5+r.uniform(-.06,.06),.25,.20),(XC+r.uniform(-.03,.03),sg*(y+r.uniform(-.03,.03)),z-.062+r.uniform(-.012,.008)),ti); o.rotation_euler=(0,0,r.uniform(-.02,.02))
def clod(h,a,b,k):
    """the piece of ground that was torn out together with the house: earth with stones, roots that hang down, a crust of snow at the edge. k: one metre in the model's own measure"""
    c=(a+b)/2; sx,sy=(b[0]-a[0])*.56,(b[1]-a[1])*.58; r=random.Random(21); so=photo('soil',2.6,.92,.80,k=1/k); D_=2.5*k; NT,NR=230,96; q_=lambda x,y,z,s:noise.noise(V((x/k*s,y/k*s,z/k*s+3.)))
    def rim(t): e_=3.4; q=(abs(math.cos(t))**e_+abs(math.sin(t))**e_)**(-1/e_); return q*(1+.10*noise.noise(V((math.cos(t)*2.2,math.sin(t)*2.2,5.)))+.05*noise.noise(V((math.cos(t)*8,math.sin(t)*8,9.))))
    def under(u,t):
        R=rim(t)*u; x,y=c[0]+sx*R*math.cos(t),c[1]+sy*R*math.sin(t); z=-D_*(1-u**2.6)**.62*(.82+.42*q_(x,y,0,.42)); z+=(.55*q_(x,y,0,.62)+.26*q_(x,y,0,1.5)+.13*q_(x,y,0,3.4)+.06*q_(x,y,0,8.))*k*min(1,(1-u)*5+.18); return V((x,y,a[2]-.06*k+min(z,-.05*k*u)))
    v=[tuple(under(i/(NR-1),j/NT*2*pi)) for i in range(NR) for j in range(NT)]; o=mesh('clod',v,[(i*NT+j,(i+1)*NT+j,(i+1)*NT+(j+1)%NT,i*NT+(j+1)%NT) for i in range(NR-1) for j in range(NT)],so,smooth=True); o.parent=h
    sn=mat('crust',(.86,.89,.95),.8); w=[]; rows=((.80,.05),(.97,.16),(1.03,.10),(1.05,-.02),(1.02,-.10),(.96,-.12))
    for j in range(NT):
        t=j/NT*2*pi; R=rim(t); n1=noise.noise(V((math.cos(t)*5,math.sin(t)*5,2.))); n2=noise.noise(V((math.cos(t)*19,math.sin(t)*19,7.)))
        for u,z in rows: g=u+(.03*n1+.018*n2)*(u>.9); w.append((c[0]+sx*R*g*math.cos(t),c[1]+sy*R*g*math.sin(t),a[2]+(z*(1+.8*n1)-.06+.07*n2*(z<0))*k))
    m=len(rows); mesh('crust',w,[(j*m+i,((j+1)%NT)*m+i,((j+1)%NT)*m+i+1,j*m+i+1) for j in range(NT) for i in range(m-1)],sn,smooth=True).parent=h
    st=[rock(1.,1.25,mat(f'stone{i}',q,.9),400+i) for i,q in enumerate(((.16,.15,.14),(.10,.095,.09),(.22,.19,.16)))]
    for i in range(64): u=r.random()**.6*.93; o=st[i%3] if i<3 else link(st[i%3].copy()); o.parent=h; z=r.uniform(.07,.26)**1.15*k*1.25; o.location=under(u,r.uniform(0,2*pi))+V((0,0,.35*z)); o.scale=(z,z*r.uniform(.8,1.1),z*r.uniform(.8,1.1)); o.rotation_euler=(r.uniform(0,6),r.uniform(0,6),r.uniform(0,6))
    ro=mat('root',(.13,.085,.05),.9); v=[]; f=[]
    for i in range(46):                      # roots: they grow out of the earth, bend and get thinner
        u=r.random()**.5*.97; t=r.uniform(0,2*pi); p_=under(u,t); d=V((math.cos(t)*u*1.1,math.sin(t)*u*1.1,-.75-r.random()*.5)).normalized(); l_=r.uniform(.5,2.1)*k*(1.2 if u>.75 else .8); r0=r.uniform(.016,.050)*k; S_=11; p_=p_-d*.15*k
        for g in range(S_):
            w_=r0*(1-.86*g/(S_-1)); a1=d.cross(V((.3,.8,.1))).normalized(); a2=d.cross(a1); b_=len(v); v+=[tuple(p_+(a1*math.cos(n_/6*2*pi)+a2*math.sin(n_/6*2*pi))*w_) for n_ in range(6)]
            if g: f+=[(b_-6+n_,b_-6+(n_+1)%6,b_+(n_+1)%6,b_+n_) for n_ in range(6)]
            p_=p_+d*(l_/(S_-1)); d=(d+V((r.gauss(0,.26),r.gauss(0,.26),r.gauss(-.10,.20)))).normalized()
    mesh('roots',v,f,ro,smooth=True).parent=h
def build():
    global car,man,O,ang
    reset('belfast_sunset_puresky',.62,rad(-20),((.80,.52,.24),6.5,(1,.52,.24),1.2)); O={}; GLASS[0]=(.24,.28,.27); car=Car(); man=Driver(); ang=Angel(.55) if REP[0] else None; x0,x1=-80,X(93)+260; hh=field(x0,x1); forest(x0,x1,seed=9,dens=.22,near=16,far=60,hh=hh,skip=lambda x,y:X(61.2)-100<x<X(66.9)+75 and abs(y)<WING); mountains(x0-900,x1+1500,haze=(.55,.42,.45),hz=.30,h=330); flakes(-20,x1,n=9000,h=8,w=9); SOFTZ[0]=.45
    P=puffmat((.96,.87,.86),.85); fi=firemat(); sk=smokemat(); wood=mat('pole',(.07,.05,.035),.9); O['P']=P
    poles(x0,x1,hh)
    # the log truck and its logs
    O['truck']=load('7457a672',scale=1.); timber(O['truck']); tint(O['truck'],.50,.78); smooth_(O['truck']); O['log']=[]; r=random.Random(3)
    for i in range(11): h=empty('log'); a=.20+.07*r.random(); L_=3.8+1.2*r.random(); log_(a,L_,h,seed=i); O['log'].append((h,a,r.random(),r.random(),r.random()))
    O['tsnow']=Cloud(26,P,seed=4)
    xs_=np.linspace(0,1,40); ys_=np.linspace(-1,1,30); rx0=X(TM)+17.; prof=lambda u:1.25*sm(u/.80)*(1-sm((u-.86)/.14)); v=[(rx0+10.5-u*11.5,1.55+w*2.25*(1+.06*noise.noise(V((u*5,w,2.)))),prof(u)*(1-abs(w)**3.2)*(1+.12*noise.noise(V((u*7,w*4,5.))))-.03) for u in xs_ for w in ys_]; mesh('ramp',v,[(i*30+j,(i+1)*30+j,(i+1)*30+j+1,i*30+j+1) for i in range(39) for j in range(29)],snow_mat(),smooth=True)
    # the jet
    O['jet']=load('28e20104',scale=1.32,turn=pi,ground=False); shutdoor(O['jet']); O['spin']=spinners(O['jet'])
    if REP[0]: O['U']=touch.Under(O['truck']); O['UJ']=touch.Under(O['jet'])
    for m in bpy.data.materials:
        if m.name=='DefaultWhite' and m.node_tree:
            for n in m.node_tree.nodes:
                if n.type=='TEX_IMAGE': n.image=bpy.data.images.load(A+'lib/jet.png')
            bsdf(m).inputs['Roughness'].default_value=.3
    O['jsnow']=Cloud(34,P,seed=5)
    # railway and train
    red=mat('redl',(1,.05,.02),.4,Emission_Color=(1,.03,.01,1),Emission_Strength=8); wh=mat('sign',(.85,.85,.83),.5); O['lamp']=[]; axl=mat('blackm',(.02,.02,.022),.5); h_=lambda y:.10*sm((y-5.)/9.); rails()
    for o_ in bpy.data.objects:            # the snow lies lower along the track, so that rails and sleepers stay in sight from the road to the wood
        if o_.type=='MESH' and o_.name.startswith(('snowfield','field','snow')):
            for v_ in o_.data.vertices:
                d_=abs(v_.co.x-XC); a_=abs(v_.co.y)
                if d_<11 and 4.2<a_<136: v_.co.z=min(v_.co.z,h_(a_)-.16+3.2*sm((d_-3.0)/8.)**1.5) if d_>1.9 else min(v_.co.z,h_(a_)-.50)
    for y,x in ((-5.4,XC-3.4),(5.4,XC+3.4)):
        cyl('post',.06,3.4,(x,y,1.7),wh)
        for a in(.6,-.6): box('cross',(.03,1.5,.2),(x,y,3.2),wh,rot=(a,0,0))
        box('lampbar',(.05,.95,.07),(x,y,2.45),axl); sg=1 if x>XC else -1
        for q in(.32,-.32): cyl('plate',.20,.03,(x+.045*sg,y+q,2.45),axl,'X'); o=cyl('lamp',.12,.06,(x+.09*sg,y+q,2.45),red,'X'); O['lamp'].append((o,q)); cyl('hood',.135,.16,(x+.10*sg,y+q,2.50),axl,'X')
    O['train']=load('d89f7d5a',scale=1.12,turn=-pi/2); w=load('5c26a86f',size=12.2,turn=pi/2); O['wag']=[]; axle=mat('axle',(.03,.028,.026),.6,.3); wm=parts(w)[0].material_slots[0].material
    for i,(hu,sa,va) in enumerate(((.5,1.,.75),(.83,.9,.42),(.62,.75,.75),(.5,1.,.62))):
        g=copy(w,f'wag{i}'); m=wm.copy(); N,L=nodes(m); k=bsdf(m).inputs['Base Color']; hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Hue'].default_value=hu; hs.inputs['Saturation'].default_value=sa; hs.inputs['Value'].default_value=va
        if k.is_linked: L.new(k.links[0].from_socket,hs.inputs['Color'])
        else: hs.inputs['Color'].default_value=k.default_value
        L.new(hs.outputs[0],k)
        for o_ in g.children_recursive:
            if o_.type=='MESH': o_.data=o_.data.copy(); o_.data.materials[0]=m
        box('frame',(2.2,11.9,.30),(0,0,-.14),axle,parent=g)
        for y in(-4.6,-3.0,3.0,4.6):
            for q in(-.72,.72): cyl('wheel',.44,.14,(q,y,-.55),axle,'X',parent=g)
        for y in(-6.1,6.1): cyl('buffer',.12,.5,(0,y,-.1),axle,'Y',parent=g)
        O['wag'].append(g)
    place(w,(0,0,-60)); show(w,False); O['plow']=Cloud(18,P,seed=9); O['skid']=Cloud(16,P,seed=10); O['steam']=Cloud(30,puffmat((.93,.93,.96),.9),seed=6); O['tr2']=Cloud(16,P,seed=8)
    # meteors
    lava=lavamat()
    if REP[0]: O['slap']={i:(Cloud(10,fi,seed=900+i),Chunks(24,[mat('rock3',(.05,.045,.045),.95),lava],(.03,.13),seed=910+i)) for i in HITM}
    O['met']=[]; bits=[mat('rock',(.05,.045,.045),.95),mat('rock2',(.12,.11,.11),.9),lava]
    for i,(T,s) in enumerate(MET):
        o=meteor(.78,lava,700+i)
        dx=(6.5,3.8,7.5,2.6)[i%4]; at=(X(T)+dx,LANE+pathy(T+dx/SP)-0+s*2.35,0); O['met'].append((o,T,at,V((-.35,s*.55,1)).normalized(),Cloud(9,fi,seed=40+i),Cloud(12,sk,seed=60+i),Blast(T,(at[0],at[1]+s*.55,at[2]),fi,sk,P,bits,1.15,seed=80+i)))
    # small things that float in the car when it hangs in the beam: candy canes, a present, a paper cup, a gingerbread man
    cw=mat('cane',(.92,.90,.88),.25); N,L=nodes(cw); tc=N.new('ShaderNodeTexCoord'); wv=N.new('ShaderNodeTexWave'); wv.bands_direction='DIAGONAL'; wv.inputs['Scale'].default_value=9.; L.new(tc.outputs['Object'],wv.inputs['Vector']); cr=N.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation='CONSTANT'; cr.color_ramp.elements[0].color=(.90,.88,.86,1); cr.color_ramp.elements[1].position=.5; cr.color_ramp.elements[1].color=(.62,.012,.018,1); L.new(wv.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],bsdf(cw).inputs['Base Color'])
    def cane(h):
        pts=[(0,0,z) for z in np.linspace(-.085,.03,8)]+[(.028-.028*math.cos(a),0,.03+.028*math.sin(a)) for a in np.linspace(.2,pi*1.12,16)]; v=[];f=[]
        for i,p in enumerate(pts):
            d=(V(pts[min(i+1,len(pts)-1)])-V(pts[max(i-1,0)])).normalized(); u=V((0,1,0)); w_=d.cross(u); v+=[tuple(V(p)+.0078*(math.cos(a)*u+math.sin(a)*w_)) for a in np.arange(20)*2*pi/20]
        n=20; f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pts)-1) for j in range(n)]+[tuple(range(n))[::-1],tuple(range((len(pts)-1)*n,len(pts)*n))]; mesh('cane',v,f,cw,smooth=True).parent=h
    O['fl']=[]; gr=mat('gift',(.02,.22,.06),.35); go=mat('ribbon',(.85,.55,.10),.25,.8); pc_=mat('cup',(.86,.84,.80),.6); rc=mat('cupred',(.60,.02,.02),.28); gr2=mat('gift2',(.55,.02,.03),.35)
    for g_,c_ in ((gr,(.02,.20,.06,1)),(gr2,(.50,.015,.025,1))):         # printed paper: small golden dots
        N,L=nodes(g_); tc=N.new('ShaderNodeTexCoord'); vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=62.; vo.inputs['Randomness'].default_value=.35; L.new(tc.outputs['Object'],vo.inputs['Vector']); cr=N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.20; cr.color_ramp.elements[0].color=(.88,.66,.24,1); cr.color_ramp.elements[1].position=.25; cr.color_ramp.elements[1].color=c_; L.new(vo.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],bsdf(g_).inputs['Base Color'])
   
    for i,(p,k) in enumerate((((.20,-.02,1.22),0),((.05,-.20,1.12),1),((.16,.02,1.03),2),((-.42,.02,1.24),0),((-.35,-.22,1.08),1),((.30,.62,1.20),0))):
        h=empty('float'); O['fl'].append((h,p,1.))
        if k==0: cane(h)
        elif k==1:
            b_=box('g',(.085,.085,.065),(0,0,0),gr if i==1 else gr2,parent=h); bv=b_.modifiers.new('b','BEVEL'); bv.width=.0032; bv.segments=3; b_.data.shade_smooth()          # a soft edge, printed paper, a real bow with two loops
            for q in (1,-1):
                bpy.ops.mesh.primitive_torus_add(major_radius=.0125,minor_radius=.0034,major_segments=22,minor_segments=8); u_=bpy.context.object; u_.data.shade_smooth(); u_.data.materials.append(go); u_.parent=h; u_.location=(q*.0125,0,.042); u_.scale=(1.15,.62,1.9); u_.rotation_euler=(pi/2,0,0)
            if 1: box('g',(.087,.016,.067),(0,0,0),go,parent=h); box('g',(.016,.087,.067),(0,0,0),go,parent=h); cyl('knot',.0052,.009,(0,0,.036),go,parent=h)
        else:                                                             # a mug of hot chocolate with cream: its handle, its rim and what is in it tell what it is
            N_=26; pr=[(.0,-.045),(.034,-.045),(.037,-.041),(.037,.045),(.0355,.047),(.034,.045),(.0335,.030),(.0,.030)]; mesh('mug',[(q*math.cos(a),q*math.sin(a),z) for q,z in pr for a in np.arange(N_)*2*pi/N_],[(j*N_+n_,j*N_+(n_+1)%N_,(j+1)*N_+(n_+1)%N_,(j+1)*N_+n_) for j in range(len(pr)-1) for n_ in range(N_)],rc,smooth=True).parent=h
            bpy.ops.mesh.primitive_torus_add(major_radius=.021,minor_radius=.0052,major_segments=26,minor_segments=10); u_=bpy.context.object; u_.data.shade_smooth(); u_.data.materials.append(rc); u_.parent=h; u_.location=(.043,0,0); u_.rotation_euler=(pi/2,0,0); cyl('choc',.0337,.004,(0,0,.034),mat('choc',(.055,.020,.010),.25),parent=h)
            for z,y,s_ in ((.041,0,.022),(.052,.004,.015),(.061,-.002,.008)): bpy.ops.mesh.primitive_uv_sphere_add(radius=s_,segments=18,ring_count=10); u_=bpy.context.object; u_.data.shade_smooth(); u_.data.materials.append(pc_); u_.parent=h; u_.location=(0,y,z); u_.scale=(1,1,.62)
            ch=bpy.data.materials['choc']; wh=mat('mugband',(.88,.86,.82),.35)
            for z in (-.026,.022): bpy.ops.mesh.primitive_torus_add(major_radius=.0358,minor_radius=.0017,major_segments=40,minor_segments=8); u_=bpy.context.object; u_.data.shade_smooth(); u_.data.materials.append(wh); u_.parent=h; u_.location=(0,0,z)
            for x_,y_,z_,r_,m_ in ((.018,.012,.082,.0088,ch),(-.020,.006,.097,.0060,ch),(.004,-.024,.106,.0042,ch),(.030,-.010,.112,.0030,ch),(-.012,.022,.079,.0036,ch)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r_,segments=18,ring_count=12); u_=bpy.context.object; u_.data.shade_smooth(); u_.data.materials.append(m_); u_.parent=h; u_.location=(x_,y_,z_); u_.scale=(1,1,1.25)
            for x_,y_,z_,a_ in ((-.026,-.014,.080,.7),(.012,.030,.104,1.9),(.032,.012,.088,2.6)): o_=cyl('marsh',.0085,.013,(x_,y_,z_),pc_,'Z',parent=h); o_.rotation_euler=(a_,a_*.6,0); bv=o_.modifiers.new('b','BEVEL'); bv.width=.003; bv.segments=3; o_.data.shade_smooth()
    # the UFO
    O['ufo']=load('3e10fb1b',scale=.027,kill=('beam','Beam')); bpy.context.view_layer.update(); ub=np.array([O['ufo'].matrix_world.inverted()@(o.matrix_world@v.co) for o in parts(O['ufo']) for v in o.data.vertices]); print('UFO',ub.min(0).round(2),ub.max(0).round(2)); O['ur']=float(np.hypot(ub[:,0],ub[:,1]).max()); rim=ub[np.hypot(ub[:,0],ub[:,1])>O['ur']*.95][:,2].mean(); O['ul']=[]
    for i in range(18): m=mat('ulamp',(.9,1,.8),.3,Emission_Color=((.10,1,.35,1) if i%2 else (1,.42,.06,1)),Emission_Strength=9.); bpy.ops.mesh.primitive_uv_sphere_add(radius=.15,segments=12,ring_count=8); o=bpy.context.object; o.data.materials.append(m); o.parent=O['ufo']; o.location=(O['ur']*.975*math.cos(i/18*2*pi),O['ur']*.975*math.sin(i/18*2*pi),rim); O['ul'].append(o)
    b=cyl('beam',3.6,16,(0,0,0),bpy.data.materials.new('beam'),n=48,r2=1.7); nolid(b); O['beam']=b; m=b.data.materials[0]; m.use_nodes=True; N,L=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(.30,1,.55,1); em.inputs[1].default_value=1.5; tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); tc=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sx.inputs[0]); mr=N.new('ShaderNodeMapRange'); L.new(sx.outputs[2],mr.inputs[0]); mr.inputs[1].default_value=-5.1; mr.inputs[2].default_value=8; mr.inputs[3].default_value=.0; mr.inputs[4].default_value=.62; lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=N.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1.; L.new(lw.outputs['Facing'],iv.inputs[1]); pw=N.new('ShaderNodeMath'); pw.operation='POWER'; L.new(iv.outputs[0],pw.inputs[0]); pw.inputs[1].default_value=1.8; ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=.8; ns.inputs['Detail'].default_value=4; sv=N.new('ShaderNodeVectorMath'); sv.operation='MULTIPLY'; sv.inputs[1].default_value=(1,1,.12); L.new(tc.outputs['Object'],sv.inputs[0]); L.new(sv.outputs[0],ns.inputs['Vector']); nr=N.new('ShaderNodeMapRange'); L.new(ns.outputs[0],nr.inputs[0]); nr.inputs[1].default_value=.3; nr.inputs[2].default_value=.7; nr.inputs[3].default_value=.55; m1=N.new('ShaderNodeMath'); m1.operation='MULTIPLY'; L.new(mr.outputs[0],m1.inputs[0]); L.new(pw.outputs[0],m1.inputs[1]); m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; L.new(m1.outputs[0],m2.inputs[0]); L.new(nr.outputs[0],m2.inputs[1]); L.new(m2.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],ou.inputs[0]); b.visible_shadow=False
    l=bpy.data.lights.new('ub','SPOT'); l.energy=42000; l.color=(.30,1,.52); l.spot_size=rad(36); l.spot_blend=.7; O['ulight']=link(bpy.data.objects.new('ub',l)); O['ulight'].visible_camera=False
    # in the car, inside the beam: green light from above through the windows and green air outside
    g=cyl('greenair',3.0,8.,(0,0,0),bpy.data.materials.new('greenair'),n=64); nolid(g); O['gair']=g; m=g.data.materials[0]; m.use_nodes=True; N,L=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(.16,1,.42,1); em.inputs[1].default_value=.62; tr=N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.34,.92,.52,1); mx=N.new('ShaderNodeMixShader'); tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(2.2,2.2,.16); L.new(tc.outputs['Object'],mp.inputs[0]); ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.; ns.inputs['Detail'].default_value=4; L.new(mp.outputs[0],ns.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); L.new(ns.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=.36; mr.inputs[2].default_value=.68; mr.inputs[3].default_value=.20; mr.inputs[4].default_value=.52; L.new(mr.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],ou.inputs[0]); g.visible_shadow=g.visible_diffuse=False
    O['gl']=[]
    for q,to,z,w in (((1.75,.25,2.35),(-.1,.36,.95),1.3,190),((-.15,2.1,2.3),(-.1,.36,1.0),1.0,260),((-.2,-2.2,2.3),(-.3,-.36,.8),1.0,300)):
        l=bpy.data.lights.new('ug','AREA'); l.size=z; l.energy=w; l.color=(.24,1,.46); o=link(bpy.data.objects.new('ug',l)); o.visible_camera=o.visible_glossy=False; O['gl'].append((o,V(q),(V(to)-V(q)).to_track_quat('-Z','Y').to_matrix()))
    O['ulight'].visible_glossy=False; O['drop']=Cloud(14,P,seed=33); O['up']=Chunks(90,[mat('uplump',(.86,.89,.95),.8)],(.012,.065),seed=61,lump=True); twister()
def nolid(o):
    """an open tube: the beam showed a hard plate at its top"""
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if len(f.verts)>4],context='FACES_ONLY'); bm.to_mesh(o.data); bm.free()
def twister():
    # it chases him from 83.9 on: a house, a tractor, a bathtub, a piano and five cows fly around in it
    TW['fun'],TW['turn']=funnel(r0=1.7,r1=24.,col=(.20,.205,.235),glow=.05,n=96,m_=90,layers=((1.,2.6,.62),(1.35,1.9,.34),(.66,3.6,.70)),rag=.24,edge=(.35,.92)); TW['dust']=Cloud(56,puffmat((.80,.80,.86),.62),seed=110); TW['deb']=Cloud(0,[bpy.data.materials.new('x')]) ; r=random.Random(8); dm=[mat('deb',(.10,.07,.05),.9),mat('deb2',(.35,.35,.36),.8),mat('deb3',(.30,.05,.04),.8)]
    TW['bits']=[(box('bit',(r.uniform(.05,.12),r.uniform(.1,.35),r.uniform(.3,1.6)),(0,0,-9),r.choice(dm)),r.uniform(.6,15),r.uniform(1.2,2.3),r.random()*6.28,r.uniform(.8,1.3)) for _ in range(24)]
    # model, size, height in the storm, radius, speed around, start angle
    TW['o']=[(load(u,size=sz,ground=False,kill=k),hh,rr,sp,ph,i) for i,(u,sz,hh,rr,sp,ph,k) in enumerate((('b8375c5e',10.5,15.6,9.8,.75,.4,()),('278fc1e0',5.2,6.6,7.6,1.0,2.6,()),('3350f810',1.75,4.6,4.62,1.64,1.48,()),('fe9bd661',1.9,6.6,7.8,1.58,.64,()),('5a0d2e4d',1.6,3.4,4.24,1.85,5.41,()),('f537e142',1.95,8.8,3.6,1.12,.24,())))]
    h=TW['o'][0][0]; bpy.context.view_layer.update(); I=h.matrix_world.inverted(); w=np.array([I@(o.matrix_world@v.co) for o in parts(h) for v in o.data.vertices]); a,b=w.min(0),w.max(0); c_=(a+b)/2; wd=mat('joist',(.16,.10,.06),.9); k_=1/h.scale[0]
    for i in range(7): box('joist',((b[0]-a[0])*.96,.20*k_,.26*k_),(c_[0],a[1]+(b[1]-a[1])*(.08+.14*i),a[2]-.10*k_),wd,parent=h)
    clod(h,a,b,k_)
    for i in range(3): x_,y_=a[0]+(b[0]-a[0])*(.25+.25*i),c_[1]+(b[1]-a[1])*.3*math.sin(i*2.); cyl('pipe',.055*k_,1.6*k_,(x_,y_,a[2]-2.7*k_),mat('pipe',(.35,.34,.33),.4,.8) if i==0 else bpy.data.materials['pipe'],parent=h).rotation_euler=(.25*math.sin(i*3.),.3*math.cos(i*2.),0)
    TW['cow']=[(Beast('Cow_Black_01' if i%2 else 'Cow_Brown_01','cow'),2.4+1.25*i,*((3.6,1.30,.95),(7.2,1.14,3.96),(6.13,1.27,4.96),(8.8,1.24,4.58),(9.47,1.23,5.89))[i]) for i in range(5)]          # radius, speed, start: searched so that no two of them ever touch (a cow flew through the tractor)
TW={}
def storm(t,cam,c):
    on=c.k.get('storm',t>78.099995); q=t-83.9; x=X(t)+keys(t,(83.9,-26.),(86.0,-12.5),(92.5,-10.5)); y=LANE+2.0*math.sin(t*1.1); h=TW['fun']; place(h,(x,y,-.2),rx(.05*math.sin(t*1.7))@ry(.08+.05*math.sin(t*1.3))@rz(-t*1.1)); show(h,on); TW['turn'](t)
    def dust(i,qq,s):
        u=(t*(.8+.4*s[1])+s[0])%1; a=-t*2.9+i*2.4+u*1.5; w=2.2+(9.5 if i%3 else 5.)*u; return (x+w*math.cos(a),y+w*math.sin(a),.3+(2.6 if i%3 else 8.5)*u*(.3+.7*s[2])),1.1+3.4*u,.80*(1-u)*cl(u*6)
    TW['dust'].set(1 if on else -1,cam,dust)
    for o,hh,w,ph,rr in TW['bits']: a=-t*w*1.9+ph; r=(2.2+hh*.42)*rr; z=hh+1.2*math.sin(t*.9+ph); place(o,(x+r*math.cos(a),y+r*math.sin(a),z) if on else (0,0,-9),rz(a)@rx(t*5*rr)@ry(t*3.3+ph))
    for m,hh,rr,sp,ph,i in TW['o']:
        a=-(t-84)*sp*1.35+ph; z=hh+1.0*math.sin(t*1.3+i*2); p=V((x+rr*math.cos(a),y+rr*math.sin(a),z)); R=rz(a*1.2)@rx(.35*math.sin(t*1.1+i)+(t*1.3 if i>1 else .25))@ry(.4*math.sin(t*.9+i*1.7)); place(m,p,R); show(m,on)
    for i,(w,hh,rr,sp,ph) in enumerate(TW['cow']):
        a=-(t-84)*sp*1.35+ph; p=V((x+rr*math.cos(a),y+rr*math.sin(a),hh+.8*math.sin(t*1.6+i*2))); R=rz(a-pi/2)@rx(.8*math.sin(t*.8+i*1.3))@ry(.7*math.sin(t*1.0+i)-t*.6*(i%2))
        if i==0 and c.k.get('cowin'): k=t-89.4; p=car.at((lp(-4.2,-2.2,e(k,0,1.9)),-1.95-.10*math.sin(t*2.1),.40+.07*math.sin(t*1.7))); R=rz(.30+.10*math.sin(t*1.3))@rx(.16*math.sin(t*1.1))@ry(.10*math.sin(t*1.9)-.06)
        if i==2 and c.k.get('cowup'): k=t-81.2; p=car.at((-1.15+.12*math.sin(t*1.1),3.05,.0+.22*k+.08*math.sin(t*2.2))); R=car.MR@rz(-pi/2-.05+.2*math.sin(t*1.2))@rx(.22*math.sin(t*1.5))@ry(-.12+.15*math.sin(t*1.8)); w.set(t,p,R,kick=1.,sp=7,seed=3,look=(.3,.1)); show(w.root,True); continue
        w.set(t,p,R,kick=1.,sp=8+i*.7,seed=i*3,look=((.95,.05) if i==0 and c.k.get('cowin') else (0,0))); show(w.root,on)
def pathy(t):
    """he steers with the music: that is what saves him from the meteors"""
    k=e(t,69.4,70.2)*(1-e(t,77.6,78.3)); return -k*1.45*math.cos((t-MET[0][0])/HB*pi/2)
TUP={}
def rush(f):
    """way of the camera in the memory of the plane"""
    k=sm((f-168.58)/.66); A,M,B_=V((19.5-1.6*(f-168.22),-9.4,1.9)),V((8.,-2.3,1.15)),V((.95-.62*max(0,f-169.1),-2.60+.10*max(0,f-169.1),1.35)); return A*(1-k)**2+M*(2*k*(1-k))+B_*k*k
def tup(t):
    """in the memory the truck lies on his hands: so much higher (or lower) than in the first film. Smooth: gaps between cab, ladders and logs do not make it jump"""
    if not TUP:
        q=np.arange(TM-.45,TM+.55,.01); z=[]
        for u in q: v=[O['U'].low(*tpose(u,1.05),X(u)-.13,LANE+.05+.30*s_,.16) for s_ in (1,0,-1)]; v=[x for x in v if x is not None]; z.append(min(v) if v else 99.)
        z=np.array(z); m=np.array([z[max(0,k-5):k+6].min() for k in range(len(z))]); m[m>90]=np.interp(q[m>90],q[m<90],m[m<90]); g=np.exp(-(np.arange(-12,13)/4.)**2/2); g/=g.sum(); TUP['t']=q; TUP['u']=1.05-(np.convolve(np.pad(m,12,mode='edge'),g,'valid')-ROOF-2.02)
    return float(np.interp(t,TUP['t'],TUP['u']))
def tpose(t,up=0.):
    q=t-TM; k=cl((q+.85)/1.7); z=2.62+(.13+2.35*max(0,1-(q/.85)**2)+1.0*(1-cl((q+.85)/.85)) if abs(q)<.85 else 1.13*sm((q+1.33)/.48) if q<0 else 0); roll=2*pi*sm(k); y=keys(t,(TM-2.2,1.95),(TM-.95,1.45),(TM-.2,-1.9),(TM+.9,-1.2),(TM+2.4,2.0)); R=rz(pi+.10*math.sin((t-TM)*5)*(abs(q)<2.2))@ry(-.13*e(q,-1.3,-1.0)*(1-e(q,-.75,-.1)))@rx(roll+.05*math.sin(t*9)*(q>.85)*math.exp(-(q-.85)*2)); return V((X(TM)-20*q,y,z+up))-R@V((0,0,2.62)),R
def truck(t,cam,up=0.):
    q=t-TM; p,R=tpose(t,up); h=O['truck']; place(h,p,R); show(h,q>-6 and q<5)
    for l,i in O['load']: show(l,q>-6 and q<(5 if i<4 else .30+(9-i)*.10))
    for j,(l,a,r1,r2,r3) in enumerate(O['log']):
        # logs fall out and hop towards him, one on every beat, always just over the roof or just beside it
        T=TM+.9+j*.263; d=t-T; hop=3.05 if j%2==0 else .9; yy=(LANE+(r1-.5)*.8) if j%2==0 else (LANE+(3.8 if j%4==1 else -3.7)); per=.62+.1*r2; ph=((d/per)+.5)%1; hop*=cl(1.9-d*.45) if d>0 else 1; zz=a+hop*4*ph*(1-ph)*(1 if abs(d)<per/2 else .45); x=X(T)+(-7.5)*d; b_=math.exp(-((x-cam[0])/2.6)**2)*cl(2.5-abs(yy-cam[1])*.3); zz+=b_*max(0,cam[2]+1.75-zz); on=t>TM-.05 and d<9; k=cl((t-TM)/.5); place(l,(x,yy,lp(5.6,zz,k)) if on else (0,0,-9),rz((r2-.5)*.9+d*1.3*(r3-.5))@rx((r3-.5)*.5)@ry(-d*7))
    O['tsnow'].set(q+.9,cam,spray((X(TM)+15.5,1.5,.5),v=5,up=2.4,size=(.4,2.3),life=1.5,drift=(-14,0,0))) if q<.8 else O['tsnow'].set(q-.86,cam,spray((X(TM)-17,-1.2,0),v=7,up=3.0,size=(.6,2.8),life=1.8,drift=(-9,0,0)))
JUP=.45                                     # in the memory there is just room for him under the belly
def jpose(t,up=0.):
    q=t-PL; x=X(t)+keys(t,(PL-4.2,-150.),(PL-1.6,-30.),(PL,-1.5),(PL+1.5,17.),(PL+4,95.)); z=keys(t,(PL-4.2,40.),(PL-1.5,8.9),(PL-.6,7.52),(PL+.7,7.50),(PL+1.5,7.42),(PL+3,7.40))+up; return V((x,LANE+.25*math.sin(t*1.3)+NOSE*(1-e(t,PL-.62,PL+.10)),z)),ry(-.055*(1-e(t,PL-1.4,PL-.2))*1.6-.02*math.sin(t*3))@rx(.035*math.sin(t*2.1)+.02*nz(t,70,3))
def jet(t,cam,c,up=0.):
    q=t-PL; h=O['jet']; W_=jpose(t,up); x=W_[0].x; place(h,*W_); show(h,-5<q<5 and not c.k.get('nojet'))
    for z,mid,r_,ax in O['spin']: place(z,mid,rx(t*61.) if ax=='X' else ry((x/r_)%(2*pi*1000)))
    O['jsnow'].set(1 if -2.4<q<3 else -1,cam,lambda i,qq,s:((x-9-((t*1.4+s[0])%1)*16,LANE+(7.4 if i%2 else -7.4)+s[4]*(1.5+3*((t*1.4+s[0])%1)),.3+((t*1.4+s[0])%1)*2.6*s[1]),.8+2.6*((t*1.4+s[0])%1),.7*(1-((t*1.4+s[0])%1))*cl(((t*1.4+s[0])%1)*6)*cl((q+2.4)*1.5)*cl((3-q))))
def train(t,cam):
    v=34.; y=(t-TT)*v; tr=O['train']; place(tr,(XC,-y+(-8.6)*-1-1.2,.10),rz(.004*math.sin(t*9))); on=TT-3.4<t<TT+9; show(tr,on); y0=-y+8.6-1.2
    for i,w in enumerate(O['wag']): place(w,(XC,y0+14.8+i*12.9,1.30+.02*math.sin(t*11+i)),ry(.010*math.sin(t*7+i*2))); show(w,on)
    O['plow'].set(1 if on else -1,cam,lambda i,qq,s:((XC+(1.2+4.2*((t*1.9+s[0])%1))*(1 if i%2 else -1),-y+6.+((t*1.9+s[0])%1)*9.*0-3.*s[2]+((t*1.9+s[0])%1)*6,.4+2.0*((t*1.9+s[0])%1)*s[1]),.5+1.9*((t*1.9+s[0])%1),.8*(1-((t*1.9+s[0])%1))*sm((abs(-y+6)-5)/8)))
    for o,q in O['lamp']: o.hide_render=False; place(o,o.location if False else o.location,None,1. if (math.sin(t*12)>0)==(q>0) else .25)
    O['steam'].set(1 if on else -1,cam,lambda i,qq,s:((XC+s[4]*.7*(1+3*((t*.8+s[0])%1)),y0-6.9+((t*.8+s[0])%1)*21,4.9+((t*.8+s[0])%1)*(2.4+2.4*s[1])),.55+2.7*((t*.8+s[0])%1),.85*(1-((t*.8+s[0])%1))**.8*cl(((t*.8+s[0])%1)*9)))
    O['tr2'].set(t-TT+.15,cam,spray((XC,-1.,0),v=6,up=1.6,size=(.5,2.0),life=1.6,drift=(1,-9,0)))
HITM={4:.165,5:.165}              # in the memory he hits these two away, so many seconds before they land
MEMO=(159.68,162.30,71.238,72.105); tfilm=lambda q:MEMO[0]+(q-MEMO[2])*(MEMO[1]-MEMO[0])/(MEMO[3]-MEMO[2])          # memory of the meteors: film seconds and seconds in this set
def block(i):
    """where and how the angel meets meteor i: (second, middle of the stone, direction it comes from, direction back from the landing place)"""
    o,T,at,d=O['met'][i][:4]; s=MET[i][1]; Tc=T-HITM[i]; C=V((X(Tc)+.18,LANE+pathy(Tc)+s*1.34,ROOF+2.90)); return Tc,C,V((-.62,s*.62,.80)).normalized(),(C-V(at)).normalized()
def meteors(t,cam,rep=False):
    for i,(o,T,at,d,tr,tk,b) in enumerate(O['met']):
        q=t-T; k=-min(q,.045); on=-1.6<q<.045; fd=1-cl(q/.034); p=V(at)+d*(k*46)          # for one more picture it goes on into the ground: when it vanished at the surface the motion blur drew a square curtain
        if rep and i in HITM:
            Tc,C,u,w_=block(i); fl,ch=O['slap'][i]; k2=t-Tc
            p,d=(C+u*46*(Tc-t),u) if t<Tc else (C.lerp(V(at),cl(k2/HITM[i])),w_)
            fl.set(k2 if 0<=k2<.34 else -1,cam,spray(tuple(C),v=13.,up=1.6,size=(.22,1.05),life=.34,drift=(16,0,0)) if 0<=k2<.34 else (lambda i,q,s:((0,0,-300),.1,0))); ch.set(k2 if 0<=k2<.6 else -1,tuple(C) if 0<=k2<.6 else (0,0,0),v=7.,up=4.,drift=(17,MET[i][1]*3.,0),floor=.05)
        place(o,p if on else (at[0],at[1],-9),rz(q*6)@rx(q*7+i)); 
        tr.set(1 if on else -1,cam,lambda j,qq,s:(p+d*(.35+j*.62)+V((s[4]*.12*j*.4,(s[1]-.5)*.2*j*.4,0)),.78-.045*j,.95*(1-j/9.5)*fd)); o0,d0=(V(at)+d*(k*46),d) if not (rep and i in HITM) else (C+u*46*max(0,Tc-t),u); tk.set(1 if -1.6<q<1.4 else -1,cam,lambda j,qq,s:(o0+d0*(5+j*2.1+s[0])+V((s[4]*.5,(s[1]-.5)*.8,0)),.8+.16*j,.55*(1-j/12.5)*cl(1-max(q,0)/1.3))); b.set(t,cam)
H0=12.6
NB=[False]
def ufo(t,cam):
    q=t-UF; h=O['ufo']; on=77.5<t<87; x=X(t)+keys(t,(77.6,60.),(79.0,0.),(83.0,0.),(84.4,30.),(85.4,160.)); z=keys(t,(77.6,40.),(79.0,0.),(83.0,0.),(84.0,8.),(85.4,60.)); place(h,(x,LANE+.15*math.sin(t*2.2),z+H0),ry(.34+.05*math.cos(t*2.3))@rx(.18+.05*math.sin(t*2.7))@rz(t*1.4)); show(h,on)
    bz=z+H0; bk=cl((t-78.9)*4)*cl((82.75-t)*8); place(O['beam'],(x,LANE,bz-7.6) if bk>.01 and not NB[0] else (0,0,-60),None,(max(bk,.01),max(bk,.01),1)); place(O['ulight'],(x,LANE,bz-.5+(9. if NB[0] else 0)) if bk>.01 else (0,0,-60),rz(0))
    for i,o in enumerate(O['ul']): place(o,o.location,None,1.25 if (i-int(t*14))%6<2 else .55)
    # snow lumps from the road float up around the car in the light
    for i,(o,(a,b_,c_,ax,w)) in enumerate(zip(O['up'].o,O['up'].p)):
        u=((t-79.2)*(.16+.12*b_)+c_)%1; rr=1.6+1.7*((i*.618)%1); rise=max(0,t-79.1)*2.4; h=u*min(rise,8.2); up=bk>.5 and t<82.62; hh=h if up else max(-2.,h-4.9*max(0,t-82.62)**2); place(o,(x+rr*math.cos(a+t*.8),LANE+rr*.9*math.sin(a+t*.8),hh+.05) if 79.1<t<83.6 else (0,0,-30),Matrix.Rotation(t*w*.35,3,ax))
    O['drop'].set(t-83.02,cam,spray((X(83.02),LANE,0),v=6.5,up=1.5,size=(.4,1.7),life=1.2,drift=(9,0,0)))
def lift(t): return keys(t,(79.3,0.),(80.4,2.4),(82.3,3.1),(82.62,2.95))*(1 if t<82.62 else max(0,1-((t-82.62)/.40)**2))+(.28*abs(math.sin((t-83.02)*9))*math.exp(-(t-83.02)*5) if t>83.02 else 0)
def pose(t,c,ft):
    cars(t,c,ft); C=c.cam(t,ft)['p']; show(car.o['B_glass'],not c.k.get('inside'))
    NB[0]=bool(c.k.get('nobeam')); r=c.k.get('rep'); truck(t,C,tup(t) if r=='truck' else 0.); jet(t,C,c,JUP if r=='jet' else 0.); train(t,C); meteors(t,C,r=='met'); ufo(t,C); storm(t,C,c); angel(t,c,ft)
def angel(t,c,ft):
    r=c.k.get('rep')
    if not ang: return
    if r=='truck': u_=tup(t); hz=[O['U'].soft(lambda q:tpose(q,u_),t,lambda q:X(q)-.13,lambda q:LANE+.05+.30*s_,w=.03,none=ROOF+2.05)-ROOF for s_ in (1,-1)]; hz=[min(q,2.13) for q in hz]; hold(ang,ft,car,at=(-.25,.05),load=1.0,hs=hz,wing=(.05,-.35+.24*math.sin(ft*9),.72+.2*math.sin(ft*9-.3)))
    elif r=='jet':                          # rays straight up from his hands and feet to the moving metal: palms and soles lie on it
        q_=[('hand',1),('hand',-1),('foot',1),('foot',-1)]; h_=touch.skinray(parts(O['jet']),[(X(t)+(-.38 if n=='foot' else -.87),LANE+s_*(.17 if n=='foot' else .34),ROOF+.12) for n,s_ in q_],(0,0,1),.06); z_={k:(x[0].z if x else ROOF+.85) for k,x in zip(q_,h_)}; press(ang,ft,car,x=.55,k=.95,low=lambda n,s_:z_[(n,s_)])
    elif r=='met': swat(ang,ft,car,[(tfilm(block(i)[0]),MET[i][1]) for i in (4,5)])
def cars(t,c,ft):
    y=LANE+.10*nz(t,3,.35)+pathy(t); dy=(pathy(t+.02)-pathy(t-.02))/.04; yaw=.010*nz(t,4,.4)+math.atan2(dy,SP)*1.75; L_=lift(t); air=cl(L_/1.2); sp=2*pi*sm((t-79.8)/2.5) if t>79.8 else 0; k=hit(t,*[(m[0],.30) for m in MET],(TT,.5),(83.02,1.6)); car.cy=c.k.get('cy',0.); hi=c.k.get('hi',0.); fl_=hi and e(t,80.6,81.3); car.set(t,(X(t),y,L_+hi),yaw=yaw+sp*(.35 if hi else 1),pitch=air*.10*math.sin(t*2.3),roll=air*.16*math.sin(t*1.9),lean=-dy*.0135,dist=X(t),steer=dy*.030,hand=dy*.07+.08*math.sin(t*1.7),bounce=(1+2.5*k)*(.15 if hi else 1),swing=fl_*(2.35+.35*math.sin(t*2.4)))
    gi=bool(hi); p_=car.at((0,0,0)); place(O['gair'],(p_.x,p_.y,p_.z+3.4) if gi else (0,0,-60),rz(t*.9)); show(O['gair'],gi)          # green light and air while the UFO holds the car
    for o,q,r_ in O['gl']: place(o,car.at(q) if gi else (0,0,-60),car.MR@r_); show(o,gi)
    for i,(o,pp,sz) in enumerate(O['fl']): u=t-80.7; place(o,car.at((pp[0]+.03*math.sin(t*1.3+i*2),pp[1]+.03*math.sin(t*1.1+i),min(pp[2],.92)+(pp[2]-min(pp[2],.92))*e(u,-.1,.8+.1*i)+.05*u*(i%2)+.015*math.sin(t*2.3+i))) if hi else (0,0,-60),car.MR@(ry(.80+.28*math.sin(t*1.5))@rx(.30*math.sin(t*1.15+1))@rz(2.2+t*.8) if i==2 else rz(t*1.1*(-1)**i+i)@rx(t*(.9+.2*i)+i*1.3)),sz); show(o,bool(hi))
    pr=c.k.get('pray',lambda t:0)(ft); tu=.38*math.sin((ft-20)*.55)*(1-c.k.get('front',0)); f=singer(ft,look=(.5*tu,.08))
    if pr>.01: f=singer(ft,look=(0,0),eyes=1-pr*.999,talk=max(sing(ft)*(1-pr),pr*talkv(ft)),smile=.55)
    man.bow=c.k.get('bow',1.)
    # snow and smoke from the rear tyres in the swerves
    O['skid'].set(1 if 69.6<t<78.6 else -1,c.cam(t,ft)['p'],lambda i,qq,s:((lambda u,g:((X(t)-1.5-SP*u*.9,LANE+pathy(t-u)+(.75 if i%2 else -.75)-g*2.2*u+(s[4]*.5*u),.18+1.7*u*s[1]),.22+2.3*u,.75*(1-u/.62)*cl(abs(g)*1.5-.25)))((t*1.6+i*.618)%1*.62,(pathy(t-(t*1.6+i*.618)%1*.62+.02)-pathy(t-(t*1.6+i*.618)%1*.62-.02))/.04/5.)))
    man.sit(ft,car,pray=pr,turn=tu*(1-pr),nod=.03,beat=beat(ft)*c.k.get('dance',1.),groove=c.k.get('dance',1.),tap=1-pr,f=f)
def talkv(t): return voice(t)
at=lambda t,p:V((X(t),LANE,0))+V(p)
SL=(55.40,58.60,TM-.62,TM+.62); slow=lambda t:lp(SL[2],SL[3],(t-SL[0])/(SL[1]-SL[0])); aft=lambda t:t-58.60+TM+.62
def crossx(t):
    """the camera at the crossing stands still, then it speeds up softly and rolls along in front of him"""
    a,D=TT-.35,1.17; u=cl((t-a)/D); return XC+17.5+SP*(D*(u**3-u**4/2)+max(0,t-a-D))
CUTS=[
 # behind him: headlights far away, the truck begins to swerve
 Shot(53.3,55.40,lambda t,f:dict(p=at(t,keys(t,(52.,(-7.6,2.6,2.2)),(55.4,(-6.2,3.1,1.7)))),to=at(t,(9,.5,.9)),lens=34,f=5.6,focus=9,hand=.5,shake=.2),lambda t:t-.0+0),
 # slow motion: the whole truck rolls through the air over his roof
 Shot(55.40,58.60,lambda t,f:dict(p=at(t,keys(f,(55.4,(7.4,-3.6,.55)),(58.6,(5.4,-5.4,.75)))),to=at(t,keys(f,(55.4,(1.6,.2,2.5)),(58.6,(-1.0,.2,2.3)))),lens=24,f=8,focus=6.5,hand=.35),slow),
 # the logs hop over him, the truck lands on its wheels and drives on
 Shot(58.60,61.40,lambda t,f:dict(p=at(t,keys(f,(58.6,(15.,1.5,.6)),(61.4,(12.5,.4,.6)))),to=at(t,(0,.45,1.45)),lens=52,f=6.3,focus=13,hand=.5,shake=.5),aft),
 # the jet comes down behind him
 Shot(61.40,64.00,lambda t,f:dict(p=at(t,keys(t,(61.4,(11.5,-2.2,.55)),(64.,(9.6,-1.4,.5)))),to=at(t,keys(t,(61.4,(-6,.4,3.4)),(64.,(-1.5,.2,3.9)))),lens=30,f=8,focus=9,hand=.5,shake=keys(t,(61.4,.1),(64.,1.1)))),
 # from the side: the belly one centimetre over the roof, an engine on each side
 Shot(64.00,66.70,lambda t,f:dict(p=at(t,keys(t,(64.,(6.6,-5.55,.42)),(65.4,(7.3,-5.6,.50)),(66.7,(8.0,-5.75,.95)))),to=at(t,keys(t,(64.,(-1.2,.3,1.9)),(65.4,(-.6,.3,2.2)),(66.7,(2.4,.3,2.6)))),lens=25,f=8,focus=7,hand=.5,shake=.8)),
 # the crossing: the train is as close as a train can be
 # (the camera waits behind the crossing: from the left comes the car, from the right the train)
 Shot(66.70,69.90,lambda t,f:dict(p=(crossx(t),LANE-3.2,keys(t,(66.7,1.60),(TT+.8,.95))),to=V(keys(t,(66.7,(XC-6.,9.3,1.7)),(TT-.45,(XC-4.,2.2,1.6)),(TT+.3,(X(TT)+4.,-.6,1.5)))).lerp(at(t,(-2.2,.4,1.5)),e(t,TT-.25,TT+.45)),lens=keys(t,(66.7,29.),(TT,25.),(69.9,24.)),f=8,focus=max(6.,crossx(t)-X(t)),hand=.5,shake=1.8*hit(t,(TT,1.5),(TT+.3,1.))),nojet=1),
 # meteors: he swings left and right with the music
 Shot(69.90,72.60,lambda t,f:dict(p=at(t,keys(t,(69.9,(17.5,.6,.9)),(72.6,(14.,-.4,.8)))),to=at(t,(0,.1,1.5)),lens=42,f=6.3,focus=14,hand=.5,shake=1.3*hit(t,*[m[0] for m in MET]))),
 Shot(72.60,75.20,lambda t,f:dict(p=car.at(keys(t,((72.6),(.57,.15,1.275)),((75.2),(.47,.18,1.268)))),to=car.at((-.2,.36,1.200)),lens=41,f=8,focus=keys(t,((72.6),.78),((75.2),.68)),hand=.3,shake=.6*hit(t,*[m[0] for m in MET])),front=1,inside=1,dance=2.2,cy=-.10),
 Shot(75.20,78.10,lambda t,f:dict(p=at(t,keys(t,(75.2,(15.5,-4.5,6.8)),(78.1,(17.5,3.5,5.2)))),to=at(t,(1.5,.4,.4)),lens=30,f=8,focus=16,hand=.5,shake=1.0*hit(t,*[m[0] for m in MET]))),
 # the UFO picks him up, turns him around once, and puts him back
 Shot(78.10,80.70,lambda t,f:dict(p=at(t,keys(t,(78.1,(10.8,-4.6,.62)),(80.7,(8.6,-6.0,.80)))),to=at(t,keys(t,(78.1,(.5,0,6.5)),(80.7,(0,0,7.7)))),lens=17,f=8,focus=10,hand=.4),look=dict(exposure=-.75)),
 Shot(80.70,82.40,lambda t,f:dict(p=car.at(keys(t,(80.7,(.62,.12,1.19)),(82.4,(.57,.10,1.20)))),to=car.at((-.22,.27,1.13)),lens=27,f=5.6,focus=.80,hand=.3),front=1,inside=1,nobeam=1,cy=-.34,hi=6.,cowup=1,look=dict(exposure=-.20)),
 Shot(82.40,83.90,lambda t,f:dict(p=at(t,(8.6,3.4,.5)),to=at(t,(0,0,1.9)),lens=26,f=6.3,focus=8.,hand=.4,shake=2.2*hit(t,83.02)),look=dict(exposure=-.60)),
 # the tornado comes up behind him with half a farm in it
 Shot(83.90,86.20,lambda t,f:dict(p=at(t,keys(t,(83.9,(8.0,-2.8,.5)),(86.2,(6.8,-2.2,.5)))),to=at(t,keys(t,(83.9,(-3,.4,4.6)),(86.2,(-2.5,.3,3.6)))),lens=20,f=8,focus=7.6,hand=.6,shake=.5),look=dict(exposure=-.35)),
 Shot(86.20,88.30,lambda t,f:dict(p=at(t,keys(t,(86.2,(-1.0,-9.2,2.4)),(88.3,(4.2,-9.4,1.5)))),to=at(t,keys(t,(86.2,(-4.5,0,3.4)),(88.3,(-3.5,0,3.2)))),lens=22,f=8,focus=10,hand=.6,shake=.6),look=dict(exposure=-.35)),
 # inside: he prays again. A cow looks in through the side window
 Shot(88.30,92.50,lambda t,f:dict(p=car.at(keys(t,(88.3,(.61,.06,1.17)),(92.5,(.55,.04,1.13)))),to=car.at((-.26,.10,1.135)),lens=26,f=5.6,focus=.80,hand=.25,shake=.25),front=1,inside=1,cowin=1,cy=-.34,bow=.45,look=dict(exposure=-.30),pray=lambda t:e(t,89.5,90.0)*(1-e(t,92.1,92.6))),
# ---- the same moments again, much later in the film: now we see who did it
 Memory(*MEMO,lambda t,f:dict(p=at(t,keys(f,(159.68,(10.8,.9,.75)),(162.3,(8.8,-.5,.95)))),to=at(t,keys(f,(159.68,(0,.05,2.42)),(162.3,(0,-.10,2.30)))),lens=keys(f,(159.68,62.),(162.3,56.)),f=8,focus=keys(f,(159.68,11.),(162.3,9.)),hand=.45,shake=1.0*hit(t,block(4)[0],block(5)[0])),'met',look=dict(exposure=-.02)),
 Memory(166.36,168.22,TM-.27,TM+.29,lambda t,f:dict(p=at(t,keys(f,(166.36,(3.0,-1.9,1.75)),(168.22,(2.2,-2.4,1.95)))),to=at(t,(-.2,.05,2.85)),lens=22,f=8,focus=3.5,hand=.3,shake=.3),'truck',look=dict(exposure=.1)),
 # first the whole plane, then the camera rushes in under its belly
 Memory(168.22,169.92,PL-.15,PL+.40,lambda t,f:dict(p=at(t,rush(f)),to=at(t,V((1.2,0,3.75)).lerp(V((-.42,.0,1.86)),sm((f-168.60)/.50))),lens=keys(f,(168.55,27.),(169.10,25.),(169.92,41.)),f=8,focus=max(2.3,(rush(f)-V((-.4,0,1.8))).length),hand=.3,shake=.7),'jet',look=dict(exposure=.1)),
]
TIME=fit(38.84,53.3,78.10,92.5,[TT]+[m[0] for m in MET]+[83.02])
if __name__=='__main__': main(build,pose,CUTS,dict(exposure=-.05,look='AgX - High Contrast'),TIME)
