# kit.py : the film set for the 3D version. Blender as a Python module (bpy 5.3). 1 unit = 1 metre, the car drives towards +X, left is +Y
# Models are not stored here: see credits.json (all free, CC0 / CC BY / MIT). A = folder with glb/, ph/ (Poly Haven) and the Rocketbox people
import bpy,math,os,sys,glob,json,random
import numpy as np
from mathutils import Vector,Matrix,Quaternion,Euler,noise
from lids import lids
A=os.environ.get('ASSETS','/tmp/claude-0/s/249187554767/scratchpad/3d')+'/'; RB='/home/user/microsoft/microsoft-rocketbox/Assets/'
V=Vector; pi=math.pi; rad=math.radians
cl=lambda v,a=0.,b=1.:max(a,min(b,v)); lp=lambda a,b,k:a+(b-a)*k
def sm(k): k=cl(k); return k*k*(3-2*k)
e=lambda t,a,b:sm((t-a)/(b-a)); eo=lambda k:1-(1-cl(k))**3
def nz(t,s,f=1.): return noise.noise(V((t*f,s*7.31,s*1.7)))
def keys(t,*k):
    """keys(t,(t0,v0),(t1,v1),...) smooth between"""
    if t<=k[0][0]: return V(k[0][1]) if hasattr(k[0][1],'__len__') else k[0][1]
    for (a,u),(b,v) in zip(k,k[1:]):
        if t<=b: q=sm((t-a)/(b-a)); return V(u).lerp(V(v),q) if hasattr(u,'__len__') else lp(u,v,q)
    return V(k[-1][1]) if hasattr(k[-1][1],'__len__') else k[-1][1]
