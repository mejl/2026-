// ===== character model: a 3D landmark head (for consistent turns) drawn in 2D anime style =====
// head units: half-width of the skull = 1. x right, y down, z toward the viewer.
const V3=(x,y,z)=>({x,y,z});
function rotY(p,a){ const c=Math.cos(a),s=Math.sin(a); return {x:p.x*c-p.z*s,y:p.y,z:p.x*s+p.z*c}; }
function rotX(p,a){ const c=Math.cos(a),s=Math.sin(a); return {x:p.x,y:p.y*c-p.z*s,z:p.y*s+p.z*c}; }
function mkView(cx,cy,S,yaw,pitch=0){ return { P:(p)=>{ const q=rotX(rotY(p,yaw),pitch); return [cx+q.x*S,cy+q.y*S,q.z]; }, S,yaw,pitch,cx,cy }; }
// face outline loop (front of the head), ordered around: right temple -> jaw -> chin -> left jaw -> left temple -> forehead
function faceLoop(chin=1){ const L=[]; const J=(x,y)=>[x*(1-(1-chin)*.6*clamp((y-.5)/.6)),y>.5?.5+(y-.5)*chin:y];
  const half=[[.96,-.2,.25],[.97,.1,.32],[.9,.38,.42],[.8,.62,.36],[.62,.86,.42],[.36,1.04,.55],[.12,1.14,.62]];
  half.forEach(p=>{ const q=J(p[0],p[1]); L.push(V3(q[0],q[1],p[2])); }); { const q=J(0,1.16); L.push(V3(0,q[1],.63)); } [...half].reverse().forEach(p=>{ const q=J(p[0],p[1]); L.push(V3(-q[0],q[1],p[2])); });
  [[-.9,-.55,.48],[-.55,-.86,.72],[0,-.96,.86],[.55,-.86,.72],[.9,-.55,.48]].forEach(p=>L.push(V3(p[0],p[1],p[2]))); return L; }
// visible silhouette of the face for a given view: project the loop; for the side turned away, pull the contour in to the
// brow / cheekbone / cheek "front" points so the far cheek reads as an anime 3/4 contour (brow bump, cheek dip, cheekbone, jaw)
function faceShape(v){ const loop=faceLoop(v.chin||1); const pts=loop.map(p=>v.P(p)); 
  const far=Math.sign(v.yaw)||1;              // yaw>0: face turns to screen-left, far side is the face's right (x>0)
  if(Math.abs(v.yaw)>.12){ const k=clamp((Math.abs(v.yaw)-.12)/.6);
    const fr=[[.62,-.12,.82],[.6,.2,.78],[.66,.42,.74],[.6,.68,.62],[.4,.92,.6],[.16,1.1,.64]].map(p=>v.P(V3(p[0]*far,p[1],p[2])));
    // replace the far half of the loop (indices 0..6 for far=+1, mirrored otherwise) by a blend toward the front contour
    for(let i=0;i<6;i++){ const idx=far>0?i+0:loop.length-1-5-i+1; }
    const n=loop.length; const farIdx=[]; for(let i=0;i<n;i++){ if(loop[i].x*far>.05&&loop[i].y>-.45) farIdx.push(i); }
    farIdx.forEach(i=>{ const p=loop[i]; let best=null,bd=1e9; fr.forEach(q=>{ const d=Math.abs(q[1]-pts[i][1]); if(d<bd){ bd=d; best=q; } }); if(best) pts[i]=[lerp(pts[i][0],best[0],k),pts[i][1],pts[i][2]]; }); }
  return pts.map(p=>[p[0],p[1]]); }
// ---------- palette ----------
const PAL={ skin:'#e2ac86', skinS:'#b97d66', skinS2:'#9c6152', skinL:'#f6d0ac', line:'#3a1e14', hair:'#3b2213', hairS:'#22120a', hairL:'#7c4e2e', hairLine:'#150a05', eyeW:'#fbf5ee', iris1:'#22120a', iris2:'#6b3f1c', iris3:'#d49a52', lip:'#b86a5e' };
// ---------- eye: anime construction (thick upper lash, tall iris, two highlights), foreshortened by facing ----------
function drawEye(X,v,side,o){ const C=V3(.4*side,.12,.82); const c=v.P(C); const n=rotY(V3(.35*side,0,.94),v.yaw); const face=clamp(n.z,.15,1);
  const S=v.S, ek=v.eyeK||1, w=.40*S*(.35+.65*face)*ek, h=.26*S*o.open*ek*(v.eyeH||1), cx=c[0], cy=c[1];
  if(n.z<.08) return; const inner=-side*Math.sign(Math.cos(v.yaw))||-side;
  const sx=(t)=>cx+t*w/2*(side*(v.yaw>=0?1:1));
  // eye shape: flatter, longer upper lid typical of an adult male anime face
  const E=[[cx-w/2,cy+.01*S],[cx-w*.28,cy-h*.5],[cx+w*.12,cy-h*.6],[cx+w/2,cy-h*.18],[cx+w*.36,cy+h*.4],[cx-w*.18,cy+h*.42]];
  if(side<0) E.forEach(p=>p[0]=cx-(p[0]-cx));
  const se=o.smileEye||0; E[4][1]-=h*.24*se; E[5][1]-=h*.24*se;
  if(o.open<.12){ if(o.happy){ ink(X,[[cx-w/2,cy+.03*S],[cx-w*.1,cy-.07*S],[cx+w/2,cy+.02*S]],.055*S,'#1c0c06',[.2,.2]); return; } ink(X,[[cx-w/2,cy],[cx,cy+h*.1+.01*S],[cx+w/2,cy-.01*S]],.05*S,'#1c0c06',[.15,.15]); return; }
  fillS(X,E,PAL.eyeW);
  const sh=o.shine||0, ix=cx+(o.lookX||0)*w*.22, iy=cy+(o.lookY||0)*h*.2+.01*S, irx=w*.24*(1+.1*sh), iry=.15*S*ek*(1+.12*sh);
  inside(X,E,()=>{ fillS(X,[[cx-w,cy-h],[cx+w,cy-h],[cx+w,cy-h*.18],[cx-w,cy-h*.1]],'#dcc9c2');
    const ig=X.createLinearGradient(0,iy-iry,0,iy+iry); const IR=v.iris||[PAL.iris1,PAL.iris2,PAL.iris3]; ig.addColorStop(0,IR[0]); ig.addColorStop(.5,IR[1]); ig.addColorStop(.88,IR[2]); ig.addColorStop(1,'#f0c07a');
    X.fillStyle=ig; X.beginPath(); X.ellipse(ix,iy,irx,iry,0,0,7); X.fill(); X.lineWidth=.012*S; X.strokeStyle='#160903'; X.stroke();
    X.fillStyle='#140803'; X.beginPath(); X.ellipse(ix,iy-.012*S,irx*.42,iry*.45,0,0,7); X.fill();
    X.fillStyle='rgba(255,226,170,.5)'; X.beginPath(); X.ellipse(ix,iy+iry*.6,irx*.72,iry*.22,0,0,7); X.fill();
    X.fillStyle='#fff'; X.beginPath(); X.ellipse(ix-irx*.36,iy-iry*.42,irx*.36,iry*.26,-.4,0,7); X.fill(); X.beginPath(); X.arc(ix+irx*.42,iy+iry*.3,irx*.15,0,7); X.fill();
    if(sh){ const ws=o.warmSide||1; X.fillStyle=`rgba(255,214,150,${.75*sh})`; X.beginPath(); X.ellipse(ix+ws*irx*.5,iy-iry*.05,irx*.2,iry*.32,ws*.3,0,7); X.fill();
      X.fillStyle='rgba(255,255,255,.9)'; X.beginPath(); X.arc(ix-irx*.05,iy+iry*.55,irx*.07,0,7); X.fill();
      X.strokeStyle=`rgba(170,215,255,${.8*sh})`; X.lineWidth=.022*S; X.beginPath(); X.moveTo(E[5][0],E[5][1]-.03*S); X.quadraticCurveTo((E[5][0]+E[4][0])/2,E[4][1]-.005*S,E[4][0],E[4][1]-.035*S); X.stroke(); } });
  // lash line, outer flick, lower lid and crease
  const up=[[E[0][0],E[0][1]],[E[1][0],E[1][1]],[E[2][0],E[2][1]],[E[3][0],E[3][1]],[E[3][0]+side*w*.12,E[3][1]+h*.28]];
  ink(X,up,.052*S*(.6+.4*face),'#1a0a05',[.08,.25]);
  ink(X,[[E[5][0],E[5][1]],[(E[5][0]+E[4][0])/2,E[4][1]+h*.06],[E[4][0],E[4][1]]],.014*S,'#4a261a',[.3,.3]);
  ink(X,[[E[1][0],E[1][1]-h*.42],[E[2][0],E[2][1]-h*.45],[E[3][0],E[3][1]-h*.3]],.011*S,'rgba(80,40,26,.65)',[.3,.3]);
  if(se>0) ink(X,[[E[5][0]-side*w*.05,E[5][1]+h*.38],[(E[5][0]+E[4][0])/2,E[4][1]+h*.5],[E[4][0]+side*w*.08,E[4][1]+h*.3]],.01*S,`rgba(150,80,60,${.45*se})`,[.35,.35]); }
