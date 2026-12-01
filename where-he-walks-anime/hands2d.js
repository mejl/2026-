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
  const sp=o.spread??1, F=HANDG.F.map(f=>f.map(p=>[p[0],f[0][1]+(p[1]-f[0][1])*sp])).map((f,i)=>curlF(f,c*(.8+.1*i))), th=HANDG.th.map((p,i)=>i===0?p:[p[0]+tc*(i*1.6),p[1]+tc*(i*2.4)]);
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
  const sp=o.spread??1, F=HANDG.F.map(f=>f.map(p=>[p[0],f[0][1]+(p[1]-f[0][1])*sp])).map((f,i)=>{ const q=curlF(f,c*(.7+.15*i)); if(!o.fist) return q; const [b,m]=q; return [b,[b[0]+(m[0]-b[0])*.55,b[1]+(m[1]-b[1])*.55],[b[0]+(m[0]-b[0])*.62,b[1]+(m[1]-b[1])*.62]]; }), th=[[3.0,-2.6],[5.6,-4.4],[7.6,-5.2]];
  const fw=o.fw||2.45, ol=o.px?o.px/s:.38, tw=fw*1.12, cw=o.px?ol*.7:.45;
  ink(X,th,tw+2*ol,line,[.02,.3]); ink(X,th,tw,shade,[.02,.3]);                                  // thumb, tucked below and behind
  for(const f of F) ink(X,f,fw+2*ol,line,[.02,.25]); fillS(X,HANDG.palm,line); X.lineWidth=2*ol; X.strokeStyle=line; pathOf(X,cr(HANDG.palm,true)); X.stroke();
  for(const f of F) ink(X,f,fw,col,[.02,.25]); fillS(X,HANDG.palm,col);
  inside(X,HANDG.palm,()=>{ fillS(X,[[0,1.6],[5,2.6],[9.6,2.0],[9.6,5],[0,5]],shade); });
  for(const f of F){ const [b,m,t]=f; ink(X,[[b[0]-.4,b[1]-fw*.28],[b[0]+.3,b[1]],[b[0]-.4,b[1]+fw*.28]],cw,'rgba(120,70,60,.4)',[.3,.3]);     // knuckle
    X.save(); X.globalCompositeOperation='lighter'; X.fillStyle='rgba(255,236,220,.07)'; X.beginPath(); X.ellipse(b[0]+.3,b[1],fw*.36,fw*.26,0,0,7); X.fill(); X.restore();   // knuckle catch-light
    if(o.fist){ ink(X,[[t[0]-.3,t[1]-fw*.36],[t[0]+.25,t[1]],[t[0]-.3,t[1]+fw*.36]],cw*.9,'rgba(120,70,60,.45)',[.3,.3]); continue; }   // the fold where the finger turns under
    ink(X,[[m[0]-.2,m[1]-fw*.26],[m[0]+.15,m[1]+fw*.26]],cw*.85,'rgba(120,70,60,.35)',[.3,.3]);                                                    // finger joint
    const dx=t[0]-m[0], dy=t[1]-m[1], l=Math.hypot(dx,dy)||1, nx=t[0]-dx/l*1.3, ny=t[1]-dy/l*1.3;
    X.save(); X.translate(nx,ny); X.rotate(Math.atan2(dy,dx)); X.fillStyle='rgba(246,212,200,.8)'; X.beginPath(); X.ellipse(-.1,0,fw*.27,fw*.21,0,0,7); X.fill(); X.lineWidth=cw*.5; X.strokeStyle='rgba(120,70,60,.4)'; X.stroke(); X.restore(); }   // nails
  for(const k of [0,1,2,3]){ const b=F[k][0]; ink(X,[[b[0]-5.4,b[1]*.6-.2],[b[0]-1.2,b[1]]],cw*.7,'rgba(150,90,75,.3)',[.3,.3]); }       // tendons
  if(o.light){ X.save(); X.globalCompositeOperation='lighter'; ink(X,[[1,-3.0],[5,-3.8],[8.4,-3.3]],.8,o.light,[.3,.3]); X.restore(); }
  X.restore(); }
// ===== a hand seen from the palm side, fingers up (for hands raised toward the viewer): each finger is three phalanges that bend
// toward the viewer in 3D, so a fist reads correctly (knuckles end-on, the middle phalanges folded down over the palm, the thumb across them).
// curl: 0 open (fingers a little spread) .. 1 fist. Hand space: wrist at the origin, fingers toward -y, thumb on the -x side, units ~1 cm.
function _capsule(a,b,ra,rb,dir){ let ux=b[0]-a[0], uy=b[1]-a[1], l=Math.hypot(ux,uy); if(l<.02){ ux=dir[0]; uy=dir[1]; l=1; } ux/=l; uy/=l; const nx=-uy, ny=ux, an=Math.atan2(ny,nx);
  const P=new Path2D(); P.moveTo(a[0]+nx*ra,a[1]+ny*ra); P.lineTo(b[0]+nx*rb,b[1]+ny*rb); P.arc(b[0],b[1],rb,an,an+Math.PI,true); P.lineTo(a[0]-nx*ra,a[1]-ny*ra); P.arc(a[0],a[1],ra,an+Math.PI,an+2*Math.PI,true); P.closePath(); return P; }
