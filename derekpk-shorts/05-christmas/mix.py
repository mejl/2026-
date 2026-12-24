# mix.py <song part.wav> <voice.wav> <out.wav> [voices to put in instead.wav] : the song goes down softly while somebody speaks.
# With the fourth file the song still leaves room for everybody in voice.wav, but only the voices in that file are heard
import sys,numpy as np,soundfile as sf
s,r=sf.read(sys.argv[1]); v,_=sf.read(sys.argv[2]); n=len(s); v=np.pad(v,(0,max(0,n-len(v))))[:n]; h=480
lv=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same'))[::h]; want=np.where(lv>.012,.30,1.0); g=np.ones(len(want)); x=1.0
ahead=np.minimum.reduce([np.roll(want,-k) for k in range(0,9)])
for i,w in enumerate(ahead): x+= (w-x)*(.30 if w<x else .055); g[i]=x
G=np.interp(np.arange(n),np.arange(len(g))*h,g)[:,None]; w=sf.read(sys.argv[4])[0] if len(sys.argv)>4 else v; w=np.pad(w,(0,max(0,n-len(w))))[:n]; out=s*G+w[:,None]; p=np.abs(out).max(); out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.12*np.tanh((np.abs(out)-.8)/.12)),out); sf.write(sys.argv[3],out,r)
a=np.repeat(lv>.012,h)[:n]; db=lambda q:round(20*np.log10(np.sqrt((q**2).mean())+1e-9),1); print('peak before',round(p,2),'| while speaking: voice',db(v[a]),'dB, song',db((s*G)[a]),'dB | song alone',db((s*G)[~a][:int(38*r)]),'dB')
