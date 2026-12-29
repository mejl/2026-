# safety copy of the finished pictures: small near-lossless clips (<4 MB, so that they can be read back from the private page), only what is new
# use: t/safe.py            -> safe/p_<first>_<last>.mp4 + safe/new.txt (what is new since the last time)
import sys,os,re,math,subprocess,json,importlib,time
P='/home/user/2026-/derekpk-shorts/06-angel/3d/'; sys.path.insert(0,P); os.makedirs('safe',exist_ok=True); FF='ffmpeg'
L0=[l.split() for l in open('queue.txt')]; RE={f for l in L0 if l and l[0]=='aside' for f in range(int(l[1]),int(l[2])+1)}; now=time.time()
done=[f for f in range(7487) if f not in RE and os.path.exists(f'r/{f:05d}.jpg') and os.path.getmtime(f'r/{f:05d}.jpg')<now-5]
have=json.load(open('safe/have.json')) if os.path.exists('safe/have.json') else {}      # clip -> newest picture time
runs=[]
for f in done:
    b=f//24
    if runs and runs[-1][-1]==f-1 and runs[-1][0]//24==b: runs[-1].append(f)
    else: runs.append([f])
new=[]; t0=time.time(); lim=float(sys.argv[1]) if len(sys.argv)>1 else 50
for r in runs:
    k=f'p_{r[0]:05d}_{r[-1]:05d}.mp4'; mt=max(os.path.getmtime(f'r/{f:05d}.jpg') for f in r)
    if have.get(k)==mt: continue
    if time.time()-t0>lim: print('time is up, run again'); break
    for crf in (11,13,15,17,19):
        subprocess.run([FF,'-y','-loglevel','error','-threads','2','-framerate','30','-start_number',str(r[0]),'-i','r/%05d.jpg','-frames:v',str(len(r)),'-c:v','libx264','-preset','medium','-crf',str(crf),'-pix_fmt','yuv420p','safe/'+k],check=True)
        if os.path.getsize('safe/'+k)<4.1e6: break
    have[k]=mt; new.append(k); json.dump(have,open('safe/have.json','w')); print(k,len(r),'crf',crf,round(os.path.getsize('safe/'+k)/1e6,2),'MB',flush=True)
print('finished pictures',len(done),'in',len(runs),'clips; total',round(sum(os.path.getsize('safe/'+f'p_{r[0]:05d}_{r[-1]:05d}.mp4') for r in runs if os.path.exists('safe/'+f'p_{r[0]:05d}_{r[-1]:05d}.mp4'))/1e6,1),'MB; missing clips',sum(f'p_{r[0]:05d}_{r[-1]:05d}.mp4' not in have for r in runs))
