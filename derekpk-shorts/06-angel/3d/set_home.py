# the beginning: he prays in the parked car, somebody lands on the roof, he drives off - and one second later ... Film 0 - 6.0
from film import *
from night import Glow,snowball
from church import snowcap
LANE=-1.9; TA=3.02; TG=3.62; TB=hb(10)                      # the angel lands / he drives off / the anvil lands
xc=lambda t:.5*7.0*max(0,t-TG)**2 if t<TG+1.9 else .5*7*1.9**2+13.3*(t-TG-1.9)
def snowman():
    """the model has only hat, scarf, arms, nose and buttons: the three snowballs are made here"""
    h=load('1390c6ca',size=1.75,turn=ST); bpy.context.view_layer.update(); b=lambda k:(lambda P:(P.min(0),P.max(0)))(np.array([tuple(o.matrix_world@V(c)) for o in parts(h) if k in o.name for c in o.bound_box])); sc=b('Torus'); hat=b('_Black'); nose=b('Orange'); arms=b('_Brown'); print('snowman',sc,hat,nose,arms); c=(sc[0]+sc[1])/2; zs=c[2]; zh=hat[0][2]; r1=(zh-zs)*.5+.10; r2=.40; r3=.54; z1=zs+(zh-zs)*.5; z2=zs-r2*.80; z3=z2-r2*.62-r3*.62; inner=h.children[0]
    for z,q in ((z1,r1),(z2,r2),(z3,r3)): o=snowball(q,'sman'); o.parent=h; o.location=(c[0],c[1],z)
    root=empty('snowmanroot'); h.parent=root; h.location=(0,0,-(z3-r3)-.08); return root
def build():
    global car,man,O,gl
    reset('stierberg_sunrise',1.15,rad(200),((.62,.55,.40),5.2,(1,.80,.56),1.2)); car=Car(); man=Driver(); O={}; ground(-90,240); forest(-90,240,seed=8,dens=.8,skip=lambda x,y:-17<x<13 and 0<y<27); flakes(-20,60,n=3000,h=8,w=9)
    h=load('b8375c5e',size=13.5,turn=HT,kill=('grass','Grass','ground','Ground')); snowcap(h,.45,.60,'Roof'); snowcap(h,.62,.76,'Misc'); place(h,(-4.5,14.,height(-4.5,14)-.25),rz(0)); O['house']=h
    for o in parts(h):
        for sl in o.material_slots:
            if 'Window' in sl.material.name: p=bsdf(sl.material); [sl.material.node_tree.links.remove(l) for q in ('Base Color','Alpha','Transmission Weight') for l in list(p.inputs[q].links)]; p.inputs['Alpha'].default_value=1; p.inputs['Transmission Weight'].default_value=0; p.inputs['Base Color'].default_value=(.10,.06,.03,1); p.inputs['Emission Color'].default_value=(1,.55,.20,1); p.inputs['Emission Strength'].default_value=1.7; p.inputs['Roughness'].default_value=.08
    lm=[mat('xl',(1,1,1),.3,Emission_Color=(*q,1),Emission_Strength=9.) for q in ((1,.60,.20),(1,.12,.06),(.2,1,.3),(.35,.55,1))]; T=trees(); O['xl']=[]
    for i,(x,y,H1) in enumerate(((3.6,6.2,3.6),(-12.5,6.8,4.2))):
        o=link(bpy.data.objects.new('xt',T[i%len(T)].data)); H=max(v[2] for v in o.bound_box); k=H1/H; g=height(x,y); o.location=(x,y,g-.1); o.scale=(k*1.6,k*1.6,k)
        for j in range(46): u=j/46; an=j*2.4; rr=(1-u)*.95+.07; bpy.ops.mesh.primitive_uv_sphere_add(radius=.04,segments=8,ring_count=6,location=(x+math.cos(an)*rr,y+math.sin(an)*rr,g+.6+u*(H1-.75))); bpy.context.object.data.materials.append(lm[j%4])
    O['snowman']=snowman()
    P=puffmat(); O['P']=[Cloud(34,P,seed=1),Cloud(30,P,seed=2),Cloud(22,P,seed=3),Cloud(22,P,seed=4)]; O['sp']=Cloud(64,puffmat((1.,.52,.10),7.),seed=21); O['feat']=Feathers(14,seed=3); O['ch']=[Chunks(46,[mat('asp',(.05,.05,.055),.9),mat('ice',(.8,.85,.92),.6)],(.035,.15),seed=5+i,lump=bool(i)) for i in range(3)]
    O['anv']=load('90533f6a',size=6.2,ground=True,turn=AT_); gl=Glow()
    b=cyl('beam',1.55,26,(0,0,0),bpy.data.materials.new('beam'),n=64,r2=1.1); O['beam']=b; m=b.data.materials[0]; m.use_nodes=True; N,L=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.47,.10,1); O['be']=em; tr=N.new('ShaderNodeBsdfTransparent'); ad=N.new('ShaderNodeAddShader'); L.new(tr.outputs[0],ad.inputs[0]); L.new(em.outputs[0],ad.inputs[1]); lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=N.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1.; L.new(lw.outputs['Facing'],iv.inputs[1]); pw=N.new('ShaderNodeMath'); pw.operation='POWER'; L.new(iv.outputs[0],pw.inputs[0]); pw.inputs[1].default_value=5.5; ml=N.new('ShaderNodeMath'); ml.operation='MULTIPLY'; L.new(pw.outputs[0],ml.inputs[0]); O['bk']=ml; L.new(ml.outputs[0],em.inputs[1]); L.new(ad.outputs[0],ou.inputs[0]); b.visible_shadow=False
    l=bpy.data.lights.new('pray','AREA'); l.size=.4; l.color=(1,.80,.55); O['pl']=link(bpy.data.objects.new('pray',l)); O['pl'].visible_camera=O['pl'].visible_glossy=False
