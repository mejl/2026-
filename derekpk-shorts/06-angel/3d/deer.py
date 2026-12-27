"""turns the simple reindeer model into a real animal: lit skin with new colours, fur (long mane at the neck, short on head and legs), dark shiny eyes, antlers of horn, a red leather harness and straps to the sleigh"""
import bpy,numpy as np,math,random
from mathutils import Vector as V,Matrix
import kit,catpaint
from kit import parts,nodes,bsdf,mat,mesh,link,place,show
SKIN=[None]
ss=lambda a,lo,hi:(lambda u:u*u*(3-2*u))(np.clip((a-lo)/(hi-lo),0,1))
def comps(o):
    p=list(range(len(o.data.vertices)))
    def r(i):
        while p[i]!=i: p[i]=p[p[i]]; i=p[i]
        return i
    for e in o.data.edges: p[r(e.vertices[0])]=r(e.vertices[1])
    return np.array([r(i) for i in range(len(p))])
def skin(o,M):
    """greyish brown coat, pale shaggy neck and belly, dark back, legs and face, light tip of the muzzle"""
    if SKIN[0] and SKIN[0].name in bpy.data.images: return SKIN[0]
    im=next(n.image for sl in o.material_slots for n in sl.material.node_tree.nodes if n.type=='TEX_IMAGE'); w,h=im.size; px=np.empty(w*h*4,np.float32); im.pixels.foreach_get(px); L=px.reshape(h,w,4)[:,:,:3].mean(2)
    me=o.data; me.calc_loop_triangles(); tri=np.array([t.loops for t in me.loop_triangles]); li=np.array([l.vertex_index for l in me.loops]); uv=np.empty(len(li)*2,np.float32); me.uv_layers.active.data.foreach_get('uv',uv); R,hit=catpaint.raster(uv.reshape(-1,2),tri,M[li].astype(np.float32)); X,Y,Z=R[...,0],R[...,1],R[...,2]; N=catpaint.N
    q=np.clip((np.arange(N)*h/N).astype(int),0,h-1); L=L[q][:,np.clip((np.arange(N)*w/N).astype(int),0,w-1)]; w1=catpaint.wob(X*5,Y*5,Z*5,1.)/3; w2=catpaint.wob(X*17+3,Y*17,Z*17-2,1.)/3; w3=catpaint.wob(X*47,Y*47+5,Z*47,1.)/3; head=ss(X,.60,.72)*ss(Z,1.35,1.5); pale=ss(catpaint.blur(L,5)+.05*w2+.03*w3,.40,.54)*(1-head)
    br=np.array([.150,.112,.082]); dk=np.array([.072,.052,.039]); cr=np.array([.60,.535,.455]); c=br+(dk-br)*np.clip(ss(Z,1.02,1.28)*.75+(1-ss(Z,.45,.75))*.7+head*.75,0,1)[...,None]; c=c+(cr*.55-c)*((1-ss(Z,.62,.78))*ss(Z,.52,.62)*.6*(1-head))[...,None]; c=c+(cr-c)*pale[...,None]; tip=ss(X,1.03,1.085)*head; c=c+(np.array([.20,.165,.135])-c)*(tip*.75)[...,None]; zn=float(M[M[:,0]>1.05][:,2].mean()); xn=float(M[:,0].max()); no=1-ss(np.sqrt(((X-xn+.030)/1.3)**2+(np.abs(Y)-.042)**2+(Z-zn-.012)**2),.010,.020); c=c+(np.array([.008,.006,.005])-c)*(no*head)[...,None]; pad=1-ss(np.sqrt(((X-xn+.012)/1.7)**2+(Y/1.75)**2+((Z-zn-.018)/1.05)**2),.024,.038); c=c+(np.array([.016,.012,.011])-c)*(pad*head)[...,None]; hoof=1-ss(Z,.05,.085); c=c+(np.array([.018,.014,.011])-c)*hoof[...,None]
    c=np.clip(c*(1+.22*w1+.16*w2+.14*w3)[...,None],0,1); c[~hit]=br; ni=bpy.data.images.new('deerskin',N,N,float_buffer=True); ni.colorspace_settings.name='Linear Rec.709'; a=np.ones((N,N,4),np.float32); a[:,:,:3]=c; ni.pixels.foreach_set(a.ravel()); ni.update(); ni.pack(); SKIN[0]=ni; return ni
