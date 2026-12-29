import film
def hmeas(i,step=12):
    c=CUTS[i]; tm=globals().get('TIME'); f2=(tm[0] if tm else (lambda x:x)); s2=(tm[1] if tm else (lambda x:x)); isf='film' in c.k; fa,fb=c.k.get('film') or (s2(c.a),s2(c.b)); la,lb=c.k.get('film') or (c.a,c.b); r=[]
    A=[x for x in globals().values() if type(x).__name__=='Angel']; A+=[x for x in (O.values() if 'O' in globals() else []) if type(x).__name__=='Angel']
    for f in range(math.ceil(fa*30-1e-6),math.ceil(fb*30-1e-6),step):
        t=min(max(f/30. if isf else f2(f/30.),la),lb-1e-5); F[0]=f+i*4+10; film.RT[0]=f/30.; film.INSIDE[0]=bool(c.k.get('inside'))
        try: g=pose(c.warp(t),c,t) or {}; k={**c.cam(c.warp(t),t),**g}
        except Exception as e: r.append((f,'ERR '+str(e)[:60])); break
        for a in {id(x):x for x in A}.values(): R=a.root.rotation_quaternion.to_matrix(); n=(R@a.halo.rotation_quaternion.to_matrix()@V((0,0,1))).normalized(); q=a.root.location+R@a.halo.location; d=V(k['p'])-q; r.append((f,round(n.dot(d.normalized()),2),round(d.length,1)))
    print(i,'halo key',c.k.get('halo'),r)
