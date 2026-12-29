# the end: the little church. Film 209.66 - 241.7. The car stops, the angel slides off the roof ... and then he hears the last prayer
from night import *
from church import church,mound
from rex import Rex
from sea import Shark
from feather import feather
from set_final import fur,catlook,HID,put,off
from firework import *
T0=209.66; TS=214.90; TE=241.70; CX=27.; FR=2.36
xc=lambda t:-33.*(1-cl((t-T0)/(TS-T0)))**1.9
TH,HO=218.60,224.60                                            # his two sentences
CUT=(T0,213.30,217.30,221.60,223.70,227.75,230.35,233.45,238.05,TE)
def star(p,cam_,size):
    m=bpy.data.materials.new('star'); m.use_nodes=True; N,L=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.86,.62,1); tr=N.new('ShaderNodeBsdfTransparent'); ad=N.new('ShaderNodeAddShader'); L.new(tr.outputs[0],ad.inputs[0]); L.new(em.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],ou.inputs[0]); uv=N.new('ShaderNodeUVMap'); s=N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0],s.inputs[0])
    def mth(op,a,b=None):
        n=N.new('ShaderNodeMath'); n.operation=op
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: L.new(v,n.inputs[i])
        return n.outputs[0]
    x=mth('ABSOLUTE',mth('MULTIPLY',mth('SUBTRACT',s.outputs[0],.5),2.)); y=mth('ABSOLUTE',mth('MULTIPLY',mth('SUBTRACT',s.outputs[1],.5),2.)); r=mth('SQRT',mth('ADD',mth('MULTIPLY',x,x),mth('MULTIPLY',y,y))); glow=mth('POWER',mth('MAXIMUM',mth('SUBTRACT',1.,mth('MULTIPLY',r,1.05)),0.),7.); core=mth('DIVIDE',.0011,mth('ADD',mth('MULTIPLY',r,r),.0006))
    ray=lambda a,b:mth('MULTIPLY',mth('EXPONENT',mth('MULTIPLY',a,-95.)),mth('POWER',mth('MAXIMUM',mth('SUBTRACT',1.,b),0.),3.)); su=mth('ADD',mth('ADD',mth('MULTIPLY',core,mth('MAXIMUM',mth('SUBTRACT',1.,r),0.)),mth('MULTIPLY',glow,.55)),mth('ADD',mth('MULTIPLY',ray(x,mth('MULTIPLY',y,1.0)),1.5),mth('MULTIPLY',ray(y,mth('MULTIPLY',x,1.5)),1.1))); k=N.new('ShaderNodeValue'); k.outputs[0].default_value=1.5; L.new(mth('MULTIPLY',su,k.outputs[0]),em.inputs[1])
    o=mesh('star',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)],m); u=o.data.uv_layers.new(name='UVMap'); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; o.location=p; o.scale=(size,)*3; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(V(cam_)-V(p)).to_track_quat('Z','Y'); o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; return k
SR=None
def tracks():
    """pressed snow behind the four wheels; it only exists where the car has already been (O['tk'] = place of the front wheels)"""
    m=mat('track',(.74,.79,.88),.85); N,L=nodes(m); p=bsdf(m); ou=next(n for n in N if n.type=='OUTPUT_MATERIAL'); g=N.new('ShaderNodeNewGeometry'); sx=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],sx.inputs[0]); v=N.new('ShaderNodeValue'); O['tk']=v; lt=N.new('ShaderNodeMath'); lt.operation='LESS_THAN'; L.new(sx.outputs[0],lt.inputs[0]); L.new(v.outputs[0],lt.inputs[1])
    uv=N.new('ShaderNodeUVMap'); su=N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0],su.inputs[0]); def_=lambda op,a,b:(lambda n:([L.new(q,n.inputs[i]) if not isinstance(q,(int,float)) else setattr(n.inputs[i],'default_value',q) for i,q in enumerate((a,b))],setattr(n,'operation',op),n.outputs[0])[2])(N.new('ShaderNodeMath'))
    e_=def_('ABSOLUTE',def_('SUBTRACT',su.outputs[1],.5),0.); w=def_('SINE',def_('ADD',def_('MULTIPLY',su.outputs[0],52.),def_('MULTIPLY',e_,16.)),0.); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.010; L.new(w,bp.inputs['Height']); L.new(bp.outputs[0],p.inputs['Normal'])
    nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=7.; nt.inputs['Detail'].default_value=5; L.new(g.outputs['Position'],nt.inputs['Vector']); ed=N.new('ShaderNodeMapRange'); L.new(def_('ADD',e_,def_('MULTIPLY',nt.outputs[0],.16)),ed.inputs[0]); ed.inputs[1].default_value=.42; ed.inputs[2].default_value=.56; ed.inputs[3].default_value=1.; ed.inputs[4].default_value=0.; sa=N.new('ShaderNodeMapRange'); L.new(sx.outputs[0],sa.inputs[0]); sa.inputs[1].default_value=-44; sa.inputs[2].default_value=-26
    L.new(def_('MULTIPLY',def_('MULTIPLY',ed.outputs[0],lt.outputs[0]),sa.outputs[0]),p.inputs['Alpha']); xs=np.arange(-46,3.01,.25); vs=[]; fs=[]; us=[]
    for q in(-.76,.76):
        b=len(vs)
        for x in xs:
            for k in range(3): y=LANE+q+(k-1)*.115; z=max(.012-max(0,x+6)*.014,height(x,y))+.005; vs.append((float(x),y,z)); us.append((float(x),k/2))
        fs+=[(b+i*3+j,b+(i+1)*3+j,b+(i+1)*3+j+1,b+i*3+j+1) for i in range(len(xs)-1) for j in range(2)]
    o=mesh('tracks',vs,fs,m); u=o.data.uv_layers.new(); [setattr(u.data[l.index],'uv',us[l.vertex_index]) for l in o.data.loops]