def strap(name,o,arm,M,body,plane,n,wide,out,m,low=.66):
    """a leather band around the body: `plane` = point and direction it goes around; hangs on the bones of the skin under it"""
    p0,d=V(plane[0]),V(plane[1]).normalized(); a=d.cross(V((0,1,0))).normalized(); b=V((0,1,0)); I=[i for i in body if abs((V(M[i])-p0).dot(d))<.11 and (V(M[i])-p0).length<.75 and M[i][2]>low]; Q=np.array([((V(M[i])-p0).dot(a),(V(M[i])-p0).dot(b)) for i in I]); c=(Q.max(0)+Q.min(0))/2; vs=[]
    rr=[]
    for k in range(n):
        t=2*math.pi*k/n; u=np.array([math.cos(t),math.sin(t)]); rr.append(max(float(((Q-c)@u).max()),.05))
    rr=np.array(rr); hull=[min(rr[j]/max(math.cos(2*math.pi*(k-j)/n),1e-6) for j in range(n) if math.cos(2*math.pi*(k-j)/n)>.25) for k in range(n)]
    for k in range(n):
        t=2*math.pi*k/n; u=(math.cos(t),math.sin(t))
        for s,r in ((-1,0),(-1,.010),(1,.010),(1,0)): q=hull[k]+out+r; vs.append(p0+a*(c[0]+u[0]*q)+b*(c[1]+u[1]*q)+d*(s*wide/2))
    f=[(4*k+z,4*k+(z+1)%4,4*((k+1)%n)+(z+1)%4,4*((k+1)%n)+z) for k in range(n) for z in range(4)]; iv=o.matrix_world.inverted(); s=mesh(name,[tuple(iv@v) for v in vs],f,m); s.parent=o.parent; s.matrix_world=o.matrix_world.copy(); G={g.index:g.name for g in o.vertex_groups}; B=M[body]
    wt=[]
    for k in range(n): j=body[int(np.linalg.norm(B-np.array(vs[4*k:4*k+4]).mean(0),axis=1).argmin())]; wt.append({G[g.group]:g.weight for g in o.data.vertices[j].groups if G[g.group] not in ('hair','long')})
    for k in range(n):                                                   # soft change from bone to bone along the band, else it gets a kink
        q={}
        for e in range(-6,7):
            for b_,w_ in wt[(k+e)%n].items(): q[b_]=q.get(b_,0)+w_*(7-abs(e))
        tot=sum(q.values()) or 1
        for b_,w_ in q.items(): (s.vertex_groups.get(b_) or s.vertex_groups.new(name=b_)).add([4*k,4*k+1,4*k+2,4*k+3],w_/tot,'REPLACE')
    md=s.modifiers.new('arm','ARMATURE'); md.object=arm; [setattr(q,'use_smooth',False) for q in s.data.polygons]; return s
