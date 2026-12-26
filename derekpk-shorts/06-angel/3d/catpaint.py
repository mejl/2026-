"""paints the skin picture of the giant cat: orange tabby stripes, white muzzle, chest and paws, pink nose; hair detail from the model's own picture"""
import numpy as np
N=2048
def raster(uv,tri,val):
    """spreads the values of the corners over the skin picture"""
    out=np.zeros((N,N,val.shape[1]),np.float32); hit=np.zeros((N,N),bool); P=(uv%1.0001)*N-.5
    for t in tri:
        p=P[t]; x0,y0=np.floor(p.min(0)-1).astype(int); x1,y1=np.ceil(p.max(0)+1).astype(int); x0=max(x0,0); y0=max(y0,0); x1=min(x1,N-1); y1=min(y1,N-1)
        if x1<x0 or y1<y0: continue
        a,b,c=p; d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(d)<1e-9: continue
        X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); w1=((X-a[0])*(c[1]-a[1])-(c[0]-a[0])*(Y-a[1]))/d; w2=((b[0]-a[0])*(Y-a[1])-(X-a[0])*(b[1]-a[1]))/d; w0=1-w1-w2; e=1.2/max(1.,np.sqrt(abs(d))); m=(w0>-e)&(w1>-e)&(w2>-e)
        if not m.any(): continue
        v=val[t]; k=(slice(y0,y1+1),slice(x0,x1+1)); q=w0[...,None]*v[0]+w1[...,None]*v[1]+w2[...,None]*v[2]; o=out[k]; o[m]=q[m]; hit[k]|=m
    return out,hit
def blur(a,r):
    """soft box blur, three times"""
    for _ in range(3):
        for ax in (0,1):
            c=np.cumsum(np.pad(a,[(r+1,r) if i==ax else (0,0) for i in range(2)],mode='edge'),axis=ax); n=a.shape[ax]; a=(np.take(c,np.arange(2*r+1,2*r+1+n),ax)-np.take(c,np.arange(0,n),ax))/(2*r+1)
    return a
def wob(X,Y,Z,s):
    """slow waves in space, so that no stripe is straight"""
    return np.sin(X*1.3*s+np.sin(Y*1.7*s)*1.2)+np.sin(Y*1.9*s+np.sin(Z*1.4*s)*1.3)+np.sin(Z*1.6*s+np.sin(X*1.1*s)*1.4)
def paint(lum,uv,tri,co,masks):
    """lum: brightness of the model's picture (0..1); co: head measures of each corner (forward, side, up in eye widths from the middle of the eyes); masks: white, pink, face, leg, tail"""
    R,hit=raster(uv,tri,np.concatenate([co,masks],1).astype(np.float32)); X,Y,Z=R[...,0],R[...,1],R[...,2]; white,pink,face,leg,tail=[np.clip(R[...,3+i],0,1) for i in range(5)]; ss=lambda a,lo,hi:(lambda u:u*u*(3-2*u))(np.clip((a-lo)/(hi-lo),0,1)); s=lum.shape[0]
    yy=(np.arange(N)+.5)*s/N-.5; i0=np.clip(np.floor(yy).astype(int),0,s-1); i1=np.clip(i0+1,0,s-1); f=np.clip(yy-i0,0,1).astype(np.float32); L=lum[i0]*(1-f)[:,None]+lum[i1]*f[:,None]; L=L[:,i0]*(1-f)+L[:,i1]*f
    hp=np.clip(L/(blur(L,14)+.02),.55,1.6); w=wob(X,Y,Z,1.); w2=wob(X+7,Y-3,Z+2,2.6); band=lambda u,lo,hi: ss(np.sin(u*2*np.pi),lo,hi)
    body=band(X/.95+.10*w+.05*w2+.25*np.abs(Y),.05,.75)*(.55+.45*ss(Z,-2.6,-.4)); legs=band(Z/.80+.10*w+.05*w2,.15,.8); tl=band(X/.90+.05*w,-.1,.6); bd=body*(1-leg)+legs*leg*.8; bd=bd*(1-tail)+tl*tail
    fore=band(np.abs(Y)/.36+.03*w2+.10,.20,.85)*ss(Z,.42,.62)*ss(X,-1.4,-.9); cheek=band(Z/.42+.55*np.abs(Y)+.06*w2,.25,.85)*ss(np.abs(Y),.72,.95)*(1-ss(Z,.35,.6)); fc=np.clip(np.maximum(fore,cheek),0,1)*.85; st=bd*(1-face)+fc*face
    base=np.array([.56,.225,.058]); dark=np.array([.215,.066,.015]); light=np.array([.74,.42,.18]); under=1-ss(Z,-3.2,-1.2); c=base+(light-base)*(under*.5*(1-face)*(1-leg))[...,None]
    c=c+(light-c)*(ss(L,.20,.36)*face*.75)[...,None]; c=c+(dark-c)*(st*.80)[...,None]; c=c*(1-.55*face*(1-ss(L,.03,.12)))[...,None]
    cream=np.array([.72,.66,.58])*(.42+.58*ss(L,.02,.12))[...,None]; c=c+(cream-c)*white[...,None]; c=c+(np.array([.50,.175,.15])*(.5+.5*ss(L,.02,.2))[...,None]-c)*pink[...,None]
    c=c*(hp**.9)[...,None]*(1+.05*w2*.33)[...,None]; c=np.clip(c,0,1); c[~hit]=base; return c.astype(np.float32)
