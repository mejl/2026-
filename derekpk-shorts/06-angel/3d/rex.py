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
            if k.is_linked: src=k.links[0].from_socket; hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.42; hs.inputs['Value'].default_value=.62; L.new(src,hs.inputs['Color']); mu=N.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs['Factor'].default_value=.75; L.new(hs.outputs[0],mu.inputs[6]); mu.inputs[7].default_value=(.80,.72,.50,1); L.new(mu.outputs[2],k)
            tc=N.new('ShaderNodeTexCoord'); vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=62; L.new(tc.outputs['UV'],vo.inputs['Vector']); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=24; nt.inputs['Detail'].default_value=6; L.new(tc.outputs['UV'],nt.inputs['Vector']); ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; L.new(nt.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=.8; L.new(vo.outputs[0],ad.inputs[2]); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.55; bu.inputs['Distance'].default_value=.05; L.new(ad.outputs[0],bu.inputs['Height'])
            nn=p.inputs['Normal']
            if nn.is_linked: L.new(nn.links[0].from_socket,bu.inputs['Normal'])
            L.new(bu.outputs[0],nn); p.inputs['Metallic'].default_value=0; [L.remove(l) for l in list(p.inputs['Metallic'].links)]; [L.remove(l) for l in list(p.inputs['Roughness'].links)]; p.inputs['Roughness'].default_value=.62
        s.eyes()
    def eyes(s):
        """wet amber eyes with a slit instead of the dull black balls of the scan. They sit on the eye bones"""
        o=parts(s.h)[0]; G={g.index:g.name for g in o.vertex_groups}; W=o.matrix_world; s.eye=[]
        m=mat('rexeye',(.02,.01,.004),.04,Coat_Weight=1.,Coat_Roughness=.01); N,L=nodes(m); a=N.new('ShaderNodeAttribute'); a.attribute_name='kol'; L.new(a.outputs[0],bsdf(m).inputs['Base Color']); L.new(a.outputs[0],bsdf(m).inputs['Emission Color']); bsdf(m).inputs['Emission Strength'].default_value=.10
        for sd in ('Left','Right'):
            b=s.pb[s.n.index(sd+'Eye')]; P=[W@v.co for v in o.data.vertices if (lambda q:q and G[q.group].endswith(b.name))(max(v.groups,key=lambda g:g.weight,default=None))]
            if len(P)<6: print('no eye',sd,len(P)); continue
            lo=V([min(p[i] for p in P) for i in range(3)]); hi=V([max(p[i] for p in P) for i in range(3)]); c=(lo+hi)/2; r=max(hi-lo)/2*1.02; q=1 if c.y>0 else -1; d0=V((.55,q*.83,-.05)).normalized(); up=V((0,0,1)); x_=up.cross(d0).normalized(); u_=d0.cross(x_); v=[];C=[];f=[]; nu,nv_=56,40; R=np.random.default_rng(4); ray=R.uniform(.55,1.25,nu)
            for j in range(nv_+1):
                for i in range(nu):
                    th=pi*j/nv_; ph=2*pi*i/nu; d=d0*math.cos(th)+(x_*math.cos(ph)+u_*math.sin(ph))*math.sin(th); v.append(tuple(c+d*r*(1.+.05*math.exp(-(th/.45)**2)))); px,py=math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph); slit=(px/.10)**2+(py/.50)**2
                    C.append((.003,.002,.001) if slit<1 and th<1.2 else tuple(np.array((.58,.27,.05))*ray[i]*(1.15-.55*th)) if th<.72 else (.05,.02,.006) if th<.86 else (.10,.075,.055))
            for j in range(nv_):
                for i in range(nu): f.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
            e_=mesh('rexeye',v,f,m,smooth=True); k=e_.data.color_attributes.new('kol','FLOAT_COLOR','POINT'); k.data.foreach_set('color',np.array([(*map(float,z),1) for z in C],np.float32).ravel()); e_.data.transform(s.arm.matrix_world.inverted()); e_.parent=s.arm; e_.parent_type='BONE'; e_.parent_bone=b.name; e_.matrix_parent_inverse=(b.bone.matrix_local@Matrix.Translation((0,b.bone.length,0))).inverted(); s.eye.append(e_); print('REX EYE',sd,[round(z,2) for z in c],round(r,3),len(P))
    def sample(s,a,f):
        # one running step (left+right) is 32 pictures, 64 with the tail; the resting pose plays forwards and backwards. Wrapping at 40 made the whole animal jerk once a second
        A=s.A[a]; n=len(A); f=f%64 if a=='run' else abs((f+n-1)%(2*n-2)-(n-1)) if a=='idle' else f%(n-1); i=min(int(f),n-2); k=f-i; x,y=A[i],A[(i+1)%n]; q0,q1=x[:,:4],y[:,:4].copy(); q1[(q0*q1).sum(1)<0]*=-1; r=x*(1-k)+y*k; r[:,:4]=q0*(1-k)+q1*k; return r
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
