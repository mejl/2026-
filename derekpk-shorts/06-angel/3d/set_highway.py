# chorus 1: the open road. Film 38.8 - 78.1 s (set time 53.3 - 92.5). Truck, jet, train, meteors, UFO, tornado
from film import *
V0=52.; SP=24.; X=lambda t:(t-V0)*SP; LANE=-1.9
TM=56.05                                  # the truck is right above him (time in the set)
TT=bt(130.0); XC=X(TT)-3.6                 # the train crosses just behind him
PL=64.6                                   # the jet is right above him
HB=.45262; MET=[(69.8+HB*i,(-1)**i) for i in range(18)]        # meteors: one on every half beat, left, right, left...
UF=79.4
def build():
    global car,man,O,ang
    reset('belfast_sunset_puresky',.62,rad(-20),((.80,.52,.24),6.5,(1,.52,.24),1.2)); O={}; car=Car(); man=Driver(); ang=Angel(.55) if REP[0] else None; x0,x1=-80,X(93)+260; hh=field(x0,x1); forest(x0,x1,seed=9,dens=.22,near=16,far=60); mountains(x0-900,x1+1500,haze=(.55,.42,.45),hz=.30,h=330); flakes(-20,x1,n=9000,h=8,w=9)
    P=puffmat((.90,.86,.90),.85); fi=firemat(); sk=smokemat(); wood=mat('pole',(.07,.05,.035),.9); O['P']=P
    for i,x in enumerate(np.arange(x0,x1,34.)):
        for q in (9.5,): 
            if abs(x-XC)>6: cyl('pole',.13,8.4,(x,q,3.6),wood); box('arm',(.1,2.0,.12),(x,q,7.3),wood)
    # the log truck and its logs
    O['truck']=load('7457a672',scale=1.); tint(O['truck'],.50,.78); bark=mat('bark',(.10,.065,.04),.95); cut=mat('cut',(.55,.36,.18),.8); O['log']=[]; r=random.Random(3)
    for i in range(11): h=empty('log'); a=.17+.07*r.random(); L_=3.0+2.0*r.random(); log_(a,L_,h,seed=i); O['log'].append((h,a,r.random(),r.random(),r.random()))
    O['tsnow']=Cloud(26,P,seed=4)
    # the jet
    O['jet']=load('28e20104',scale=1.32,turn=pi,ground=False)
    for m in bpy.data.materials:
        if m.name=='DefaultWhite' and m.node_tree:
            for n in m.node_tree.nodes:
                if n.type=='TEX_IMAGE': n.image=bpy.data.images.load(A+'lib/jet.png')
            bsdf(m).inputs['Roughness'].default_value=.3
    O['jsnow']=Cloud(34,P,seed=5)
    # railway and train
    iron=mat('iron',(.35,.30,.27),.35,1.); bal=mat('ballast',(.16,.15,.15),.95); red=mat('redl',(1,.05,.02),.4,Emission_Color=(1,.03,.01,1),Emission_Strength=8); wh=mat('sign',(.85,.85,.83),.5); rd=mat('signred',(.6,.02,.02),.5); O['lamp']=[]
    box('ballast',(3.6,170,.14),(XC,0,-.05),bal)
    for q in(-.72,.72): box('rail',(.08,170,.16),(XC+q,0,.05),iron)
    for y in np.arange(-84,84,.65):
        if abs(y)>4.4: box('tie',(2.5,.24,.14),(XC,y,.01),wood)
    for y,x in ((-5.4,XC-3.4),(5.4,XC+3.4)):
        cyl('post',.06,3.4,(x,y,1.7),wh)
        for a in(.6,-.6): box('cross',(.03,1.5,.2),(x,y,3.2),wh,rot=(a,0,0))
        for q in(.32,-.32): o=cyl('lamp',.11,.08,(x,y+q,2.45),red,'X'); O['lamp'].append((o,q))
    O['train']=load('d89f7d5a',scale=1.12,turn=-pi/2); w=load('5c26a86f',size=12.2,turn=pi/2); O['wag']=[w]+[copy(w,f'wag{i}') for i in range(4)]; O['steam']=Cloud(30,puffmat((.93,.93,.96),.9),seed=6); O['tr2']=Cloud(16,P,seed=8)
    # meteors
    lava=mat('lava',(.05,.03,.025),.9); N,L=nodes(lava); v=N.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=3.2; mr=N.new('ShaderNodeMapRange'); L.new(v.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=.0; mr.inputs[2].default_value=.16; mr.inputs[3].default_value=14.; mr.inputs[4].default_value=0; p=bsdf(lava); p.inputs['Emission Color'].default_value=(1,.27,.03,1); L.new(mr.outputs[0],p.inputs['Emission Strength'])
    O['met']=[]; rock=[mat('rock',(.05,.045,.045),.95),mat('rock2',(.12,.11,.11),.9),lava]
    for i,(T,s) in enumerate(MET):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=.62); o=bpy.context.object
        for vv in o.data.vertices: vv.co*=1+.22*noise.noise(vv.co*2.3+V((i,0,0)))
        o.data.materials.append(lava); dx=(6.5,3.8,7.5,2.6)[i%4]; at=(X(T)+dx,LANE+pathy(T+dx/SP)-0+s*2.35,0); O['met'].append((o,T,at,V((-.35,s*.55,1)).normalized(),Cloud(9,fi,seed=40+i),Cloud(12,sk,seed=60+i),Blast(T,at,fi,sk,P,rock,1.15,seed=80+i)))
    # the UFO
    O['ufo']=load('3e10fb1b',scale=.034,kill=('beam','Beam'))
    b=cyl('beam',3.6,16,(0,0,0),bpy.data.materials.new('beam'),n=48,r2=1.7); O['beam']=b; m=b.data.materials[0]; m.use_nodes=True; N,L=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(.45,1,.85,1); em.inputs[1].default_value=1.1; tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); tc=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sx.inputs[0]); mr=N.new('ShaderNodeMapRange'); L.new(sx.outputs[2],mr.inputs[0]); mr.inputs[1].default_value=-8; mr.inputs[2].default_value=8; mr.inputs[3].default_value=.10; mr.inputs[4].default_value=.42; L.new(mr.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],ou.inputs[0]); b.visible_shadow=False
    l=bpy.data.lights.new('ub','SPOT'); l.energy=9000; l.color=(.5,1,.85); l.spot_size=rad(34); l.spot_blend=.4; O['ulight']=link(bpy.data.objects.new('ub',l)); O['drop']=Cloud(14,P,seed=33); O['up']=Chunks(46,[mat('uplump',(.86,.89,.95),.8)],(.04,.20),seed=61,lump=True); twister()
