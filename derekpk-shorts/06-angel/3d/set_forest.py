# verse 1: the forest road. Film 6.0 - 38.8 s (set time 19.5 - 53.3). He sings, the world falls down behind him
import deer
from film import *
V0=19.; SP=21.; X=lambda t:(t-V0)*SP; LANE=-1.9
def build():
    global car,man,O,ang
    reset('stierberg_sunrise',1.15,rad(200),((.62,.55,.40),5.2,(1,.80,.56),1.2)); GLASS[0]=(.24,.28,.27); car=Car(); man=Driver(); ang=Angel(.4) if REP[0] else None; O={}; x0,x1=-60,X(53.5)+230; ground(x0,x1); forest(x0,x1,seed=5,dens=.85); flakes(-20,x1,n=9000,h=8,w=9)
    SOFTZ[0]=.45; P=puffmat(); O['mat']=P
    # 1 a big fir that falls across the road just behind him
    # ... and four more before and after it: they go down like dominoes, one on every half beat of the song
    wd=[mat('twig',(.10,.06,.035),.8),mat('twig2',(.03,.06,.03),.9)]; T_=trees()
    for n,(b,side,z) in {'t2':(27.42,1,.92),**{f'd{k}':(TIME[0](10.502+.452625*k),-1 if k%2 else 1,(.80,1.02,.92,.86,1.05)[(k+2)%5]) for k in range(-8,3)}}.items():
        o=link(bpy.data.objects.new('fall',T_[0].data)); o.scale=(z,)*3; O[n]=(o,b,side,Cloud(16,P,seed=len(n)+int(b*7)%9),Chunks(12,wd,(.05,.16),seed=int(b*10),long=3.2)); O.setdefault('fallen',[]).append(n)
    # 2 the giant snowball
    r=2.7; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=r); o=bpy.context.object
    for v in o.data.vertices: q=v.co.normalized(); v.co=q*r*(1+.05*noise.noise(q*3)+.03*noise.noise(q*8)+.012*noise.noise(q*22))
    o.data.shade_smooth(); m=mat('ball',(.86,.89,.95),.75); N,L=nodes(m); bu=N.new('ShaderNodeBump'); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=5; nt.inputs['Detail'].default_value=8; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],nt.inputs['Vector']); L.new(nt.outputs[0],bu.inputs['Height']); bu.inputs['Strength'].default_value=.6; bu.inputs['Distance'].default_value=.12; L.new(bu.outputs[0],bsdf(m).inputs['Normal']); o.data.materials.append(m); O['ball']=o; O['ballc']=Cloud(26,P,seed=9); O['burst']=Cloud(80,P,seed=10); O['lumps']=[Chunks(70,[mat('lump',(.86,.89,.95),.8)],(.07,.30),seed=40+i,lump=True) for i in range(2)]
    # 3 things that fall from the sky: (model, size, turn, beat they land, where: behind the car (+ in front) and to the side)
    wood=[mat('wood',(.06,.03,.015),.5),mat('wood2',(.16,.08,.035),.6),mat('ivory',(.8,.78,.7),.4)]; asp=[mat('asp',(.05,.05,.055),.9),mat('ice',(.8,.85,.92),.6)]
    O['drop']=[]
    met=[mat('met',(.55,.56,.58),.35,1.),mat('met2',(.12,.13,.14),.5,.6)]; por=[mat('por',(.85,.85,.83),.25),mat('por2',(.6,.62,.64),.4)]
    # (model, size, beat it lands, dx from the car, y, pieces, breaks to bits)
    for i,(u,sz,n,dx,y,ch,wd) in enumerate([('8b6b1487',1.55,71,-4.5,-3.3,wood,1),('fe9bd661',1.9,72,5.0,1.25,met,0),('3350f810',1.75,73,5.5,-5.0,por,1),('f8bd7243',5.2,74,6.0,4.6,met,0),('a35cfc03',1.05,75,4.2,1.15,asp,0),('5c26a86f',9.0,76,-9.0,-.5,asp,0),
         ('8b6b1487',1.55,77.5,3.0,.95,wood,1),('f537e142',1.95,78.5,1.2,-5.0,met,0),('8b6b1487',1.55,79.5,-3.6,-2.2,wood,1),('90533f6a',1.0,80.5,2.6,.85,asp,0)]):
        h=load(u,size=sz); tint(h,.55,.72) if u=='8b6b1487' else None; T=bt(n); O['drop'].append((h,T,X(T)+dx,y,Chunks(30,ch,(.05,.16) if wd else (.03,.09),seed=i,long=2.4 if ch is wood else 1.),Cloud(12,P,seed=20+i),wd,i))
    O['bb']=[]; O['sh']={}; bpy.context.view_layer.update()          # the corners of every thing (so that it always stands ON the road, never in it), and the pieces of the pianos
    for i,(h,*_) in enumerate(O['drop']):
        I=h.matrix_world.inverted(); w=np.array([I@(o.matrix_world@v.co) for o in parts(h) for v in o.data.vertices]); a,b=np.percentile(w,.4,axis=0),np.percentile(w,99.6,axis=0); O['bb'].append([V((x,y,z)) for x in (a[0],b[0]) for y in (a[1],b[1]) for z in (a[2],b[2])])
        if O['drop'][i][6]: O['sh'][i]=Shards(h,12,seed=50+i)
    # 4 the sleigh
    snowman(); O['sleigh']=load('00dfee50',size=3.9); O['deer']=[]
    for i in range(4): q=Deer(.030); deer.dress(q.h,i,kids=9 if i>1 else 6); O['deer'].append(q)
    O['tr']=deer.Traces(12)
    global SKID; SKID=Cloud(44,P,seed=77)
