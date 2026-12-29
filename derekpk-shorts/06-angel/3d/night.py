# night.py : the dark road through the mountains, with stars, head lights and the angel's light
from film import *
LANE=-1.9; MOUTH[0]=.07
def beams(car,k=1.):
    """head lights and tail lights for the night"""
    r=[]
    for q in (1,-1):
        l=bpy.data.lights.new('head','SPOT'); l.energy=2600*k; l.color=(1,.93,.80); l.spot_size=rad(58); l.spot_blend=.75; l.shadow_soft_size=.06; o=link(bpy.data.objects.new('head',l)); o.parent=car.body; o.location=(2.12,q*.62,.66); o.rotation_euler=V((1,0,-.075)).to_track_quat('-Z','Y').to_euler(); r.append(l)
        l=bpy.data.lights.new('tail','AREA'); l.energy=9*k; l.color=(1,.05,.02); l.size=.25; o=link(bpy.data.objects.new('tail',l)); o.parent=car.body; o.location=(-2.12,q*.62,.88); o.rotation_euler=V((-1,0,-.25)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
    lamp=mat('headglow',(1,1,1),.2,Emission_Color=(1,.93,.80,1),Emission_Strength=38)
    for q in (1,-1): bpy.ops.mesh.primitive_uv_sphere_add(radius=.052,segments=20,ring_count=10); o=bpy.context.object; o.scale=(.4,1.1,.7); o.parent=car.body; o.location=(1.945,q*.635,.675); o.data.materials.append(lamp)
    return r
def env(x0,x1,seed=61,stars=1.,dens=.75,strength=1.,skip=None):
    reset('night_sky',.040*strength,rad(150),((-.45,.62,.64),.30*strength,(.45,.62,1.),1.5)); w=bpy.context.scene.world; N,L=w.node_tree.nodes,w.node_tree.links
    ground(x0,x1); m=bpy.data.materials['road']; p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED' and n.inputs['Roughness'].is_linked and n.inputs['Roughness'].links[0].from_node.type=='MAP_RANGE'); ro=p.inputs['Roughness'].links[0].from_node; ro.inputs[3].default_value=.42; ro.inputs[4].default_value=.58          # smooth patches mirrored the night sky: the road looked like black water
    forest(x0,x1,seed=seed,near=8.8,dens=dens,far=46,skip=skip); mountains(x0-900,x1+1500,haze=(.006,.010,.022),hz=.55,h=300); flakes(x0,x1,n=int((x1-x0)*34),h=8,w=9)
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
    def f(k,col=None):          # very weak gold looks brown: a faint glow is a cool white, it turns to gold when it gets strong
        g=sm(k/.45); col=col or tuple(lp(u,v,g) for u,v in zip((.84,.92,1.),(1,.72,.38)))
        p.inputs['Emission Strength'].default_value=k; p.inputs['Emission Strength'].keyframe_insert('default_value',frame=F[0])
        if src: mx.inputs[7].default_value=(*col,1); mx.inputs[7].keyframe_insert('default_value',frame=F[0])
    return f
def snowball(r=2.7,name='ball'):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=r); o=bpy.context.object
    for v in o.data.vertices: q=v.co.normalized(); v.co=q*r*(1+.05*noise.noise(q*3)+.03*noise.noise(q*8)+.012*noise.noise(q*22))
    o.data.shade_smooth(); m=mat(name,(.86,.89,.95),.75); N,L=nodes(m); bu=N.new('ShaderNodeBump'); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=5; nt.inputs['Detail'].default_value=8; tc=N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'],nt.inputs['Vector']); L.new(nt.outputs[0],bu.inputs['Height']); bu.inputs['Strength'].default_value=.6; bu.inputs['Distance'].default_value=.12; L.new(bu.outputs[0],bsdf(m).inputs['Normal']); o.data.materials.append(m); return o