// ---------- the whole head ----------
function drawHead(X,o){ const v=mkView(o.cx,o.cy,o.S,o.yaw,o.pitch||0), S=o.S, far=Math.sign(o.yaw)||1; v.chin=o.chinK||1; v.eyeK=o.eyeK||1; v.eyeH=o.eyeH||1; v.iris=o.iris||null;
  const P=(x,y,z)=>v.P(V3(x,y,z));
  // back hair mass (behind the head and neck): long, centre-parted, falls to the shoulders
  const backHair=[]; for(let i=0;i<=16;i++){ const a=-Math.PI*.5+i/16*Math.PI*2; backHair.push(v.P(V3(Math.cos(a)*1.12,-.25+Math.sin(a)*1.18,-.2+Math.abs(Math.sin(a))*.1))); }
  // back hair: tapered clumps hanging behind the shoulders (each a leaf from a root on the skull to a pointed tip)
  const leafP=(r0,r1,tip,bend,col)=>{ const a=v.P(V3(...r0)), b=v.P(V3(...r1)), t=v.P(V3(...tip)); const m1=[lerp(a[0],t[0],.55)+bend*S*.12,lerp(a[1],t[1],.55)], m2=[lerp(b[0],t[0],.55)+bend*S*.12,lerp(b[1],t[1],.55)];
    const q=[[a[0],a[1]],m1,[t[0],t[1]],m2,[b[0],b[1]]]; fillS(X,q,col); inkC(X,q,.018*S,PAL.hairLine); };
  if(o.hair==='short') drawHairShortBack(X,v,o);
  if(o.hair==='messy') drawHairMessy2Back(X,v,o); else if(o.hair==='messyOld') drawHairMessyBack(X,v,o); else if(o.hair!=='short'&&o.hair!=='v3') drawHairLongBack(X,v,o);
  if(o.hair==='v3'){   fillS(X,[P(-1.08,-.3,-.2),P(-1.12,.6,-.4),P(-1.0,1.5,-.5),P(-.4,1.6,-.7),P(.4,1.6,-.7),P(1.0,1.5,-.5),P(1.12,.6,-.4),P(1.08,-.3,-.2),P(.6,-1.1,-.3),P(-.6,-1.1,-.3)].map(p=>[p[0],p[1]]),PAL.hairS);
  const tips=[[-1.28,1.95,-.35,-1],[-.95,2.12,-.5,-.6],[-.5,2.02,-.7,-.3],[0,2.1,-.8,0],[.5,2.02,-.7,.3],[.95,2.12,-.5,.6],[1.28,1.95,-.35,1]];
  tips.forEach((tp,i)=>{ const x0=tp[0]*.78; leafP([x0-.22,.3,-.45],[x0+.22,.3,-.45],[tp[0],tp[1],tp[2]],tp[3]*.4,i%2?PAL.hairS:'#2a160c'); }); }
  // neck
  const nkK=o.neckK||1, nk=[P(-.42*nkK,.9,.05),P(-.46*nkK,1.9,0),P(.46*nkK,1.9,0),P(.42*nkK,.9,.05)].map(p=>[p[0],p[1]]);
  fillS(X,nk,PAL.skin); inside(X,nk,()=>{ if(o.neckShade){ // close-ups: the shadow the jaw (and beard) casts on the neck, ending in a soft V at the front, and the tendon lines
      const d=o.neckShade, q=(x,y)=>{ const p=P(x,y,.1); return [p[0],p[1]]; }; fillS(X,[q(-1,.8),q(1,.8),q(1,1.2+d*.5),q(.5,1.25+d*.8),q(0,1.3+d),q(-.5,1.25+d*.8),q(-1,1.2+d*.5)],PAL.skinS2);
      ink(X,[q(-.18,1.4+d),q(-.1,1.75)],.012*S,'rgba(110,60,45,.5)',[.3,.3]); ink(X,[q(.18,1.4+d),q(.1,1.75)],.012*S,'rgba(110,60,45,.5)',[.3,.3]); ink(X,[q(-.05,1.82),q(.05,1.82)],.014*S,'rgba(110,60,45,.45)',[.3,.3]); }
    else fillS(X,[[o.cx-S*2,o.cy+S*.7],[o.cx+S*2,o.cy+S*.7],[o.cx+S*2,o.cy+S*1.32],[o.cx-S*2,o.cy+S*1.2]],PAL.skinS2); });
  if(o.body) o.body(v,P);
  // face
  const F=faceShape(v); fillS(X,F,PAL.skin);
  inside(X,F,()=>{
    const lx=o.cx-S*1.1, rx=o.cx+S*1.1; const lg=X.createLinearGradient(lx,0,rx,0); lg.addColorStop(0,'rgba(255,224,190,.55)'); lg.addColorStop(.45,'rgba(255,224,190,0)'); X.fillStyle=lg; X.fillRect(lx,o.cy-S*1.4,S*2.2,S*2.8);
    // cel shadow on the side away from the key light (light from screen-left): a crisp shape following the cheek
    const LR=o.lightRight?-1:1, fs=o.faceShadow||0; const sh=[[.46-.16*fs,-1,.7],[.62-.2*fs,-.2,.8],[.6-.22*fs,.2,.82],[.7-.25*fs,.5,.72],[.55-.17*fs,.84,.55],[.3-.1*fs,1.06,.6],[1.4,1.4,0],[1.4,-1.2,0]].map(p=>P(p[0]*LR,p[1],p[2])).map(p=>[p[0],p[1]]);
    fillS(X,sh,PAL.skinS);
    // hair shadow across the forehead + under-jaw shadow
    for(const sd of [-1,1]) fillS(X,[P(.03*sd,-.98,.8),P(.3*sd,-.72,.92),P(.7*sd,-.36,.8),P(.94*sd,.12,.58),P(.86*sd,.3,.62),P(.62*sd,-.18,.84),P(.26*sd,-.52,.94),P(0,-.7,.95)].map(p=>[p[0],p[1]]),'rgba(160,98,80,.55)');   // shadow cast by the hair curtains, following their edge
    { const ls=((P(.5,0,.8)[0]<P(-.5,0,.8)[0])?1:-1)*(o.lightRight?-1:1); X.fillStyle='rgba(255,226,196,.32)'; for(const [x,y,rx,ry,r] of [[.32,-.5,.13,.045,-.2],[.56,.3,.1,.035,-.5]]){ const q=P(x*ls,y,.84); X.beginPath(); X.ellipse(q[0],q[1],S*rx,S*ry,r*ls,0,7); X.fill(); }
      const n0=P(.03*ls,.12,.95), n1=P(.03*ls,.42,1.0); ink(X,[[n0[0],n0[1]],[n1[0],n1[1]]],.02*S,'rgba(255,232,206,.85)',[.3,.3]); }
    X.save(); X.filter=`blur(${S*.05}px)`; X.fillStyle='rgba(220,120,105,.1)'; for(const sd of [-1,1]){ const q=P(.5*sd,.5,.78); X.beginPath(); X.ellipse(q[0],q[1],S*.15*(.4+.6*Math.max(.2,Math.cos(o.yaw+sd*.5))),S*.06,0,0,7); X.fill(); } X.restore(); });
  // silhouette ink on the far side + chin (anime leaves the light side mostly open)
  const sil=F.filter((p,i)=>true); ink(X,F.slice(0,15),.026*S,PAL.line,[.08,.08]);
  // near ear
  const earSide=-far; const ec=rotY(V3(1.0*earSide,.22,-.05),o.yaw); if(ec.z>-.2){ const e0=P(1.0*earSide,.05,-.05), e1=P(1.08*earSide,.22,-.1), e2=P(1.0*earSide,.44,-.02);
    const ear=[e0,[e1[0]+earSide*S*.03,e1[1]],e2,[lerp(e0[0],e2[0],.5)-earSide*S*.02,e1[1]]].map(p=>[p[0],p[1]]); fillS(X,ear,PAL.skinS); inkC(X,ear,.02*S,PAL.line); }
  // eyes, brows
  for(const sd of [-1,1]) drawEye(X,v,sd,{shine:o.shine||0,warmSide:o.warmSide||1,smileEye:o.smileEye||0,happy:o.happyEyes,open:o.blink||o.happyEyes?0:(o.eyeOpen??1),lookX:o.lookX||0,lookY:o.lookY||0});
  const sdK=o.sadK??(o.sad?1:0);   // how sad the brows/mouth are, 0..1 (so an expression can soften gradually)
  for(const sd of [-1,1]){ const n=rotY(V3(.35*sd,0,.94),o.yaw); if(n.z<.1) continue; const a=o.kind?P(.13*sd,-.25,.9):P(.12*sd,-.17-.08*sdK,.9), b=o.kind?P(.42*sd,-.31,.88):P(.42*sd,-.26-.02*sdK,.88), c=o.kind?P(.72*sd,-.21,.74):P(.72*sd,-.17+.05*sdK,.74); ink(X,sd*far<0?[[a[0],a[1]],[b[0],b[1]],[c[0],c[1]]]:[[a[0],a[1]],[b[0],b[1]],[c[0],c[1]]],.05*S*(.5+.5*n.z)*(o.kind?.72:1),'#2a160c',o.kind?[.35,.55]:[.06,.7]); }
  // nose: bridge shadow on the shadow side, small tip line, nostril
  { const t=P(0,.5,1.0), b0=P(.05*far,.15,.92); fillS(X,[[b0[0],b0[1]],[t[0]+far*S*.05,t[1]-S*.04],[t[0]+far*S*.02,t[1]+S*.04],[t[0]-far*S*.03,t[1]+S*.04],[t[0]+far*S*.02,t[1]-S*.06]],PAL.skinS);
    ink(X,[[t[0]-far*S*.07,t[1]+S*.045],[t[0],t[1]+S*.065],[t[0]+far*S*.05,t[1]+S*.05]],.022*S,PAL.line,[.3,.3]);
    X.fillStyle='rgba(255,240,220,.85)'; X.beginPath(); X.ellipse(t[0]-far*S*.03,t[1]-S*.02,S*.018,S*.035,0,0,7); X.fill(); }
  // mouth
  { const m=P(0,.81,.86), ml=P(-.17,.79,.82), mr=P(.17,.79,.82); const sm=o.smile||0; { const lp=P(0,.86,.84); X.fillStyle='rgba(170,80,66,.45)'; X.beginPath(); X.ellipse(lp[0],lp[1],S*.09*(.5+.5*Math.cos(o.yaw)),S*.022,0,0,7); X.fill(); }
    const sad=o.sadK??(o.sad?1:0); ink(X,[[ml[0],ml[1]-sm*S*.02+sad*S*.018],[m[0],m[1]+S*.02+sm*S*.02-sad*S*.03],[mr[0],mr[1]-sm*S*.02+sad*S*.018]],.022*S,'#4c2018',[.25,.25]);
    if(o.open){ fillS(X,[[ml[0]+S*.05,ml[1]+S*.01],[m[0],m[1]+S*.1*o.open],[mr[0]-S*.05,mr[1]+S*.01]],'#5a1e1a'); } }
  // age: soft lines (forehead, crow's feet, under-eye, nose-to-mouth); fem: lashes at the outer corners, coloured lips
  if(o.age){ const A=o.age, lc=`rgba(120,64,48,${.5*A})`, ln=(pts,w)=>ink(X,pts.map(p=>{ const q=P(...p); return [q[0],q[1]]; }),w*S,lc,[.3,.3]);
    for(const y of [-.62,-.52]) ln([[-.34,y,.93],[0,y-.02,.96],[.34,y,.93]],.012);
    for(const sd of [-1,1]){ if(rotY(V3(.35*sd,0,.94),o.yaw).z<.15) continue; ln([[.66*sd,.06,.76],[.78*sd,.1,.68]],.011); ln([[.66*sd,.16,.76],[.78*sd,.2,.68]],.01); ln([[.24*sd,.3,.9],[.42*sd,.33,.86],[.56*sd,.3,.8]],.011); ln([[.2*sd,.58,.94],[.3*sd,.74,.88],[.32*sd,.88,.84]],.014); } }
  if(o.fem){ for(const sd of [-1,1]){ const n=rotY(V3(.35*sd,0,.94),o.yaw); if(n.z<.15) continue; const e=P(.66*sd,.06,.76), e2=P(.74*sd,0,.7); ink(X,[[e[0],e[1]],[e2[0],e2[1]-.04*S]],.03*S,'#1a0a05',[.1,.6]); }
    const lp=P(0,.86,.86); X.fillStyle='rgba(205,95,100,.55)'; X.beginPath(); X.ellipse(lp[0],lp[1],S*.08*(.5+.5*Math.cos(o.yaw)),S*.026,0,0,7); X.fill(); }
  // beard + moustache (short, shaped, follows the jaw)
  if(o.beard){ const bd=[[.94,.12,.36],[.94,.4,.36],[.86,.66,.38],[.7,.9,.46],[.54,1.04,.52],[.36,1.14,.58],[.22,1.24,.63],[.08,1.2,.65],[-.06,1.28,.66],[-.2,1.22,.64],[-.36,1.14,.58],[-.54,1.04,.52],[-.7,.9,.46],[-.86,.66,.38],[-.94,.4,.36],[-.94,.12,.36],[-.86,.24,.46],[-.76,.5,.6],[-.56,.68,.74],[-.4,.775,.84],[-.27,.845,.88],[-.15,.895,.9],[0,.905,.9],[.15,.895,.9],[.27,.845,.88],[.4,.775,.84],[.56,.68,.74],[.76,.5,.6],[.86,.24,.46]].map(p=>P(p[0],p[1],p[2])).filter(p=>true);
    const bp=bd.map(p=>[p[0],p[1]]); fillS(X,bp,PAL.hair);
    inside(X,bp,()=>{ fillS(X,[P(.1*far,.5,.9),P(1.3*far,.4,.4),P(1.3*far,1.5,.3),P(.1*far,1.4,.6)].map(p=>[p[0],p[1]]),PAL.hairS); for(let i=-5;i<=5;i++){ const a=P(i*.13,.98+Math.abs(i)*.005,.8), b=P(i*.15,1.16-Math.abs(i)*.03,.66); ink(X,[[a[0],a[1]],[b[0],b[1]]],.013*S,'rgba(150,100,64,.6)',[.35,.35]); }
      { const ls=(P(.5,0,.8)[0]<P(-.5,0,.8)[0])?1:-1; const hb=[P(.78*ls,.5,.56),P(.6*ls,.86,.66),P(.4*ls,1.0,.74),P(.46*ls,.92,.72),P(.66*ls,.74,.62)].map(p=>[p[0],p[1]]); fillS(X,hb,'rgba(122,78,48,.75)'); } });
    inkC(X,bp,.012*S,PAL.hairLine);
    const mu=[P(-.4,.85,.82),P(-.3,.765,.87),P(-.18,.695,.92),P(-.07,.668,.95),P(0,.683,.96),P(.07,.668,.95),P(.18,.695,.92),P(.3,.765,.87),P(.4,.85,.82),P(.33,.86,.85),P(.25,.8,.89),P(.14,.772,.92),P(0,.776,.95),P(-.14,.772,.92),P(-.25,.8,.89),P(-.33,.86,.85)].map(p=>[p[0],p[1]]);
    fillS(X,mu,PAL.hair); inside(X,mu,()=>fillS(X,[P(.02*far,.6,.95),P(.5*far,.6,.8),P(.5*far,.9,.8),P(.02*far,.9,.95)].map(p=>[p[0],p[1]]),PAL.hairS)); inkC(X,mu,.01*S,PAL.hairLine); }
  if(o.hair==='short') drawHairShort(X,v,o,S); else if(o.hair==='messy') drawHairMessy2(X,v,o,S); else if(o.hair==='messyOld') drawHairMessy(X,v,o,S); else if(o.hair==='v3') drawHairV3(X,v,o,S); else (o.hairDetail?drawHairLongD:drawHairLong)(X,v,o,S);
  if(o.tear){ const sd=-far, a=P(.42*sd,.27,.84), b=P(.46*sd,.5,.8), c=P(.44*sd,.66,.78); ink(X,[[a[0],a[1]],[b[0],b[1]],[c[0],c[1]]],.035*S,'rgba(190,225,255,.85)',[.1,.4]); X.fillStyle='#fff'; X.beginPath(); X.arc(b[0]-S*.006,b[1],S*.008,0,7); X.fill(); }
  return v; }

