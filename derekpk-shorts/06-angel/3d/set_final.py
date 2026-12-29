# the last chorus: everything at once, and now we see the angel at work. Film 180.74 - 209.66
from night import *
import catpaint
from sea import Shark
from rex import Rex
from church import church,mound
SP=22.; T0=180.74; H2=B2/2; n_=lambda n:.5445+H2*n
CB,CC,CD,CE,CF,CG,CH,CI,CZ=(n_(n) for n in (406,412,416,424,432,436,446,452,462))   # where the shots change
HIT_=[n_(408)-.0,n_(410),n_(411)+.0]                      # baseball
CATT=n_(420); XCAT=(CATT-T0)*SP                             # the paw of the giant cat
X=lambda t:(t-T0)*SP
BT=lambda t:CG+.55+(t-CG)*.13                                # bullet time: how the clock runs in shot G
BOOM=n_(446)
def build():
    global car,man,a,O,gl,sh,au
    x1=X(CZ)+420; CX=X(CZ)+78; env(-150,x1,seed=77,dens=.62,skip=lambda x,y:(CX-74<x<CX+34 and 5<y<52) or (X(CH)-30<x<X(CI)+4 and -19<y<15)); GLASS[0]=(.10,.12,.125); car=Car(); beams(car); [setattr(l,'energy',l.energy*.07) for l in car.L]; man=Driver(); a=Angel(.85); gl=Glow(); sh=shine(a); au=Aurora(X(195)); O={}
    P=puffmat((.70,.78,.92),.42); fi=firemat(); sk=smokemat(.10,.35); go=puffmat((1.,.62,.16),6.); O['P']=P; lava=lavamat(); wd=mat('logb',(.16,.075,.03),.8); en=mat('loge',(.62,.42,.24),.7)
    O['rex']=Rex(4.2); O['ging']=[Cookie(5.6,0),Cookie(4.7,1)]; O['ball']=snowball(); O['train']=load('d89f7d5a',scale=1.12,turn=-pi/2+pi/2); O['shark']=Shark(.5); O['ship']=load('fe0ea2ce',scale=.0105,turn=-pi/2); O['ufo']=ufo()
    O['ele']=load('a8e7e10f',scale=.029); play(O['ele'],speed=2.2); O['cat']=load('aec25699',scale=1.05,ground=True); play(O['cat'],speed=2.6,offset=CATOFF)
    fur(O['cat']); O['moon']=load('9916fcec',scale=22.,ground=False)
    for o in parts(O['moon']):
        for s in o.material_slots:
            m=s.material; p=bsdf(m); N,L=nodes(m); k=p.inputs['Base Color']; p.inputs['Roughness'].default_value=.95
            if k.is_linked: L.new(k.links[0].from_socket,p.inputs['Emission Color'])
            p.inputs['Emission Strength'].default_value=.55; O.setdefault('moonp',[]).append(p.inputs['Emission Strength'])
    O['pia']=load('8b6b1487',size=1.55,ground=False); O['fri']=load('fe9bd661',size=1.9,ground=False); O['saf']=load('a35cfc03',size=1.05,ground=False); O['anv']=load('90533f6a',size=1.0,ground=False); O['bath']=load('3350f810',size=1.75,ground=False); O['ven']=load('f537e142',size=1.95,ground=False); O['pi2']=load('5a0d2e4d',size=1.6,ground=False); O['jet']=load('28e20104',scale=1.) if False else None
    O['roc']=[rock(lava,.62,i) for i in range(7)]; O['roct']=[(Cloud(9,fi,seed=600+i),Cloud(8,sk,seed=620+i)) for i in range(7)]
    canvas(O['ship']); fridge(O['fri'])
    # the log he uses as a bat
    b=empty('bat'); lathe=lambda nm,pr,m:mesh(nm,[(r_*(1+.05*math.sin(5*a_+z_*7)*(r_>.05))*math.cos(a_),r_*(1+.05*math.cos(3*a_-z_*5)*(r_>.05))*math.sin(a_),z_) for z_,r_ in pr for a_ in (2*pi*i/28 for i in range(28))],[(j*28+i,j*28+(i+1)%28,(j+1)*28+(i+1)%28,(j+1)*28+i) for j in range(len(pr)-1) for i in range(28)]+[tuple(range(28))[::-1],tuple(range((len(pr)-1)*28,len(pr)*28))],m,smooth=True)          # a trunk with a carved handle and a knob
    for q in (lathe('bat',[(.42,.0245),(.50,.032),(.62,.050),(.80,.068),(1.1,.082),(1.5,.094),(1.9,.104),(2.08,.105),(2.14,.098)],wd),lathe('bate',[(.075,.020),(.080,.034),(.095,.040),(.110,.036),(.124,.0245),(.25,.0235),(.422,.0247)],en),lathe('bate',[(2.139,.0985),(2.150,.092),(2.152,.02)],en)): q.parent=b
    O['bat']=b
    # balloons
    O['bal']=[]; r=random.Random(3); st=mat('string',(.8,.8,.8),.6)
    for i in range(16):
        c=[(.85,.02,.02),(.02,.35,.05),(.95,.55,.03),(.9,.9,.88)][i%4]; bpy.ops.mesh.primitive_uv_sphere_add(radius=.36,segments=28,ring_count=16); o=bpy.context.object; o.scale=(1,1,1.2); o.data.shade_smooth(); o.data.materials.append(mat('balloon',c,.12,Transmission_Weight=0.,Coat_Weight=.6)); h=empty('bal'); o.parent=h; q=V((r.uniform(-.8,.8),r.uniform(-.7,.7),r.uniform(1.5,3.1))); v=V((0,0,2.0))-V((0,0,0)); s_=cyl('str',.006,1.,(0,0,0),st); O['bal'].append((h,q,s_))
    # golden sparks, the shield, the ring of light, steam, powder, bits
    O['sp']=[Cloud(34,go,seed=700+i) for i in range(4)]; O['steam']=Cloud(48,puffmat((.80,.84,.95),.35),seed=6); O['pow']=[Cloud(22,P,seed=720+i) for i in range(5)]; O['ch']=[Chunks(26,[mat('w1',(.06,.03,.015),.5),mat('w2',(.8,.78,.7),.4)],(.05,.16),seed=740+i,long=2.4) for i in range(2)]; O['feat']=Chunks(26,[mat('fe',(.92,.92,.90),.8,Emission_Color=(1,.9,.7,1),Emission_Strength=.25)],(.05,.11),seed=760,long=2.2); O['bla']=[Blast(T,at,fi,sk,P,[lava,mat('rk',(.08,.07,.07),.9)],1.2,seed=780+i) for i,(T,at) in enumerate(BL)]
    m=bpy.data.materials.new('shield'); m.use_nodes=True; N,L=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); tr=N.new('ShaderNodeBsdfTransparent'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.46,.09,1); ad=N.new('ShaderNodeAddShader'); L.new(tr.outputs[0],ad.inputs[0]); L.new(em.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],ou.inputs[0]); lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; pw=N.new('ShaderNodeMath'); pw.operation='POWER'; L.new(lw.outputs['Facing'],pw.inputs[0]); pw.inputs[1].default_value=3.4; vo=N.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=5.; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],vo.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); L.new(vo.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.017; mr.inputs[3].default_value=.42; mr.inputs[4].default_value=.022; s1=N.new('ShaderNodeMath'); s1.operation='ADD'; L.new(pw.outputs[0],s1.inputs[0]); L.new(mr.outputs[0],s1.inputs[1]); O['shv']=N.new('ShaderNodeMath'); O['shv'].operation='MULTIPLY'; L.new(s1.outputs[0],O['shv'].inputs[0]); O['shv'].inputs[1].default_value=1.; L.new(O['shv'].outputs[0],em.inputs[1])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=96,ring_count=48); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(m); o.visible_shadow=False; O['dome']=o
    m=bpy.data.materials.new('ring'); m.use_nodes=True; N,L=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.66,.25,1); em.inputs[1].default_value=5.; L.new(em.outputs[0],ou.inputs[0]); bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.012,major_segments=160,minor_segments=8); o=bpy.context.object; o.data.materials.append(m); o.visible_shadow=False; O['ring']=o; O['ringm']=em
    for n,c in (('fx1',(.62,.78,1.)),('fx2',(1,.80,.55)),('fx3',(.70,.82,1.)),('key',(1,.88,.70)),('elel',(1,.93,.84)),('shipl',(.70,.82,1.))): l=bpy.data.lights.new(n,'AREA'); l.size=5.; l.color=c; q=link(bpy.data.objects.new(n,l)); q.visible_camera=q.visible_glossy=False; O[n]=q
    # a little church far away, with light in the windows: this is where he goes
    h=church(36.,power=3.2); place(h,(CX,27,height(CX,27)-1.3),rz(-pi/2-.35),h['k']); O['church']=h; mound(h,next(o for o in bpy.data.objects if o.name.startswith('snowground')),far=12.,top=True)
    from firework import Fireworks,GOLD,RED,GREEN,BLUE,PINK,WHITE; import film; cols=(GOLD,RED,GREEN,BLUE,GOLD,PINK,WHITE,GREEN,RED,BLUE,GOLD); B_=[]
    for i,(n,b) in enumerate(ring_(0).items()):                       # up in the sky every single thing turns into fireworks, exactly where it is
        w=FAN[n][3]; p=flight(n,V(b),w); B_.append((BOOM+w,(X(BOOM+w)+p.x,LANE+p.y,p.z),cols[i],(12,10,11,11,13,11,12,11,10,11,12)[i],('ball','ball','willow','ball','ball','ring','ball','willow','ball','ball','willow')[i]))
    for i,(sx,sy,dp,w) in enumerate(MORE): p=sky(sx,sy,dp); B_.append((BOOM+w,(X(BOOM+w)+p.x,LANE+p.y,p.z),(RED,GOLD,GREEN,WHITE,BLUE,GOLD)[i],(11,13,11,10,12,12)[i],('ball','willow','ring','ball','ball','willow')[i]))
    O['fw']=Fireworks(B_); O['fw'].UP=.01; O['fw'].VEL=(17.,0.,0.); O['fw'].GLOW=.26; O['fw'].LAMP=.16; trainlamp(O['train']); only(O['shipl'],[O['ship']]); only(O['elel'],[O['ele']]+[q for b in O['bal'] for q in (b[0],b[2])]); film.HOOKS.append(lambda t,c,C,cam:O['fw'].hook(t,c.k['w']=='H',cam))