def snowman():
    """he drives the sleigh: a snowman with a top hat, a red scarf and stick arms. His head hops when it bumps"""
    sn=mat('smsnow',(.90,.92,.96),.75); N,L=nodes(sn); bu=N.new('ShaderNodeBump'); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=16; nt.inputs['Detail'].default_value=8; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],nt.inputs['Vector']); L.new(nt.outputs[0],bu.inputs['Height']); bu.inputs['Strength'].default_value=.7; bu.inputs['Distance'].default_value=.02; L.new(bu.outputs[0],bsdf(sn).inputs['Normal'])
    co=mat('coal',(.012,.012,.013),.35); ca=mat('carrot',(.85,.22,.02),.5); sc=mat('scarf',(.55,.015,.02),.9); hb=mat('tophat',(.018,.018,.020),.6); wd=mat('stickarm',(.085,.05,.03),.9)
    def ball(r,loc,p,k=(1,1,1),m=sn,sub=4,w=.045):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r); o=bpy.context.object
        for v in o.data.vertices: q=v.co.normalized(); v.co=v.co*(1+w*noise.noise(q*2.1+V((r*9,0,0)))+w*.4*noise.noise(q*7))
        o.data.shade_smooth(); o.data.materials.append(m); o.parent=p; o.location=loc; o.scale=k; return o
    b=O['smb']=empty('snowman'); h=O['smh']=empty('snowhead'); ball(.44,(0,0,.32),b,(1,1.05,.86)); ball(.32,(0,0,.88),b,(1,1.04,.92)); [ball(.030,(.312-.02*abs(i),0,.80+.12*i),b,m=co,sub=2,w=.3) for i in (-1,0,1)]
    ball(.235,(0,0,.17),h); [ball(.030,(.205,y,.245),h,m=co,sub=2,w=.25) for y in (.080,-.080)]; [ball(.016,(.222-.35*y*y*4,y,.075+2.6*y*y),h,m=co,sub=2,w=.3) for y in (-.095,-.05,0,.05,.095)]
    cyl('nose',.032,.30,(.34,0,.165),ca,'X',parent=h,r2=.004); cyl('brim',.255,.022,(-.01,0,.345),hb,parent=h,n=40); cyl('crown',.165,.25,(-.01,0,.47),hb,parent=h,n=40,r2=.175); cyl('band',.171,.05,(-.01,0,.38),sc,parent=h,n=40)
    bpy.ops.mesh.primitive_torus_add(major_radius=.205,minor_radius=.052,major_segments=36,minor_segments=12); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(sc); o.parent=b; o.location=(0,0,1.135); o.scale=(1,1,.9)
    O['smt']=[mesh('scarftail',[(-.052*k,y+.05*k/12*math.sin(k*.8),.006*z) for k in range(13) for y,z in ((-.06,-1),(.06,-1),(.06,1),(-.06,1))],[(4*k+j,4*k+(j+1)%4,4*k+4+(j+1)%4,4*k+4+j) for k in range(12) for j in range(4)]+[(48,49,50,51)],sc,smooth=True) for _ in range(2)]
    O['sma']=deer.Traces(8,r=.017,sag=0.); [o.data.materials.__setitem__(0,wd) for o in O['sma'].o]
