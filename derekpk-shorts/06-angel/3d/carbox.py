# carbox.py <set> [shots or all] [step] : does anything go THROUGH the car? Goes through the film picture by picture (without rendering) and counts how much of each thing is inside the car
import sys,importlib,math,os,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
name=sys.argv[1]; which=sys.argv[2] if len(sys.argv)>2 else 'all'; step=int(sys.argv[3]) if len(sys.argv)>3 else 2; sys.argv=['x','t/none',which,str(step),'64','36','1']
import film; from film import *
M=importlib.import_module(name); f2s,s2f=(getattr(M,'TIME',None) or (lambda t:t,lambda t:t))[:2]; CUTS=M.CUTS
sel=[i for i in range(len(CUTS)) if ('film' in CUTS[i].k)==(which=='mem')] if which in('all','mem') else [int(x) for x in which.split(',')]
film.REP[0]=which=='mem'; M.build(); car=getattr(M,'car',None); R=np.random.default_rng(1); S={}; HIT={}
def pts(o,ev):
    k=(o.data.name,o.type); arm=any(m.type=='ARMATURE' for m in o.modifiers)
    if not arm and k in S: return S[k]
    e=o.evaluated_get(ev) if arm else o; me=e.to_mesh() if arm else o.data; n=len(me.vertices); v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)
    me.calc_loop_triangles(); t=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',t); t=t.reshape(-1,3)
    if len(t):
        a,b,c=v[t[:,0]],v[t[:,1]],v[t[:,2]]; ar=np.linalg.norm(np.cross(b-a,c-a),axis=1)+1e-12; i=R.choice(len(t),6000,p=ar/ar.sum()); u=R.random((6000,2)); f=u.sum(1)>1; u[f]=1-u[f]; v=a[i]+(b[i]-a[i])*u[:,:1]+(c[i]-a[i])*u[:,1:]
    if arm: e.to_mesh_clear()
    else: S[k]=v
    return v
def top(o):
    while o.parent: o=o.parent
    return o
for i in sel:
    c=CUTS[i]; fa,fb=c.k.get('film') or (s2f(c.a),s2f(c.b))
    for f in range(math.ceil(fa*FPS-1e-6),math.ceil(fb*FPS-1e-6),step):
        F[0]=f+i*4+10; RT[0]=f/FPS; t=f/FPS if 'film' in c.k else f2s(f/FPS); q=c.warp(f/FPS) if 'film' in c.k else c.warp(t); M.pose(q,c,t); bpy.context.view_layer.update(); ev=bpy.context.evaluated_depsgraph_get(); inv=np.array(car.body.matrix_world.inverted())
        for o in bpy.context.scene.objects:
            if o.type!='MESH' or o.hide_render or o.name.startswith(('puff','prius','seat','plate')) or not len(o.data.vertices): continue
            m=inv@np.array(o.matrix_world); sc=np.abs(np.linalg.det(m[:3,:3]))**(1/3)
            if sc<.004: continue
            B=np.array([tuple(x) for x in o.bound_box])@m[:3,:3].T+m[:3,3]
            if not any(md.type=='ARMATURE' for md in o.modifiers) and ((B.max(0)<(-2.05,-.78,.45)).any() or (B.min(0)>(2.05,.78,1.38)).any()): continue
            if len(o.data.vertices)>400000 and o.name[:4] in('grou','fiel','snow'): continue
            p=pts(o,ev)@m[:3,:3].T+m[:3,3]; x,y,z=p.T; roof=1.40-.16*np.clip(np.abs(x+.25)-.75,0,3)**1.5*1.9; k=(abs(x)<2.0)&(abs(y)<.74)&(z>.45)&(z<roof); n=int(k.sum())
            tn=top(o).name
            if tn in('car','driver') or tn.startswith(('float','beam','angel')) or (tn.startswith('chunk') and not c.k.get('inside')): continue        # belongs in the car, is light, or is a tiny splinter seen from outside
            if n>2: HIT.setdefault((i,top(o).name+' / '+o.name),[]).append((f,n))
for (i,n),L in sorted(HIT.items()):
    tot=len(range(math.ceil((CUTS[i].k.get('film') or (s2f(CUTS[i].a),0))[0]*FPS),math.ceil((CUTS[i].k.get('film') or (0,s2f(CUTS[i].b)))[1]*FPS),step)); print('HIT shot',i,n,'| pictures',len(L),'of',tot,'| %.2f - %.2f s'%(L[0][0]/30,L[-1][0]/30),'| most',max(L,key=lambda q:q[1]),flush=True)
print('done',name,which)
