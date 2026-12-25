# cast.py : the driver and the angel
from kit import *
def face(t,talk=0.,smile=.5,eyes=1.,brow=0.,seed=0,look=(0,0),worry=0.,oo=0.,wide=0.):
    """talk 0..1 how open the mouth is, eyes 1 open 0 closed, look (left+, up+), always a little alive"""
    b=(t*.37+seed*.61)%1; bl=math.sin(cl(b/.055)*pi) if b<.055 else 0; b=((t+.13)*.23+seed)%1; bl=max(bl,math.sin(cl(b/.04)*pi) if b<.04 else 0); c=max(1-eyes,bl*eyes); m=.06*nz(t,40+seed,1.3); S_=smile*(1-.22*talk)*(1-.6*oo); r={'AK_25_JawOpen':cl(talk*.66),'AA_VI_10_aa':cl(talk*.6*(1-oo)),'SR_34_Mouth_Smile_Left':cl(S_*.95+m),'SR_35_Mouth_Smile_Right':cl(S_*.95-m*.7),'AU_12_LipCornerPuller':cl(S_*.72),'AU_06_CheekRaiser':cl(S_*.6),'AK_09_EyeBlinkLeft':c,'AK_10_EyeBlinkRight':c,'AK_03_BrowInnerUp':cl(brow+worry+.12*nz(t,41+seed,.9)),'AK_04_BrowOuterUpLeft':cl(brow*.8+.1*nz(t,42+seed,.8)),'AK_05_BrowOuterUpRight':cl(brow*.8+.1*nz(t,43+seed,.8)),'AK_07_CheekSquintLeft':smile*.5,'AK_08_CheekSquintRight':smile*.5,'AA_VI_13_O':cl(oo*.8),'AK_48_MouthUpperUpLeft':cl(S_*.45+talk*.2),'AK_49_MouthUpperUpRight':cl(S_*.45+talk*.2),'AU_25_LipsPart':cl(S_*.45),'AK_21_EyeWideLeft':wide,'AK_22_EyeWideRight':wide,'AK_30_MouthFrownLeft':worry*.5,'AK_31_MouthFrownRight':worry*.5}
    x,y=look; x+=.10*nz(t,44+seed,.7); y+=.06*nz(t,45+seed,.6); r.update({'AK_15_EyeLookOutLeft':cl(x),'AK_14_EyeLookInRight':cl(x),'AK_13_EyeLookInLeft':cl(-x),'AK_16_EyeLookOutRight':cl(-x),'AK_17_EyeLookUpLeft':cl(y),'AK_18_EyeLookUpRight':cl(y),'AK_11_EyeLookDownLeft':cl(-y),'AK_12_EyeLookDownRight':cl(-y)}); return r