def drive(t,sl,Rs,v,z):
    """how the snowman sits, sways, is thrown up at the bumps and waves his arms. Returns his two hands"""
    j=[max(0.,t-a) for a in (48.42,49.3)]; b=sum(k*math.exp(-u*3.6)*abs(math.sin(u*8.2)) for u,k in zip(j,(1.,.45)) if u>0); fl=e(t,51.4,52.6)
    p=sl((-.22,0,.82+.16*b)); R_=Rs@ry(.10-.30*b+.10*math.sin(t*5.7)-.12*fl)@rx(.13*math.sin(t*3.8)); place(O['smb'],p,R_); show(O['smb'],v); hp=p+R_@V((0,0,1.17+.20*b+.012*abs(math.sin(t*9)))); place(O['smh'],hp,R_@rz(.45*math.sin(t*1.9)+.15*nz(t,95,3))@ry(-.20*b+.08*math.sin(t*8.1))@rx(.14*math.sin(t*4.4+1))); show(O['smh'],v); up=cl(b*1.7+.55*fl*(.5+.5*math.sin(t*13))); r=[]
    for i,sd in enumerate((-1,1)):
        s_=p+R_@V((.05,sd*.30,.96)); e_=p+R_@V((.30+.05*math.sin(t*7+sd),sd*(.50+.12*up),.92+.40*up)); h_=p+R_@V((.62-.30*up+.05*math.sin(t*11+sd),sd*(.30+.38*up),.98+.02*math.sin(t*9+sd)+.72*up+.09*up*math.sin(t*19+sd*2))); O['sma'].set(i*4,s_,e_,v); O['sma'].set(i*4+1,e_,h_,v)
        for k,(a,q) in enumerate(((.5,.05),(-.5,-.04))): d=(h_-e_).normalized(); O['sma'].set(i*4+2+k,h_-d*.03,h_+(Matrix.Rotation(a,3,V((0,0,1)))@d)*.13+V((0,0,q)),v)
        r.append(h_)
    for i,o in enumerate(O['smt']):                          # the two ends of the scarf flutter behind him
        place(o,p+R_@V((-.19,.05 if i else -.06,1.13)),R_@rz(.22*math.sin(t*9.5+i*2)+(.25 if i else -.2))@ry(.22*math.sin(t*12.3+i*1.4)+.12-.35*b)); show(o,v)
    return r
def fall_tree(t,cam):
    for n in O['fallen']:
        o,T,side,c,ch=O[n]; q=t-T; w=n=='t2'; x=X(T)-(3.0 if w else 6.85); ch.set(q,(x,4. if w else -1.5*side,.3),v=4.5,up=5.,drift=(3,0,0)); fallt=1.6; k=cl((q+fallt)/fallt); a=(k**4.6)*pi/2*.985        # far enough behind that no branch goes through the car (treefit); t2 = the last one: comes down right beside his window 
        if q>0: a=pi/2*.985+.035*math.exp(-q*5)*math.sin(q*26)
        place(o,(x,13.6 if w else 7.6 if side>0 else -9.5,-.1),rx(side*a) if side>0 else rx(-a)); c.set(q,cam,spray((x+.5,4.5 if w else -1.2 if side>0 else 1.2,0),v=5.5,up=2.6,size=(.5,2.1),life=1.6,drift=(5,0,0),wide=1.25))
