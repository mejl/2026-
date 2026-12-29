# how long until the queue is empty: counts the missing pictures of every shot; close-ups cost about 57 s, others 20 s, each start 4 min
import sys,os,re,math; sys.path.insert(0,'/home/user/2026-/derekpk-shorts/06-angel/3d')
import ast
P='/home/user/2026-/derekpk-shorts/06-angel/3d/'; import importlib
L0=[l.split() for l in open('queue.txt')]; Q=[l for l in L0 if l and l[0].startswith('set_')]; RE={f for l in L0 if l and l[0]=='aside' for f in range(int(l[1]),int(l[2])+1)}; T=0; tot=0; SPD=dict(set_town=16,set_home=17,set_highway=24,set_sea=44,set_forest=28,set_night=32,set_final=36,set_church=32); rows=[]; SEEN=set()
for nm in dict.fromkeys(q[0] for q in Q):
    g=importlib.import_module(nm); s2f=(getattr(g,'TIME',None) or (None,lambda t:t))[1]; norm=[c for c in g.CUTS if 'film' not in c.k]; mem=[c for c in g.CUTS if 'film' in c.k]
    for q in [q for q in Q if q[0]==nm]:
        L=mem if q[1]=='mem' else (norm if q[1]=='all' else [norm[int(i)] for i in q[1].split(',')]); t0=T
        for c in L:
            a,b=c.k.get('film') or (s2f(c.a),s2f(c.b)); fr=[f for f in range(math.ceil(a*30-1e-6),math.ceil(b*30-1e-6)) if f not in SEEN and (f in RE or not os.path.exists(f'r/{f:05d}.jpg'))]; SEEN.update(fr)
            try:
                m=(c.a+c.b)/2; foc=c.cam(c.warp(m),m).get('focus') or 99
            except Exception: foc=1. if c.k.get('inside') else 5.
            near=foc<2.7 or c.k.get('inside'); T+=len(fr)*((90 if nm=="set_sea" else 60) if near else SPD.get(nm,28)); tot+=len(fr); rows.append((nm,q[1],len(fr),'NEAR' if near else ''))
        T+=240 if T>t0 else 5
for r in rows: print(*r)
print('missing',tot,'hours',round(T/3600,1))
