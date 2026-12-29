# sea.py : a real sea (waves from a wind spectrum), water drops, a hanging bridge that can fall, a shark that can bite
from film import *
LEVEL=-13.
def haze(m,col=(.50,.33,.32),d=1500.,mx_=.92):
    """air: far things fade into the colour of the sky"""
    N,L=nodes(m); ou=next(n for n in N if n.type=='OUTPUT_MATERIAL'); src=ou.inputs[0].links[0].from_socket; c=N.new('ShaderNodeCameraData'); a=N.new('ShaderNodeMath'); a.operation='DIVIDE'; L.new(c.outputs['View Distance'],a.inputs[0]); a.inputs[1].default_value=-d; b=N.new('ShaderNodeMath'); b.operation='EXPONENT'; L.new(a.outputs[0],b.inputs[0]); k=N.new('ShaderNodeMapRange'); L.new(b.outputs[0],k.inputs[0]); k.inputs[1].default_value=1; k.inputs[2].default_value=0; k.inputs[4].default_value=mx_; lp_=N.new('ShaderNodeLightPath'); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(k.outputs[0],q.inputs[0]); L.new(lp_.outputs['Is Camera Ray'],q.inputs[1]); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); mx=N.new('ShaderNodeMixShader'); L.new(q.outputs[0],mx.inputs[0]); L.new(src,mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],ou.inputs[0]); return em
