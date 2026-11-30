// ===== feet seen from the side at ground level (facing screen-right): a bare foot in a sandal, a sneaker, trouser/robe =====
// foot space: centimetres, the ankle at the origin, y down, the ground at y≈+8.5 (sandal) / +10.3 (sneaker).
function sideFoot(X,x,y,s,ang,o){ const L=o.line||'#2a1c28'; X.save(); X.translate(x,y); X.rotate(ang); X.scale(s,s); X.lineJoin='round';
  const P=(pts,fill,w)=>{ fillS(X,pts,fill); X.lineWidth=(w??(o.px||2.2))/s; X.strokeStyle=L; pathOf(X,cr(pts,true)); X.stroke(); };
  if(o.kind==='sandal'){
    P([[-5.9,8.1],[19.6,7.9],[19.8,9.4],[-5.7,9.6]],'#6e4422');                                                  // sole
    const F=[[-3.4,-2],[-4.8,1.5],[-5.6,5.5],[-5.2,8.1],[-3,8.4],[4,8.5],[11,8.6],[15.5,8.4],[18.5,7.8],[19.2,6.8],[18.2,5.9],[15.5,5.5],[11.5,4.5],[7,2.5],[3.2,.1],[2.4,-2]];
    P(F,o.skin||'#e0aa86'); inside(X,F,()=>{ fillS(X,[[-6,6],[20,6.6],[20,9],[-6,9]],o.skinS||'#b57d66'); fillS(X,[[-2,-3],[3,-3],[6,2],[1,3],[-3,1]],'rgba(255,240,220,.25)'); });
    for(const [a,b] of [[[16.6,5.9],[16.9,7.2]],[[18.0,6.3],[18.3,7.4]]]) ink(X,[a,b],.18,'rgba(110,60,45,.6)',[.3,.3]);   // toes
    for(const [a,b] of [[[5.8,3.0],[8.4,8.3]],[[11.6,4.6],[12.8,8.4]]]) { ink(X,[a,b],1.3,'#8a5a2a',[.05,.05]); ink(X,[a,b],.35,'#5a361a',[.05,.05]); }   // straps
    ink(X,[[-2.6,.6],[1,1.2],[3.6,.4]],1.1,'#8a5a2a',[.05,.05]); }
  else {   // sneaker
    const SN=[[-5.8,-1.5],[-6.6,2],[-7.2,6],[-7,9.2],[-5,10.2],[8,10.3],[19,10.2],[22,9.4],[22.6,7.6],[21,5.9],[17,4.6],[12,2.6],[7.5,.6],[3.6,-1.8],[-1,-2.2]];
    P(SN,o.shoe||'#ecebf4'); inside(X,SN,()=>{ fillS(X,[[-8,8.2],[24,8.2],[24,11],[-8,11]],o.sole||'#d4d2e2'); ink(X,[[-7.2,8.2],[22.5,8.2]],.3,L,[.02,.02]); fillS(X,[[-8,5.5],[24,6.8],[24,8.2],[-8,8.2]],o.shoeS||'#a9a7c4');
      fillS(X,[[1.5,4.6],[7,4.4],[13,6.3],[12,7.1],[6.5,5.7],[1.5,5.9]],o.stripe||'#3a4a90'); fillS(X,[[16.5,4.4],[23,7],[23,8.2],[17,8.2]],'rgba(255,255,255,.35)'); });
    for(let k=0;k<4;k++){ const a=[4.4+k*2.3,.3+k*.8]; ink(X,[a,[a[0]+1.5,a[1]-.6]],.55,'#5a5a80',[.1,.1]); }                        // laces
    ink(X,[[-6.2,-1],[-1,-2.1]],.9,o.shoeS||'#a9a7c4',[.1,.1]); }
  X.restore(); }
// a trouser leg (jeans) from the top of the frame down to the hem over the shoe collar
function jeansLeg(X,ank,knee,s,o){ const L=o.line||'#0c0e20', w0=6.0*s, w1=6.8*s;
  const dx=knee[0]-ank[0], dy=knee[1]-ank[1], l=Math.hypot(dx,dy), nx=-dy/l, ny=dx/l;
  const pts=[[ank[0]-nx*w0-dx*.0,ank[1]-ny*w0+1.2*s],[ank[0]+nx*w0*.9,ank[1]+ny*w0*.9+1.0*s],[knee[0]+nx*w1,knee[1]+ny*w1],[knee[0]-nx*w1,knee[1]-ny*w1]];
  X.save(); X.beginPath(); X.moveTo(...pts[0]); X.lineTo(...pts[1]); X.lineTo(...pts[2]); X.lineTo(...pts[3]); X.closePath(); X.fillStyle=o.col||'#3c4770'; X.fill(); X.lineWidth=o.px||2.2; X.strokeStyle=L; X.stroke();
  X.clip(); X.fillStyle=o.shade||'#262c4a'; X.beginPath(); X.moveTo(...pts[0]); X.lineTo(ank[0],ank[1]); X.lineTo(knee[0],knee[1]); X.lineTo(...pts[3]); X.closePath(); X.fill();
  for(let k=0;k<3;k++){ const t=.08+k*.07; const c=[lerp(ank[0],knee[0],t),lerp(ank[1],knee[1],t)]; ink(X,[[c[0]-nx*w0*.9,c[1]-ny*w0*.9],[c[0]+nx*w0*.2,c[1]+ny*w0*.2+.8*s],[c[0]+nx*w0*.9,c[1]+ny*w0*.9]],.32*s,'rgba(10,12,30,.6)',[.2,.3]); }   // stacked folds
  X.restore(); }
