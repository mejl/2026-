# soot.py : dirt on the white suit of the angel: wiped marks of soot at cuffs, elbows, knees and hem (the old grey clouds all over looked like marble). Chest and shirt stay white
import numpy as np
from PIL import Image
from scipy.ndimage import zoom,gaussian_filter
# soot marks on the suit picture: x, y (0..1 of the picture), length, width, angle, strength; the first ones are there even when he is only a little dirty
MARKS=[(.075,.755,.060,.030,80,.85),(.840,.700,.075,.032,95,.85),(.105,.255,.075,.040,20,.80),(.800,.330,.080,.036,-15,.85),(.340,.725,.060,.022,-70,.75),
 (.905,.610,.050,.020,70,.7),(.150,.590,.055,.022,110,.7),(.560,.655,.050,.017,60,.62),(.060,.420,.070,.026,5,.85),(.870,.425,.080,.024,-4,.85),(.430,.190,.085,.030,35,.7),
 (.500,.330,.070,.022,-40,.7),(.330,.600,.070,.030,-60,.85),(.200,.700,.045,.022,60,.8),(.955,.750,.045,.026,100,.85),(.190,.330,.060,.024,-30,.8),(.755,.200,.070,.022,30,.7),(.360,.690,.040,.030,20,.95),(.610,.560,.045,.014,75,.6),(.420,.120,.060,.020,-10,.7),(.030,.640,.050,.020,85,.8),(.780,.560,.055,.024,60,.8)]
def soot(o,dirt,hand,keep,seed=4):
    h,w=o.shape[:2]; r=np.random.default_rng(seed); y,x=np.mgrid[0:1:h*1j,0:1:w*1j]; nz=lambda q,qy=None: zoom(r.standard_normal(((qy or q)+3,q+3)),(h/((qy or q)+3)+.05,w/(q+3)+.05),order=1)[:h,:w]
    n1=nz(16)*.55+nz(46)*.35+nz(150)*.22+nz(460)*.14; A=np.zeros((h,w),np.float32); wx=(nz(9)*.022+nz(30)*.010); wy=(nz(9)*.022+nz(30)*.010); n=int(round(3+len(MARKS)*max(0,dirt-.3)/.7)) if dirt>.3 else 3
    for i,(cx,cy,L,W,an,st) in enumerate(MARKS[:n]):
        a=np.radians(an); X=x-cx+wx; Y=y-cy+wy; u=X*np.cos(a)+Y*np.sin(a); v=-X*np.sin(a)+Y*np.cos(a); W=W*1.25; e=np.sqrt((u/L)**2+(v/W)**2)
        sv=np.interp(v/W,np.linspace(-3,3,90),r.standard_normal(90)); sv2=np.interp(v/W,np.linspace(-3,3,260),r.standard_normal(260))          # wiped: stripes along the mark
        q=1.02-e*.92+.42*n1+.10*sv*np.clip(e,0,1.2)+.05*sv2; q=np.clip(q*.92,0,1)**1.35; A=np.maximum(A,q*st)
    fine=np.clip(.80+.16*nz(240)+.12*nz(700),.45,1.1); A=np.clip(A*fine,0,.93)*(.62+.38*dirt)*(1-keep); A[hand]*=.45
    col=np.stack([.150+.05*n1,.118+.04*n1,.094+.03*n1],-1).clip(.03,.3); o=o*(1-A[...,None])+col*A[...,None]
    sp=(nz(520)>2.55)&(nz(9)>.2); o[sp&~hand]*=.45; return o*(1-.07*dirt)
