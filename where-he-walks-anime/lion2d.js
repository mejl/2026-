// lion2d.js - an anime-style lion in profile, facing left (shot 17). Units: s = shoulder height; (x,y) = the point on the ground under it.
// ph = walk phase (0..1 per stride), lie 0..1 (sinks down: forelegs stretched out on the ground, hind legs folded under the haunch),
// breath = small rise of the chest while lying, eyeK = how open the eyes are (1 open, 0 closed).
function lionTube(c,pts,ws,fill){ const n=pts.length, A=[], B=[];
  for(let i=0;i<n;i++){ const a=pts[Math.max(0,i-1)], b=pts[Math.min(n-1,i+1)]; let dx=b[0]-a[0], dy=b[1]-a[1]; const l=Math.hypot(dx,dy)||1; dx/=l; dy/=l;
    A.push([pts[i][0]-dy*ws[i]/2,pts[i][1]+dx*ws[i]/2]); B.push([pts[i][0]+dy*ws[i]/2,pts[i][1]-dx*ws[i]/2]); }
  return fillS(c,A.concat(B.reverse()),fill); }
function drawLion2(c,x,y,s,ph,lie,breath,eyeK){ const TAU=Math.PI*2, L=lie, dy=.42*L-breath, P=(px,py)=>[x+px*s,y+py*s], lp=(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k];
  const mix=(w,l)=>lp(w,l,L), S=v=>v*s, hsh=k=>{ const q=Math.sin(k*91.7+3.1)*43758.5453; return q-Math.floor(q); };
  const LINE='rgba(150,80,26,.75)';
  // ---- legs: walk pose and lying pose per joint, blended by lie
  const fore=(bx,phi)=>{ const a=TAU*(ph+phi), sw=Math.sin(a)*(1-L), lift=.08*Math.max(0,Math.cos(a))*(1-L), px=bx-.22*sw;
    return [mix([bx+.04,-.74],[bx+.04,-.74+.42]), mix([bx+.02-.05*sw,-.42],[bx-.04,-.07]), mix([px+.03,-.13-lift],[bx-.4,-.06]), mix([px-.05,-.035-lift*.6],[bx-.56,-.04])]; };
  const hind=(bx,phi)=>{ const a=TAU*(ph+phi), sw=Math.sin(a)*(1-L), lift=.08*Math.max(0,Math.cos(a))*(1-L), px=bx+.02-.22*sw;
    return [mix([bx-.02,-.78],[bx-.02,-.78+.42]), mix([bx-.13-.06*sw,-.46],[bx-.3,-.16]), mix([px+.1,-.21-lift],[bx+.16,-.06]), mix([px-.04,-.035-lift*.5],[bx-.2,-.04])]; };
  const leg=(J,ws,col,shade)=>{ const pts=J.map(p=>P(p[0],p[1])); const o=lionTube(c,pts,ws.map(S),col);
    inside(c,o,()=>{ c.fillStyle=shade; const a=pts[1], b=pts[3]; c.beginPath(); c.moveTo(a[0]+S(.03),a[1]); c.lineTo(b[0]+S(.08),b[1]); c.lineTo(b[0]+S(.2),b[1]); c.lineTo(a[0]+S(.2),a[1]); c.closePath(); c.fill(); });
    const pw=pts[3], ang=Math.atan2(pts[3][1]-pts[2][1],pts[3][0]-pts[2][0])*.25; c.save(); c.translate(pw[0],pw[1]); c.rotate(ang); c.fillStyle=col; c.beginPath(); c.ellipse(-S(.05),0,S(.105),S(.06),0,0,7); c.fill();
    c.strokeStyle=LINE; c.lineWidth=S(.007); for(const k of [0,1,2]){ c.beginPath(); c.moveTo(-S(.15)+k*S(.035),S(.01)); c.quadraticCurveTo(-S(.14)+k*S(.035),-S(.02),-S(.12)+k*S(.035),-S(.035)); c.stroke(); } c.restore(); };
  const F1=fore(-.38,.5), F2=fore(-.52,0), H1=hind(.62,0), H2=hind(.74,.5);
  // ---- tail (behind everything): from the rump, down and out, the tip curling up into a dark tuft
  const tb=P(.95,-.84+dy), tsw=.08*Math.sin(TAU*ph*1)*(1-L), tm=P(1.2,lerp(-.5,-.2,L)+dy*.2), te=P(1.42+tsw,lerp(-.36,-.06,L)), tt=P(1.52+tsw,lerp(-.46,-.1,L));
  ink(c,[tb,tm,te,tt],S(.075),'rgba(240,170,80,1)',[.05,.4]);
  c.save(); c.translate(tt[0],tt[1]); c.rotate(-.6+L*.5); c.fillStyle='#c8701e'; c.beginPath(); c.moveTo(-S(.03),S(.03)); c.quadraticCurveTo(S(.02),-S(.08),S(.13),-S(.06)); c.quadraticCurveTo(S(.06),-S(.02),S(.14),S(.03)); c.quadraticCurveTo(S(.05),S(.03),S(.12),S(.09)); c.quadraticCurveTo(S(.02),S(.08),-S(.03),S(.03)); c.fill(); c.restore();
  // ---- far legs (darker, cooler)
  leg(F1,[.2,.15,.115,.115],'#e8a24a','rgba(170,90,30,.25)'); leg(H1,[.22,.13,.08,.085],'#e8a24a','rgba(170,90,30,.25)');
  // ---- body: deep chest, level back, tucked belly, round rump
  const B=[[-.66,-.99],[-.2,-.98],[.25,-.93],[.66,-.99],[.92,-.9],[1.0,-.72],[.9,-.54],[.62,-.53],[.3,-.47],[-.1,-.45],[-.5,-.48],[-.74,-.64]].map(p=>P(p[0],p[1]+dy));
  const g=c.createLinearGradient(0,y+S(-1+dy),0,y+S(-.45+dy)); g.addColorStop(0,'#fff0c6'); g.addColorStop(.55,'#ffcf7c'); g.addColorStop(1,'#f0a448');
  const BO=fillS(c,B,g); inside(c,BO,()=>{ c.fillStyle='rgba(214,120,40,.32)'; c.beginPath(); c.ellipse(...P(.2,-.42+dy),S(.6),S(.12),0,0,7); c.fill();
    c.strokeStyle='rgba(255,250,230,.55)'; c.lineWidth=S(.018); c.beginPath(); c.moveTo(...P(-.3,-.93+dy)); c.quadraticCurveTo(...P(.2,-.9+dy),...P(.6,-.95+dy)); c.stroke();
    c.strokeStyle='rgba(200,110,40,.35)'; c.lineWidth=S(.01); c.beginPath(); c.moveTo(...P(.42,-.86+dy)); c.quadraticCurveTo(...P(.38,-.66+dy),...P(.48,-.52+dy)); c.stroke();
    c.beginPath(); c.moveTo(...P(-.05,-.8+dy)); c.quadraticCurveTo(...P(.1,-.7+dy),...P(.1,-.55+dy)); c.stroke(); });
  // ---- near legs, then the haunch and shoulder masses over their tops
  leg(H2,[.24,.14,.085,.09],'#ffd284','rgba(214,120,40,.28)');
  { const h=P(.72,-.7+dy); c.fillStyle=g; c.beginPath(); c.ellipse(h[0],h[1],S(.25),S(.29),.25,0,7); c.fill(); c.strokeStyle='rgba(200,110,40,.3)'; c.lineWidth=S(.01); c.beginPath(); c.ellipse(h[0],h[1],S(.25),S(.29),.25,2.2,3.3); c.stroke();
    c.strokeStyle='rgba(255,250,230,.6)'; c.lineWidth=S(.02); c.beginPath(); c.ellipse(h[0],h[1],S(.2),S(.24),.25,3.9,5.4); c.stroke(); }
  leg(F2,[.23,.17,.125,.125],'#ffd284','rgba(214,120,40,.28)');
  // ---- the head anchor (back of the jaw, under the ear): bobs a little in the walk, sinks when lying
  const A=lp([-.84,-1.02+.018*Math.sin(TAU*ph*2)*(1-L)],[-.9,-.66],L), HS=1.22; const Ap=P(A[0],A[1]-breath*.4), Q=(px,py)=>[Ap[0]+px*s,Ap[1]+py*s];
  // ---- the mane: three layers of swept-back, flame-shaped locks round the neck and chest (back dark, front light)
  let lockC=null; const Mc=Q(.16,.06), lock=(th,r0,len,w,col,hi,k)=>{ const MC=lockC||Mc, u=[Math.cos(th),Math.sin(th)], f0=[u[0]+.75,u[1]+.42], fl=Math.hypot(f0[0],f0[1]), f=[f0[0]/fl,f0[1]/fl];
    const R=[MC[0]+u[0]*S(r0),MC[1]+u[1]*S(r0)], T=[R[0]+(u[0]*.35+f[0]*.75)*S(len),R[1]+(u[1]*.35+f[1]*.75)*S(len)], C=[R[0]+u[0]*S(len*.55),R[1]+u[1]*S(len*.55)], n=[-u[1],u[0]];
    c.fillStyle=col; c.beginPath(); c.moveTo(R[0]-n[0]*S(w/2),R[1]-n[1]*S(w/2)); c.quadraticCurveTo(C[0]-n[0]*S(w*.42),C[1]-n[1]*S(w*.42),T[0],T[1]); c.quadraticCurveTo(C[0]+n[0]*S(w*.3),C[1]+n[1]*S(w*.3),R[0]+n[0]*S(w/2),R[1]+n[1]*S(w/2)); c.closePath(); c.fill();
    c.strokeStyle=LINE; c.lineWidth=S(.006); c.beginPath(); c.moveTo(R[0]+n[0]*S(w/2),R[1]+n[1]*S(w/2)); c.quadraticCurveTo(C[0]+n[0]*S(w*.3),C[1]+n[1]*S(w*.3),T[0],T[1]); c.stroke();
    if(hi){ c.strokeStyle=hi; c.lineWidth=S(.016); c.beginPath(); c.moveTo(lp(R,C,.4)[0],lp(R,C,.4)[1]); c.quadraticCurveTo(C[0]-n[0]*S(w*.1),C[1]-n[1]*S(w*.1),lp(C,T,.5)[0],lp(C,T,.5)[1]); c.stroke(); } };
  const sway=.06*Math.sin(TAU*ph+1)*(1-L)+.04*breath*10;
  const layer=(n,a0,a1,r0,len,w,col,hi,seed)=>{ for(let k=0;k<n;k++){ const th=(a0+(a1-a0)*k/(n-1))*Math.PI/180+sway*(.5+hsh(k+seed)), back=Math.max(0,Math.cos(th));
    lock(th,r0,len*(.82+.3*hsh(k*3+seed))*(1+.25*back+.2*Math.max(0,Math.sin(th))),w*(.85+.3*hsh(k+seed+.5)),col,hi,k); } };
  { const m=[Q(-.2,-.4),Q(.14,-.48),Q(.46,-.28),Q(.6,.06),Q(.5,.42),Q(.2,.6),Q(-.14,.52),Q(-.32,.3),Q(-.1,.0)]; fillS(c,m,'#e2872c'); }
  layer(16,-125,150,.36,.26,.22,'#e2872c',null,1);
  layer(14,-115,140,.28,.22,.2,'#f5a444','rgba(255,214,140,.55)',2);
  // ---- the head in profile: forehead, broad nose bridge, square muzzle, chin; a calm eye under a brow ridge
  c.save(); c.translate(Ap[0],Ap[1]); c.scale(HS,HS); c.translate(-Ap[0],-Ap[1]);
  const HD=[[.08,-.24],[-.08,-.29],[-.22,-.25],[-.34,-.16],[-.44,-.11],[-.49,-.05],[-.49,.04],[-.44,.09],[-.37,.1],[-.33,.16],[-.2,.2],[-.02,.18],[.12,.08],[.14,-.08]].map(p=>Q(p[0],p[1]));
  const hg=c.createLinearGradient(0,Ap[1]-S(.26),0,Ap[1]+S(.17)); hg.addColorStop(0,'#fff0c4'); hg.addColorStop(1,'#f6b55a');
  const HO=fillS(c,HD,hg); inside(c,HO,()=>{ c.fillStyle='#fff6e0'; c.beginPath(); c.ellipse(...Q(-.4,.04),S(.12),S(.075),-.1,0,7); c.fill(); c.beginPath(); c.ellipse(...Q(-.3,.14),S(.1),S(.05),0,0,7); c.fill();
    c.fillStyle='rgba(214,120,40,.3)'; c.beginPath(); c.ellipse(...Q(-.05,.1),S(.18),S(.09),.2,0,7); c.fill();
    c.strokeStyle='rgba(255,252,236,.8)'; c.lineWidth=S(.02); c.beginPath(); c.moveTo(...Q(-.16,-.23)); c.quadraticCurveTo(...Q(-.32,-.18),...Q(-.45,-.1)); c.stroke(); });
  c.strokeStyle=LINE; c.lineWidth=S(.008); c.lineJoin='round'; c.beginPath(); const hp=cr(HD,true,10); c.moveTo(hp[0][0],hp[0][1]); for(const p of hp) c.lineTo(p[0],p[1]); c.stroke();
  // nose pad, mouth, chin, whisker dots
  c.fillStyle='#9a4a2a'; c.beginPath(); c.moveTo(...Q(-.515,-.06)); c.quadraticCurveTo(...Q(-.5,-.1),...Q(-.45,-.095)); c.quadraticCurveTo(...Q(-.44,-.06),...Q(-.47,-.03)); c.quadraticCurveTo(...Q(-.51,-.02),...Q(-.515,-.06)); c.fill();
  c.strokeStyle='rgba(130,60,24,.9)'; c.lineWidth=S(.009); c.beginPath(); c.moveTo(...Q(-.495,-.025)); c.quadraticCurveTo(...Q(-.49,.02),...Q(-.47,.045)); c.quadraticCurveTo(...Q(-.4,.085),...Q(-.31,.07)); c.stroke();
  c.fillStyle='rgba(160,80,40,.6)'; for(let r=0;r<3;r++) for(let k=0;k<3;k++){ c.beginPath(); c.arc(...Q(-.44+k*.035+r*.01,-.0+r*.025),S(.006),0,7); c.fill(); }
  // the eye: almond, amber iris, a heavy upper lid; a dark line runs from its inner corner down the side of the muzzle
  const ek=Math.max(.08,eyeK), E=Q(-.24,-.12);
  c.save(); c.translate(E[0],E[1]); c.rotate(-.12);
  c.fillStyle='#fffaf0'; c.beginPath(); c.moveTo(-S(.05),S(.005)); c.quadraticCurveTo(-S(.01),-S(.035)*ek,S(.04),-S(.012)*ek); c.quadraticCurveTo(S(.01),S(.022),-S(.05),S(.005)); c.fill();
  c.save(); c.clip(); c.fillStyle='#c27a1a'; c.beginPath(); c.arc(-S(.008),-S(.004),S(.024),0,7); c.fill(); c.fillStyle='#3a1a08'; c.beginPath(); c.arc(-S(.012),-S(.004),S(.011),0,7); c.fill();
  c.fillStyle='#fff'; c.beginPath(); c.arc(-S(.018),-S(.014),S(.006),0,7); c.fill(); c.restore();
  c.strokeStyle='#5a2a10'; c.lineWidth=S(.013); c.lineCap='round'; c.beginPath(); c.moveTo(-S(.055),S(.008)); c.quadraticCurveTo(-S(.01),-S(.038)*ek,S(.045),-S(.012)*ek); c.stroke();
  c.lineWidth=S(.006); c.beginPath(); c.moveTo(-S(.04),S(.014)); c.quadraticCurveTo(-S(.005),S(.026),S(.03),S(.012)); c.stroke(); c.restore();
  c.strokeStyle='rgba(120,56,20,.7)'; c.lineWidth=S(.008); c.beginPath(); c.moveTo(...Q(-.285,-.11)); c.quadraticCurveTo(...Q(-.305,-.085),...Q(-.32,-.06)); c.stroke();
  c.strokeStyle='rgba(150,76,28,.8)'; c.lineWidth=S(.011); c.beginPath(); c.moveTo(...Q(-.32,-.18)); c.quadraticCurveTo(...Q(-.25,-.2),...Q(-.17,-.17)); c.stroke();

  c.restore();
  // the front ruff: lighter locks framing the face - over the crown, round the back of the head, a beard under the chin
  lockC=Q(-.1,-.02); layer(12,-95,118,.29,.17,.14,'#ffcf78','rgba(255,240,200,.7)',3); lockC=null;
  c.save(); c.translate(Ap[0],Ap[1]); c.scale(HS,HS); c.translate(-Ap[0],-Ap[1]);
  // the ear, half buried in the mane
  { const e=Q(.02,-.25); c.fillStyle='#f2b05a'; c.strokeStyle=LINE; c.lineWidth=S(.007); c.beginPath(); c.ellipse(e[0],e[1],S(.06),S(.07),-.3,0,7); c.fill(); c.stroke(); c.fillStyle='#b86a2a'; c.beginPath(); c.ellipse(e[0]-S(.008),e[1]+S(.01),S(.03),S(.042),-.3,0,7); c.fill(); }
  c.restore();
  return {mane:Mc}; }
