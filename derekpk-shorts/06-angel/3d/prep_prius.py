# makes the white Prius ready for filming: front = +X, left = +Y, 4.46 m long, wheels apart, real paint, clear glass. Run once in the ASSETS folder -> lib/prius.blend
import bpy,math,bmesh,collections
from mathutils import Vector,Matrix
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='glb/aa599d49.glb'); bpy.context.view_layer.update(); K=4.46/8.04; T=Matrix.Rotation(math.pi,4,'Z')@Matrix.Scale(K,4)@Matrix.Translation((0,0,.0)); sc=bpy.context.scene
def M(n,c,r=.5,m=0.,**k):
    q=bpy.data.materials.new('pr_'+n); q.use_nodes=True; p=q.node_tree.nodes['Principled BSDF'].inputs; p['Base Color'].default_value=(*c,1); p['Roughness'].default_value=r; p['Metallic'].default_value=m
    for a,v in k.items(): p[a.replace('_',' ')].default_value=v
    return q
paint=M('paint',(.80,.81,.82),.30,0,Coat_Weight=1.,Coat_Roughness=.02); black=M('black',(.012,.012,.013),.45); dark=M('dark',(.03,.03,.032),.6); seat=M('seat',(.13,.125,.12),.85,Sheen_Weight=.3); trim=M('trim',(.045,.045,.05),.55); grey=M('grey',(.22,.22,.23),.55); beige=M('lining',(.55,.54,.51),.9); chrome=M('chrome',(.8,.81,.84),.12,1.); alloy=M('alloy',(.62,.63,.66),.25,1.); rubber=M('rubber',(.014,.014,.015),.82); red=M('red',(.45,.004,.004),.25,Coat_Weight=1.); amber=M('amber',(.8,.25,.01),.3); logo=M('logo',(.30,.33,.38),.12,1.); carpet=M('carpet',(.03,.03,.033),.95); white=M('white',(.8,.8,.8),.4)
glass=M('glass',(.80,.90,.88),.0,0,Alpha=.06,IOR=1.5); lens=M('lens',(.95,.97,1),.02,0,Alpha=.18); tail=M('tail',(.35,.003,.003),.08,0,Coat_Weight=1.,Emission_Color=(1,.02,.01,1),Emission_Strength=.6); bulb=M('bulb',(1,1,1),.1,.0,Emission_Color=(1,.95,.85,1),Emission_Strength=6.)
G=collections.defaultdict(list); W=[(-2.43,-1.35),(-2.43,1.35),(2.52,-1.35),(2.52,1.35)]; kill=0
for o in [o for o in bpy.data.objects if o.type=='MESH']:
    d=o.data.copy(); d.transform(o.matrix_world)
    if 'custom_normal' in d.attributes: d.attributes.remove(d.attributes['custom_normal'])
    P=[v.co for v in d.vertices]; 
    if not P: continue
    lo=Vector([min(p[i] for p in P) for i in range(3)]); hi=Vector([max(p[i] for p in P) for i in range(3)]); c=(lo+hi)/2; s=hi-lo; m=o.material_slots[0].material.name.replace('dbl_','') if o.material_slots else ''; 
    w=next((i for i,(x,y) in enumerate(W) if abs(c.x-x)<.45 and abs(c.y-y)<.32 and c.z<.95 and s.x<1.35 and s.z<1.35 and s.y<.6),None); inside=abs(c.y)<1.2 and c.x>-2.0 and c.x<2.4 and s.x<4.4
    q={'boot_ok_002_ncl1_1':paint,'bonnet_ok_002':paint,'boot_ok_005_ncl1_3':trim,'boot_ok_001_ncl1_2':trim,'boot_ok_003_ncl1_5':black,'boot_ok_004':dark,'boot_ok_006_ncl1_3':chrome,'boot_ok_007':logo,'boot_ok01_001_ncl1_3':black,'bump_fro02_005':beige,'bump_fro02_002':black,'bump_fro02_004':amber,'door_lf_ok_001_ncl1_6':seat,'door_lf_ok_002_ncl1_1':black,'door_lf_ok_004_ncl1_3':white,'door_lf_ok_005_ncl1_6':red,'door_lf_ok_006_ncl1_3':dark,'interior_003_ncl1_2':seat,'mafrer_001_ncl1_4':red,'rear_lanp__001':red,'wheel_002_ncl1_1':rubber,'Belt_001':dark}.get(m,dark)
    if (c.x>3.6 or c.x<-3.8) and s.y<.4 and s.z<.3 and abs(c.y)<1.0 and (1.3<c.z<1.66 or .7<c.z<1.05) and m!='boot_ok_002_ncl1_1' and m!='boot_ok_006_ncl1_3' and s.x<.1: kill+=1; continue      # the rest of the German plate
    if m=='material_0':
        if s.x<.06 and s.y<.5 and s.z<.2 and len(P)>300 and c.z<1.7: kill+=1; continue      # the German number plate
        q=glass
        if c.x<-2.4 and c.z<1.8: q=lens
        if c.x>3.0 and c.z<2.05: q=tail
    if w is not None:
        q={'bump_fro02_005':alloy,'door_lf_ok_002_ncl1_1':alloy,'boot_ok_003_ncl1_5':alloy,'boot_ok_006_ncl1_3':alloy,'mafrer_001_ncl1_4':dark,'boot_ok_005_ncl1_3':alloy}.get(m,q)
        if m=='door_lf_ok_002_ncl1_1': q=alloy
    if any(k in o.name for k in ('004_ncl1_9.','006_ncl1_7.','dbl_door_lf_ok_002_ncl1_7.','dbl_door_lf_ok_003_ncl1_2.')) and abs(c.y+.64)<.1: w='S'      # the steering wheel is its own piece
    d.materials.clear(); d.materials.append(q); d.transform(T); G[(w,q.name)].append(d)
print('PLATE parts removed',kill)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
out=[]; ax=[]
for i,(x,y) in enumerate(W):
    r=next(d for (w,n),L in G.items() if w==i and n=='pr_rubber' for d in L); P=[v.co for v in r.vertices]; ax.append((sum((min(p[0] for p in P),max(p[0] for p in P)))/2,sum((min(p[1] for p in P),max(p[1] for p in P)))/2,sum((min(p[2] for p in P),max(p[2] for p in P)))/2,(max(p[2] for p in P)-min(p[2] for p in P))/2))
print('AXLES',[[round(v,3) for v in a] for a in ax])
for (w,n),L in G.items():
    bm=bmesh.new()
    for d in L: bm.from_mesh(d)
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0004); m=bpy.data.meshes.new(f'prius_{w}_{n}'); 
    if w=='S': bmesh.ops.translate(bm,verts=bm.verts,vec=(-.416,-.36,-.95))
    elif w is not None: bmesh.ops.translate(bm,verts=bm.verts,vec=-Vector(ax[w][:3]))
    if n!='pr_glass': bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bm.to_mesh(m); bm.free(); m.materials.append(bpy.data.materials[n]); m.shade_smooth(); m.set_sharp_from_angle(angle=math.radians(32)); o=bpy.data.objects.new(f'prius_{"B" if w is None else w}_{n}',m); sc.collection.objects.link(o); out.append(o)
P=[v.co for o in out if '_B_' in o.name for v in o.data.vertices]; print('SIZE',[round(max(p[i] for p in P)-min(p[i] for p in P),2) for i in range(3)],'low',round(min(p[2] for p in P),2),'objs',len(out),'faces',sum(len(o.data.polygons) for o in out))
bpy.data.libraries.write('lib/prius.blend',set(out)|{bulb},fake_user=True)