CATOFF=0
BL=[(CB-2.6,(X(CB-2.6)-16,3.5,0)),(CB-1.7,(X(CB-1.7)-13,-6.5,.3)),(CB-.8,(X(CB-.8)-15,1.5,0)),(CC+.35,(X(CC+.35)-13,-14.,.3)),(CC+1.0,(X(CC+1.0)-12,-1.,0)),(CF+.4,(X(CF+.4)+6,8,.4)),(CF+1.1,(X(CF+1.1)-1,7.5,.4))]
HID=V((0,0,-90))
def off(o): place(o,HID); show(o,False)
def put(o,p,R=None,s=None): place(o,p,R or rz(0),s); show(o,True)
def light(n,p,to,en,sz=5.):
    q=O[n]; p=V(p); q.data.size=sz; q.data.keyframe_insert('size',frame=F[0]); place(q,p,(V(to)-p).to_track_quat('-Z','Y')); q.data.energy=en; q.data.keyframe_insert('energy',frame=F[0])
def chug(p,t,r):
    """steam of the train: beats out of the chimney in thick puffs, is torn back and grows"""
    u=(t*.8+r[0])%1; b=t-u/.8; k=(.5+.5*math.cos(2*pi*b*2.2093))**2; return p+V((-u*17,r[4]*(.12+.8*u),u*(2.4+2.6*r[1])+.9*(1-math.exp(-u*9)))),.34+2.6*u**.8,(.40+1.3*k)*min(1.,u*25)*(1-u)**.8
def trainlamp(h):
    """the headlamp in front of the chimney: a burning glass and a warm beam"""
    h.location=(0,0,0); bpy.context.view_layer.update(); k=h.matrix_world.inverted(); s=k.to_scale().x; m=mat('trainlamp',(1,1,1),.3,Emission_Color=(1,.80,.48,1),Emission_Strength=34.)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.19,segments=24,ring_count=14); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(m); o.parent=h; o.location=k@V((6.40,0,3.42)); o.scale=(.35*s,s,s); o.visible_shadow=False
    for n,e_,sz,p,to in (('SPOT',2600.,1.1,(6.7,0,3.42),(14,0,1.4)),('POINT',46.,0,(7.0,0,2.9),None)):
        l=bpy.data.lights.new('trainl',n); l.energy=e_; l.color=(1,.80,.50); l.shadow_soft_size=.15; q=link(bpy.data.objects.new('trainl',l)); q.parent=h; q.location=k@V(p); q.visible_camera=False
        if to: l.spot_size=sz; l.spot_blend=.9; q.rotation_euler=(k.to_3x3()@(V(to)-V(p))).to_track_quat('-Z','Y').to_euler()
def only(o,hs):
    """this lamp lights nothing but these things (the trees beside them stay dark)"""
    c=bpy.data.collections.new('only'); [c.objects.link(q) for h in hs for q in [h]+list(h.children_recursive) if q.type=='MESH' and q.name not in c.objects]; o.light_linking.receiver_collection=c
