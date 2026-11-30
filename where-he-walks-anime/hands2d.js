// ===== hands for close-ups: an open palm (fingers can curl) and the back of a hand (knuckles, nails) =====
// hand space: wrist at the origin, fingers along +x, units ~1 cm; s = px per unit; ang rotates; flip mirrors.
const HANDG={ palm:[[0,-3.2],[3.8,-4.2],[8.2,-3.6],[9.6,-.6],[9.2,2.6],[6.2,4.2],[2.2,3.6],[0,2.6]],
  F:[[[8.4,-3.4],[12.6,-4.6],[16.4,-5.0]],[[9.3,-1.4],[14.2,-1.9],[18.2,-1.8]],[[9.3,.8],[13.8,1.0],[17.2,1.6]],[[8.6,2.7],[12.0,3.4],[14.6,4.4]]],
  th:[[3.2,-3.6],[6.2,-6.6],[9.0,-8.6]] };
// curl a finger: the middle and tip swing toward the palm side (+y) and shorten (foreshortening as it bends toward the viewer)
function curlF(f,c){ const [b,m,t]=f; const ang=c*1.25, sh=1-.42*c;
  const rot=(p,o,a,k)=>{ const dx=(p[0]-o[0])*k, dy=(p[1]-o[1])*k; return [o[0]+dx*Math.cos(a)-dy*Math.sin(a),o[1]+dx*Math.sin(a)+dy*Math.cos(a)]; };
  const m2=rot(m,b,ang*.45,sh), t2=rot(rot(t,b,ang*.45,sh),m2,ang*.55,1); return [b,m2,t2]; }
function handPalm(X,x,y,s,ang,o={}){ const flip=!!o.flip, col=o.col||'#e0aa86', shade=o.shade||'#b57d66', line=o.line||'#3a2a40', c=o.curl||0, tc=o.thumb||0;
  X.save(); X.translate(x,y); X.rotate(ang); X.scale(flip?-s:s,s); X.lineJoin='round';
  const F=HANDG.F.map((f,i)=>curlF(f,c*(.8+.1*i))), th=HANDG.th.map((p,i)=>i===0?p:[p[0]+tc*(i*1.6),p[1]+tc*(i*2.4)]);
  const fw=o.fw||2.5, ol=o.px?o.px/s:.4, tw=fw*1.12;
  if(!o.thumbOnly){
    for(const f of F) ink(X,f,fw+2*ol,line,[.02,.28]); if(!o.noThumb) ink(X,th,tw+2*ol,line,[.02,.3]); fillS(X,HANDG.palm,line); X.lineWidth=2*ol; X.strokeStyle=line; pathOf(X,cr(HANDG.palm,true)); X.stroke();
    for(const f of F) ink(X,f,fw,col,[.02,.28]); if(!o.noThumb) ink(X,th,tw,col,[.02,.3]); fillS(X,HANDG.palm,col);
    inside(X,HANDG.palm,()=>fillS(X,[[0,1.2],[5,2.2],[9.4,1.6],[9.6,5],[0,5]],shade));
    const cw=o.px?ol*.7:.5; ink(X,[[2.6,-1.2],[5.4,-.2],[8.2,-.6]],cw*1.1,'rgba(110,60,45,.55)',[.3,.3]); ink(X,[[1.6,1.4],[4.4,1.0],[7.2,1.8]],cw,'rgba(110,60,45,.4)',[.3,.3]);   // palm creases
    for(const f of F){ const a=f[1]; ink(X,[[a[0]-fw*.16,a[1]-fw*.34],[a[0]+fw*.12,a[1]+fw*.34]],cw*.9,'rgba(110,60,45,.4)',[.3,.3]); }
    if(o.light){ X.save(); X.globalCompositeOperation='lighter'; ink(X,[[3,-3.4],[6.5,-3.9],[8.6,-3.4]],.9,o.light,[.3,.3]); X.restore(); } }
  else { // the thumb alone, drawn over other things: its outline stops at the palm so it grows out of the hand without a seam
    X.save(); const pp=new Path2D(); pp.rect(-60,-60,120,120); cr(HANDG.palm,true).forEach((q,i)=>i?pp.lineTo(q[0],q[1]):pp.moveTo(q[0],q[1])); pp.closePath(); X.clip(pp,'evenodd'); ink(X,th,tw+2*ol,line,[.02,.3]); X.restore(); ink(X,th,tw,col,[.02,.3]); }
  X.restore(); }
