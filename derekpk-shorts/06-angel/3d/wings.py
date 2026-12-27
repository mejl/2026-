# wings.py : the angel's wings, feather by feather, in the order of a real swan wing: 10 long feathers on the hand, 13 on the forearm, 5 near the body, and over them seven rows
# of smaller and smaller cover feathers on both sides. Every feather is a curved leaf with a shaft and little splits. Shapes: half / open (the wing fans out), flex (the air bends the tips), r1 r2 (wind in the feathers)
from kit import *
def _lerp(s,P): xs=[p[0] for p in P]; return np.interp(s,xs,[p[1] for p in P])
def _lead(s,k):
    """the front edge of the wing, s 0 (shoulder) .. 1 (fingertip), k 0 closed .. 1 open. Gives (outward, up)"""
    A=np.array(((0,0),(.10,.085),(.24,.225),(.40,.285),(.53,.235),(.64,.130),(.70,.020))); B=np.array(((0,0),(.15,.10),(.33,.24),(.52,.33),(.70,.375),(.88,.385),(1.04,.350))); C=A*(1-k)+B*k+np.array((0,.05))*math.sin(k*pi)*np.linspace(0,1,7)[:,None]; t=np.clip(np.asarray(s,float),0,1)*6
    i=np.minimum(t.astype(int),5); f=(t-i)[...,None]; pad=np.vstack((2*C[0]-C[1],C,2*C[-1]-C[-2])); a,b,c,d=pad[i],pad[i+1],pad[i+2],pad[i+3]; return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
def _ang(s,k):
    """which way the feathers point there: 0 = straight down, 1.57 = straight outwards"""
    return (1-k)*_lerp(s,((0,-.10),(.35,.02),(.62,.07),(.80,.13),(1,.30)))+k*_lerp(s,((0,-.06),(.30,.10),(.55,.24),(.72,.56),(.86,.98),(1,1.42)))
def layout(seed=4):
    """all feathers of one wing: (place s, distance g from the front edge, length, width, side 0/+1/-1, height over the bone, points along, points across, lean)"""
    R=np.random.default_rng(seed); L=[]
    for i in range(28):
        s=(np.linspace(.03,.23,6)[i] if i<6 else np.linspace(.265,.625,13)[i-6] if i<19 else np.linspace(.655,1.,9)[i-19]); l=_lerp(s,((0,.40),(.12,.52),(.25,.64),(.45,.76),(.60,.88),(.72,1.06),(.84,1.20),(.92,1.16),(1,.94))); L.append((s,.030,l*R.uniform(.985,1.015),_lerp(s,((0,.115),(.6,.128),(.72,.120),(.85,.108),(1,.084))),0,0.,30,3,1))
    for sd in (1,-1):
        for g,l,w,n,h in ((.120,.400,.090,33,0),(.092,.270,.076,38,1),(.068,.185,.064,42,2),(.047,.132,.054,46,3),(.029,.098,.058,38,4),(.013,.072,.047,43,5),(.001,.052,.038,48,6)):
            for i in range(n): s=(i+.5+R.uniform(-.22,.22))/n*.985+.01; c=_lerp(s,((0,.92),(.5,1.),(.8,1.02),(1,.66))); L.append((s,g*c,l*c*R.uniform(.92,1.08),w*c**.5*R.uniform(.94,1.06),sd,h,12 if l>.12 else 8,2,0))
    return L
def _thick(g,s):
    """half the thickness of the wing, g behind its front edge; closed at the shoulder"""
    return np.interp(np.clip(g,0,1),(0,.004,.012,.025,.05,.10,.20,.35,.6),(.0,.009,.017,.023,.027,.026,.016,.007,.005))*_lerp(s,((0,.25),(.035,.95),(.10,1.15),(.6,1.),(1,.55)))