# where every thing flies when the shield bursts: place in the picture (-1..1 sideways, -1..1 up, metres away) and after how many seconds it turns into fireworks
FAN=dict(shark=(-.66,.50,15,.34),anv=(.24,.46,16,.45),rex=(.46,.14,19,.58),fri=(-.34,.66,15,.68),bath=(.80,.66,15,.80),saf=(-.26,.24,20,.92),pia=(.52,.74,16,1.04),train=(-.60,.04,22,1.16),ball=(.74,.24,20,1.28),pi2=(.92,.05,20,1.42),ven=(.08,.80,15,1.56))
MORE=[(-.62,.72,15,1.70),(.36,.60,17,1.84),(.80,.55,16,1.98),(-.30,.46,18,2.12),(.10,.72,16,2.26),(-.85,.40,17,2.40)]
def sky(sx,sy,dp):
    """the place, seen from the car, that lies at (sx,sy) in the picture of the last firework shot, dp metres away"""
    cp=V((6.5,-2.61,1.37)); f=(V((-2.35,0,5.5))-cp).normalized(); r=f.cross(V((0,0,1))).normalized(); return cp+(f+r*sx*1.78+r.cross(f)*sy)*dp
def flight(n,b,bq):
    """thrown off by the shield: fast at first, a high bow, still well visible in the sky when it bursts"""
    sx,sy,dp,w=FAN[n]; k=(1-math.exp(-2.4*bq))/(1-math.exp(-2.4*w)); return b+(sky(sx,sy,dp)-b)*k+V((0,0,2.2*math.sin(pi*min(1.,bq/w))))
BLOW=[(H2*k,s) for k,s in ((3,1),(5,-1),(6,1),(7,-1),(8.4,1))]          # shot G: when something hits the shield, and from which side
def away(n,b,bq):
    """where a thing is, seen from the car, bq seconds after the shield has thrown everything off"""
    d=(b-V((0,0,1.2))).normalized(); f=V((d.x,d.y,max(d.z,.25))).normalized(); return b+f*((30 if n not in('rex','train') else 24)*(1-math.exp(-bq*1.25)))+V((0,0,7*bq-1.2*bq*bq)),d
def fur(h,n=20000,kids=9,w=1.):
    """the giant cat: orange and white like a real house cat (markings from its own skin picture), pink nose, short coat on the body, bare face, whiskers; the head follows a point (catlook)"""
    P=parts(h); big=max(P,key=lambda o:len(o.data.vertices)); small=min(P,key=lambda o:len(o.data.vertices)); W=lambda o:np.array([o.matrix_world@v.co for v in o.data.vertices]); B_=W(big); E_=W(small)
    eye=[E_[E_[:,1]>=E_[:,1].mean()].mean(0),E_[E_[:,1]<E_[:,1].mean()].mean(0)]; mid=(eye[0]+eye[1])/2; ew=np.linalg.norm(eye[0]-eye[1]); c_=B_[(abs(B_[:,1]-mid[1])<ew*.25)&(B_[:,2]<mid[2])&(B_[:,2]>mid[2]-ew*1.2)]; nose=c_[c_[:,0].argmax()]
    gi={g.index:g.name for g in big.vertex_groups}; G={}
    for i,v in enumerate(big.data.vertices):
        for g in v.groups: G.setdefault(gi[g.group],np.zeros(len(B_)))[i]=g.weight
    grp=lambda *k: sum((v for q,v in G.items() if any(x in q for x in k)),np.zeros(len(B_))); sm_=lambda a,lo,hi: (lambda u:u*u*(3-2*u))(np.clip((a-lo)/(hi-lo),0,1))
    dm=np.linalg.norm(B_-mid,axis=1)/ew; dn=np.linalg.norm(B_-nose,axis=1)/ew; ear=np.clip(grp('_ear_')*1.6,0,1); face=np.clip(grp('head','jaw','eyelid','eyebrow','tongue'),0,1)
    de=np.min([np.linalg.norm(B_-e_,axis=1) for e_ in eye],0)/ew; dens=np.clip(sm_(de,.40,.55)*sm_(dn,.30,.45),0,1)*(1-.75*ear); ln_=np.clip(.20+.80*sm_(dm,1.2,3.0),.20,1); g1=big.vertex_groups.new(name='hair'); g2=big.vertex_groups.new(name='long')
    for i in range(len(B_)): g1.add([i],float(dens[i]),'REPLACE'); g2.add([i],float(ln_[i]),'REPLACE')
    white=np.clip(np.maximum(np.maximum(sm_(.74-dn,0,.26),grp('jaw')*1.3),grp('finger','palm','_ball_','toe')*1.4),0,1); chest=np.clip(grp('chest','neck')*1.2,0,1)*sm_(B_[:,0],np.percentile(B_[:,0],70),np.percentile(B_[:,0],84)); white=np.maximum(white,chest*.95); pink=sm_(.17-dn,0,.05); leg=np.clip(grp('humerous','elbow','wrist','knee','ankle','forearm','femur')*1.2,0,1); tail=np.clip(grp('_tail_')*1.2,0,1)
    im=[n_ for sl in big.material_slots for n_ in sl.material.node_tree.nodes if n_.type=='TEX_IMAGE'][0].image; w_,h_=im.size; px=np.empty(w_*h_*4,np.float32); im.pixels.foreach_get(px); lum=px.reshape(h_,w_,4)[:,:,:3].mean(2); me=big.data; me.calc_loop_triangles(); tri=np.array([t_.loops for t_ in me.loop_triangles]); li=np.array([l.vertex_index for l in me.loops]); uv=np.empty(len(li)*2,np.float32); me.uv_layers.active.data.foreach_get('uv',uv)
    col=catpaint.paint(lum,uv.reshape(-1,2),tri,((B_-mid)/ew)[li],np.stack([white,pink,face,leg,tail],1)[li]); ni=bpy.data.images.new('catskin',catpaint.N,catpaint.N,float_buffer=True); ni.colorspace_settings.name='Linear Rec.709'; q_=np.ones((catpaint.N,catpaint.N,4),np.float32); q_[:,:,:3]=col; ni.pixels.foreach_set(q_.ravel()); ni.update(); ni.pack()
    def coat(o,skin):
        for sl in o.material_slots:
            m=sl.material; N,L=nodes(m); p=bsdf(m); k=p.inputs['Base Color']; src=k.links[0].from_socket if k.is_linked else None
            if src is None: continue
            if skin: tx=N.new('ShaderNodeTexImage'); tx.image=ni; L.new(tx.outputs[0],k)
            else:
                bw=N.new('ShaderNodeRGBToBW'); L.new(src,bw.inputs[0]); r=N.new('ShaderNodeValToRGB'); el=r.color_ramp.elements; el[0].position=0; el[0].color=(.30,.15,.07,1); el[1].position=.12; el[1].color=(.80,.72,.62,1); L.new(bw.outputs[0],r.inputs[0]); W_=W(o); pa=list(range(len(W_)))   # single bits: broad tufts on the cheeks are orange, whiskers and the hair in the ears are cream
                def root(i):
                    while pa[i]!=i: pa[i]=pa[pa[i]]; i=pa[i]
                    return i
                for e_ in o.data.edges: a_,b_=root(e_.vertices[0]),root(e_.vertices[1]); pa[a_]=b_
                rt=np.array([root(i) for i in range(len(W_))]); tint=np.zeros(len(W_)); ar_={}
                for f_ in o.data.polygons: ar_[rt[f_.vertices[0]]]=ar_.get(rt[f_.vertices[0]],0)+f_.area*o.matrix_world.to_scale().x**2
                for c0,ar0 in ar_.items(): j_=rt==c0; ext=np.linalg.norm(W_[j_].max(0)-W_[j_].min(0)); tint[j_]=1. if ar0>.12*ext*ext and W_[j_][:,2].mean()<mid[2]+.7*ew else 0.
                print('cat tufts',len(ar_),int(tint.sum())); ca=o.data.color_attributes.new(name='tuft',type='FLOAT_COLOR',domain='POINT'); ca.data.foreach_set('color',np.repeat(tint[:,None],4,1).ravel()); vc=N.new('ShaderNodeVertexColor'); vc.layer_name='tuft'; r2=N.new('ShaderNodeValToRGB'); e2=r2.color_ramp.elements; e2[0].position=0; e2[0].color=(.26,.085,.02,1); e2[1].position=.10; e2[1].color=(.62,.29,.09,1); L.new(bw.outputs[0],r2.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(vc.outputs[0],mx.inputs['Factor']); L.new(r.outputs[0],mx.inputs[6]); L.new(r2.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],k)
            for q in ('Metallic','Roughness'):
                for l in list(p.inputs[q].links): L.remove(l)
            p.inputs['Metallic'].default_value=0; p.inputs['Roughness'].default_value=.62
    for o in P:
        if o is small:
            for sl in o.material_slots: m=sl.material; N,L=nodes(m); p=bsdf(m); k=p.inputs['Base Color']; src=k.links[0].from_socket; br=N.new('ShaderNodeMix'); br.data_type='RGBA'; br.blend_type='MULTIPLY'; br.inputs['Factor'].default_value=1; br.inputs[7].default_value=(2.0,2.3,1.5,1); L.new(src,br.inputs[6]); L.new(br.outputs[2],k); [L.remove(l) for q in ('Metallic','Roughness') for l in list(p.inputs[q].links)]; p.inputs['Metallic'].default_value=0; p.inputs['Roughness'].default_value=.12; p.inputs['Coat Weight'].default_value=1; p.inputs['Coat Roughness'].default_value=.03
        else: coat(o,o is big)
    o=big; s=w/abs(o.matrix_world.to_scale().x); md=o.modifiers.new('fur','PARTICLE_SYSTEM'); st=md.particle_system.settings; st.type='HAIR'; st.count=n; st.hair_length=.24*s; st.hair_step=3; st.render_step=3; st.display_step=2; st.child_type='INTERPOLATED'; st.rendered_child_count=kids; st.child_percent=1; st.root_radius=1.; st.tip_radius=.1; st.radius_scale=.022*s; st.brownian_factor=.02*s; st.tangent_factor=0; st.roughness_1=.02*s; st.roughness_2=.035*s; st.clump_factor=.2; st.child_length=1.; st.material=1
    st.effector_weights.gravity=0; md.particle_system.vertex_group_density='hair'; md.particle_system.vertex_group_length='long'
    A=parts(h,'ARMATURE')[0]; pb=A.pose.bones; fb=lambda k: next(b for b in pb if k in b.name); T={'to':empty('cat_to'),'eye':empty('cat_eye')}
    for k,tg,ax,q in (('j_neck_1','to','TRACK_X',.0),('j_head','to','TRACK_X',1.),('j_l_eye','eye','TRACK_X',1.),('j_r_eye','eye','TRACK_NEGATIVE_X',1.)):
        if q: c=fb(k).constraints.new('DAMPED_TRACK'); c.target=T[tg]; c.track_axis=ax; c.influence=q
    for k in ('j_l_upper_eyelid','j_r_upper_eyelid','j_jaw','j_l_ear','j_r_ear'): e_=empty('cat_'+k); c=fb(k).constraints.new('COPY_ROTATION'); c.target=e_; c.mix_mode='AFTER'; c.owner_space='LOCAL'; c.target_space='WORLD'; T[k]=e_
    global KIT; KIT=T