// ---------- hair v3: layered clumps, each with a shadow half, root shade, angel-ring highlight and tapered ink edges ----------
const HC={ base:'#3b2213', shadow:'#24130b', deep:'#170b06', light:'#7e5130', shine:'#a8774c', line:'#140904', rim:'rgba(150,185,255,.85)' };
function hairClump(X,v,S,spine,w0,opt={}){
  const pts=spine.map(p=>{ const q=v.P(V3(p[0],p[1],p[2])); return [q[0],q[1]]; });
  const sp=cr(pts,false,10), n=sp.length, Lf=[], Rt=[];
  for(let i=0;i<n;i++){ const a=sp[Math.max(0,i-1)], b=sp[Math.min(n-1,i+1)]; let dx=b[0]-a[0], dy=b[1]-a[1]; const l=Math.hypot(dx,dy)||1; dx/=l; dy/=l; const t=i/(n-1);
    const w=w0*S*(t<.12?(.7+.3*t/.12):Math.pow(Math.max(0,1-(t-.12)/.88),.8))*.5;
    Lf.push([sp[i][0]-dy*w,sp[i][1]+dx*w]); Rt.push([sp[i][0]+dy*w,sp[i][1]-dx*w]); }
  const poly=Lf.concat(Rt.slice().reverse());
  pathOf(X,poly); X.fillStyle=opt.base||HC.base; X.fill();
  const mid=Math.floor(n/2), dark=((Lf[mid][0]>Rt[mid][0])!==!!opt.lightRight)?Lf:Rt, lit=dark===Lf?Rt:Lf;     // key light from screen-left: the right-hand half is in shadow
  X.save(); pathOf(X,poly); X.clip();
  // shadow half (crisp cel edge slightly off the spine), deeper shade near the scalp
  pathOf(X,sp.map((p,i)=>[lerp(p[0],dark[i][0],-.15),lerp(p[1],dark[i][1],-.15)]).concat(dark.slice().reverse())); X.fillStyle=opt.shadow||HC.shadow; X.fill();
  const r0=Math.floor(n*.14); pathOf(X,Lf.slice(0,r0).concat(Rt.slice(0,r0).reverse())); X.fillStyle=HC.deep; X.globalAlpha=.18; X.fill(); X.globalAlpha=1;
  // a second, thin long highlight streak lower down
  const st=[]; for(let i=Math.floor(n*.45);i<Math.floor(n*.75);i++) st.push([lerp(sp[i][0],lit[i][0],.55),lerp(sp[i][1],lit[i][1],.55)]);
  if(st.length>2) ink(X,st,.012*S,opt.streak||'rgba(140,96,60,.8)',[.4,.4]);
  X.restore();
  // ink: tapered lines along both edges (thicker on the shadow side), meeting at the tip
  ink(X,dark,.024*S,HC.line,[.08,.35]); ink(X,lit,.015*S,HC.line,[.08,.35]);
  if(opt.rim){ X.save(); X.globalCompositeOperation='lighter'; ink(X,dark.slice(Math.floor(n*.2)),.012*S,HC.rim,[.3,.4]); X.restore(); }
  return poly; }
