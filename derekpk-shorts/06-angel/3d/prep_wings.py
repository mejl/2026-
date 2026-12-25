# the angel's wings: see-through feather cards become cut-out shapes (much faster). Run once in the ASSETS folder -> lib/wings.blend (wing_L, wing_R, front = +X)
import bpy,numpy as np,math
from mathutils import Matrix,Vector
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='glb/917b4019.glb'); bpy.context.view_layer.update(); mf=next(m for m in bpy.data.materials if m.name.startswith('Feather')); im=next(n for n in mf.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and any(l.to_socket.name in('Alpha','Base Color') or True for o in n.outputs for l in o.links)).image; w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); al=a.reshape(h,w,4)[...,3]; print('IMG',im.name,w,h,'alpha',al.min(),al.mean()); N=3; ro=Vector((.05,-.05,1.24)); keep=[]; SRC=list(bpy.data.objects)
col=np.array([.93,.92,.90]); tex=a.reshape(h,w,4); print('mean colour',tex[al>.5][:,:3].mean(0))
m=bpy.data.materials.new('feathers'); m.use_nodes=True; NN,L=m.node_tree.nodes,m.node_tree.links; p=NN['Principled BSDF']; t=NN.new('ShaderNodeTexImage'); t.image=im; g=NN.new('ShaderNodeMix'); g.data_type='RGBA'; g.inputs['Factor'].default_value=.55; L.new(t.outputs[0],g.inputs[6]); g.inputs[7].default_value=(.90,.89,.87,1); at=NN.new('ShaderNodeAttribute'); at.attribute_name='uvv'; L.new(at.outputs['Vector'],t.inputs[0]); L.new(g.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.7; p.inputs['Specular IOR Level'].default_value=.25
for q,nm in ((1,'wing_L'),(-1,'wing_R')):
    P,U=[],[]
    for o in SRC:
        if o.type!='MESH': continue
        c=sum((o.matrix_world@Vector(k)).x for k in o.bound_box)/8
        if c*q<0: continue
        d=o.data; T=np.array(Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Translation((-q*ro.x,-ro.y,-ro.z))@o.matrix_world); co=np.empty(len(d.vertices)*3,np.float32); d.vertices.foreach_get('co',co); co=co.reshape(-1,3)@T[:3,:3].T+T[:3,3]; lv=np.empty(len(d.loops),np.int32); d.loops.foreach_get('vertex_index',lv); uv=np.empty(len(d.loops)*2,np.float32); (d.uv_layers.active or d.uv_layers[0]).data.foreach_get('uv',uv) if len(d.uv_layers) else None; uv=np.nan_to_num(uv.reshape(-1,2)) if len(d.uv_layers) else np.full((len(d.loops),2),.5,np.float32); st=np.array([f.loop_start for f in d.polygons]); tt=np.array([f.loop_total for f in d.polygons]); ix=np.stack([st+np.minimum(k,tt-1) for k in range(4)],1); X,Y=co[lv[ix]],uv[ix]; fea=o.material_slots[0].material.name.startswith('Feather')
        if fea:
            g_=np.linspace(0,1,N+1); A,B=[],[]
            for i in range(N):
                for j in range(N):
                    r=[];s=[]
                    for a_,b_ in ((g_[i],g_[j]),(g_[i+1],g_[j]),(g_[i+1],g_[j+1]),(g_[i],g_[j+1])): W=((1-a_)*(1-b_),a_*(1-b_),a_*b_,(1-a_)*b_); r.append(sum(W[k]*X[:,k] for k in range(4))); s.append(sum(W[k]*Y[:,k] for k in range(4)))
                    A.append(np.stack(r,1)); B.append(np.stack(s,1))
            X,Y=np.concatenate(A),np.concatenate(B); c=Y.mean(1)%1; k=al[(c[:,1]*(h-1)).astype(int),(c[:,0]*(w-1)).astype(int)]>.4; X,Y=X[k],Y[k]
        else: Y=np.full_like(Y,.5)
        P.append(X); U.append(Y)
    P,U=np.concatenate(P),np.concatenate(U); n=len(P); o=bpy.data.meshes.new(nm); o.vertices.add(n*4); o.vertices.foreach_set('co',P.astype(np.float32).ravel()); o.loops.add(n*4); o.loops.foreach_set('vertex_index',np.arange(n*4)); o.polygons.add(n); o.polygons.foreach_set('loop_start',np.arange(n)*4); o.materials.append(m); x=o.attributes.new('uvv','FLOAT_VECTOR','CORNER'); x.data.foreach_set('vector',np.concatenate([U.reshape(-1,2),np.zeros((n*4,1))],1).astype(np.float32).ravel()); o.update(calc_edges=True); o.validate(); b=bpy.data.objects.new(nm,o); keep.append(b); print('WING',nm,n)
im.pack() if not im.packed_file else None
bpy.data.libraries.write('lib/wings.blend',set(keep),fake_user=True)
