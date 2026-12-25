# hard.py <pictures> <first> <end> [limit]: which in-between pictures are torn because something moves too fast? Prints them and writes <pictures>_tw/hard.txt
#   then: python set_X.py <pictures> <all|mem> @<pictures>_tw/hard.txt 1920 1080 3   renders exactly those for real. Limit 40: above that, trees in a fast background look bent and doubled (48 = only the torn ones)
import sys,os
R,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); lim=float(sys.argv[4]) if len(sys.argv)>4 else 40.; S={}
for l in open(R+'_tw/score.txt'): f,e,t=l.split(); S[int(f)]=(float(e),float(t))
S={f:v for f,v in S.items() if a<=f<b and not os.path.exists(f'{R}/{f:05d}.jpg')}; H=sorted(f for f,(e,t) in S.items() if t>lim or e>lim/4); T=sorted(v[1] for v in S.values()); open(R+'_tw/hard.txt','w').write(' '.join(map(str,H)))      # written before printing: `| head -1` ends this script at the first print
print(len(S),'in-between pictures, middle score',T[len(T)//2] if T else '-','torn:',len(H)); print(' '.join(f'{f}:{S[f][1]:.0f}' for f in sorted(S,key=lambda f:-S[f][1])[:40]))