function drawHairV3(X,v,o,S){ const far=Math.sign(o.yaw)||1, P=(x,y,z)=>v.P(V3(x,y,z));
  // scalp base under the clumps
  const cr0=[[-.92,-.6,.5],[-.72,-1.08,.3],[0,-1.3,.25],[.72,-1.08,.3],[.92,-.6,.5],[.5,-.98,.66],[0,-1.08,.7],[-.5,-.98,.66]].map(p=>{ const r=P(p[0],p[1],p[2]); return [r[0],r[1]]; });
  fillS(X,cr0,HC.base); inkC(X,cr0,.02*S,HC.line);
  // clumps from the centre part, back ones first; the near side gets two that fall forward over the shoulder
  const H=(k)=>.5+.5*Math.sin(k*12.9898)*.5;
  const order=[]; for(const sd of [far,-far]) for(let k=5;k>=0;k--) order.push([sd,k]);
  for(const [sd,k] of order){ if(k%2===1&&k<5) continue; const t=k/5;
    const root=[.04*sd,lerp(-.98,-1.26,t),lerp(.8,.2,t)];
    const a=k===0?[sd*.36,-.74,.9]:[sd*lerp(.5,.62,t),lerp(-1.02,-1.12,t),lerp(.72,.18,t)];
    const b=k===0?[sd*.8,-.3,.72]:[sd*lerp(.92,1.0,t),lerp(-.5,-.55,t),lerp(.56,0,t)];
    const c=[sd*lerp(1.04,1.12,t),lerp(.35,.3,t),lerp(.42,-.12,t)];
    const tip=[sd*lerp(1.06,1.3,t)+sd*.06*Math.sin(k*2.1),lerp(1.35,1.75,t)+.18*Math.sin(k*3.7),lerp(.36,-.2,t)];
    hairClump(X,v,S,[root,a,b,c,tip],lerp(.46,.5,t)*(k===0?1.12:1),{rim:sd===far&&k<3,base:k>=4?'#2c180e':k>=2?'#341d10':HC.base,shadow:k>=2?'#1c0e07':HC.shadow});
  }
  // near side: hair over the front of the shoulder
  const nsd=-far; for(const [dx,ln] of [[0,0],[.16,.25]]){ hairClump(X,v,S,[[nsd*.9,-.6,.6],[nsd*(1.06+dx),.2,.5],[nsd*(1.1+dx),1.1,.62],[nsd*(1.18+dx),1.9+ln,.7],[nsd*(1.12+dx),2.6+ln,.72]],.4,{hiEnd:.25}); }
  // a few loose strands
  for(const sd of [-1,1]) ink(X,[P(.3*sd,-1.02,.8),P(.66*sd,-.7,.74),P(.94*sd,.0,.6),P(1.0*sd,.9,.5)].map(p=>[p[0],p[1]]),.01*S,HC.line,[.3,.4]);
  // angel-ring shine: tapered light strokes following the crown curve, a gap at the part, stronger on the lit side
  for(let i=0;i<5;i++){ const u0=-1+i*.42+.04, u1=u0+.3; if(Math.abs(u0+.15)<.12) continue; const pts=[]; for(let k=0;k<=6;k++){ const u=lerp(u0,u1,k/6); const ang=u*1.25; const p=P(Math.sin(ang)*.9,-1.04-.06*Math.cos(ang*1.6)+((i%2)?.025:0),Math.cos(ang)*.5); pts.push([p[0],p[1]]); }
    const litK=(Math.sin(u0*1.25)*far<0)?1:.55; ink(X,pts,.075*S*litK,`rgba(176,128,84,${.95*litK})`,[.45,.45]); }
  for(const sd of [-1,1]){ const st=[P(.03*sd,-.96,.86),P(.14*sd,-.7,.94),P(.2*sd,-.44,.95),P(.16*sd,-.3,.94)].map(p=>[p[0],p[1]]); ink(X,st,.016*S,HC.line,[.15,.5]); }
  // part line
  const pa=P(0,-1.22,.45), pb=P(0,-.95,.84); ink(X,[[pa[0],pa[1]],[pb[0],pb[1]]],.014*S,HC.line,[.2,.2]); }