WAVES=[.55]
class Sea:
    """hs: how high the waves are. extra(x,y,t)->(dz, foam) adds single giant waves"""
    def __init__(s,hs=4.2,wind=(.8,.6),level=LEVEL,seed=4,extra=None,air=(.50,.33,.32)):
        s.level=level; s.extra=extra; s.foams=[]; R=np.random.default_rng(seed); s.T=[]; w=np.array(wind)/np.hypot(*wind); N=256; V2=15.*15./9.81
        for L_,lo,hi,rot in ((610.,26.,260.,0.),(137.,4.6,26.,rad(23)),(29.,.42,4.6,rad(58))):
            k1=2*pi*np.fft.fftfreq(N,L_/N); kx,ky=np.meshgrid(k1,k1,indexing='ij'); k=np.hypot(kx,ky); k[0,0]=1; ww=(w[0]*math.cos(rot)+w[1]*math.sin(rot),-w[0]*math.sin(rot)+w[1]*math.cos(rot)); c=(kx*ww[0]+ky*ww[1])/k; P=np.exp(-1/(k*V2)**2)/k**4*(c*c*.86+.14)*np.where(c<0,.25,1); lam=2*pi/k; P=np.where((lam>=lo)&(lam<hi),P,0); P[0,0]=0; h0=(R.standard_normal((N,N))+1j*R.standard_normal((N,N)))*np.sqrt(P/2)*(2*pi/L_); s.T.append(dict(L=L_,N=N,kx=kx,ky=ky,k=k,om=np.sqrt(9.81*k),h0=h0,hc=np.conj(np.roll(np.flip(h0),(1,1),(0,1))),rot=rot,hi=hi,lo=lo))
        # the right height: 4 x the spread = hs
        f=[s.tile(q,0.)[0] for q in s.T]; sd=math.sqrt(sum(float(x.var()) for x in f)); s.k=hs/4/sd; print('sea',[round(float(x.std()*s.k),3) for x in f])
        s.o=mesh('sea',[(0,0,-500),(1,0,-500),(0,1,-500)],[(0,1,2)],s.material(air)); s.o.visible_shadow=False; s.n=0; HOOKS.append(s.update)
    def tile(s,q,t):
        e_=np.exp(1j*q['om']*t); h=q['h0']*e_+q['hc']*np.conj(e_); N2=q['N']**2; g=lambda a:np.fft.ifft2(a).real*N2; kx,ky,k=q['kx'],q['ky'],q['k']; return [g(h),g(-1j*kx/k*h),g(-1j*ky/k*h),g(-(kx*kx+ky*ky)/k*h*-1)]
    def sample(s,F_,q,x,y):
        c,d=math.cos(q['rot']),math.sin(q['rot']); u=((x*c+y*d)/q['L']*q['N'])%q['N']; v=((-x*d+y*c)/q['L']*q['N'])%q['N']; i=u.astype(np.int32); j=v.astype(np.int32); a=u-i; b=v-j; N=q['N']; i%=N; j%=N; i1=(i+1)%N; j1=(j+1)%N; w0=(1-a)*(1-b); w1=a*(1-b); w2=(1-a)*b; w3=a*b; r=[f[i,j]*w0+f[i1,j]*w1+f[i,j1]*w2+f[i1,j1]*w3 for f in F_]; r[1],r[2]=r[1]*c-r[2]*d,r[1]*d+r[2]*c; return r
    def z(s,x,y,t):
        """height of the water at one place (long waves only)"""
        x,y=np.array([x],float),np.array([y],float); h=0
        for q in s.T[:2]: h+=float(s.sample(s.tile(q,t)[:3]+[],q,x,y)[0][0])*s.k
        return s.level+h+(float(s.extra(x,y,t)[0][0]) if s.extra else 0)
    def update(s,t,cut,cam,co):
        d=co.matrix_world.to_3x3()@V((0,0,-1)); H=max(1.,cam.z-s.level); down=d.z<-.62; v_=18/co.data.lens; w_=v_*16/9; q_=math.sqrt(max(0.,1-d.z*d.z))-max(0.,-d.z)*v_; cr_=math.atan2(w_,q_) if q_>.04 else pi; half=pi if down or cr_>rad(100) else max(math.atan(w_)+rad(14),cr_+rad(9)); az=math.atan2(d.y,d.x); na=int(2*half/rad(.27 if not down else .5)); r0=max(.6,H*.25 if not down else .5); nr=430; r=np.concatenate([r0*np.exp(np.linspace(0,math.log(9000/r0),nr))]); A_=az+np.linspace(-half,half,na); x=(cam.x+r[:,None]*np.cos(A_)).ravel(); y=(cam.y+r[:,None]*np.sin(A_)).ravel(); sp=np.repeat(np.maximum(np.gradient(r),r*2*half/na),na); z=np.zeros_like(x); X_=x.copy(); Y_=y.copy(); comp=np.zeros_like(x)
        for q in s.T:
            w=np.clip(1.6-sp*4/q['lo'],0,1); m=w>0
            if not m.any(): continue
            f=s.sample(s.tile(q,t),q,x[m],y[m]); w=w[m]*s.k; z[m]+=f[0]*w; X_[m]+=f[1]*w*1.15; Y_[m]+=f[2]*w*1.15; comp[m]+=f[3]*w
        fo=np.clip((comp-.33)/.50,0,1)
        cr=np.clip(z/3.2,-1,3)
        RG=None
        if s.extra: a,b,dx,dy,RG=(tuple(s.extra(x,y,t))+(None,))[:5]; z+=a; cr=cr*(1-.6*np.clip(a/8,0,1))+np.clip(a/34-.52,0,1)*2.2; X_+=dx; Y_+=dy; fo=np.maximum(fo,b)
        for (cx,cy,rr,a) in s.foams: e_=np.hypot(x-cx,y-cy)/max(rr,.1); fo=np.maximum(fo,a*np.clip(1.35-e_,0,1)*np.clip(e_*1.4+.35,0,1))
        s.foams.clear(); co_=np.stack([X_,Y_,z+s.level],1).astype(np.float32); me=s.o.data; nv=len(x); key=(nr,na)
        if key!=s.n:
            me.clear_geometry(); i=(np.arange(nr-1)[:,None]*na+np.arange(na-1)[None,:]).ravel(); fa=np.stack([i,i+na,i+na+1,i+1],1).astype(np.int32); me.vertices.add(nv); me.loops.add(fa.size); me.polygons.add(len(fa)); me.loops.foreach_set('vertex_index',fa.ravel()); me.polygons.foreach_set('loop_start',np.arange(0,fa.size,4,dtype=np.int32)); me.vertices.foreach_set('co',co_.ravel()); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(fa),bool))
            for n,ty in (('foam','FLOAT'),('crest','FLOAT'),('at','FLOAT_VECTOR'),('rg','FLOAT'),('gh','FLOAT'),('at2','FLOAT_VECTOR')): me.attributes.new(n,ty,'POINT')
            s.n=key
        else: me.vertices.foreach_set('co',co_.ravel())
        me.attributes['foam'].data.foreach_set('value',fo.astype(np.float32)); me.attributes['crest'].data.foreach_set('value',cr.astype(np.float32)); me.attributes['at'].data.foreach_set('vector',np.stack([x,y,np.full_like(x,t*.35)],1).astype(np.float32).ravel()); rg=RG or (np.zeros(nv),np.zeros(nv),np.zeros((nv,3))); me.attributes['rg'].data.foreach_set('value',rg[0].astype(np.float32)); me.attributes['gh'].data.foreach_set('value',rg[1].astype(np.float32)); me.attributes['at2'].data.foreach_set('vector',rg[2].astype(np.float32).ravel()); me.update()
    def material(s,air):
        m=mat('sea',(.004,.016,.022),.07); N,L=nodes(m); p=bsdf(m); p.inputs['IOR'].default_value=1.33
        A1=lambda n:(lambda a:(setattr(a,'attribute_name',n),a)[1])(N.new('ShaderNodeAttribute')); at=A1('at'); cr=A1('crest'); fo=A1('foam')
        def mth(op,a,b=None,c=None):
            n=N.new('ShaderNodeMath'); n.operation=op
            for i,v in enumerate((a,b,c)):
                if v is None: continue
                if isinstance(v,(int,float)): n.inputs[i].default_value=v
                else: L.new(v,n.inputs[i])
            return n.outputs[0]
        def noi(sc,det,ro=.6,di=0.): n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=ro; n.inputs['Distortion'].default_value=di; L.new(at.outputs['Vector'],n.inputs['Vector']); return n.outputs[0]
        def rng(v,a,b,c=0.,d=1.): n=N.new('ShaderNodeMapRange'); L.new(v,n.inputs[0]); n.inputs[1].default_value=a; n.inputs[2].default_value=b; n.inputs[3].default_value=c; n.inputs[4].default_value=d; return n.outputs[0]
        # foam: lace that grows into white water
        big=noi(.55,7,.65,.6); vo=N.new('ShaderNodeTexVoronoi'); vo.feature='SMOOTH_F1' if False else 'F1'; vo.inputs['Scale'].default_value=1.5; ds=N.new('ShaderNodeVectorMath'); ds.operation='ADD'; nn=N.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value=.9; L.new(at.outputs['Vector'],nn.inputs['Vector']); L.new(at.outputs['Vector'],ds.inputs[0]); L.new(nn.outputs[1],ds.inputs[1]); L.new(ds.outputs[0],vo.inputs['Vector']); lace=rng(vo.outputs['Distance'],.20,.62); v=mth('ADD',mth('MULTIPLY',fo.outputs['Fac'],1.75),mth('ADD',mth('MULTIPLY',mth('SUBTRACT',big,.5),1.5),mth('ADD',mth('MULTIPLY',mth('SUBTRACT',lace,.62),.34),mth('MULTIPLY',mth('SUBTRACT',noi(5.5,6,.7,.8),.5),1.1)))); f=rng(v,.42,.95); st=rng(noi(.23,9,.72,1.2),.60,.78,0,.30); f=mth('MAXIMUM',f,mth('MULTIPLY',st,rng(cr.outputs['Fac'],-.6,.9)))
        # the giant wave: thin streaks that are pulled up the face, white only at the lip
        rg=A1('rg').outputs['Fac']; gh=A1('gh').outputs['Fac']; a2=A1('at2').outputs['Vector']
        def no2(sc,det,ro,di): n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=ro; n.inputs['Distortion'].default_value=di; L.new(a2,n.inputs['Vector']); return n.outputs[0]
        lip=mth('MULTIPLY',mth('POWER',gh,7.),.30); s1=rng(mth('ADD',no2(1.7,9,.68,.9),lip),.66,.90); s2=rng(no2(.55,4,.55,.3),.44,.62); f2=mth('MULTIPLY',s1,mth('MAXIMUM',s2,rng(gh,.86,1.0))); f3=mth('MULTIPLY',rng(no2(4.6,6,.6,.2),.56,.76),.10); f2=mth('MULTIPLY',mth('MAXIMUM',f2,f3),.50)
        wn=N.new('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value=.8; wn.inputs['Detail'].default_value=5; a3=N.new('ShaderNodeVectorMath'); a3.operation='MULTIPLY'; L.new(a2,a3.inputs[0]); a3.inputs[1].default_value=(1.5,.55,1.); L.new(a3.outputs[0],wn.inputs['Vector']); wa=N.new('ShaderNodeVectorMath'); wa.operation='MULTIPLY_ADD'; L.new(wn.outputs[1],wa.inputs[0]); wa.inputs[1].default_value=(1.7,1.7,.4); L.new(a3.outputs[0],wa.inputs[2])
        def no3(*k): v=no2(*k); n=v.node; L.new(a3.outputs[0],n.inputs['Vector']); return v
        def web(sc,w): q_=N.new('ShaderNodeTexVoronoi'); q_.feature='DISTANCE_TO_EDGE'; q_.inputs['Scale'].default_value=sc; L.new(wa.outputs[0],q_.inputs['Vector']); return rng(q_.outputs['Distance'],w,0.)
        pat=rng(no3(.55,5,.62,.8),.47,.63); wb=mth('MULTIPLY',mth('MAXIMUM',web(.85,.085),mth('MULTIPLY',web(2.3,.12),.6)),mth('MULTIPLY',pat,rng(gh,.12,.75,.25,.85)))
        cap=rng(mth('ADD',gh,mth('ADD',mth('MULTIPLY',mth('SUBTRACT',no3(.95,7,.66,.6),.5),.42),mth('MULTIPLY',mth('SUBTRACT',no3(3.6,6,.65,.4),.5),.18))),.905,1.0); f2=mth('MAXIMUM',cap,mth('MAXIMUM',f2,wb)); mf=N.new('ShaderNodeMix'); L.new(rg,mf.inputs[0]); L.new(f,mf.inputs[2]); L.new(f2,mf.inputs[3]); f=mth('MULTIPLY',mf.outputs[0],mth('MAXIMUM',rng(noi(13.,5,.72,.3),.38,.58,.30,1.),rng(mf.outputs[0],.80,1.)))          # bubbles and torn holes in the foam
        wc=N.new('ShaderNodeMix'); wc.data_type='RGBA'; L.new(rng(cr.outputs['Fac'],-.1,1.6),wc.inputs['Factor']); wc.inputs[6].default_value=(.0025,.012,.018,1); wc.inputs[7].default_value=(.007,.052,.056,1); fc=N.new('ShaderNodeMix'); fc.data_type='RGBA'; L.new(f,fc.inputs['Factor']); w2=N.new('ShaderNodeMix'); w2.data_type='RGBA'; L.new(rng(gh,.25,1.),w2.inputs['Factor']); w2.inputs[6].default_value=(.004,.015,.019,1); w2.inputs[7].default_value=(.017,.066,.066,1); w3=N.new('ShaderNodeMix'); w3.data_type='RGBA'; L.new(rg,w3.inputs['Factor']); L.new(wc.outputs[2],w3.inputs[6]); L.new(w2.outputs[2],w3.inputs[7]); L.new(w3.outputs[2],fc.inputs[6]); fc.inputs[7].default_value=(.50,.74,1.,1); L.new(fc.outputs[2],p.inputs['Base Color']); p.inputs['Emission Color'].default_value=(.09,.38,.36,1); L.new(mth('MULTIPLY',mth('MULTIPLY',rg,mth('POWER',gh,6.)),mth('MULTIPLY',mth('SUBTRACT',1.,f),.055)),p.inputs['Emission Strength'])
        cd=N.new('ShaderNodeCameraData'); far=rng(cd.outputs['View Distance'],25,700); L.new(mth('ADD',rng(far,0,1,.06,.26),mth('MULTIPLY',f,.6)),p.inputs['Roughness'])
        b1=N.new('ShaderNodeBump'); b1.inputs['Distance'].default_value=.30; L.new(rng(cd.outputs['View Distance'],20,300,.55,.03),b1.inputs['Strength']); L.new(mth('ADD',noi(1.9,5,.62,.4),mth('MULTIPLY',noi(9.,3,.6),.16)),b1.inputs['Height']); b2=N.new('ShaderNodeBump'); b2.inputs['Distance'].default_value=1.5; L.new(mth('MULTIPLY',rg,.55),b2.inputs['Strength']); L.new(mth('ADD',mth('ADD',no2(.9,7,.6,.7),mth('MULTIPLY',no2(3.4,4,.6,.3),.25)),mth('MULTIPLY',f,.30)),b2.inputs['Height']); L.new(b1.outputs[0],b2.inputs['Normal']); b0=N.new('ShaderNodeBump'); b0.inputs['Distance'].default_value=1.; mp=N.new('ShaderNodeMapping'); mp.vector_type='TEXTURE'; mp.inputs['Rotation'].default_value=(0,0,math.atan2(.6,.8)); mp.inputs['Scale'].default_value=(1.,2.6,1.); L.new(at.outputs['Vector'],mp.inputs['Vector'])
        def no0(sc,det,ro): n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=ro; n.inputs['Distortion'].default_value=.35; L.new(mp.outputs[0],n.inputs['Vector']); return n.outputs[0]
        ridged=lambda v: mth('SUBTRACT',1.,mth('MULTIPLY',mth('ABSOLUTE',mth('SUBTRACT',v,.5)),2.)); h0=mth('ADD',mth('MULTIPLY',mth('POWER',ridged(no0(.17,3,.5)),2.2),1.7),mth('MULTIPLY',mth('POWER',ridged(no0(.55,3,.55)),2.),.55)); L.new(h0,b0.inputs['Height']); L.new(mth('MULTIPLY',rng(cd.outputs['View Distance'],12,60,.12,WAVES[0]),mth('SUBTRACT',1.,rg)),b0.inputs['Strength']); L.new(b0.outputs[0],b1.inputs['Normal']); L.new(b2.outputs[0],p.inputs['Normal']); haze(m,air,2600.,.85); return m
class Drops:
    """water that is thrown up: thousands of drops, each one stretched the way it flies. Give each burst with go(...), they are drawn in the picture"""
    def __init__(s,n=9000,seed=1): s.R=np.random.default_rng(seed); s.max=n; s.o=mesh('drops',[(0,0,-400),(1,0,-400),(0,1,-400)],[(0,1,2)],mat('dropm',(.84,.89,.94),.45,Emission_Color=(.75,.80,.9,1),Emission_Strength=.20)); s.b=[]; s.n=0; HOOKS.append(s.update)
    def go(s,T,at,n=900,v=9.,up=13.,wide=1.,size=(.03,.16),drift=(0,0,0),line=None,seed=0,life=4.,g=9.81): s.b.append((T,V(at),n,v,up,wide,size,V(drift),line,seed,life,g))
    def update(s,t,cut,cam,co):
        P=[];D=[];Z=[]
        for T,at,n,v,up,wide,size,dr,line,seed,life,g in s.b:
            q=t-T
            if not 0<=q<life: continue
            R=np.random.default_rng(seed*7+int(T*100)); a=R.random(n)*2*pi; k=R.random(n)**.7; vv=np.stack([np.cos(a)*v*k*wide+dr[0],np.sin(a)*v*k*wide+dr[1],up*(.18+.95*R.random(n)**1.6)*(1-.45*k)+dr[2]],1); kd=.55; e_=(1-math.exp(-kd*q))/kd; p=np.array(at)[None]+vv*e_; p[:,2]-=g*(q-e_)/kd
            if line is not None: p+=(R.random(n)[:,None]-.5)*np.array(line)[None]
            vel=vv*math.exp(-kd*q); vel[:,2]-=g*(1-math.exp(-kd*q))/kd; sz=R.uniform(*size,n)*(.4+.6*R.random(n)); m=p[:,2]>LEVEL-1.5; P.append(p[m]); D.append(vel[m]); Z.append(sz[m]*(1-.5*q/life))
        if not P: s.o.hide_render=True; return
        s.o.hide_render=False; P,D,Z=np.concatenate(P)[:s.max],np.concatenate(D)[:s.max],np.concatenate(Z)[:s.max]; sp=np.linalg.norm(D,axis=1,keepdims=True)+1e-6; u=D/sp; w=np.cross(u,np.array([[.3,.7,.2]])); w/=np.linalg.norm(w,axis=1,keepdims=True)+1e-9; x=np.cross(u,w); l=(Z[:,None]*.40+sp*.0048); r=Z[:,None]*.36; n=len(P); C=np.stack([P+u*l,P-u*l*1.6,P+w*r,P-w*r,P+x*r,P-x*r],1).reshape(-1,3); k=np.arange(n)[:,None]*6; tr=np.array([(0,2,4),(0,4,3),(0,3,5),(0,5,2),(1,4,2),(1,3,4),(1,5,3),(1,2,5)]); fa=(k[:,:,None]+tr[None]).reshape(-1,3).astype(np.int32); me=s.o.data; me.clear_geometry(); me.vertices.add(len(C)); me.loops.add(fa.size); me.polygons.add(len(fa)); me.vertices.foreach_set('co',C.astype(np.float32).ravel()); me.loops.foreach_set('vertex_index',fa.ravel()); me.polygons.foreach_set('loop_start',np.arange(0,fa.size,3,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(fa),bool))
def column(at,h=14.,r=3.,life=2.6,lean=(0,0,0)):
    """cards for a Cloud: a pillar of white water"""
    def fn(i,q,s):
        u=h*(.25+.85*s[2])*1.55/9.81**.5*.62; z=at[2]+max(-2,(h*(.35+.75*s[2]))*(1-((q/(.55+.35*s[2])/1.35)-1)**2)); a=s[0]*6.28; k=r*(.25+.9*s[1])*(.35+q*.75); return (at[0]+math.cos(a)*k+lean[0]*q,at[1]+math.sin(a)*k+lean[1]*q,z),(.7+1.6*s[3])*r*.42*(.5+q*.8),cl(1-q/life/(.55+.6*s[2]))**1.2*cl(q*14)*.95
    return fn
def objpos(m):
    """the pattern sticks to the object (moved along by its colour value), so that pieces take their pattern with them when they fall"""
    N,L=nodes(m); tc=N.new('ShaderNodeTexCoord'); oi=N.new('ShaderNodeObjectInfo'); sc=N.new('ShaderNodeSeparateColor'); L.new(oi.outputs['Color'],sc.inputs[0]); c=N.new('ShaderNodeCombineXYZ'); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(sc.outputs[0],mu.inputs[0]); mu.inputs[1].default_value=1000; L.new(mu.outputs[0],c.inputs[0]); a=N.new('ShaderNodeVectorMath'); a.operation='ADD'; L.new(tc.outputs['Object'],a.inputs[0]); L.new(c.outputs[0],a.inputs[1])
    for l in [l for l in L if l.from_node.type=='NEW_GEOMETRY' and l.from_socket.name=='Position']: t=l.to_socket; L.remove(l); L.new(a.outputs[0],t)
    return m
SEG=12.; TW_=360.
class Bridge:
    """a hanging bridge along +X. fall[n] = second at which piece n (from n*12 m) breaks off"""
    def torn(s,air):
        """the broken end: black asphalt on top, under it rough grey concrete with stones, dark in the cracks"""
        m=mat('torn',(.12,.12,.125),.95); N,L=nodes(m); p=bsdf(m); tc=N.new('ShaderNodeTexCoord'); vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=9.; L.new(tc.outputs['Object'],vo.inputs['Vector']); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=2.2; nt.inputs['Detail'].default_value=11; nt.inputs['Roughness'].default_value=.72; L.new(tc.outputs['Object'],nt.inputs['Vector'])
        a=N.new('ShaderNodeMapRange'); L.new(nt.outputs[0],a.inputs[0]); a.inputs[1].default_value=.36; a.inputs[2].default_value=.68; a.inputs[3].default_value=.050; a.inputs[4].default_value=.260; b=N.new('ShaderNodeMapRange'); L.new(vo.outputs['Distance'],b.inputs[0]); b.inputs[1].default_value=.0; b.inputs[2].default_value=.75; b.inputs[3].default_value=1.35; b.inputs[4].default_value=.35; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(a.outputs[0],mu.inputs[0]); L.new(b.outputs[0],mu.inputs[1])
        sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sp.inputs[0]); z=N.new('ShaderNodeMapRange'); L.new(sp.outputs[2],z.inputs[0]); z.inputs[1].default_value=-.19; z.inputs[2].default_value=-.15; z.inputs[3].default_value=1.; z.inputs[4].default_value=.14; m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; L.new(mu.outputs[0],m2.inputs[0]); L.new(z.outputs[0],m2.inputs[1]); cb=N.new('ShaderNodeCombineColor')
        for i,k in enumerate((.60,.95,1.40)): q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(m2.outputs[0],q.inputs[0]); q.inputs[1].default_value=k; L.new(q.outputs[0],cb.inputs[i])
        L.new(cb.outputs[0],p.inputs['Base Color']); bu=N.new('ShaderNodeBump'); bu.inputs['Distance'].default_value=.12; bu.inputs['Strength'].default_value=.9; L.new(nt.outputs[0],bu.inputs['Height']); L.new(bu.outputs[0],p.inputs['Normal']); haze(m,air); return m
    def __init__(s,x0,x1,tower0=60.,air=(.50,.33,.32),paint=(.30,.035,.02)):
        s.x0,s.x1,s.t0=x0,x1,tower0; s.fall={}; s.tq={}; s.last={}
        road=objpos(road_mat()); haze(road,air); con=mat('concrete',(.20,.19,.185),.85); N,L=nodes(con); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=1.3; nt.inputs['Detail'].default_value=9; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],nt.inputs['Vector']); r=N.new('ShaderNodeMapRange'); L.new(nt.outputs[0],r.inputs[0]); r.inputs[3].default_value=.09; r.inputs[4].default_value=.32; cb=N.new('ShaderNodeCombineColor'); [L.new(r.outputs[0],cb.inputs[i]) for i in range(3)]; L.new(cb.outputs[0],bsdf(con).inputs['Base Color']); haze(con,air); st=mat('redsteel',paint,.45); N,L=nodes(st); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=.7; nt.inputs['Detail'].default_value=8; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],nt.inputs['Vector']); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; r=N.new('ShaderNodeMapRange'); L.new(nt.outputs[0],r.inputs[0]); r.inputs[1].default_value=.42; r.inputs[2].default_value=.72; L.new(r.outputs[0],mx.inputs['Factor']); mx.inputs[6].default_value=(*paint,1); mx.inputs[7].default_value=(*[c*.45+.01 for c in paint],1); L.new(mx.outputs[2],bsdf(st).inputs['Base Color']); haze(st,air); grey=mat('railsteel',(.33,.34,.36),.35,.7); haze(grey,air); lampm=mat('blamp',(1,.8,.5),.4,Emission_Color=(1,.66,.32,1),Emission_Strength=22); snow=mat('kerbsnow',(.80,.84,.92),.8); haze(snow,air); s.st=st; s.con=con; s.M=[con,road,st,grey,lampm,snow,s.torn(air)]
        def seg(lamp):
            v=[];f=[];mi=[]; nu,nv=64,14; W=6.3; D=1.9
            jag=lambda y,z:.75*noise.noise(V((y*.8,z*1.3,3)))+.42*noise.noise(V((y*2.3,z*2.9,8)))+.22*noise.cell(V((y*2.6,z*3.4,5)))+.10*noise.noise(V((y*8,z*9,2)))-(.16 if z<-.16 else 0.)
            for x in (0,SEG):
                for j in range(nv):
                    for i in range(nu): u=-1+2*i/(nu-1); d=j/(nv-1); w=W*(1-.42*max(0,d-.25)/.75); y=u*w; z=-D*d-.004; v.append((x+jag(y,z),y,z))
            n=nu*nv; id_=lambda e_,i,j:e_*n+j*nu+i
            for i in range(nu-1):
                y=(v[id_(0,i,0)][1]+v[id_(0,i+1,0)][1])/2; f.append((id_(0,i,0),id_(1,i,0),id_(1,i+1,0),id_(0,i+1,0))); mi.append(1 if abs(y)<4.45 else 0); f.append((id_(0,i,nv-1),id_(0,i+1,nv-1),id_(1,i+1,nv-1),id_(1,i,nv-1))); mi.append(0)
                for j in range(nv-1): f.append((id_(0,i,j),id_(0,i+1,j),id_(0,i+1,j+1),id_(0,i,j+1))); mi.append(6); f.append((id_(1,i,j),id_(1,i,j+1),id_(1,i+1,j+1),id_(1,i+1,j))); mi.append(6)
            for j in range(nv-1): f.append((id_(0,0,j),id_(0,0,j+1),id_(1,0,j+1),id_(1,0,j))); mi.append(0); f.append((id_(0,nu-1,j),id_(1,nu-1,j),id_(1,nu-1,j+1),id_(0,nu-1,j+1))); mi.append(0)
            def bx(a,b,m):
                k=len(v); v.extend([(x,y,z) for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])]); f.extend([(k+0,k+1,k+3,k+2),(k+4,k+6,k+7,k+5),(k+0,k+4,k+5,k+1),(k+2,k+3,k+7,k+6),(k+0,k+2,k+6,k+4),(k+1,k+5,k+7,k+3)]); mi.extend([m]*6)
            for q in (1,-1):
                bx((.02,q*5.4-.95,0),(SEG-.02,q*5.4+.95,.20),0); bx((.05,q*5.45-.72,.2),(SEG-.05,q*5.45+.72,.255),5)
                for i in range(6): bx((i*2+.95,q*6.15-.05,.2),(i*2+1.05,q*6.15+.05,1.35),2)
                for z in (.5,.75,1.0): bx((0,q*6.15-.02,z-.02),(SEG,q*6.15+.02,z+.02),2)
                bx((0,q*6.15-.06,1.32),(SEG,q*6.15+.06,1.40),2); bx((0,q*4.55-.03,.42),(SEG,q*4.55+.03,.72),3)
                for i in range(3): bx((i*4+1.9,q*4.62-.05,.0),(i*4+2.,q*4.62+.05,.72),3)
            for x in (1.,SEG-1.): bx((x-.25,-6.9,-1.3),(x+.25,6.9,-.7),2)
            r=random.Random(2)
            for x,sg in ((.0,1),(SEG,-1)):
                for i in range(22): y=r.uniform(-5.6,5.6); z=-r.uniform(.12,1.2); l=r.uniform(.15,.75); bx((x-l*(1 if sg>0 else .6),y-.012,z-.012),(x+l*(.6 if sg>0 else 1),y+.012,z+.012),2)
            if lamp:
                for q in (1,-1): bx((5.93,q*6.3-.07,.2),(6.07,q*6.3+.07,7.2),2); bx((5.95,q*5.4-.9,7.12),(6.05,q*5.4+.9,7.22),2); bx((5.86,q*4.7-.3,7.03),(6.14,q*4.7+.3,7.12),4)
            me=bpy.data.meshes.new('seg'); me.from_pydata(v,[],f); [me.materials.append(m) for m in s.M]; me.polygons.foreach_set('material_index',mi); me.validate(); me.update(); return me
        A_,B_=seg(0),seg(1); s.o={}; r=random.Random(5)
        for n in range(int(x0//SEG),int(x1//SEG)): o=link(bpy.data.objects.new('seg',B_ if n%3==0 else A_)); o.location=(n*SEG,0,0); o.color=(n*SEG/1000,r.random(),r.random(),1); s.o[n]=o; s.tq[n]=(r.uniform(-1,1),r.uniform(-1,1),r.random())
        # towers
        s.tw={}; v=[];f=[]
        def bx(c,h0,h1,z0,z1):
            k=len(v)
            for z,h in ((z0,h0),(z1,h1)): v.extend([(c[0]+a*h[0],c[1]+b*h[1],z) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))])
            f.extend([(k,k+3,k+2,k+1),(k+4,k+5,k+6,k+7)]+[(k+i,k+(i+1)%4,k+4+(i+1)%4,k+4+i) for i in range(4)])
        for q in (1,-1):
            bx((0,q*8.4),(2.3,1.55),(1.6,1.15),-60,52); bx((0,q*8.4),(2.6,1.85),(2.6,1.85),51.2,52.4)
            for z in range(-8,50,6): bx((0,q*8.4),(2.3-.0063*(z+60)+.07,1.55-.0036*(z+60)+.07),(2.3-.0063*(z+60)+.07,1.55-.0036*(z+60)+.07),z,z+.35)
        for z,h in ((17,2.6),(29,2.2),(40,2.0),(49,2.2),(-3.4,1.2)): bx((0,0),(1.5,8.4),(1.5,8.4),z,z+h); bx((0,0),(1.7,8.4),(1.7,8.4),z+h,z+h+.25)
        for z0,z1 in ((19.6,29),(31.2,40),(42,49)):
            for q in (1,-1):
                for i in range(12): a=i/12; b=(i+1)/12; y0,y1=q*(-7.4+14.8*a),q*(-7.4+14.8*b); k=len(v); Z0,Z1=lp(z0,z1,a),lp(z0,z1,b); v.extend([(sx*.35,yy,zz+dz) for sx in(-1,1) for yy,zz in((y0,Z0),(y1,Z1)) for dz in(-.35,.35)]); f.extend([(k,k+1,k+3,k+2),(k+4,k+6,k+7,k+5),(k,k+4,k+5,k+1),(k+2,k+3,k+7,k+6),(k,k+2,k+6,k+4),(k+1,k+5,k+7,k+3)])
        tm=bpy.data.meshes.new('tower'); tm.from_pydata(v,[],f); tm.materials.append(st); tm.validate(); tm.update(); red=mat('warn',(1,.05,.02),.4,Emission_Color=(1,.04,.02,1),Emission_Strength=26)
        for x in np.arange(tower0-TW_*math.ceil((tower0-x0)/TW_),x1,TW_): o=link(bpy.data.objects.new('tower',tm)); o.location=(x,0,0); s.tw[round(float(x))]=o; [cyl('wl',.35,.7,(0,q*8.4,52.8),red,parent=o) for q in(1,-1)]
        s.nocab=None; s.cab=mesh('cables',[(0,0,-300),(1,0,-300),(0,1,-300)],[(0,1,2)],st); s.fallen=lambda t:{}; s.tfall=None; HOOKS.append(s.cables)
    def pose(s,t,sea=None):
        """moves the pieces that have broken off; returns the pieces that hit the water: (n, second, x)"""
        for n,o in s.o.items():
            T=s.fall.get(n); q=-1 if T is None else t-T; a,b,c=s.tq[n]; base=V((n*SEG,0,0)); st=0 if q<=-.5 else 2 if q>7 else 1; l=s.last.get(n)
            if st!=1:                                   # standing still or gone: only remember it where that begins and ends
                pos=lambda q_:(base.x,0,-90. if q_==2 else 0.)
                if l and l[0]==st and 0<=F[0]-l[1]<=3: l[1]=F[0]; continue
                if l and l[0]!=1 and l[1]!=l[2]: k=F[0]; F[0]=l[1]; place(o,pos(l[0]),Matrix.Identity(3)); F[0]=k
                place(o,pos(st),Matrix.Identity(3)); s.last[n]=[st,F[0],F[0]]; continue
            if l and l[0]!=1 and l[1]!=l[2]: k=F[0]; F[0]=l[1]; place(o,(base.x,0,-90. if l[0]==2 else 0.),Matrix.Identity(3)); F[0]=k
            s.last[n]=[1,F[0],F[0]]
            if q<=0: j=.02*math.sin(t*55+n)*(q+.5)*2; place(o,(base.x,0,j),Matrix.Identity(3)); continue
            # first it hangs on its front edge and tips down at the back, then it falls free
            h=.20+.10*c; th=min(q,h); ang=2.6*th*th+max(0,q-h)*(.55+.35*c); f=max(0,q-h*.6); z=-4.905*f*f; sink=LEVEL-3; z=max(z,sink-6*(1-math.exp(-max(0,f-1.5)*.8))); piv=V((SEG,0,-.9)); R=ry(-ang)@rx(a*.42*max(0,q-h)*(1.4))@rz(b*.10*q); p=base+piv+V((-1.2*f,b*.9*f,z))-R@piv; place(o,p,R); 
    def hits(s): return [(n,T+1.78) for n,T in s.fall.items()]
    def cz(s,x):
        """height of the big cable; at the end of the bridge it bends down to its anchor beside the road (it had ended in the air)"""
        u=((x-s.t0)%TW_)/TW_; z=5.+45.*(2*u-1)**2; k=min(1,max(0,(x-s.x1+48)/46.)); k=k*k*(3-2*k); return z*(1-k)-2.2*k
    def dropped(s,xs,Z,t):
        """when a tower falls (tfall = x, height, its angle over time, second of the hit) the big cables come down with it and land beside the road: how far each point moves forward, how much it is down (0..1) and how many metres"""
        n=len(xs); xo=np.zeros(n); tq=np.zeros(n); zd=np.zeros(n)
        if s.tfall:
            xt,H,fn,T=s.tfall
            for i,x in enumerate(xs):
                r=abs(x-xt)/(TW_/2)
                if r>=1 or fn(t)<=0: continue
                lg=.22*r; th=fn(t-lg); tq[i]=1-math.cos(th); xo[i]=H*math.sin(th)*math.exp(-((x-xt)/90)**2); k=max(0,(r-.3)/.7); k=k*k*(3-2*k); q=max(0,t-lg-T); ze=.95+1.5*math.exp(-((x-xt)/25)**2)+4.05*k+.5*abs(math.sin(7*q))*math.exp(-2.5*q)*(1-r); zd[i]=max(0,Z[i]-ze)*tq[i]
        return xo,tq,zd
    def cables(s,t,cut,cam,co):
        v=[];f=[]; X0=max(s.x0,cam.x-1300); X1=min(s.x1+1,cam.x+1700); xs=np.arange(math.ceil(X0/12)*12,X1,6.); P=[]
        def tube(pts,r,k=5):
            pts=np.array(pts); d=np.gradient(pts,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; u=np.cross(d,[[.05,1.,.1]]); u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9; w=np.cross(d,u); a=np.arange(k)*2*pi/k; q=pts[:,None]+r*(np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*w[:,None]); b=sum(len(x) for x in v); v.append(q.reshape(-1,3)); m=len(pts); i=(np.arange(m-1)[:,None]*k+np.arange(k)[None]).ravel(); j=(np.arange(m-1)[:,None]*k+(np.arange(k)+1)[None]%k).ravel(); f.append(np.stack([i,j,j+k,i+k],1)+b)
        def drop(x):
            T=s.fall.get(int(x//SEG)); return 0. if T is None or t<T else t-T
        for q in (1,-1):
            if cut.k.get('nocab') in (q,2): continue
            # the cable is one long rope: what falls in one place pulls its neighbours down softly, and it stays fixed on the towers
            D_=np.array([drop(x) for x in xs]); Z=np.array([s.cz(x) for x in xs]); a=np.maximum(0,D_-.15); u=(xs-s.t0)%TW_; u=np.minimum(u,TW_-u); hold=np.clip((u-1)/42,0,1); hold=hold*hold*(3-2*hold); XO,TQ,ZD=s.dropped(xs,Z,t); Z=Z-ZD; hold=np.maximum(hold,TQ); K_=np.exp(-.5*(np.arange(-6,7)/2.4)**2); K_/=K_.sum(); soft=lambda q_:np.convolve(np.pad(q_,6,mode='edge'),K_,'valid')
            dz=soft(np.minimum(6*a*a,(Z*.35+4)*(1-np.exp(-a))*1.2)-.5*np.sin(D_*7+xs*.1)*np.exp(-D_)*np.minimum(1,D_*4))*hold; dy=soft(1.8*np.sin(D_*1.9+xs*.05)*np.minimum(1,D_*.5))*hold; L=[(x+o_,q*(8.2+b_),max(LEVEL-4,z-c_)) for x,o_,z,b_,c_ in zip(xs,XO,Z,dy,dz)]
            G=np.array(L); G_=np.vstack([2*G[:1]-G[1:2],G,2*G[-1:]-G[-2:-1]]); k=np.arange(4)[:,None,None]/4; p0,p1,p2,p3=G_[:-3],G_[1:-2],G_[2:-1],G_[3:]; tube(np.vstack([(.5*(2*p1+(p2-p0)*k+(2*p0-5*p1+4*p2-p3)*k*k+(3*p1-p0-3*p2+p3)*k**3)).transpose(1,0,2).reshape(-1,3),G[-1:]]),.30,7)
            for x in xs[::2]:
                d=drop(x); z=s.cz(x); w=max(0,d-.3)
                if d==0: tube([L[int(round((x-xs[0])/6))],(x,q*6.9,-.7)],.055,4); tube([(x,q*6.9,.55),(x,q*6.9,.10),(x,q*6.9,-.35),(x,q*6.9,-.95)],.13,6)
                else:
                    i=int(round((x-xs[0])/6)); top=L[i]; ln=z*.96; am=.62*math.exp(-w*.30)*min(1,w*2.2); pt=[]; px,py,pz=top; NS=14
                    for i_ in range(NS+1):
                        u_=i_/NS; pt.append((px,py,pz)); a_=am*(.25+.95*u_)*math.sin(w*3.1+x*.7-2.3*u_)+.10*u_*math.sin(w*6.3+x-5*u_)*math.exp(-w*.5); b__=am*.45*u_*math.sin(w*2.3+x*1.3-1.6*u_); dl=ln*.96/NS; px+=dl*math.sin(a_)*math.cos(b__); py+=q*dl*math.sin(b__); pz-=dl*math.cos(a_)*math.cos(b__)
                    tube(pt,.055,5)
        if not v: tube([(0,0,-300),(1,0,-300)],.1)
        v=np.concatenate(v).astype(np.float32); f=np.concatenate(f).astype(np.int32); me=s.cab.data; me.clear_geometry(); me.vertices.add(len(v)); me.loops.add(f.size); me.polygons.add(len(f)); me.vertices.foreach_set('co',v.ravel()); me.loops.foreach_set('vertex_index',f.ravel()); me.polygons.foreach_set('loop_start',np.arange(0,f.size,4,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
class Shark:
    """megalodon, looks to +X, middle of the body at the origin"""
    def __init__(s,scale=.62):
        s.h=load('7e65b8c5',scale=scale,turn=pi/2,ground=False); s.a=parts(s.h,'ARMATURE')[0]; s.a.animation_data_clear(); s.B=s.a.pose.bones; s.L=28*scale
        for b in s.B: b.rotation_mode='QUATERNION'
        tint(s.h,1.35,.42)
        for o in parts(s.h):
            for sl in o.material_slots: bsdf(sl.material).inputs['Roughness'].default_value=.22; bsdf(sl.material).inputs['Specular IOR Level'].default_value=.7
    def side(s,n,ang,ax=(1,0,0)):
        b=s.B[n]; q=(b.bone.matrix_local.to_3x3().inverted()@V(ax)).normalized(); b.rotation_quaternion=Quaternion(q,ang); b.keyframe_insert('rotation_quaternion',frame=F[0])
    def set(s,t,p,R,jaw=0.,sw=.2,sp=5.,bend=0.,size=None):
        """jaw 0..1, sw: how much the tail beats, bend: the whole body curls (up +)"""
        place(s.h,p,R,size); s.side('Bone.026_Armature_17',.95*jaw); s.side('Bone.008_Armature_14',-.34*jaw)
        for i,n in enumerate(('Bone.003_Armature_5','Bone.002_Armature_4','Bone.004_Armature_3')):
            b=s.B[n]; m=b.bone.matrix_local.to_3x3().inverted(); q=Quaternion((m@V((0,1,0))).normalized(),sw*(.6+.4*i)*math.sin(t*sp-i*.8))@Quaternion((m@V((1,0,0))).normalized(),bend*.5); b.rotation_quaternion=q; b.keyframe_insert('rotation_quaternion',frame=F[0])
        for i,n in enumerate(('Bone.007_Armature_19','Bone.006_Armature_18')): b=s.B[n]; m=b.bone.matrix_local.to_3x3().inverted(); b.rotation_quaternion=Quaternion((m@V((0,1,0))).normalized(),-sw*.35*math.sin(t*sp+.8))@Quaternion((m@V((1,0,0))).normalized(),-bend*.35); b.keyframe_insert('rotation_quaternion',frame=F[0])
        for i,n in enumerate(('Bone.013_Armature_21','Bone.014_Armature_24')): s.side(n,.18*math.sin(t*2.3+i*2),(0,0,1))
