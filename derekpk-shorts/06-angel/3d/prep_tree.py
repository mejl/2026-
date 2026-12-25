# turns the fir trees' see-through needle cards into cut-out shapes: much faster to render. Run once in the ASSETS folder, writes lib/trees.blend
import bpy,numpy as np
bpy.ops.wm.open_mainfile(filepath='ph/fir_tree_01/fir_tree_01.blend'); keep=[]; N=5
def img(n): i=next(x for x in bpy.data.images if n in x.name); w,h=i.size; a=np.empty(w*h*4,np.float32); i.pixels.foreach_get(a); return i,a.reshape(h,w,4)
_,al=img('twig_alpha'); al=al[...,0]; h,w=al.shape; dif,_=img('twig_diff')
old=bpy.data.materials['fir_tree_01_twig']; tw=bpy.data.materials.new('fir_tree_cut'); tw.use_nodes=True; NN,L=tw.node_tree.nodes,tw.node_tree.links; p=NN['Principled BSDF']; t=NN.new('ShaderNodeTexImage'); t.image=dif; a=NN.new('ShaderNodeAttribute'); a.attribute_name='UVMap'; L.new(a.outputs['Vector'],t.inputs[0]); L.new(t.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.7; p.inputs['Specular IOR Level'].default_value=.2
def arr(c,n,k,ty): x=np.empty(n*k,ty[0]); c.foreach_get(ty[1],x); return x.reshape(n,k) if k>1 else x
for q in 'abc':
    d=bpy.data.objects[f'fir_tree_01_{q}_LOD1'].data; nl,nf=len(d.loops),len(d.polygons); co=arr(d.vertices,len(d.vertices),3,(np.float32,'co')); lv=arr(d.loops,nl,1,(np.int32,'vertex_index')); uv=arr(d.attributes['UVMap'].data,nl,3,(np.float32,'vector'))[:,:2]; st=arr(d.polygons,nf,1,(np.int32,'loop_start')); tot=arr(d.polygons,nf,1,(np.int32,'loop_total')); mi=arr(d.polygons,nf,1,(np.int32,'material_index')); ti=next(i for i,m in enumerate(d.materials) if m.name=='fir_tree_01_twig')
    P,U,M=[],[],[]
    for sel,isT in ((mi==ti,1),(mi!=ti,0)):
        f=np.where(sel)[0]; idx=np.stack([st[f]+np.minimum(k,tot[f]-1) for k in range(4)],1); X,Y=co[lv[idx]].astype(np.float64),uv[idx].astype(np.float64)
        if isT:
            g=np.linspace(0,1,N+1); A,B=[],[]
            for i in range(N):
                for j in range(N):
                    r=[];s=[]
                    for a_,b_ in ((g[i],g[j]),(g[i+1],g[j]),(g[i+1],g[j+1]),(g[i],g[j+1])): W=((1-a_)*(1-b_),a_*(1-b_),a_*b_,(1-a_)*b_); r.append(sum(W[k]*X[:,k] for k in range(4))); s.append(sum(W[k]*Y[:,k] for k in range(4)))
                    A.append(np.stack(r,1)); B.append(np.stack(s,1))
            X,Y=np.concatenate(A),np.concatenate(B); c=Y.mean(1)%1; k=al[(c[:,1]*(h-1)).astype(int),(c[:,0]*(w-1)).astype(int)]>.33; X,Y=X[k],Y[k]
        P.append(X); U.append(Y); M.append(np.full(len(X),0) if isT else mi[f]*0+1+np.where(np.array([m.name for m in d.materials])[mi[f]]=='fir_tree_01_dead_branches',1,0))
    P,U,M=map(np.concatenate,(P,U,M)); n=len(P); o=bpy.data.meshes.new('cut_'+q); o.vertices.add(n*4); o.vertices.foreach_set('co',P.astype(np.float32).ravel()); o.loops.add(n*4); o.loops.foreach_set('vertex_index',np.arange(n*4)); o.polygons.add(n); o.polygons.foreach_set('loop_start',np.arange(n)*4); o.materials.append(tw); o.materials.append(bpy.data.materials['fir_tree_01_bark']); o.materials.append(bpy.data.materials['fir_tree_01_dead_branches']); o.polygons.foreach_set('material_index',M.astype(np.int32)); x=o.attributes.new('UVMap','FLOAT_VECTOR','CORNER'); x.data.foreach_set('vector',np.concatenate([U.reshape(-1,2),np.zeros((n*4,1))],1).astype(np.float32).ravel()); o.update(calc_edges=True); o.validate(); b=bpy.data.objects.new('cut_'+q,o); bpy.context.scene.collection.objects.link(b); keep.append(b); print('TREE',q,'pieces',len(o.polygons),'size',[round(float(v),1) for v in (P.reshape(-1,3).max(0)-P.reshape(-1,3).min(0))])
[setattr(i,'filepath',bpy.path.abspath(i.filepath)) for i in bpy.data.images if i.filepath]; print('IMG',[i.filepath[-60:] for i in bpy.data.images][:3])
bpy.data.libraries.write('lib/trees.blend',set(keep),fake_user=True,path_remap='ABSOLUTE')