// long hair, detailed (for close-ups; o.hairDetail): the sides flare a little toward the shoulders, the ends are tapered locks of
// different lengths with real points (the plain version's zigzag is smoothed into round blobs), five lock lines a side with soft shade
// beside them for volume, a smooth shine band that dips where the locks part. No loose strands.
function drawHairLongD(X,v,o,S){ const {H2,P3}=_hairFrames(v), L=o.hairLen??(o.fem?2.35:1.9), C=HC, lr=o.lightRight?-1:1;
  const arc=[]; for(let a=0;a<=180;a+=8){ const r=a*Math.PI/180; arc.push(H2(1.1*Math.cos(r),-.22-1.1*Math.sin(r))); }
  const zf=x=>.95-.42*x*x;
  const hairline=[[-.92,-.22],[-.8,-.42],[-.56,-.56],[-.28,-.64],[-.08,-.72],[0,-.84],[.08,-.72],[.28,-.64],[.56,-.56],[.8,-.42],[.92,-.22]].map(([x,y])=>P3(x,y,zf(x)+.02));
  const innerL=[H2(-.7,1.38),P3(-.86,.72,.38),P3(-.93,.36,.4),P3(-.95,.02,.42)], innerR=[P3(.95,.02,.42),P3(.93,.36,.4),P3(.86,.72,.38),H2(.7,1.38)];
  const TIP=[[1.19,.0],[1.1,-.11],[1.0,.07],[.89,-.09],[.79,-.03],[.71,-.3]];   // outer -> inner: tip, notch, tip...
  const tips=sd=>TIP.map(([x,dy])=>H2(sd*x,L+dy)), outer=sd=>[H2(sd*1.13,.38),H2(sd*1.17,.95),H2(sd*1.2,1.5)];
  const poly=[...arc, ...outer(-1), ...tips(-1), ...innerL, ...hairline, ...innerR, ...tips(1).reverse(), ...outer(1).reverse()];
  const kk=[...arc.map(()=>0), ...outer(-1).map(()=>-.04), ...TIP.map((_,i)=>i%2?.13:-.13), ...innerL.map(()=>0), ...hairline.map(()=>0), ...innerR.map(()=>0), ...TIP.map((_,i)=>i%2?-.13:.13), ...outer(1).map(()=>.04)];
  const hp=()=>{ X.beginPath(); _pathCurve(X,poly,kk); X.closePath(); };
  hp(); X.fillStyle=C.base; X.fill();
  X.save(); hp(); X.clip();
    fillS(X,[H2(lr*.28,-1.6),H2(lr*1.6,-1.6),H2(lr*1.6,L+.4),H2(lr*.95,L+.4),H2(lr*.98,.9),H2(lr*.82,-.1),H2(lr*.5,-.85)],C.shadow);
    ink(X,[...innerL,...hairline,...innerR],.2*S,C.shadow,[.02,.02]); ink(X,[...innerL.slice(1),...hairline,...innerR.slice(0,-1)],.07*S,C.deep||C.shadow,[.02,.02]);
    // locks: each from the part, over the crown, down the side to a notch between two tips; a soft shade strip beside each line
    for(const sd of [-1,1]) for(let k=0;k<5;k++){ const f=k/4, ni=[1,1,3,3,4][k], nx=TIP[ni][0], ny=L+TIP[ni][1];
      const q=[H2(sd*(.03+.02*k),-1.27+.01*k),H2(sd*(.36+.15*k),-1.2+.07*k),H2(sd*(.76+.08*k),-.82+.1*k),H2(sd*(.97+.04*f),-.2+.06*k),H2(sd*(nx+.04*(1-f)),.75),H2(sd*nx,ny-.06)];
      X.save(); X.globalAlpha=.32; ink(X,q.map(p=>[p[0]+sd*.035*S,p[1]]),.07*S,C.shadow,[.3,.4]); X.restore();
      ink(X,q,.013*S,C.line,[.35,.25]); }
    // the shine: a smooth band across the crown, dipping into a point where each lock parts; brighter on the lit side
    for(const sd of [-1,1]){ const lit=sd===-lr?1:.5, B=[]; for(let a=97;a<=152;a+=3){ const r=(sd<0?a:180-a)*Math.PI/180; B.push(H2(.9*Math.cos(r),-.22-.9*Math.sin(r))); }
      for(let a=152;a>=97;a-=3){ const r=(sd<0?a:180-a)*Math.PI/180, f=(a-97)/55, dip=.08*Math.pow(Math.max(0,Math.sin(f*Math.PI*3)),4)*(f>.05&&f<.95?1:0); B.push(H2((.8-dip)*Math.cos(r),-.22-(.8-dip)*Math.sin(r))); }
      X.globalAlpha=.85*lit; X.beginPath(); B.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1])); X.closePath(); X.fillStyle=C.light; X.fill(); X.globalAlpha=1;
      ink(X,B.slice(2,16).map(p=>[p[0],p[1]+.02*S]),.016*S,C.shine||C.light,[.3,.3]); }
  X.restore();
  // ink: the silhouette, then a lighter edge round the face; the centre part and two fine wisps at the part
  X.lineJoin='round'; X.strokeStyle=C.line; X.lineWidth=.026*S; hp(); X.stroke();
  ink(X,[...innerL,...hairline,...innerR],.02*S,C.line,[.05,.05]);
  ink(X,[H2(0,-1.3),P3(0,-.84,.97)],.016*S,C.line,[.2,.1]);
  for(const sd of [-1,1]) ink(X,[P3(sd*.04,-.84,.97),P3(sd*.16,-.68,.97),P3(sd*.24,-.5,.95)],.01*S,C.line,[.1,.7]); }
