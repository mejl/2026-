# rex.py : the T. rex. Runs, bites, roars, stands still - and folds its tiny arms in prayer
from kit import *
import kit
PA={'Arm':(-.5,-.25,0),'ForeArm':(-.5,-.6,0),'Hand':(-.2,-.2,0)}      # how the arms turn to pray: up/down, inwards, around
class Rex:
    def __init__(s,scale=4.2):
        s.h=load('38007d94',scale=scale,turn=pi/2,ground=False); s.arm=parts(s.h,'ARMATURE')[0]; s.pb=[b for b in s.arm.pose.bones]; s.n=[b.name.split('.')[0][3:] for b in s.pb]; s.A={}; sc=bpy.context.scene
        for tr in list(s.arm.animation_data.nla_tracks): s.arm.animation_data.nla_tracks.remove(tr)
        for a in s.h['acts']:
            ac=bpy.data.actions[a]; s.arm.animation_data.action=ac
            if hasattr(s.arm.animation_data,'action_slot') and ac.slots: s.arm.animation_data.action_slot=ac.slots[0]
            f0,f1=ac.frame_range; L=[]
            for f in range(int(f0),int(f1)+1): sc.frame_set(f); L.append(np.array([[*b.rotation_quaternion,*b.location] for b in s.pb]))
            s.A[a.split('.')[0]]=np.array(L)
        s.arm.animation_data.action=None; s.arm.animation_data_clear(); s.last=None
        for b in s.pb: b.rotation_mode='QUATERNION'
        # stand with the feet on z=0, hips over the origin (measured in the standing pose)
        for b,q in zip(s.pb,s.A['idle'][0]): b.rotation_quaternion=Quaternion(q[:4]); b.location=q[4:]
        bpy.context.view_layer.update(); W=s.arm.matrix_world; z=min((W@b.matrix).to_translation().z for b in s.pb if 'Foot' in b.name or 'Ball' in b.name)-.10*scale/4.2; hip=(W@s.pb[1].matrix).to_translation(); i=s.h.children[0]; i.matrix_local=Matrix.Translation((-hip.x,-hip.y,-z))@i.matrix_local; bpy.context.view_layer.update(); s.lip=(s.arm.matrix_world@s.pb[s.n.index('LeftInnerLip')].matrix).to_translation(); s.lip.y=0; s.reach=(s.arm.matrix_world@s.pb[s.n.index('LeftInnerLip')].matrix).to_translation()
        # which local axis of each bone is the sideways one (= nodding up and down)
        s.R0=[(b.bone.matrix_local.to_3x3()) for b in s.pb]; W=s.arm.matrix_world.to_3x3().normalized(); s.side=[(r.transposed()@(W.transposed()@V((0,1,0)))).normalized() for r in s.R0]; s.up=[(r.transposed()@(W.transposed()@V((0,0,1)))).normalized() for r in s.R0]; s.fw=[(r.transposed()@(W.transposed()@V((1,0,0)))).normalized() for r in s.R0]
        for m in {sl.material for o in parts(s.h) for sl in o.material_slots if sl.material}:
            N,L=nodes(m); p=bsdf(m); k=p.inputs['Base Color']
            for q in ('Alpha',):
                for l in list(p.inputs[q].links): L.remove(l)
                p.inputs[q].default_value=1
            if k.is_linked: src=k.links[0].from_socket; hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.42; hs.inputs['Value'].default_value=.50; L.new(src,hs.inputs['Color']); mu=N.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs['Factor'].default_value=.75; L.new(hs.outputs[0],mu.inputs[6]); mu.inputs[7].default_value=(.80,.72,.50,1); L.new(mu.outputs[2],k)
            tc=N.new('ShaderNodeTexCoord'); vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=62; L.new(tc.outputs['UV'],vo.inputs['Vector']); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=24; nt.inputs['Detail'].default_value=6; L.new(tc.outputs['UV'],nt.inputs['Vector']); ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; L.new(nt.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=.8; L.new(vo.outputs[0],ad.inputs[2]); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.55; bu.inputs['Distance'].default_value=.05; L.new(ad.outputs[0],bu.inputs['Height'])
            nn=p.inputs['Normal']
            if nn.is_linked: L.new(nn.links[0].from_socket,bu.inputs['Normal'])
            L.new(bu.outputs[0],nn); p.inputs['Metallic'].default_value=0; [L.remove(l) for l in list(p.inputs['Metallic'].links)]; [L.remove(l) for l in list(p.inputs['Roughness'].links)]; p.inputs['Roughness'].default_value=.62
    def sample(s,a,f):
        A=s.A[a]; n=len(A); f=f%(n-1); i=int(f); k=f-i; x,y=A[i],A[(i+1)%n]; q0,q1=x[:,:4],y[:,:4].copy(); q1[(q0*q1).sum(1)<0]*=-1; r=x*(1-k)+y*k; r[:,:4]=q0*(1-k)+q1*k; return r
    def set(s,t,p,R,mix,jaw=0.,nod={},yaw={},pray=0.,tail=.0,lid=0.):
        """mix: [(action,frame,weight)], jaw: extra open, nod/yaw: {bone: extra turn down(+)/left(+)}, pray: 0..1 tiny arms together, lid: eyes closed"""
        place(s.h,p,R); tot=sum(w for _,_,w in mix); r=None
        for a,f,w in mix:
            if w<=0: continue
            q=s.sample(a,f); 
            if r is None: r=q*w; ref=q
            else: q=q.copy(); q[(ref[:,:4]*q[:,:4]).sum(1)<0,:4]*=-1; r=r+q*w
        r/=tot
        for i,(b,n) in enumerate(zip(s.pb,s.n)):
            ro=0; q=Quaternion(r[i,:4]).normalized(); a=nod.get(n,0); y=yaw.get(n,0)
            if n=='Jaw': a+=jaw
            if n.startswith('Tail') and tail: y+=tail*math.sin(t*2.4-int(n[-1])*.55)*.16
            if pray and n[-3:] in ('Arm','and') and n[:4] in('Left','Righ'):
                L_=1 if n[0]=='L' else -1; k=n.replace('Left','').replace('Right',''); a+=PA[k][0]*pray if k in PA else 0; y+=PA[k][1]*pray*L_ if k in PA else 0; ro=PA[k][2]*pray*L_ if k in PA else 0
            if lid and 'UpperEyeLid' in n: a+=lid*1.0
            if lid and 'LowerEyeLid' in n: a-=lid*.4
            if a: q=q@Quaternion(s.side[i],-a) if False else q@Quaternion(s.side[i],a)
            if y: q=q@Quaternion(s.up[i],y)
            if ro: q=q@Quaternion(s.fw[i],ro)
            if s.last and s.last[i].dot(q)<0: q=-q
            r[i,:4]=q; b.rotation_quaternion=q; b.location=r[i,4:]; b.keyframe_insert('rotation_quaternion',frame=F[0]); b.keyframe_insert('location',frame=F[0])
        s.last=[Quaternion(r[i,:4]) for i in range(len(s.pb))]