def twister():
    # it chases him from 83.9 on: a house, a tractor, a bathtub, a piano and five cows fly around in it
    TW['fun'],TW['turn']=funnel(r0=1.9,r1=20.,col=(.125,.110,.115),glow=.05,layers=((1.,2.6,.80),(1.3,1.9,.46),(.7,3.6,.8))); TW['dust']=Cloud(34,puffmat((.52,.47,.47),.55),seed=110); TW['deb']=Cloud(0,[bpy.data.materials.new('x')]) ; r=random.Random(8); dm=[mat('deb',(.10,.07,.05),.9),mat('deb2',(.35,.35,.36),.8),mat('deb3',(.30,.05,.04),.8)]
    TW['bits']=[(box('bit',(r.uniform(.05,.12),r.uniform(.1,.35),r.uniform(.3,1.6)),(0,0,-9),r.choice(dm)),r.uniform(.6,15),r.uniform(1.2,2.3),r.random()*6.28,r.uniform(.8,1.3)) for _ in range(46)]
    # model, size, height in the storm, radius, speed around, start angle
    TW['o']=[(load(u,size=sz,ground=False,kill=k),hh,rr,sp,ph,i) for i,(u,sz,hh,rr,sp,ph,k) in enumerate((('b8375c5e',10.5,15.5,9.5,.75,.4,('grass','Grass','ground','Ground','Plane')),('278fc1e0',5.2,6.6,7.6,1.0,2.6,()),('3350f810',1.75,4.6,5.2,1.7,4.1,()),('fe9bd661',1.9,6.6,6.0,1.5,1.0,()),('5a0d2e4d',1.6,3.4,4.8,1.8,2.9,()),('f537e142',1.95,11.,7.6,1.25,5.2,())))]
    TW['cow']=[(Beast('Cow_Black_01' if i%2 else 'Cow_Brown_01','cow'),2.6+1.9*i,4.6+.8*i,1.55-.12*i,i*1.9+.6) for i in range(5)]