def doorstep(c):
    """the snow in front of the church door is low, so that one can walk in (it had grown up to the little roof over the door)"""
    d=next(o for o in c.children_recursive if o.type=='MESH' and any(s.material and 'doorglow' in s.material.name for s in o.material_slots)); bpy.context.view_layer.update(); q=d.matrix_world@(sum((V(b) for b in d.bound_box),V())/8); sn=next(o for o in bpy.data.objects if o.name.startswith('snowground'))
    for v in sn.data.vertices:
        w=sn.matrix_world@v.co; dy=abs(w.y-q.y)
        if q.x-7<w.x<q.x+1. and dy<5.: v.co.z=min(v.co.z,q.z-1.10+1.5*sm((dy-2.2)/2.8)+1.2*sm((q.x-w.x-4.5)/2.5))
    sn.data.update()
def build():
    global car,man,a,gl,sh,au,O,stark,SR
    reset('night_sky',.040,rad(150),((-.45,.62,.64),.30,(.45,.62,1.),1.5)); O={}; r=random.Random(4)
    ground(-150,150,road=False); mesh('road',[(-150,-4.3,0),(-9,-4.3,0),(-6,-1,-.02),(-6,1,-.02),(-9,4.3,0),(-150,4.3,0)],[(0,1,2,3,4,5)],road_mat()); ms=snow_mat().copy(); N,L=nodes(ms); ou=next(n for n in N if n.type=='OUTPUT_MATERIAL'); src=ou.inputs[0].links[0].from_socket; tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); g=N.new('ShaderNodeNewGeometry'); sx=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],sx.inputs[0]); sc=N.new('ShaderNodeVectorMath'); sc.operation='MULTIPLY'; sc.inputs[1].default_value=(.16,1.5,1); L.new(g.outputs['Position'],sc.inputs[0]); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=1.; nt.inputs['Detail'].default_value=7; L.new(sc.outputs[0],nt.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); L.new(sx.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=-46; mr.inputs[2].default_value=-15; mr.inputs[3].default_value=-.55; mr.inputs[4].default_value=1.; ad=N.new('ShaderNodeMath'); ad.operation='ADD'; L.new(mr.outputs[0],ad.inputs[0]); L.new(nt.outputs[0],ad.inputs[1]); m2=N.new('ShaderNodeMapRange'); L.new(ad.outputs[0],m2.inputs[0]); m2.inputs[1].default_value=.55; m2.inputs[2].default_value=.95; L.new(m2.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(src,mx.inputs[2]); L.new(mx.outputs[0],ou.inputs[0])
    tx=np.concatenate([np.arange(-50,-5.9,1.),[-5.,-4.,-3.,-2.]]); ty=(-6.6,-5.6,-4.4,0.,4.4,5.6,6.6); tz=lambda x,y:.012-(.12 if abs(y)>6 else .05 if abs(y)>5 else 0)-(0 if x<-5.9 else (x+6)*.014); mesh('thinsnow',[(x,y,tz(x,y)) for x in tx for y in ty],[(i*7+j,(i+1)*7+j,(i+1)*7+j+1,i*7+j+1) for i in range(len(tx)-1) for j in range(6)],ms,smooth=True); tracks(); forest(-150,150,seed=31,near=9.4,dens=.85,far=52,skip=lambda x,y:(x>-13 and x<62 and abs(y)<44) or (-46<x<-8 and abs(y-3.9+.534*(x+8.2))<3.6)); mountains(-900,1600,haze=(.006,.010,.022),hz=.55,h=300)
    n0=set(bpy.data.objects); flakes(-46,40,n=5200,h=22,w=20,seed=12,r=.0085,free=99.,fx=(-3.6,3.4)); fl=next(o for o in bpy.data.objects if o not in n0); fl2=link(bpy.data.objects.new('fl2',fl.data)); O['fl']=(fl,fl2)
    c=church(36.,power=1.); c.location=(CX,3.6,-1.15); c.rotation_euler=(0,0,-pi/2); O['ch']=c; hg=mound(c,next(o for o in bpy.data.objects if o.name.startswith('snowground')),far=11.,x_free=4.5,top=True); O['hg']=hg; doorstep(c); au=Aurora(0,power=.8); stark=star((900,215,420),(0,0,3),150.)
    # two little Christmas trees with lights beside the door
    t=xmastree(4.3); t.location=(11.5,3.6,hg(11.5,3.6)-.08); n=copy(t,'xt'); n.location=(12.0,-9.2,hg(12.0,-9.2)-.08); n.rotation_euler=(0,0,2.1)
    GLASS[0]=(.10,.12,.125); car=Car(); O['bm']=beams(car,.45)[::2]; man=Driver(); a=Angel(1.); gl=Glow(); sh=shine(a); P=puffmat((.70,.78,.92),.42); O['P']=[Cloud(26,P,seed=i) for i in range(3)]; O['land_']=[Cloud(30,puffmat((.88,.93,1.),.50,.62),seed=31),Chunks(26,[mat('sl',(.84,.88,.95),.85)],(.015,.055),seed=32,lump=True)]; O['smoke']=Cloud(22,puffmat((.42,.44,.50),.25),seed=9); O['breath']=Cloud(10,puffmat((.75,.80,.95),.35),seed=11); O['feat']=Feathers(18,seed=5)
    # the last picture: one feather and a piece of fine snow for it to land on
    O['one']=feather(.34); n_=220; dl=FR_*.05+FD*.04; dy_=FA-pi/2+.30; dent=lambda x,y:(lambda u,v:sm(1.25-math.hypot(u/.185,v/.060)))((x-dl.x)*math.cos(dy_)+(y-dl.y)*math.sin(dy_),-(x-dl.x)*math.sin(dy_)+(y-dl.y)*math.cos(dy_))          # the feather presses a shallow bed into the snow
    q=np.linspace(-1.5,1.5,n_); c0=V(FE)+FD*.75; vv=[(c0.x+x,c0.y+y,hg(c0.x+x,c0.y+y)+.03+.030*noise.noise(V((x*2.2,y*2.2,3)))+.012*noise.noise(V((x*8,y*8,1)))*(1-.8*dent(x,y))+.0045*noise.noise(V((x*31,y*31,5)))-.013*dent(x,y)-.10*sm((math.hypot(x,y)-1.05)/.45)) for x in q for y in q]; O['patch']=mesh('patch',vv,[(i*n_+j,(i+1)*n_+j,(i+1)*n_+j+1,i*n_+j+1) for i in range(n_-1) for j in range(n_-1)],grain(mat('patch',(.84,.88,.95),.62)),smooth=True); L0=V(FE)+FD*.79+FR_*.05; i,j=(int(round((k+1.5)/3*(n_-1))) for k in (L0.x-c0.x,L0.y-c0.y)); O['land']=V((L0.x,L0.y,vv[i*n_+j][2]+.012)); O['cz']=hg(FE[0],FE[1])+.03
    O['sp']=Cloud(46,puffmat((1.,.66,.22),9.),seed=21)
    # New Year: one burst on every beat from 244.51 s on. Places are given as points in the last picture (1920x1080), 75 m away
    def sky(x,y,d=75.): ph=math.atan(.331); xr,yu=(x-960)/810,(540-y)/810; q=d/(math.cos(ph)-yu*math.sin(ph)); return V(FE)+(FD*math.cos(ph)+V((0,0,math.sin(ph))))*q+FR_*(xr*q)+(V((0,0,math.cos(ph)))-FD*math.sin(ph))*(yu*q)
    O['fw']=Fireworks([(NY+.4526*i,sky(x,y),col,size,kind) for i,x,y,col,size,kind in ((0,620,425,GOLD,13,'ball'),(1,1490,410,RED,11,'ball'),(2,800,470,GREEN,10,'ball'),(3,1400,380,GOLD,15,'willow'),(4,1600,250,BLUE,12,'ball'),(5,340,175,PINK,11,'ring'),(6,1310,290,WHITE,12,'ball'),(7,300,250,GOLD,15,'willow'),(8,1650,170,GREEN,12,'ball'),(9,440,330,RED,11,'ball'),(10,1420,190,GOLD,14,'ball'))],eye=V(FE)+V((0,0,1.))); O['fw'].GLOW=.42; film.HOOKS.append(lambda t,c,C,cam:O["fw"].hook(t,c.k['w']=='fe',cam))
    # everybody who waits for the way home
    O['rex']=Rex(4.2); O['ging']=[Cookie(5.2,0),Cookie(4.4,1)]; O['ball']=snowball(); O['shark']=Shark(.5); O['ufo']=ufo(); O['cat']=load('aec25699',scale=1.15,ground=True); play(O['cat'],speed=.35,offset=89); fur(O['cat'],16000,8); O['train']=load('d89f7d5a',scale=1.12,turn=0); O['steam']=Cloud(16,puffmat((.80,.84,.95),.35),seed=6)
    for n in ('key','rim','warm','back','tower'): l=bpy.data.lights.new(n,'AREA'); l.size=1.; q=link(bpy.data.objects.new(n,l)); q.visible_camera=q.visible_glossy=False; O[n]=q
FE=(4.0,-5.2,0); FA=rad(15); FD=V((math.cos(FA),math.sin(FA),0)); FR_=V((math.sin(FA),-math.cos(FA),0)); TV,TL,TZ,NY=241.70,246.05,249.57,244.51       # the feather: camera place, view, start, when it lands
def onefeather(t):
    """it swings down like a leaf and lies still in the snow, only the wind plays with it"""
    k=cl((t-TV)/(TL-TV)); dc=(1-k)**.75; ph=2*pi*(t-TV)/1.75+.6; hz=.92*(1-k)+.035*(1-math.cos(2*ph))*dc; w=e(t,TL,TL+.2); p=O['land']+FR_*(.30*math.sin(ph)*dc-.10*(1-k))+FD*(.10*math.sin(ph*.5)*dc)+V((0,0,hz+.015-.004*e(t,TL-.4,TL+.1)+.0012*nz(t,5,3.)*w))
    yaw=FA-pi/2+.30+.9*dc*math.sin((t-TV)*.9+.4)+.02*nz(t,8,1.6)*w; return p,rz(yaw)@ry(.75*math.cos(ph)*dc+.05+.018*nz(t,9,2.3)*w)@rx(.55*math.sin(ph*.7+1)*dc+.88+.03*nz(t,11,2.9)*w)
def grain(m):
    """tiny snow crystals: fine bumps, so that the snow right in front of the camera does not look like paint"""
    N,L=nodes(m); p=bsdf(m); g=N.new('ShaderNodeNewGeometry'); h=None
    for sc,st,ds in ((420.,.55,.0016),(95.,.45,.006)):
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=3; L.new(g.outputs['Position'],n.inputs['Vector']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=ds; L.new(n.outputs[0],b.inputs['Height'])
        if h: L.new(h.outputs[0],b.inputs['Normal'])
        h=b
    L.new(h.outputs[0],p.inputs['Normal']); return m
def lamp(n,p,to,en,col,size=1.):
    q=O[n]; p=V(p); place(q,p,(V(to)-p).to_track_quat('-Z','Y')); q.data.energy=en; q.data.color=col; q.data.size=size
    for k in ('energy','color','size'): q.data.keyframe_insert(k,frame=F[0])
def slide(t):
    """where his feet are and how steep he lies while he slides down the windscreen and the bonnet (car space)"""
    u=(t-TS+.05)/1.55; s=cl(u)**1.7*3.05; pts=[(.62,1.60,.03),(1.02,1.50,.20),(1.75,1.12,.42),(2.35,.92,.20),(3.1,.42,.55),(3.67,.12,.1)]; d=0
    for (x,z,r),(x2,z2,r2) in zip(pts,pts[1:]):
        L=x2-x
        if s<=d+L: k=(s-d)/L; return V((lp(x,x2,k),.02,lp(z,z2,k))),lp(r,r2,k)
        d+=L
    return V((pts[-1][0],.02,pts[-1][1])),pts[-1][2]
def angel(t,c):
    R=car.MR; G=V((car.at((0,0,0)).x+FR+.27,car.at((0,0,0)).y+.05,.0)); fc=lambda **k:face(t,seed=3,**k)
    if t<TS+1.10:
        p,r=slide(t); X=car.at(p)
        lie(a,t,X,R@ry(r),f=fc(smile=0,worry=.6+.3*e(t,TS,TS+.3),talk=.4+.25*math.sin(t*3.6)+.35*e(t,TS+.1,TS+.4),eyes=.25+.75*e(t,TS+.05,TS+.35)))
    elif t<217.35:
        p,r=slide(t); blend(a,t,lambda b:lie(b,t,car.at(p),R@ry(r)),lambda b:sit(b,t,G,R,nod=.35,wing=(.0,-.90),flick=(0,.30)),sm((t-TS-1.10)/.62))
    elif t<CUT[6]:
        w=e(t,HO+1.15,HO+1.5); th=e(t,TH+1.25,TH+2.1)*(1-w)     # thank you -> a tired smile; "protect me" -> his eyes open
        tn=.95*e(t,228.6,229.5)+.62*e(t,221.75,222.35)*(1-e(t,223.0,223.6)); wv=e(t,221.95,222.35)*(1-e(t,223.05,223.55)); sg=e(t,219.9,220.4)*(1-e(t,221.0,221.6)); f=fc(smile=.75*th,worry=lp(.55,.25,th)+.40*e(t,227.9,228.2)+.35*w,talk=lp(.42+.22*math.sin(t*3.9),.05,max(th,w))+.60*e(t,227.95,228.35),eyes=lp(lp(.30,.46,th),1.,w),wide=w,brow=.6*w,look=(0,0))
        sit(a,t,G,R,f=f,nod=lp(lp(.35,-.05,th),-.12,w),turn=tn,wave=wv,breath=lp(1.+1.3*sg,.25,w),hands=.0+.9*e(t,228.2,228.9),up=w,wing=(.0+.03*math.sin(t*1.2),-.90+.05*math.sin(t*3.9)*(1-w)-.10*w),flick=(.03*nz(t,71,1.5),.30+.05*nz(t,72,1.7)))
    elif t<CUT[7]:
        sit(a,t,G,R,nod=0,turn=keys(t,(230.5,1.30),(231.75,1.32),(232.45,-.42),(233.4,-.50))+.03*math.sin(t*3),hands=1,up=1,wing=(.02,-1.0+.03*math.sin(t*2)),flick=(0,.3),f=fc(smile=0,worry=.95,talk=.62+.06*math.sin(t*5),eyes=1,wide=1))
    elif t<CUT[8]:
        sg=e(t,233.7,234.3)*(1-e(t,234.6,235.2)); lk=e(t,234.9,235.8); sm_=e(t,235.9,236.8); th=e(t,236.9,237.35)
        sit(a,t,G,R,f=fc(smile=.95*sm_,worry=.6*(1-lk),talk=.40*sg+.05,eyes=lp(1.,.12,sg)*(1-.15*sm_)+0.,look=(0,.6*lk*(1-th)),brow=.35*lk),nod=.42*sg-.48*lk*(1-.75*th),turn=.10*lk*(1-th),breath=.5+1.6*sg,hands=1-0*th,up=1-sg,thumb=th,wing=(.0+.04*math.sin(t*1.3),-.90+.14*sg-.12*sm_+.03*math.sin(t*2.4)),flick=(0,.30*(1-.7*sm_)))
    else:
        o=e(t,238.2,240.0); stand(a,t,V((G.x+.55,G.y-1.55,-.02)),R@rz(.38),f=fc(smile=.7,eyes=.8,look=(0,.5)),open_=.12+.88*o,nod=-.30*e(t,238.1,239.),arms=.85*o)
def pose(t,c,ft):
    x=xc(t); C=c.cam(t,ft)['p']; v=(xc(t+.02)-xc(t-.02))/.04; dip=.030*math.exp(-max(0,t-TS)*3.2)*math.cos(max(0,t-TS)*11)*(t>TS-.02); car.cy=c.k.get('cy',0.); car.set(t,(x,LANE,-.02),pitch=dip+.012*e(t,TS-1.5,TS-.1)*(t<TS),dist=x,hand=.05*math.sin(t*1.1)*(t<TS),bounce=.25+.5*cl(v/8),swing=.05*math.sin(t*2)); show(car.o['B_glass'],not c.k.get('inside'))
    pr=e(t,216.6,217.6)*(1-e(t,221.7,222.5))+e(t,223.6,224.5)*(1-e(t,228.4,229.4)); vo=voice(t); 
    f=singer(t,look=(0,.05),smile=.75) if t<216 or t>233 else face(t,talk=vo*.95,smile=.60+.25*(1-vo),eyes=1-.98*pr)
    if t>=CUT[8]: f=singer(t,look=(0,.3),smile=.95,eyes=.15)
    for l in O['bm']: l.energy=2600*.45*(.10 if t>=CUT[8] else 1.); l.keyframe_insert('energy',frame=F[0])
    O['tk'].outputs[0].default_value=x+1.35; O['tk'].outputs[0].keyframe_insert('default_value',frame=F[0]); man.sit(t,car,pray=pr if t<233 else 0,turn=.18*math.sin(t*.8)*(1-pr),nod=-.42*pr*(c.k.get('inside') is not None)-.15*pr-.10*(t>TE-3),groove=.35 if t<TS else .22,beat=beat(t)*.4*(t<216),f=f); angel(t,c)
    # snow falls all the time
    for k,o in enumerate(O['fl']): place(o,(.45*math.sin(t*.5+k),.10*math.sin(t*.37+k*2),-(t-T0)*.62+(0 if k==0 else 14)))
    au.set(t,0); stark.outputs[0].default_value=1.35+.22*math.sin(t*2.1)+.12*math.sin(t*5.3)+1.6*e(t,235.,236.4)+1.8*e(t,238.5,240.8); stark.outputs[0].keyframe_insert('default_value',frame=F[0])
    # smoke from the wings, his breath, snow that he throws up
    body=a.root.matrix_world.translation if False else a.root.location+V((0,0,.55)) if t>TS+1.2 else a.root.location+car.MR@V((-1.1,0,.2)); sk=1-.75*e(t,236.,238.)
    O['smoke'].set(1,C,lambda i,q,r:(V(body)+V((r[4]*.35-.15+.12*math.sin(t*1.1+i),(r[1]-.5)*1.7,.15+((t*.33+r[0])%1)*1.6)),.07+.40*((t*.33+r[0])%1),.30*sk*(1-((t*.33+r[0])%1))*min(1,((t*.33+r[0])%1)*6)))
    H=a.root.location+a.root.rotation_quaternion@a.H['Bip01 Head']+a.root.rotation_quaternion@(a.D['Bip01 Head']@V((.13,0,.03))); fw=a.root.rotation_quaternion@(a.D['Bip01 Head']@V((1,0,-.12))); bw=c.k.get('w')=='all'; O['breath'].set(1,C,lambda i,q,r:(H+fw*((.20 if bw else .04)+.55*((t*.62+i*.1*.6)%1))+V((0,0,.12*((t*.62+i*.06)%1))),.03+.16*((t*.62+i*.06)%1),(.07 if bw else .22)*(1-((t*.62+i*.06)%1))*max(0,math.sin(t*2*pi*.62))))
    q_=t-TS-1.18; at_=(car.at((3.2,0,0)).x,LANE,0); O['land_'][0].set(q_ if t<TS+3 else -1,C,spray(at_,v=3.2,up=.62,size=(.07,.30),life=1.0)); O['land_'][1].set(q_ if t<TS+2.6 else -1,at_,v=2.4,up=2.3); [q.set(-1,C,lambda i,q_,s:(HID,.1,0)) for q in O['P']]; O['feat'].set(t,t-TS-1.15,(car.at((2.9,0,0)).x,LANE,.5))
    # golden light of the last seconds
    gk=e(t,235.2,237.2); g2=e(t,238.3,240.2); gl.set(a.root.location+V((-.25,0,.2 if t<238.05 else 1.9)),6+70*gk+190*g2,3+60*gk+420*g2); sh(.03+.25*gk+.34*g2)
    O['sp'].set(1 if t>238.1 else -1,C,lambda i,q,r:(a.root.location+V((math.cos(r[0]*6.28+t*.5)*(.5+2.2*r[1]),math.sin(r[0]*6.28+t*.5)*(.5+2.2*r[1]),((t*.42+r[2])%1)*3.4)),.018+.022*r[3],g2*math.sin(pi*((t*.42+r[2])%1))))
    for l in car.L: l['b']=l.get('b',l.energy); l.energy=l['b']*c.k.get('cab',.45); l.color=(1,.80,.52); l.keyframe_insert('energy',frame=F[0])
    A=a.root.location; w=c.k.get('w')
    lamp('key',A+V((2.6,2.4,2.0)),A+V((0,0,.8)),{'wide':0,'all':30}.get(w,55+90*gk),(1,.87,.70),.9); (lamp('rim',A+V((-1.2,-2.8,2.6)),A+V((0,0,.8)),70,(.55,.74,1.),lp(3.,.7,e(t,TS+1.,TS+1.6))) if w!='wide' else lamp('rim',(car.at((0,0,0)).x-5,6.,6.5),car.at((0,0,.8)),900,(.62,.78,1.),3.)); lamp('warm',(13.5,LANE-1.5-6.5*(w=='s' and t<TS+1.2),3.2),(2,LANE,.6),240,(1,.66,.30),2.2+3.*(w=='s' and t<TS+1.2))          # while he drives in, the light comes more from the side: no hard line on the doors
    if w=='all': lamp('key',A+V((3.0,-2.6,1.9)),A+V((0,0,.8)),95,(1,.87,.70),1.2)          # he looks towards the camera side: the light comes from there
    lamp('tower',(3,17,7),(16,24,9),2600 if w=='wide' else 0,(1,.80,.55),3.)
    if t>238.05: lamp('key',A+V((-2.7,-3.0,2.7)),A+V((0,0,1.)),70+120*g2,(1,.78,.50),1.2)
    show(O['patch'],w=='fe'); show(O['one'],w=='fe'); [show(o,w!='fe') for o in ANG(a)]
    if w=='fe': p,R1=onefeather(t); place(O['one'],p,R1); q=O['land']; gl.set(HID,0,0); sh(0); O['sp'].set(-1,C,lambda i,q_,r:(HID,.1,0)); lamp('key',q+FD*.95-FR_*.8+V((0,0,.55)),q+V((0,0,.03)),6.0,(1,.72,.42),.07); lamp('rim',q-FD*.55-FR_*.75+V((0,0,.42)),q+V((0,0,.05)),.5,(1,.86,.70),.10); lamp('warm',(13.5,LANE-1.5,3.2),(2,LANE,.6),45,(1,.66,.30),2.2)
    mb=1. if w=='all' else .8 if c.k.get('mon') in (1,2) else 0; lamp('back',(-25,17,15),(-9,-1,2.5),15000*mb,(.50,.76,1.),3.)
    if mb: lamp('tower',(3,9,6.5),(-10,0,3),1700*mb,(.74,.84,1.),3.)
    for q in [O['ball'],O['ufo'],O['cat'],O['train'],O['rex'].h,O['shark'].h]+[g.o for g in O['ging']]: off(q)
    O['steam'].set(-1,C,lambda i,q,s:(HID,.1,0))
    mon=c.k.get('mon',0)                      # 1: they come up behind the car while he prays, 2: they stand there, 3: they all look up at the star
    if w=='fe':                               # in the very last picture they are still there, small behind the hill, and watch the fireworks
        # (px and y are points of a 33 mm picture that looks up .210)
        pt=lambda px,d:V(FE)+FD*d+FR_*((px-960)/990*d); on_=lambda px,d,y,dn:(lambda p:V((p.x,p.y,O['cz']+.115+d*math.tan(.210+math.atan((540-y)/990))-dn)))(pt(px,d));          # y: the edge of the hill in the picture there, dn: how much of them is hidden behind it
        lk=.5+.5*math.sin(t*.9)
        show(O['rex'].h,True); O['rex'].set(t,on_(585,37,592,.75),rz(FA-pi/2+.55+.05*math.sin(t*.7)),[('idle',t*24,1.)],jaw=.12+.10*math.sin(t*2.1),nod={'Head':-.25+.10*math.sin(t*1.3),'Neck':-.18+.06*math.sin(t*.8)},yaw={'Neck':.12*math.sin(t*.7),'Head':.15*math.sin(t*1.1)},tail=.9)
        for i,g in enumerate(O['ging']):
            p=on_((845,1400)[i],(36,40)[i],(604,612)[i],.85-.40*abs(math.sin((t-.5445)/B2*pi+i*.5))); show(g.o,True); g.set(t,p,rz(FA+pi+(.25,-.25)[i]+.08*math.sin(t*1.4+i)),ph=t*3.2+i,run=.25,seed=20+i*5)
            for n,v in (('AR',-1.25+.40*math.sin(t*7.5+i)),('AL',-1.15+.40*math.sin(t*6.9+i*2))): g.k[n].value=v; g.k[n].keyframe_insert('value',frame=F[0])
        q=pt(1520,56); q.z=O['hg'](q.x,q.y)-.1; put(O['cat'],q,rz(FA+pi-.12)); catlook(t,pt(1180+130*lk,30)+V((0,0,12.+2.*lk)),pt(1150+200*lk,34)+V((0,0,16+3*lk)),wide=.92+.08*math.sin(t*.8),jaw=-.3+.18*e(t,NY,NY+.3)*(1-e(t,NY+.9,NY+1.3)),ears=1.2)
        lamp('back',pt(500,16)+V((0,0,11)),pt(1100,48)+V((0,0,4)),5200,(.80,.86,1.),4.)
    if w=='all' or mon:
        blink(O['ufo'],t); far=26.*(1-e(t,223.6,229.4)) if mon==1 else 0.; go=min(1,far/8); Z3=mon==3
        show(O['rex'].h,True); O['rex'].set(t,(3.2,10.6,.35) if Z3 else (-8.2-far,3.9,0),rz(.12+.04*math.sin(t*.8)) if Z3 else rz(-.42*(1-go)+.05*math.sin(t*.9)),[('run',t*30,go+1e-4),('idle',t*24,1.-go+1e-4)],jaw=.10+.10*math.sin(t*2.1),nod={'Head':.10*math.sin(t*1.3)-(.30 if Z3 else 0),'Neck':.06*math.sin(t*.8)-(.16 if Z3 else 0)},yaw={'Neck':.12*math.sin(t*.7),'Head':.22*math.sin(t*1.1)*(not Z3)},tail=.8)
        for i,g in enumerate(O['ging']):
            show(g.o,True); q=((10.8,-12.2),(6.8,4.2))[i] if Z3 else ((-9.0,-6.2),(-10.5,9.3))[i]; hz=O['hg'](*q) if Z3 else height(*q); g.set(t,V((q[0]-far*1.1,q[1],hz-.15)),rz(.08*math.sin(t*1.4+i)+((2.62,-2.62)[i] if Z3 else (.25,-.35)[i])),ph=t*(2.4+5*go)+i,run=.12+.88*go,seed=20+i*5)
            for n,v in (('AR' if i==0 else 'AL',-1.25+.35*math.sin(t*7.5+i)),): g.k[n].value=v; g.k[n].keyframe_insert('value',frame=F[0])
        catlook(t,A+V((.5*math.sin(t*.6),.6*math.sin(t*.45),1.2+.4*math.sin(t*.7))),A+V((0,0,.9)),wide=.62+.10*math.sin(t*.8),jaw=-.3,ears=1.2)   # the cat keeps its eyes on the angel
        if Z3: put(O['cat'],(39.,-13.5,O['hg'](39.,-13.5)-.1),rz(2.95)); put(O['ufo'],(44+1.2*math.sin(t*.9),-27+1.5*math.sin(t*.7),19.+.5*math.sin(t*1.9)),rz(t*1.3)@rx(.08*math.sin(t*1.7)))
        else:
            put(O['ball'],(-14.-far,-3.6+.15*math.sin(t*2.2),2.50),ry(-far*.38)@rx(.06*math.sin(t*2.2))); put(O['ufo'],(-25-far+1.2*math.sin(t*.9),-15.5+1.5*math.sin(t*.7),11.0+.5*math.sin(t*1.9)),rz(t*1.3)@rx(.08*math.sin(t*1.7))); put(O['cat'],(-32,7.0,.6),rz(-.38)); tz=height(-17.5,18.5); put(O['train'],(-17.5,18.5,tz+.05),rz(-.72+.004*math.sin(t*9))); O['steam'].set(1,C,lambda i,q,r:(V((-12.6-r[4]*.6,14.2+(r[1]-.5)*.8,tz+4.9+((t*.4+r[0])%1)*4)),.5+1.8*((t*.4+r[0])%1),.7*(1-((t*.4+r[0])%1))))
            show(O['shark'].h,True); O['shark'].set(t,(-10.5-far,-11.0+.3*math.sin(t*.8),1.0+.35*math.sin(t*1.3)),rz(.42+.06*math.sin(t*.9))@ry(-.42),jaw=.35+.25*math.sin(t*2.6),sw=.25,sp=2.4)
AN=lambda t:V((FR+.27,LANE+.05,0))
CUTS=[
 Shot(CUT[0],CUT[1],lambda t,f:dict(p=keys(t,(CUT[0],(-42.,4.6,8.0)),(CUT[0]+1.6,(-28.5,4.4,5.4)),(CUT[1],(-13.5,3.2,2.8))),to=keys(t,(CUT[0],(2.,1.,2.6)),(CUT[0]+1.6,(6.,1.4,3.6)),(CUT[1],(12.,.6,3.3))),lens=keys(t,(CUT[0],28.),(CUT[1],27.)),f=8,focus=18,hand=.25),w='wide',clip=1.5),
 Shot(CUT[1],CUT[2],lambda t,f:dict(p=keys(t,(CUT[1],(6.6,-7.0,1.35)),(CUT[2],(5.6,-5.4,.95))),to=keys(t,(CUT[1],(-1.0,-1.9,1.15)),(TS,(.7,-1.9,1.10)),(CUT[2],(2.2,-1.9,.75))),lens=46,f=5.6,focus=keys(t,(CUT[1],10.),(CUT[2],5.6)),hand=.35),w='s',clip=.20),
 Shot(CUT[2],CUT[3],lambda t,f:dict(p=keys(t,(CUT[2],(6.3,-3.55,1.12)),(CUT[3],(5.5,-3.25,1.10))),to=keys(t,(CUT[2],(1.4,-1.66,.86)),(CUT[3],(1.2,-1.62,.92))),lens=60,f=2.8,focus=keys(t,(CUT[2],4.3),(TH-.2,4.3),(TH+.5,5.95),(CUT[3],5.4)),hand=.3),w='s',cab=1.3,clip=1.5),
 Shot(CUT[3],CUT[4],lambda t,f:dict(p=AN(t)+keys(t,(CUT[3],(1.75,-1.0,.72)),(CUT[4],(1.55,-.85,.76))),to=AN(t)+V((-.05,0,.68)),lens=44,f=3.2,focus=1.9,hand=.3),w='s',clip=.20,halo=-1),
 Shot(CUT[4],CUT[5],lambda t,f:dict(p=car.at(keys(t,(CUT[4],(.62,.02,1.15)),(CUT[5],(.52,.06,1.17)))),to=car.at((-.2,.36,1.10)),lens=34,f=4,focus=.82,hand=.25),w='s',front=1,inside=1,cab=.6,cy=-.34,mon=1),
 Shot(CUT[5],CUT[6],lambda t,f:dict(p=AN(t)+keys(t,(CUT[5],(1.65,.35,.74)),(CUT[6],(1.15,.44,.76))),to=AN(t)+V((-.08,.0,.72)),lens=40,f=3.2,focus=keys(t,(CUT[5],1.7),(CUT[6],1.12)),hand=.35),w='s',clip=.20),
 Shot(CUT[6],CUT[7],lambda t,f:dict(p=keys(t,(CUT[6],(6.5,-3.9,1.40)),(CUT[7],(5.6,-3.7,1.50))),to=(-8.,-.9,2.55),lens=28,f=11,focus=8,hand=.35),w='all',clip=1.5,look=dict(exposure=.55),halo=1),
 Shot(CUT[7],CUT[8],lambda t,f:dict(p=AN(t)+keys(t,(CUT[7],(1.9,.9,.62)),(CUT[8],(1.62,.72,.66))),to=AN(t)+V((-.02,-.03,.68)),lens=42,f=3.2,focus=keys(t,(CUT[7],2.05),(CUT[8],1.75)),hand=.3),w='s',clip=.20,mon=2),
 Shot(CUT[8],CUT[9],lambda t,f:dict(p=keys(t,(CUT[8],(-.4,-6.3,1.25)),(239.5,(-2.2,-7.0,1.9)),(CUT[9],(-8.5,-9.0,4.4))),to=keys(t,(CUT[8],(4.6,-2.6,1.75)),(239.6,(7.0,-.3,3.6)),(CUT[9],(16.,4.,10.5))),lens=keys(t,(CUT[8],34.),(CUT[9],27.)),f=8,focus=keys(t,(CUT[8],8.),(CUT[9],16.)),hand=.3),w='wide',clip=1.0,mon=3,halo=1),
 Shot(TV,TZ,lambda t,f:dict(p=V(FE)+FD*keys(t,(TV,-.05),(TZ,.06))+V((0,0,O['cz']+keys(t,(TV,.19),(TL,.120),(TZ,.110)))),to=V(FE)+FD*10+V((0,0,O['cz']+keys(t,(TV,4.30),(TL,3.50),(TZ,3.42)))),lens=27,f=keys(t,(NY-.9,1.5),(NY+.3,6.3)),focus=.74,hand=.12),w='fe',clip=.05,smp=7,look=dict(exposure=.40)),
]
ANG=lambda a:[o for o in [a.root,*a.root.children_recursive] if o.type in ('MESH','CURVES')]
if __name__=='__main__': main(build,pose,CUTS,dict(exposure=.85,look='AgX - Medium High Contrast'))