def rx(a): return Matrix.Rotation(a,3,'X')
def ry(a): return Matrix.Rotation(a,3,'Y')
def rz(a): return Matrix.Rotation(a,3,'Z')
S=None; KEYS=[]
def softclouds(im):
    """clouds that were burnt out in the sky photo: they get back light and shade inside and a soft edge. Only for what the camera and the mirrors see"""
    W,H=im.size; a=np.empty(W*H*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(H,W,4); u=a[H//2-8:,:,:3]
    def blur(x,r):
        k=np.exp(-.5*(np.arange(-3*r,3*r+1)/r)**2); k/=k.sum(); p=np.pad(x,((3*r,3*r),(3*r,3*r)),mode='edge'); p=sum(w*p[:,i:i+x.shape[1]] for i,w in enumerate(k)); return sum(w*p[i:i+x.shape[0]] for i,w in enumerate(k))
    L=np.maximum(u.max(2),1e-4); lo,hi=.70,1.35; L2=np.where(L<lo,L,lo+(hi-lo)*(1-np.exp(-(L-lo)/(hi-lo)/1.6))); d=np.log(L); L2=L2*np.exp(.45*np.clip(d-blur(d,7),-1,1)*np.clip((L-.6)/.6,0,1)); b=u/L[...,None]*L2[...,None]
    k=blur(np.clip((L-.75)/1.2,0,1),2)[...,None]; b=b*(1-k*.75)+L2[...,None]*np.array([1.,.63,.40])*k*.75; w=np.clip(blur(np.clip((L-.9)/.8,0,1),3)*1.2,0,1)[...,None]*.45; b=b*(1-w)+np.stack([blur(b[...,i],2) for i in range(3)],2)*w
    a[H//2-8:,:,:3]=b; q=bpy.data.images.new('softsky',W,H,float_buffer=True); q.colorspace_settings.name=im.colorspace_settings.name; q.pixels.foreach_set(a.ravel()); q.pack(); return q
def reset(hdri,strength=1.,rot=0.,sun=None,soft=False):
    """sun=(direction to the sun, strength, colour, size in degrees)"""
    global S; bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; KEYS.clear(); S.render.fps=30
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; N=nt.nodes; en=N.new('ShaderNodeTexEnvironment'); en.image=bpy.data.images.load(A+f'ph/{hdri}.hdr'); mp=N.new('ShaderNodeMapping'); tc=N.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value[2]=rot; nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],en.inputs[0]); nt.links.new(en.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=strength
    if soft: e2=N.new('ShaderNodeTexEnvironment'); e2.image=softclouds(en.image); nt.links.new(mp.outputs[0],e2.inputs[0]); lp_=N.new('ShaderNodeLightPath'); o_=N.new('ShaderNodeMath'); o_.operation='MAXIMUM'; nt.links.new(lp_.outputs['Is Camera Ray'],o_.inputs[0]); nt.links.new(lp_.outputs['Is Glossy Ray'],o_.inputs[1]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(o_.outputs[0],mx.inputs['Factor']); nt.links.new(en.outputs[0],mx.inputs[6]); nt.links.new(e2.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],N['Background'].inputs[0])
    if sun: l=bpy.data.lights.new('sun','SUN'); o=bpy.data.objects.new('sun',l); S.collection.objects.link(o); o.rotation_euler=V(sun[0]).to_track_quat('Z','Y').to_euler(); l.energy=sun[1]; l.color=sun[2]; l.angle=rad(sun[3] if len(sun)>3 else 1.)
    return S
def link(o): S.collection.objects.link(o); return o
def empty(n='e'): return link(bpy.data.objects.new(n,None))
def mat(name,col=(.8,.8,.8),rough=.5,metal=0.,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    for q,v in k.items(): p.inputs[q.replace('_',' ')].default_value=v
    return m
def bsdf(m): return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def mesh(name,v,f,m=None,uv=None,smooth=False):
    d=bpy.data.meshes.new(name); d.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(map(int,q)) for q in f]); d.update(); o=link(bpy.data.objects.new(name,d))
    if m: d.materials.append(m)
    if smooth: d.shade_smooth()
    return o
def pbr(name,folder,scale,relief=1.,**k):
    """a Poly Haven surface laid over the world, one tile every `scale` metres"""
    m=mat(name,**k); return (m,)+laid(m,bsdf(m),folder,scale,relief)
def laid(m,p,folder,scale,relief=1.):
    nt=m.node_tree; N=nt.nodes; g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeVectorMath'); s.operation='SCALE'; s.inputs['Scale'].default_value=1/scale; nt.links.new(g.outputs['Position'],s.inputs[0]); r={}
    for f,cs in (('Diffuse','sRGB'),('Rough','Non-Color'),('nor_gl','Non-Color')):
        if os.path.exists(A+f'ph/{folder}/{f}.jpg'): i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(A+f'ph/{folder}/{f}.jpg',check_existing=True); i.image.colorspace_settings.name=cs; nt.links.new(s.outputs[0],i.inputs[0]); r[f]=i.outputs[0]
    nt.links.new(r['Diffuse'],p.inputs['Base Color']); nt.links.new(r['Rough'],p.inputs['Roughness'])
    q=N.new('ShaderNodeNormalMap'); nt.links.new(r['nor_gl'],q.inputs['Color']); q.space='WORLD'             # the ground has no UV map: in tangent space every little square got its own direction and the snow looked like a chessboard
    sb=N.new('ShaderNodeVectorMath'); sb.operation='SUBTRACT'; nt.links.new(q.outputs[0],sb.inputs[0]); sb.inputs[1].default_value=(0,0,1); ad=N.new('ShaderNodeVectorMath'); ad.operation='MULTIPLY_ADD'; nt.links.new(sb.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=(relief,relief,.0); nt.links.new(g.outputs['Normal'],ad.inputs[2]); nz_=N.new('ShaderNodeVectorMath'); nz_.operation='NORMALIZE'; nt.links.new(ad.outputs[0],nz_.inputs[0]); nt.links.new(nz_.outputs[0],p.inputs['Normal']); return r,g
def nodes(m): return m.node_tree.nodes,m.node_tree.links
# ---- models
def drop_anim(o): o.animation_data_clear()
def lit(m,rough=.6):
    """some models come with a surface that shines by itself and takes no light or shadow (they look like cardboard cut-outs): gives them a real one with the same picture"""
    if not m or not m.use_nodes: return
    N,L=nodes(m)
    if any(n.type=='BSDF_PRINCIPLED' for n in N) or not any(n.type=='EMISSION' for n in N): return
    e=next(n for n in N if n.type=='EMISSION'); k=e.inputs['Color']; ou=next(n for n in N if n.type=='OUTPUT_MATERIAL'); p=N.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value=rough
    if k.is_linked: L.new(k.links[0].from_socket,p.inputs['Base Color'])
    else: p.inputs['Base Color'].default_value=k.default_value
    L.new(p.outputs[0],ou.inputs['Surface'])
def load(uid,size=None,scale=None,turn=0.,ground=True,kill=(),keep=None,name=None,frame=None):
    """a model from the catalogue: its longest side becomes `size` metres; turned so that its front looks towards +X. Returns the handle that moves it"""
    b=set(bpy.data.objects); acts=set(bpy.data.actions); bpy.ops.import_scene.gltf(filepath=A+f'glb/{uid}.glb'); new=[o for o in bpy.data.objects if o not in b]
    for o in [o for o in new if o.type=='MESH' and ('Icosphere' in o.name or any(k in o.name or any(k in (s.material.name if s.material else '') for s in o.material_slots) for k in kill))]: new.remove(o); bpy.data.objects.remove(o)
    for m in {q.material for o in new if o.type=='MESH' for q in o.material_slots}: lit(m)
    if frame is not None: S.frame_set(frame)
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); P=[]
    for o in new:
        if o.type=='MESH': q=o.evaluated_get(dg); d=q.to_mesh(); n=len(d.vertices); a=np.empty(n*3,np.float32); d.vertices.foreach_get('co',a); w=np.array(o.matrix_world); P.append((a.reshape(-1,3)@w[:3,:3].T+w[:3,3])[::max(1,n//3000)]); q.to_mesh_clear()
    P=np.concatenate(P); lo,hi=np.percentile(P,.05,axis=0),np.percentile(P,99.95,axis=0); k=scale or size/float((hi-lo).max()); c=(lo+hi)/2
    h=empty(name or uid); inner=empty(uid+'_in'); inner.parent=h; inner.matrix_local=(Matrix.Rotation(turn,4,'Z')@Matrix.Scale(k,4)@Matrix.Translation((-c[0],-c[1],-lo[2] if ground else -c[2])))
    for o in new:
        if o.parent is None: o.parent=inner
    h['size']=[float(x*k) for x in (hi-lo)]; h['parts']=[o.name for o in new]; h['acts']=[a.name for a in bpy.data.actions if a not in acts]; return h
def parts(h,t='MESH'): return [bpy.data.objects[n] for n in h['parts'] if n in bpy.data.objects and bpy.data.objects[n].type==t]
def play(h,act=None,start=0,speed=1.,offset=0.,pong=None):
    """runs the movement that came with the model, looped, from film frame `start`. pong: for movements whose end does not fit their beginning (the arm of the octopus jumped 50 m): every second time backwards; 0/1 = the even or the odd ones run forwards"""
    arm=parts(h,'ARMATURE'); a=bpy.data.actions[act] if act else bpy.data.actions[h['acts'][0]]; f0,f1=a.frame_range
    for o in arm+[q for q in parts(h,'EMPTY')]:
        ad=o.animation_data
        if not ad: continue
        ad.action=None
        for tr in list(ad.nla_tracks): ad.nla_tracks.remove(tr)
    if pong is not None:
        d=(f1-f0)/speed
        for o in arm:
            o.animation_data_create(); tr=o.animation_data.nla_tracks.new(); x=start-60-offset; k=0
            while x<9000: s_=tr.strips.new('s%d'%k,int(math.ceil(x)),a); s_.scale=1/speed; s_.frame_start=x; s_.frame_end=x+d; s_.use_reverse=k%2!=pong; s_.extrapolation='HOLD'; x+=d; k+=1
        return
    for o in arm: o.animation_data_create(); tr=o.animation_data.nla_tracks.new(); st=tr.strips.new('s',int(start-60),a); st.scale=1/speed; st.repeat=400; st.frame_start=start-60-offset; st.extrapolation='HOLD'
def copy(h,name):
    n=empty(name); m={}; 
    def rec(o,p):
        q=o.copy(); link(q); q.parent=p; q.matrix_parent_inverse=o.matrix_parent_inverse.copy(); q.matrix_basis=o.matrix_basis.copy()
        for c in o.children: rec(c,q)
    for c in h.children: rec(c,n)
    return n
# ---- moving things: place(o, position, rotation 3x3, scale) and remember it on this film frame
F=[0]
def place(o,p,R=None,s=None):
    o.location=p; o.keyframe_insert('location',frame=F[0])
    if R is not None:
        q=(R.to_3x3() if isinstance(R,Matrix) else R).to_quaternion() if not isinstance(R,Quaternion) else R; o.rotation_mode='QUATERNION'
        if o.get('q'):
            l=Quaternion(o['q'])
            if l.dot(q)<0: q=-q
        o['q']=list(q); o.rotation_quaternion=q; o.keyframe_insert('rotation_quaternion',frame=F[0])
    if s is not None: o.scale=(s,s,s) if isinstance(s,(int,float)) else s; o.keyframe_insert('scale',frame=F[0])
def show(o,on):
    for q in [o]+list(o.children_recursive): q.hide_render=not on; q.keyframe_insert('hide_render',frame=F[0])
# ---- the car
def plate_img():
    p=A+'lib/plate.png'
    if not os.path.exists(p):
        from PIL import Image,ImageDraw,ImageFont; im=Image.new('RGB',(1040,220),(236,236,230)); d=ImageDraw.Draw(im); d.rounded_rectangle((6,6,1034,214),22,outline=(15,15,18),width=8); f=ImageFont.truetype(next(q for q in ('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(q)),168); d.text((520,108),'PS 91:11',font=f,fill=(12,12,16),anchor='mm'); im.save(p)
    return p
EYES={}; EYET={}                                                            # where the eyes of the people are right now (the camera focuses on them)
CARNOW=[None]; INSIDE=[False]                                       # the car, and: is the camera in it? Splinters and smoke must never be inside the car
def incar(p,x=2.35,y=.98,z=1.5):
    c=CARNOW[0]
    if c is None: return False
    q=c.M.inverted()@V(p); return abs(q.x)<x and abs(q.y)<y and -.1<q.z<z
def tidy(car):
    """the handles and the lamp at the ceiling of the model are torn: they looked like broken plastic beside his hat"""
    import bmesh
    for k,z0 in (('B_lining',1.355),('B_white',1.43)):
        o=car.o[k]; b=bmesh.new(); b.from_mesh(o.data); seen=set(); dead=[]
        for v0 in b.verts:
            if v0 in seen: continue
            st=[v0]; seen.add(v0); I=[]
            while st:
                q=st.pop(); I.append(q)
                for e_ in q.link_edges:
                    w=e_.other_vert(q)
                    if w not in seen: seen.add(w); st.append(w)
            if len(I)<140 and min(v.co.z for v in I)>z0: dead+=I
        print('ceiling',k,len(dead)); bmesh.ops.delete(b,geom=dead,context='VERTS'); b.to_mesh(o.data); b.free()
def cutmirror(car):
    """the rear-view mirror becomes a thing of its own (car.mir), so that it can be taken away in shots from outside: from there it covers his face and the red hat"""
    import bmesh
    from collections import defaultdict
    car.mir=[]
    for k in ('B_white','B_glass','B_dark','B_black'):
        o=car.o.get(k)
        if not o: continue
        b=bmesh.new(); b.from_mesh(o.data); b.verts.ensure_lookup_table(); loc=defaultdict(list); [loc[tuple(round(c,4) for c in v.co)].append(v.index) for v in b.verts]; seen=set(); cut=set()
        for v in b.verts:
            if v.index in seen: continue
            st=[v.index]; seen.add(v.index); g=[]
            while st:
                i=st.pop(); g.append(i); w=b.verts[i]
                for j in [e.other_vert(w).index for e in w.link_edges]+loc[tuple(round(c,4) for c in w.co)]:
                    if j not in seen: seen.add(j); st.append(j)
            c=np.array([b.verts[i].co for i in g]); lo,hi=c.min(0),c.max(0)
            if lo[0]>.40 and hi[0]<.55 and lo[1]>-.16 and hi[1]<.15 and lo[2]>1.24: cut|=set(g)
        b.free()
        if not cut: continue
        q=link(bpy.data.objects.new('mirror',o.data.copy())); q.parent=o.parent; q.matrix_local=o.matrix_local.copy(); car.mir.append(q)
        for x,keep in ((o,False),(q,True)): b=bmesh.new(); b.from_mesh(x.data); b.verts.ensure_lookup_table(); bmesh.ops.delete(b,geom=[v for v in b.verts if (v.index in cut)!=keep],context='VERTS'); b.to_mesh(x.data); b.free()
HALOFIX=[None]                                                    # cast.py puts halofix here: it runs in every pose, as soon as the camera is known
def mirror(k,p):
    """k: the words of a shot, p: camera. From farther outside the mirror (and the little cross on it) is gone, decided once for the whole shot"""
    if HALOFIX[0]: HALOFIX[0](k,p)
    c=CARNOW[0]
    if not c or not getattr(c,'mir',None): return
    if '_mir' not in k: k['_mir']=k['mir'] if 'mir' in k else bool(k.get('inside')) or (V(p)-c.at((.5,0,1.3))).length<2.3
    for o in c.mir+[c.cross]: show(o,k['_mir'])
def seat(k):
    """from outside the edge of the roof hides the red of his hat: there he sits 5 cm lower. In the car he sits as always"""
    c=CARNOW[0]
    if not c: return
    d=k.get('seat',0. if k.get('inside') else -.05); c.HIP=V(Car.HIP)+V((0,0,d)); place(c.chair,V((-.04,.362,.22+d)))
def bodytree(car):
    """the outside of the car as one shape (car space), to put plates and mirrors exactly on it"""
    from mathutils.bvhtree import BVHTree
    Q=[]; F_=[]
    for k,o in car.o.items():
        if k.startswith('B_') and k!='B_seat': L=o.matrix_local; b=len(Q); Q+=[L@v.co for v in o.data.vertices]; F_+=[[b+i for i in p.vertices] for p in o.data.polygons]
    return BVHTree.FromPolygons(Q,F_)
def sidemirrors(car,B):
    """the two outside mirrors on the front doors (the model had none): a rounded housing in the colour of the car, a black foot and a real mirror glass"""
    pm=car.o['B_paint'].data.materials[0]; bk=mat('mirrorfoot',(.012,.012,.013),.42); gl=mat('mirrorglass',(.86,.89,.91),.015,1.)
    A_,Bz,n=.112,.074,64; X0,Y0,Z0=.655,.985,1.052
    for q in (1,-1):
        def ring(x,k):
            r=[]
            for i in range(n):
                a=2*pi*i/n; c,s_=math.cos(a),math.sin(a); y=math.copysign(abs(c)**(2/2.9),c); z=math.copysign(abs(s_)**(2/2.9),s_); h=Bz*(1-.17*y)*(1. if z>0 else .90); r.append((X0+x+.020*y*-1*(1 if x>-.02 else 1),q*(Y0+A_*y*k),Z0+h*z*k+.008*y))
            return r
        prof=[(.078*math.cos(b),max(.02,math.sin(b)**.62)) for b in [pi/2*j/14 for j in range(1,15)]]; prof=[(x,k) for x,k in prof]+[(-.018,1.),(-.036,.990),(-.043,.972),(-.045,.950)]; v=[]; f=[]
        for x,k in prof: v+=ring(x,k)
        N_=len(prof); f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(N_-1) for i in range(n)]; v.append((X0+.0785,q*Y0,Z0)); f+=[(N_*n,(i+1)%n,i) for i in range(n)]
        if q<0: f=[t[::-1] for t in f]
        o=mesh('sidemirror',v,f,pm,smooth=True); o.parent=car.body
        v=ring(-.045,.950)+ring(-.036,.925)+ring(-.036,.90); f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(2) for i in range(n)]; o=mesh('sidemirror',v,f,bk,smooth=True); o.parent=car.body          # black frame
        o=mesh('sidemirror',ring(-.037,.902),[tuple(range(n))],gl); o.parent=car.body
        h=B.ray_cast(V((X0,q*1.4,.925)),V((0,-q,0))); y0=abs(h[0].y) if h[0] else .815; v=[]; m=28; J=12
        for j in range(J+1):
            u=j/J; c=V((X0+.020*u,lp(y0-.012,Y0-.030,sm(u)*.55+.45*u),lp(.930,Z0-Bz*.86,u**1.5))); w=lp(.052,.033,u)+.006*(1-u)**3; h_=lp(.024,.017,u)+.008*(1-u)**3
            for i in range(m): a=2*pi*i/m; ca,sa=math.cos(a),math.sin(a); v.append((c.x+w*math.copysign(abs(ca)**.75,ca),q*c.y,c.z+h_*math.copysign(abs(sa)**.75,sa)) if u<.5 else (c.x+w*math.copysign(abs(ca)**.75,ca),q*(c.y-h_*(u-.5)*1.4*math.copysign(abs(sa)**.75,sa)),c.z+h_*math.copysign(abs(sa)**.75,sa)))
        o=mesh('sidemirror',v,[(j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i) for j in range(J) for i in range(m)],bk,smooth=True); o.parent=car.body
def turnhub(s):
    """the middle of the steering wheel (airbag cover and its arms) was a piece of the car body: the wheel turned around it and a black slit opened behind the arms. Now it turns with the wheel"""
    import bmesh
    o=s.o['B_trim']; n=o.copy(); n.data=o.data.copy(); link(n); B=bmesh.new(); B.from_mesh(o.data); B.verts.ensure_lookup_table(); seen=set(); hub=set()
    twin={}; [twin.setdefault(tuple(round(q,4) for q in v.co),[]).append(v) for v in B.verts]
    for v0 in B.verts:
        if v0.index in seen: continue
        seen.add(v0.index); stack=[v0]; isle=[]
        while stack:
            v=stack.pop(); isle.append(v)
            for w in [e.other_vert(v) for e in v.link_edges]+twin[tuple(round(q,4) for q in v.co)]:
                if w.index not in seen: seen.add(w.index); stack.append(w)
        ok=True
        for v in isle:
            p=v.co-s.SW; a=p.dot(s.SN)
            if not -.10<a<.03 or (p-s.SN*a).length>.19: ok=False; break
        if ok: hub|={v.index for v in isle}
    B.free()
    for ob,keep in ((o,False),(n,True)):
        b=bmesh.new(); b.from_mesh(ob.data); b.verts.ensure_lookup_table(); bmesh.ops.delete(b,geom=[v for v in b.verts if (v.index in hub)!=keep],context='VERTS')
        if keep: bmesh.ops.translate(b,verts=b.verts,vec=-s.SW)
        b.to_mesh(ob.data); b.free(); ob.data.update()
    n.name='prius_S_pr_trim'; n.parent=s.t; s.o['S_trim']=n; return len(hub)
GLASS=[None]          # colour of the film on the windows. The model's own (.8,.9,.88) is a milky veil: at night it lay over his face like fog
class Car:
    """the white Prius. SW = middle of the steering wheel, HIP = where the driver's pelvis is"""
    AX=((1.335,.75,.323),(1.335,-.746,.323),(-1.394,.736,.325),(-1.394,-.731,.325)); R=.323; SW=V((.416,.36,.95)); SR=.170; SN=V((-.906,0,.423)); HIP=V((-.03,.362,.485))
    def __init__(s):
        CARNOW[0]=s; s.M=Matrix(); s.MR=Matrix().to_3x3(); s.root=empty('car'); s.body=empty('carbody'); s.body.parent=s.root; s.w=[]; s.t=empty('steer'); s.t.parent=s.body; s.t.location=s.SW
        for a in s.AX: w=empty('wheel'); w.parent=s.root; w.location=a; s.w.append(w)
        with bpy.data.libraries.load(A+'lib/prius.blend',link=False) as (a,b): b.objects=[n for n in a.objects if n.startswith('prius_')]
        s.o={}
        for o in b.objects: link(o); k=o.name.split('.')[0].split('_'); o.parent=s.body if k[1]=='B' else s.t if k[1]=='S' else s.w[int(k[1])]; s.o[k[1]+'_'+k[-1]]=o
        if GLASS[0]: bsdf(s.o['B_glass'].data.materials[0]).inputs['Base Color'].default_value=(*GLASS[0],1)
        turnhub(s)
        with bpy.data.libraries.load(A+'lib/seat.blend',link=False) as (a,b): b.objects=[n for n in a.objects if n=='seat']
        for i,y in enumerate((.362,-.362)): q=b.objects[0] if i==0 else b.objects[0].copy(); s.chair=q if i==0 else s.chair; link(q); q.parent=s.body; q.location=(-.04 if i==0 else -.10,y,.22)
        m=mat('plate',(1,1,1),.35); N,L=nodes(m); im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(plate_img()); L.new(im.outputs[0],bsdf(m).inputs['Base Color'])
        B=bodytree(s)
        for z,d in ((.47,1),(.790,-1)):                                      # flat on the bumper and on the tailgate (it had floated 7 cm behind the car)
            top,bot=[max((h[0].x*d for h in (B.ray_cast(V((3.*d,y,z+q)),V((-d,0,0))) for y in (-.25,-.125,0,.125,.25)) if h[0]),default=2.2) for q in (.05,-.05)]; a=(top-bot)/.10; x=lambda q:d*(max((top+bot)/2+a*q,top,bot) if d>0 else (top+bot)/2+a*q)+d*.007
            P=[(x(-.055),-.26*d,z-.055),(x(-.055),.26*d,z-.055),(x(.055),.26*d,z+.055),(x(.055),-.26*d,z+.055)]; P+=[(p[0]-d*.010,p[1],p[2]) for p in P]; o=mesh('plate',P,[(0,1,2,3),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m); u=o.data.uv_layers.new(); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))+((.5,.1),)*16)]; o.parent=s.body
        sidemirrors(s,B)
        tidy(s); cutmirror(s); s.cross=empty('cross'); s.cross.parent=s.body; gm=mat('gold',(.95,.60,.18),.22,1)
        for d,l in (((.0065,.0085,.074),(0,0,-.115)),((.0065,.044,.0085),(0,0,-.099))):
            bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=d; o.location=l; o.parent=s.cross; o.data.materials.append(gm)
        bpy.ops.mesh.primitive_torus_add(major_radius=.0042,minor_radius=.0011,major_segments=20,minor_segments=8,location=(0,0,-.0745),rotation=(pi/2,0,0)); o=bpy.context.object; o.parent=s.cross; o.data.materials.append(gm)
        bpy.ops.mesh.primitive_cylinder_add(radius=.0011,depth=.0895); o=bpy.context.object; o.location=(0,0,-.0258); o.parent=s.cross; o.data.materials.append(mat('cord',(.05,.04,.03),.8))
        # the steering wheel is a separate piece so that he can turn it
        # film lights inside the car: a soft one up at the mirror (not on the dashboard: there it burnt out his hand on the wheel), one from the passenger side
        s.L=[]
        for q,to,z,w,c in (((.66,.02,1.33),(-.15,.36,1.08),.34,8,(1,.93,.84)),((.25,-.62,1.25),(-.1,.36,1.05),.30,7,(.82,.90,1)),((-.9,0,1.36),(.3,.1,.8),.5,6,(1,.95,.9))):
            l=bpy.data.lights.new('in','AREA'); l.size=z; l.energy=w; l.color=c; o=link(bpy.data.objects.new('in',l)); o.parent=s.body; o.location=q; o.rotation_euler=(V(to)-V(q)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; o.visible_glossy=False; s.L.append(l)
        s.dir=0.
    def set(s,t,p,yaw=0.,pitch=0.,roll=0.,dist=None,steer=0.,bounce=1.,swing=0.,hand=None,lean=0.):
        """p: on the ground under the middle of the car. dist: how far the wheels have rolled. lean: only the body leans, the wheels stay on the road"""
        snowfall(t); b=bounce; R=rz(yaw)@ry(pitch)@rx(roll); place(s.root,p,R); BR=ry(b*.008*nz(t,3,5))@rx(lean+b*.010*nz(t,4,4.3)); bp=V((0,0,b*(.009*nz(t,1,7)+.005*nz(t,2,19)))); place(s.body,bp,BR); a=(p[0] if dist is None else dist)/s.R
        for i,w in enumerate(s.w): place(w,s.AX[i],rz(steer if i<2 else 0)@ry(a%(2*pi*1000)))
        place(s.t,s.SW,Matrix.Rotation(hand if hand is not None else steer*1.6,3,s.SN)); s.turned=hand if hand is not None else steer*1.6
        place(s.cross,(.515,getattr(s,'cy',0.),1.268),ry(.30*math.sin(t*6.1)+swing)@rx(.22*math.sin(t*4.7))); s.M=Matrix.LocRotScale(V(p),R.to_quaternion(),None)@Matrix.LocRotScale(bp,BR.to_quaternion(),None); s.MR=R@BR; CARNOW[0]=s
    def at(s,p): return s.M@V(p)
    def headlights(s,energy=260.,glow=26.):
        """low beam: a glowing lamp behind each front glass and a wide light on the road"""
        m=mat('headlamp',(1,1,1),.3,Emission_Color=(1,.90,.74,1),Emission_Strength=glow)
        for q in (1,-1):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.044,segments=20,ring_count=12); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(m); o.parent=s.body; o.location=(1.905,.640*q,.690); o.scale=(.55,1.,.86); o.visible_shadow=False
            l=bpy.data.lights.new('beam','SPOT'); l.energy=energy; l.color=(1,.90,.74); l.spot_size=rad(74); l.spot_blend=.85; l.shadow_soft_size=.06; o=link(bpy.data.objects.new('beam',l)); o.parent=s.body; o.location=(2.26,.62*q,.66); o.rotation_euler=(V((1,.03*q,-.105))).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
# ---- people. Person space: they look towards +X, left is +Y, feet at z=0
def inside_mouth(N,Lk,p,src):
    """teeth, gums and tongue lie in one corner of the face picture and are nearly black: lift only them. Returns the strength socket"""
    u=N.new('ShaderNodeUVMap'); x=N.new('ShaderNodeSeparateXYZ'); Lk.new(u.outputs[0],x.inputs[0]); m=[]
    for o,v in ((0,.200),(1,.400)): q=N.new('ShaderNodeMath'); q.operation='LESS_THAN'; Lk.new(x.outputs[o],q.inputs[0]); q.inputs[1].default_value=v; m.append(q)
    a=N.new('ShaderNodeMath'); a.operation='MULTIPLY'; Lk.new(m[0].outputs[0],a.inputs[0]); Lk.new(m[1].outputs[0],a.inputs[1]); g=N.new('ShaderNodeMix'); g.data_type='RGBA'; g.blend_type='MULTIPLY'; Lk.new(a.outputs[0],g.inputs['Factor']); Lk.new(src,g.inputs[6]); g.inputs[7].default_value=(*CHEEK,1); Lk.new(g.outputs[2],p.inputs['Base Color']); e=N.new('ShaderNodeMath'); e.operation='MULTIPLY'; Lk.new(a.outputs[0],e.inputs[0]); e.inputs[1].default_value=MOUTH[0]*.45; Lk.new(e.outputs[0],p.inputs['Emission Strength']); Lk.new(g.outputs[2],p.inputs['Emission Color']); return e.inputs[1]
CHEEK=tuple(map(float,os.environ.get('CHEEK','5.2,3.6,3.5').split(',')))      # the inner cheeks are painted nearly black in the model's picture: next to the teeth that was a black hole
MOUTH=[.30]                                                        # how light it is inside a mouth; the night scenes set it lower
SKIN=float(os.environ.get('SKIN','1'))
def skin(N,Lk,p,col):
    """real skin is never one smooth colour: pores, red and pale patches, uneven shine (without this the face looks like plastic in full HD). Gives the new colour"""
    uv=N.new('ShaderNodeTexCoord'); g=SKIN
    def tex(scale,detail=2.,rough=.6): t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=detail; t.inputs['Roughness'].default_value=rough; Lk.new(uv.outputs['UV'],t.inputs['Vector']); return t.outputs[0]
    def rng(x,a,b,lo=.3,hi=.7): m=N.new('ShaderNodeMapRange'); Lk.new(x,m.inputs[0]); m.inputs[1].default_value=lo; m.inputs[2].default_value=hi; m.inputs[3].default_value=a; m.inputs[4].default_value=b; return m.outputs[0]
    vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=300; Lk.new(uv.outputs['UV'],vo.inputs['Vector']); pore=rng(vo.outputs['Distance'],1-.22*g,1.03,.0,.42); fine=tex(430,2.); patch=tex(26,3.); big=tex(9,2.)
    def mul(c,rgb):
        cb=N.new('ShaderNodeCombineColor'); [Lk.new(x,cb.inputs[i]) for i,x in enumerate(rgb)]; m=N.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs['Factor'].default_value=1; Lk.new(c,m.inputs[6]); Lk.new(cb.outputs[0],m.inputs[7]); return m.outputs[2]
    f=rng(fine,1-.13*g,1+.13*g); col=mul(col,(f,f,f)); col=mul(col,(rng(patch,1-.02*g,1+.05*g),rng(patch,1+.05*g,1-.09*g),rng(patch,1+.05*g,1-.10*g))); b=rng(big,1-.06*g,1+.06*g); col=mul(col,(b,b,b)); col=mul(col,(pore,pore,pore))
    ro=rng(fine,.40,.62); Lk.new(ro,p.inputs['Roughness']); h=N.new('ShaderNodeMath'); h.operation='MULTIPLY_ADD'; Lk.new(fine,h.inputs[0]); h.inputs[1].default_value=.6; Lk.new(pore,h.inputs[2]); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.55*g; bu.inputs['Distance'].default_value=.0009; Lk.new(h.outputs[0],bu.inputs['Height'])
    l=p.inputs['Normal'].links
    if l: Lk.new(l[0].from_socket,bu.inputs['Normal'])
    Lk.new(bu.outputs[0],p.inputs['Normal']); return col
def hairtone(m,p,k=1.7,lo=(.026,.017,.011)):
    """the hair strips get the same brown as the painted scalp below them: their dark edges looked like black cracks when light came from above"""
    N,L=nodes(m); b=p.inputs['Base Color']; q=b.links[0].from_socket; v=N.new('ShaderNodeVectorMath'); v.operation='SCALE'; v.inputs['Scale'].default_value=k; L.new(q,v.inputs[0]); w=N.new('ShaderNodeVectorMath'); w.operation='MAXIMUM'; w.inputs[1].default_value=lo; L.new(v.outputs[0],w.inputs[0]); L.new(w.outputs[0],b)
def cuffs(s,img,S=.034,K=.24):
    """the sleeves were so wide and long that praying hands both came out of one cuff: every cuff goes S metres back up the arm and gets narrower. The hand and its wrist grow longer inside it"""
    o=s.ms[0]; me=o.data; ks=me.shape_keys.key_blocks if me.shape_keys else None; n=len(me.vertices); co=np.empty(n*3,np.float32); (ks[0].data if ks else me.vertices).foreach_get('co',co); co=co.reshape(-1,3); A=np.array(s.A@s.arm.matrix_world.inverted()@o.matrix_world); P=co@A[:3,:3].T+A[:3,3]
    w_,h_=img.size; px=np.empty(w_*h_*4,np.float32); img.pixels.foreach_get(px); px=px.reshape(h_,w_,4); uv=me.uv_layers[0].data; col=np.zeros((n,3)); cn=np.zeros(n)
    for p in me.polygons:
        if p.material_index or abs(P[p.vertices[0]][1])<.30: continue
        c=np.mean([uv[l].uv for l in p.loop_indices],0)
        for l in p.loop_indices: u=np.array(uv[l].uv)*.8+c*.2; i=me.loops[l].vertex_index; col[i]+=px[int(u[1]%1*h_)%h_,int(u[0]%1*w_)%w_,:3]; cn[i]+=1
    col/=np.maximum(cn,1)[:,None]; skin_=col[:,0]-col[:,2]>.12; d=np.zeros_like(P)
    for q in 'LR':
        E_,W=np.array(s.h0[f'Bip01 {q} Forearm']),np.array(s.h0[f'Bip01 {q} Hand']); L_=np.linalg.norm(W-E_); ax=(W-E_)/L_; u=(P-W)@ax; Q=P-W-u[:,None]*ax; r=np.linalg.norm(Q,axis=1); ok=(u>-.17)&(u<.052)&(r<.09)&(cn>0)&(P[:,1]*W[1]>0)
        st=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1)); g=st((u+.17)/.13)*(1-st((u-.010)/.042)); r1=np.where(skin_,r,np.maximum(np.minimum(r,.036),r*(1-K*st((u+.17)/.15)))); d[ok]=(-S*g[:,None]*ax+Q*((r1/np.maximum(r,1e-6))-1)[:,None])[ok]
    dl=(d@np.linalg.inv(A[:3,:3]).T).astype(np.float32); print('cuffs',o.name,int((np.abs(d).sum(1)>1e-5).sum()),'points')
    for k in (ks if ks else [None]): t=k.data if k else me.vertices; c=np.empty(n*3,np.float32); t.foreach_get('co',c); t.foreach_set('co',(c.reshape(-1,3)+dl).ravel())
    if ks: me.vertices.foreach_set('co',(co+dl).ravel())
    me.update()
