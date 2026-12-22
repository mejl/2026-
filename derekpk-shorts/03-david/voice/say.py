import json,sys,numpy as np,onnxruntime as ort,soundfile as sf
from kokoro_onnx.tokenizer import Tokenizer
T=Tokenizer(); vocab=json.load(open('m/tok.json'))['model']['vocab']; S=ort.InferenceSession('m/ts.onnx'); V=np.fromfile('m/am_adam.bin',np.float32).reshape(-1,1,256)
def say(text,speed=1.0):
    ph=T.phonemize(text,'en-us'); ids=[(c,vocab[c]) for c in ph if c in vocab]; x=np.array([[0]+[i for _,i in ids]+[0]],np.int64)
    o=S.run(None,{'input_ids':x,'style':V[len(ids)],'speed':np.array([speed],np.float32)}); names=[a.name for a in S.get_outputs()]; w=o[0].reshape(-1); d=np.array(o[1]).reshape(-1).astype(float); per=len(w)/d.sum()/24000; t=np.concatenate([[0],np.cumsum(d)])*per
    words=[];cur=None
    for k,(c,_) in enumerate(ids):
        if c==' ' or c in '.,!?;:—…': 
            if cur: words.append(cur); cur=None
        else:
            if cur is None: cur=[t[k+1],t[k+2]]
            cur[1]=t[k+2]
    if cur: words.append(cur)
    return w,words,ph
if __name__=='__main__':
    print([ (a.name,a.shape) for a in S.get_inputs()],[a.name for a in S.get_outputs()])
    L=["For forty days, a giant mocked God.","And every soldier was afraid.","But one shepherd boy stood up.","No armor. No sword.","Just a stone.","And the name of the Lord."]
    for i,l in enumerate(L):
        w,ws,ph=say(l,1.0); sf.write(f'l{i}.wav',w,24000); e=np.abs(w)>.02; a,b=np.argmax(e)/24000,(len(w)-np.argmax(e[::-1]))/24000; print(l,'len %.2f sound %.2f-%.2f'%(len(w)/24000,a,b),[f'{x:.2f}-{y:.2f}' for x,y in ws],ph)
    w,_,_=say("the reason why Muslims can't ever confess that Jesus is Lord is because they don't have the Holy Spirit.",1.0); sf.write('cmp.wav',w,24000)