// ---------- short, messy anime hair (young character): bangs to the brows, side clumps over the ears ----------
function drawHairShort(X,v,o,S){ const far=Math.sign(o.yaw)||1, P=(x,y,z)=>v.P(V3(x,y,z)); const C=o.hairCol||{base:'#22263c',shadow:'#141626',light:'#4b5585'};
  // back of the head
  const cr0=[[-.96,-.5,.5],[-.74,-1.12,.3],[0,-1.32,.25],[.74,-1.12,.3],[.96,-.5,.5],[.5,-1.0,.68],[0,-1.08,.72],[-.5,-1.0,.68]].map(p=>{ const r=P(p[0],p[1],p[2]); return [r[0],r[1]]; });
  fillS(X,cr0,C.base);
  // side clumps (over the ears, to the jaw)
  for(const sd of [far,-far]) for(const [dz,ty] of [[-.25,.42],[0,.3],[.22,.16]]) hairClump(X,v,S,[[.62*sd,-1.12,.4+dz],[.98*sd,-.6,.38+dz],[1.06*sd,-.05,.28+dz],[1.02*sd,ty,.3+dz]],.42,{base:C.base,shadow:C.shadow,rim:sd===far});
  // bangs: five clumps from the crown, pointed tips at brow height, slightly irregular (skipped under a hat)
  if(!o.noBangs){ const bx=[-.62,-.32,-.02,.28,.58], tipY=[-.24,-.14,-.2,-.1,-.26];
  bx.forEach((x,i)=>{ const j=.05*Math.sin(i*2.3); hairClump(X,v,S,[[x*.6,-1.18,.5],[x*.95,-.92,.86],[x*1.06+j,-.56,.96],[x*1.1+j*1.5+.04*(i-2),tipY[i],.97]],.4,{base:C.base,shadow:C.shadow}); }); }
  // shine
  for(let i=0;i<4;i++){ const u0=-.9+i*.48, pts=[]; for(let k=0;k<=5;k++){ const u=u0+k*.05; const p=P(Math.sin(u)*.86,-1.02-.05*Math.cos(u*1.5),Math.cos(u)*.55); pts.push([p[0],p[1]]); } ink(X,pts,.06*S,C.light,[.45,.45]); }
  // a couple of loose strands sticking out (messy)
  for(const sd of [-1,1]){ const q=[P(.2*sd,-1.28,.3),P(.34*sd,-1.42,.2),P(.5*sd,-1.4,.15)].map(p=>[p[0],p[1]]); ink(X,q,.03*S,C.base,[.2,.6]); ink(X,q,.01*S,'#0c0d16',[.2,.6]); } }

function drawHairShortBack(X,v,o){ const P=(x,y,z)=>v.P(V3(x,y,z)); const C=o.hairCol||{shadow:'#141626'};
  const bk=[[-.96,-.3,-.1],[-.96,.3,-.3],[-.58,.62,-.6],[0,.7,-.7],[.58,.62,-.6],[.96,.3,-.3],[.96,-.3,-.1],[.72,-1.12,-.2],[0,-1.34,-.1],[-.72,-1.12,-.2]].map(p=>{ const r=P(p[0],p[1],p[2]); return [r[0],r[1]]; });
  fillS(X,bk,C.shadow); inkC(X,bk,.02*v.S,'#0c0d16'); }

