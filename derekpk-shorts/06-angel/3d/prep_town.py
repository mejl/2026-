# old Dutch houses for the town: takes the house packs apart into single houses, repairs their broken normals, front towards -Y -> lib/town.blend (house_00 ...)
import bpy,bmesh,numpy as np,os,sys
from mathutils import Matrix,Vector as V
bpy.ops.wm.read_factory_settings(use_empty=True); res=[]
for u in ('43bcba64','b35bb99d'):
    b0=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'glb/{u}.glb'); bpy.context.view_layer.update(); O=[o for o in bpy.data.objects if o not in b0 and o.type=='MESH' and 'Icosphere' not in o.name]; B=[]
    for o in O:
        M=o.matrix_world.copy(); o.data=o.data.copy(); o.data.transform(M); o.parent=None; o.matrix_world=Matrix.Identity(4); a=np.array([v.co for v in o.data.vertices]); B.append((a.min(0),a.max(0)))
        for n in ('custom_normal','sharp_face','sharp_edge'):
            if n in o.data.attributes: o.data.attributes.remove(o.data.attributes[n])
        if o.data.has_custom_normals: bpy.context.view_layer.objects.active=o; bpy.ops.mesh.customdata_custom_splitnormals_clear()
    g=list(range(len(O)))
    def root(i):
        while g[i]!=i: i=g[i]
        return i
    for i in range(len(O)):
        for j in range(i):
            if all(B[i][0][k]<B[j][1][k]+.25 and B[j][0][k]<B[i][1][k]+.25 for k in range(3)): g[root(i)]=root(j)
    C={}
    for i,o in enumerate(O): C.setdefault(root(i),[]).append(i)
    for k,L in C.items():
        lo=np.min([B[i][0] for i in L],0); hi=np.max([B[i][1] for i in L],0); s=hi-lo
        if s[2]<5 or s[0]<4: continue
        bpy.ops.object.select_all(action='DESELECT'); [O[i].select_set(True) for i in L]; bpy.context.view_layer.objects.active=O[L[0]]; bpy.ops.object.join(); o=bpy.context.object; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b,verts=b.verts,dist=.002); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); o.data.shade_flat(); o.data.transform(Matrix.Translation((-(lo[0]+hi[0])/2,-lo[1],-lo[2]))); o.name=f'house_{len(res):02d}'; res.append(o); print('##',o.name,u,'at',lo.round(1),'size',s.round(1),len(o.data.polygons),[m.name for m in o.data.materials if m][:3])
for o in list(bpy.data.objects):
    if o not in res: bpy.data.objects.remove(o)
for m in bpy.data.materials:
    if m.node_tree:
        for n in m.node_tree.nodes:
            if n.type=='BSDF_PRINCIPLED': n.inputs['Metallic'].default_value=0; n.inputs['Roughness'].default_value=.8
bpy.ops.file.pack_all(); bpy.data.libraries.write(os.path.abspath('lib/town.blend'),set(res),fake_user=True)
# picture of all fronts
s=bpy.context.scene; x=0
for o in res: o.location=(x+o.dimensions.x/2,0,0); x+=o.dimensions.x+3
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=1.2; w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.95,1,1); c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=x/2; s.render.resolution_x=2000; s.render.resolution_y=int(2000*30/(x/2)); s.render.engine='CYCLES'; s.cycles.samples=6; s.cycles.use_denoising=True; s.render.image_settings.file_format='JPEG'; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o
for i in (0,1): o.location=(x*(.25+.5*i),-200,14); o.rotation_euler=(1.5708,0,0); c.clip_end=1000; s.render.filepath=os.path.abspath(f't/town{i}.jpg'); bpy.ops.render.render(write_still=True)
