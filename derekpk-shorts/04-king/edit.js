// edit.js - the order of the shots (in beats of the song), camera, cuts, words, end. shot(n) draws frame n.
const P0=.43472, B0=.03, bt=b=>B0+b*P0, FRAMES=1548, CARD0=113;
const TL=[[0,4,'roof'],[4,6,'claw'],[6,8,'eye',{at:.10}],[8,10,'eat'],[10,14,'tiny'],
 [14,18,'flight'],[18,22,'roof',{pull:1,t0:3}],[22,24,'grasp'],[24,28,'turn'],[28,32,'army'],[32,36,'sleep',{at:9}],[36,40,'eye',{at:.42,sh:'eye2',open:1}],[40,44,'crawl'],[44,48,'puddle'],
 [48,50,'heaven'],[50,51,'shock'],[51,52,'fly'],[52,54,'scream'],[54,57,'tree'],[57,58,'crownFall'],[58,60,'crownHit'],[60,62,'hands'],[62,64,'eyeTurn'],[64,67,'run'],[67,68,'glare'],[68,75,'years'],[75,76,'black'],[76,80,'howl'],
 [80,84,'dew'],[84,88,'lift'],[88,91,'eyeBack'],[91,95,'tear'],[95,99,'rise'],[99,104,'crownBack'],[104,113,'kneel']];
TL[2][3].open=1;
S.black={ draw(X,u,t){ X.fillStyle='#000'; X.fillRect(0,0,V,U); if(t<.13){ bolt(X,560,-60,33,1500); KD.tone(X,'#bcd0ff','screen',.35*(1-t/.13)); } } };
const TILT={claw:.05,eat:-.05,turn:-.03,army:.03,crawl:-.03,puddle:.05,shock:.06,fly:-.07,scream:.08,crownFall:-.06,crownHit:.05,hands:-.05,eyeTurn:.06,run:.02,glare:-.06,grasp:.04,howl:-.07};
const BARS=[[14,18],[32,48],[80,95]], barAt=b=>{ let v=0; for(const [a,c] of BARS) v=Math.max(v,Math.min(clamp((b-a)/.5),clamp((c-b)/.3))); return .055*sm(v); };
const HIT=k=>k<14?(k===4||k===10?.5:0):k<48?((k-14)%4===0||k===24||k===23||k===28||k===32||k===40?.32:0):k<76?(k%4===0?1:k%2===0?.62:.22):k<80?(k%2?.2:.6):k===95||k===104?.5:0;
const WCOL={world:'#ffd98a',God:'#ffe9a8',grass:'#b9e07a',animal:'#ffb04a',seven:'#cfe0ff',years:'#cfe0ff'};
function word(X,t){ let i=-1; WORDS.forEach((w,k)=>{ if(t>=w[0]-.03) i=k; }); if(i<0) return; const [a,b,txt]=WORDS[i], nx=i+1<WORDS.length?WORDS[i+1][0]-.03:6.2, e=Math.min(nx,Math.max(b+.25,a+.30)), d=t-a+.03; if(t>e+.10) return; const big=WCOL[txt], c=big||'#ffffff', al=t>e?1-(t-e)/.10:clamp(d/.05+.3), z=lerp(.62,1,eo(clamp(d/.15)))+.05*d;
  X.save(); X.globalAlpha=al; X.translate(540,1090); X.scale(z,z); X.font=`900 ${big?172:128}px NS`; X.textAlign='center'; X.textBaseline='middle'; X.lineJoin='round'; X.shadowColor='rgba(0,0,0,.95)'; X.shadowBlur=34; X.lineWidth=16; X.strokeStyle='rgba(8,5,10,.85)'; X.strokeText(txt,0,0); X.shadowColor=c; for(const q of [70,26]){ X.shadowBlur=q; X.fillStyle=c; X.fillText(txt,0,0); } X.shadowBlur=0; X.fillStyle=big?c:'#fff'; X.fillText(txt,0,0); X.restore(); }