def dress(h,seed=0,hairs=11000,kids=9):
    o=parts(h)[0]; arm=parts(h,'ARMATURE')[0]; bpy.context.view_layer.update(); W=o.matrix_world; M=np.array([W@v.co for v in o.data.vertices]); root=comps(o); size={r:int((root==r).sum()) for r in set(root)}; body=[i for i in range(len(M)) if size[root[i]]>500]; eye=[i for i in range(len(M)) if size[root[i]]==57]; horn=[i for i in range(len(M)) if size[root[i]] in (104,116)]; im=next(n.image for sl in o.material_slots for n in sl.material.node_tree.nodes if n.type=='TEX_IMAGE'); w_,h_=im.size; px=np.empty(w_*h_*4,np.float32); im.pixels.foreach_get(px); lum=px.reshape(h_,w_,4)[:,:,:3].mean(2); uv=o.data.uv_layers[0].data; hs_=set(horn); ear=set(); dark={}
    for f in o.data.polygons:
        if f.vertices[0] in hs_: u=np.mean([uv[l].uv[:] for l in f.loop_indices],0); dark[f.index]=lum[int(u[1]*h_)%h_,int(u[0]*w_)%w_]<.42
        if dark.get(f.index): ear|=set(f.vertices)
    ni=skin(o,M)
    m=o.material_slots[0].material; N,L=nodes(m); p=bsdf(m); tx=N.new('ShaderNodeTexImage'); tx.image=ni; hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value=(1.,.82,1.12,.92)[seed%4]; hs.inputs['Saturation'].default_value=(1.,1.1,.85,1.05)[seed%4]; L.new(tx.outputs[0],hs.inputs['Color']); L.new(hs.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.7
    me=mat('deereye',(.006,.0035,.002),.035); q=bsdf(me); q.inputs['Specular IOR Level'].default_value=.75; q.inputs['Coat Weight'].default_value=1.; q.inputs['Coat Roughness'].default_value=.02; mh=mat('horn',(.23,.150,.090),.55); N,L=nodes(mh); q=bsdf(mh); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=9; nz.inputs['Detail'].default_value=6; gc=N.new('ShaderNodeTexCoord'); L.new(gc.outputs['Generated'],nz.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[0].color=(.095,.058,.034,1); r.color_ramp.elements[1].position=.70; r.color_ramp.elements[1].color=(.42,.31,.20,1); L.new(nz.outputs[0],r.inputs[0]); L.new(r.outputs[0],q.inputs['Base Color']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.4; bp.inputs['Distance'].default_value=.01; L.new(nz.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],q.inputs['Normal'])
    o.data.materials.append(me); o.data.materials.append(mh); E_,H_=set(eye),set(horn)
    for f in o.data.polygons: v=f.vertices[0]; f.material_index=1 if v in E_ else 2 if v in H_ and not dark.get(f.index) else 0; f.use_smooth=True
    for r_ in {root[i] for i in eye}:                                     # smaller eyes that sit in the head
        I=[i for i in eye if root[i]==r_]; c=M[I].mean(0); sd=1 if c[1]>0 else -1
        for i in I: o.data.vertices[i].co=W.inverted()@V(c+(M[i]-c)*.98+np.array([-.002,sd*.001,-.003]))
    X,Y,Z=M.T; B=np.zeros(len(M),bool); B[body]=True; gi={g.index:g.name for g in o.vertex_groups}; nk=np.zeros(len(M)); ec=np.array([M[[i for i in eye if root[i]==r_]].mean(0) for r_ in {root[i] for i in eye}]); de=np.min([np.linalg.norm(M-c,axis=1) for c in ec],0)
    for i,v in enumerate(o.data.vertices): nk[i]=sum(g.weight for g in v.groups if 'neck0' in gi[g.group] and 'neck04' not in gi[g.group])
    head=ss(X,.58,.72)*ss(Z,1.35,1.5); nose=ss(X,1.03,1.08)*head; EA=np.array([i in ear for i in range(len(M))]); dens=np.maximum(B,EA)*ss(Z,.06,.11)*ss(de,.055,.085)*(1-.85*nose); ln=np.clip(.30-.20*head-.14*(1-ss(Z,.55,.8)),.07,1); ln[EA]=.10; ln=np.clip(ln+nk*(1-head)*(1-EA)*(.30+.62*(1-ss(Z,1.05,1.55))),.07,1); g1=o.vertex_groups.new(name='hair'); g2=o.vertex_groups.new(name='long')
    for i in range(len(M)): g1.add([i],float(dens[i]),'REPLACE'); g2.add([i],float(ln[i]),'REPLACE')
    sb=o.modifiers.new('sub','SUBSURF'); sb.levels=1; sb.render_levels=1; k=1.; md=o.modifiers.new('fur','PARTICLE_SYSTEM'); md.particle_system.seed=seed; st=md.particle_system.settings; st.type='HAIR'; st.count=hairs; st.use_modifier_stack=True; st.hair_length=.15*k*.42;                 # real metres. hair_length is 4 x the push along the normal, the push backwards uses the same measure
    st.use_modifier_stack=True; st.hair_step=3; st.render_step=3; st.display_step=2; st.child_type='INTERPOLATED'; st.rendered_child_count=kids; st.child_percent=1; st.root_radius=1.; st.tip_radius=.15; st.radius_scale=.0040/abs(W.to_scale().x); back=(W.to_3x3().normalized().transposed()@V((-.75,0,-.62))); st.object_align_factor=tuple(back*(.15*k/4)); st.brownian_factor=.05; st.roughness_1=.008*k; st.roughness_2=.014*k; st.clump_factor=.35; st.child_length=1.; st.material=1; st.effector_weights.gravity=0; md.particle_system.vertex_group_density='hair'; md.particle_system.vertex_group_length='long'
    red=mat('leather',(.30,.012,.010),.42); T=[strap('girth',o,arm,M,body,((.10,0,1.0),(1,0,.05)),40,.055,.022,red),strap('collar',o,arm,M,body,((.50,0,1.22),(.80,0,.60)),40,.065,.040,red,.80)]
    h['parts']=list(h['parts'])+[t.name for t in T]; return h
class Traces:
    """the straps between the animals and the sleigh, and the reins: thin leather lines between two points that hang a little"""
    def __init__(s,n,r=.011,sag=.10):
        m=mat('trace',(.16,.030,.018),.5); s.o=[]
        for i in range(n):
            v=[]; K=12
            for k in range(K+1): u=k/K; v+=[(u,r*math.cos(a),-4*sag*u*(1-u)+r*math.sin(a)) for a in (0,math.pi*.5,math.pi,math.pi*1.5)]
            s.o.append(mesh(f'trace{i}',v,[(4*k+z,4*k+(z+1)%4,4*k+4+(z+1)%4,4*k+4+z) for k in range(K) for z in range(4)],m))
    def set(s,i,a,b,on=True):
        a,b=V(a),V(b); d=b-a; x=d.normalized(); y=V((0,0,1)).cross(x).normalized(); z=x.cross(y); place(s.o[i],a,Matrix((x,y,z)).transposed(),V((d.length,1,1))); show(s.o[i],on)