class Man:
    def __init__(s,path,name='man',suit=None):
        b=set(bpy.data.objects); n=path.split('/')[-1]; bpy.ops.import_scene.fbx(filepath=f'{RB}Avatars/{path}/Export/{n}_facial.fbx'); new=[o for o in bpy.data.objects if o not in b]; T=glob.glob(f'{RB}Avatars/{path}/Textures/*.tga'); s.arm=next(o for o in new if o.type=='ARMATURE'); s.ms=[o for o in new if o.type=='MESH']; s.mats={}
        for o in new: drop_anim(o)
        for o in s.ms:
            if o.data.shape_keys: o.data.shape_keys.animation_data_clear()
            for sl in o.material_slots:
                m=sl.material; k='head' if 'head' in m.name.lower() else 'opacity' if 'opac' in m.name.lower() else 'body'; f=lambda q:next((t for t in T if t.endswith(f'{k}_{q}.tga')),None); m.use_nodes=True; N,Lk=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); p=N.new('ShaderNodeBsdfPrincipled'); Lk.new(p.outputs[0],ou.inputs[0]); c=N.new('ShaderNodeTexImage'); c.image=bpy.data.images.load(lids(f('color')) if k=='head' else f('color'),check_existing=True); Lk.new(c.outputs[0],p.inputs['Base Color'])
                if k=='opacity': Lk.new(c.outputs[1],p.inputs['Alpha'])
                if f('normal'): i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f('normal'),check_existing=True); i.image.colorspace_settings.name='Non-Color'; q=N.new('ShaderNodeNormalMap'); Lk.new(i.outputs[0],q.inputs['Color']); Lk.new(q.outputs[0],p.inputs['Normal'])
                p.inputs['Roughness'].default_value=.5 if k=='head' else .8; p.inputs['Specular IOR Level'].default_value=.4 if k=='head' else .25
                if k=='head': hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.80; Lk.new(c.outputs[0],hs.inputs['Color']); Lk.new(hs.outputs[0],p.inputs['Base Color']); p.inputs['Subsurface Weight'].default_value=.12; p.inputs['Subsurface Radius'].default_value=(1,.3,.15); p.inputs['Subsurface Scale'].default_value=.006
                if k=='head': s.mouth_=inside_mouth(N,Lk,p,skin(N,Lk,p,hs.outputs[0]))
                s.mats[k]=(m,c,p)
        s.root=empty(name); s.arm.parent=s.root; s.arm.location=(0,0,0); s.arm.matrix_local=Matrix.Rotation(pi/2,4,'Z')@s.arm.matrix_local; bpy.context.view_layer.update(); A0=s.arm.matrix_local.copy(); s.A=A0; s.Ar=A0.to_quaternion().to_matrix(); s.k=A0.to_scale()[0]
        B=s.arm.data.bones; s.B=[x.name for x in B]; s.par={x.name:(x.parent.name if x.parent else None) for x in B}; s.h0={x.name:A0@x.head_local for x in B}; s.r0={x.name:s.Ar@x.matrix_local.to_3x3() for x in B}; s.Lr={x.name:((x.parent.matrix_local.inverted()@x.matrix_local) if x.parent else x.matrix_local).copy() for x in B}
        for pb in s.arm.pose.bones: pb.rotation_mode='QUATERNION'
        import lash,mouth; s.mouthok=[mouth.mouth(o) for o in s.ms if o.data.shape_keys and any('link' in k.name for k in o.data.shape_keys.key_blocks)]; s.lash=[lash.lashes(o) for o in s.ms if o.data.shape_keys and any('link' in k.name for k in o.data.shape_keys.key_blocks)]        # real eyelashes, before anything else holds on to the mesh
        if 'body' in s.mats and any(k in path for k in ('Male_Adult_13','Business_Male_03')): cuffs(s,s.mats['body'][1].image)
        if 'Business_Male_03' in path and 'opacity' in s.mats: hairtone(s.mats['opacity'][0],s.mats['opacity'][2])
        import fine; s.fine=[fine.fine(o) for o in s.ms] if os.environ.get('FINE','1')=='1' else None                                      # round lips, chin and fingers
        s.keys=s.ms[0].data.shape_keys.key_blocks; s.used=set(); s.att=[]; s.lq={}
        s.N='Bip01 '; h=s.h0; s.hand={}
        for q in 'LR': w=h[f'Bip01 {q} Hand']; d=(h[f'Bip01 {q} Finger2']-w).normalized(); ip=(h[f'Bip01 {q} Finger4']-h[f'Bip01 {q} Finger1']).normalized(); n_=d.cross(ip).normalized(); n_=n_ if n_.z<0 else -n_; s.hand[q]=(d,n_)
    @staticmethod
    def frame(d,n): d=d.normalized(); n=(n-d*n.dot(d)).normalized(); return Matrix((d,n,d.cross(n))).transposed()
    def pose(s,t,p,R,rot={},L=None,Rr=None,lL=None,lR=None,grip=(.5,.5),pelvis=(0,0,0),face={},spread=0.,thumb=(None,None),flat=0.):
        """p,R: where he stands and how he is turned (with the parent's space already in). rot: {bone: 3x3 turn in person space, added to what the parent does}
        L,Rr: (wrist position, finger direction, palm direction, elbow hint); lL,lR: (ankle position, knee hint, foot pitch) - all in person space"""
        place(s.root,p,R); D={}; H={}; n=s.N
        def up(b):
            if b in D: return
            q=s.par[b]
            if q is None: D[b]=rot.get(b[6:],Matrix.Identity(3)); H[b]=s.h0[b]+V(pelvis); return
            up(q); H[b]=H[q]+D[q]@(s.h0[b]-s.h0[q]); D[b]=rot[b[6:]]@D[q] if b[6:] in rot else D[q]
        def ik(a,b,c,target,hint,bend0):
            up(n+a); Sx=H[n+a]; l1=(s.h0[n+b]-s.h0[n+a]).length; l2=(s.h0[n+c]-s.h0[n+b]).length; v=V(target)-Sx; d=cl(v.length,.05,(l1+l2)*.999); u=v.normalized(); hv=V(hint); hv=(hv-u*hv.dot(u)).normalized(); ca=cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1); E=Sx+u*l1*ca+hv*l1*math.sqrt(1-ca*ca); W=Sx+u*d; d1,d2=E-Sx,W-E; nn=d1.cross(d2); nn=nn if nn.length>1e-6 else hv.cross(u)
            r1,r2=s.h0[n+b]-s.h0[n+a],s.h0[n+c]-s.h0[n+b]; n0=r1.cross(V(bend0)); D[n+a]=s.frame(d1,nn)@s.frame(r1,n0).transposed(); H[n+b]=E; D[n+b]=s.frame(d2,nn)@s.frame(r2,n0).transposed(); H[n+c]=W; return W
        for q,X,g in (('L',L,grip[0]),('R',Rr,grip[1])):
            if X is None: continue
            W,fd,pd,hint=X; ik(f'{q} UpperArm',f'{q} Forearm',f'{q} Hand',W,hint,(1,0,0)); d0,n0=s.hand[q]; D[f'{n}{q} Hand']=s.frame(V(fd),V(pd))@s.frame(d0,n0).transposed(); ax=d0.cross(n0).normalized()
            for f in range(1,5):
                Q=D[f'{n}{q} Hand']; sp=Matrix.Rotation((f-2.5)*spread,3,n0)
                for j,am in (('',.75),('1',1.0),('2',.8)): Q=Q@Matrix.Rotation(g*am*1.5,3,ax)@(sp if j=='' else Matrix.Identity(3)); D[f'{n}{q} Finger{f}{j}']=Q
                if flat>0:                                                 # praying hands: fingers straight and side by side, otherwise the slightly bent fingers of the two hands go through each other
                    A=D[f'{n}{q} Hand']; h=s.h0; b=[f'{n}{q} Finger{f}{j}' for j in ('','1','2')]; r0=h[b[1]]-h[b[0]]; r1=h[b[2]]-h[b[1]]; v=(r0-n0*r0.dot(n0)).normalized(); v=(v*.25+d0*.75).normalized()
                    for i_,r in enumerate((r0,r1,r1)): E=A@r.rotation_difference(v).to_matrix(); D[b[i_]]=D[b[i_]].to_quaternion().slerp(E.to_quaternion(),flat).to_matrix()
            Q=D[f'{n}{q} Hand']
            for j,am in (('',.25),('1',.45),('2',.5)): Q=Q@Matrix.Rotation((g if thumb[q=='R'] is None else thumb[q=='R'])*am*1.0,3,ax); D[f'{n}{q} Finger0{j}']=Q
            tu=thumb[q=='R']
            if tu is not None and tu<=-1:                                  # a real thumbs-up: the thumb stands straight out to its side of the fist
                h=s.h0; b=[f'{n}{q} Finger0{j}' for j in ('','1','2')]; r=h[b[2]]-h[b[0]]; sd=r-n0*r.dot(n0); sd=(sd-d0*sd.dot(d0)).normalized(); v=(sd+d0*.18).normalized(); r0=h[b[1]]-h[b[0]]; r1=h[b[2]]-h[b[1]]; A=D[f'{n}{q} Hand']; k_=min(1.,-tu-1)
                for i_,rr in enumerate((r0,r1,r1)): E=A@rr.rotation_difference(v).to_matrix(); D[b[i_]]=D[b[i_]].to_quaternion().slerp(E.to_quaternion(),(.55,1.,1.)[i_]*k_).to_matrix()
            if flat>0:                                                     # and the thumbs lie against the hand
                b=[f'{n}{q} Finger0{j}' for j in ('','1','2')]; r=s.h0[b[2]]-s.h0[b[0]]; r=(r-n0*r.dot(n0)).normalized(); v=(r*.45+d0*.55).normalized(); X=r.rotation_difference(v).to_matrix(); A=D[f'{n}{q} Hand']
                for k in b: D[k]=D[k].to_quaternion().slerp((A@X@A.transposed()@D[k]).to_quaternion(),flat).to_matrix()
        for q,X in (('L',lL),('R',lR)):
            if X is None: continue
            W,hint,fp=X; ik(f'{q} Thigh',f'{q} Calf',f'{q} Foot',W,hint,(-1,0,0)); D[f'{n}{q} Foot']=ry(fp)
        for b in s.B: 
            if b not in D or b not in H: 
                q=s.par[b]
                if b in D and q: up(q); H[b]=H[q]+D[q]@(s.h0[b]-s.h0[q])
                else: up(b)
        ai=s.Ar.transposed(); s.H,s.D=H,D; PM={}
        for b in s.B:
            Mw=Matrix.Translation(H[b])@(D[b]@s.r0[b]).to_4x4(); PM[b]=Mw; q=s.par[b]; hb=s.A.inverted()@H[b]; Mb=Matrix.Translation(hb)@(ai@D[b]@s.r0[b]).to_4x4(); PM[b]=Mb; loc=(PM[q]@s.Lr[b]) if q else s.Lr[b]; bs=loc.inverted()@Mb; pb=s.arm.pose.bones[b]; qn=bs.to_quaternion(); l=s.lq.get(b)
            if l and l.dot(qn)<0: qn=-qn
            s.lq[b]=qn; pb.rotation_quaternion=qn; pb.keyframe_insert('rotation_quaternion',frame=F[0])
            if q is None: pb.location=bs.to_translation(); pb.keyframe_insert('location',frame=F[0])
        for k in s.used|set(face): 
            kb=s.keys[k]; kb.value=float(face.get(k,0)); kb.keyframe_insert('value',frame=F[0]); s.used.add(k)
        for o,b,M in s.att: X=Matrix.Translation(H[n+b])@D[n+b].to_4x4()@M; place(o,X.to_translation(),X.to_3x3().normalized())
        EYET[s.root.name]=F[0]; EYES[s.root.name]=s.root.matrix_basis@(H[n+'Head']+D[n+'Head']@V((.085,0,.075)))
    def attach(s,o,bone,M):
        """o follows a bone; M: its place in person space when he stands in the rest pose, seen from the bone"""
        o.parent=s.root; s.att.append((o,bone,M))
# ---- the road in the winter forest
nq=lambda x,y,z:noise.noise(V((x,y,z)),noise_basis='PERLIN_NEW')          # the smooth kind: the old one shows a square grid when the sun is low
def bank(x,y):
    """the edge of the snow beside the road, as a snow plow leaves it: it wanders in and out over the asphalt, thin in some places and lumpy in others. Gives (0 on the road .. 1 on the snow, extra height)"""
    a=abs(y); q=1. if y>0 else -1.
    if a<3.1: return 0.,0.
    e=3.82+.34*nq(x*.17,q*5.3,2.2)+.20*nq(x*.55,q*3.1,6.4)+.11*nq(x*1.45,q*8.7,1.1); k=sm((a-e)/.42); return k,k*(.050+.050*nq(x*.80,y*1.1,3.3)+.030*nq(x*1.9,y*2.1,5.9))*(1-.55*sm((a-5.)/3))
YS=lambda half,n:(lambda g:np.concatenate([-g[::-1],-np.linspace(3.2,3.98,11)[::-1],[0.],np.linspace(3.2,3.98,11),g]))(np.geomspace(1,half-3.4,n)+3.05)          # rows of points: close together where the snow meets the road
def height(x,y):
    a=abs(y); h=0. if a<4.05 else sm((a-4.05)/2.3)*(.42+.30*nq(x*.13,y*.2,1.3)+.075*nq(x*.62+y*.50,y*.62-x*.50,4.37)+.04*nq(x*.93-y*1.21,y*.93+x*1.21,7.61)); return h+max(0,a-9)*.035*(1+.8*noise.noise(V((x*.03,y*.03,9))))+(0 if a<28 else ((a-28)/22)**1.6*3)-.035+.035*bank(x,y)[0]+bank(x,y)[1]