TW={}
def storm(t,cam,c):
    on=c.k.get('storm',t>78); q=t-83.9; x=X(t)+keys(t,(83.9,-26.),(86.0,-12.5),(92.5,-10.5)); y=LANE+2.0*math.sin(t*1.1); h=TW['fun']; place(h,(x,y,-.2),rx(.05*math.sin(t*1.7))@ry(.10+.04*math.sin(t*1.3))); show(h,on); TW['turn'](t)
    TW['dust'].set(1 if on else -1,cam,lambda i,qq,s:((x+(2.+5.5*((t*.9+s[0])%1))*math.cos(-t*3.4+s[1]*6.28),y+(2.+5.5*((t*.9+s[0])%1))*math.sin(-t*3.4+s[1]*6.28),.4+2.8*((t*.9+s[0])%1)*s[2]),1.+2.3*((t*.9+s[0])%1),.75*(1-((t*.9+s[0])%1))*cl(((t*.9+s[0])%1)*6)))
    for o,hh,w,ph,rr in TW['bits']: a=-t*w*1.9+ph; r=(2.2+hh*.42)*rr; z=hh+1.2*math.sin(t*.9+ph); place(o,(x+r*math.cos(a),y+r*math.sin(a),z) if on else (0,0,-9),rz(a)@rx(t*5*rr)@ry(t*3.3+ph))
    for m,hh,rr,sp,ph,i in TW['o']:
        a=-(t-84)*sp*1.35+ph; z=hh+1.0*math.sin(t*1.3+i*2); p=V((x+rr*math.cos(a),y+rr*math.sin(a),z)); R=rz(a*1.2)@rx(.35*math.sin(t*1.1+i)+(t*1.3 if i>1 else .25))@ry(.4*math.sin(t*.9+i*1.7)); place(m,p,R); show(m,on)
    for i,(w,hh,rr,sp,ph) in enumerate(TW['cow']):
        a=-(t-84)*sp*1.35+ph; p=V((x+rr*math.cos(a),y+rr*math.sin(a),hh+.8*math.sin(t*1.6+i*2))); R=rz(a-pi/2)@rx(.8*math.sin(t*.8+i*1.3))@ry(.7*math.sin(t*1.0+i)-t*.6*(i%2))
        if i==0 and c.k.get('cowin'): k=t-89.4; p=car.at((lp(-4.2,-1.72,e(k,0,1.9)),-1.95-.10*math.sin(t*2.1),-.06+.07*math.sin(t*1.7))); R=rz(.30+.10*math.sin(t*1.3))@rx(.16*math.sin(t*1.1))@ry(.10*math.sin(t*1.9)-.06)
        w.set(t,p,R,kick=1.,sp=8+i*.7,seed=i*3,look=((.95,.05) if i==0 and c.k.get('cowin') else (0,0))); show(w.root,on)
def pathy(t):
    """he steers with the music: that is what saves him from the meteors"""
    k=e(t,69.4,70.2)*(1-e(t,77.6,78.3)); return k*1.15*math.sin((t-MET[0][0])/HB*pi+pi/2)*-1