HT=float(os.environ.get('HT','0')); ST=0.; AT_=.35
def pose(t,c,ft):
    x=xc(t); q=t-TA; dip=-.075*math.exp(-q*3.0)*math.sin(q*13) if q>0 else 0; acc=e(t,TG,TG+.25)*(1-e(t,5.6,6.4)); car.cy=c.k.get('cy',0.); car.set(t,(x,LANE,dip),pitch=-.022*acc+.012*(math.exp(-q*3)*math.sin(q*11) if q>0 else 0),roll=.02*math.exp(-q*3)*math.sin(q*10) if q>0 else 0,dist=x*1.0+(.9*(1-math.exp(-max(0,t-TG)*3))),hand=.10*math.sin(t*1.6)*(t>TG),bounce=.15+.7*e(t,TG,TG+.6),swing=.10*math.sin(t*2.1)+.16*(math.exp(-q*2)*math.sin(q*9) if q>0 else 0)); C=c.cam(t,ft)['p']; show(car.o['B_glass'],not c.k.get('inside'))
    pr=1-e(t,2.18,2.75); vo=voice(t); f=face(t,talk=vo*.95,smile=.45+.45*e(t,1.55,2.3),eyes=.015+.985*e(t,2.04,2.31)) if t<2.31 else singer(t,look=(0,.06),smile=.95); man.sit(t,car,pray=pr,turn=.10*math.sin(t*1.2)*(1-pr)+.25*e(t,3.0,3.3)*(1-e(t,3.5,3.8)),nod=-.45*pr,beat=beat(t)*(1-pr),groove=.25+.6*(1-pr),tap=1-pr,f=f)
    # the light, and somebody nobody can see lands on the roof
    k=e(t,TA-.55,TA-.05)*(1-e(t,TA+.10,TA+.62)); place(O['beam'],car.at((-.15,0,1.47+13)) if k>.01 else (0,0,-90)); O['bk'].inputs[1].default_value=1.35*k; O['bk'].inputs[1].keyframe_insert('default_value',frame=F[0]); gl.set(car.at((-.1,0,1.3)),900*k+260*math.exp(-abs(q)*5),2600*k); A=car.at((-.15,0,1.52))
    O['sp'].set(q if -.02<q<1.6 else -1,C,lambda i,w,r:(A+V((math.cos(r[0]*6.28)*(.25+1.9*r[1]*(1-math.exp(-w*4))),math.sin(r[0]*6.28)*(.25+1.6*r[1]*(1-math.exp(-w*4))),.05+1.1*r[2]*(1-math.exp(-w*3.2))-.55*w*w)),.030+.05*r[3],cl(1.3-w/1.1))); O['feat'].set(t,q,A,up=.9,wide=1.5,floor=lambda x,y:height(x,y))
    O['P'][2].set(q if -.02<q<1.4 else -1,C,spray(tuple(A),v=2.0,up=.5,size=(.10,.45),life=.8,g=-.5))
    # wheels throw snow when he drives off
    O['P'][0].set(1 if t>TG else -1,C,lambda i,w,r:((lambda u:(car.at((-1.6-u*(1.4+1.6*r[1]),(.75 if i%2 else -.75)+(r[4]*.25)*u,.12+u*(.35+.7*r[2])))))(((t-TG)*1.5+r[0])%1),.12+.75*(((t-TG)*1.5+r[0])%1),.75*acc*(1-(((t-TG)*1.5+r[0])%1))*cl((t-TG)*4)))
    # the anvil
    w=t-TB; AX=.1; z=(-w)*30 if w<0 else .10*abs(math.sin(w*11))*math.exp(-w*6)-.16; on=w>-1.0; place(O['anv'],(AX,LANE,z) if on else (0,0,-90),rz(.25+.2*min(w,0))@ry(.10*min(0,w)+.05*(1-math.exp(-max(w,0)*8)))@rx(.05*math.sin(w*12)*math.exp(-max(w,0)*5)*(w>0))); show(O['anv'],on)
    O['P'][1].set(w,C,spray((AX,LANE,0),v=17,up=1.0,size=(.5,2.1),life=1.0)); O['P'][3].set(w,C,spray((AX,LANE,0),v=11,up=2.0,size=(.35,1.2),life=.8)); [h.set(w,(AX,LANE,.1),v=7+3*i,up=8-2*i) for i,h in enumerate(O['ch'])]
    s=O['snowman']; jp=.35*math.exp(-max(w,0)*4)*abs(math.sin(max(w,0)*8)) if w>0 else 0; place(s,(1.0,4.9,height(1,4.9)-.03+jp),rz(-pi/2+.10*math.sin(t*1.1))@rx(.05*math.sin(t*2.3)+(.25*math.exp(-w*3)*math.sin(w*10) if w>0 else 0)))
    for l in car.L: l['b']=l.get('b',l.energy); l.energy=l['b']*.55
    pp=car.at((.62,.16,1.30)); place(O['pl'],pp,(car.at((.02,.36,1.05))-pp).to_track_quat('-Z','Y')); O['pl'].data.energy=1.5 if c.k.get('inside') else .5; O['pl'].data.keyframe_insert('energy',frame=F[0])
