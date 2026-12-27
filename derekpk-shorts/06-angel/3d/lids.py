# lids.py : closed eyes looked like brown smudges, because the eyelid is only 10 dark dots high in the skin picture. Paints that strip like real skin, with a thin lash line
#   the lines are the real corners of the eyelid in the skin picture (2048 x 2048, right eye; the left one is the mirror image: 2049-x). All Rocketbox people share them
import os,numpy as np
CREASE=[(829,575),(839,561.5),(860,551.5),(881,545.5),(912,549.5),(934,562),(941,571)]; MARGIN=[(836,574),(849,566.5),(863,561),(880,559),(905,559.5),(923,566.5),(934,572)]
def lids(path):
    r=lids0(path); return brows(r,path) if 'm010_head' in path else r
def lids0(path):
    from PIL import Image,ImageDraw; from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as G
    out=os.environ.get('ASSETS','/tmp/claude-0/s/249187554767/scratchpad/3d')+'/lib/lids6_'+os.path.basename(path)[:-4]+'.png'
    if os.path.exists(out): return out
    a=np.array(Image.open(path).convert('RGB')).astype(np.float32); h,w=a.shape[:2]; k=w/2048; Q=8                                             # drawn 8 times bigger, then made smaller: soft edges
    for side in (0,1):
        X=(lambda x:x) if side==0 else (lambda x:2049-x); cx=X(885); x0,y0=int(cx-80),520; W,H=160,80; P=lambda L:[((X(x)-x0)*Q,(y-y0)*Q) for x,y in L]
        def draw(f): i=Image.new('L',(W*Q,H*Q),0); f(ImageDraw.Draw(i)); return np.array(i)>0
        band=draw(lambda d:d.polygon(P(CREASE)+P(MARGIN)[::-1],fill=255)); line=draw(lambda d:d.line(P(MARGIN),fill=255,width=3)); up=edt(~draw(lambda d:d.line(P(CREASE),fill=255,width=2)))/Q; dl=edt(~line)/Q; db=edt(~band)/Q
        cut=lambda m:np.array(Image.fromarray(m.astype(np.float32)).resize((int(W*k),int(H*k)),Image.BOX))[...,None]
        s=cut(np.clip(1-db/1.6,0,1)); shade=cut(.80+.20*np.clip(up/6,0,1)); lash=cut(np.exp(-(dl/1.0)**2))
        S=lambda xa,xb,ya,yb:np.median(a[int(ya*k):int(yb*k),int(min(X(xa),X(xb))*k):int(max(X(xa),X(xb))*k)].reshape(-1,3),0); skin=(.55*S(860,910,526,540)+.45*S(850,920,655,690))*.93
        ya,xa=int(y0*k),int(x0*k); c=a[ya:ya+s.shape[0],xa:xa+s.shape[1]]; fine=c-G(c,(3*k,3*k,0)); e=c*(1-s)+(skin*shade+fine*.05)*s; a[ya:ya+s.shape[0],xa:xa+s.shape[1]]=e*(1-.80*lash)
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(out); return out
BROW=[(974,516,6.5),(948,508,10.),(912,501,10.8),(874,497,10.),(840,501,8.2),(812,511,6.0),(790,524,3.4),(778,534,1.6)]          # the new eyebrow: middle line and half height
def brows(path,src):
    """the driver looked angry even when he sang: in the photo of his skin the shadow of the eye socket, low brow ends and frown lines are baked in. Clean skin there, and new, lightly arched brows, hair by hair"""
    from PIL import Image,ImageDraw; from scipy.ndimage import gaussian_filter as G
    out=os.path.dirname(path)+'/brow5_'+os.path.basename(src)[:-4]+'.png'
    if os.path.exists(out): return out
    a=np.array(Image.open(path).convert('RGB')).astype(np.float32); raw=np.array(Image.open(src).convert('RGB')).astype(np.float32); X0,Y0,W,H=740,400,570,320; c=a[Y0:Y0+H,X0:X0+W].copy(); o=raw[Y0:Y0+H,X0:X0+W]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); r=np.random.default_rng(3)
    def poly(L,soft,both=True):
        i=Image.new('L',(W*2,H*2),0); d=ImageDraw.Draw(i)
        for q in ((0,1) if both else (0,)): d.polygon([(((x if q==0 else 2049-x)-X0)*2,(y-Y0)*2) for x,y in L],fill=255)
        return G(np.array(i.resize((W,H),Image.BOX)).astype(np.float32)/255,soft)[...,None]
    sock=poly([(772,545),(782,512),(815,484),(870,472),(930,478),(985,498),(1004,530),(1000,575),(985,612),(950,628),(890,634),(835,628),(790,606)],9); glab=poly([(972,440),(1077,440),(1090,530),(1060,556),(989,556),(959,530)],10,False); hairs=poly([(778,560),(782,528),(812,496),(850,482),(910,484),(978,500),(984,532),(960,536),(915,522),(870,518),(830,524),(800,552)],4)
    eye=poly([(828,577),(838,561),(860,551),(881,545),(912,549),(934,561),(943,572),(940,585),(925,598),(900,605),(870,605),(845,597)],1.2)
    pts=[(885,440,24),(760,470,16),(760,600,16),(1024,500,14),(1024,580,14),(870,668,18),(960,650,12)]; pts+=[(2049-x,y,q) for x,y,q in pts if x<1000]; w_=0; t=0
    for x,y,q in pts: m=np.median(o[y-Y0-q:y-Y0+q,max(0,x-X0-q):x-X0+q].reshape(-1,3),0); w=1/((xx+X0-x)**2+(yy+Y0-y)**2+900.)[...,None]; t=t+w*m; w_=w_+w
    skin=t/w_; low=G(o,(9,9,0)); hi=o-low; f=(o[8:72,120:450]-G(o,(9,9,0))[8:72,120:450]); f=np.concatenate([f,f[::-1]],0); f=np.concatenate([f,f[:,::-1]],1); f=np.tile(f,(H//f.shape[0]+1,1,1))[:H,:W]; f=f*1.0; fine=(np.clip(hi,-14,14)*.7)*(1-hairs)+f*hairs
    depth=1-.10*np.exp(-(((xx+X0-1024)**2)**.5-52)**2/260.-((yy+Y0-548)/30.)**2)-.05*np.exp(-((abs(xx+X0-1024.5)-139)/52.)**2-((yy+Y0-538)/9.)**2)                 # a soft natural shade beside the nose and over the lid
    e=low*(1-.90*sock)+skin*depth[...,None]*(.90*sock); n=c*(1-sock)+(e+fine)*sock; n=n*(1-glab)+(G(n,(5,5,0))+f*.8)*glab; lid=poly(CREASE+MARGIN[::-1],.8); c=c*(1-lid)+c*lid*(skin*.97/np.median(c[lid[...,0]>.9],0)); n=n*(1-eye)+c*eye
    Q=6; L=np.array(BROW,float); s_=np.r_[0,np.cumsum(np.hypot(np.diff(L[:,0]),np.diff(L[:,1])))]; s_/=s_[-1]; at=lambda u:[np.interp(u,s_,L[:,j]) for j in range(3)]; cov=np.zeros((H,W),np.float32)
    for side in (0,1):
        I=Image.new('L',(W*Q,H*Q),0); d=ImageDraw.Draw(I)
        for k in range(560):
            u=r.random()**1.05; x,y,q=at(u); v=r.uniform(-1,1); v=np.sign(v)*abs(v)**1.1*(1.32 if r.random()<.22 else 1); x2,y2,_=at(min(1,u+.05)); x1,y1,_=at(max(0,u-.05)); tx,ty=x2-x1,y2-y1; m=np.hypot(tx,ty)+1e-6; tx,ty=tx/m,ty/m; up=(1.15-1.5*u)*(.5+.5*(v>-.4))+r.normal(0,.16)-.45*(v<-.2)*(u>.2)          # inner hairs stand up, outer ones lie along the brow
            nx,ny=ty,-tx
            if ny>0: nx,ny=-nx,-ny
            px,py=x+nx*v*q*.8,y+ny*v*q*.8; ln=(9.5+4*r.random())*(1-.35*u); P=[(px,py)]
            for j in range(1,5): g=up*(1-j*.16); dx,dy=tx+nx*g,ty+ny*g; m=np.hypot(dx,dy); P.append((P[-1][0]+dx/m*ln/4,P[-1][1]+dy/m*ln/4))
            P=[(((x_ if side==0 else 2049-x_)-X0)*Q,(y_-Y0)*Q) for x_,y_ in P]; b=int((70+110*r.random())*(1-.45*max(0,abs(v)-.55)/.45*.8)*min(1,.45+u*5))
            d.line(P[:4],fill=max(b,0),width=5); d.line(P[3:],fill=int(max(b,0)*.7),width=3)
        cov=np.maximum(cov,np.array(I.resize((W,H),Image.BOX)).astype(np.float32)/255)
    cov=np.clip(cov*1.2+G(cov,3.5)*.60,0,.90)[...,None]; n=n*(1-cov)+np.array([64,41,28.])*cov; a[Y0:Y0+H,X0:X0+W]=n
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(out); return out