def rock(m,r=.62,seed=0): return meteor(r*1.25,m,800+seed)
class Aurora:
    """northern lights: a few long curtains in the sky that wave slowly"""
    def __init__(s,x,y=0,dist=1500.,n=3,power=1.,az=(-2.6,2.6)):
        m=bpy.data.materials.new('aurora'); m.use_nodes=True; N,L=nodes(m); N.clear(); s.m=m; ou=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); tr=N.new('ShaderNodeBsdfTransparent'); ad=N.new('ShaderNodeAddShader'); L.new(tr.outputs[0],ad.inputs[0]); L.new(em.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],ou.inputs[0]); uv=N.new('ShaderNodeUVMap'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0],sp.inputs[0]); s.v=N.new('ShaderNodeValue'); cb=N.new('ShaderNodeCombineXYZ'); L.new(sp.outputs[0],cb.inputs[0]); L.new(s.v.outputs[0],cb.inputs[1])
        a=N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=46.; a.inputs['Detail'].default_value=5; a.inputs['Roughness'].default_value=.6; L.new(cb.outputs[0],a.inputs['Vector']); b=N.new('ShaderNodeTexNoise'); b.inputs['Scale'].default_value=5.; b.inputs['Detail'].default_value=2; L.new(cb.outputs[0],b.inputs['Vector'])
        def mth(op,x,y=None,cl_=False):
            n=N.new('ShaderNodeMath'); n.operation=op; n.use_clamp=cl_
            for i,v in enumerate((x,y)):
                if v is None: continue
                if isinstance(v,(int,float)): n.inputs[i].default_value=v
                else: L.new(v,n.inputs[i])
            return n.outputs[0]
        up=sp.outputs[1]; fade=mth('MULTIPLY',mth('MULTIPLY',up,14.,True),mth('POWER',mth('SUBTRACT',1.,up,True),mth('ADD',1.3,mth('MULTIPLY',a.outputs[0],2.4)))); br=mth('MULTIPLY',mth('SUBTRACT',mth('MULTIPLY',b.outputs[0],2.6),.85,True),mth('ADD',.35,mth('MULTIPLY',a.outputs[0],1.3))); end=mth('MULTIPLY',mth('MULTIPLY',sp.outputs[0],6.,True),mth('MULTIPLY',mth('SUBTRACT',1.,sp.outputs[0]),6.,True)); L.new(mth('MULTIPLY',mth('MULTIPLY',mth('MULTIPLY',fade,br),end),.62*power),em.inputs[1])
        r=N.new('ShaderNodeValToRGB'); L.new(up,r.inputs[0]); r.color_ramp.elements[0].position=.05; r.color_ramp.elements[0].color=(.08,1,.42,1); r.color_ramp.elements[1].position=.75; r.color_ramp.elements[1].color=(.45,.10,.85,1); L.new(r.outputs[0],em.inputs[0]); s.o=[]; R=random.Random(5)
        for i in range(n):
            a0=az[0]+(az[1]-az[0])*(i+.15)/n; a1=a0+(az[1]-az[0])/n*1.25; K=160; v=[]; f=[]; uvs=[]
            for j in range(K+1): u=j/K; an=a0+(a1-a0)*u; d=dist*(1+.22*math.sin(u*9+i*2)+.10*math.sin(u*23+i)); h0=dist*(.20+.05*math.sin(u*5+i)); h1=h0+dist*(.42+.10*math.sin(u*7+i*3)); v+=[(d*math.cos(an),d*math.sin(an),h0),(d*1.05*math.cos(an),d*1.05*math.sin(an),h1)]; uvs+=[(u+i*.37,0),(u+i*.37,1)]
            f=[(2*j,2*j+2,2*j+3,2*j+1) for j in range(K)]; o=mesh('aurora',v,f,m); ul=o.data.uv_layers.new(name='UVMap'); 
            for l in o.data.loops: ul.data[l.index].uv=(uvs[l.vertex_index][0]%1.0 if False else uvs[l.vertex_index][0]-i*.37,uvs[l.vertex_index][1])
            o.location=(x,y,0); o.visible_shadow=False; o.visible_diffuse=False; s.o.append(o)
    def set(s,t,x): 
        s.v.outputs[0].default_value=t*.022; s.v.outputs[0].keyframe_insert('default_value',frame=F[0])
        for i,o in enumerate(s.o): place(o,(x,0,0),rz(.012*math.sin(t*.35+i*2)))