function verse(X,t){ const a=sm(clamp((t-bt(107))/.45)); if(a<=0) return; const g=X.createLinearGradient(0,0,0,520); g.addColorStop(0,`rgba(22,12,10,${.80*a})`); g.addColorStop(.6,`rgba(22,12,10,${.48*a})`); g.addColorStop(1,'rgba(22,12,10,0)'); X.fillStyle=g; X.fillRect(0,0,V,520); X.save(); X.globalAlpha=a; X.textAlign='center'; X.textBaseline='alphabetic'; X.shadowColor='rgba(20,8,6,.95)'; X.shadowBlur=26; X.fillStyle='#fff6df'; X.font='900 74px NS'; X.fillText('Those that walk in pride',540,176); X.fillText('He is able to abase.',540,268); X.fillStyle='#ffdb8c'; X.font='700 44px NS'; X.fillText('Daniel 4:37',540,346); X.restore(); }
function drawFrame(n){ const t=n/FP+1e-6, X=C0; reset(X); const f={seed:(n*17.13)%97};
  if(t>=bt(CARD0)){ endcardD(X,t-bt(CARD0)); lens({vg:0,gr:0,sat:1}); return; }
  const b=Math.max(0,(t-B0)/P0), i=Math.max(0,TL.findIndex(s=>b>=s[0]&&b<s[1])), [b0,b1,name,o={}]=TL[i], s=S[name], ts=Math.max(0,t-bt(b0)), dur=(b1-b0)*P0, u=clamp(ts/dur), left=dur-ts; if(drawFrame.i!==i){ drawFrame.i=i; forget(['$',name]); }
  Object.assign(f,s.cold?COLDF:FILM,{gd:.3},s.lens||{});
  let ph=0,pk=0; for(let k=Math.floor(b);k>=Math.max(0,Math.floor(b)-1);k--){ const a=t-bt(k),h=HIT(k); if(h&&a>=0){ ph=Math.max(ph,h*Math.exp(-a*8)); if(a<.18) pk=Math.max(pk,h*Math.pow(1-a/.18,1.5)); } }
  const hot=b>=48&&b<80, calm=b>=80, amp=(hot?4:calm?1.6:2.4)+15*ph, m={z:1.03+(calm?.035:.055)*u+.06*ph,x:amp*n1(t*(hot?7.3:2.6),1),y:amp*n1(t*(hot?6.7:2.3),2),r:.004*n1(t*2.1,5)+.010*ph*n1(t*9,7)}; const T=TILT[name]; if(T){ m.r+=T*(1.25-.6*u); m.z*=1+Math.abs(T)*.55; }
  // cuts: whip and zoom while everything falls, soft light in the calm parts
  if(hot&&name!=='black'){ const inn=Math.pow(clamp(1-ts/.15),2), out=ei(clamp(1-left/.11)), d=i%2?1:-1; if(b0!==48){ if(i%3===0){ f.of=[0,d*.28*inn]; f.db=[0,.36*inn]; } else if(i%3===1){ f.of=[-d*.36*inn,0]; f.db=[.40*inn,0]; } else { m.z*=1+.45*inn; f.zb=.42*inn; } } if(name!=='years'&&b1!==76&&b1!==80){ if((i+1)%3===2){ m.z*=1+.3*out; f.zb=(f.zb||0)+.3*out; } else f.db=[Math.max((f.db||[0,0])[0],(i+1)%3===1?.28*out:0),Math.max((f.db||[0,0])[1],(i+1)%3===0?.28*out:0)]; } }
  if(b0===48){ const q=clamp(1-ts/.30); f.ba=1.6*q*q; f.zb=.55*Math.pow(q,1.6); f.fl=.80*Math.pow(clamp(1-ts/.20),1.6); f.fc=[1,.98,.92]; f.ex=1.5*Math.pow(clamp(1-ts/.22),1.4); }
  s.draw(X,u,ts,m,o); reset(X); if(hot&&!s.cold&&name!=='years'&&name!=='black') bokeh(X,t,b0*7,'#ff9a42'); if(calm&&b0>=91) bokeh(X,t*.5,b0*5,'#ffd89a',6); reset(X);
  const soft=s.face?.40:1; if(pk>0&&b0!==48){ f.ex=(f.ex||0)+(hot?.85:.45)*pk*soft; if(hot){ const q=.10*pk*soft; f.db=[f.db?f.db[0]:0,Math.max(f.db?f.db[1]:0,q)]; f.sp=.015*pk*soft; } } if(hot&&ph>.05&&HIT(Math.floor(b))>=.5) f.gh=.30*ph*soft;
  if(name==='crownHit'&&ts<.10){ f.bw=1; f.inv=ts<.034?0:1; f.ex=0; }
  if(b0===10){ f.dk=sm(clamp(1-left/.10)); } if(b0===0) f.dk=1-sm(clamp(t/.25)); if(b0===14) f.dk=Math.max(f.dk||0,1-sm(clamp(ts/.35)));
  if(b0===44){ const q=clamp((b-47.02)/.12); f.dk=.985*q; } if(b0===76) f.dk=ei(clamp(1-left/.22)); if(b0===80) f.dk=1-sm(clamp(ts/.55)); if(b0===32) f.dk=.8*(1-sm(clamp(ts/.5)));
  if(calm&&b0>80&&ts<.22&&b0!==91){ f.fl=.34*Math.pow(1-ts/.22,1.5); f.fc=[1,.95,.84]; } if(b0===104&&left<.28) f.dk=1-left/.28; f.br=barAt(b);
  if(t<6.3){ X.fillStyle='rgba(4,3,8,.20)'; X.fillRect(0,0,V,U); word(X,t); } if(b0===104) verse(X,t); reset(X); lens(f);
  if(b0===44&&b>47.16&&b<47.97){ const g=dr('puddle|txt',()=>mk(V,U,1)); const Z=g.x; Z.clearRect(0,0,V,U); Z.drawImage(GLC,0,0); const a=sm(clamp((b-47.16)/.2)); Z.save(); Z.globalAlpha=a; Z.textAlign='center'; Z.textBaseline='middle'; Z.fillStyle='#fff'; Z.font='800 84px NS'; Z.shadowColor='#ffd890'; Z.shadowBlur=26; Z.fillText('How the king fell',540,720); Z.restore(); shot.src=g; } }
window.shot=(n,q=.95,w=V)=>{ shot.src=GLC; drawFrame(n); if(w===V&&shot.src===GLC) return GLC.toDataURL('image/jpeg',q); const c=document.createElement('canvas'); c.width=w; c.height=Math.round(w*4/3); const x=c.getContext('2d'); x.imageSmoothingQuality='high'; x.drawImage(shot.src,0,0,c.width,c.height); return c.toDataURL('image/jpeg',q); };