// the back of a hand: the same silhouette, knuckles, nails, the thumb tucked under; sleeve cuff drawn separately
function handBack(X,x,y,s,ang,o={}){ const flip=!!o.flip, col=o.col||'#ecbd9e', shade=o.shade||'#c08a70', line=o.line||'#2a1c28', c=o.curl||0;
  X.save(); X.translate(x,y); X.rotate(ang); X.scale(flip?-s:s,s); X.lineJoin='round';
  const F=HANDG.F.map((f,i)=>curlF(f,c*(.7+.15*i))), th=[[3.0,-2.6],[5.6,-4.4],[7.6,-5.2]];
  const fw=o.fw||2.45, ol=o.px?o.px/s:.38, tw=fw*1.12, cw=o.px?ol*.7:.45;
  ink(X,th,tw+2*ol,line,[.02,.3]); ink(X,th,tw,shade,[.02,.3]);                                  // thumb, tucked below and behind
  for(const f of F) ink(X,f,fw+2*ol,line,[.02,.25]); fillS(X,HANDG.palm,line); X.lineWidth=2*ol; X.strokeStyle=line; pathOf(X,cr(HANDG.palm,true)); X.stroke();
  for(const f of F) ink(X,f,fw,col,[.02,.25]); fillS(X,HANDG.palm,col);
  inside(X,HANDG.palm,()=>{ fillS(X,[[0,1.6],[5,2.6],[9.6,2.0],[9.6,5],[0,5]],shade); });
  for(const f of F){ const [b,m,t]=f; ink(X,[[b[0]-.4,b[1]-fw*.28],[b[0]+.3,b[1]],[b[0]-.4,b[1]+fw*.28]],cw,'rgba(120,70,60,.4)',[.3,.3]);     // knuckle
    X.save(); X.globalCompositeOperation='lighter'; X.fillStyle='rgba(255,236,220,.18)'; X.beginPath(); X.ellipse(b[0]+.3,b[1],fw*.3,fw*.22,0,0,7); X.fill(); X.restore();   // knuckle catch-light
    ink(X,[[m[0]-.2,m[1]-fw*.26],[m[0]+.15,m[1]+fw*.26]],cw*.85,'rgba(120,70,60,.35)',[.3,.3]);                                                    // finger joint
    const dx=t[0]-m[0], dy=t[1]-m[1], l=Math.hypot(dx,dy)||1, nx=t[0]-dx/l*1.3, ny=t[1]-dy/l*1.3;
    X.save(); X.translate(nx,ny); X.rotate(Math.atan2(dy,dx)); X.fillStyle='rgba(250,222,214,.95)'; X.beginPath(); X.ellipse(0,0,fw*.32,fw*.24,0,0,7); X.fill(); X.lineWidth=cw*.6; X.strokeStyle='rgba(120,70,60,.55)'; X.stroke(); X.restore(); }   // nails
  for(const k of [0,1,2,3]){ const b=F[k][0]; ink(X,[[b[0]-5.4,b[1]*.6-.2],[b[0]-1.2,b[1]]],cw*.7,'rgba(150,90,75,.3)',[.3,.3]); }       // tendons
  if(o.light){ X.save(); X.globalCompositeOperation='lighter'; ink(X,[[1,-3.0],[5,-3.8],[8.4,-3.3]],.8,o.light,[.3,.3]); X.restore(); }
  X.restore(); }