// ================= hair v4 (30 Nov): built like studio anime hair - one solid mass with a clean silhouette, a few big pointed
// locks, an underside shadow, a cel shadow on the side away from the light and one shine band; no loose strips or gaps =========
// H2: a screen-aligned frame at the head centre (head units), for the silhouette; P3: the head's own 3D frame, for edges on the face
function _hairFrames(v){ const c0=v.P(V3(0,0,-.05)), S=v.S; return { H2:(x,y)=>[c0[0]+x*S,c0[1]+y*S], P3:(x,y,z)=>{ const r=v.P(V3(x,y,z)); return [r[0],r[1]]; } }; }
function _pathRaw(X,pts){ X.beginPath(); pts.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1])); X.closePath(); }
// long hair behind the head and shoulders (drawn before the neck and body)
function drawHairLongBack(X,v,o){ const {H2}=_hairFrames(v), L=o.hairLen??(o.fem?2.35:1.9), C=HC;
  const P=[]; for(let a=180;a>=0;a-=10){ const r=a*Math.PI/180; P.push(H2(1.08*Math.cos(r),-.22-1.08*Math.sin(r))); }
  P.push(H2(1.14,.5),H2(1.12,1.2),H2(1.06,L),H2(.7,L+.1),H2(.35,L-.05),H2(0,L+.08),H2(-.35,L-.05),H2(-.7,L+.1),H2(-1.06,L),H2(-1.12,1.2),H2(-1.14,.5));
  fillS(X,P,C.shadow); inkC(X,P,.022*v.S,C.line); }
function drawHairLong(X,v,o,S){ const {H2,P3}=_hairFrames(v), L=o.hairLen??(o.fem?2.35:1.9), C=HC, lr=o.lightRight?-1:1;   // lr: +1 light from screen-left
  const arc=[]; for(let a=0;a<=180;a+=8){ const r=a*Math.PI/180; arc.push(H2(1.1*Math.cos(r),-.22-1.1*Math.sin(r))); }
  const zf=x=>.95-.42*x*x;
  const hairline=[[-.92,-.22],[-.8,-.42],[-.56,-.56],[-.28,-.64],[-.08,-.72],[0,-.84],[.08,-.72],[.28,-.64],[.56,-.56],[.8,-.42],[.92,-.22]].map(([x,y])=>P3(x,y,zf(x)+.02));
  const innerL=[H2(-.7,1.38),P3(-.86,.72,.38),P3(-.93,.36,.4),P3(-.95,.02,.42)], innerR=[P3(.95,.02,.42),P3(.93,.36,.4),P3(.86,.72,.38),H2(.7,1.38)];
  const tips=sd=>[H2(sd*.7,L-.3),H2(sd*.8,L-.02),H2(sd*.9,L-.16),H2(sd*1.0,L+.04),H2(sd*1.1,L-.1)];
  const poly=[...arc, H2(-1.14,.4), H2(-1.13,1.1), ...tips(-1).reverse(), ...innerL, ...hairline, ...innerR, ...tips(1), H2(1.13,1.1), H2(1.14,.4)];
  fillS(X,poly,C.base);
  inside(X,poly,()=>{
    // cel shadow on the side away from the light, its edge following the fall of the hair
    fillS(X,[H2(lr*.28,-1.6),H2(lr*1.6,-1.6),H2(lr*1.6,L+.4),H2(lr*.95,L+.4),H2(lr*.98,.9),H2(lr*.82,-.1),H2(lr*.5,-.85)],C.shadow);
    // underside shade along the face opening and inside the locks
    ink(X,[...innerL,...hairline,...innerR],.2*S,C.shadow,[.02,.02]); ink(X,[...innerL.slice(1),...hairline,...innerR.slice(0,-1)],.07*S,C.deep||C.shadow,[.02,.02]);
    // a few long flow lines: from the part over the crown, and down each lock
    for(const sd of [-1,1]){ for(let k=0;k<3;k++){ const q=[H2(sd*.04,-1.24),H2(sd*(.42+.14*k),-1.2+.05*k),H2(sd*(.86+.06*k),-.75+.06*k),H2(sd*(1.02+.03*k),-.15)]; ink(X,q,.014*S,C.line,[.25,.5]); }
      for(let k=0;k<3;k++){ const x=sd*(.84+.1*k); ink(X,[H2(x+sd*.06,.1),H2(x,.9),H2(x-sd*.02,L-.15-.1*k)],.013*S,C.line,[.3,.4]); } }
    // the shine band across the crown (broken at the part), stronger on the lit side
    for(const sd of [-1,1]){ const lit=sd===-lr?1:.55, B=[]; for(let a=96;a<=150;a+=6){ const r=(sd<0?a:180-a)*Math.PI/180; B.push(H2(.86*Math.cos(r),-.22-.86*Math.sin(r))); }
      const B2=[]; for(let a=150;a>=96;a-=6){ const r=(sd<0?a:180-a)*Math.PI/180, j=(a/6)%2?.06:0; B2.push(H2((.74-j)*Math.cos(r),-.22-(.74-j)*Math.sin(r))); }
      X.globalAlpha=.9*lit; fillS(X,[...B,...B2],C.light); X.globalAlpha=1; ink(X,B.slice(1,-1).map(p=>[p[0],p[1]+.03*S]),.02*S,C.shine||C.light,[.3,.3]); } });
  // ink: a heavier outer silhouette, a lighter edge round the face
  ink(X,[H2(-1.14,.4),...arc.slice().reverse(),H2(1.14,.4)].reverse(),.03*S,C.line,[.02,.02]);
  for(const sd of [-1,1]) ink(X,[H2(sd*1.14,.4),H2(sd*1.13,1.1),...tips(sd).slice().reverse()],.026*S,C.line,[.02,.4]);
  ink(X,[...innerL,...hairline,...innerR],.02*S,C.line,[.05,.05]);
  for(const sd of [-1,1]) ink(X,tips(sd),.018*S,C.line,[.1,.1]);
  // the centre part and two fine wisps
  ink(X,[H2(0,-1.3),P3(0,-.84,.97)],.016*S,C.line,[.2,.1]);
  for(const sd of [-1,1]) ink(X,[P3(sd*.04,-.84,.97),P3(sd*.16,-.68,.97),P3(sd*.24,-.5,.95)],.01*S,C.line,[.1,.7]); }