def catlook(t,to,eye=None,wide=.8,jaw=-.3,ears=1.):
    """head towards `to`, eyes towards `eye`; wide 0..1 = how far the eyes are open; jaw -.3 shut, +.3 open; now and then a blink"""
    T=KIT; b=max(0.,1-abs(((t+.7)%2.6)-1.3)/.07); lid=-wide*(1-b)+.45*b; f=F[0]
    for k,p in (('to',to),('eye',eye or to)): T[k].location=V(p); T[k].keyframe_insert('location',frame=f)
    for k,r in (('j_l_upper_eyelid',(0,lid,0)),('j_r_upper_eyelid',(0,lid,0)),('j_jaw',(0,jaw,0)),('j_l_ear',(0,.10*ears*math.sin(t*5.1)+.18*ears*max(0,math.sin(t*2.3))**6,0)),('j_r_ear',(0,.10*ears*math.sin(t*4.3+1),0))): T[k].rotation_euler=r; T[k].keyframe_insert('rotation_euler',frame=f)
def rockat(i,p,d,t,C,k=1.):
    """a burning stone with its tail; d: where the tail points"""
    o=O['roc'][i]; fi,sk=O['roct'][i]
    if p is None: off(o); fi.set(-1,C,lambda i,q,s:((0,0,-90),.1,0)); sk.set(-1,C,lambda i,q,s:((0,0,-90),.1,0)); return
    p=V(p); d=V(d).normalized(); put(o,p,rz(t*6)@rx(t*7+i),k); fi.set(1,C,lambda j,q,s:(p+d*(.95+j*.62)*k+V((s[4]*.12*j*.4,(s[1]-.5)*.2*j*.4,0)),(.78-.045*j)*k,.95*(1-j/9.5))); sk.set(1,C,lambda j,q,s:(p+d*(5+j*2.1+s[0])*k+V((s[4]*.5,(s[1]-.5)*.8,0)),(.8+.16*j)*k,.45*(1-j/9.)))
# where things are in slow motion: direction from the car, how close, model
def ring_(c):
    return dict(rex=(-9.9,2.6,0),ball=(-3.2,7.6,2.6),train=(-15.5,-2.6,.10),shark=(2.5,-6.4,7.6),pia=(2.6,2.6,4.6),fri=(3.9,-1.8,3.2),saf=(-1.6,-1.0,5.8),anv=(-1.6,1.6,5.7),bath=(5.0,1.4,1.6),ven=(-3.4,3.2,4.4),pi2=(1.0,5.2,2.4))
