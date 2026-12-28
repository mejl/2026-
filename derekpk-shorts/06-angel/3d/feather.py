# feather.py : one single feather for a close-up, every barb is a thin ribbon of its own
from kit import *
GLOW=.24                                                               # it comes from an angel: a little light of its own
def feather(L=.24,seed=3,n=300,name='onefeather',col=(1,.93,.84),shaft=(.80,.58,.32),glow=None):
    """lies along X (quill at -X, tip at +X), upper side +Z"""
    R=np.random.default_rng(seed); v=[]; f=[]
    sp=lambda u:np.array((L*(u-.5),.030*L*math.sin(u*pi*1.1),L*(.13*math.sin(pi*u)-.03*u))); tg=lambda u:(lambda d:d/np.linalg.norm(d))(sp(u+.01)-sp(u-.01))
    K=40                                                                    # the shaft: a thin tube that gets thinner
    for k in range(K+1):
        u=k/K; r=L*(.0082*(1-u)**.8+.0008); c=sp(u); v+=[tuple(c+np.array((0,math.cos(a)*r,math.sin(a)*r*.8))) for a in np.linspace(0,2*pi,7)[:-1]]
        if k<K: f+=[(6*k+j,6*k+(j+1)%6,6*k+6+(j+1)%6,6*k+6+j) for j in range(6)]
    ns_=len(f)
    def ribbon(P,w,up):
        b=len(v); m=len(P)
        for i,p in enumerate(P):
            t=P[min(i+1,m-1)]-P[max(i-1,0)]; s=np.cross(t,up); s=s/(np.linalg.norm(s)+1e-9)*w*(1-.75*(i/(m-1))**2); v.extend((tuple(p-s),tuple(p+s)))
            if i<m-1: f.append((b+2*i,b+2*i+1,b+2*i+3,b+2*i+2))
    for side in (1,-1):
        split=sorted(R.uniform(.25,.95,5)); off=R.uniform(-.10,.10,6)
        for i in range(n):
            u=.13+.865*i/(n-1); W=L*(.150 if side>0 else .095)*min(1,((u-.10)/.12))**.6*(1-max(0,(u-.80)/.205)**2.4)**.6; g=sum(u>q for q in split); an=rad(38)+.32*(u-.5)+off[g]*.8+R.normal(0,.012)+max(0,u-.86)*3.2; T_=tg(u); S=np.array((0,side,0.)); Z=np.cross(T_,S)*side; W=max(W,L*.012)*R.uniform(.94,1.03); fl=cl((.24-u)/.12); P=[]
            for k in range(8):
                q=k/7; a=an+.55*q; d=np.array(T_)*math.sin(a)*.95+S*math.cos(a); p=(P[-1] if P else sp(u))+d*W/7+Z*(-.05*W*q)+R.normal(0,1,3)*W*(.002+.075*fl); P.append(p)
            ribbon([sp(u)]+P,L*.0034*300/n*(1-.55*fl),Z)
    for i in range(int(120*min(1,n/300))):                                                      # soft down at the quill
        u=R.uniform(.09,.27); a=R.uniform(0,2*pi); d=np.array((R.uniform(-.2,.7),math.cos(a),math.sin(a)*.8)); p=sp(u); P=[p]; W=L*R.uniform(.05,.13)
        for k in range(9): d=d+R.normal(0,.33,3); d/=np.linalg.norm(d); p=p+d*W/9; P.append(p)
        ribbon(P,L*.0010,np.array((.3,.2,.9)))
    def material(nm,col,tr_,glow,var):
        m=bpy.data.materials.new(nm); m.use_nodes=True; N,Lk=nodes(m); N.clear(); o=N.new('ShaderNodeOutputMaterial'); g=N.new('ShaderNodeNewGeometry'); mr=N.new('ShaderNodeMapRange'); Lk.new(g.outputs['Random Per Island'],mr.inputs[0]); mr.inputs[3].default_value=1-var; mr.inputs[4].default_value=1+var*.25; cm=N.new('ShaderNodeMix'); cm.data_type='RGBA'; cm.blend_type='MULTIPLY'; cm.inputs['Factor'].default_value=1; cm.inputs[6].default_value=(*col,1); Lk.new(mr.outputs[0],cm.inputs[7])
        di=N.new('ShaderNodeBsdfDiffuse'); tr=N.new('ShaderNodeBsdfTranslucent'); mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=tr_; em=N.new('ShaderNodeEmission'); ad=N.new('ShaderNodeAddShader'); em.inputs[1].default_value=glow; [Lk.new(cm.outputs[2],q.inputs[0]) for q in (di,tr,em)]; Lk.new(di.outputs[0],mx.inputs[1]); Lk.new(tr.outputs[0],mx.inputs[2]); Lk.new(mx.outputs[0],ad.inputs[0]); Lk.new(em.outputs[0],ad.inputs[1]); Lk.new(ad.outputs[0],o.inputs[0]); return m
    o=mesh(name,v,f,material('barbs',col,.42,GLOW if glow is None else glow,.55),smooth=True); o.data.materials.append(material('shaft',shaft,.1,GLOW*.55 if glow is None else glow*.55,0)); mi=np.zeros(len(f),int); mi[:ns_]=1; o.data.polygons.foreach_set('material_index',mi); return o