def truck(t,cam,up=0.):
    q=t-TM; k=cl((q+.85)/1.7); z=2.75+2.35*max(0,1-(q/.85)**2) if abs(q)<.85 else 0; roll=2*pi*sm(k); y=keys(t,(TM-2.2,1.95),(TM-1.0,-1.0),(TM-.2,-1.9),(TM+.9,-1.2),(TM+2.4,2.0)); R=rz(pi+.10*math.sin((t-TM)*5)*(abs(q)<2.2))@rx(roll+.05*math.sin(t*9)*(q>.85)*math.exp(-(q-.85)*2)); c=V((X(TM)-20*q,y,(z if abs(q)<.85 else 2.62)+up)); h=O['truck']; place(h,c-R@V((0,0,2.62)),R); show(h,q>-6 and q<5)
    for j,(l,a,r1,r2,r3) in enumerate(O['log']):
        # logs fall out and hop towards him, one on every beat, always just over the roof or just beside it
        T=TM+.9+j*.263; d=t-T; hop=2.55 if j%2==0 else .9; yy=(LANE+(r1-.5)*.8) if j%2==0 else (LANE+(3.3 if j%4==1 else -2.9)); per=.62+.1*r2; ph=((d/per)+.5)%1; zz=a+hop*4*ph*(1-ph)*(1 if abs(d)<per/2 else .45); x=X(T)+(-7.5)*d; b_=math.exp(-((x-cam[0])/2.6)**2)*cl(2.5-abs(yy-cam[1])*.3); zz+=b_*max(0,cam[2]+1.75-zz); on=t>TM-.05 and d<3; k=cl((t-TM)/.5); place(l,(x,yy,lp(5.6,zz,k)) if on else (0,0,-9),rz((r2-.5)*.9+d*1.3*(r3-.5))@rx((r3-.5)*.5)@ry(-d*7))
    O['tsnow'].set(q+.9,cam,spray((X(TM)+17,-1.5,0),v=5,up=2.4,size=(.5,2.3),life=1.5,drift=(-9,0,0))) if q<.8 else O['tsnow'].set(q-.86,cam,spray((X(TM)-17,-1.2,0),v=7,up=3.0,size=(.6,2.8),life=1.8,drift=(-9,0,0)))
def jet(t,cam,c,up=0.):
    q=t-PL; x=X(t)+keys(t,(PL-4.2,-150.),(PL-1.6,-30.),(PL,-1.5),(PL+1.5,17.),(PL+4,95.)); z=keys(t,(PL-4.2,40.),(PL-1.5,8.9),(PL-.6,7.52),(PL+.7,7.50),(PL+1.5,7.42),(PL+3,7.40))+up; h=O['jet']; place(h,(x,LANE+.25*math.sin(t*1.3),z),ry(-.055*(1-e(t,PL-1.4,PL-.2))*1.6-.02*math.sin(t*3))@rx(.035*math.sin(t*2.1)+.02*nz(t,70,3))); show(h,-5<q<5 and not c.k.get('nojet'))
    O['jsnow'].set(1 if -2.4<q<3 else -1,cam,lambda i,qq,s:((x-9-((t*1.4+s[0])%1)*16,LANE+(7.4 if i%2 else -7.4)+s[4]*(1.5+3*((t*1.4+s[0])%1)),.3+((t*1.4+s[0])%1)*2.6*s[1]),.8+2.6*((t*1.4+s[0])%1),.7*(1-((t*1.4+s[0])%1))*cl(((t*1.4+s[0])%1)*6)*cl((q+2.4)*1.5)*cl((3-q))))
def train(t,cam):
    v=27.; y=(t-TT)*v; tr=O['train']; place(tr,(XC,-y+(-8.6)*-1-1.2,.12),rz(.004*math.sin(t*9))); on=TT-4<t<TT+4; show(tr,on); y0=-y+8.6-1.2
    for i,w in enumerate(O['wag']): place(w,(XC,y0+14.8+i*12.7,.95+.02*math.sin(t*11+i)),rz(0)); show(w,on)
    for o,q in O['lamp']: o.hide_render=False; place(o,o.location if False else o.location,None,1. if (math.sin(t*12)>0)==(q>0) else .25)
    O['steam'].set(1 if on else -1,cam,lambda i,qq,s:((XC+s[4]*.7*(1+3*((t*.8+s[0])%1)),y0-5.6+((t*.8+s[0])%1)*21,4.9+((t*.8+s[0])%1)*(2.4+2.4*s[1])),.55+2.7*((t*.8+s[0])%1),.85*(1-((t*.8+s[0])%1))**.8*cl(((t*.8+s[0])%1)*9)))
    O['tr2'].set(t-TT+.15,cam,spray((XC,-1.,0),v=6,up=1.6,size=(.5,2.0),life=1.6,drift=(1,-9,0)))
HITM={4:.165,5:.165}              # in the memory he hits these two away, so many seconds before they land
def block(i):
    """where and how the angel meets meteor i: (second, place, direction it comes from)"""
    o,T,at,d=O['met'][i][:4]; C=V(at)+d*(HITM[i]*46); u=(V((X(T-HITM[i]),LANE,1.2))-C).normalized(); return T-HITM[i],C,u