BIG=('rex','ging','ball','train','shark','ship','ufo','ele','cat','moon','pia','fri','saf','anv','bath','ven','pi2')
def pose(t,c,ft):
    s=c.k['w']; G=s=='G'; x=X(t); y=LANE+.16*nz(t,3,.4); car.cy=c.k.get('cy',0.); car.set(t,(x,y,0),yaw=.014*nz(t,4,.5),dist=x,steer=.04*nz(t,5,.6),hand=.10*math.sin(t*1.7)+.05*nz(t,6,.9),bounce=1.3,swing=.1*math.sin(t*2)); C=c.cam(t,ft)['p']; show(car.o['B_glass'],not c.k.get('inside')); au.set(ft,x)
    clo=c.k.get('closed',0); f=singer(ft,look=(.12*math.sin(ft*.8),.08),smile=.95) if not clo else singer(ft,look=(0,0),smile=.9,eyes=0.02); man.sit(ft,car,turn=.14*math.sin(ft*.9),nod=.04,beat=beat(ft),groove=1.1,tap=.8,f=f)
    for n in BIG: 
        o=O[n]
        for h in ([k.o for k in o] if n=='ging' else [o.h] if n in('rex','shark') else [o]): off(h)
    for h,_,q in O['bal']: off(h); off(q)
    off(O['bat']); off(O['dome']); off(O['ring'])
    nul=lambda i,q,s_:((0,0,-90),.1,0)
    for c_ in O['sp']+O['pow']+[O['steam']]: c_.set(-1,C,nul)
    for c_ in O['ch']+[O['feat']]: c_.set(-1,(0,0,-90))
    for b in O['bla']: b.set(t if not G and s!='H' else b.T-1,C)
    for k_ in O['moonp']: k_.default_value=.13 if s=='E' else .55; k_.keyframe_insert('default_value',frame=F[0])
    used=set(); light('fx1',HID,(0,0,0),0); light('fx2',HID,(0,0,0),0); light('fx3',HID,(0,0,0),0); light('key',HID,(0,0,0),0); light('elel',HID,(0,0,0),0); light('shipl',HID,(0,0,0),0); gk=60.; sk_=.05
    P0=V((x,LANE,0)); blink(O['ufo'],ft)
    if s=='A':
        surf(a,ft,car,look=-.35*math.sin(ft*1.3)); gk=130.; light('key',car.at((4.4,-2.2,3.6)),car.at((-.25,0,2.6)),260,1.2)
        run=(t-.5445)/B2*40; bob=lambda w,k:.5+.5*math.sin(t*w+k)
        put(O['rex'].h,(0,0,0)); O['rex'].set(t,P0+V((-11.5+1.2*math.sin(t*1.1),5.6,0)),rz(-.10),[('run',run,1.)],jaw=.55+.3*math.sin(t*4.2),nod={'Neck':.10*math.sin(t*2),'Head':-.12},yaw={'Neck':-.10},tail=1.); show(O['rex'].h,True)
        for i,g in enumerate(O['ging']): show(g.o,i==1); g.set(t,P0+V(((-17.5,-14.5)[i],(-5.4,9.5)[i],height(0,8)*.8 if i else -60.)),rz(.05*math.sin(t+i)),ph=(t-.5445)/B2*2*pi+i*1.3,run=1.,seed=20+i*5)
        put(O['ball'],P0+V((-8.2+.8*math.sin(t*1.3),-5.6,3.0+.15*abs(math.sin(t*7)))),ry(t*8.2)); put(O['train'],P0+V((-23+.5*math.sin(t*.9),3.1,.06)),rz(.012*math.sin(t*9))); O['steam'].set(1,C,lambda i,q,r:chug(P0+V((-17.4+.5*math.sin(t*.9),3.1,4.75)),t,r))
        q=((t-CB+2.9)%3.)-1.5; put(O['shark'].h,(0,0,0)); O['shark'].set(t,P0+V((-18+q*5,-13+q*7,11.-9.5*q*q)),rz(.7)@ry(.75*q),jaw=.8,sw=.3,sp=8); show(O['shark'].h,True); put(O['ship'],P0+V((-40,23,2.4+.7*math.sin(t*1.5))),ry(.05*math.sin(t*1.7))@rx(.10*math.sin(t*1.2))); put(O['ufo'],P0+V((-19+3*math.sin(t*1.4),7*math.sin(t*1.9),13.5+math.sin(t*2.3))),rz(t*2)@rx(.15*math.sin(t*1.9))); put(O['moon'],(x-420,150,125),rz(ft*.05),2.0)
        for i in range(3): O['pow'][i].set(1,C,lambda j,q,r,i=i:(P0+V((((-9,-13,-25)[i])-((t*1.5+r[0])%1)*8,((-5.6,5.6,3.1)[i])+r[4]*2.6,.25+((t*1.5+r[0])%1)*(1.1+1.4*r[1]))),.5+1.6*((t*1.5+r[0])%1),.7*(1-((t*1.5+r[0])%1))))
        for i in range(4): T=CB-2.9+i*.72; q=T-t; d=V((-.30,.5-.35*i,1)).normalized(); (rockat(i,V((X(T)-34-9*(i%3),(14,-16,22,-9)[i],0))+d*46*q,d,t,C,1.5),used.add(i)) if 0<q<2.2 else None
        light('fx1',P0+V((3,-9,9)),P0+V((-12,1,2)),5200); light('fx2',P0+V((-3,3.5,12.5)),P0+V((-14,5,3)),3600); light('shipl',P0+V((-20,6,9)),P0+V((-40,23,8)),9000)
    elif s=='B':
        hp=bat(a,t,car,HIT_,log=O['bat']); show(O['bat'],True); gk=170.; light('key',car.at((4.6,1.0,3.9)),car.at((-.25,0,2.5)),260,1.2)
        for i,(n,T,v0,v1) in enumerate((('pia',HIT_[0],(10.5,-1.6,2.2),(15,-3,7.5)),('roc',HIT_[1],(13,-2.5,5),(4,-4,17)),('fri',HIT_[2],(10.5,-1.2,2.6),(15,-4,8)))):
            q=t-T; hit_=V((x,LANE,0))+V((.95,-.15,2.75)); p=hit_+(V(v0)*-q if q<0 else V(v1)*q)+V((0,0,-4.9*q*q*(1 if q>0 else .35))); on=-1.1<q<1.6
            if n=='roc': (rockat(0,p,V(v0) if q<0 else -V(v1),t,C,.75),used.add(0)) if on else None
            elif on: v_=C-p; put(O[n],p,rz(math.atan2(v_.y,v_.x)-pi/2+q*.9)@rx(-.18+q*(2.2 if q<0 else 4.2))@ry(.22+q*(1.2 if q<0 else 1.8)) if n=='fri' else rz(i+q*2)@rx(q*(3 if q<0 else 9))@ry(q*4))          # the doors of the fridge look at us when he hits it
            O['sp'][i].set(q if q<.7 else -1,C,lambda j,qq,r,hit_=hit_:(hit_+V((math.cos(r[0]*6.28),math.sin(r[0]*6.28),r[1]*2-.6))*(3.4*(1-math.exp(-qq*6))*(.4+r[2])),.008+.032*math.exp(-qq*5)*(.3+r[3]),cl(1-qq/.6)))
            if n=='pia': O['ch'][0].set(q if q<.7 else -1,(hit_.x+SP*0,hit_.y,hit_.z),v=9,up=7,drift=(10+0,2,0))
        light('fx1',P0+V((5,6,5.5)),P0+V((1,0,2.4)),1500); light('fx2',P0+V((-5,-6,6)),P0+V((0,0,2)),900); put(O['moon'],(x-420,150,125),rz(ft*.05),2.0)
    elif s=='C':
        hl=e(t,CC+.18,CC+.80)*(1-e(t,CD-.30,CD+.05)); hello(a,ft,car,k=hl,look=-1.05+.35*e(t,CC+.2,CD),head=-.16*hl,f=face(ft,smile=.55*hl,worry=.75*(1-hl),talk=.35+.2*nz(ft,98,5)+.35*hl,seed=3,wide=.9-.5*hl)); u=e(t,CC,CD); q=car.at((lp(-3.4,.9,sm((t-CC)/(CD-CC))),-5.0+.2*math.sin(t*2),lp(2.25,1.85,sm((t-CC)/(CD-CC)))+.35*math.sin(t*2.6))); R=rz(.55+.12*math.sin(t*1.5))@rx(.10*math.sin(t*2.1))@ry(.10*math.sin(t*1.7)); put(O['ele'],q,R)
        for h,b,st in O['bal']: w=q+R@V((0,0,2.65)); top=w+V((b.x*1.35+.12*math.sin(t*2+b.y*5),b.y*1.35,b.z*1.05-.4)); put(h,top,rx(.1*math.sin(t*2+b.x*4))); v=top-w; put(st,(top+w)*.5,v.to_track_quat('Z','Y'),V((1,1,v.length)))
        light('fx1',q+V((6.5,-1.5,4.5)),q+V((.6,0,1.6)),2600); light('elel',q+V((5.5,3.2,3.2)),q+V((.4,0,1.5)),1500,3.); light('fx2',car.at((3.,3.,3.2)),car.at((.2,0,1.3)),420); gk=60.
    elif s=='D':
        q=t-CATT; u=e(t,CD+.1,CATT-.4); cp=V((XCAT-1.,6.8,-.2)); put(O['cat'],cp,rz(-pi/2+.05*math.sin(t*1.2))@ry(.05*math.sin(t*1.6)+.06*math.exp(-(q/.25)**2)))
        dg=math.exp(-((q-.12)/.30)**2); hv=V((XCAT+keys(t,(CD,6.75),(CE,8.95))+.22*math.sin(t*3.1)+.55*dg,-6.35+.16*math.sin(t*2.2)-.25*dg,lp(.62,.95,u)+.16*math.sin(t*4.1)-.30*dg)); R=rz(.50+.16*math.sin(t*2)-.25*dg)          # near the camera, turned towards us: the arm with the ring points at the cat, his face looks up at it
        h_=V((.18+.10*math.sin(t*9),.60+.09*math.cos(t*9),1.66+.13*math.sin(t*9))); arm=(V((.36,-.36+.04*math.sin(t*5),1.24+.08*math.sin(t*5.7))),V((1,-.25,.35)),V((0,.25,1)),V((-.4,-1,-.5)))
        a.act(ft,hv,R,{'Spine1':ry(-.05)@rz(.10),'Neck':rz(.18),'Head':ry(-.12)@rz(.30+.18*math.sin(t*3.3))},(h_,V((.15,.5,.85)),V((1,0,0)),V((-.3,.7,-.8))),arm,(V((-.18+.16*math.sin(t*6),.14,.10)),V((1,.3,0)),.7),(V((-.18-.16*math.sin(t*6),-.14,.10)),V((1,-.3,0)),.7),(.85,.12),face(ft,smile=.55*(1-dg),worry=.35+.6*dg,talk=.4+.5*dg,seed=3,wide=.5+.4*dg),(-.42,-.18+.38*math.sin(t*9),.62),(.05,0)); w=hv+R@(h_+V((.03,.06,.215))); place(a.halo,R.transposed()@(w-hv),rz(t*9)@rx(pi/2+.10*math.sin(t*7))); gk=0.          # the halo is a toy for the cat: the ring spins upright on his fingers
        catlook(t,hv.lerp(w,.4)+V((0,0,.2)),w,wide=.8,jaw=-.3+.34*e(t,CATT+.5,CATT+.8)*abs(math.sin(t*19)))
        place(gl.l[0][0],w); gl.l[0][1].energy=260; O['pow'][0].set(q+.0 if q<1.2 else -1,C,spray((XCAT-1.5,-1.,0),v=9,up=2.2,size=(.5,2.4),life=1.3)); light('fx1',(XCAT+11,-9.5,13),(XCAT-1,1,8),8200,6.); light('fx2',(XCAT-12,-13,7),(XCAT,4,7),5200); light('fx3',hv+V((3.4,-1.6,2.4)),hv+V((0,0,1.1)),60,1.2); used|=set()
    elif s=='E':
        rs=e(t,CF-.95,CF-.05); up=26*rs*rs; press_=.10*math.sin(ft*7)+.05*nz(ft,9,7); dip=e(t,CF-1.42,CF-1.02)*(1-e(t,CF-1.00,CF-.86)); hv_=e(t,CF-1.00,CF-.86); mc=P0+V((-7.75-9*rs,.25,11.0+up+press_*.6-.30*dip)); put(O['moon'],mc,ry(t*2.1),10.5/22.); up_e=lambda q_:hold(q_,ft,car,at=(-.30,.02),h=2.0+press_*(1-hv_)-.14*(1-hv_)-.34*dip+.12*hv_,load=2.2*(1-.6*hv_),push=(-.10*(1-hv_)+.10*hv_,0),f=face(ft,smile=.0,worry=1.-.5*hv_,talk=.75+.25*nz(ft,99,7),brow=-.4,seed=3,eyes=.12+.7*hv_)); blend(a,ft,up_e,lambda q_:phew(q_,ft,car),e(t,CF-.62,CF-.28)); gk=90.
        O['pow'][0].set(1,C,lambda j,q,r:(P0+V((-7-((t*1.4+r[0])%1)*7,r[4]*4,.3+((t*1.4+r[0])%1)*(1.5+2*r[1]))),.8+2.*((t*1.4+r[0])%1),.65*(1-rs)*(1-((t*1.4+r[0])%1)))); O['pow'][1].set(1,C,lambda j,q,r:(P0+V((-6-((t*1.7+r[0])%1)*6,r[4]*6,.3+((t*1.7+r[0])%1)*1.5)),.7+1.6*((t*1.7+r[0])%1),.6*(1-rs)*(1-((t*1.7+r[0])%1))))
        light('fx1',P0+V((9,12,12)),P0+V((-5,0,9)),1500); light('fx2',P0+V((4.5,-4,3.2)),P0+V((0,0,2.8)),420,1.5)
    elif s=='F':
        dn=e(t,CF+.10,CF+.50)*(1-e(t,CG-.30,CG)); z=lp(2.15,0,dn); R=car.MR@Matrix(((0,-1,0),(-1,0,0),(0,0,-1))); p=car.at((.15+.03*math.sin(t*3),1.04,1.13+1.70+z)); wv=(V((.40,-.34+.10*math.sin(t*13),1.62)),V((.1,.15*math.sin(t*13),1)),V((1,0,0)),V((-.1,-1,-.5)))
        a.act(ft,p,R,{'Neck':ry(-.08),'Head':ry(-.10+.05*math.sin(t*4))@rz(.12*math.sin(t*3))},(V((.10,.34,.98)),V((0,.2,-1)),V((0,-1,0)),V((-.4,1,0))),wv,(V((-.1,.12,.06)),V((1,.2,0)),.5),(V((.1,-.12,.10)),V((1,-.2,0)),.5),(.2,.03),face(ft,smile=.35,worry=.45,talk=.35+.3*math.sin(t*9),seed=3,eyes=.9),(-.22+.05*math.sin(t*7),.45,.3),(.03,0)); light('fx1',car.at((.62,.70,1.10)),car.at((.15,1.02,1.12)),5.5,.25); light('fx2',car.at((1.9,-.9,1.75)),car.at((0,.3,1.1)),70); gk=0.
    elif G or s=='H':
        q=t-BOOM if s=='H' else 0; bq=max(0,q); k=e(ft,CG+.35,CG+1.0); cp_=car.MR.transposed()@(C-car.at((0,0,0))); yw=.80*math.atan2(cp_.y,cp_.x)+.05*math.sin(ft*2.1); tb=ft if G else t; u_=tb-CG; blow=[(u_-w_,s_) for w_,s_ in BLOW if u_>w_] if G else []; ln_=sum(s_*.30*math.exp(-d_/.30)*sm(d_/.15)*1.25 for d_,s_ in blow); pr=cl(.10+.42*cl(u_/(CH-CG))+sum(.55*math.exp(-d_/.26)*sm(d_/.14)*1.25 for d_,s_ in blow)) if G else 0.; ga=lambda q_:gather(q_,tb,car,yaw=yw); gu=lambda q_:guard(q_,tb,car,k=1.,shake=1.,yaw=yw,press=pr,lean=ln_,look=.5*math.sin(u_*2.3)); hb_=t-CH; fl=lambda q_:fling(q_,tb,car,yaw=yw); ho=lambda q_:guard(q_,tb,car,k=1.,shake=.6,yaw=yw,look=.75*math.sin(hb_*2.6)*(1-e(hb_,2.1,2.6)))
        if G: blend(a,tb,ga,gu,e(u_,.26,.58),arc=.10) if u_<1. else blend(a,tb,gu,ga,e(ft,CH-.36,CH-.06))
        else: blend(a,tb,ga,fl,e(hb_,-.02,.13),arc=.16) if hb_<.5 else blend(a,tb,fl,ho,e(hb_,.95,1.9))
        on=[]          # he turns with the camera, so that his face stays in the picture
        gi=lp(1.35,0.,cl((ft-CG)/(CH-CG))) if G else 0.
        for i,(n,b) in enumerate(ring_(0).items()):
            p,d=away(n,V(b),0.); p=flight(n,V(b),bq) if s=='H' else p; p=P0+p+d*gi*(3.0 if n in('rex','train','ball') else 4.6); tt=ft*.35+i*1.7; sp=bq*(3.+i%3)
            if n=='rex': r=O['rex']; show(r.h,True); r.set(t,p,rz(-.12)@ry(-sp*.6),[('run',ft*9,1.)],jaw=.75+.10*math.sin(ft*5),nod={'Neck':.18,'Head':-.25},yaw={'Neck':-.18},tail=1.)
            elif n=='shark': show(O['shark'].h,True); O['shark'].set(ft,p,rz(pi*.62)@ry(.25-sp*.5),jaw=.9,sw=.25,sp=2.2,bend=.1)
            elif n=='train': put(O[n],p,rz(.12+sp*.10)@ry(-sp*.07)@rx(sp*.16))
            else: put(O[n],p,rz(tt)@rx(tt*.8+sp)@ry(.4*tt+sp))
            if s=='H':                                         # up in the sky every single thing turns into fireworks
                T=FAN[n][3]; w=bq-T; h=O[n].h if n in('rex','shark') else O[n]
                if w>0: show(h,False)
        for i,b in enumerate(((3.6,4.0,5.0),(-4.8,-1.5,6.2),(4.4,-5.4,3.4),(-1.5,-6.2,5.4),(6.0,3.6,3.4))):
            b=V(b); d=(b-V((0,0,1.2))).normalized(); rockat(i,P0+b+d*(gi*5+bq*40),d if s=='G' else -d,ft,C,.9); used.add(i)
        for i,g in enumerate(O['ging']): show(g.o,True); g.set(ft,P0+V(((-7.5,8.)[i],(-9.,8.)[i],.4))+(V(((-1,1)[i],(-.8,.8)[i],.8))*20*(1-math.exp(-bq*1.3)) if s=='H' else V((0,0,0))),rz((.9,-2.4)[i])@ry(bq*3),ph=ft*2.2+i,run=1.,seed=30+i)
        put(O['ufo'],P0+V((-3,3,12+gi*3))+(V((-.4,.5,1))*bq*38),rz(ft*1.2)@rx(.2+bq*3)); put(O['moon'],(x-420,150,125),rz(ft*.05),2.0)
        rd=4.35*k*(1+.02*math.sin(ft*9)) if G else 4.4+bq*62; al=k*(1.+.18*math.sin(ft*6)+sum(1.5*math.exp(-d_/.13) for d_,s_ in blow)) if G else 2.6*math.exp(-bq*5.5); put(O['dome'],P0+V((-.1,0,1.1)),rz(ft*.15),max(rd,.01)); O['shv'].inputs[1].default_value=al; O['shv'].inputs[1].keyframe_insert('default_value',frame=F[0]); show(O['dome'],al>.02)
        if s=='H':
            fl_=sum(math.exp(-((bq-w_)/.22)**2) for w_ in [v[3] for v in FAN.values()]+[v[3] for v in MORE]); light('fx3',P0+V((-4,2,17)),P0,1000*min(fl_,2.))
            for i in range(5): O['pow'][i].set(bq,C,lambda j,qq,r,i=i:(P0+V((math.cos((j+i*.2)/22*6.283),math.sin((j+i*.2)/22*6.283),0))*(4+34*(1-math.exp(-qq*1.7))+3*r[1])+V((0,0,.4+3.2*r[2]*(1-math.exp(-qq*2)))),1.+3.4*(1-math.exp(-qq*2)),.8*cl(1.2-qq/1.7)))
            for i in range(4): O['sp'][i].set(bq,C,lambda j,qq,r,i=i:(P0+V((0,0,2.5))+V((math.cos(r[0]*6.28+i),math.sin(r[0]*6.28+i),r[1]*1.5-.1))*(26*(1-math.exp(-qq*1.4))*(.3+r[2])),(.035+.09*math.exp(-qq*2))*(.4+r[3]),cl(1.1-qq/2.2)))
        gk=lp(140,330,k) if G else 150+1500*math.exp(-bq*4.); sk_=(.05+.26*k) if G else .10+.20*math.exp(-bq*2.2); (light('fx1',P0+V((9,-10,11)),P0+V((0,0,3)),3200),light('fx2',P0+V((-10,9,9)),P0+V((0,0,3)),2600)) if G else (light('fx1',P0+V((10,-3.2,3)),P0+V((-8,1,17)),lp(3200,3400,e(bq,0,.25))),light('fx2',P0+V((9,3.6,3)),P0+V((-9,0,17)),lp(2600,2400,e(bq,0,.25))))
    elif s=='I':
        q=t-CI; fa=e(t,CI+.75,CI+1.35); 
        blend(a,t,lambda q:guard(q,t,car,k=1-e(t,CI+.1,CI+.7),f=face(t,smile=0,worry=.8,talk=.6,seed=3,eyes=.35)),lambda q:flop(q,t,car,wave=e(t,CI+1.75,CI+2.15)*(1-e(t,CI+3.0,CI+3.3))),fa,arc=.10)
        gk=60+500*math.exp(-q*1.6); sk_=.03+.5*math.exp(-q*1.5); O['feat'].set(-1,(0,0,-90)); 
        for i in range(2): O['pow'][i].set(1,C,lambda j,qq,r,i=i:(car.at((-.6+r[4]*.7,(.5 if i else -.5)+r[1]*.3,1.75))+V((-((t*.45+r[0])%1)*5.5,.3*math.sin(t+j),((t*.45+r[0])%1)*1.9)),.20+.85*((t*.45+r[0])%1),.17*cl(((t*.45+r[0])%1)*7)*(1-((t*.45+r[0])%1))**1.3*e(t,CI+.9,CI+1.6)))
        light('fx1',car.at((-2.6,-3.4,3.6)),car.at((-.6,0,1.7)),190)
    for i in range(7):
        if i not in used: rockat(i,None,None,t,C)
    if s!='D': gl.set(car.at((-.25,0,2.2)),gk,gk*2.4)
    else: gl.l[0][1].keyframe_insert('energy',frame=F[0]); place(gl.l[1][0],HID)
    sh(sk_)