TURN={1:3.45,7:2.0}                      # fridge and vending machine show their front to the camera
def falling(t,cam):
    D0=[x-X(T) for _,T,x,*_ in O['drop']]
    for h,T,x,y,ch,cd,wood,i in O['drop']:
        q=t-T; x+=SP*q if q<0 else 0 if wood else SP*(1-math.exp(-4.5*q))/4.5; z=max(0,(-q)*9+4.905*q*q) if q<0 else 0; show(h,-2.2<q<(0. if wood else 60)); w_=math.exp(-max(q,0)*5.5)*math.cos(max(q,0)*13.); ex,ey=(.05*(i%3-1),.03*(i%2)); yw=TURN.get(i,.5+i); rot=lambda q_:rz(yw)@rx(.5*math.sin(i*2.+q_*2.2))@ry(.45*math.cos(i+q_*1.8)); R=rot(q) if q<0 else rz(yw+.10*(1-math.exp(-q*4)))@rx(ex+(.5*math.sin(i*2.)-ex)*w_)@ry(ey+(.45*math.cos(i)-ey)*w_); lift=lambda R_:-min((R_@k_).z for k_ in O['bb'][i])          # it hits with one corner, rocks and then stands
        z+=lift(R)-(0 if wood or q<0 else .05*(1-math.exp(-q*9)))+(.22*abs(math.sin(q*10.))*math.exp(-q*5.) if q>0 and not wood else 0); place(h,(x,y,z),R,1 if q>-2.5 else .001)
        if wood: R0=rot(0.); O['sh'][i].set(q if q<9 else -1,(x,y,lift(R0)),R0,drift=(9.,0,0),v=3.6,up=4.2)
        ch.set(q,(X(T)+(x-X(t) if q<0 else 0)+(0 if q<0 else D0[i]),y,.2),v=6.5 if wood else 4,up=6.5 if wood else 4.5,drift=(12 if wood else 9,0,0)); big=2.2 if i==5 else 1.; cd.set(q,cam,spray((x if q<0 else X(T)+D0[i],y,0),v=3.4*big,up=1.9*big,size=(.3*big,1.25*big),life=1.1*big**.5,drift=(3,0,0)))
def snowball(t,cam):
    # rolls down the hill, just misses the front bumper... then follows him, and breaks on nothing at all
    T0=29.0; q=t-T0; o=O['ball']; r=2.7; T1=bt(67)     # 35.3
    y=keys(t,(27.6,24.),(29.0,2.2),(29.9,-1.9)); x=X(t)-4.9-.9*math.sin((t-29.5)*1.7)-9*(1-e(t,28.3,29.8))**2*0+keys(t,(28.2,0.),(30.6,-2.2),(33.6,.55),(34.6,.9),(35.2,-.4)); z=(r*.98 if abs(y)<4 else height(x,y)+r*.95)+.10*abs(math.sin(t*7)); al=27.4<t<T1; place(o,(x,y,z),Matrix.Rotation(t*8.2,3,'Y')@rx(-(24-y)/r),1 if al else .001); 
    O['ballc'].set(q if al else -1,cam,lambda i,qq,s:((x-1.5-((t*1.7+s[0])%1)*5,y+s[4]*2.6,.25+s[1]*1.0+((t*1.7+s[0])%1)*1.1),.5+1.3*((t*1.7+s[0])%1),.75*(1-((t*1.7+s[0])%1))*cl((t-27.6)*2)))
    b=t-T1; cx=X(T1)-3.9
    def boom(i,qq,s):
        a=s[0]*6.283; h=math.asin(s[1]*1.6-.6); rr=2.3*(.35+.65*s[2])+(5.5+4*s[3])*(1-math.exp(-qq*2.6))*(.35+.65*s[2]); go=(8.+17.*s[3])*(1-math.exp(-qq*1.3))/1.3; y_=-1.9+math.sin(a)*math.cos(h)*rr*.9; gr=0. if abs(y_)<4 else max(0.,height(cx+math.cos(a)*math.cos(h)*rr+go,y_)); up=max(.9+.8*s[3],2.4+math.sin(h)*rr*.75-.5*qq-gr)
        # a big flat cloud picture close to the road was cut off in a hard straight line: the lower it hangs, the smaller it is
        return (cx+math.cos(a)*math.cos(h)*rr+go,y_,gr+up),min(1.5+2.6*(1-math.exp(-qq*2.2))*(.6+s[2]*.7),up/.95),cl(1.25-qq/(1.1+.7*s[1]))**1.2*(.70+.30*s[3])
    O['burst'].set(b,cam,boom); [q_.set(b,(cx,-1.9,2.6-1.2*k),v=9+4*k,up=6.5+1.5*k,drift=(13+7*k,0,0)) for k,q_ in enumerate(O['lumps'])]