def mixp(a,b,k): return tuple(V(x).lerp(V(y),k) for x,y in zip(a,b))
class Driver(Man):
    """the man with the Santa hat. sit(): in the Prius, hands on the wheel <-> folded in prayer"""
    def __init__(s,hat=True):
        super().__init__('Adults/Male_Adult_13','driver'); s.lean=0
        if hat: s.hat=load('b44d66b1',scale=1,ground=False); s.hat.children[0].matrix_local=Matrix.Rotation(rad(-135),4,'Z')@Matrix.Scale(.86,4)@Matrix.Translation(V((.037,0,.047))); s.attach(s.hat,'Head',Matrix.Translation(V((-.004,0,.156)))@Matrix.Rotation(rad(-11),4,'Y'))
    def sit(s,t,car,pray=0.,turn=0.,look=(0,0),nod=0.,groove=1.,beat=0.,f=None,tap=0.,wheel=0.,one=0.,wave=0.):
        """pray 0..1, turn: head to the left (+), nod: head down (+). beat: 0..1 pulse on each beat, one: right arm relaxed, wave: left hand up"""
        g=groove; sway=.055*g*math.sin(t*2*pi*.552)+.025*nz(t,60,1.1); bob=.045*g*beat+.02*nz(t,61,1.6); o=car.HIP-V((0,0,.895)); hip=V((0,.012*g*math.sin(t*5.1),.006*g*beat))
        sp=rx(sway*.6)@ry(-.12+bob*.25+pray*.10+.012*math.sin(t*1.7)); hd=rz(turn*.62+.04*nz(t,62,.8))@ry(.03+bob+nod*.75+pray*.56+.03*nz(t,63,1.2))@rx(-sway*1.3+.03*nz(t,64,.9))
        rot={'Pelvis':ry(-.24),'Spine':ry(.05)@rx(sway*.4),'Spine1':sp@ry(.16),'Spine2':ry(.09)@rx(sway*.3),'Neck':rz(turn*.38)@ry(.05+nod*.25+pray*.26),'Head':hd}
        nn=car.SN; u=V((0,1,0)); v=V((.423,0,.906)); W=[]; wheel=getattr(car,'turned',0)
        for q,a in ((1,rad(157)),(-1,rad(23))):
            a-=wheel; d=(-u*math.cos(a)+v*math.sin(a)); tp=.014*max(0,math.sin(t*6.94+q))*tap; rim=car.SW-o+d*car.SR; W.append((rim+d*(.026+tp)+nn*(.082+tp),(-nn+d*.10).normalized(),-d,V((-.15,q*.75,-1))))
        P=[(V((.225+.006*nz(t,65,2),q*.021,1.335+.012*nz(t,66,1.5)+.014*g*beat)),V((.10,-q*.02,.99)),V((.02,-q,0)),V((.05,q*.95,-.75))) for q in (1,-1)]; L=mixp(W[0],P[0],sm(pray)); R=mixp(W[1],P[1],sm(pray))
        if one>0: R=mixp(R,(V((.33,-.30,.93)),V((.95,.12,-.25)),V((0,.25,-1)),V((-.5,-.8,-.4))),sm(one))
        if wave>0: L=mixp(L,(V((.20,.34,1.42)),V((.05,.25,1)).normalized(),V((1,-.1,0)),V((-.2,.9,-.6))),sm(wave))
        gr=.80*(1-pray); s.pose(t,car.at(o),car.MR,rot,L,R,(V((.64,.13,.20)),V((.6,.25,1)),-.35),(V((.68,-.07,.21)),V((.6,-.10,1)),-.30),(gr*(1-wave)+.12*wave,gr*(1-one)+.2*one),hip,f or face(t),spread=.04)
def suit(dirt=0.):
    """the business suit turned white with a gold tie; dirt 0..1: soot, burns and tears after a hard day at work"""
    p=A+f'lib/suit_{int(dirt*100)}.png'
    if os.path.exists(p): return p
    from PIL import Image; from scipy.ndimage import gaussian_filter,zoom; a=np.asarray(Image.open(RB+'Avatars/Professions/Business_Male_03/Textures/m020_body_color.tga').convert('RGB')).astype(np.float32)/255; h,w,_=a.shape; y,x=np.mgrid[0:1:h*1j,0:1:w*1j]; lu=a.mean(2); mx,mn=a.max(2),a.min(2); sat=(mx-mn)/(mx+1e-3)
    hand=(y>.82)&((x<.25)|(x>.745))&(a[...,0]>a[...,2]*1.12)&(lu>.25); tie=(y>.84)&(x>.35)&(x<.62)&(sat>.16)&(lu>.12); shirt=(lu>.42)&(sat<.1)&~hand
    c=np.clip(.50+lu*3.1,0,.93); o=np.stack([c*.985,c*.98,c*.965],-1); o[shirt]=np.stack([lu*1.12+.1,lu*1.12+.11,lu*1.15+.13],-1)[shirt].clip(0,.97); g=np.clip(lu*2.2,0,1); o[tie]=np.stack([g*1.0,g*.68,g*.16],-1)[tie]; o[hand]=a[hand]
    if dirt:
        r=np.random.default_rng(4); n=sum(k*zoom(r.standard_normal((q+3,q+3)),h/(q+3)+.05,order=1)[:h,:w] for q,k in ((6,1),(14,.7),(40,.45),(120,.25),(380,.16))); n=(n-n.min())/(n.max()-n.min()); d=np.clip((n-.52)*2.6,0,1)*dirt; so=np.array([.16,.15,.145]); o=o*(1-d[...,None]*.80)+so*d[...,None]*.80; b=np.clip((n-.80)*16,0,1)*dirt; o=o*(1-b[...,None]*.9)+np.array([.03,.025,.022])*b[...,None]*.9; o=o*(1-.16*dirt)
    Image.fromarray((o.clip(0,1)*255).astype(np.uint8)).save(p); return p
