# tween.py : makes the picture between two pictures (RIFE, runs on the processor). tween(a,b) with uint8 RGB arrays
import numpy as np,onnxruntime as o,os
_s={}
def net(v='49',th=4):
    if v not in _s:
        q=o.SessionOptions(); q.intra_op_num_threads=th; q.log_severity_level=3; _s[v]=o.InferenceSession(os.environ.get('ASSETS','/tmp/claude-0/s/249187554767/scratchpad/3d')+f'/rife/r{v}.onnx',q,providers=['CPUExecutionProvider'])
    return _s[v]
def tween(a,b,k=.5,v='49'):
    h,w,_=a.shape; H,W=-(-h//64)*64,-(-w//64)*64; f=lambda x:np.pad(x.astype(np.float32)/255,((0,H-h),(0,W-w),(0,0)),mode='edge').transpose(2,0,1)[None]; s=net(v); n=[i.name for i in s.get_inputs()]; d={}
    for i in s.get_inputs():
        if 'img0' in i.name: d[i.name]=f(a)
        elif 'img1' in i.name: d[i.name]=f(b)
        else: d[i.name]=np.array([k],np.float32) if len(i.shape)==1 else np.full([1]*len(i.shape),k,np.float32)
    return (s.run(None,d)[0][0].transpose(1,2,0)[:h,:w].clip(0,1)*255+.5).astype(np.uint8)