SNOW=float(os.environ.get('SNOW','3'))
def snow_mat(): m=mat('snow'); snow_on(m,bsdf(m)); return m
def snow_on(m,p):
    """the same snow everywhere: beside the road and on it"""
    r,g=laid(m,p,'snow_02',3.2,SNOW); p.inputs['Subsurface Weight'].default_value=.0; N,L=nodes(m); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs['Factor'].default_value=.72; L.new(r['Diffuse'],mx.inputs[6]); mx.inputs[7].default_value=(.86,.89,.95,1); L.new(mx.outputs[2],p.inputs['Base Color'])
def road_mat():
    m,r,g=pbr('road','asphalt_02',3.0); N,L=nodes(m); p=bsdf(m); sep=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],sep.inputs[0])
    def mth(op,a,b=None,c=None):
        n=N.new('ShaderNodeMath'); n.operation=op; n.use_clamp=False
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: L.new(v,n.inputs[i])
        return n.outputs[0]
    ay=mth('ABSOLUTE',sep.outputs[1]); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=.9; nt.inputs['Detail'].default_value=8; nt.inputs['Roughness'].default_value=.62; L.new(g.outputs['Position'],nt.inputs['Vector'])
    st=N.new('ShaderNodeVectorMath'); st.operation='MULTIPLY'; st.inputs[1].default_value=(.10,1,1); L.new(g.outputs['Position'],st.inputs[0]); n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=2.2; n2.inputs['Detail'].default_value=6; L.new(st.outputs[0],n2.inputs['Vector'])
    edge=mth('SMOOTHSTEP' if False else 'SUBTRACT',ay,3.05); w=mth('ADD',mth('MULTIPLY',edge,1.15),mth('MULTIPLY',mth('SUBTRACT',nt.outputs[0],.5),2.2)); track=mth('MULTIPLY',mth('COSINE',mth('MULTIPLY',mth('SUBTRACT',ay,1.95),3.9)),-.20); w=mth('ADD',w,mth('ADD',track,mth('MULTIPLY',mth('SUBTRACT',n2.outputs[0],.56),2.4))); w=mth('ADD',w,mth('MULTIPLY',mth('MAXIMUM',mth('SUBTRACT',ay,3.22),0),3.1)); f=N.new('ShaderNodeMapRange'); f.inputs[1].default_value=.02; f.inputs[2].default_value=.42; L.new(w,f.inputs[0]); snow=f.outputs[0]                                  # at the edge the snow buries the painted line
    # painted lines
    mod=mth('FLOORED_MODULO',sep.outputs[0],6.0); dash=mth('MULTIPLY',mth('LESS_THAN',mod,3.2),mth('LESS_THAN',ay,.07)); side=mth('LESS_THAN',mth('ABSOLUTE',mth('SUBTRACT',ay,3.55)),.07); wear=mth('GREATER_THAN',nt.outputs[0],.42); paint=mth('MAXIMUM',mth('MULTIPLY',dash,wear),mth('MULTIPLY',side,mth('GREATER_THAN',nt.outputs[0],.50)))
    dk=N.new('ShaderNodeMix'); dk.data_type='RGBA'; dk.blend_type='MULTIPLY'; dk.inputs['Factor'].default_value=1; L.new(r['Diffuse'],dk.inputs[6]); dk.inputs[7].default_value=(.42,.43,.47,1); a=N.new('ShaderNodeMix'); a.data_type='RGBA'; L.new(paint,a.inputs['Factor']); L.new(dk.outputs[2],a.inputs[6]); a.inputs[7].default_value=(.75,.72,.62,1); L.new(a.outputs[2],p.inputs['Base Color']); p2=N.new('ShaderNodeBsdfPrincipled'); snow_on(m,p2); sh=N.new('ShaderNodeMixShader'); ou=next(n for n in N if n.type=='OUTPUT_MATERIAL'); L.new(snow,sh.inputs[0]); L.new(p.outputs[0],sh.inputs[1]); L.new(p2.outputs[0],sh.inputs[2]); L.new(sh.outputs[0],ou.inputs[0])
    ro=N.new('ShaderNodeMapRange'); L.new(n2.outputs[0],ro.inputs[0]); ro.inputs[1].default_value=.35; ro.inputs[2].default_value=.65; ro.inputs[3].default_value=.16; ro.inputs[4].default_value=.5; L.new(ro.outputs[0],p.inputs['Roughness']); return m
TREES=[]
def trees():
    if TREES and TREES[0].name in bpy.data.objects: return TREES
    TREES.clear()
    with bpy.data.libraries.load(A+'lib/trees.blend',link=False) as (s,d): d.objects=[n for n in s.objects if n.startswith('cut_')]
    for o in d.objects: TREES.append(o)
    for m in bpy.data.materials:
        if not m.name.startswith('fir_tree') or not m.node_tree: continue
        N,L=nodes(m); p=next((n for n in N if n.type=='BSDF_PRINCIPLED'),None)
        if not p or not p.inputs['Base Color'].is_linked: continue
        src=p.inputs['Base Color'].links[0].from_socket; g=N.new('ShaderNodeNewGeometry'); z=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['True Normal'],z.inputs[0]); az=N.new('ShaderNodeMath'); az.operation='ABSOLUTE'; L.new(z.outputs[2],az.inputs[0]); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=1.6; L.new(g.outputs['Position'],nt.inputs['Vector']); ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; L.new(nt.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=1.3; ad.inputs[2].default_value=-.62; a2=N.new('ShaderNodeMath'); a2.operation='ADD'; L.new(az.outputs[0],a2.inputs[0]); L.new(ad.outputs[0],a2.inputs[1]); f=N.new('ShaderNodeMapRange'); L.new(a2.outputs[0],f.inputs[0]); f.inputs[1].default_value=.42; f.inputs[2].default_value=.85; f.inputs[4].default_value=.9; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(f.outputs[0],mx.inputs['Factor']); L.new(src,mx.inputs[6]); mx.inputs[7].default_value=(.88,.92,.98,1); L.new(mx.outputs[2],p.inputs['Base Color'])
    return TREES
def forest(x0,x1,seed=1,near=8.5,dens=1.,far=46,skip=None,hh=None):
    """hh: the ground of this set (without it the trees on the open fields hung 2 m over the snow and showed their roots)"""; hh=hh or height
    r=random.Random(seed); T=trees(); n=int((x1-x0)*dens*.95)
    for i in range(n):
        q=r.choice((-1,1)); y=q*(near+(far-near)*r.random()**1.5); x=r.uniform(x0,x1)
        if skip and skip(x,y): continue
        s=r.uniform(.55,1.15)*(.75 if abs(y)<11 else 1); o=link(bpy.data.objects.new('tree',r.choice(T).data)); o.location=(x,y,hh(x,y)-.22-.50*s); o.rotation_euler=(r.uniform(-.04,.04),r.uniform(-.04,.04),r.uniform(0,6.28)); o.scale=(s,s,s*r.uniform(.95,1.2))
def soft_edge(o,g=.35,s=.12):
    """with a low sun a coarse mesh throws square shadows on itself: these two settings of Cycles smooth them"""
    o.cycles.shadow_terminator_geometry_offset=g; o.cycles.shadow_terminator_offset=s
    su=bpy.data.objects.get('sun')
    if su:                                                 # and the snow throws no sun shadow on itself at all (in full HD the squares were still there); trees, cars and people still do
        c=su.light_linking.blocker_collection
        if not c: c=su.light_linking.blocker_collection=bpy.data.collections.new('noself')
        c.objects.link(o); c.collection_objects[len(c.objects)-1].light_linking.link_state='EXCLUDE'
def ground(x0,x1,half=95,road=True,hole=None):
    ys=YS(half,80); xs=np.arange(x0,x1+.1,.25); v=[(x,y,height(x,y)) for x in xs for y in ys]; m=len(ys); f=[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(len(xs)-1) for j in range(m-1)]; o=mesh('snowground',v,f,snow_mat(),smooth=True); soft_edge(o)
    if road: mesh('road',[(x0,-4.3,0),(x1,-4.3,0),(x1,4.3,0),(x0,4.3,0)],[(0,1,2,3)],road_mat())
    return o
def _round():
    """a little ball with 32 sides (8 sides looked like a diamond close to the camera)"""
    V_=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; F_=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]; M_={}; O_=[]
    def mid(a,b):
        k=(min(a,b),max(a,b))
        if k not in M_: q=np.array(V_[a],float)+V_[b]; V_.append(tuple(q/np.linalg.norm(q))); M_[k]=len(V_)-1
        return M_[k]
    for a,b,c in F_: d,e_,f=mid(a,b),mid(b,c),mid(c,a); O_+=[(a,d,f),(d,b,e_),(f,e_,c),(d,e_,f)]
    return np.array(V_,float),O_
ROUND=_round()
def nearfade(m,a=.55,b=1.15):
    """invisible nearer than a metres from the lens, whole from b metres on: one flake 15 cm in front of the camera was a big white blob over the T. rex"""
    N,L=nodes(m); ou=next(n for n in N if n.type=='OUTPUT_MATERIAL'); sr=ou.inputs['Surface'].links[0].from_socket; cd=N.new('ShaderNodeCameraData'); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=a; mr.inputs[2].default_value=b
    L.new(cd.outputs['View Distance'],mr.inputs[0]); tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); L.new(mr.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(sr,mx.inputs[2]); L.new(mx.outputs[0],ou.inputs['Surface']); return m
def flakes(x0,x1,n=5000,h=7,w=11,seed=3,r=.008,free=1.65,fx=None):
    """snow in the air: it falls slowly (three equal layers on top of each other, see snowfall) and the car drives through it. No snow in the lane y=-1.9 where the inside of the car passes (fx: only between these x)"""
    R=np.random.default_rng(seed); C=np.stack([R.uniform(x0,x1,n),R.uniform(-w,w,n),R.uniform(0,h+4,n)],1); bad=np.abs(C[:,1]+1.9)<1.05
    if fx: bad&=(C[:,0]>fx[0])&(C[:,0]<fx[1])
    C[bad,1]+=np.where(R.random(bad.sum())<.5,-1,1)*R.uniform(2.1,4.5,bad.sum()); T,TF=ROUND; T=T*r*1.05; Q=np.linalg.qr(R.standard_normal((n,3,3)))[0]; s=R.uniform(.5,1.45,n)[:,None,None]*R.uniform(.84,1.12,(n,len(T),1)); v=(C[:,None,:]+np.einsum('nij,kj->nki',Q,T)*s).reshape(-1,3); k=np.arange(n)*len(T); f=np.concatenate([np.stack([k+a,k+b,k+c],1) for a,b,c in TF]); o=mesh('flakes',v,f,nearfade(mat('flake',(1,1,1),.6,Emission_Color=(1,1,1,1),Emission_Strength=.25))); FLAKES[:]=[([o]+[link(bpy.data.objects.new('flakes',o.data)) for _ in range(2)],h+4.)]; return o
FLAKES=[]
def snowfall(t,v=.95):
    """each layer sinks; under the ground it goes back to the top, where nobody sees it"""
    for L_,H_ in FLAKES:
        for k,o in enumerate(L_): place(o,(.22*math.sin(t*.55),.07*math.sin(t*.8+1.),(k*H_-v*t)%(3*H_)-H_))
# ---- powder, dust and smoke: soft cards that always face the camera
def puffs(seed=0,n=6,size=320):
    os.makedirs(A+'puff',exist_ok=True); r=[]
    for i in range(n):
        p=A+f'puff/p{i}.png'; r.append(p)
        if os.path.exists(p): continue
        g=np.random.default_rng(50+i); y,x=np.mgrid[-1:1:size*1j,-1:1:size*1j]; a=np.zeros((size,size)); 
        from scipy.ndimage import zoom,gaussian_filter
        for o,k in ((4,1),(8,.55),(16,.32),(32,.2),(64,.12),(128,.06)): a+=k*zoom(g.standard_normal((o+3,o+3)),size/(o+3)+.02,order=3)[:size,:size]
        a=(a-a.min())/(a.max()-a.min()); d=np.sqrt(x*x+y*y); al=np.clip(a*1.5-.25-d**2*1.15+.30,0,1); al=al**1.25*np.clip((1-d)*3,0,1); al=gaussian_filter(al,2.2)*.92; hgt=gaussian_filter(a,5); gy,gx=np.gradient(hgt); li=np.clip(.86-gy*13-gx*7,.62,1.0); im=np.stack([li*.985,li*.992,li,al],-1); from PIL import Image; Image.fromarray((im.clip(0,1)*255).astype(np.uint8)).save(p)
    return r
SOFTZ=[0.]     # over so many metres every puff fades out towards the road at z=0 (a card cut by the road showed a hard straight line). 0: off (sea, church hill)
def puffmat(col=(.80,.86,.95),glow=.95,dens=1.):
    """soft powder: it shines by itself a little, so that it is never dirty grey. glow = how bright"""
    r=[]
    for i,p in enumerate(puffs()):
        m=bpy.data.materials.new('puff'); m.use_nodes=True; N,L=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(p,check_existing=True); mu=N.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs['Factor'].default_value=1; L.new(im.outputs[0],mu.inputs[6]); mu.inputs[7].default_value=(*col,1); oi=N.new('ShaderNodeObjectInfo'); al=N.new('ShaderNodeMath'); al.operation='MULTIPLY'; L.new(im.outputs[1],al.inputs[0]); a2=N.new('ShaderNodeMath'); a2.operation='MULTIPLY'; L.new(oi.outputs['Alpha'],a2.inputs[0]); a2.inputs[1].default_value=dens; L.new(a2.outputs[0],al.inputs[1]); tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader')
        if SOFTZ[0]: gp=N.new('ShaderNodeNewGeometry'); gz=N.new('ShaderNodeSeparateXYZ'); L.new(gp.outputs['Position'],gz.inputs[0]); fz=N.new('ShaderNodeMapRange'); fz.interpolation_type='SMOOTHSTEP'; L.new(gz.outputs[2],fz.inputs[0]); fz.inputs[1].default_value=-.02; fz.inputs[2].default_value=SOFTZ[0]; a3=N.new('ShaderNodeMath'); a3.operation='MULTIPLY'; L.new(al.outputs[0],a3.inputs[0]); L.new(fz.outputs[0],a3.inputs[1]); al=a3
        L.new(al.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); em=N.new('ShaderNodeEmission'); em.inputs[1].default_value=glow; L.new(mu.outputs[2],em.inputs[0]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],ou.inputs[0]); r.append(m)
    return r
class Cloud:
    """a burst of soft cards. fn(i,q)->(position,size,opacity) with q=time since the burst"""
    def __init__(s,n,mats,seed=0): s.r=random.Random(seed); s.o=[]; s.n=n; q=bpy.data.meshes.new('card'); q.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); u=q.uv_layers.new(); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; M=[q.copy() for _ in mats]; [M[i].materials.append(m) for i,m in enumerate(mats)]; s.o=[link(bpy.data.objects.new('puff',M[i%len(M)])) for i in range(n)]; s.sp=[(s.r.random(),s.r.random(),s.r.random(),s.r.random(),s.r.uniform(-1,1)) for _ in range(n)]
    def set(s,q,cam,fn):
        for i,o in enumerate(s.o):
            p,z,a=fn(i,q,s.sp[i]); a=0 if q<0 or (INSIDE[0] and incar(p,2.6+.5*z,1.0+.6*z,1.6+.5*z)) else a; Q=(V(cam)-V(p)).to_track_quat('Z','Y')@Quaternion((0,0,1),s.sp[i][3]*6.28+s.sp[i][4]*q*.8); place(o,p,Q,max(z,.001) if a>0.004 else .0001); o.color=(1,1,1,a); o.keyframe_insert('color',frame=F[0])
def spray(at,v=4.,up=2.2,size=(.35,1.5),life=1.1,drift=(0,0,0),wide=1.,g=-1.4):
    """powder that is thrown up from the ground at `at`"""
    def fn(i,q,s):
        a=s[0]*6.283; k=(.3+.7*s[1])*(1-math.exp(-q*2.6))/2.6*v; return (at[0]+math.cos(a)*k*wide+drift[0]*q,at[1]+math.sin(a)*k*wide+drift[1]*q,max(.05,at[2]+.15+up*(s[2]*.9+.15)*(1-math.exp(-q*2.4))/1.4+g*.12*q*q+drift[2]*q)),lp(size[0],size[1],1-math.exp(-q*2.8))*(.6+.8*s[3]),cl(1-q/life/(.6+.7*s[2]))**1.3*cl(q*25+.2)
    return fn
def rock(z,long,m,seed,soft=False):
    """a broken piece of road, ice or concrete: a ball cut flat from many sides (a box looked like cardboard). soft: a clump of snow"""
    r=random.Random(seed); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4 if not soft else 3,radius=1); o=bpy.context.object; j=V((seed*.37,1.7,seed*.11)); k=V((long*r.uniform(.8,1.1),r.uniform(.55,.85),r.uniform(.45,.75)))*z
    C=[(V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(),r.uniform(.52,.82)) for _ in range(13)]
    for v in o.data.vertices:
        q=v.co.copy()
        if soft: q=q*(1+.35*noise.noise(q*1.3+j)+.16*noise.noise(q*3.7+j))
        else:
            for n,d in C: q=q-n*max(0,q.dot(n)-d)
            q=q*(1+.05*noise.noise(q*6+j))
        v.co=V((q.x*k.x,q.y*k.y,q.z*k.z))
    (o.data.shade_smooth if soft else o.data.shade_flat)(); o.data.materials.append(m); return o
