# python3 edges.py video.mp4: looks for black strips along the edges of the action part. Strands of hair, the stone's outline and the text over the hill give a few false hits.
import subprocess,sys,numpy as np
W,H=270,360
p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
n=0; bad=[]
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    a=np.frombuffer(b,np.uint8).reshape(H,W).astype(int)
    if 470<=n<1283:
        for name,e in (('bottom',a[::-1]),('top',a),('left',a.T),('right',a.T[::-1])):
            for d in range(1,16):            # a hard step from near black to clearly brighter, running along the edge
                run=((e[:d].max(0)<30)&(e[d+1]>e[:d].max(0)+40)).sum()/e.shape[1]
                if run>.12: bad.append((n,name,d*4,round(run,2))); break
    n+=1
print(n,'frames;',len(bad),'suspicious'); print(bad[:60])
