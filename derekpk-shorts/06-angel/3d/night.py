# night.py : the dark road through the mountains, with stars, head lights and the angel's light
from film import *
LANE=-1.9
def beams(car,k=1.):
    """head lights and tail lights for the night"""
    r=[]
    for q in (1,-1):
        l=bpy.data.lights.new('head','SPOT'); l.energy=2600*k; l.color=(1,.93,.80); l.spot_size=rad(58); l.spot_blend=.75; l.shadow_soft_size=.06; o=link(bpy.data.objects.new('head',l)); o.parent=car.body; o.location=(2.12,q*.62,.66); o.rotation_euler=V((1,0,-.075)).to_track_quat('-Z','Y').to_euler(); r.append(l)
        l=bpy.data.lights.new('tail','AREA'); l.energy=9*k; l.color=(1,.05,.02); l.size=.25; o=link(bpy.data.objects.new('tail',l)); o.parent=car.body; o.location=(-2.12,q*.62,.88); o.rotation_euler=V((-1,0,-.25)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
    lamp=mat('headglow',(1,1,1),.2,Emission_Color=(1,.93,.80,1),Emission_Strength=38)
    for q in (1,-1): bpy.ops.mesh.primitive_uv_sphere_add(radius=.052,segments=20,ring_count=10); o=bpy.context.object; o.scale=(.4,1.1,.7); o.parent=car.body; o.location=(1.945,q*.635,.675); o.data.materials.append(lamp)
    return r
def env(x0,x1,seed=61,stars=1.,dens=.75,strength=1.):
    reset('night_sky',.040*strength,rad(150),((-.45,.62,.64),.30*strength,(.45,.62,1.),1.5)); w=bpy.context.scene.world; N,L=w.node_tree.nodes,w.node_tree.links
    ground(x0,x1); forest(x0,x1,seed=seed,near=8.8,dens=dens,far=46); mountains(x0-900,x1+1500,haze=(.006,.010,.022),hz=.55,h=300); flakes(x0,x1,n=int((x1-x0)*34),h=8,w=9)
class Glow:
    """golden light that comes from the angel: lights the snow, the car and the trees"""
    def __init__(s):
        s.l=[]
        for n,sz in (('glow',.5),('fill',1.2)): l=bpy.data.lights.new(n,'POINT'); l.color=(1,.70,.34); l.shadow_soft_size=sz; o=link(bpy.data.objects.new(n,l)); o.visible_camera=False; o.visible_glossy=False; s.l.append((o,l))
        s.h=[]
    def set(s,p,k,k2=None):
        """p: where he is; k: strength in watt"""
        for (o,l),q,z in zip(s.l,(k,(k*.5 if k2 is None else k2)),(.9,3.2)): place(o,V(p)+V((-.2,0,z))); l.energy=q; l.keyframe_insert('energy',frame=F[0])
def shine(a,strength=0.):
    """the wings themselves begin to glow; returns the setter"""
    m=a.wg[0][0].children[0].data.materials[0]; p=bsdf(m); N,L=nodes(m); src=p.inputs['Base Color'].links[0].from_socket if p.inputs['Base Color'].is_linked else None
    if src: mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1; L.new(src,mx.inputs[6]); mx.inputs[7].default_value=(1,.72,.38,1); L.new(mx.outputs[2],p.inputs['Emission Color'])
    def f(k): p.inputs['Emission Strength'].default_value=k; p.inputs['Emission Strength'].keyframe_insert('default_value',frame=F[0])
    return f