def slab(z,m,top,seed):
    """a piece of the bridge deck: a flat plate with corners, asphalt on top and rough concrete at the torn edge"""
    r=random.Random(seed); n=r.randint(4,6); A_=sorted(2*pi*(i+r.uniform(-.28,.28))/n for i in range(n)); R=[r.uniform(.75,1.2) for _ in A_]; P=[(math.cos(a)*q*1.15,math.sin(a)*q*.85) for a,q in zip(A_,R)]; h=r.uniform(.30,.48); rim=[]
    for i in range(n):
        a,b=P[i],P[(i+1)%n]
        for k in range(5): u=k/5; g=.09*r.uniform(-1,1)*(k>0); rim.append((a[0]+(b[0]-a[0])*u+g,a[1]+(b[1]-a[1])*u+g*r.uniform(-1,1)))
    v=[];f=[];mi=[]; N_=len(rim); L_=(1.,.72,.40,.08,-.30,-.70,-1.)
    for j,w in enumerate(L_):
        for i,(x,y) in enumerate(rim): e_=1-(.05+.13*abs(w))*(w<0)+(.075*r.uniform(-1,1) if 0<j<6 else .04*r.uniform(-1,1)*(j>0)); v.append((x*e_*z,y*e_*z,(h*w*.5+(.035*r.uniform(-1,1) if 0<j else 0.))*z))
    for j in range(len(L_)-1):
        for i in range(N_): a=j*N_+i; b=j*N_+(i+1)%N_; f.append((a,a+N_,b+N_,b)); mi.append(1 if j==0 else 0)
    c=len(v); v+=[(0,0,h*.5*z),(0,0,-h*(.5+.12*r.random())*z)]; q=(len(L_)-1)*N_
    for i in range(N_): f.append((c,i,(i+1)%N_)); mi.append(1); f.append((c+1,q+(i+1)%N_,q+i)); mi.append(0)
    o=mesh('slab',v,f,m); o.data.materials.append(top); o.data.polygons.foreach_set('material_index',mi); o.data.shade_flat(); return o
def lavamat():
    """black rock that glows in fine cracks and in a few hot spots (wide even lines made it a football)"""
    lava=mat('lava',(.035,.028,.026),.92); N,L=nodes(lava); tc=N.new('ShaderNodeTexCoord'); nz_=N.new('ShaderNodeTexNoise'); nz_.inputs['Scale'].default_value=3.; nz_.inputs['Detail'].default_value=5; L.new(tc.outputs['Object'],nz_.inputs['Vector']); wa=N.new('ShaderNodeVectorMath'); wa.operation='MULTIPLY_ADD'; L.new(nz_.outputs[1],wa.inputs[0]); wa.inputs[1].default_value=(.35,.35,.35); L.new(tc.outputs['Object'],wa.inputs[2]); v=N.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=5.2; L.new(wa.outputs[0],v.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); L.new(v.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=.0; mr.inputs[2].default_value=.055; mr.inputs[3].default_value=1.; mr.inputs[4].default_value=0
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1.7; n2.inputs['Detail'].default_value=6; L.new(tc.outputs['Object'],n2.inputs['Vector']); hot=N.new('ShaderNodeMapRange'); L.new(n2.outputs[0],hot.inputs[0]); hot.inputs[1].default_value=.44; hot.inputs[2].default_value=.70; su=N.new('ShaderNodeMath'); su.operation='MULTIPLY_ADD'; L.new(mr.outputs[0],su.inputs[0]); L.new(hot.outputs[0],su.inputs[1]); m3=N.new('ShaderNodeMath'); m3.operation='POWER'; L.new(hot.outputs[0],m3.inputs[0]); m3.inputs[1].default_value=2.2; L.new(m3.outputs[0],su.inputs[2]); st_=N.new('ShaderNodeMath'); st_.operation='MULTIPLY'; L.new(su.outputs[0],st_.inputs[0]); st_.inputs[1].default_value=9.; p=bsdf(lava); p.inputs['Emission Color'].default_value=(1,.20,.022,1); L.new(st_.outputs[0],p.inputs['Emission Strength']); return lava
def meteor(r,m,seed=0):
    """a broken stone, no ball: flat sides, then two sizes of bumps"""
    o=rock(r,1.05,m,seed)
    for v in o.data.vertices: q=v.co*(.78/r); v.co*=1+.16*noise.noise(q*3.1+V((seed%50,0,0)))+.07*noise.noise(q*8.+V((seed%50,5,0)))
    return o
class Chunks:
    """pieces that fly: wood, asphalt, snow lumps"""
    def __init__(s,n,mats,size=(.05,.18),seed=0,long=1.,lump=False):
        r=random.Random(seed); s.o=[]; s.p=[]
        for i in range(n):
            z=r.uniform(*size)
            m=r.choice(mats) if not lump else None; nm=m.name.split('.')[0] if m else ''
            if lump:                                                      # a lump of snow, round and uneven
                bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=z); o=bpy.context.object; k=V((r.uniform(.8,1.3),r.uniform(.7,1.),r.uniform(.6,.95))); j=V((i*3.1,seed,0))
                for v in o.data.vertices: q=v.co/z; v.co=V((v.co.x*k.x,v.co.y*k.y,v.co.z*k.z))*(1+.35*noise.noise(q*1.3+j)+.14*noise.noise(q*3.7+j))
                o.data.shade_smooth(); o.data.materials.append(r.choice(mats)); s.o.append(o); s.p.append((r.uniform(0,6.283),r.random(),r.random(),V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1))).normalized(),r.uniform(3,9))); continue
            z=z; d=[(x*z*long*r.uniform(.6,1.2),y*z*r.uniform(.3,.7),w*z*r.uniform(.3,.7)) for x in(-1,1) for y in(-1,1) for w in(-1,1)]; d=[(a+r.uniform(-.2,.2)*z,b+r.uniform(-.1,.1)*z,c+r.uniform(-.1,.1)*z) for a,b,c in d]; s.o.append(slab(z*1.15,m,next((q for q in mats if q.name.startswith('asphc')),m),seed*131+i) if nm.startswith('broken') else rock(z,long,m,seed*131+i,nm=='ic') if long<2.3 and nm!='fe' else mesh('chunk',d,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)); s.p.append((r.uniform(0,6.283),r.random(),r.random(),V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1))).normalized(),r.uniform(4,16)))
    def set(s,q,at,v=6.,up=6.,drift=(0,0,0),floor=.03,free=False,gone=None,line=0.,burn=0.):
        """burn: glowing pieces burn down to nothing in about this time. free: there is no ground, they fall on. gone: from this second on the ground is away. line: they start spread out over this width (y)"""
        for o,(a,b,c,ax,w) in zip(s.o,s.p):
            if q<0: place(o,(at[0],at[1],-3)); continue
            k=v*(.25+.9*b); u=up*(.3+.9*c); T=2*u/9.81; h=u*q-4.9*q*q; qq=q
            if q>T and not free: h=abs(math.sin((q-T)*9))*.18*u/6*math.exp(-(q-T)*4); qq=T+(1-math.exp(-(q-T)*3))/5
            z_=at[2]+h if free else max(floor,at[2]+h)
            if gone is not None and q>gone: z_-=4.9*(q-gone)**2
            p=(at[0]+math.cos(a)*k*qq+drift[0]*qq,at[1]+math.sin(a)*k*qq+drift[1]*qq+line*((a*3.7)%1-.5),z_); place(o,p,Matrix.Rotation(w*(q if free else min(q,T+.3)),3,ax),.0001 if incar(p) else 1. if not burn else max(.0001,cl(1-q/burn/(.45+.9*((c*7.3)%1)))**.6))
class Shards:
    """the thing itself breaks: the model is cut into n pieces of its own shape that burst apart, tumble, hit the ground and lie still. Never again a whole piano that is replaced by a few sticks"""
    def __init__(s,h,n=11,seed=0,inner=None):
        import bmesh; r=random.Random(seed); bpy.context.view_layer.update(); I=h.matrix_world.inverted(); s.o=[]; s.h=h; P=[(o,I@o.matrix_world) for o in parts(h)]; w=np.array([M@v.co for o,M in P for v in o.data.vertices]); lo,hi=np.percentile(w,.3,axis=0),np.percentile(w,99.7,axis=0); s.c=(lo+hi)/2; s.hz=float(hi[2]-lo[2]); sz=hi-lo
        inner=inner or mat('splitwood',(.30,.17,.085),.85); K=[V((r.uniform(lo[0],hi[0]),r.uniform(lo[1],hi[1]),r.uniform(lo[2],hi[2]))) for _ in range(n)]
        for _ in range(6):                                    # push the seeds apart: pieces of about the same size
            for i in range(n):
                f=sum(((K[i]-K[j]).normalized()/((K[i]-K[j]).length+.05)**2 for j in range(n) if j!=i),V())*.010*float(sz.max()); K[i]=V([min(hi[a],max(lo[a],K[i][a]+max(-.15,min(.15,f[a])))) for a in range(3)])
        for i in range(n):
            bm=bmesh.new(); ms=[]
            for o,M in P:
                t=bmesh.new(); t.from_mesh(o.data); t.transform(M); of=len(ms); ms+=[q.material for q in o.material_slots] or [None]
                for f in t.faces: f.material_index+=of
                me=bpy.data.meshes.new('t'); t.to_mesh(me); t.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
            for j in range(n):
                if j==i or not bm.faces: continue
                d=(K[j]-K[i]); no=(d.normalized()+V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)))*.0).normalized(); g=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(K[i]+K[j])/2,plane_no=no,clear_outer=True); ed=[e_ for e_ in g['geom_cut'] if isinstance(e_,bmesh.types.BMEdge)]
                if ed:
                    try:
                        q=bmesh.ops.triangle_fill(bm,edges=ed,use_beauty=True)
                        for f in q['geom']:
                            if isinstance(f,bmesh.types.BMFace): f.material_index=len(ms)
                    except Exception: pass
            if len(bm.faces)<4: bm.free(); continue
            c=V(np.mean([v.co[:] for v in bm.verts],axis=0)); [setattr(v,'co',v.co-c) for v in bm.verts]; me=bpy.data.meshes.new('shard'); bm.to_mesh(me); R_=max(v.co.length for v in bm.verts); bm.free(); [me.materials.append(m) for m in ms+[inner]]; o=link(bpy.data.objects.new('shard',me)); s.o.append((o,c,R_,V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1))).normalized(),r.random(),r.random()))
        print('SHARDS',len(s.o),sum(len(o.data.polygons) for o,*_ in s.o))
    def set(s,q,p,R,drift=(0,0,0),v=3.4,up=3.6,scale=1.):
        """p,R: where the whole thing stood when it hit the ground"""
        for o,c,rr,ax,a,b in s.o:
            if q<0: place(o,(0,0,-40)); show(o,False); continue
            c0=V(p)+R@(c*scale); out=(c0-V(p)-R@V((float(s.c[0]),float(s.c[1]),0))); out.z=0; hd=(out.normalized() if out.length>.02 else V((1,0,0)))*v*(.35+.8*a); vz=up*(.18+.75*b)*(.5+.8*cl(c0.z/max(.4,s.hz))); T=(vz+math.sqrt(vz*vz+19.6*max(.01,c0.z-rr*.42)))/9.81; g=9.81; w=3.+7.*b
            if q<T: z=c0.z+vz*q-g/2*q*q; k=q; an=w*q
            else: u=q-T; k=T+(1-math.exp(-u*3.2))/3.2*.55; z=rr*.42+abs(math.sin(u*8.5))*.16*math.exp(-u*4.5); an=w*T+w*.30*(1-math.exp(-u*3.))
            place(o,(c0.x+(hd.x+drift[0])*k,c0.y+(hd.y+drift[1])*k,max(z,rr*.30)),Matrix.Rotation(an,3,ax)@R,scale); show(o,not incar(o.location,rr,rr,rr))
# ---- the camera
class Cam:
    def __init__(s): c=bpy.data.cameras.new('cam'); s.o=link(bpy.data.objects.new('cam',c)); s.c=c; S.camera=s.o; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.sensor_width=27; c.clip_end=4000; c.clip_start=.03; c.dof.use_dof=True; c.dof.aperture_blades=7
    def set(s,t,p,to,lens=35,roll=0.,focus=None,f=2.8,hand=.3,shake=0.):
        p,to=V(p),V(to); d=(to-p); Q=d.to_track_quat('-Z','Y'); j=rad(1); Q=Q@Quaternion((0,0,1),roll+hand*j*.8*nz(t,11,1.1)+shake*j*nz(t,14,17))@Quaternion((1,0,0),hand*j*(nz(t,12,1.3)+.25*nz(t,22,6))+shake*j*1.2*nz(t,15,21))@Quaternion((0,1,0),hand*j*(nz(t,13,.9)+.25*nz(t,23,7))+shake*j*1.2*nz(t,16,19)); place(s.o,p,Q); s.p=p
        if INSIDE[0] and focus and 'driver' in EYES:                      # in the car: sharp exactly on his eyes (guessed numbers were 8 - 14 cm wrong: a soft face)
            e=(EYES['driver']-p).dot(d.normalized())
            if .3<e<1.5 and abs(e-focus)<.4: focus=e; f=max(f,6.3)
        elif focus:                                                        # outside: when it is nearly on somebody's eyes, put it exactly there (fades in and out, so the focus never jumps)
            L=[(abs(e-focus)/e,e) for n,q in EYES.items() if EYET[n]==F[0] for e in [(q-p).dot(d.normalized())] if .3<e<7]
            if L: r,e=min(L); w=1-min(1,max(0,(r-.13)/.10)); focus+=(e-focus)*w*w*(3-2*w)
        s.c.lens=lens; s.c.keyframe_insert('lens',frame=F[0]); s.c.dof.focus_distance=focus or d.length; s.c.dof.keyframe_insert('focus_distance',frame=F[0]); s.c.dof.aperture_fstop=f; s.c.dof.keyframe_insert('aperture_fstop',frame=F[0])
def linear():
    """all remembered moves run in straight lines between two film frames"""
    for a in bpy.data.actions:
        try:
            for l in a.layers:
                for st in l.strips:
                    if st.type!='KEYFRAME': continue
                    for cb in st.channelbags:
                        for fc in cb.fcurves:
                            n=len(fc.keyframe_points); fc.keyframe_points.foreach_set('interpolation',[1]*n)
        except Exception as x: print('linear',x)
def render(out,frames,w=1080,h=1440,samples=24,blur=.5,exposure=0.,look='AgX - Medium High Contrast',bounces=5):
    c=S.cycles; r=S.render; r.engine='CYCLES'; c.device='CPU'; c.samples=samples; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.adaptive_min_samples=6; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.max_bounces=bounces; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=4; c.transparent_max_bounces=14; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.use_light_tree=False; r.use_persistent_data=True; r.use_motion_blur=blur>0; r.motion_blur_shutter=max(blur,.01); r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGB'; r.image_settings.compression=30; S.view_settings.view_transform='AgX'; S.view_settings.look=look; S.view_settings.exposure=exposure; os.makedirs(out,exist_ok=True)
    import time
    for f in frames:
        p=f'{out}/{f:04d}.png'
        if os.path.exists(p): continue
        t=time.time(); S.frame_set(f); r.filepath=p+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p+'.tmp.png',p); print('FRAME',f,round(time.time()-t,1),'s',flush=True)