def meteors(t,cam,rep=False):
    for i,(o,T,at,d,tr,tk,b) in enumerate(O['met']):
        q=t-T; k=max(0,-q); on=-1.6<q<0; p=V(at)+d*(k*46)
        if rep and i in HITM:
            Tc,C,u=block(i)
            if t<Tc: p=C-u*46*(Tc-t); d=-u
        place(o,p if on else (at[0],at[1],-5),rz(q*6)@rx(q*7+i)); 
        tr.set(1 if on else -1,cam,lambda j,qq,s:(p+d*(.35+j*.62)+V((s[4]*.12*j*.4,(s[1]-.5)*.2*j*.4,0)),.78-.045*j,.95*(1-j/9.5))); tk.set(1 if -1.6<q<1.4 else -1,cam,lambda j,qq,s:(V(at)+d*max(k*46,0)+d*(5+j*2.1+s[0])+V((s[4]*.5,(s[1]-.5)*.8,0)),.8+.16*j,.55*(1-j/12.5)*cl(1-max(q,0)/1.3))); b.set(t,cam)
H0=16.2
NB=[False]
def ufo(t,cam):
    q=t-UF; h=O['ufo']; on=77.5<t<87; x=X(t)+keys(t,(77.6,60.),(79.0,0.),(83.0,0.),(84.4,30.),(85.4,160.)); z=keys(t,(77.6,40.),(79.0,0.),(83.0,0.),(84.0,8.),(85.4,60.)); place(h,(x,LANE+.15*math.sin(t*2.2),z+H0),rz(t*1.4)@rx(.05*math.sin(t*2.7))@ry(.05*math.cos(t*2.3))); show(h,on)
    bz=z+H0; bk=cl((t-78.9)*4)*cl((82.75-t)*8); place(O['beam'],(x,LANE,bz-8.2) if bk>.01 and not NB[0] else (0,0,-60),None,(max(bk,.01),max(bk,.01),1)); place(O['ulight'],(x,LANE,bz-.5) if bk>.01 else (0,0,-60),rz(0))
    # snow lumps from the road float up around the car in the light
    for i,(o,(a,b_,c_,ax,w)) in enumerate(zip(O['up'].o,O['up'].p)):
        u=((t-79.2)*(.16+.12*b_)+c_)%1; rr=1.6+1.7*((i*.618)%1); rise=max(0,t-79.1)*2.4; h=u*min(rise,8.2); up=bk>.5 and t<82.62; hh=h if up else max(-2.,h-4.9*max(0,t-82.62)**2); place(o,(x+rr*math.cos(a+t*.8),LANE+rr*.9*math.sin(a+t*.8),hh+.05) if 79.1<t<83.6 else (0,0,-30),Matrix.Rotation(t*w*.35,3,ax))
    O['drop'].set(t-83.02,cam,spray((X(83.02),LANE,0),v=6.5,up=1.5,size=(.4,1.7),life=1.2,drift=(9,0,0)))
def lift(t): return keys(t,(79.3,0.),(80.4,2.4),(82.3,3.1),(82.62,2.95))*(1 if t<82.62 else max(0,1-((t-82.62)/.40)**2))+(.28*abs(math.sin((t-83.02)*9))*math.exp(-(t-83.02)*5) if t>83.02 else 0)
def pose(t,c,ft):
    cars(t,c,ft); C=c.cam(t,ft)['p']; show(car.o['B_glass'],not c.k.get('inside'))
    NB[0]=bool(c.k.get('nobeam')); r=c.k.get('rep'); truck(t,C,1.05 if r=='truck' else 0.); jet(t,C,c,.98 if r=='jet' else 0.); train(t,C); meteors(t,C,r=='met'); ufo(t,C); storm(t,C,c); angel(t,c,ft)
def mpos(t):
    """the way the angel flies from the first meteor to the second"""
    a_,b_=block(4),block(5); pl=lambda b,q:b[1]+b[2]*.95+V((SP*.9*(q-b[0]),0,0)); m=sm((t-a_[0]-.07)/(b_[0]-a_[0]-.15)); return pl(a_,t).lerp(pl(b_,t),m)+V((0,0,.7*math.sin(pi*m)))
