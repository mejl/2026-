# fine.py : round outlines. The free people models are made of rather large surfaces: zoomed in, lips, chin and fingers had straight, angular edges.
# Every surface is divided into four finer, curved ones when the picture is made. Normal smoothing makes everything thinner (lips, fingers, eyelids), so the points are moved outwards first: the smooth skin then goes exactly through the old points, in every face shape.
import bpy,numpy as np
def fine(o,steps=4,damp=.9):
    d=o.data; n=len(d.vertices); ne=len(d.edges); E=np.empty(ne*2,np.int32); d.edges.foreach_get('vertices',E); E=E.reshape(-1,2); nl=len(d.loops); LV=np.empty(nl,np.int32); d.loops.foreach_get('vertex_index',LV); LE=np.empty(nl,np.int32); d.loops.foreach_get('edge_index',LE); np_=len(d.polygons); tot=np.empty(np_,np.int32); d.polygons.foreach_get('loop_total',tot); PF=np.repeat(np.arange(np_),tot); mi=np.empty(np_,np.int32); d.polygons.foreach_get('material_index',mi)
    names=[(m.name.lower() if m else '') for m in d.materials]; hard=np.isin(mi,[i for i,x in enumerate(names) if x.startswith('lash') or 'opac' in x]); fc=np.bincount(LE,minlength=ne)          # lashes and hair cards stay as they are
    he=np.zeros(ne,bool); he[LE[hard[PF]]]=True; val=np.bincount(E.ravel(),minlength=n); nf=np.bincount(LV,minlength=n); stay=np.zeros(n,bool); stay[E[(fc!=2)|he].ravel()]=True; stay|=(val<3)|(val!=nf)
    if he.any(): c=d.attributes.get('crease_edge') or d.attributes.new('crease_edge','FLOAT','EDGE'); c.data.foreach_set('value',he.astype(np.float32)); vh=np.zeros(n,np.float32); vh[LV[hard[PF]]]=1; c=d.attributes.get('crease_vert') or d.attributes.new('crease_vert','FLOAT','POINT'); c.data.foreach_set('value',vh)
    def add(I,X,m): return np.stack([np.bincount(I,X[:,j],m) for j in range(3)],1)
    iv=1/np.maximum(val,1)[:,None]
    def limit(P):
        """where the smooth skin lies at every old point"""
        F=add(PF,P[LV],np_)/tot[:,None]; mid=(P[E[:,0]]+P[E[:,1]])/2; E1=(mid*2+add(LE,F[PF],ne))/4; Fa=add(LV,F[PF],n)*iv; Ma=(add(E[:,0],mid,n)+add(E[:,1],mid,n))*iv; V1=(Fa+2*Ma+(val[:,None]-3)*P)*iv
        S=add(E[:,0],E1,n)+add(E[:,1],E1,n); T=add(LV,F[PF],n); k=val[:,None]; return (k*k*V1+4*S+T)/(k*(k+5.))
    def solve(P0):
        P=P0.copy()
        for _ in range(steps): r=(P0-limit(P))*damp; r[stay]=0; P+=r
        return P
    K=d.shape_keys.key_blocks if d.shape_keys else [None]
    for k in K:
        src=k.data if k else d.vertices; a=np.empty(n*3,np.float32); src.foreach_get('co',a); src.foreach_set('co',solve(a.reshape(-1,3).astype(float)).astype(np.float32).ravel())
    if d.shape_keys: a=np.empty(n*3,np.float32); K[0].data.foreach_get('co',a); d.vertices.foreach_set('co',a)
    m=o.modifiers.new('fine','SUBSURF'); m.levels=0; m.render_levels=1; m.uv_smooth='NONE'; m.use_limit_surface=True; m.use_creases=True; m.use_custom_normals=False; d.update(); return n
