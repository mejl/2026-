# lash.py : real eyelashes. Without them a closed eye looks like an empty oval. Every hair grows from the edge of the upper eyelid and follows it: open = forward and up, closed = forward and down
import bpy,math,numpy as np
from mathutils import Vector as V
EDGE=[(1120.4,576.4),(1125.,566.7),(1143.4,559.5),(1169.1,559.1),(1186.1,561.4),(1200.2,566.8),(1218.8,582.5)]     # the front edge of the left upper eyelid in the skin picture (2048), the right one is the mirror image
def lashes(o,n=60,L=.0084,wd=.000105,col=(.055,.032,.020,1),seed=3):
    d=o.data; K=d.shape_keys.key_blocks; uv=np.empty(len(d.loops)*2,np.float32); d.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)*(2048,-2048)+(0,2048); lv=np.empty(len(d.loops),int); d.loops.foreach_get('vertex_index',lv)
    M=np.array(o.matrix_world); R,T=M[:3,:3],M[:3,3]; Ri=np.linalg.inv(R); W=lambda c:c@R.T+T; Lc=lambda c:(c-T)@Ri.T; co={}
    for k in K: a=np.empty(len(d.vertices)*3,np.float32); k.data.foreach_get('co',a); co[k.name]=a.reshape(-1,3).astype(float)
    b0=W(co[K[0].name]); g=np.random.default_rng(seed); X={k.name:[] for k in K}; F_=[]; G_=[]; ei=[i for i,m in enumerate(d.materials) if m and 'head' in m.name.lower()]
    for side in (1,-1):
        ix=[]
        for x,y in EDGE:
            x=x if side>0 else 2049-x; q=np.hypot(uv[:,0]-x,uv[:,1]-y); c=lv[np.argsort(q)[:12]]; c=[j for j in dict.fromkeys(c) if .0<b0[j,1]*side<.07 and b0[j,0]>.08 and b0[j,2]>1.4*0]; j=c[0]
            if q.min()>5: return False
            ix.append(j)
        P0=b0[ix]; s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P0,axis=0),axis=1))]; s_/=s_[-1]; cy=P0[:,1].mean(); hw=abs(P0[:,1]-cy).max()
        for h in range(n):
            u=.05+.92*(h+g.uniform(-.4,.4))/(n-1); u=min(max(u,.03),.985); i=min(np.searchsorted(s_,u,side='right')-1,len(ix)-2); f=(u-s_[i])/(s_[i+1]-s_[i]); ip=lambda A:A[ix[i]]*(1-f)+A[ix[i+1]]*f; r0=ip(b0); fan=(r0[1]-cy)/hw*side; fan_=fan*.55+g.normal()*.10; l=L*(.62+.38*math.sin(math.pi*min(1,max(0,.18+.70*u))))*g.uniform(.78,1.08); up=g.normal()*.09
            def hair(root,closed):
                """7 points: 3 at the root, 3 in the middle, the tip"""
                a=V((.86,fan_*side,-.22+up)) if not closed else V((.74,fan_*.8*side,-.62+up)); b=V((.62,fan_*1.1*side,.62+up)) if not closed else V((.92,fan_*1.0*side,-.16+up)); a.normalize(); b.normalize(); m=V(root)+a*l*.5; tip=m+b*l*.52; q=a.cross(V((0,0,1))).normalized(); z=q.cross(a); c=[]
                for p,w in ((V(root)-a*.0006,wd),(m,wd*.72)): c+=[tuple(p+q*(w*math.cos(t))+z*(w*math.sin(t))) for t in (0,2.094,4.189)]
                return np.array(c+[tuple(tip)])
            H0,H1=hair(r0,False),None; B=len(X[K[0].name]); 
            for k in K:
                rk=W(ip(co[k.name])[None])[0]; mv=rk-r0; e=H0+mv
                if 'link' in k.name:                                                  # a blink: also turn the hairs downward, as far as the lid has gone down here
                    H1=hair(rk,True); q=min(1,np.linalg.norm(mv)/.0035); e=e*(1-q)+H1*q
                X[k.name]+=list(e)
            F_+=[(B+a,B+(a+1)%3,B+3+(a+1)%3,B+3+a) for a in range(3)]+[(B+3+a,B+3+(a+1)%3,B+6) for a in range(3)]; G_.append((ix[i] if f<.5 else ix[i+1],range(B,B+7)))
    me=bpy.data.meshes.new('lash'); me.from_pydata([tuple(p) for p in Lc(np.array(X[K[0].name]))],[],F_); me.uv_layers.new(name=d.uv_layers[0].name); l=bpy.data.objects.new('lash',me); [c.objects.link(l) for c in o.users_collection]; l.parent=o.parent; l.matrix_parent_inverse=o.matrix_parent_inverse.copy(); l.matrix_basis=o.matrix_basis.copy()
    m=bpy.data.materials.new('lash'); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=col; p.inputs['Roughness'].default_value=.55; p.inputs['Specular IOR Level'].default_value=.25; me.materials.append(m)
    for k in K: s=l.shape_key_add(name=k.name,from_mix=False); s.data.foreach_set('co',Lc(np.array(X[k.name])).astype(np.float32).ravel())
    for v,r in G_:
        for e in d.vertices[v].groups: nm=o.vertex_groups[e.group].name; (l.vertex_groups.get(nm) or l.vertex_groups.new(name=nm)).add(list(r),e.weight,'REPLACE')
    nk=len(K); bpy.context.view_layer.update(); a=dict(object=o,active_object=o,selected_objects=[o,l],selected_editable_objects=[o,l])
    with bpy.context.temp_override(**a): bpy.ops.object.join()
    assert len(o.data.shape_keys.key_blocks)==nk; return True
