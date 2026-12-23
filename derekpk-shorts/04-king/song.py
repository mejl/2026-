# song.py song.wav out.wav : cuts the director's song for this video (the song itself is never stored here). Input: the clean file as 44.1 kHz stereo wav, or the downloaded video's sound (START=.2661).
# strings (bars 4-8), verse 1 (8-16), first chorus (40-56), tail. The chords are the same, so the parts are joined just before a bar line (the singer starts the chorus a little early).
import wave,numpy as np,sys
sr=44100; x=np.frombuffer(wave.open(sys.argv[1]).readframes(10**9),np.int16).reshape(-1,2).astype(float)/32768
p,ph=.43472,.2661; bar=lambda k:ph+4*k*p; J=.262; a0=bar(4)-.03; cutA=bar(16)-J; cutB=bar(40)-J+.004; end=a0+52.5-(cutA-a0)+cutB; f=int(.030*sr); end=cutB+52.5-(cutA-a0)
A=x[int(a0*sr):int(cutA*sr)+f].copy(); B=x[int(cutB*sr):int(end*sr)].copy(); r=np.linspace(0,1,f)[:,None]; A[-f:]*=np.cos(r*np.pi/2); B[:f]*=np.sin(r*np.pi/2)
y=np.zeros((len(A)-f+len(B),2)); y[:len(A)]+=A; y[len(A)-f:]+=B; w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(y,-1,1)*32000).astype(np.int16).tobytes()); w.close(); print('length %.2f'%(len(y)/sr))