at=lambda t,p:V((X(t),LANE,0))+V(p)
def orb(t,f):
    k=(f-CG)/(CH-CG); an=lp(rad(38),rad(-142),sm(k)*.35+k*.65); r=lp(8.2,7.4,k); return at(t,(r*math.cos(an),r*math.sin(an),lp(1.0,3.0,math.sin(k*pi*.9))))
CUTS=[
 Shot(T0,CB,lambda t,f:dict(p=at(t,keys(t,(T0,(4.3,1.3,2.3)),(T0+1.3,(5.2,1.3,2.05)),(CB,(7.4,1.1,1.75)))),to=at(t,keys(t,(T0,(-.3,0,2.5)),(T0+1.3,(-1.8,.3,2.9)),(CB,(-6.,.5,3.5)))),lens=keys(t,(T0,32.),(CB,21.)),f=8,focus=keys(t,(T0,4.4),(CB,7.6)),hand=.5,shake=.5),w='A',halo=-1),
 Shot(CB,CC,lambda t,f:dict(p=at(t,keys(t,(CB,(3.0,3.5,2.2)),(CC,(2.2,3.8,2.6)))),to=at(t,(.95,-.15,2.6)),lens=25,f=8,focus=4.6,hand=.5,shake=1.2*hit(t,*HIT_)),w='B',halo=-1),
 Shot(CC,CD,lambda t,f:dict(p=at(t,keys(t,(CC,(5.6,2.4,1.5)),(CD,(4.7,1.6,1.45)))),to=at(t,(-.3,-2.1,2.55)),lens=22,f=9,focus=6.2,hand=.4),w='C',halo=-1),
 Shot(CD,CE,lambda t,f:dict(p=(XCAT+keys(t,(CD,9.8),(CE,12.)),-6.3,1.15),to=(XCAT+keys(t,(CD,-2.),(CATT,-1.),(CE,.5)),keys(t,(CD,1.4),(CE,.8)),keys(t,(CD,6.0),(CATT,5.2),(CE,4.8))),lens=17,f=11,focus=9.5,hand=.4,shake=1.2*hit(t,CATT+.1)),w='D'),
 Shot(CE,CF,lambda t,f:dict(p=at(t,keys(t,(CE,(3.9,1.9,1.75)),(CE+1.6,(4.6,2.2,1.6)),(CF,(8.4,3.0,.95)))),to=at(t,keys(t,(CE,(-.4,0,2.75)),(CE+1.6,(-.5,0,3.0)),(CF,(-3.,0,6.6)))),lens=keys(t,(CE,26.),(CF,19.)),f=8,focus=keys(t,(CE,4.6),(CE+1.6,5.4),(CF,8.6)),hand=.5,shake=.9),w='E',halo=-1),
 Shot(CF,CG,lambda t,f:dict(p=car.at((.50,-.12,1.20)),to=car.at((.02,.72,1.12)),lens=26,f=14,focus=1.0,hand=.25,shake=.2),w='F',inside=1,front=1,closed=1,cy=-.6,look=dict(exposure=.85)),
 Shot(CG,CH,lambda t,f:dict(p=orb(t,f),to=at(t,(0,0,keys(f,(CG,2.1),(CH,2.3)))),lens=20,f=11,focus=7.5,hand=.15),BT,w='G',halo=-1),
 Shot(CH,CI,lambda t,f:dict(p=at(t,keys(t,(CH,(3.7,-2.5,1.95)),(CH+.45,(4.6,-2.6,1.70)),(CH+1.2,(6.8,-2.55,1.35)),(CI,(8.4,-2.2,1.2)))),to=at(t,keys(t,(CH,(0,0,2.85)),(CH+.45,(-1.2,0,3.7)),(CH+1.2,(-2.5,0,5.6)),(CI,(-3.,0,6.4)))),lens=18,f=11,focus=keys(t,(CH,4.6),(CH+1.2,7.4),(CI,9.0)),hand=.4,shake=2.*hit(t,CH)),w='H',halo=-1),
 Shot(CI,CZ,lambda t,f:dict(p=at(t,keys(t,(CI,(1.6,-3.1,2.6)),(CI+1.7,(-1.3,-2.35,2.35)),(CI+2.7,(-1.9,-2.2,2.45)),(CZ,(-9.5,-3.4,5.0)))),to=at(t,keys(t,(CI,(-.4,0,2.2)),(CI+1.7,(-.55,0,1.72)),(CI+2.7,(-.2,.1,1.8)),(CZ,(14.,1.9,3.4)))),lens=keys(t,(CI,30.),(CI+1.7,33.),(CZ,30.)),f=7,focus=keys(t,(CI,4.),(CI+1.7,2.6),(CI+2.7,2.8),(CZ,14.)),hand=.35),w='I',look=dict(exposure=.75)),
]
if __name__=='__main__': main(build,pose,CUTS,dict(exposure=.48,look='AgX - Medium High Contrast'))
