# touch.py : where is the underside of a heavy thing? His palms (and feet) must lie on it, not next to it in the empty air
from kit import *
class Under:
    """many points on the skin of a model, in its own space; low(...) = height of its underside over a spot on the ground"""
    def __init__(s,h,n=140000,seed=1):
        bpy.context.view_layer.update(); I=h.matrix_world.inverted(); T=[]; g=np.random.default_rng(seed)
        for o in [o for o in h.children_recursive if o.type=='MESH' and len(o.data.polygons)]:
            M=np.array(I@o.matrix_world); v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; o.data.calc_loop_triangles(); t=np.empty(len(o.data.loop_triangles)*3,np.int32); o.data.loop_triangles.foreach_get('vertices',t); T.append(v[t.reshape(-1,3)])
        T=np.concatenate(T); a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); k=g.choice(len(T),n,p=a/a.sum()); u=g.random((n,2)); f=u.sum(1)>1; u[f]=1-u[f]; T=T[k]; s.P=T[:,0]+(T[:,1]-T[:,0])*u[:,:1]+(T[:,2]-T[:,0])*u[:,1:]
    def low(s,p,R,x,y,r=.13):
        W=s.P@np.array(R).T+np.array(p); m=(abs(W[:,0]-x)<r)&(abs(W[:,1]-y)<r); return float(np.percentile(W[m,2],4)) if m.sum()>3 else None
    def soft(s,pose,t,x,y,w=.05,r=.13,none=None):
        """the same, averaged over a short time (edges that rush by would make the hands jump). pose(t)->(place,turn); x,y: functions of time"""
        z=[]; g=[]
        for d in (-2,-1,0,1,2):
            q=t+d*w/2; p,R=pose(q); l=s.low(p,R,x(q),y(q),r)
            if l is not None: z.append(l); g.append(math.exp(-d*d/2.))
        return sum(a*b for a,b in zip(z,g))/sum(g) if z else none

def skinray(obs,ps,d,wide=.05):
    """where rays from the places ps in the direction d really hit the moving, bent animal at this very keyframe -> [(point, normal) or None]"""
    from mathutils.bvhtree import BVHTree
    from kit import F
    bpy.context.scene.frame_set(int(F[0])); dg=bpy.context.evaluated_depsgraph_get(); d=V(d).normalized(); r=[None]*len(ps); u=d.cross(V((0,0,1)) if abs(d.z)<.9 else V((1,0,0))).normalized(); w=d.cross(u)
    for o in obs:
        if o.type!='MESH' or not o.data.polygons: continue
        e=o.evaluated_get(dg); M=e.matrix_world; I=M.inverted(); T=BVHTree.FromObject(o,dg)
        for k,p in enumerate(ps):
            for a,b in ((0,0),(wide,0),(-wide,0),(0,wide),(0,-wide)):
                q=T.ray_cast(I@(V(p)+u*a+w*b),(I.to_3x3()@d).normalized()); 
                if q[0] is None: continue
                h=M@q[0]; s=(h-V(p)).dot(d)
                if r[k] is None or s<r[k][0]: r[k]=(s,h,(M.to_3x3()@q[1]).normalized())
    return [None if x is None else (V(p)+d*x[0],x[2]) for p,x in zip(ps,r)]