def sleigh(t,cam):
    # out of the sky, one centimetre over the roof, bounces on the road in front of him and is gone again
    a=45.4; k=t-a; dx=keys(t,(44.2,-46.),(46.2,-7.),(47.4,2.),(48.5,8.0),(50.2,8.5),(51.9,9.),(52.8,13.),(53.4,20.)); z=keys(t,(44.2,17.),(46.6,1.88),(47.5,1.80),(48.42,.0),(48.8,.55),(49.3,.02),(50.4,.35),(51.6,.8),(52.5,2.6),(53.4,6.0)); y=LANE+.5*math.sin(t*2.3)*e(t,47.6,48.6); pi_=keys(t,(44.2,.22),(46.4,.05),(47.6,.06),(48.4,.12),(48.9,-.05),(50.3,-.02),(51.5,-.14),(52.4,-.32),(53.3,-.42)); ro=.10*math.sin(t*3.1)+.16*nz(t,90,2); s=O['sleigh']; x=X(t)+dx; low_=cl(z/.9); pi_*=(.35+.65*low_); z=max(z,abs(pi_)*1.75+abs(ro)*.45); place(s,(x,y,z+.02),rz(.05*math.sin(t*2.6))@ry(pi_)@rx(ro)); v=43<t<53.4; show(s,v)
    for i,d in enumerate(O['deer']): u=5.5+2.75*(i//2); d.set(t,(x+u,y+(.75 if i%2 else -.75)+.06*math.sin(t*5+i),max(z+.10*math.sin(t*6+i*1.9)*low_+.05-pi_*u*.95,.03+1.1*abs(pi_)*(1-low_)+.05*abs(math.sin(t*11+i)))),rz(.06*math.sin(t*2.2+i))@ry(pi_*(.25+.75*low_)+.05*math.sin(t*11+i)*(.3+.7*low_)),sp=11.+.35*i,seed=i*1.7); show(d.h,v)
    Rs=rz(.05*math.sin(t*2.6))@ry(pi_)@rx(ro); at_=lambda i,q: O['deer'][i].h.location+O['deer'][i].h.rotation_quaternion@V(q); sl=lambda q: V((x,y,z+.02))+Rs@V(q)          # harness: from the belly strap back to the sleigh, front pair to the pair behind; reins over the backs
    hd=drive(t,sl,Rs,v,z)
    for i in range(4):
        for j,sd in enumerate((-1,1)): O['tr'].set(i*2+j,at_(i,(.06,sd*.29,.98)),sl((1.75,(.62 if i%2 else -.62)+sd*.20,.62)) if i<2 else at_(i-2,(.10,sd*.29,1.02)),v)
        O['tr'].set(8+i,at_(i,(.46,0,1.60)),hd[i%2],v)
    zf=lambda q: keys(q,(44.2,17.),(46.6,1.88),(47.5,1.80),(48.42,.0),(48.8,.55),(49.3,.02),(50.4,.35),(51.6,.8),(52.5,2.6),(53.4,6.0))
    def puff_(i,qq,s_):          # each puff is born where the runner touches the road, stays behind, grows and thins out (it used to switch on and off with the height of the sleigh)
        u=(t*1.7+s_[0])%1; tb=t-u/1.7; w=(1-sm((zf(tb)-.04)/.34))*(1+.9*math.exp(-max(0,tb-48.42)/.10)) if 48.42<=tb<51.6 else 0.
        return (x-1.3-u*6.5-u*u*2.,y+(.55 if i%2 else -.55)+s_[4]*(.12+.75*u),.08+u*(.35+.9*s_[1])),.10+.95*u**.7*(.7+.6*s_[2]),.62*w*sm(u*7)*(1-u)**1.5
    SKID.set(1. if 48.3<t<52.4 else -1,cam,puff_)
def pose(t,c,ft):
    y=LANE+.12*nz(t,3,.35); yaw=.012*nz(t,4,.4); car.cy=c.k.get('cy',0.); shake=hit(t,(24.263,.5),(27.42,.4),*[(d[1],.45) for d in O['drop']]); car.set(t,(X(t),y,0),yaw=yaw,dist=X(t),steer=.03*nz(t,5,.5),hand=.10*math.sin(t*1.7)+.06*nz(t,6,1.),bounce=1+2.5*shake); C=c.cam(t,ft)['p']
    tu=.38*math.sin((t-20)*.55)*(1-c.k.get('front',0)); man.sit(t,car,turn=tu,nod=.05,beat=beat(t),tap=1,one=c.k.get('one',0),f=singer(t,look=(.5*tu,.08)))
    show(car.o['B_glass'],not c.k.get('inside'))
    fall_tree(t,C); snowball(t,C); falling(t,C); sleigh(t,C)
    if c.k.get('rep') and ang:
        th=e(ft,163.42,163.80); kn=.10*math.sin(ft*5.)+.07*nz(ft,130,3); h=1.93+kn-.0*th+.12*th; hold(ang,ft,car,at=(-.2,.02),h=h,load=1.8*(1-th*.5),lean=-.10*th,push=(-.25*th,0)); q=max(0,ft-163.62); hh=O['drop'][0][0]; place(hh,car.at((-.12-.25*th-9*q,.0,ROOF+h+.03+3.2*q-6*q*q)),car.MR@rz(pi/2+.12*nz(ft,131,2)+.8*q)@rx(.10*nz(ft,132,3)+.10*math.sin(ft*4))@ry(-3.*q),1.); show(hh,True)
at=lambda t,p:V((X(t),LANE,0))+V(p)
CUTS=[
 # the whole forest from above, the camera sinks down to the car
 Shot(19.5,bt(43.0),lambda t,f:dict(p=at(t,keys(t,(19.5,(-34,15,19)),(22.7,(-17.5,3.6,6.6)))),to=at(t,keys(t,(19.5,(16,0,2)),(22.7,(-3,.1,.9)))),lens=keys(t,(19.5,30.),(22.7,37.)),f=5.6,focus=keys(t,(19.5,36.),(22.7,15.)),hand=.35)),
 # low in front of the car: the fir crashes down behind him
 Shot(bt(43.0),bt(48.5),lambda t,f:dict(p=(X(t)+lp(26.,6.3,(t-bt(43.0))/(bt(48.5)-bt(43.0))),LANE+3.3,lp(.95,1.35,(t-bt(43.0))/(bt(48.5)-bt(43.0)))),to=at(t,keys(t,(bt(43.0),(-3.,1.0,3.9)),(bt(48.5),(-2.5,.4,1.9)))),lens=lp(54.,27.,sm((t-bt(43.0))/(bt(48.5)-bt(43.0)))**.8),f=8,focus=lp(26.,6.5,(t-bt(43.0))/(bt(48.5)-bt(43.0))),hand=.5,shake=1.1*hit(t,*[O[n][1] for n in O['fallen'] if n!='t2']))),
 # inside: he sings, another one falls outside the back window
 Shot(bt(48.5),bt(53.0),lambda t,f:dict(p=car.at(keys(t,(bt(48.5),(.60,.10,1.215)),(bt(53.0),(.52,.10,1.215)))),to=car.at((-.2,.31,1.18)),lens=35,f=6.3,focus=.76,hand=.25,shake=1.0*hit(t,27.42)),front=1,inside=1,cy=-.12,look=dict(exposure=-.22)),
 # the snowball rolls down the hill and takes the road behind him
 Shot(bt(53.0),bt(58.5),lambda t,f:dict(p=at(t,keys(t,(27.9,(5.5,-6.6,1.1)),(30.9,(6.3,-4.6,1.35)))),to=at(t,(-3.0,.5,1.5)),lens=30,f=4.,focus=7.,hand=.5,shake=.35)),
 # right behind his head: the ball fills the back window
 Shot(bt(58.5),bt(63.0),lambda t,f:dict(p=at(t,(keys(t,(30.8,2.75),(33.3,2.45)),.62,1.30)),to=at(t,(-.6,.26,keys(t,(30.8,1.42),(33.3,1.60)))),lens=26,f=8.,focus=2.2,hand=.35,shake=.35)),
 # low in front, the ball nearly touches the bumper, it nearly touches the bumper, and then it bursts: he comes out of the cloud
 Shot(bt(63.0),bt(69.0),lambda t,f:dict(p=at(t,keys(t,(33.2,(4.6,2.7,.45)),(35.3,(6.6,1.9,.6)),(36.4,(8.2,1.2,.8)))),to=at(t,(-1.6,0,1.3)),lens=28,f=3.5,focus=keys(t,(33.2,6.),(36.4,7.6)),hand=.5,shake=1.5*hit(t,bt(67)))),
 # the piano's own view: it falls straight towards the little white car
 Shot(bt(69.0),bt(71.8),lambda t,f:dict(p=at(t,keys(t,(bt(69.),(-10.2,2.3,.62)),(bt(71.8),(-8.6,1.7,.50)))),to=at(t,keys(t,(bt(69.),(-1.5,.3,4.4)),(bt(70.4),(-2.,.2,3.0)),(bt(71.),(-2.2,.1,1.15)),(bt(71.8),(-1.,.1,1.2)))),lens=25,f=8,focus=6.,hand=.6,shake=2.*hit(t,bt(71)))),
 # low on the road: fridge, bathtub, satellite, safe, a whole container hit everywhere but on him
 Shot(bt(71.8),bt(76.8),lambda t,f:dict(p=at(t,keys(t,(37.6,(12.6,-1.2,1.05)),(40.4,(10.6,-.2,1.5)))),to=at(t,keys(t,(37.6,(1.,.3,2.5)),(bt(75),(.5,.3,1.9)),(40.4,(-1.5,.2,1.7)))),lens=27,f=8,focus=11,hand=.5,shake=1.3*hit(t,bt(72),bt(73),bt(74),bt(75),(bt(76),2.)))),
 # from the side: a piano in front, a vending machine beside, a piano behind, an anvil
 Shot(bt(76.8),bt(81.5),lambda t,f:dict(p=at(t,keys(t,(40.5,(5.4,-7.4,1.35)),(42.9,(7.4,-5.2,1.0)))),to=at(t,(.4,.0,1.7)),lens=27,f=8,focus=8.,hand=.5,shake=1.5*hit(t,bt(77.5),bt(78.5),bt(79.5),bt(80.5)))),
 # inside, happy as ever
 Shot(bt(81.5),bt(85.5),lambda t,f:dict(p=car.at(keys(t,(bt(81.5),(.60,.10,1.215)),(bt(85.5),(.48,.13,1.215)))),to=car.at((-.2,.36,1.185)),lens=41,f=4,focus=keys(t,(bt(81.5),.78),(bt(85.5),.68)),hand=.25),front=1,inside=1,cy=-.10),
 # the sleigh comes down over the roof
 Shot(bt(85.5),bt(91.0),lambda t,f:dict(p=at(t,keys(t,(45.,(9.5,3.4,.55)),(47.9,(13.5,4.2,.8)))),to=at(t,keys(t,(45.,(-9,0,5.0)),(46.5,(0,0,1.9)),(47.9,(4.5,0,1.5)))),lens=30,f=5.6,focus=11,hand=.6,shake=.5)),
 # it bangs down in front of him, sparks of snow, and takes off again
 Shot(bt(91.0),bt(96.5),lambda t,f:dict(p=at(t,keys(t,(47.9,(-3.2,5.2,2.1)),(50.7,(-5.4,4.4,2.5)))),to=at(t,(6.5,-.2,.9)),lens=27,f=5.6,focus=8,hand=.5,shake=1.5*hit(t,48.42,(49.3,.5)))),
 # low in front: the reindeer gallop, take off and fly right over the camera, he drives through under them
 Shot(bt(96.5),53.3,lambda t,f:dict(p=at(t,keys(t,(bt(96.5),(22.5,2.6,.75)),(52.3,(20.5,2.3,.8)),(53.35,(7.6,1.7,1.0)))),to=at(t,keys(t,(bt(96.5),(6.,.0,1.7)),(52.2,(6.,.0,2.7)),(53.3,(-.5,.1,1.55)))),lens=keys(t,(bt(96.5),36.),(53.3,28.)),f=8,focus=keys(t,(bt(96.5),9.),(52.3,14.),(53.3,7.)),hand=.5,shake=.4)),
# ---- much later in the film: who held the piano
 Memory(162.30,164.00,bt(71)-.55,bt(71)-.12,lambda t,f:dict(p=at(t,keys(f,(162.3,(4.0,1.9,1.75)),(163.2,(2.5,1.5,2.6)),(164.,(2.0,1.5,2.85)))),to=at(t,(-.2,0,3.0)),lens=keys(f,(162.3,22.),(163.2,28.),(164.,30.)),f=5.6,focus=keys(f,(162.3,4.2),(163.2,2.9),(164.,2.6)),hand=.3),'piano'),
]
HITS=[24.263,27.42]+[bt(n) for n in (67,71,72,73,74,75,76,77.5,78.5,79.5,80.5)]+[48.42]
TIME=fit(6.0,19.5,38.84,53.3,HITS)                     # film 6.0 - 38.84 s
if __name__=='__main__': main(build,pose,CUTS,dict(exposure=.15),TIME)
