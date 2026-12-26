# parts.py [longest part in seconds]: the best places to cut the film into parts for the chat. The parts are stitched together again and an editing app can mute the sound for a moment at each join,
# so: never while he sings or talks, at the quietest moment, and at a scene change (or a few pictures beside it) when there is one
import sys,json,subprocess,numpy as np
S='/tmp/claude-0/s/249187554767/scratchpad/angel3d/song2/'; END=7487
CUT=np.array([0,71,111,180,270,355,426,510,578,676,720,792,860,920,1008,1093,1166,1228,1322,1406,1484,1566,1663,1744,1822,1909,1985,2035,2080,2150,2214,2343,2423,2501,2579,2693,2768,2843,2954,3035,3143,3266,3317,3374,3447,3572,3653,3789,3857,3948,4026,4109,4173,4232,4287,4376,4436,4464,4499,4575,4791,4869,4920,4991,5047,5098,5152,5247,5328,5423,5530,5611,5666,5774,5883,5937,6073,6154,6290,6399,6519,6648,6711,6833,6911,7004,7142,7251,END])
def wav(p,r=48000): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(r),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float),r
def level(x,r,t,h):
    a=x[max(0,int((t-h)*r)):int((t+h)*r)]; return 20*np.log10(np.sqrt((a**2).mean())+1e-6) if len(a) else -120.
def find(MAX,MIN=15.):
    V,r=wav(S+'voice.wav'); M,_=wav(S+'mix.wav'); mr=20*np.log10(np.sqrt((M**2).mean())); T=[(w[0],w[1]) for w in json.load(open(S+'words.json'))]; I={}
    for f in list(range(150,END-150))+[0,END]:          # sung words: words.json, talking: voice.wav
        t=f/30; gap=min([0. if a<t<b else min(abs(t-a),abs(t-b)) for a,b in T]); say=level(V,r,t,.15)>-62; m=level(M,r,t,.05)-mr; d=int(abs(CUT-f).min()); I[f]=(gap,say,m,d,0. if f in (0,END) else 40*max(0,.17-gap)/.17+40*say+max(0,m+14)*.9+min(d*1.2,7.))
    F=sorted(I); B={0:(0,None)}; keep=[0]+[f for f in F[1:-1] if I[f][4]<22]+[END]
    for c in keep[1:]:
        for p in keep:
            if p>=c: break
            n=(c-p)/30
            if p in B and n<=MAX and (n>=MIN or c==END and n>=6):
                q=B[p][0]+3.+I[c][4]**1.4
                if c not in B or q<B[c][0]: B[c]=(q,p)
    L=[]; c=END
    if c not in B: return None,I
    while c is not None: L.append(c); c=B[c][1]
    return L[::-1],I
if __name__=='__main__':
    for MAX in [float(x) for x in sys.argv[1:]] or [32.]:
        L,I=find(MAX); print('longest',MAX,'->','no way' if not L else f'{len(L)-1} parts')
        for a,b in zip(L or [],(L or [])[1:]): g,s,m,d,q=I[b]; print(f'  {a:5d}-{b:5d}  {int(a/1800)}:{a/30%60:05.2f}-{int(b/1800)}:{b/30%60:05.2f}  {(b-a)/30:5.1f} s | nearest word {g:.2f} s, talking {s}, sound {m:6.1f} dB, pictures from scene change {d}, badness {q:.1f}')
