import bpy,glob,os,sys,math,time
from mathutils import Vector
R='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/'
def load(path):
    b=set(bpy.data.objects); n=path.split('/')[-1]; bpy.ops.import_scene.fbx(filepath=f'{R}{path}/Export/{n}_facial.fbx'); new=[o for o in bpy.data.objects if o not in b]; T=glob.glob(f'{R}{path}/Textures/*.tga')
    for o in new:
        if o.type!='MESH': continue
        for sl in o.material_slots:
            m=sl.material; k='head' if 'head' in m.name.lower() else 'opacity' if 'opac' in m.name.lower() else 'body'; f=lambda s:next((t for t in T if t.endswith(f'{k}_{s}.tga')),None); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); ou=nt.nodes.new('ShaderNodeOutputMaterial'); p=nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(p.outputs[0],ou.inputs[0])
            c=nt.nodes.new('ShaderNodeTexImage'); c.image=bpy.data.images.load(f('color')); nt.links.new(c.outputs[0],p.inputs['Base Color'])
            if k=='opacity': nt.links.new(c.outputs[1],p.inputs['Alpha'])
            if f('normal'): i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f('normal')); i.image.colorspace_settings.name='Non-Color'; q=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(i.outputs[0],q.inputs['Color']); nt.links.new(q.outputs[0],p.inputs['Normal'])
            p.inputs['Roughness'].default_value=.55 if k=='head' else .8; p.inputs['Specular IOR Level'].default_value=.35
            if k=='head': p.inputs['Subsurface Weight'].default_value=.12; p.inputs['Subsurface Radius'].default_value=(1,.3,.15); p.inputs['Subsurface Scale'].default_value=.008
    return new