// short messy hair (the young person): a spiky silhouette, five big pointed bangs over the brows, side locks over the ears
function drawHairMessy2Back(X,v,o){ const {H2}=_hairFrames(v), C=o.hairCol, S=v.S;
  const P=[]; for(let a=200;a>=-20;a-=10){ const r=a*Math.PI/180; P.push(H2(1.07*Math.cos(r),-.25-1.07*Math.sin(r))); }
  P.push(H2(.92,.2),H2(.7,.66),H2(.5,.46),H2(.28,.8),H2(.04,.52),H2(-.2,.78),H2(-.45,.48),H2(-.68,.68),H2(-.92,.2));
  const nArc=23, kb=P.map((_,i)=>i<nArc-1?0:.15); X.beginPath(); _pathCurve(X,P,kb); X.closePath(); X.fillStyle=C.shadow; X.fill(); X.lineJoin='round'; X.lineWidth=.024*S; X.strokeStyle=C.deep||'#0c0e1e'; X.stroke(); }
// a path through the points with every edge bowed the same way (k = bow as a fraction of the edge length): straight polygons read as
// paper cut-outs; bowing all edges in one rotational sense turns the spikes into swept, flame-shaped clumps
function _pathCurve(X,P,k,closed=true,move=true){ const n=P.length, m=closed?n:n-1; if(move) X.moveTo(P[0][0],P[0][1]);
  for(let i=0;i<m;i++){ const p=P[i], q=P[(i+1)%n], dx=q[0]-p[0], dy=q[1]-p[1], kk=Array.isArray(k)?k[i%k.length]:k; X.quadraticCurveTo((p[0]+q[0])/2-dy*kk,(p[1]+q[1])/2+dx*kk,q[0],q[1]); } }
function drawHairMessy2(X,v,o,S){ const {H2,P3}=_hairFrames(v), C=o.hairCol, lr=o.lightRight?-1:1, LINE='#0b0c18';
  // the crown: swept spikes of varied length round the top of the head (valley, tip, valley...), one cowlick on top
  const crown=[], SP=[[172,1.2,-2],[151,1.3,1],[128,1.24,-1],[106,1.38,2],[84,1.28,0],[62,1.34,-2],[38,1.25,1],[14,1.19,0]];
  const pol=(a,r)=>{ const q=a*Math.PI/180; return H2(r*Math.cos(q),-.25-r*Math.sin(q)); };
  crown.push(pol(186,1.04)); SP.forEach(([a,r,j])=>{ crown.push(pol(a+8,1.05)); crown.push(pol(a-6+j,r-.04)); }); crown.push(pol(-2,1.05));
  const zf=x=>.96-.42*x*x;
  // the fringe: locks of different widths and lengths, one longer lock falling between the eyes
  const bangs=[[.9,-.42],[.78,-.18],[.64,-.5],[.5,-.1],[.36,-.52],[.22,-.22],[.12,-.5],[-.02,.05],[-.2,-.56],[-.36,-.12],[-.52,-.5],[-.7,-.22],[-.9,-.42]].map(([x,y])=>P3(x,y,zf(x)+.03));
  const sideR=[H2(1.1,-.12),H2(1.22,.08),H2(1.07,.06),H2(1.05,.36),H2(.97,.14),P3(.93,.08,.42),P3(.93,-.2,.48)], sideL=[P3(-.93,-.2,.48),P3(-.93,.08,.42),H2(-.97,.14),H2(-1.05,.36),H2(-1.07,.06),H2(-1.22,.08),H2(-1.1,-.12)];
  const poly=[...crown, ...sideR, ...bangs, ...sideL], KC=.13, KB=-.12;
  const kk=[...crown.map(()=>KC), ...sideR.map(()=>.1), ...bangs.map(()=>KB), ...sideL.map(()=>-.1)];
  const hairPath=()=>{ X.beginPath(); _pathCurve(X,poly,kk); X.closePath(); };
  hairPath(); X.fillStyle=C.base; X.fill();
  X.save(); hairPath(); X.clip();
    // cel shadow on the side away from the light, its edge following the clumps
    X.beginPath(); _pathCurve(X,[H2(lr*.32,-1.8),H2(lr*1.8,-1.8),H2(lr*1.8,.8),H2(lr*.7,.8),H2(lr*.55,.1),H2(lr*.66,-.35),H2(lr*.4,-.62),H2(lr*.5,-1.0),H2(lr*.24,-1.3)],.12*lr); X.closePath(); X.fillStyle=C.shadow; X.fill();
    // underside shade along the fringe and side locks
    ink(X,[...sideR.slice(5),...bangs,...sideL.slice(0,2)],.17*S,C.shadow,[.02,.02]); ink(X,bangs,.06*S,C.deep||C.shadow,[.02,.02]);
    // clump separations: curved, tapering strokes from the fringe notches up into the hair, and from the crown whorl out toward the spikes
    [2,4,6,8,10].forEach((i,j)=>{ const n=bangs[i], c0=H2(0,0), up=[n[0]+(n[0]-c0[0])*.14, n[1]-(.45+.1*(j%2))*S]; ink(X,[n,[lerp(n[0],up[0],.5)+(j%2?.04:-.03)*S,lerp(n[1],up[1],.5)],up],.016*S,LINE,[.05,.8]); });
    const wh=H2(.18,-1.0); SP.forEach(([a,r],i)=>{ if(i%2) return; const e=pol(a+8,1.05), m=[lerp(wh[0],e[0],.55),lerp(wh[1],e[1],.55)], dx=e[0]-wh[0], dy=e[1]-wh[1]; ink(X,[wh,[m[0]-dy*.12,m[1]+dx*.12],e],.013*S,LINE,[.7,.2]); });
    // the shine: a soft band round the crown broken into clumps, each piece with a smooth top and a lower edge that dips into two points
    for(const [a0,a1] of [[150,124],[116,86],[78,50]]){ const lit=((a0+a1)/2>90)===(lr>0)?1:.55, B=[];
      for(let a=a0;a>=a1;a-=3) B.push(pol(a,.97)); const span=a0-a1;
      for(let a=a1;a<=a0;a+=3){ const f=(a-a1)/span, dip=.05+.11*Math.pow(Math.max(0,Math.sin(f*Math.PI*2)),3)*(f>.08&&f<.92?1:0); B.push(pol(a,.9-dip)); }
      X.globalAlpha=.9*lit; X.beginPath(); B.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1])); X.closePath(); X.fillStyle=C.light; X.fill(); X.globalAlpha=1; }
  X.restore();
  // ink: the silhouette heavier, the fringe edge and side locks lighter
  X.lineJoin='round'; X.strokeStyle=LINE; X.lineWidth=.028*S; X.beginPath(); _pathCurve(X,[...crown,...sideR.slice(0,4)],[...crown.map(()=>KC),.1,.1,.1,.1],false); X.stroke();
  X.beginPath(); _pathCurve(X,[...sideL.slice(3),crown[0]],-.1,false); X.stroke();
  X.lineWidth=.02*S; X.beginPath(); _pathCurve(X,[...sideR.slice(3),...bangs,...sideL.slice(0,4)],[.1,.1,.1,.1,...bangs.map(()=>KB),-.1,-.1,-.1,-.1],false); X.stroke(); X.lineJoin='round'; }