const HANDF={ palm:[[-3.0,.4],[-4.0,-1.6],[-4.5,-4.2],[-4.3,-6.4],[-4.0,-8.4],[-3.2,-9.4],[-1.0,-9.9],[1.0,-9.7],[2.9,-9.0],[4.1,-7.6],[4.3,-5.0],[4.0,-2.2],[3.1,.4]],
  F:[{b:[-2.9,-9.0],a:-.13,L:[4.0,2.4,2.0],w:[1.95,1.82,1.66,1.42]},{b:[-.95,-9.4],a:-.02,L:[4.4,2.8,2.1],w:[2.05,1.9,1.72,1.48]},{b:[.98,-9.2],a:.08,L:[4.1,2.6,2.0],w:[1.92,1.78,1.62,1.4]},{b:[2.8,-8.4],a:.2,L:[3.2,2.0,1.8],w:[1.66,1.52,1.4,1.2]}],
  TH:{b:[-3.6,-4.2],L:[2.6,2.9,2.5],w:[2.7,2.25,2.0,1.72],open:[-2.25,-1.98,-1.8],fist:[-1.05,-.12,.25],dzo:[0,.3,.3],dzf:[2.6,1.8,.6]} };
function handFront(X,x,y,s,o={}){ const c=clamp(o.curl||0), flip=!!o.flip, col=o.col||'#e8b896', shade=o.shade||'#c08a6e', line=o.line||'#2a1c28', ol=(o.px||4)/s, cl='rgba(120,66,56,.5)';
  X.save(); X.translate(x,y); X.rotate(o.tilt||0); X.scale(flip?-s:s,s); X.lineJoin='round'; X.lineCap='round';
  const parts=[]; const bendO=[.06,.08,.05], bendF=[1.42,1.78,1.1];
  HANDF.F.forEach((f,i)=>{ const phi=f.a*(1.5-.9*c); let p=[f.b[0],f.b[1],0], Th=0;
    for(let k=0;k<3;k++){ Th+=lerp(bendO[k],bendF[k],Math.pow(c,1+.25*k)); const d=[Math.sin(phi)*Math.cos(Th),-Math.cos(phi)*Math.cos(Th),Math.sin(Th)], q=[p[0]+d[0]*f.L[k],p[1]+d[1]*f.L[k],p[2]+d[2]*f.L[k]];
      parts.push({a:p,b:q,ra:f.w[k]/2,rb:f.w[k+1]/2,z:(p[2]+q[2])/2,dir:[Math.sin(phi),-Math.cos(phi)],fin:i,k,Th}); p=q; } });
  { const T=HANDF.TH, tcu=clamp(o.thumbCurl??c); let p=[T.b[0],T.b[1],0]; for(let k=0;k<3;k++){ const an=lerp(T.open[k],T.fist[k],tcu), dz=lerp(T.dzo[k],T.dzf[k],tcu), sl=Math.sqrt(Math.max(.05,T.L[k]*T.L[k]-dz*dz)), q=[p[0]+Math.cos(an)*sl,p[1]+Math.sin(an)*sl,p[2]+dz];
      parts.push({a:p,b:q,ra:T.w[k]/2,rb:T.w[k+1]/2,z:(p[2]+q[2])/2+(k?.3:0),dir:[Math.cos(an),Math.sin(an)],thumb:true,k}); p=q; } }
  parts.forEach(p=>p.P=_capsule(p.a,p.b,p.ra,p.rb,p.dir));
  const PP=new Path2D(); cr(HANDF.palm,true).forEach((q,i)=>i?PP.lineTo(q[0],q[1]):PP.moveTo(q[0],q[1])); PP.closePath();
  const flat=parts.filter(p=>p.z<1.5), front=parts.filter(p=>p.z>=1.5).sort((a,b)=>a.z-b.z);
  // the flat hand (palm + the parts still lying in its plane) as one silhouette: outline everything, then fill everything
  X.lineWidth=2*ol; X.strokeStyle=line; X.stroke(PP); flat.forEach(p=>X.stroke(p.P));
  // each shape: skin, then the same hand-space shading (the heel and the pinky side a little darker; the light is behind the hands, above),
  // so where shapes overlap they match and the hand reads as one surface
  const g1=X.createLinearGradient(0,0,0,-14); g1.addColorStop(0,shade); g1.addColorStop(.45,'rgba(0,0,0,0)'); const g2=X.createLinearGradient(-5,0,5,0); g2.addColorStop(.55,'rgba(0,0,0,0)'); g2.addColorStop(1,shade);
  const skin=P=>{ X.fillStyle=col; X.fill(P); X.save(); X.clip(P); X.fillStyle=g1; X.fillRect(-9,-22,18,24); X.globalAlpha=.6; X.fillStyle=g2; X.fillRect(-9,-22,18,24); X.restore(); };
  skin(PP); flat.forEach(p=>skin(p.P));
  X.save(); X.clip(PP);
    // palm lines: the life line round the ball of the thumb, the head line, the heart line
    const crease=(P,w)=>{ X.strokeStyle=cl; X.lineWidth=w*ol; X.beginPath(); cr(P,false,10).forEach((q,i)=>i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1])); X.stroke(); };
    crease([[-3.6,-7.4],[-2.2,-5.6],[-1.6,-3.4],[-1.6,-1.0]],.9); crease([[-3.6,-7.3],[-1.0,-6.6],[1.6,-6.0],[2.8,-5.4]],.8); crease([[4.0,-7.2],[2.2,-7.7],[0,-8.0],[-1.6,-8.6]],.8);
    // the ball of the thumb: a soft shade along the inside of the life line, a lighter mound beside it
    X.save(); X.globalAlpha=.55; X.strokeStyle=shade; X.lineWidth=1.6; X.beginPath(); cr([[-2.9,-6.9],[-1.75,-5.3],[-1.25,-3.2],[-1.3,-.6]],false,10).forEach((q,i)=>i?X.lineTo(q[0]+.55,q[1]):X.moveTo(q[0]+.55,q[1])); X.stroke(); X.restore();
    X.save(); X.globalCompositeOperation='lighter'; { const rg=X.createRadialGradient(-2.6,-3.4,0,-2.6,-3.4,2.6); rg.addColorStop(0,'rgba(255,236,220,.13)'); rg.addColorStop(1,'rgba(255,236,220,0)'); X.fillStyle=rg; X.fillRect(-5.5,-7,6,7); } X.restore();
  X.restore();
  // the finger creases (drawn outside the palm clip so they show): a double crease at the base of each finger, single ones at the
  // two joints; and the soft pad of each fingertip
  flat.forEach(p=>{ if(p.thumb&&p.k===0) return; const n=[-p.dir[1],p.dir[0]], d=p.dir, w=p.k===0?.62:.5, cs=[[0,.0]].concat(p.k===0?[[0,-.42]]:[]);
    X.strokeStyle=cl; X.lineWidth=.75*ol; for(const [_,off] of cs){ const a=[p.a[0]+d[0]*(off+(p.k===0?.55:0)),p.a[1]+d[1]*(off+(p.k===0?.55:0))];
      X.beginPath(); X.moveTo(a[0]+n[0]*p.ra*w,a[1]+n[1]*p.ra*w); X.quadraticCurveTo(a[0]+d[0]*.18,a[1]+d[1]*.18,a[0]-n[0]*p.ra*w,a[1]-n[1]*p.ra*w); X.stroke(); }
    if(p.k===2&&!p.thumb){ X.save(); X.clip(p.P); X.globalCompositeOperation='lighter'; X.fillStyle='rgba(255,232,216,.045)'; X.beginPath(); X.ellipse(p.b[0]-d[0]*.9,p.b[1]-d[1]*.9,p.rb*.85,p.rb*1.25,Math.atan2(d[1],d[0])+Math.PI/2,0,7); X.fill(); X.restore(); } });
  // parts that have come forward (curled fingers, the thumb crossing over): each finger as one shape with its own outline, nearest last
  const groups={}; front.forEach(p=>{ const k=p.thumb?'T':p.fin; (groups[k]=groups[k]||{z:0,ps:[]}).ps.push(p); groups[k].z=Math.max(groups[k].z,p.z); });
  Object.values(groups).sort((a,b)=>a.z-b.z).forEach(G=>{ X.lineWidth=2*ol; X.strokeStyle=line; G.ps.forEach(p=>X.stroke(p.P)); X.fillStyle=col; G.ps.forEach(p=>X.fill(p.P));
    G.ps.forEach(p=>{ if(p.k===0) return; const n=[-p.dir[1],p.dir[0]]; X.strokeStyle=cl; X.lineWidth=.8*ol; X.beginPath(); X.moveTo(p.a[0]+n[0]*p.ra*.6,p.a[1]+n[1]*p.ra*.6); X.lineTo(p.a[0]-n[0]*p.ra*.6,p.a[1]-n[1]*p.ra*.6); X.stroke(); }); });
  X.restore(); }