# ---- far mountains, poles, railway, fire
def mountains(x0,x1,sides=(1,-1),y0=210,y1=900,h=230,haze=(.62,.72,.86),hz=.42,seed=0,step=6.,front=0.):
    """real mountains: ridges with gullies cut into them, bare rock on the steep parts, snow on the shelves and down in the gullies, more air in front of what is far away"""
    xs=np.arange(x0,x1,step); ys=y0+(y1-y0)*np.linspace(0,1,150)**1.45; m=mat('mountain',(.8,.84,.9),.92); N,L=nodes(m); p=bsdf(m); g=N.new('ShaderNodeNewGeometry')
    def new(t,**k):
        n=N.new('ShaderNode'+t)
        for a_,v_ in k.items():
            if a_ in ('operation','data_type','blend_type','noise_dimensions','use_clamp'): setattr(n,a_,v_)
            else: n.inputs[a_].default_value=v_
        return n
    wp=g.outputs['Position']                       # the place on the rock, bent by two noises: otherwise layers and gullies crossed like threads in a cloth
    for sc_,am_ in ((.011,95.),(.047,24.),(.16,6.)):
        wn=new('TexNoise',Scale=sc_,Detail=2.); L.new(g.outputs['Position'],wn.inputs['Vector']); wo=new('VectorMath',operation='SUBTRACT'); L.new(wn.outputs[1],wo.inputs[0]); wo.inputs[1].default_value=(.5,.5,.5); wm=new('VectorMath',operation='MULTIPLY_ADD'); L.new(wo.outputs[0],wm.inputs[0]); wm.inputs[1].default_value=(am_,)*3; L.new(wp,wm.inputs[2]); wp=wm.outputs[0]
    def noi(sc,de,ro=.55,st=(1,1,1),tilt=(0,0,0)): rt=new('Mapping'); rt.inputs['Rotation'].default_value=tilt; L.new(wp,rt.inputs['Vector']); q=new('Mapping'); q.inputs['Scale'].default_value=st; L.new(rt.outputs[0],q.inputs['Vector']); n=new('TexNoise',Scale=sc,Detail=de,Roughness=ro); L.new(q.outputs[0],n.inputs['Vector']); return n.outputs[0]
    big=noi(.012,4); fine=noi(.055,8,.68); cr=noi(.11,6,.62,(1.,1.,.50),(-.22,.18,0)); st=noi(.05,5,.6,(.42,.42,1.7),(.30,.42,.5)); at=N.new('ShaderNodeAttribute'); at.attribute_name='snow'
    rr=N.new('ShaderNodeValToRGB'); e=rr.color_ramp.elements; e[0].position=.33; e[0].color=(.028,.027,.030,1); e[1].position=.68; e[1].color=(.150,.146,.146,1); q=e.new(.50); q.color=(.074,.072,.075,1); mm=new('Math',operation='MULTIPLY_ADD'); L.new(cr,mm.inputs[0]); mm.inputs[1].default_value=.6; m2=new('Math',operation='MULTIPLY'); L.new(st,m2.inputs[0]); m2.inputs[1].default_value=.4; L.new(m2.outputs[0],mm.inputs[2]); L.new(mm.outputs[0],rr.inputs[0])
    a=new('Math',operation='MULTIPLY_ADD'); L.new(fine,a.inputs[0]); a.inputs[1].default_value=1.15; L.new(at.outputs['Fac'],a.inputs[2]); a2=new('Math',operation='MULTIPLY_ADD'); L.new(big,a2.inputs[0]); a2.inputs[1].default_value=.5; L.new(a.outputs[0],a2.inputs[2]); f=new('MapRange'); L.new(a2.outputs[0],f.inputs[0]); f.inputs[1].default_value=1.16; f.inputs[2].default_value=1.29; d1=new('Math',operation='MULTIPLY_ADD'); L.new(at.outputs['Fac'],d1.inputs[0]); d1.inputs[1].default_value=.42; L.new(st,d1.inputs[2]); d2=new('Math',operation='MULTIPLY_ADD'); L.new(cr,d2.inputs[0]); d2.inputs[1].default_value=.55; L.new(d1.outputs[0],d2.inputs[2]); d3=new('MapRange'); L.new(d2.outputs[0],d3.inputs[0]); d3.inputs[1].default_value=.84; d3.inputs[2].default_value=1.02; d3.inputs[4].default_value=.85; mxx=new('Math',operation='MAXIMUM'); L.new(f.outputs[0],mxx.inputs[0]); L.new(d3.outputs[0],mxx.inputs[1])          # powder snow that stays on every ledge
    mx=new('Mix',data_type='RGBA'); L.new(mxx.outputs[0],mx.inputs['Factor']); L.new(rr.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.80,.84,.92,1); L.new(mx.outputs[2],p.inputs['Base Color'])
    hs=new('Math',operation='MULTIPLY_ADD'); L.new(cr,hs.inputs[0]); hs.inputs[1].default_value=1.; hs2=new('Math',operation='MULTIPLY'); L.new(st,hs2.inputs[0]); hs2.inputs[1].default_value=.7; L.new(hs2.outputs[0],hs.inputs[2]); bs=new('MapRange'); L.new(f.outputs[0],bs.inputs[0]); bs.inputs[3].default_value=1.; bs.inputs[4].default_value=.16; bp=new('Bump',Distance=16.); L.new(bs.outputs[0],bp.inputs['Strength']); L.new(hs.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],p.inputs['Normal'])
    em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(*haze,1); em.inputs[1].default_value=.8; ms=N.new('ShaderNodeMixShader'); cd=N.new('ShaderNodeCameraData'); hf=new('MapRange'); L.new(cd.outputs['View Distance'],hf.inputs[0]); hf.inputs[1].default_value=150.; hf.inputs[2].default_value=1900.; hf.inputs[3].default_value=hz*.45; hf.inputs[4].default_value=min(.93,hz*1.9); L.new(hf.outputs[0],ms.inputs[0]); L.new(p.outputs[0],ms.inputs[1]); L.new(em.outputs[0],ms.inputs[2]); L.new(ms.outputs[0],next(n for n in N if n.type=='OUTPUT_MATERIAL').inputs[0]); r=[]
    RM=noise.ridged_multi_fractal
    for q in sides:
        n=len(ys); Z=np.zeros((len(xs),n))
        for i,x in enumerate(xs):
            for j,y in enumerate(ys):
                k=(y-y0)/(y1-y0); wx,wy=x+38*noise.noise(V((x*.008,y*.008,q*7.+seed))),y+38*noise.noise(V((x*.008,y*.008,q*7.+4+seed))); d=V((wx*.0032,wy*.0032*q,seed+q)); rg=0; am=1
                for o in range(4): rg+=am*(1-abs(noise.noise(d*2**o))*2); am*=.47
                e_=sm(k*2.3)*max(0,rg*.55-.10)*(.55+.45*noise.noise(V((x*.0011,q*3.,seed)))+.2); c=min(1,e_*1.6)
                Z[i,j]=-2+h*e_+c*(h*.115*(RM(V((wx*.014,wy*.014,q*5.+seed)),.9,2.1,4,1.,2.)-1.1)+h*.030*(RM(V((x*.055,y*.020,q*9.+seed)),.9,2.1,3,1.,2.)-1.1))
        from scipy.ndimage import gaussian_filter as gf_; G_=gf_(Z,(26/step,3.2)); ex=Z-G_; lim=9+.045*h; Z=G_+np.where(ex>lim,lim+(ex-lim)*.18,ex)          # no thin thorns on the tops
        if front: q_=np.clip((xs-x0)/front,0,1); q_=(q_*q_*(3-2*q_))[:,None]; Z=-2.5+(Z+2.5)*q_
        Z=np.maximum(Z,-2.5); gx=np.gradient(Z,xs,axis=0); gy=np.gradient(Z,ys,axis=1); nz_=1/np.sqrt(1+gx**2+gy**2); bl=Z.copy()
        for _ in range(3): bl[1:-1,1:-1]=(bl[:-2,1:-1]+bl[2:,1:-1]+bl[1:-1,:-2]+bl[1:-1,2:]+4*bl[1:-1,1:-1])/8
        sn=np.clip((nz_-.50)/.38,0,1)*.95+np.clip((bl-Z)*.16,-.35,.45)
        o=mesh('mountain',[(float(x),float(y*q),float(Z[i,j])) for i,x in enumerate(xs) for j,y in enumerate(ys)],[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1)[::(1 if q>0 else -1)] for i in range(len(xs)-1) for j in range(n-1)],m,smooth=True); at_=o.data.attributes.new('snow','FLOAT','POINT'); at_.data.foreach_set('value',sn.ravel().astype(np.float32)); r.append(o)
    return r
def field(x0,x1,half=230,road=True,amp=1.):
    """open snowy fields"""
    ys=YS(half,84); xs=np.arange(x0,x1+.1,.3)
    def hh(x,y): a=abs(y); b=bank(x,y); return -.035+.035*b[0]+b[1]+(0 if a<4.05 else sm((a-4.05)/2.3)*(.30+.22*nq(x*.13,y*.2,1.3)+.055*nq(x*.62+y*.50,y*.62-x*.50,4.37)+.03*nq(x*.93-y*1.21,y*.93+x*1.21,7.61))+amp*max(0,a-8)*.012*(1+1.2*noise.noise(V((x*.012,y*.012,9)))))
    v=[(x,y,hh(x,y)) for x in xs for y in ys]; m=len(ys); o=mesh('snowground',v,[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(len(xs)-1) for j in range(m-1)],snow_mat(),smooth=True); soft_edge(o)
    if road: mesh('road',[(x0,-4.3,0),(x1,-4.3,0),(x1,4.3,0),(x0,4.3,0)],[(0,1,2,3)],road_mat())
    return hh
def box(name,size,loc,m,parent=None,rot=None):
    x,y,z=[q/2 for q in size]; o=mesh(name,[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m); o.location=loc
    if rot is not None: o.rotation_euler=rot
    if parent: o.parent=parent
    return o
def cyl(name,r,l,loc,m,axis='Z',parent=None,n=20,r2=None):
    r2=r if r2 is None else r2; v=[]; 
    for k,(q,z) in enumerate(((r,-l/2),(r2,l/2))): v+=[(q*math.cos(i/n*2*pi),q*math.sin(i/n*2*pi),z) for i in range(n)]
    f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]; R={'Z':Matrix.Identity(3),'X':ry(pi/2),'Y':rx(pi/2)}[axis]; o=mesh(name,[R@V(p) for p in v],f,m); o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=.7); o.location=loc
    if parent: o.parent=parent
    return o
def ufo(scale=.034,n=18):
    """the flying saucer with lamps around the rim; blink(h,t) lets them run"""
    h=load('3e10fb1b',scale=scale,kill=('beam','Beam')); bpy.context.view_layer.update(); w=np.array([h.matrix_world.inverted()@(o.matrix_world@v.co) for o in parts(h) for v in o.data.vertices]); d=np.hypot(w[:,0],w[:,1]); r=float(d.max()); z=float(w[d>r*.95][:,2].mean()); _ul[h.name]=[]
    for i in range(n):
        m=mat('ulamp',(.9,1,.8),.3,Emission_Color=((.10,1,.32,1) if i%2 else (1,.52,.10,1)),Emission_Strength=7.); bpy.ops.mesh.primitive_uv_sphere_add(radius=.19*scale/.027,segments=12,ring_count=8); o=bpy.context.object; o.data.materials.append(m); o.parent=h; o.location=(r*math.cos(i/n*2*pi),r*math.sin(i/n*2*pi),z); _ul[h.name].append(o)
    return h
_ul={}
def canvas(h):
    """the sails: old cloth with seams, dirt and folds, a little light comes through; the hull is wet dark wood instead of a black hole"""
    seen=set()
    for o in parts(h):
        for sl in o.material_slots:
            m=sl.material
            if not m or m.name in seen: continue
            seen.add(m.name); p=bsdf(m); c=p.inputs['Base Color'].default_value; N,L=nodes(m)
            if m.name.startswith('Sail'):
                g=N.new('ShaderNodeNewGeometry'); tc=N.new('ShaderNodeTexCoord'); n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=.55; n1.inputs['Detail'].default_value=8; L.new(tc.outputs['Object'],n1.inputs['Vector']); mp=N.new('ShaderNodeMapping'); L.new(tc.outputs['Generated'],mp.inputs[0]); wv=N.new('ShaderNodeTexWave'); wv.bands_direction='X'; wv.inputs['Scale'].default_value=9.; wv.inputs['Distortion'].default_value=2.5; wv.inputs['Detail'].default_value=2; L.new(mp.outputs[0],wv.inputs['Vector']); n1.inputs['Scale'].default_value=3.; L.new(tc.outputs['Generated'],n1.inputs['Vector'])
                r=N.new('ShaderNodeValToRGB'); e_=r.color_ramp.elements; e_[0].position=.30; e_[0].color=(.17,.135,.095,1); e_[1].position=.66; e_[1].color=(.60,.51,.38,1); L.new(n1.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.95; bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.35; L.new(wv.outputs[1],bp.inputs['Height']); L.new(bp.outputs[0],p.inputs['Normal']); tr=N.new('ShaderNodeBsdfTranslucent'); L.new(r.outputs[0],tr.inputs[0]); mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.38; L.new(p.outputs[0],mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],next(n for n in N if n.type=='OUTPUT_MATERIAL').inputs[0])
            elif max(c[:3])<.03: p.inputs['Base Color'].default_value=(.050,.036,.026,1); p.inputs['Roughness'].default_value=.42
def fridge(h):
    """a mint green family fridge with a drawing and magnets on its doors and the black grid on its back, so that one knows what comes flying even when it spins"""
    p=lambda c,r,mt=0.: mat('fridge',c,r,Metallic=mt); mint=p((.27,.55,.45),.28); chrome=p((.75,.77,.80),.22,1.)
    for o in parts(h):
        if any(q in o.name for q in ('Mesh26_metal','Mesh26__Color','Mesh26_gris_0','Mesh3_','Mesh5_')): o.data.materials.clear(); o.data.materials.append(mint)
        elif 'gris_claro' in o.name: o.data.materials.clear(); o.data.materials.append(chrome)
    y=.347; Q=lambda x,z,w,g,c,q=0.,yy=y,n=4: mesh('fri_',[(x+(w*math.cos(a+q)-0)*1.,yy,z+g*math.sin(a+q)) for a in (2*pi*(i+.5)/n for i in range(n))],[tuple(range(n))[::-1]],mat('fri_',c,.6)); L=[Q(-.24,.30,.155,.205,(.86,.85,.80)),Q(-.24,.22,.150,.045,(.10,.42,.09),0,y+.002),Q(-.30,.40,.034,.034,(.95,.62,.03),0,y+.002,14),Q(-.24,.285,.060,.045,(.66,.05,.03),0,y+.002),Q(-.24,.345,.055,.040,(.30,.12,.05),pi/6+.0,y+.002,3),Q(-.17,.27,.022,.055,(.05,.10,.55),0,y+.002)]
    for x,z,c in ((-.24,.445,(.75,.03,.03)),(.30,.55,(.95,.55,.02)),(.36,.10,(.05,.16,.65)),(-.08,.62,(.75,.03,.03)),(-.40,.66,(.06,.45,.10)),(.24,-.35,(.75,.20,.45)),(-.30,-.42,(.95,.55,.02))): m=cyl('magnet',.030,.02,(x,y+.008,z),mat('mag',c,.35),axis='Y',n=16); L.append(m)
    bk=mat('grid',(.012,.012,.014),.5); L+=[cyl('grid',.006,.86,(0,-.415,-.62+.11*i),bk,axis='X',n=6) for i in range(13)]+[cyl('grid',.009,1.42,(x,-.408,.04),bk,n=6) for x in (-.40,0,.40)]
    for o in L: q=o.location.copy(); o.parent=h; o.matrix_parent_inverse=Matrix.Identity(4); o.location=q
    return h
def xmastree(size=4.6,glow=16.):
    """a thick snowy spruce with lamps on its branches and a star"""
    k=size/4.6; t=load('037e1ac7',size=size); bulbs=mat('tb',(1,.7,.3),.3,Emission_Color=(1,.58,.2,1),Emission_Strength=glow); r=random.Random(5); v=[]; f=[]
    for i in range(150):
        z=.55+3.85*(1-r.random()**.55); rad_=(4.75-z)*.36*r.uniform(.92,1.06); a=r.random()*6.28; q=.035; c=(rad_*math.cos(a),rad_*math.sin(a),z); n=len(v); v+=[(c[0]+q,c[1],c[2]),(c[0]-q,c[1],c[2]),(c[0],c[1]+q,c[2]),(c[0],c[1]-q,c[2]),(c[0],c[1],c[2]+q),(c[0],c[1],c[2]-q)]; f+=[(n+a_,n+b_,n+c_) for a_ in(0,1) for b_ in(2,3) for c_ in(4,5)]
    bb=mesh('tb',[(a*k,b*k,c*k) for a,b,c in v],f,bulbs); bb.parent=t; sv=[(0,0,.03),(0,0,-.03)]+[((.34 if i%2==0 else .15)*math.cos(i*pi/5+pi/2),(.34 if i%2==0 else .15)*math.sin(i*pi/5+pi/2),0) for i in range(10)]; st=mesh('star5',sv,[(0,2+i,2+(i+1)%10) for i in range(10)]+[(1,2+(i+1)%10,2+i) for i in range(10)],mat('ts',(1,.7,.3),.3,Emission_Color=(1,.62,.25,1),Emission_Strength=9)); st.parent=t; st.location=(0,0,4.75*k); st.rotation_euler=(pi/2,0,pi/2); st.scale=(k,)*3; return t
def blink(h,t):
    for i,o in enumerate(_ul[h.name]): place(o,o.location,None,1.25 if (i-int(t*14))%6<2 else .55)
def tint(h,sat=1.,val=1.):
    """less or more colour and light in all surfaces of a model"""
    for m in {sl.material for o in parts(h) for sl in o.material_slots if sl.material}:
        N,L=nodes(m); k=bsdf(m).inputs['Base Color']; hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=val
        if k.is_linked: L.new(k.links[0].from_socket,hs.inputs['Color'])
        else: hs.inputs['Color'].default_value=k.default_value
        L.new(hs.outputs[0],k)
