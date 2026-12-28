# pops.py <set> <rep 0/1> <first:last> [...] : builds a scene and runs pops_core over it. Result: t/pops/<set>_<rep>.txt
import sys,os,math,importlib
D='/tmp/claude-0/s/249187554767/scratchpad/3d'; os.chdir(D); sys.path.insert(0,'/home/user/2026-/derekpk-shorts/06-angel/3d'); sys.path.append(D+'/t/studio'); n,rep=sys.argv[1],int(sys.argv[2]); R=[tuple(map(int,a.split(':'))) for a in sys.argv[3:]]; sys.argv=[n]
import film; M=importlib.import_module(n); film.REP[0]=bool(rep); g=vars(M); g['build'](); g['film']=film; exec(compile(open('t/pops_core.py').read(),'pops_core','exec'),g); os.makedirs('t/pops',exist_ok=True)
import contextlib
with open(f't/pops/{n}_{rep}.txt','w') as f, contextlib.redirect_stdout(f):
    for a,b in R:
        while a<b: x=a; g['pops'](a,min(b,a+60),3600); f.flush(); a=min(b,a+60)
    print('ALL DONE')
