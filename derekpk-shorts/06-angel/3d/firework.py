# firework.py : New Year fireworks as real glowing stars in the 3D scene (trees and houses cover them, the snow lights up in their colour)
from kit import *
import film
GOLD=((1.,.80,.42),(1.,.42,.07)); RED=((1.,.55,.40),(1.,.05,.04)); GREEN=((.80,1.,.62),(.08,1.,.20)); BLUE=((.70,.84,1.),(.08,.26,1.)); PINK=((1.,.70,.90),(1.,.10,.50)); WHITE=((1.,.96,.88),(1.,.80,.52))
class Fireworks:
    """bursts: [(time, place, (first colour, later colour), size in metres, kind)] kind 'ball', 'willow' (long gold rain) or 'ring'. Call hook(t,on,camera) before every picture (film.HOOKS)
    every star = a thin streak (where it was during the last moment) with a bright head, plus one soft glow around the whole burst"""
    N=190; K=8; UP=.75; GLOW=1.; LAMP=1.; VEL=(0.,0.,0.)          # VEL: the speed the thing had when it burst; its stars keep it for a while
    def __init__(s,bursts,power=1.,eye=None):
        s.B=bursts; s.pw=power; K,N_=s.K,s.N; nv=2*K+6; s.nv=nv; f=[]
        for i in range(N_):
            b=i*nv; f+=[(b+2*j,b+2*j+1,b+2*j+3) for j in range(K-1)]+[(b+2*j,b+2*j+3,b+2*j+2) for j in range(K-1)]; h=b+2*K; f+=[(h+a,h+c,h+d) for a in (0,1) for c,d in ((2,4),(4,3),(3,5),(5,2))]
        s.O6=np.array([(0,0,1),(0,0,-1),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0)],float); s.o=[]; s.g=[]; s.r=[]
        m=bpy.data.materials.new('firework'); m.use_nodes=True; N,L=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); at=N.new('ShaderNodeAttribute'); at.attribute_name='glow'; L.new(at.outputs['Color'],em.inputs[0]); L.new(em.outputs[0],ou.inputs[0]); m.cycles.emission_sampling='NONE'
        for i,b in enumerate(bursts):
            me=bpy.data.meshes.new('fw'); me.from_pydata([(0,0,-500)]*(N_*nv),[],f); me.attributes.new('glow','FLOAT_COLOR','POINT'); me.materials.append(m); o=link(bpy.data.objects.new('fw',me)); o.visible_shadow=False; o.visible_diffuse=False; s.o.append(o); R=np.random.default_rng(900+i); d=R.normal(size=(N_,3)); d/=np.linalg.norm(d,axis=1)[:,None]
            if b[4]=='ring': d[:,2]*=.06; d/=np.linalg.norm(d,axis=1)[:,None]; c,q=math.cos(1.0),math.sin(1.0); d=np.stack([d[:,0]*c-d[:,2]*q,d[:,1],d[:,0]*q+d[:,2]*c],1)
            if b[4]=='ring' and eye is not None:                     # a ring is only a ring when one looks into it, a little from the side
                n=(V(b[1])-V(eye)).normalized(); sd=n.cross(V((0,0,1))).normalized(); up=sd.cross(n); n2=(n+sd*.45+up*.55).normalized(); e1=n2.cross(V((0,0,1))).normalized(); e2=n2.cross(e1); d=R.normal(size=(N_,3)); d[:,2]*=.06; d/=np.linalg.norm(d,axis=1)[:,None]; d=d@np.array([tuple(e1),tuple(e2),tuple(n2)])
            s.r.append((d,R.uniform(.88,1.03,N_) if b[4]!='willow' else R.uniform(.5,1.,N_),R.uniform(.75,1.25,N_),R.uniform(0,6.28,N_)))
            # the glow: a square with a soft round light, see-through
            gm=bpy.data.materials.new('fwglow'); gm.use_nodes=True; N,L=nodes(gm); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); ad=N.new('ShaderNodeAddShader'); em=N.new('ShaderNodeEmission'); tr=N.new('ShaderNodeBsdfTransparent'); uv=N.new('ShaderNodeUVMap'); vm=N.new('ShaderNodeVectorMath'); vm.operation='DISTANCE'; vm.inputs[1].default_value=(.5,.5,0); mr=N.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHERSTEP'; mr.inputs[1].default_value=.5; mr.inputs[2].default_value=0; pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.2; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=0
            L.new(uv.outputs[0],vm.inputs[0]); L.new(vm.outputs['Value'],mr.inputs[0]); L.new(mr.outputs[0],pw.inputs[0]); L.new(pw.outputs[0],mu.inputs[0]); L.new(mu.outputs[0],em.inputs[1]); L.new(em.outputs[0],ad.inputs[0]); L.new(tr.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],ou.inputs[0]); gm.cycles.emission_sampling='NONE'
            h=mesh('fwglow',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)],gm); u_=h.data.uv_layers.new(); [setattr(u_.data[j],'uv',c) for j,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; h.rotation_mode='QUATERNION'; h.visible_shadow=False; h.visible_diffuse=False; s.g.append((h,em,mu))
        s.L=[]
        for i in range(4): l=bpy.data.lights.new('fwl','POINT'); l.shadow_soft_size=5; o=link(bpy.data.objects.new('fwl',l)); o.visible_camera=False; l.energy=0; s.L.append(o)
    def hook(s,t,on=True,cam=None):
        E=[(0,None,None)]*4; K=s.K; C0=np.array(cam.matrix_world.translation) if cam else np.zeros(3)
        for i,(t0,P,(c0,c1),R_,kind) in enumerate(s.B):
            d,v,z,ph=s.r[i]; q=t-t0; wil=kind=='willow'; life=2.7 if wil else 1.8; o=s.o[i]; h,em,mu=s.g[i]; vis=on and -s.UP<q<life+.1; o.hide_render=h.hide_render=not vis
            if not vis: continue
            n=s.N; X=np.full((n,K,3),(0,0,-500.)); W=np.zeros((n,K)); C=np.zeros((n,K,3)); hs=np.zeros(n); k=1.7 if wil else 2.5; g=4.2 if wil else 2.4; P=np.array(P,float)+(np.array(s.VEL)*(1-math.exp(-.8*q))/.8 if q>0 else 0.); J=np.arange(K)[None]; tail=(1-J/(K-1))**1.3
            if q<0:                                                       # the rocket climbs with a little tail
                for m_ in range(3):
                    w=np.maximum(q-J[0]*.022-m_*.004,-s.UP); u=1+w/s.UP; X[m_]=P*(1,1,0)+np.stack([.5*np.sin(w*9),.5*np.cos(w*7),P[2]*(1-(1-u)**1.7)],1); W[m_]=.09*tail[0]; C[m_]=np.array((1.,.55,.18))*(16*tail[0]**1.5)[:,None]
                hs[0]=.11
            else:
                w=np.maximum(0,q-J*(.085 if wil else .040)); r_=(1-np.exp(-k*w))*v[:,None]*R_*1.04; X=P+d[:,None]*r_[...,None]; X[...,2]-=g*(w/k-(1-np.exp(-k*w))/(k*k)); L_=np.clip(1-q/(life*z*.92),0,1); fl=np.where(q>life*.5,.45+.55*np.sin(t*43+ph*9)**2,1.); m_=sm(q/.38); c=np.array(c0)*(1-m_)+np.array(c1)*m_; br=15*L_**.7*fl*(1+2.2*math.exp(-q*9)); C=c*(br[:,None]*tail)[...,None]; W=(.028+.026*L_)[:,None]*(.35+.65*tail)*(L_>0)[:,None]; hs=np.where(L_>0,.045+.042*L_,0); C[:,0]+=(.20*br)[:,None]
                e_=(math.exp(-q*2.6)+.30*max(0,1-q/life))*sm(q/.17); m_=sm(q/.35); E[i%4]=(e_,P,tuple(a*(1-m_)+b*m_ for a,b in zip(c0,c1))) if e_>E[i%4][0] else E[i%4]          # the light on the snow swells and fades softly, every burst has a lamp of its own: no jumps
            T=np.gradient(X,axis=1); S_=np.cross(T,X-C0); S_/=np.maximum(np.linalg.norm(S_,axis=2),1e-9)[...,None]; V_=np.zeros((n,s.nv,3)); V_[:,0:2*K:2]=X+S_*W[...,None]; V_[:,1:2*K:2]=X-S_*W[...,None]; V_[:,2*K:]=X[:,:1]+s.O6[None]*hs[:,None,None]; c4=np.ones((n,s.nv,4),np.float32); c4[:,0:2*K:2,:3]=C*s.pw; c4[:,1:2*K:2,:3]=C*s.pw; c4[:,2*K:,:3]=C[:,:1]*s.pw*1.3
            me=o.data; me.vertices.foreach_set('co',V_.astype(np.float32).ravel()); me.attributes['glow'].data.foreach_set('color',c4.ravel()); me.update()
            if q>=0: b_=math.exp(-q*4.5)*1.0+.16*max(0,1-q/life); h.location=V(P)-V((0,0,g*q*q*.12)); h.rotation_quaternion=(V(P)-V(C0)).to_track_quat('-Z','Y'); h.scale=[R_*(1.5+1.1*min(1,q*2))]*3; em.inputs[0].default_value=(*[a*.6+b*.4 for a,b in zip(c1,c0)],1); mu.inputs[1].default_value=.55*b_*s.pw*s.GLOW
            else: h.hide_render=True
        for l,(e_,P,c) in zip(s.L,E): l.hide_render=e_<=.01; l.data.energy=34000*e_*s.LAMP; l.data.color=c or (1,1,1); l.location=P if P is not None else (0,0,-500)