def shape(L,k=0.,flex=0.,ruf=None,amt=0.,seed=4,sweep=1.):
    """the points of all feathers for one shape of the wing"""
    R=np.random.default_rng(seed+1); W=None if ruf is None else np.random.default_rng(ruf).normal(size=(len(L),3)); out=[]
    for j,(s,g,l,w,sd,h,nv,na,big) in enumerate(L):
        jit=R.normal(size=4); split=[(R.uniform(.35,.93),R.choice((-1,1)),R.uniform(.25,.6)) for _ in range(3 if big else 1)]; th=float(_ang(s,k))+jit[0]*(.012 if big else .06); lift=(0. if big else .035+.03*jit[1]); roll=(.16 if big else .10*jit[2])
        if W is not None: th+=W[j,0]*amt*.5; lift+=W[j,1]*amt; roll+=W[j,2]*amt*1.6
        b=_lead(s,k); d=np.array((math.sin(th),-math.cos(th))); o=np.array((math.cos(th),math.sin(th))); v=np.linspace(0,1,nv+1); a=np.linspace(-1,1,2*na+1)
        # outline: narrow in front, broad behind, round tip; long feathers taper
        tip=np.sqrt(np.clip(1-np.clip((v-(.80 if big else .66))/(.20 if big else .34),0,1)**2.2,0,1)) if s<.62 or not big else np.sqrt(np.clip(1-np.clip((v-.66)/.34,0,1)**1.9,0,1)); base=np.clip(v/.14,0.12,1)**.7; wd=w*tip*base+.0006; asym=(.36 if big and s>.62 else .42 if big else .5); V_,A_=np.meshgrid(v,a,indexing='ij'); lead_=np.where(A_>0,asym*2,(1-asym)*2)*.5; X=A_*wd[:,None]*lead_
        for q,sg,dp in split:                                               # little gaps where the feather has come apart
            m=np.exp(-((V_-q)/(.012 if big else .05))**2)*(A_*sg>0.1)*abs(A_)**2; X*=1-dp*m
        V2=V_*l-abs(A_)**1.5*w*.32*(1-V_*.6)*(min(1.,(.9 if sd else .45)*g/(w*.32))*(1-V_)**(1 if sd else 6)+1-(1-V_)**(1 if sd else 6));          # the root of a feather never reaches out over the front edge
        dist=np.maximum(g+V2,0) if sd else g+V2; n=np.zeros_like(V_)
        T=_thick(dist,s); n+=0 if not sd else sd*(T+.0034*h*np.clip(dist/.03,0,1)+(l*lift)*(V_**1.6))      # one skin for all rows, every smaller row lies on top of the bigger one
        n+=(sd or 1)*w*(.13*(1-A_*A_)-.05)+roll*X*(1 if not sd else sd)          # arched across, and a little turned, so they lie over each other like roof tiles
        if big: n+=.0025*((j%2)*2-1)
        n-=sweep*(.10*np.clip(dist,0,2)**1.35+(.05*V_**3*l if big else 0)); r=np.clip(dist-.05,0,2)+.55*max(0,s-.4); n-=flex*.30*r**1.7
        T=_lead(min(1,s+.01),k)-_lead(max(0,s-.01),k); T=T/np.linalg.norm(T); sl=float(np.clip(T@d/max(.30,abs(T@o))*np.sign(T@o),-2.2,2.2)); ds=dist+X*sl*(1-V_)**1.3                     # the roots follow the slope of the front edge, otherwise their corners stick out like spikes
        du=d[0]*ds+o[0]*X; dz=d[1]*ds+o[1]*X; N_=d-(d@T)*T; N_=N_/np.linalg.norm(N_); e_=np.minimum(du*N_[0]+dz*N_[1]-.0015,0)*(V_<(.40 if sd else .12)); du=du-e_*N_[0]; dz=dz-e_*N_[1]          # no root corner stands out over the front edge (it was a row of thorns). Only the roots: the long feathers must stay as they are
        u=b[0]+du; z=b[1]+dz; out.append(np.stack((n,-u,z),-1).reshape(-1,3))
    return np.concatenate(out)
def faces(L):
    F=[];U=[];n=0
    for j,(s,g,l,w,sd,h,nv,na,big) in enumerate(L):
        m=2*na+1; rr=((j*37)%101)/101
        for i in range(nv):
            for a in range(m-1): F.append((n+i*m+a,n+i*m+a+1,n+(i+1)*m+a+1,n+(i+1)*m+a))
        U+=[(-1+2*a/(m-1),i/nv*l/max(w,1e-3),rr,big) for i in range(nv+1) for a in range(m)]; n+=(nv+1)*m
    return F,np.array(U)