_bk={}
def barkmat():
    """real pine bark that sits on the log itself (box projection in the logs own space)"""
    if 'b' in _bk and _bk['b'] in list(bpy.data.materials): return _bk['b'],_bk['c']
    m=mat('realbark',(.2,.15,.1),.95); N,L=nodes(m); p=bsdf(m); tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); L.new(tc.outputs['UV'],mp.inputs[0])          # the trunk has its own UV: the cracks run along it (with a box projection they ran around it like fur)
    for f,cs in (('Diffuse','sRGB'),('nor_gl','Non-Color')):
        i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(A+f'ph/bark/{f}.jpg',check_existing=True); i.image.colorspace_settings.name=cs; L.new(mp.outputs[0],i.inputs[0])
        if f=='Diffuse': hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.46; hs.inputs['Value'].default_value=.72; L.new(i.outputs[0],hs.inputs['Color']); L.new(hs.outputs[0],p.inputs['Base Color'])
        else: bu=N.new('ShaderNodeBump'); bw=N.new('ShaderNodeRGBToBW'); L.new(i.outputs[0],bw.inputs[0]); L.new(bw.outputs[0],bu.inputs['Height']); bu.inputs['Strength'].default_value=.9; bu.inputs['Distance'].default_value=.03; L.new(bu.outputs[0],p.inputs['Normal'])
    c=mat('cutwood',(.5,.36,.2),.85); N,L=nodes(c); tc=N.new('ShaderNodeTexCoord'); le=N.new('ShaderNodeVectorMath'); le.operation='LENGTH'; L.new(tc.outputs['UV'],le.inputs[0])          # uv: 0 in the middle, 1 at the bark
    nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=2.1; nt.inputs['Detail'].default_value=4; nt.noise_dimensions='4D'; oi=N.new('ShaderNodeObjectInfo'); w4=N.new('ShaderNodeMath'); w4.operation='MULTIPLY'; w4.inputs[1].default_value=37.; L.new(oi.outputs['Random'],w4.inputs[0]); L.new(w4.outputs[0],nt.inputs['W']); L.new(tc.outputs['UV'],nt.inputs['Vector'])
    ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; L.new(nt.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=.16; sb=N.new('ShaderNodeMath'); sb.operation='SUBTRACT'; L.new(le.outputs['Value'],sb.inputs[0]); sb.inputs[1].default_value=.08; L.new(sb.outputs[0],ad.inputs[2]); d=ad.outputs[0]
    cr=N.new('ShaderNodeValToRGB'); E=cr.color_ramp.elements; E[0].position=0.; E[0].color=(.20,.095,.045,1); E[1].position=1.; E[1].color=(.035,.024,.018,1)
    for z,k in ((.34,(.30,.15,.07)),(.46,(.52,.34,.18)),(.80,(.60,.42,.24)),(.89,(.42,.27,.14)),(.93,(.07,.045,.03))): q=E.new(z); q.color=(*k,1)
    L.new(d,cr.inputs[0]); si=N.new('ShaderNodeMath'); si.operation='SINE'; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=62.; L.new(d,mu.inputs[0]); L.new(mu.outputs[0],si.inputs[0])
    vo=N.new('ShaderNodeTexNoise'); vo.inputs['Scale'].default_value=9.; vo.inputs['Detail'].default_value=3; L.new(tc.outputs['UV'],vo.inputs['Vector']); g1=N.new('ShaderNodeMapRange'); L.new(si.outputs[0],g1.inputs[0]); g1.inputs[1].default_value=-1; g1.inputs[2].default_value=1; g1.inputs[3].default_value=.62; g1.inputs[4].default_value=1.05
    g2=N.new('ShaderNodeMapRange'); L.new(vo.outputs[0],g2.inputs[0]); g2.inputs[1].default_value=.3; g2.inputs[2].default_value=.7; g2.inputs[3].default_value=.70; g2.inputs[4].default_value=1.10; g3=N.new('ShaderNodeMapRange'); L.new(oi.outputs['Random'],g3.inputs[0]); g3.inputs[3].default_value=.66; g3.inputs[4].default_value=1.05
    m1=N.new('ShaderNodeMath'); m1.operation='MULTIPLY'; L.new(g1.outputs[0],m1.inputs[0]); L.new(g2.outputs[0],m1.inputs[1]); m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; L.new(m1.outputs[0],m2.inputs[0]); L.new(g3.outputs[0],m2.inputs[1]); mx=N.new('ShaderNodeVectorMath'); mx.operation='SCALE'; L.new(cr.outputs[0],mx.inputs[0]); L.new(m2.outputs[0],mx.inputs['Scale']); L.new(mx.outputs[0],bsdf(c).inputs['Base Color']); _bk['b'],_bk['c']=m,c; return m,c
def log_(a,L_,parent=None,seed=0):
    """a tree trunk along Y: uneven, a little thinner at one end, with stumps of branches"""
    n,K=28,int(L_*7); m,c=barkmat(); v=[]; f=[]; bend=lambda y:(.05*math.sin(y*.9+seed),.04*math.sin(y*.7+seed*2))
    for k in range(K+1):
        y=L_*(k/K-.5); r=a*(1.05-.16*k/K); bx,bz=bend(y)
        for i in range(n): u=i/n*2*pi; q=V((math.cos(u)*2.2,y*1.1,math.sin(u)*2.2)); w=r*(1+.10*noise.noise(q+V((seed*7,0,0)))+.045*noise.noise(q*3.1)); v.append((bx+w*math.cos(u),y,bz+w*math.sin(u)))
        if k<K: f+=[(k*n+i,(k+1)*n+i,(k+1)*n+(i+1)%n,k*n+(i+1)%n) for i in range(n)]
    r=random.Random(seed)
    for _ in range(5):
        y=r.uniform(-.42,.42)*L_; u=r.uniform(0,2*pi); d=V((math.cos(u),.35,math.sin(u))).normalized(); s1=d.cross(V((0,1,0))).normalized(); s2=d.cross(s1); b=len(v); bx,bz=bend(y); q0=V((bx,y,bz))+V((math.cos(u),0,math.sin(u)))*a*.8; ln=a*r.uniform(.5,1.1); rr=a*r.uniform(.16,.26)
        for z,w in ((0,1.25),(ln*.6,1.),(ln,.8)): v+=[tuple(q0+d*z+(s1*math.cos(j/7*2*pi)+s2*math.sin(j/7*2*pi))*rr*w) for j in range(7)]
        f+=[(b+7*g+j,b+7*g+(j+1)%7,b+7*g+7+(j+1)%7,b+7*g+7+j) for g in (0,1) for j in range(7)]+[tuple(b+14+j for j in range(7))]
    o=mesh('log',v,f,m,smooth=True); o.parent=parent; o.data.materials.append(c); uv=o.data.uv_layers.new().data; T_=max(1,round(2*pi*a/.95)); q_=0
    for j,p_ in enumerate(o.data.polygons):          # the bark once (or more often) around without a seam, one picture every 1.3 m along
        for li,l in enumerate(p_.loop_indices):
            if j<K*n: k,i=divmod(j,n); uv[l].uv=((i+(li in (2,3)))/n*T_+seed*.37,L_*(k+(li in (1,2)))/K/1.3+seed*.61)
            else: uv[l].uv=(v[p_.vertices[li]][0]*1.5+seed,v[p_.vertices[li]][1]/1.3)
    e_=[mesh('logend',[v[k*n+i] for i in range(n)]+[(bend(L_*(k/K-.5))[0],L_*(k/K-.5),bend(L_*(k/K-.5))[1])],[(i,(i+1)%n,n) if k else ((i+1)%n,i,n) for i in range(n)],c) for k in (0,K)]
    for q in e_:
        u_=q.data.uv_layers.new().data
        for l in q.data.loops: h_=l.vertex_index; u_[l.index].uv=(0,0) if h_==n else (math.cos(h_/n*2*pi),math.sin(h_/n*2*pi))
    for q in e_: q.parent=parent
    return o
def flames(n=6,z=512):
    """pictures of heat (white = hottest): curling tongues of fire that fade out softly well before the edge of the card"""
    r=[]
    for i in range(n):
        p=A+f'lib/flame{i}.png'; r.append(p)
        if os.path.exists(p): continue
        from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc; from PIL import Image
        g=np.random.default_rng(900+i); fb=lambda s0,pw,oc: sum(gf(g.standard_normal((z,z)),s0/2**k,mode='wrap')*(s0/2**k)*pw**k for k in range(oc)); no=lambda a:(a-a.min())/(a.max()-a.min())
        yy,xx=np.mgrid[0:z,0:z].astype(float); wx,wy=[(no(fb(56,.60,5))-.5)*150 for _ in range(2)]; n_=fb(38,.62,6); q=lambda k:mc(n_,[(yy+wy*k)%z,(xx+wx*k)%z],order=1,mode='wrap'); a=no(q(1.)); a=1-np.abs(a-np.median(a))*3.4; b=no(q(1.6)); d=np.clip(.55*a+.75*b-.10,0,1.3)
        th=np.arctan2(yy-z/2,xx-z/2); ed=.70+.16*np.sin(th*3+i)+.11*np.sin(th*5+2.1*i)+.07*np.sin(th*9+i*4); rr=np.hypot(xx-z/2+wx*.35,yy-z/2+wy*.35)/(z/2)/ed; fall=np.clip(1-rr**1.7,0,1); hard=np.clip((1-np.hypot(xx-z/2,yy-z/2)/(z/2-6))*5,0,1); h=np.clip(d*fall**.8*1.25-.10*(1-fall),0,1)*hard; Image.fromarray((np.clip(h,0,1)*255).astype(np.uint8)).save(p)
    return r
def firemat(gain=1.):
    """real fire: the heat gives the colour. Yellow-white only in the core, then orange, dark red, a little soot, and nothing at the edge. When a flame dies it first turns red"""
    r=[]
    for p in flames():
        m=bpy.data.materials.new('fire'); m.use_nodes=True; N,L=nodes(m); N.clear()
        def ma(op,a,b=None,c=None):
            o=N.new('ShaderNodeMath'); o.operation=op
            for k,v in enumerate((a,b,c)):
                if v is None: continue
                if isinstance(v,(int,float)): o.inputs[k].default_value=v
                else: L.new(v,o.inputs[k])
            return o.outputs[0]
        ou=N.new('ShaderNodeOutputMaterial'); im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(p,check_existing=True); im.image.colorspace_settings.name='Non-Color'; oi=N.new('ShaderNodeObjectInfo'); al=oi.outputs['Alpha']; h=ma('MULTIPLY',im.outputs[0],ma('MULTIPLY_ADD',ma('POWER',al,.7),.72,.28)); cr=N.new('ShaderNodeValToRGB'); L.new(h,cr.inputs[0]); e_=cr.color_ramp.elements; e_[0].position=0; e_[0].color=(.05,.012,.004,1); e_[1].position=1; e_[1].color=(1,.72,.30,1)
        for x,c in ((.16,(.30,.022,.003,1)),(.34,(.95,.085,.006,1)),(.54,(1,.28,.020,1)),(.74,(1,.58,.12,1))): q=e_.new(x); q.color=c
        st=N.new('ShaderNodeMapRange'); st.interpolation_type='SMOOTHSTEP'; L.new(h,st.inputs[0]); st.inputs[1].default_value=.12; st.inputs[2].default_value=.95; st.inputs[3].default_value=.55*gain; st.inputs[4].default_value=7.*gain
        op=N.new('ShaderNodeMapRange'); op.interpolation_type='SMOOTHSTEP'; L.new(h,op.inputs[0]); op.inputs[1].default_value=.035; op.inputs[2].default_value=.40; a=ma('MULTIPLY',op.outputs[0],ma('MINIMUM',ma('MULTIPLY',al,2.2),.96))
        if SOFTZ[0]: gp=N.new('ShaderNodeNewGeometry'); gz=N.new('ShaderNodeSeparateXYZ'); L.new(gp.outputs['Position'],gz.inputs[0]); fz=N.new('ShaderNodeMapRange'); fz.interpolation_type='SMOOTHSTEP'; L.new(gz.outputs[2],fz.inputs[0]); fz.inputs[1].default_value=-.02; fz.inputs[2].default_value=SOFTZ[0]; a=ma('MULTIPLY',a,fz.outputs[0])
        tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); em=N.new('ShaderNodeEmission'); L.new(a,mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(cr.outputs[0],em.inputs[0]); L.new(st.outputs[0],em.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],ou.inputs[0]); r.append(m)
    return r
def smokemat(c=.16,glow=.55): return puffmat((c,c*.95,c*.92),glow)
class Blast:
    """fire + smoke + pieces at one moment"""
    def __init__(s,T,at,fire,smoke,snow,chunks,size=1.,seed=0): s.T,s.at,s.z=T,at,size; s.f=Cloud(19,fire,seed); s.s=Cloud(12,smoke,seed+1); s.w=Cloud(9,snow,seed+2); s.c=Chunks(16,chunks,(.05*size,.17*size),seed); s.l=bpy.data.lights.new('glow','POINT'); s.l.color=(1,.20,.02); s.l.shadow_soft_size=.9*size; s.l.energy=0; s.lo=link(bpy.data.objects.new('glow',s.l)); s.lo.location=(at[0],at[1],at[2]+2.1*size); s.lo.visible_glossy=False; s.sd=seed
    def set(s,t,cam,drift=(0,0,0)):
        q=t-s.T; z=s.z; x,y,h=s.at; k=0 if q<0 or q>1.3 else min(1,q/.05)*math.exp(-q*2.3)*(1+.28*nz(t,s.sd+5,9.)); s.l.energy=16000*z*z*max(0,k); s.l.keyframe_insert('energy',frame=F[0]); show(s.lo,k>.004)          # the fire lights up snow, road and car
        def fire(i,qq,r):
            """9 big flames that rest on the ground (they were cut off in a straight line by the road) and 10 small tongues that lick out over it"""
            g=1-math.exp(-qq*7)
            if i>8: w=(i-9+r[0]*.7)*.6283; k=z*(.25+(1.1+1.0*r[1])*g); d=z*(.16+(.30+.55*r[2])*(1-math.exp(-qq*9))); return (x+math.cos(w)*k,y+math.sin(w)*k,h+d*(.55+.5*r[3])),d,cl(1-qq/(.26+.40*r[3]))
            d=z*(.5+1.5*(1-math.exp(-qq*8)))*(.6+.6*r[3]); return (x+(r[0]-.5)*2.6*z*g,y+(r[1]-.5)*2.6*z*g,h+max((.3+2.6*r[2])*z*(1-math.exp(-qq*5)),.80*d)),d,cl(1-qq/(.30+.42*r[3]))
        s.f.set(q if q<.9 else -1,cam,fire)
        s.s.set(q if q<3.2 else -1,cam,lambda i,qq,r:((x+(r[0]-.5)*4*z*(1-math.exp(-qq*4))+drift[0]*qq,y+(r[1]-.5)*4*z*(1-math.exp(-qq*4)),h+(.4+4.2*r[2])*z*(1-math.exp(-qq*2.2))+.5*qq),z*(.6+2.2*(1-math.exp(-qq*3)))*(.6+.6*r[3]),cl((qq-.05)*7)*cl(1.1-qq/2.6)*.85))
        s.w.set(q if q<2 else -1,cam,spray((x,y,h),v=6*z,up=1.6*z,size=(.4*z,1.7*z),life=1.0,wide=1.3)); s.c.set(q if q<3 else -1,(x,y,h+.2),v=9*z,up=8*z)
# ---- animals (Rocketbox, MIT) and the tornado
class Deer:
    NECK=1.                                                            # how far the neck is stretched forward (straight up they looked like sitting dogs)
    """a reindeer that really gallops (its legs, neck and tail are bones). Looks towards +X, feet at z=0"""
    def __init__(s,scale=.030):
        s.h=load('d0a1d64d',scale=scale,turn=pi/2); s.a=parts(s.h,'ARMATURE')[0]; s.a.animation_data_clear(); bpy.context.view_layer.update(); W=s.a.matrix_world.to_3x3().normalized(); s.B={}
        for b in s.a.pose.bones: b.rotation_mode='QUATERNION'; b.rotation_quaternion=(1,0,0,0); b.location=(0,0,0); b.scale=(1,1,1); s.B[b.name.split('_JNT')[0]]=(b,(b.bone.matrix_local.to_3x3().inverted()@(W.transposed()@V((0,1,0)))).normalized())
    def turn(s,n,a): b,x=s.B[n]; b.rotation_quaternion=Quaternion(x,a); b.keyframe_insert('rotation_quaternion',frame=F[0])
    def set(s,t,p,R,sp=11.,amp=1.,seed=0.):
        place(s.h,p,R); w=t*sp+seed
        for q,f in (('L',0.),('R',.75)):
            u=w+f; s.turn(f'F_{q}_hip',amp*(-.22+.80*math.sin(u))); s.turn(f'F_{q}_knee',amp*1.35*max(0,math.cos(u+.35))**1.3*(1 if math.cos(u)<2 else 0)*(1 if True else 0)); s.turn(f'F_{q}_ankle',amp*.55*max(0,math.cos(u+.1)))
            u=w+f+2.5; s.turn(f'B_{q}_hip',amp*(.10+.72*math.sin(u))); s.turn(f'B_{q}_knee',-amp*.85*max(0,-math.cos(u+.2))**1.2); s.turn(f'B_{q}_ankle',amp*.60*max(0,math.cos(u)))
        n=s.NECK; s.turn('neck01',n*.30+.10*math.sin(w+.6)); s.turn('neck02',n*.28); s.turn('neck03',n*.24+.10*math.sin(w+1.2)); s.turn('neck04',-n*.34+.08*math.sin(w+1.9)); s.turn('tail01',.35*math.sin(w*.5)-.4); s.turn('B_spine',.10*amp*math.sin(w+.4)); s.turn('F_spine',-.06*amp*math.sin(w+.4))
