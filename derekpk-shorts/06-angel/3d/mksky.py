# the burning sky over the sea: buildings out (clouds stretched down there), more storm in the clouds, dark on the far side
import bpy,numpy as np
from scipy.ndimage import gaussian_filter as G
b=bpy.data.images.load('/tmp/claude-0/s/249187554767/scratchpad/3d/ph/the_sky_is_on_fire.hdr'); w,h=b.size; a=np.empty(w*h*4,np.float32); b.pixels.foreach_get(a); a=a.reshape(h,w,4)[::-1,:,:3].copy(); H=h//2
c0,c1=int(.212*w),int(.250*w); g=np.linspace(0,1,c1-c0)[None,:,None]; r0=int(.60*H); a[r0:H,c0:c1]=a[r0:H,c0-12:c0].mean(1,keepdims=True)*(1-g)+a[r0:H,c1:c1+12].mean(1,keepdims=True)*g
u=(np.arange(w)+.5)/w; d=np.minimum(np.clip((u-.455)/.09,0,1),np.clip((.90-u)/.09,0,1)); k=(d*d*(3-2*d))[None,:,None]; e=np.arange(H)/(H-1)
t=np.clip((e-.35)/.65,0,1); src=np.where(e<.35,e,.35+t*(1-.27-.35))*(H-1); i=np.floor(src).astype(int); f=(src-i)[:,None,None]; st=a[i]*(1-f)+a[np.minimum(i+1,H-1)]*f
b2=bpy.data.images.load('/tmp/claude-0/s/249187554767/scratchpad/3d/ph/overcast_soil_puresky.hdr'); w2,h2=b2.size; a2=np.empty(w2*h2*4,np.float32); b2.pixels.foreach_get(a2); a2=a2.reshape(h2,w2,4)[::-1,:,:3][:h2//2]; ii=(np.arange(H)*a2.shape[0]//H); jj=(np.arange(w)*w2//w); st=a2[ii][:,jj]; st=st.mean(2,keepdims=True)*np.array([.80,.83,.98]); st*=np.median(a[:H][:,int(.45*w):int(.9*w)])/np.median(st)
lo=lambda q:G(q,(60,140,0),mode=('nearest','wrap','nearest')); m1,m2=lo(a[:H]),lo(st); st=st/(m2+1e-6)*(m1*k+m2*(1-k)) if False else st; up=a[:H]*k+st*(1-k)
lu=up.mean(2,keepdims=True); bl=G(lu,(26,60,0),mode=('nearest','wrap','nearest')); q=(lu/bl)**3.3; up=up/lu*bl*np.clip(q,.25,4.5); lu=up.mean(2,keepdims=True); med=float(np.median(lu)); x=np.clip(lu/med-1.05,0,1.)
az=(.5+.5*np.cos(2*np.pi*(u-.69)))[None,:,None]; el=(1-e)[:,None,None]; dark=(.17+.83*az**1.6)*(1-.62*np.clip(el,0,1)**.7); sat=1.15+.45*x; col=np.maximum(lu+(up-lu)*sat,0); up=col*dark*((1-x)*np.array([.62,.84,1.24])+x*np.array([1.18,.90,.80]))
o=np.zeros_like(a); o[:H]=up; o[H:]=up[::-1][:h-H]*.30; o/=np.median(o[:H])/.30; q=np.concatenate([o,np.ones((h,w,1),np.float32)],2)[::-1].astype(np.float32); n=bpy.data.images.new('s',w,h,float_buffer=True); n.pixels.foreach_set(q.ravel()); n.filepath_raw='/tmp/claude-0/s/249187554767/scratchpad/3d/ph/fire_sky.hdr'; n.file_format='HDR'; n.save(); print('##',o[:H].min(),o.max(),np.percentile(o[:H],[5,50,95,99.5]))