def material():
    """white, every feather a little different; fine slanting lines (the barbs) and a cream-coloured shaft; light shines through a bit"""
    m=bpy.data.materials.new('wingfeather'); m.use_nodes=True; N,Lk=nodes(m); p=bsdf(m); at=N.new('ShaderNodeAttribute'); at.attribute_name='fu'; sx=N.new('ShaderNodeSeparateXYZ'); Lk.new(at.outputs['Vector'],sx.inputs[0]); u,v,r=sx.outputs
    def M(op,a_,b_=0.,c_=0.):
        n=N.new('ShaderNodeMath'); n.operation=op
        for i,x in enumerate((a_,b_,c_)):
            if isinstance(x,(int,float)): n.inputs[i].default_value=x
            else: Lk.new(x,n.inputs[i])
        return n.outputs[0]
    au=M('ABSOLUTE',u); ph=M('SUBTRACT',M('MULTIPLY',v,1.),M('MULTIPLY',au,.55)); nz=N.new('ShaderNodeTexNoise'); nz.noise_dimensions='2D'; cb=N.new('ShaderNodeCombineXYZ'); Lk.new(M('MULTIPLY',ph,16.),cb.inputs[0]); Lk.new(M('MULTIPLY_ADD',r,37.,M('MULTIPLY',u,.5)),cb.inputs[1]); Lk.new(cb.outputs[0],nz.inputs['Vector']); nz.inputs['Scale'].default_value=1.; nz.inputs['Detail'].default_value=3.; line=nz.outputs[0]
    sh=M('SMOOTH_MIN',M('MULTIPLY',au,9.),1.,.3) if 0 else M('MINIMUM',M('MULTIPLY',au,11.),1.); tone=M('MULTIPLY',M('MULTIPLY_ADD',r,.13,.87),M('MULTIPLY_ADD',line,.15,.925)); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; Lk.new(sh,mx.inputs['Factor']); mx.inputs[6].default_value=(.86,.81,.72,1); mx.inputs[7].default_value=(.95,.95,.945,1); sc=N.new('ShaderNodeMix'); sc.data_type='RGBA'; sc.blend_type='MULTIPLY'; sc.inputs['Factor'].default_value=1; Lk.new(mx.outputs[2],sc.inputs[6]); Lk.new(tone,sc.inputs[7]); Lk.new(sc.outputs[2],p.inputs['Base Color']); Lk.new(sc.outputs[2],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.075;          # a hint of own light, otherwise the shaded front edge turns black
    p.inputs['Roughness'].default_value=.62; p.inputs['Specular IOR Level'].default_value=.25; p.inputs['Sheen Weight'].default_value=.12
    bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.22; bu.inputs['Distance'].default_value=.0015; Lk.new(M('ADD',line,M('MULTIPLY',M('SUBTRACT',1.,sh),1.5)),bu.inputs['Height']); Lk.new(bu.outputs[0],p.inputs['Normal'])
    ou=next(n for n in N if n.type=='OUTPUT_MATERIAL'); tr=N.new('ShaderNodeBsdfTranslucent'); Lk.new(sc.outputs[2],tr.inputs[0]); ms=N.new('ShaderNodeMixShader'); ms.inputs[0].default_value=.30; Lk.new(p.outputs[0],ms.inputs[1]); Lk.new(tr.outputs[0],ms.inputs[2]); Lk.new(ms.outputs[0],ou.inputs['Surface']); return m
def wing(q,m,L=None):
    """q=1: his right wing (-y), q=-1: the left one"""
    L=L or layout(4 if q>0 else 9); sd=4 if q>0 else 9; f=lambda **k:shape(L,seed=sd,**k)*(1,q,1); B=f(); F_,U=faces(L); F_=F_ if q>0 else [x[::-1] for x in F_]
    # the arm under the feathers, so that nothing shines through
    ss=np.linspace(0,1,24); nb=len(B); G=(0.,.004,.012,.025,.05,.10,.20,.34); K=14; ring=[(g,1) for g in G]+[(g,-1) for g in G[-2:0:-1]]
    def arm(k,fl=0.):
        P=[]; c=_lead(ss,k)
        for i,s in enumerate(ss):
            d=float(_ang(s,k))
            for g,u in ring: P.append((u*.80*_thick(g,s)-.10*g**1.35-fl*.30*(max(0,g-.05)+.55*max(0,s-.4))**1.7,-(c[i,0]+math.sin(d)*g),c[i,1]-math.cos(d)*g))
        return np.array(P)*(1,q,1)
    F2=[(nb+i*K+a,nb+i*K+(a+1)%K,nb+(i+1)*K+(a+1)%K,nb+(i+1)*K+a) for i in range(23) for a in range(K)]; B=np.vstack((B,arm(0.))); o=mesh('wingf',B,F_+F2,m,smooth=True); at=o.data.attributes.new('fu','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',np.vstack((U[:,:3],np.tile((.6,1.,.5),(24*K,1)))).astype(np.float32).ravel())
    o.shape_key_add(name='Basis',from_mix=False)
    for n,X,k,fl in (('half',f(k=.5),.5,0),('open',f(k=1.),1.,0),('flex',f(flex=1.),0.,1.),('r1',f(ruf=21,amt=.10),0.,0),('r2',f(ruf=22,amt=.10),0.,0)): s=o.shape_key_add(name=n,from_mix=False); s.slider_min=-2; s.slider_max=2; s.data.foreach_set('co',np.vstack((X,arm(k,fl))).astype(np.float32).ravel())
    return o