class Beast:
    """an animal that looks towards +X, feet at z=0. kick: legs paddle in the air"""
    def __init__(s,path,name='beast',scale=1.):
        b=set(bpy.data.objects); n=path; bpy.ops.import_scene.fbx(filepath=f'{RB}Animals/{n}/Export/{n}.fbx'); new=[o for o in bpy.data.objects if o not in b]; T=glob.glob(f'{RB}Animals/{n}/Textures/*_color.tga'); s.arm=next(o for o in new if o.type=='ARMATURE'); 
        for o in new: drop_anim(o)
        for o in new:
            if o.type!='MESH': continue
            for sl in o.material_slots: m=sl.material; m.use_nodes=True; N,L=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); p=N.new('ShaderNodeBsdfPrincipled'); L.new(p.outputs[0],ou.inputs[0]); c=N.new('ShaderNodeTexImage'); c.image=bpy.data.images.load(T[0],check_existing=True); L.new(c.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.85; p.inputs['Specular IOR Level'].default_value=.15
        s.root=empty(name); i=empty(name+'_in'); i.parent=s.root; i.matrix_local=Matrix.Rotation(pi/2,4,'Z')@Matrix.Scale(scale,4); s.arm.parent=i; s.B=s.arm.pose.bones; s.pre=s.arm.data.bones[0].name.split(' ')[0]+' '; s.new=new
        for q in s.B: q.rotation_mode='QUATERNION'
    def turn(s,b,ax,a):
        q=s.B.get(s.pre+b)
        if q: q.rotation_quaternion=Quaternion(ax,a); q.keyframe_insert('rotation_quaternion',frame=F[0])
    def set(s,t,p,R,kick=0.,sp=9.,look=(0,0),graze=0.,seed=0,size=1.):
        place(s.root,p,R,size); z=(0,0,1); y=(0,1,0); k=kick
        for i,(a,b,c) in enumerate((('L UpperArm','L Forearm','L Hand'),('R UpperArm','R Forearm','R Hand'),('L Thigh','L Calf','L Foot'),('R Thigh','R Calf','R Foot'))): f=t*sp+i*2.1+seed; s.turn(a,z,k*.55*math.sin(f)); s.turn(b,z,k*.5*math.sin(f+1.1)); s.turn(c,z,k*.4*math.sin(f+2.))
        s.turn('Neck',z,graze+.05*nz(t,seed+1,.8)+k*.12*math.sin(t*5+seed)); s.turn('Neck1',y,look[0]*.5+.08*nz(t,seed+2,.6)); s.turn('Head',y,look[0]*.5+.10*nz(t,seed+3,.7)); s.turn('Neck2',z,.05*nz(t,seed+4,.9)+look[1])
        for j,b in enumerate(('Tail','Tail1','Tail2','Tail3')): s.turn(b,y,.22*math.sin(t*(3+3*k)+j*.7+seed))
        for j,b in enumerate(('Ear L','Ear R')): s.turn(b,y,.25*max(0,nz(t,seed+5+j,2.2)))
def funnel(H=46,r0=1.3,r1=17.,col=(.30,.27,.27),glow=.10,n=72,m_=60,layers=((1.,2.6,.62),(1.25,1.9,.42),(.72,3.6,.55)),rag=0.,edge=(.45,.98)):
    """a tornado: skins of smoke that spin inside each other. Returns (handle, turn(t))"""
    h=empty('twister'); V_=[]
    for k,(s_,w,al) in enumerate(layers):
        m=bpy.data.materials.new('twist'); m.use_nodes=True; N,L=nodes(m); N.clear(); ou=N.new('ShaderNodeOutputMaterial'); tc=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sx.inputs[0]); an=N.new('ShaderNodeMath'); an.operation='MULTIPLY_ADD'; L.new(sx.outputs[2],an.inputs[0]); an.inputs[1].default_value=-.16; V_.append((an,w)); vr=N.new('ShaderNodeVectorRotate'); vr.rotation_type='Z_AXIS'; L.new(tc.outputs['Object'],vr.inputs['Vector']); L.new(an.outputs[0],vr.inputs['Angle']); sc=N.new('ShaderNodeVectorMath'); sc.operation='MULTIPLY'; L.new(vr.outputs[0],sc.inputs[0]); sc.inputs[1].default_value=(.42,.42,.20); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=1.; nt.inputs['Detail'].default_value=9; nt.inputs['Roughness'].default_value=.62; L.new(sc.outputs[0],nt.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); L.new(nt.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=.36; mr.inputs[2].default_value=.62; mr.inputs[4].default_value=al*1.6; lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=N.new('ShaderNodeMapRange'); L.new(lw.outputs['Facing'],iv.inputs[0]); iv.inputs[1].default_value=edge[0]; iv.inputs[2].default_value=edge[1]; iv.interpolation_type='SMOOTHSTEP'; iv.inputs[3].default_value=1; iv.inputs[4].default_value=0; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.use_clamp=True; L.new(mr.outputs[0],mu.inputs[0]); L.new(iv.outputs[0],mu.inputs[1]); tp=N.new('ShaderNodeMapRange'); L.new(sx.outputs[2],tp.inputs[0]); tp.inputs[1].default_value=H*.55; tp.inputs[2].default_value=H*.98; tp.inputs[3].default_value=1; tp.inputs[4].default_value=0; mu2=N.new('ShaderNodeMath'); mu2.operation='MULTIPLY'; L.new(mu.outputs[0],mu2.inputs[0]); L.new(tp.outputs[0],mu2.inputs[1]); d=N.new('ShaderNodeBsdfDiffuse'); cr=N.new('ShaderNodeMix'); cr.data_type='RGBA'; L.new(nt.outputs[0],cr.inputs['Factor']); cr.inputs[6].default_value=(*[c*.35 for c in col],1); cr.inputs[7].default_value=(*[min(1,c*2.1) for c in col],1); L.new(cr.outputs[2],d.inputs[0]); em=N.new('ShaderNodeEmission'); L.new(cr.outputs[2],em.inputs[0]); em.inputs[1].default_value=glow*4; ad=N.new('ShaderNodeAddShader'); L.new(d.outputs[0],ad.inputs[0]); L.new(em.outputs[0],ad.inputs[1]); tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); L.new(mu2.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(ad.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],ou.inputs[0]); v=[]
        for i in range(m_):
            q=i/(m_-1); z=q*H; r=s_*(r0+(r1-r0)*(.18*q+.82*q**3.2))*(1+.10*math.sin(q*19+k)); cx,cy=2.6*math.sin(q*4.2)*q,2.0*math.sin(q*3.1+1)*q
            for j in range(n):
                a=j/n*2*pi; g=1.
                if rag: u=a+z*.42; g=1+rag*(1.1*noise.noise(V((1.7*math.cos(u),1.7*math.sin(u),z*.10+k*7)))+.7*noise.noise(V((4.5*math.cos(u),4.5*math.sin(u),z*.22+k*3)))+.35*noise.noise(V((11*math.cos(u),11*math.sin(u),z*.5))))
                v.append((cx*(1+1.6*(rag>0))+r*g*math.cos(a),cy*(1+1.6*(rag>0))+r*g*math.sin(a),z))
        o=mesh('twist',v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m_-1) for j in range(n)],m,smooth=True); o.parent=h; o.visible_shadow=False
    def turn(t):
        for an,w in V_: an.inputs[2].default_value=-t*w; an.inputs[2].keyframe_insert('default_value',frame=F[0])
    return h,turn
def dusk(low=(.60,.42,.40),mid=(.17,.26,.50),top=(.018,.040,.13),strength=1.,stars=.9,glow=(1,.45,.2),gdir=(1,.2,0),gsize=.35):
    """a painted evening sky: light at the horizon, deep blue above, stars"""
    w=bpy.context.scene.world; N,L=w.node_tree.nodes,w.node_tree.links; N.clear(); ou=N.new('ShaderNodeOutputWorld'); bg=N.new('ShaderNodeBackground'); L.new(bg.outputs[0],ou.inputs[0]); bg.inputs[1].default_value=strength; tc=N.new('ShaderNodeTexCoord'); nm=N.new('ShaderNodeVectorMath'); nm.operation='NORMALIZE'; L.new(tc.outputs['Generated'],nm.inputs[0]); sx=N.new('ShaderNodeSeparateXYZ'); L.new(nm.outputs[0],sx.inputs[0]); r=N.new('ShaderNodeValToRGB'); e_=r.color_ramp.elements; e_[0].position=.0; e_[0].color=(*low,1); e_[1].position=1; e_[1].color=(*top,1); q=e_.new(.10); q.color=(*[lp(a,b,.55) for a,b in zip(low,mid)],1); q=e_.new(.30); q.color=(*mid,1); q=e_.new(.62); q.color=(*[lp(a,b,.7) for a,b in zip(mid,top)],1); L.new(sx.outputs[2],r.inputs[0])
    d=N.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; L.new(nm.outputs[0],d.inputs[0]); d.inputs[1].default_value=V(gdir).normalized(); g=N.new('ShaderNodeMapRange'); L.new(d.outputs['Value'],g.inputs[0]); g.inputs[1].default_value=1-gsize*2.6; g.inputs[2].default_value=1; pg=N.new('ShaderNodeMath'); pg.operation='POWER'; L.new(g.outputs[0],pg.inputs[0]); pg.inputs[1].default_value=2.6; hg=N.new('ShaderNodeMapRange'); hg.interpolation_type='SMOOTHSTEP'; L.new(sx.outputs[2],hg.inputs[0]); hg.inputs[1].default_value=-.05; hg.inputs[2].default_value=.62; hg.inputs[3].default_value=1; hg.inputs[4].default_value=0; gg=N.new('ShaderNodeMath'); gg.operation='MULTIPLY'; L.new(pg.outputs[0],gg.inputs[0]); L.new(hg.outputs[0],gg.inputs[1]);                                  # the glow lies flat along the horizon: as a round spot it had an edge in the sky
    a=N.new('ShaderNodeMix'); a.data_type='RGBA'; a.blend_type='ADD'; L.new(gg.outputs[0],a.inputs['Factor']); L.new(r.outputs[0],a.inputs[6]); a.inputs[7].default_value=(*[c*.8 for c in glow],1)
    # thin clouds
    sc=N.new('ShaderNodeVectorMath'); sc.operation='MULTIPLY'; L.new(nm.outputs[0],sc.inputs[0]); sc.inputs[1].default_value=(1.6,2.4,7); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=1.7; nt.inputs['Detail'].default_value=9; nt.inputs['Roughness'].default_value=.58; L.new(sc.outputs[0],nt.inputs['Vector']); cm=N.new('ShaderNodeMapRange'); L.new(nt.outputs[0],cm.inputs[0]); cm.inputs[1].default_value=.50; cm.inputs[2].default_value=.72; cm.inputs[4].default_value=.55; cl_=N.new('ShaderNodeMix'); cl_.data_type='RGBA'; L.new(cm.outputs[0],cl_.inputs['Factor']); L.new(a.outputs[2],cl_.inputs[6]); cl_.inputs[7].default_value=(*[lp(m,l,.38)*.9 for m,l in zip(mid,low)],1); out=cl_.outputs[2]
    if stars:
        vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=95; L.new(nm.outputs[0],vo.inputs['Vector']); st=N.new('ShaderNodeMapRange'); L.new(vo.outputs['Distance'],st.inputs[0]); st.inputs[1].default_value=.045; st.inputs[2].default_value=.0; st.inputs[4].default_value=stars*7; hz=N.new('ShaderNodeMapRange'); L.new(sx.outputs[2],hz.inputs[0]); hz.inputs[1].default_value=.12; hz.inputs[2].default_value=.5; co=N.new('ShaderNodeSeparateColor'); L.new(vo.outputs['Color'],co.inputs[0]); m1=N.new('ShaderNodeMath'); m1.operation='MULTIPLY'; L.new(st.outputs[0],m1.inputs[0]); L.new(hz.outputs[0],m1.inputs[1]); m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; L.new(m1.outputs[0],m2.inputs[0]); pw=N.new('ShaderNodeMath'); pw.operation='POWER'; L.new(co.outputs[0],pw.inputs[0]); pw.inputs[1].default_value=3; L.new(pw.outputs[0],m2.inputs[1]); ad=N.new('ShaderNodeMix'); ad.data_type='RGBA'; ad.blend_type='ADD'; ad.inputs['Factor'].default_value=1; L.new(out,ad.inputs[6]); cb=N.new('ShaderNodeCombineColor'); [L.new(m2.outputs[0],cb.inputs[i]) for i in range(3)]; L.new(cb.outputs[0],ad.inputs[7]); lpn=N.new('ShaderNodeLightPath'); L.new(lpn.outputs['Is Camera Ray'],ad.inputs['Factor']); out=ad.outputs[2]
    L.new(out,bg.inputs[0]); return bg
class Cookie:
    """a giant gingerbread man that can run: legs, arms and a bow are shape keys. Looks towards +X, feet at z=0"""
    def __init__(s,h=5.5,i=0):
        n=f'gingerbreadman00{i}_gingerbreadman_0'
        if not any(o.name.startswith('_ging') for o in bpy.data.objects):
            b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=A+'glb/0d7cdb8a.glb'); bpy.context.view_layer.update()
            for o in [o for o in bpy.data.objects if o not in b]:
                if o.type=='MESH' and 'gingerbread' in o.name: o.data.transform(o.matrix_world); o.parent=None; o.matrix_world=Matrix.Identity(4); o.name='_'+o.name[:17]; o.hide_render=True; o.location=(0,0,-80)
        src=next(o for o in bpy.data.objects if o.name.startswith(f'_gingerbreadman00{i}')); s.o=link(bpy.data.objects.new('cookie',src.data.copy())); P=np.array([v.co for v in s.o.data.vertices]); a=rad(-30 if i==0 else 31); c=(P.min(0)+P.max(0))/2; Q=P-c; x=Q[:,0]*math.cos(a)-Q[:,1]*math.sin(a); y=Q[:,0]*math.sin(a)+Q[:,1]*math.cos(a); W=np.stack([Q[:,2],x,y],1); k=h/(W[:,2].max()-W[:,2].min()); W*=k; W[:,2]-=W[:,2].min(); W[:,1]-=np.median(W[:,1]); s.h=h
        for q in (1,-1):                                                 # both feet equally low, with flat soles: he really stands on the ground
            I=(W[:,1]*q>.02*h)&(W[:,2]<.30*h); W[I,2]-=W[I,2].min()*(1-W[I,2]/(.30*h))
        W[:,2]=np.maximum(W[:,2],.032*h)-.032*h;  s.o.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); s.o.data.update(); s.o.shape_key_add(name='Basis'); s.k={}; s.hh=h
        def key(n,w,piv,ax,ang):
            R=np.array(Matrix.Rotation(ang,3,ax)); D=(W-np.array(piv))@R.T+np.array(piv); q=s.o.shape_key_add(name=n); co=W+(D-W)*w[:,None]; q.data.foreach_set('co',co.astype(np.float32).ravel()); q.slider_min=-1.5; q.slider_max=1.5; s.k[n]=q
        sg=lambda v,a,b:np.clip((v-a)/(b-a),0,1); z=W[:,2]/h; yy=W[:,1]/h
        for n,q in (('LL',1),('LR',-1)): key(n,sg(-z,-.40,-.24)*sg(yy*q,-.02,.03),(0,q*.12*h,.36*h),'Y',-.75)
        for n,q in (('AL',1),('AR',-1)): key(n,sg(yy*q,.17,.24)*sg(z,.36,.42)*sg(-z,-.68,-.62),(0,q*.19*h,.55*h),'Y',-.9)
        key('bow',sg(z,.40,.80)**1.3,(0,0,.40*h),'Y',.75); key('lean',sg(z,.0,1.)**1.,(0,0,0),'X',.22)
    def set(s,t,p,R,ph=0.,run=0.,bow=0.,seed=0):
        """ph: where in the step (radians), run 0..1"""
        a=math.sin(ph); place(s.o,V(p)+V((0,0,run*(.0966*s.hh*abs(a)+.03))),R@rx(.07*run*a)@ry(.10*run))          # as high as the lower foot needs it: one foot always stands on the ground
        v=dict(LL=a*run,LR=-a*run,AL=-a*run*.9+.30*nz(t,seed,1.1),AR=a*run*.9+.30*nz(t,seed+1,1.1),bow=bow+.10*nz(t,seed+2,.9)+.035*math.sin(t*1.9+seed),lean=.60*nz(t,seed+3,.8)+.35*run*a)
        for n,x in v.items(): s.k[n].value=x; s.k[n].keyframe_insert('value',frame=F[0])