def angel(t,c,ft):
    r=c.k.get('rep')
    if not ang: return
    if r=='truck': hold(ang,ft,car,at=(-.25,.05),h=2.03+.02*math.sin(ft*9),load=1.6)
    elif r=='jet': press(ang,ft,car,x=.55,k=.95+.05*math.sin(ft*7))
    elif r=='met':
        a_,b_=block(4),block(5); pl=lambda b,q:b[1]+b[2]*.95+V((SP*.9*(q-b[0]),0,0)); m=sm((t-a_[0]-.07)/(b_[0]-a_[0]-.15)); p=pl(a_,t).lerp(pl(b_,t),m)+V((0,0,.7*math.sin(pi*m))); u=(-a_[2]).lerp(-b_[2],m); yw=lp(math.atan2(-a_[2].y,-a_[2].x),math.atan2(-b_[2].y,-b_[2].x)-(0 if True else 0),m); k=max(math.exp(-((t-a_[0]+.005)/.05)**2),math.exp(-((t-b_[0]+.005)/.05)**2)); R=rz(yw)@ry(-.45); shield(ang,ft,p-R@V((0,0,1.25)),R,k=k,flap=7)
def cars(t,c,ft):
    y=LANE+.10*nz(t,3,.35)+pathy(t); dy=(pathy(t+.02)-pathy(t-.02))/.04; yaw=.010*nz(t,4,.4)+math.atan2(dy,SP)*1.6; L_=lift(t); air=cl(L_/1.2); sp=2*pi*sm((t-79.8)/2.5) if t>79.8 else 0; k=hit(t,*[(m[0],.30) for m in MET],(TT,.5),(83.02,1.6)); car.set(t,(X(t),y,L_),yaw=yaw+sp,pitch=air*.10*math.sin(t*2.3),roll=air*.16*math.sin(t*1.9)-dy*.010,dist=X(t),steer=dy*.028,hand=dy*.13+.08*math.sin(t*1.7),bounce=1+2.5*k)
    pr=c.k.get('pray',lambda t:0)(ft); tu=.38*math.sin((ft-20)*.55)*(1-c.k.get('front',0)); f=singer(ft,look=(.5*tu,.08))
    if pr>.01: f=singer(ft,look=(0,0),eyes=1-pr*.999,talk=max(sing(ft)*(1-pr),pr*talkv(ft)),smile=.55)
    man.sit(ft,car,pray=pr,turn=tu*(1-pr),nod=.03,beat=beat(ft)*c.k.get('dance',1.),groove=c.k.get('dance',1.),tap=1-pr,f=f)
