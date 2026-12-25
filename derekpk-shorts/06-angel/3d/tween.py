# tween.py : makes the picture between two pictures (RIFE 4.9, runs on the processor). tween(a,b) with uint8 RGB arrays
#   the movement is measured at 640 wide (much faster, just as good), the pictures themselves are moved at full size
#   the mix of two moved pictures is soft (78 % of the detail of a real one: every second picture soft = flicker), so the fine detail comes from ONE of them, exactly as strong as in the two real pictures
#   r49f.onnx = r49.onnx cut off at the two flows and the mask:  onnx.utils.extract_model('r49.onnx','r49f.onnx',['img0','img1','timestep'],['/Concat_39_output_0','/Concat_40_output_0','/Div_44_output_0'])
import numpy as np,onnxruntime as o,os,cv2
_s={}
def net(v='49f',th=4):
    if v not in _s:
        q=o.SessionOptions(); q.intra_op_num_threads=th; q.log_severity_level=3; _s[v]=o.InferenceSession(os.environ.get('ASSETS','/tmp/claude-0/s/249187554767/scratchpad/3d')+f'/rife/r{v}.onnx',q,providers=['CPUExecutionProvider'])
    return _s[v]
def tween(a,b,k=.5,s=None,why=False,match=True):
    """why=True: also gives how badly the two moved pictures disagree (0 = perfect). High = too fast for this trick, that picture has to be rendered"""
    h,w,_=a.shape; s=s or 640/w; hh,ww=int(round(h*s)),int(round(w*s)); H,W=-(-hh//64)*64,-(-ww//64)*64
    f=lambda x:np.pad(cv2.resize(x,(ww,hh),interpolation=cv2.INTER_AREA).astype(np.float32)/255,((0,H-hh),(0,W-ww),(0,0)),mode='edge').transpose(2,0,1)[None]
    f0,f1,m=net().run(None,dict(img0=f(a),img1=f(b),timestep=np.array([k],np.float32)))
    U=lambda x,c:cv2.resize(x[:hh,:ww],(w,h),interpolation=cv2.INTER_LINEAR)*c; gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); r=[]
    for x,l in ((a,f0),(b,f1)): r.append(cv2.remap(x.astype(np.float32),gx+U(l[0,0],(W-1)/2*w/ww),gy+U(l[0,1],(H-1)/2*h/hh),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
    q=1/(1+np.exp(-U(m[0,0],1.)))[...,None]; G=lambda x:cv2.GaussianBlur(x,(0,0),1.5*w/1280); p=np.clip((q-.30)/.15,0,1)
    d=(r[0]-G(r[0]))*p+(r[1]-G(r[1]))*(1-p); lo=G(r[0]*q+r[1]*(1-q)); g=1.
    if match:                                                            # as sharp as its two neighbours in every part of the picture: strength of the fine detail there / here
        L=lambda x:cv2.Laplacian(x.astype(np.float32).mean(2),cv2.CV_32F)**2; M=lambda x:cv2.GaussianBlur(cv2.resize(x,(w//8,h//8),interpolation=cv2.INTER_AREA),(0,0),7*w/1920); T=(M(L(a))+M(L(b)))/2+.05; g=1.
        for _ in range(2): g=np.clip(g*np.sqrt(T/(M(L(lo+d*(g if np.isscalar(g) else cv2.resize(g,(w,h))[...,None])))+.05)),.5,1.35)
        g=cv2.resize(g,(w,h),interpolation=cv2.INTER_LINEAR)[...,None]
    z=(lo+d*g+.5).clip(0,255).astype(np.uint8)
    if not why: return z
    e=np.abs(r[0]-r[1]).mean(2)*4*(q*(1-q))[...,0]; e=cv2.resize(e,(32,18),interpolation=cv2.INTER_AREA); return z,float(e.mean()),float(np.sort(e.ravel())[-12:].mean())