class Angel(Man):
    """the guardian angel: Business_Male_03 in a white suit, with real feather wings and a halo"""
    def __init__(s,dirt=0.,wing=1.75):
        super().__init__('Professions/Business_Male_03','angel'); m,c,p=s.mats['body']; c.image=bpy.data.images.load(suit(dirt),check_existing=True); p.inputs['Roughness'].default_value=.75; p.inputs['Sheen Weight'].default_value=.2; s.wg=[]; sp=V((-.115,0,1.33)); hb=s.h0['Bip01 Spine2']
        with bpy.data.libraries.load(A+'lib/wings.blend',link=False) as (x,y): y.objects=['wing_L','wing_R']
        for o,q in zip(y.objects,(1,-1)): e_=empty('wing'); e_.parent=s.root; s.wg.append((e_,q)); link(o); o.parent=e_; o.scale=(wing,)*3
        if dirt:
            m=y.objects[0].data.materials[0].copy(); [o.data.materials.__setitem__(0,m) for o in y.objects]; N,L=nodes(m); k=bsdf(m).inputs['Base Color']; src=k.links[0].from_socket; x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs['Factor'].default_value=1; L.new(src,x.inputs[6]); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=4; nt.inputs['Detail'].default_value=3; r=N.new('ShaderNodeMapRange'); L.new(nt.outputs[0],r.inputs[0]); r.inputs[1].default_value=.40; r.inputs[2].default_value=.62; r.inputs[3].default_value=lp(1,.10,dirt); L.new(r.outputs[0],x.inputs[7]); L.new(x.outputs[2],k)
        s.hb=hb; s.sp=sp; bpy.ops.mesh.primitive_torus_add(major_radius=.135,minor_radius=.0085,major_segments=64,minor_segments=12); h=bpy.context.object; h.data.shade_smooth(); h.data.materials.append(mat('halo',(1,.6,.1),.3,Emission_Color=(1,.50,.07,1),Emission_Strength=3.2)); s.halo=h; h.parent=s.root
    def loc(s,p,R,w): return (R.to_3x3() if isinstance(R,Matrix) else R).transposed()@(V(w)-V(p))
    def act(s,t,p,R,rot={},L=None,Rr=None,lL=None,lR=None,grip=(.35,.35),face_=None,wing=(.2,.0),halo=(0,0),pelvis=(0,0,0),flick=(0,0),halo_drop=None):
        """wing: (folded back 0..1.4, raised/lowered -1..1) and flick: extra per wing"""
        s.pose(t,p,R,rot,L,Rr,lL,lR,grip,pelvis,face_ or face(t,smile=.3,seed=3)); D=s.D['Bip01 Spine2']; H=s.H['Bip01 Spine2']
        for i,(w,q) in enumerate(s.wg):
            a,b=wing[0],wing[1]+flick[i]; X=D@(rz(-q*-1*a) if False else rz(q*a))@rx(q*b)@ry(-.10); place(w,H+D@(s.sp-s.hb+V((0,-q*.045,0))),X)
        h=s.H['Bip01 Head']; Dh=s.D['Bip01 Head']; place(s.halo,h+Dh@V((-.02,0,.335+.012*math.sin(t*3))),Dh@rx(.12+halo[0])@ry(-.10+halo[1])@rz(t))