def talkv(t): return voice(t)
at=lambda t,p:V((X(t),LANE,0))+V(p)
SL=(55.40,58.60,TM-.62,TM+.62); slow=lambda t:lp(SL[2],SL[3],(t-SL[0])/(SL[1]-SL[0])); aft=lambda t:t-58.60+TM+.62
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
 Shot(64.00,66.70,lambda t,f:dict(p=at(t,keys(t,(64.,(7.0,-4.4,.50)),(66.7,(8.4,-4.8,.60)))),to=at(t,keys(t,(64.,(-1.2,.3,1.9)),(65.4,(-.6,.3,2.2)),(66.7,(2.4,.3,2.6)))),lens=25,f=8,focus=7,hand=.5,shake=.8)),
 # the crossing: the train is as close as a train can be
 Shot(66.70,69.90,lambda t,f:dict(p=at(t,keys(t,(66.7,(8.6,-3.0,.85)),(68.6,(7.2,-3.2,.95)),(69.9,(8.4,-2.9,.9)))),to=at(t,keys(t,(66.7,(-1.5,1.6,1.35)),(TT,(-1.5,1.0,1.5)),(69.9,(-3.,.2,1.5)))),lens=24,f=8,focus=8,hand=.5,shake=1.8*hit(t,(TT,1.5),(TT+.3,1.))),nojet=1),
 # meteors: he swings left and right with the music
 Shot(69.90,72.60,lambda t,f:dict(p=at(t,keys(t,(69.9,(17.5,.6,.9)),(72.6,(14.,-.4,.8)))),to=at(t,(0,.1,1.5)),lens=42,f=6.3,focus=14,hand=.5,shake=1.3*hit(t,*[m[0] for m in MET]))),
 Shot(72.60,75.20,lambda t,f:dict(p=car.at((.62,.10,1.18)),to=car.at((-.25,.33,1.06)),lens=26,f=5.6,focus=.85,hand=.3,shake=.6*hit(t,*[m[0] for m in MET])),front=1,inside=1,dance=2.2),
 Shot(75.20,78.10,lambda t,f:dict(p=at(t,keys(t,(75.2,(15.5,-4.5,6.8)),(78.1,(17.5,3.5,5.2)))),to=at(t,(1.5,.4,.4)),lens=30,f=8,focus=16,hand=.5,shake=1.0*hit(t,*[m[0] for m in MET]))),
 # the UFO picks him up, turns him around once, and puts him back
 Shot(78.10,80.70,lambda t,f:dict(p=at(t,keys(t,(78.1,(7.6,-3.8,.60)),(80.7,(6.6,-5.4,.75)))),to=at(t,keys(t,(78.1,(.5,0,5.6)),(80.7,(0,0,5.8)))),lens=17,f=8,focus=8,hand=.4)),
 Shot(80.70,82.40,lambda t,f:dict(p=car.at((keys(t,(80.7,.52),(82.4,.44)),-.40,1.20)),to=car.at((-.16,.42,1.14)),lens=23,f=5.6,focus=.95,hand=.3),front=1,inside=1,nobeam=1,look=dict(exposure=-.10)),
 Shot(82.40,83.90,lambda t,f:dict(p=at(t,(8.6,3.4,.5)),to=at(t,(0,0,1.7)),lens=30,f=6.3,focus=8.,hand=.4,shake=2.2*hit(t,83.02))),
 # the tornado comes up behind him with half a farm in it
 Shot(83.90,86.20,lambda t,f:dict(p=at(t,keys(t,(83.9,(8.0,-2.8,.5)),(86.2,(6.8,-2.2,.5)))),to=at(t,keys(t,(83.9,(-3,.4,4.6)),(86.2,(-2.5,.3,3.6)))),lens=20,f=8,focus=7.6,hand=.6,shake=.5)),
 Shot(86.20,88.30,lambda t,f:dict(p=at(t,keys(t,(86.2,(-1.0,-9.2,2.4)),(88.3,(4.2,-9.4,1.5)))),to=at(t,keys(t,(86.2,(-4.5,0,3.4)),(88.3,(-3.5,0,3.2)))),lens=22,f=8,focus=10,hand=.6,shake=.6)),
 # inside: he prays again. A cow looks in through the side window
 Shot(88.30,92.50,lambda t,f:dict(p=car.at((.60,.44,1.22)),to=car.at((-.30,.06,1.08)),lens=22,f=5.6,focus=.84,hand=.25,shake=.25),front=1,inside=1,cowin=1,pray=lambda t:e(t,89.5,90.0)*(1-e(t,92.1,92.6))),
# ---- the same moments again, much later in the film: now we see who did it
 Memory(159.68,162.30,71.238,72.105,lambda t,f:dict(p=mpos(t)+keys(f,(159.68,(4.4,-2.6,1.5)),(162.3,(3.6,-3.2,1.9))),to=mpos(t).lerp(at(t,(0,0,1.2)),.22),lens=24,f=8,focus=4.8,hand=.3,shake=.6*hit(t,block(4)[0],block(5)[0])),'met',look=dict(exposure=.1)),
 Memory(166.36,168.22,TM-.27,TM+.29,lambda t,f:dict(p=at(t,keys(f,(166.36,(3.9,-2.5,1.85)),(168.22,(3.1,-3.1,2.05)))),to=at(t,(-.2,.05,2.75)),lens=22,f=8,focus=4.4,hand=.3,shake=.3),'truck',look=dict(exposure=.1)),
 Memory(168.22,169.92,PL-.15,PL+.40,lambda t,f:dict(p=at(t,keys(f,(168.22,(2.9,-1.7,2.15)),(169.92,(2.2,-2.2,2.2)))),to=at(t,(-.35,.0,1.95)),lens=25,f=8,focus=3.0,hand=.3,shake=.7),'jet',look=dict(exposure=.1)),
]
TIME=fit(38.84,53.3,78.10,92.5,[TT]+[m[0] for m in MET]+[83.02])
if __name__=='__main__': main(build,pose,CUTS,dict(exposure=-.05,look='AgX - High Contrast'),TIME)
