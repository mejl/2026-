# church.py : the little red wooden church with snow on the roofs and warm light in the windows
from kit import *
# windows and door found by looking at the model from four sides: side angle, pixel, width and height (model at 17 m)
WIN=[(0,342,335,.62,.98),(0,382,335,.62,.98),(0,429,335,.62,.98),(0,471,335,.62,.98),(pi/2,206,341,.66,.98),(pi/2,249,341,.66,.98),(pi/2,306,350,.45,.62),(pi,203,325,.42,.55),(pi,243,312,.5,.8),(pi,274,312,.5,.8),(-pi/2,391,282,.52,.42)]
DOOR=(-pi/2,390,336,.86,1.05)
def snowcap(h,lo=.60,hi=.74,only=None):
    # snow lies on everything that looks up
    for o in parts(h):
        for sl in o.material_slots:
            m=sl.material
            if m.get('snowed') or (only and only not in m.name): continue
            m['snowed']=1; N,L=nodes(m); p=bsdf(m); k=p.inputs['Base Color']; g=N.new('ShaderNodeNewGeometry'); z=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],z.inputs[0]); nt=N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value=1.3; nt.inputs['Detail'].default_value=6; L.new(g.outputs['Position'],nt.inputs['Vector']); ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; L.new(nt.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=.35; L.new(z.outputs[2],ad.inputs[2]); mr=N.new('ShaderNodeMapRange'); L.new(ad.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=lo; mr.inputs[2].default_value=hi; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(mr.outputs[0],mx.inputs['Factor']); mx.inputs[7].default_value=(.84,.88,.95,1)
            if k.is_linked: L.new(k.links[0].from_socket,mx.inputs[6])
            L.new(mx.outputs[2],k); p.inputs['Roughness'].default_value=.85
def church(size=36.,snow=1.,power=1.):
    """returns the root (door looks to -Y). The models own middle is at the root"""
    root=empty('church'); h=load('1f082eec',size=17.); up=V((0,0,5000)); h0=h.location.copy(); h.location=h0+up; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); sc=bpy.context.scene; hit_=[]
    def ray(a,px,py):
        c=V((24*math.cos(a),24*math.sin(a),6)); R=(V((0,0,6))-c).to_track_quat('-Z','Y'); d=R@V(((px-320)/640*36/30,-(py-240)/640*36/30,-1)); ok,p,n,_,_,_=sc.ray_cast(dg,c+up,d.normalized()); return p-up if ok else None
    for w in WIN+[DOOR]: hit_.append((w,ray(*w[:3])))
    h.location=h0; bpy.context.view_layer.update()
    glow=mat('winglow',(1,.6,.25),.4,Emission_Color=(1,.50,.16,1),Emission_Strength=7.*power); fr=mat('winframe',(.80,.79,.75),.6); dg_=mat('doorglow',(1,.6,.25),.4,Emission_Color=(1,.55,.20,1),Emission_Strength=9.*power); L_=[]
    for (a,px,py,w,hh),p in hit_:
        if p is None: continue
        n=V((math.cos(a),math.sin(a),0)); s=V((-math.sin(a),math.cos(a),0)); R=Matrix((n,s,(0,0,1))).transposed(); door=(a,px,py,w,hh)==DOOR
        def pc(nm,dims,off,m): o=box(nm,dims,(0,0,0),m); o.parent=root; o.matrix_world=Matrix.Translation(p+n*off[0]+s*off[1]+V((0,0,off[2])))@R.to_4x4(); return o
        pc('pane',(.02,w,hh),(.03,0,0),dg_ if door else glow)
        for q in (-1,1): pc('fr',(.05,.05,hh+.10),(.05,q*(w/2),0),fr); pc('fr',(.05,w+.10,.05),(.05,0,q*(hh/2)),fr)
        if not door:
            pc('fr',(.03,.028,hh),(.05,0,0),fr)
            for q in (-1/6,1/6): pc('fr',(.03,w,.022),(.05,0,q*hh),fr)
        l=bpy.data.lights.new('win','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=hh; l.color=(1,.56,.22); l.energy=(26. if not door else 60.)*power; o=link(bpy.data.objects.new('win',l)); o.visible_camera=False; o.parent=root; o.matrix_world=Matrix.Translation(p+n*.12)@V((n.x,n.y,-.35)).to_track_quat('-Z','Y').to_matrix().to_4x4(); L_.append(l)
    cr=mat('cross',(.90,.88,.80),.5,Emission_Color=(1,.88,.66,1),Emission_Strength=.22)                # a cross on top of the front gable: everybody sees that this is a church
    for dm,z in (((.075,.075,.80),.36),((.46,.075,.075),.48)): o=box('cross',dm,(0,0,0),cr); o.parent=root; o.location=(3.116,-.50,6.05+z)
    snowcap(h)
    h.location=h0; h.parent=root; root.scale=(size/17,)*3
    for l in L_: l.size*=size/17; l.size_y*=size/17
    root['k']=size/17; root['parts']=h['parts']; return root

LAND=3.0                                                            # the land under the church is never higher than this over its lowest point
def mound(root,ob,far=10.,x_free=None,lift=.02,top=False):
    """raises the snow around the church so that the piece of land it stands on has no edge. Returns the new height of the ground at (x,y)"""
    from scipy.ndimage import distance_transform_edt,gaussian_filter
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); trees_=[]; dg=bpy.context.evaluated_depsgraph_get()
    W=[]; P_=[]; n=0
    for o in parts(root):
        if len(o.data.vertices)<200: continue
        M=o.matrix_world; W+=[M@v.co for v in o.data.vertices]; P_+=[tuple(i+n for i in p.vertices) for p in o.data.polygons]; n+=len(o.data.vertices)
    T=BVHTree.FromPolygons(W,P_); A_=np.array([tuple(w) for w in W]); x0,y0=A_[:,0].min(),A_[:,1].min(); x1,y1=A_[:,0].max(),A_[:,1].max(); st=.6; pad=int(far*1.6/st)+2; nx=int((x1-x0)/st)+2*pad; ny=int((y1-y0)/st)+2*pad; X0,Y0=x0-pad*st,y0-pad*st; Z=np.full((nx,ny),np.nan)
    zmin=A_[:,2].min()
    for i in range(nx):
        for j in range(ny):
            x,y=X0+i*st,Y0+j*st; h=T.ray_cast(V((x,y,zmin-5)),V((0,0,1)))      # seen from below: the land itself, not the roofs
            if h[0] is not None and h[0].z<zmin+LAND+.75*top: Z[i,j]=h[0].z
    ok=~np.isnan(Z); din=distance_transform_edt(ok)*st; rim=ok&(din<=1.3)               # the upper side of the land along its edge (its dark side wall showed like the edge of a plate)
    for i,j in zip(*np.nonzero(rim)):
        h=T.ray_cast(V((X0+i*st,Y0+j*st,Z[i,j]+2.4)),V((0,0,-1)))
        if h[0] is not None: Z[i,j]=max(Z[i,j],h[0].z)
    deep=ok&~rim; _,(a_,b_)=distance_transform_edt(~rim,return_indices=True); Z[deep]=np.minimum(Z[deep],Z[a_,b_][deep]-np.clip((din[deep]-1.2)*.55,.0,1.2))
    Z-=.08*top; lift=max(lift,.17); print('church land',np.nanmin(Z),np.nanmax(Z),ok.sum()); d,(ii,jj)=distance_transform_edt(~ok,return_indices=True); E_=gaussian_filter(Z[ii,jj],1.2); k=np.clip(d*st/far,0,1); k=1-k*k*(3-2*k)
    def f(x,y):
        b=height(x,y); i,j=(x-X0)/st,(y-Y0)/st
        if not(0<=i<nx-1 and 0<=j<ny-1): return b
        a,c=int(i),int(j); u,v=i-a,j-c; g=lambda Q:(Q[a,c]*(1-u)+Q[a+1,c]*u)*(1-v)+(Q[a,c+1]*(1-u)+Q[a+1,c+1]*u)*v; w=g(k)
        if x_free is not None: w*=cl((x-x_free+8.5*sm((abs(y+1.9)-3.)/5.))/7.)
        return max(b,lp(b,g(E_)+lift,sm(w))) if w>0 else b
    for v in ob.data.vertices:
        w=ob.matrix_world@v.co
        if X0<w.x<X0+nx*st and Y0<w.y<Y0+ny*st: v.co.z+=f(w.x,w.y)-height(w.x,w.y)
    ob.data.update(); return f
