# one front seat for the Prius: front = +X, standing on z=0. Run once in the ASSETS folder -> lib/seat.blend
import bpy,math,bmesh
from mathutils import Matrix,Vector
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='glb/b9ac688d.glb'); bpy.context.view_layer.update(); bm=bmesh.new(); mats=[]
for n in ('Object_4','Object_5'):
    o=next(q for q in bpy.data.objects if q.name.split('.')[0]==n); d=o.data.copy(); d.transform(o.matrix_world); i=len(mats); mats.append(o.material_slots[0].material); k=len(bm.faces); bm.from_mesh(d); bm.faces.ensure_lookup_table(); [setattr(f,'material_index',i) for f in bm.faces[k:]]
P=[v.co for v in bm.verts]; hi=[p.y for p in P if p.z>9]; lo=[p.y for p in P if p.z<5]; back=1 if sum(hi)/len(hi)>sum(lo)/len(lo) else -1; print('BACK is y',back); c=Vector((sum((min(p.x for p in P),max(p.x for p in P)))/2,sum((min(p.y for p in P),max(p.y for p in P)))/2,min(p.z for p in P)))
bm.transform(Matrix.Rotation(math.pi/2*(1 if back>0 else -1),4,'Z')@Matrix.Scale(.130,4)@Matrix.Translation(-c)); m=bpy.data.meshes.new('seat'); bm.to_mesh(m); [m.materials.append(x) for x in mats]; o=bpy.data.objects.new('seat',m); P=[v.co for v in m.vertices]; print('SEAT',[[round(f(p[i] for p in P),2) for i in range(3)] for f in (min,max)],[x.name for x in mats],[[n.type for n in x.node_tree.nodes] for x in mats]); bpy.data.libraries.write('lib/seat.blend',{o},fake_user=True)