CUTS=[
 Shot(0,2.35,lambda t,f:dict(p=car.at(keys(t,(0,(.62,.06,1.19)),(1.5,(.55,.10,1.17)),(2.35,(.50,.12,1.19)))),to=car.at(keys(t,(0,(-.12,.37,1.12)),(1.4,(-.10,.37,1.10)),(2.35,(-.16,.37,1.17)))),lens=keys(t,(0,36.),(2.35,41.)),f=3.2,focus=keys(t,(0,.74),(1.4,.68),(2.35,.66)),hand=.25),w='in',inside=1,front=1,cy=-.34),
 Shot(2.35,TG+.05,lambda t,f:dict(p=keys(t,(2.35,(-5.6,-4.9,.55)),(TG+.05,(-4.7,-4.3,.75))),to=keys(t,(2.35,(-.2,-1.4,4.4)),(TA-.10,(-.2,-1.6,2.3)),(TG+.05,(-.1,-1.7,1.75))),lens=27,f=5.6,focus=6.0,hand=.4,shake=.35*hit(t,TA)),w='x',clip=.6),
 Shot(TG+.05,6.0,lambda t,f:dict(p=(5.6,-8.3,keys(t,(3.6,1.25),(6.,1.45))),to=keys(t,(3.6,(.6,-1.6,1.15)),(4.55,(2.2,-1.6,2.1)),(TB,(1.3,-1.6,2.2)),(6.,(.5,-1.6,1.55))),lens=keys(t,(3.6,40.),(4.6,34.),(6.,40.)),f=8,focus=8.2,hand=.45,shake=2.3*hit(t,TB)),w='x',clip=.6),
]
if __name__=='__main__': main(build,pose,CUTS,dict(exposure=.15))
