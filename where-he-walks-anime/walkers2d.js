// ===== townspeople walking (3/4, facing screen-left like Him and the young person): the old man and the woman from the window =====
// body space: metres, origin on the ground under the body, x to screen-right, y up. phase: 0 = far leg forward, .5 = near leg forward.
// arms swing against the legs; heads come from the shared head rig with each person's own look (people2d.js).
function tubeM(pts,ws){ const n=pts.length, A=[], B=[]; for(let i=0;i<n;i++){ const a=pts[Math.max(0,i-1)], b=pts[Math.min(n-1,i+1)]; let dx=b[0]-a[0], dy=b[1]-a[1]; const l=Math.hypot(dx,dy)||1; dx/=l; dy/=l;
  A.push([pts[i][0]-dy*ws[i]/2,pts[i][1]+dx*ws[i]/2]); B.push([pts[i][0]+dy*ws[i]/2,pts[i][1]-dx*ws[i]/2]); } return A.concat(B.reverse()); }
function townWalk(X,o){ const who=o.who, u=o.u, ox=o.ox, oy=o.oy, ph=((o.phase||0)%1+1)%1, tB=(1-Math.cos(ph*Math.PI*2))/2, bob=.011*Math.sin(tB*Math.PI);
  const OLD=who==='old', stoop=OLD?.045:0;
  const T=(x,y)=>[ox+(x-stoop*clamp((y-.85)/.55))*u,oy-(y+bob*clamp(y/.6))*u], L=pts=>pts.map(p=>T(p[0],p[1])), lw=a=>a*u;
  const look=o.look||(OLD?LOOK_OLD:LOOK_WOMAN), SK=look.pal.skin, SKS=look.pal.skinS, SKL=look.pal.line;
  const C=OLD?{line:'#1c180e',top:{b:'#5a5242',s:'#3c3628',d:'#2c281e',l:'#7a7058'},leg:{b:'#3a3a46',s:'#26262f'},shoe:'#6a4a32'}
             :{line:'#3a1424',top:{b:'#b8566a',s:'#8a3a52',d:'#6a2a40',l:'#d47a8a'},leg:{b:'#2e2840',s:'#1e1a2c'},shoe:'#4a1c2a',skirt:{b:'#3a3e6e',s:'#282b52',d:'#1c1e3c',l:'#565ca0'}};
  if(o.col) Object.assign(C,o.col); const LINE=C.line;
  const part=(pts,col,shadows,inner,w=.0036)=>{ fillS(X,pts,col); if(shadows) inside(X,pts,()=>shadows.forEach(([sh,c])=>fillS(X,sh,c))); if(inner) inside(X,pts,inner); inkC(X,pts,lw(w),LINE); };
  // legs: hip -> knee -> ankle (the old man takes shorter steps)
  const st=OLD?.78:1;
  const legAt=k=>{ const knee=[lerp(-.1,.06,k)*st,lerp(.46,.45,k)], ank=[lerp(-.19,.17,k)*st,lerp(.075,.1,k)+lerp(0,.03,k)], ang=-lerp(.22,-.42,k)*st; return {knee,ank,ang}; };
  const legs=[{hip:[-.05,.88],k:tB,far:true},{hip:[.06,.87],k:1-tB,far:false}];
  const legW=OLD?[.15,.12,.09]:[.12,.085,.06];
  const drawLeg=g=>{ const l=legAt(g.k), h=g.hip, kn=l.knee, an=l.ank, c=g.far?{b:C.leg.s,s:C.leg.s}:{b:C.leg.b,s:C.leg.s};
    const P=tubeM([[h[0],h[1]],[kn[0],kn[1]],[an[0],an[1]+.03]],legW);
    part(L(P),c.b,[[L([[h[0]+.03,h[1]+.1],[h[0]+.2,h[1]+.1],[kn[0]+.2,kn[1]],[an[0]+.2,an[1]],[an[0]+.02,an[1]+.03],[kn[0]+.02,kn[1]]]),c.s]],
      OLD?()=>{ ink(X,L([[kn[0]-.04,kn[1]+.03],[kn[0],kn[1]-.005],[kn[0]+.045,kn[1]+.02]]),lw(.0022),'rgba(10,10,20,.5)',[.2,.3]); }:null,.0032);
    const a=T(an[0],an[1]); X.save(); X.translate(a[0],a[1]); X.scale(-1,1); sideFoot(X,0,0,u/100*(OLD?.76:.6),l.ang,{kind:'sneaker',px:lw(.003),shoe:g.far?shadeHex(C.shoe,.75):C.shoe}); X.restore(); };
  // an arm swinging from the shoulder: theta from vertical, + = forward (screen-left); the forward arm bends more at the elbow
  const arm=(sh,th,near)=>{ const bend=.12+.35*Math.max(0,th), up=.29, fo=OLD?.26:.25;
    const el=[sh[0]-Math.sin(th)*up,sh[1]-Math.cos(th)*up], fa=th+bend, wr=[el[0]-Math.sin(fa)*fo,el[1]-Math.cos(fa)*fo];
    const W=OLD?[.105,.09,.075]:[.085,.07,.058], col=near?C.top:{b:C.top.s,s:C.top.d,d:C.top.d,l:C.top.s};
    const SL=tubeM([sh,el,wr],W);
    // the hand: a relaxed mitten, fingers loosely curled, the thumb on the forward side
    const hd=fa+.12, dx=-Math.sin(hd), dy=-Math.cos(hd), nx=-dy, ny=dx, at=(a,b)=>[wr[0]+dx*a+nx*b,wr[1]+dy*a+ny*b], hw=OLD?.03:.025;
    const HAND=[at(-.01,-hw),at(.045,-hw*1.15),at(.085,-hw*.8),at(.1,0),at(.085,hw*.9),at(.04,hw*1.1),at(-.01,hw)];
    const TH=[at(.0,-hw*.8),at(.035,-hw*1.6),at(.06,-hw*1.5),at(.045,-hw*.9)];
    const sgn=Math.sign(nx)||1;   // which side is forward on screen
    const thumbSide=(-sgn>0)?TH:[at(.0,hw*.8),at(.035,hw*1.6),at(.06,hw*1.5),at(.045,hw*.9)];
    part(L(thumbSide),near?SK:SKS,null,null,.0028); part(L(HAND),near?SK:SKS,[[L([at(-.02,hw*.2),at(.12,hw*.2),at(.12,hw*2),at(-.02,hw*2)]),SKS]],()=>{ ink(X,L([at(.06,-hw*.5),at(.08,-hw*.2)]),lw(.0016),'rgba(80,40,30,.5)',[.2,.2]); },.0028);
    part(L(SL),col.b,[[L([[sh[0]+.03,sh[1]+.1],[sh[0]+.3,sh[1]+.1],[wr[0]+.3,wr[1]],[wr[0]+.02,wr[1]],[el[0]+.025,el[1]]]),col.s]],
      ()=>{ ink(X,L([[el[0]-.04,el[1]+.03],[el[0]+.005,el[1]-.01],[el[0]+.04,el[1]+.02]]),lw(.0022),'rgba(10,10,20,.45)',[.2,.3]); },.0034);
    // the cuff
    ink(X,L([[wr[0]-nx*W[2]*.5+dx*.015,wr[1]-ny*W[2]*.5+dy*.015],[wr[0]+nx*W[2]*.5+dx*.015,wr[1]+ny*W[2]*.5+dy*.015]]),lw(.003),LINE,[.1,.1]); };
  const thN=lerp(.3,-.26,tB)*(OLD?.75:.85), thF=lerp(-.26,.3,tB)*(OLD?.75:.85);
  const body=()=>{
    // far arm behind everything
    arm(OLD?[-.13,1.3]:[-.12,1.27],thF,false);
    legs.forEach(drawLeg);
    if(!OLD){ // the skirt: A-line to mid-calf, the hem swinging a little behind the step
      const sw=.018*Math.sin(ph*Math.PI*2-.9), fw=lerp(-.04,.04,tB);
      const SKT=L([[-.125,.99],[.125,.99],[.155,.84],[.185,.55],[.2+sw,.365],[.1+sw,.345],[.0+sw,.34],[-.1+sw+fw,.345],[-.2+sw+fw,.365],[-.18,.55],[-.15,.84]]);
      part(SKT,C.skirt.b,[[L([[.05,1.0],[.3,1.0],[.3,.2],[.08+sw,.2],[.08,.6],[.06,.9]]),C.skirt.s],[L([[.16,1.0],[.3,1.0],[.3,.2],[.19+sw,.2],[.17,.6]]),C.skirt.d]],
        ()=>{ for(const [x0,x1] of [[-.06,-.12],[.02,.04],[-.13,-.21],[.1,.16]]) ink(X,L([[x0,.9],[x0+(x1-x0)*.5,.62],[x1+sw,.34]]),lw(.0022),'rgba(14,14,40,.55)',[.25,.15]);
          ink(X,L([[-.2,.55],[-.12,.62],[-.06,.8]]),lw(.004),'rgba(140,150,230,.35)',[.3,.3]); },.0034); }
    // torso: the jacket (old man, collar up) / the cardigan open over a cream blouse (woman)
    if(OLD){
      const TOR=L([[-.15,1.36],[-.19,1.27],[-.185,1.08],[-.17,.9],[-.175,.72],[.15,.71],[.17,.9],[.18,1.1],[.19,1.28],[.13,1.37],[.04,1.4],[-.07,1.4]]);
      part(TOR,C.top.b,[[L([[.03,1.5],[.3,1.5],[.3,.6],[.06,.6],[.07,1.0],[.05,1.25]]),C.top.s],[L([[.14,1.5],[.3,1.5],[.3,.6],[.16,.6],[.17,1.1]]),C.top.d],[L([[-.2,1.36],[-.08,1.41],[-.01,1.39],[-.1,1.32],[-.19,1.29]]),C.top.l]],
        ()=>{ ink(X,L([[-.03,1.37],[-.025,1.05],[-.02,.72]]),lw(.0024),'rgba(16,12,6,.6)',[.05,.05]);   // the jacket front
          for(const y of [1.2,1.02,.86]){ const b=T(-.045,y); X.fillStyle='#2a2418'; X.beginPath(); X.arc(b[0],b[1],lw(.008),0,7); X.fill(); }
          part(L([[-.15,.98],[-.07,.98],[-.07,.86],[-.15,.86]]),C.top.s,null,null,.0022);                                                     // a patch pocket
          for(const [a,b] of [[[-.12,1.2],[-.1,1.12]],[[.09,1.25],[.12,1.12]],[[-.13,.8],[-.06,.76]]]) ink(X,L([a,b]),lw(.002),'rgba(16,12,6,.45)',[.3,.3]); },.0038);
      // the collar turned up round the neck
      for(const sd of [-1,1]){ const CL=L([[.02*sd-.01,1.39],[.13*sd-.01,1.37],[.15*sd-.01,1.47],[.07*sd-.01,1.5],[.02*sd-.01,1.45]]); part(CL,sd>0?C.top.s:C.top.l,null,null,.003); }
    } else {
      const TOR=L([[-.13,1.33],[-.165,1.25],[-.15,1.1],[-.125,.99],[-.15,.86],[-.16,.8],[.15,.8],[.145,.88],[.12,.99],[.145,1.1],[.16,1.25],[.12,1.34],[.04,1.37],[-.06,1.37]]);
      part(TOR,C.top.b,[[L([[.03,1.5],[.3,1.5],[.3,.6],[.06,.6],[.07,1.0],[.05,1.25]]),C.top.s],[L([[.12,1.5],[.3,1.5],[.3,.6],[.14,.6],[.15,1.1]]),C.top.d],[L([[-.17,1.33],[-.07,1.38],[-.01,1.36],[-.1,1.3],[-.17,1.27]]),C.top.l]],
        ()=>{ // the blouse in the open front: a V at the neck, then a narrow band down to the hem
          const BL=L([[-.075,1.36],[.035,1.36],[.0,1.12],[-.005,.8],[-.045,.8],[-.04,1.12]]); fillS(X,BL,'#f4ece2'); inside(X,BL,()=>fillS(X,L([[-.02,1.4],[.1,1.4],[.1,.7],[-.02,.7]]),'#d6cad8'));
          fillS(X,L([[-.05,1.37],[.012,1.37],[-.02,1.27]]),SK);
          ink(X,L([[-.075,1.36],[-.04,1.12],[-.045,.8]]),lw(.0024),LINE,[.05,.05]); ink(X,L([[.035,1.36],[.0,1.12],[-.005,.8]]),lw(.0024),LINE,[.05,.05]);
          for(const y of [1.06,.96,.86]){ const b=T(-.055,y); X.fillStyle='#f0e2c8'; X.beginPath(); X.arc(b[0],b[1],lw(.007),0,7); X.fill(); }
          ink(X,L([[-.155,.84],[.0,.83],[.15,.84]]),lw(.003),'rgba(60,16,30,.55)',[.1,.1]);                                                    // the ribbed hem
          for(const [a,b] of [[[-.1,1.2],[-.085,1.1]],[[.08,1.22],[.1,1.1]]]) ink(X,L([a,b]),lw(.002),'rgba(60,16,30,.45)',[.3,.3]); },.0036);
    }
    // near arm in front
    arm(OLD?[.13,1.3]:[.12,1.27],thN,true); };
  const hx=ox-(stoop+.01)*u, hy=oy-((OLD?1.475:1.45)+bob)*u, hS=u*(OLD?.12:.112);
  const opt=Object.assign(OLD?{cx:hx,cy:hy,S:hS,yaw:-.3,pitch:.1,chinK:.95,eyeK:.82,eyeH:.85,iris:['#1a1612','#4a4038','#8a7a66'],age:1,kind:true,beard:true,hair:'short',noBangs:true,hairCol:{base:'#b8b4c0',shadow:'#86828e',light:'#e6e2ec'},lookX:-.6,lookY:.3,neckK:1.05,smile:.6,smileEye:.5,body}
                            :{cx:hx,cy:hy,S:hS,yaw:-.28,pitch:.02,chinK:.86,eyeK:1.1,eyeH:1.05,iris:['#1c0e08','#5a3418','#c48a52'],fem:true,kind:true,lookX:-.7,lookY:.3,neckK:.78,smile:.6,smileEye:.45,body},o.headOpt||{});
  return withLook(look,()=>{ const v=drawHead(X,opt); if(OLD&&!o.noHat) drawBeanie(X,v,hS,0); return v; }); }
// darken a #rrggbb colour by k (0..1)
function shadeHex(h,k){ const n=parseInt(h.slice(1),16), r=(n>>16)&255, g=(n>>8)&255, b=n&255; return '#'+[r,g,b].map(c=>Math.round(c*k).toString(16).padStart(2,'0')).join(''); }
// ===== children running (3/4, facing screen-left): a run cycle with a forward lean, bent pumping arms, knees lifting high =====
// o.kid: {h: body height scale, look (palettes for the head), coat:{b,s,d,l}, legs:{b,s}, shoe, line, hem (coat length below the hip), head:{...head-rig options}}
function kidRun(X,o){ const u=o.u, ox=o.ox, oy=o.oy, K=o.kid, hs=K.h||1, ph=((o.phase||0)%1+1)%1, TAU=Math.PI*2, lean=.2;
  const Lt=.245*hs, Ls=.235*hs, hipY=.51*hs, shY=hipY+.36*hs, LINE=K.line||'#1a1020';
  // a leg at phase p: thigh angle a (+ = forward), knee flex k (high while the leg swings through, low at contact)
  const legJ=p=>{ const a=.62*Math.sin(TAU*p), k=.25+1.15*Math.max(0,Math.sin(TAU*p+1.9)), hip=[0,hipY], kn=[-Math.sin(a)*Lt,hipY-Math.cos(a)*Lt], an=[kn[0]-Math.sin(a-k)*Ls,kn[1]-Math.cos(a-k)*Ls]; return {a,k,hip,kn,an,ang:a-k}; };
  const nearL=legJ(ph), farL=legJ(ph+.5), off=.065*hs-Math.min(nearL.an[1],farL.an[1])+.025*hs*Math.max(0,Math.cos(TAU*ph*2));   // the lowest foot on the ground, a little lift in mid-stride
  const T=(x,y)=>[ox+(x-lean*Math.max(0,y-hipY))*u,oy-(y+off)*u], L=pts=>pts.map(p=>T(p[0],p[1])), lw=a=>a*u;
  const part=(pts,col,shadows,inner,w=.0036)=>{ fillS(X,pts,col); if(shadows) inside(X,pts,()=>shadows.forEach(([sh,c])=>fillS(X,sh,c))); if(inner) inside(X,pts,inner); inkC(X,pts,lw(w),LINE); };
  const drawLeg=(J,far)=>{ const c=far?{b:K.legs.s,s:K.legs.s}:K.legs, P=tubeM([[J.hip[0]+(far?-.03:.03),J.hip[1]],J.kn,[J.an[0],J.an[1]+.02]],[.11*hs,.08*hs,.062*hs]);
    part(L(P),c.b,[[L([[J.hip[0]+.04,J.hip[1]+.1],[.4,J.hip[1]+.1],[.4,J.an[1]-.1],[J.an[0]+.02,J.an[1]],[J.kn[0]+.025,J.kn[1]]]),c.s]],null,.0032);
    const a=T(J.an[0],J.an[1]); X.save(); X.translate(a[0],a[1]); X.scale(-1,1); sideFoot(X,0,0,u/100*.52*hs,-(J.ang*.8+.1),{kind:'sneaker',px:lw(.003),shoe:far?shadeHex(K.shoe,.72):K.shoe}); X.restore(); };
  // arms: upper arm swings against the same-side leg, the elbow bent about 80 degrees, small fists
  const armJ=(p,sh)=>{ const b=.85*Math.sin(TAU*(p+.5)), el=[sh[0]-Math.sin(b)*.17*hs,sh[1]-Math.cos(b)*.17*hs], fa=b+1.35, wr=[el[0]-Math.sin(fa)*.15*hs,el[1]-Math.cos(fa)*.15*hs]; return {sh,el,wr}; };
  const drawArm=(A,far)=>{ const col=far?{b:K.coat.s,s:K.coat.d}:K.coat, look=K.look.pal;
    const f=T(A.wr[0]-.01,A.wr[1]); X.fillStyle=far?look.skinS:look.skin; X.strokeStyle=LINE; X.lineWidth=lw(.003); X.beginPath(); X.arc(f[0],f[1],lw(.036*hs),0,7); X.fill(); X.stroke();
    part(L(tubeM([A.sh,A.el,A.wr],[.09*hs,.075*hs,.065*hs])),col.b,[[L([[A.sh[0]+.03,A.sh[1]+.1],[.5,A.sh[1]+.1],[.5,A.wr[1]-.2],[A.wr[0]+.02,A.wr[1]],[A.el[0]+.025,A.el[1]]]),col.s]],null,.0032); };
  const body=()=>{
    drawArm(armJ(ph+.5,[-.08*hs,shY-.02]),true);
    drawLeg(farL,true); drawLeg(nearL,false);
    // the coat / hoodie: shoulders to the hem, flaring a little with the run
    const hem=hipY-(K.hem||0), fl=.02*Math.sin(TAU*ph*2);
    const TOR=L([[-.12*hs,shY+.01],[-.16*hs,shY-.06],[-.15*hs,hipY+.15],[-.155*hs-fl,hem],[.15*hs+fl,hem-.01],[.15*hs,hipY+.15],[.16*hs,shY-.05],[.11*hs,shY+.02],[.0,shY+.04]]);
    part(TOR,K.coat.b,[[L([[.03,shY+.2],[.4,shY+.2],[.4,hem-.1],[.06,hem-.1],[.05,hipY+.2]]),K.coat.s],[L([[-.18,shY+.04],[-.06,shY+.06],[.0,shY+.03],[-.1,shY-.03],[-.17,shY-.05]]),K.coat.l]],
      ()=>{ ink(X,L([[-.02,shY+.02],[-.015,hipY+.1],[-.01,hem]]),lw(.0024),'rgba(10,8,20,.5)',[.05,.05]); if(K.trim) for(const y of [shY-.12,hipY+.12]){ const b=T(-.05,y); X.fillStyle=K.trim; X.beginPath(); X.arc(b[0],b[1],lw(.012),0,7); X.fill(); } },.0036);
    if(K.hood) part(L([[-.09,shY+.02],[-.07,shY+.09],[.0,shY+.11],[.09,shY+.08],[.11,shY+.02],[.03,shY+.03]]),K.coat.b,[[L([[.0,shY+.2],[.2,shY+.2],[.2,shY],[.02,shY+.03]]),K.coat.s]],null,.0032);
    drawArm(armJ(ph,[.09*hs,shY-.02]),false); };
  const hx=T(-.01,shY+.17*hs)[0], hy=T(0,shY+.17*hs)[1], hS=u*.135*Math.sqrt(hs);
  const opt=Object.assign({cx:hx,cy:hy,S:hS,yaw:-.3,pitch:.05,chinK:.78,eyeK:1.25,eyeH:1.15,kind:true,neckK:.7,smile:.9,open:.45,lookX:-.5,lookY:.1,body},K.head||{},o.headOpt||{});
  return withLook(K.look,()=>drawHead(X,opt)); }
const KID_GIRL={h:.95,line:'#2a1810',hem:.18,coat:{b:'#f2c230',s:'#c8901c',d:'#9a6a12',l:'#ffe27a'},legs:{b:'#3a3a6a',s:'#262650'},shoe:'#d8343a',trim:'#2a1810',
  look:{pal:{skin:'#f4caa8',skinS:'#d49a82',skinS2:'#b07a64',skinL:'#ffe2cc',line:'#4a2418',hair:'#5a2e18',hairS:'#381a0c',hairLine:'#1c0a06'},hc:{base:'#5a2e18',shadow:'#381a0c',deep:'#200e06',light:'#9a5a32',shine:'#c08050',line:'#1c0a06'}},
  head:{fem:true,iris:['#1c0e08','#6a3a18','#d0904a']}};
const KID_BOY={h:1.0,line:'#1c1018',hem:-.02,hood:true,coat:{b:'#d8424a',s:'#a82a3a',d:'#7a1a2a',l:'#ff7a72'},legs:{b:'#3a4a78',s:'#283458'},shoe:'#f0f0f4',
  look:{pal:{skin:'#d8a07a',skinS:'#ae7860',skinS2:'#8e5c48',line:'#3a1e14'}},
  head:{hair:'messy',hairCol:{base:'#1c1a2a',shadow:'#0e0c18',deep:'#06060e',light:'#4a4a70'},iris:['#101018','#3a2a1a','#8a6a4a']}};
const KID_SMALL={h:.82,line:'#10201a',hem:.04,coat:{b:'#4aa86a',s:'#2e7a4a',d:'#1e5a36',l:'#8ad89a'},legs:{b:'#4a3a2a',s:'#32261a'},shoe:'#3a6ad8',trim:'#f0e070',
  look:{pal:{skin:'#c8865c',skinS:'#9e6044',skinS2:'#7e4a34',line:'#3a1e14'}},
  head:{hair:'short',noBangs:false,hairCol:{base:'#16120e',shadow:'#0a0806',light:'#4a3a2a'},iris:['#0e0a06','#2a1a0c','#6a4a2a']}};
// ===== people seen from behind, walking away (for high wide shots): simple shapes that read at 150-300 px tall =====
// look: {kind:'robe'|'coat'|'hoodie'|'skirt', top:[b,s], bottom:[b,s], shoe, skin, hair:{col:[b,s], style:'long'|'short'|'messy'|'beanie'|'pony'}, h, w, hat}
function backWalk(X,o){ const u=o.u, ox=o.ox, oy=o.oy, K=o.look, h=K.h||1, wd=K.w||1, ph=((o.phase||0)%1+1)%1, TAU=Math.PI*2, sn=Math.sin(TAU*ph), bob=.012*Math.abs(Math.cos(TAU*ph));
  const T=(x,y)=>[ox+x*wd*u,oy-(y*h+(y>.5?bob:0))*u], L=pts=>pts.map(p=>T(p[0],p[1])), lw=a=>a*u, LINE=K.line||'#141020';
  const part=(pts,col,sh,w=.004)=>{ fillS(X,L(pts),col); if(sh) inside(X,L(pts),()=>fillS(X,L(sh[0]),sh[1])); inkC(X,L(pts),lw(w),LINE); };
  const RB=K.kind==='robe', SK=K.kind==='skirt';
  // legs and feet: the foot stepping away sits a little higher on screen, the trailing heel lifts and shows its sole
  for(const sd of [-1,1]){ const f=sd*sn, fy=.07+.06*Math.max(0,f), lift=.05*Math.max(0,-f), x=sd*.085;
    if(!RB){ part([[x-.065,.86],[x+.065,.86],[x+.05,fy+.05],[x-.05,fy+.05]],sd<0?K.bottom[1]:K.bottom[0],[[[x+.0,.9],[x+.1,.9],[x+.1,0],[x+.02,0]],K.bottom[1]]); }
    const fp=T(x,fy+lift*.5); X.fillStyle=K.shoe; X.strokeStyle=LINE; X.lineWidth=lw(.004); X.beginPath(); X.ellipse(fp[0],fp[1],lw(.055),lw(.04+.02*(lift>0?1:0)),0,0,7); X.fill(); X.stroke();
    if(lift>0.01){ X.fillStyle='rgba(30,20,30,.7)'; X.beginPath(); X.ellipse(fp[0],fp[1]+lw(.01),lw(.04),lw(.022),0,0,7); X.fill(); } }
  // arms swinging (from behind: the hand rises and falls a little)
  const arm=sd=>{ const s=-sd*sn, sh=[sd*.18,1.36], hd=[sd*.22,.84+.06*Math.max(0,s)-.02*Math.max(0,-s)], el=[sd*.23,1.1];
    backHand(hd,sd); part(tubeM([sh,el,hd],[.09,.08,.07]),RB?'#efe6d4':K.top[1]);
    if(!RB){ const c0=T(hd[0]-.04,hd[1]+.035), c1=T(hd[0]+.04,hd[1]+.035); X.strokeStyle='rgba(0,0,0,.28)'; X.lineWidth=lw(.006); X.beginPath(); X.moveTo(c0[0],c0[1]); X.lineTo(c1[0],c1[1]); X.stroke(); } };
  // the back of a relaxed hand hanging from the sleeve: fingers together and a little curled, the thumb a bump on the inner edge
  const backHand=(hd,sd)=>{ const w=.028, P=[[hd[0]-w,hd[1]+.01],[hd[0]-w*1.12,hd[1]-.06],[hd[0]-w*.8,hd[1]-.112],[hd[0]+sd*.004,hd[1]-.127],[hd[0]+w*.8,hd[1]-.112],[hd[0]+w*1.12,hd[1]-.06],[hd[0]+w,hd[1]+.01]].map(p=>T(p[0],p[1]));
    X.fillStyle=K.skin; X.strokeStyle=LINE; X.lineWidth=lw(.004); X.lineJoin='round'; X.beginPath(); X.moveTo(P[0][0],P[0][1]); for(let k=1;k<P.length;k++){ const a=P[k-1], b=P[k]; X.quadraticCurveTo(a[0]+(b[0]-a[0])*.5+(k<4?-1:1)*lw(.006),a[1]+(b[1]-a[1])*.5,b[0],b[1]); } X.closePath(); X.fill(); X.stroke();
    const tb=T(hd[0]-sd*w*1.05,hd[1]-.042); X.beginPath(); X.ellipse(tb[0],tb[1],lw(.013),lw(.026),0,0,7); X.fill(); X.stroke(); X.fillStyle=K.skin; X.beginPath(); X.ellipse(tb[0]+sd*lw(.008),tb[1],lw(.011),lw(.024),0,0,7); X.fill();
    X.save(); X.beginPath(); X.moveTo(P[0][0],P[0][1]); for(const p of P) X.lineTo(p[0],p[1]); X.closePath(); X.clip(); X.fillStyle='rgba(120,60,60,.22)'; const q=T(hd[0]+sd*.012,hd[1]-.03); X.fillRect(q[0],q[1]-lw(.1),lw(.05)*(sd>0?1:-1),lw(.2)); X.restore();
    X.strokeStyle='rgba(110,60,50,.55)'; X.lineWidth=lw(.003); const k0=T(hd[0]-w*.85,hd[1]-.07), k1=T(hd[0]+w*.85,hd[1]-.07); X.beginPath(); X.moveTo(k0[0],k0[1]); X.quadraticCurveTo((k0[0]+k1[0])/2,k0[1]+lw(.01),k1[0],k1[1]); X.stroke();
    for(const f of [-.33,.33]){ const a=T(hd[0]+w*f*1.6,hd[1]-.078), b=T(hd[0]+w*f*1.4,hd[1]-.11); X.beginPath(); X.moveTo(a[0],a[1]); X.lineTo(b[0],b[1]); X.stroke(); } };
  if(o.skipArm!==-1) arm(-1); if(o.skipArm!==1) arm(1);
  // the body from behind
  const hem=RB?.06:SK?.34:K.kind==='coat'?.62:.8, sw=.02*Math.sin(TAU*ph*2);
  if(SK) part([[-.15,.98],[.15,.98],[.21+sw,hem],[-.21+sw,hem]],K.bottom[0],[[[.03,1.0],[.3,1.0],[.3,.2],[.06+sw,.2]],K.bottom[1]]);
  part([[-.17,1.38],[-.2,1.3],[-.17,1.0],[RB?-.25:-.18,hem+.02],[RB?-.24+sw:-.18,hem],[RB?.24+sw:.18,hem],[RB?.25:.18,hem+.02],[.17,1.0],[.2,1.3],[.17,1.38],[0,1.42]],RB?'#f3ead6':K.top[0],
    [[[.02,1.5],[.4,1.5],[.4,0],[.05,0],[.03,.9]],RB?'#cfc3dc':K.top[1]]);
  if(RB){ // the mantle over the shoulders and down the back, blue stripes near its lower edge, a sash glimpse at the waist
    part([[-.21,1.36],[-.2,1.0],[-.16,.62],[.16,.62],[.2,1.0],[.21,1.36],[0,1.42]],'#fdfbf6',[[[.03,1.5],[.3,1.5],[.3,.5],[.05,.5]],'#d9d3ea']);
    for(const y of [.7,.74]) part([[-.165,y],[.165,y],[.165,y+.016],[-.165,y+.016]],'#2d5fd8',null,.002);
    for(const x of [-.06,.06]) ink(X,L([[x,1.3],[x*1.3,.65]]),lw(.004),'rgba(150,140,190,.6)',[.2,.2]); }
  if(K.kind==='hoodie') part([[-.13,1.4],[-.15,1.3],[-.08,1.2],[.08,1.2],[.15,1.3],[.13,1.4],[0,1.43]],K.top[1]);   // the hood hanging on the back
  // head from behind
  const hc=[0,1.56], r=.11, H_=K.hair, hp=T(hc[0],hc[1]);
  X.fillStyle=K.skin; X.strokeStyle=LINE; X.lineWidth=lw(.004); for(const sd of [-1,1]){ X.beginPath(); X.ellipse(hp[0]+sd*lw(r*.95),hp[1]+lw(.01),lw(.025),lw(.035),0,0,7); X.fill(); X.stroke(); }   // ears
  if(H_.style==='pony'){ const ln=1.32; part([[-.12,1.6],[-.13,1.45],[-.12,ln+.06],[-.06,ln],[.0,ln-.02],[.06,ln],[.12,ln+.06],[.13,1.45],[.12,1.6]],H_.col[0],[[[.02,1.7],[.2,1.7],[.2,1.0],[.04,1.0]],H_.col[1]]); }
  if(H_.style==='long'){ const ln=K.hairLen||1.12, sway=.012*Math.sin(TAU*ph), tips=[-.128,-.078,-.03,.02,.07,.122], P=[];
    P.push(T(-.12,1.6),T(-.142,1.42),T(-.146+sway*.5,ln+.16));
    tips.forEach((x,k)=>{ const ty=ln+.05*Math.abs(x)/.128-.035+.012*((k*7)%3-1); P.push(T(x+sway,ty)); if(k<tips.length-1){ const vx=(x+tips[k+1])/2+sway; P.push(T(vx,ty+.045)); } });
    P.push(T(.146+sway*.5,ln+.16),T(.142,1.42),T(.12,1.6));
    const hairPath=()=>{ X.beginPath(); X.moveTo(P[0][0],P[0][1]); X.quadraticCurveTo(P[1][0]-lw(.01),P[1][1],P[1][0],P[1][1]); X.lineTo(P[2][0],P[2][1]);
      for(let k=3;k<P.length-3;k++){ const a=P[k-1], b=P[k], m=[(a[0]+b[0])/2,(a[1]+b[1])/2]; X.quadraticCurveTo(m[0]+(k%2?-1:1)*lw(.008),m[1],b[0],b[1]); }
      X.lineTo(P[P.length-2][0],P[P.length-2][1]); X.quadraticCurveTo(P[P.length-2][0]+lw(.01),P[P.length-2][1],P[P.length-1][0],P[P.length-1][1]); X.closePath(); };
    hairPath(); X.fillStyle=H_.col[0]; X.fill(); X.save(); hairPath(); X.clip(); const d0=T(.03,1.7), d1=T(.3,ln-.1); X.fillStyle=H_.col[1]; X.fillRect(d0[0],d0[1],d1[0]-d0[0],d1[1]-d0[1]);
      X.strokeStyle='rgba(0,0,0,.28)'; X.lineWidth=lw(.004); for(let k=0;k<tips.length-1;k++){ const vx=(tips[k]+tips[k+1])/2, a=T(vx*.45,1.5), b=T(vx+sway*.8,ln+.1+.03*(k%2)); X.beginPath(); X.moveTo(a[0],a[1]); X.quadraticCurveTo(b[0]+lw(.01),(a[1]+b[1])/2,b[0],b[1]); X.stroke(); }
      X.restore();
    hairPath(); X.strokeStyle=LINE; X.lineWidth=lw(.004); X.stroke(); }
  if(H_.style!=='messy'){ X.fillStyle=H_.col[0]; X.beginPath(); X.ellipse(hp[0],hp[1],lw(r*1.05),lw(r*1.12),0,0,7); X.fill(); X.lineWidth=lw(.004); if(H_.style==='long'){ X.beginPath(); X.ellipse(hp[0],hp[1],lw(r*1.05),lw(r*1.12),0,Math.PI*1.08,Math.PI*1.92); } X.stroke();
  inside(X,[[hp[0]-lw(.2),hp[1]-lw(.2)],[hp[0]+lw(.2),hp[1]-lw(.2)],[hp[0]+lw(.2),hp[1]+lw(.2)],[hp[0]-lw(.2),hp[1]+lw(.2)]],()=>{ X.fillStyle=H_.col[1]; X.beginPath(); X.ellipse(hp[0]+lw(.05),hp[1]+lw(.02),lw(r*.8),lw(r*1.05),0,0,7); X.fill(); });
  for(let k=-2;k<=2;k++) ink(X,[T(k*.03,1.66),T(k*.045,1.5)],lw(.004),'rgba(0,0,0,.3)',[.3,.3]); }
  if(H_.style==='messy'){ // a spiky silhouette all round, the nape spikes pointing down over the hood, clump lines and a cool sheen
    const R=lw(r), N=11, pts=[]; for(let k=0;k<N;k++){ const th=-Math.PI/2+(k+.5)/N*TAU, sv=Math.sin(th), cv=Math.cos(th), j=1+.07*Math.abs(Math.sin(k*12.9898)*43758.5453%1);
      const tv=th-.5/N*TAU, rv=R*(1.0+.04*sv); pts.push([hp[0]+Math.cos(tv)*rv*1.06,hp[1]+Math.sin(tv)*rv, 0]);
      const rt=R*(1.04+.07*Math.abs(cv)+.14*Math.max(0,sv))*j, sw=.12; pts.push([hp[0]+Math.cos(th+sw)*rt*1.06,hp[1]+Math.sin(th+sw)*rt+R*.16*Math.max(0,sv)*Math.max(0,sv), 1]); }
    const hairPath=()=>{ X.beginPath(); X.moveTo(pts[0][0],pts[0][1]); for(let k=1;k<=pts.length;k++){ const a=pts[k-1], b=pts[k%pts.length], m=[(a[0]+b[0])/2,(a[1]+b[1])/2], dx=m[0]-hp[0], dy=m[1]-hp[1], l=Math.hypot(dx,dy)||1;
      X.quadraticCurveTo(m[0]-dx/l*R*.07,m[1]-dy/l*R*.07,b[0],b[1]); } X.closePath(); };
    hairPath(); X.fillStyle=H_.col[0]; X.fill(); X.save(); hairPath(); X.clip(); X.fillStyle=H_.col[1]; X.beginPath(); X.ellipse(hp[0]+R*.75,hp[1]+R*.25,R*.95,R*1.4,0,0,7); X.fill();
      X.strokeStyle='rgba(0,0,0,.35)'; X.lineWidth=lw(.004); for(let k=1;k<pts.length;k+=2){ const b=pts[k], a=[hp[0]+(b[0]-hp[0])*.3,hp[1]-R*.2+(b[1]-hp[1])*.3]; X.beginPath(); X.moveTo(a[0],a[1]); X.quadraticCurveTo((a[0]+b[0])/2+R*.06,(a[1]+b[1])/2,b[0]+(hp[0]-b[0])*.18,b[1]+(hp[1]-b[1])*.18); X.stroke(); }
      X.strokeStyle='rgba(150,160,220,.35)'; X.lineWidth=lw(.01); X.beginPath(); X.ellipse(hp[0],hp[1]-R*.05,R*.72,R*.62,0,Math.PI*1.12,Math.PI*1.6); X.stroke(); X.restore();
    hairPath(); X.strokeStyle=LINE; X.lineWidth=lw(.004); X.lineJoin='round'; X.stroke(); }
  if(H_.style==='pony'){ part([[-.02,1.56],[.03,1.56],[.05,1.38],[0,1.32],[-.04,1.38]],H_.col[0]); }
  if(H_.style==='beanie'||K.hat){ const hcol=K.hat||['#2f6a78','#1f4a56']; part([[-.12,1.58],[-.115,1.66],[-.06,1.71],[.06,1.71],[.115,1.66],[.12,1.58]],hcol[0],[[[.02,1.8],[.2,1.8],[.2,1.5],[.04,1.5]],hcol[1]]); part([[-.125,1.57],[.125,1.57],[.125,1.6],[-.125,1.6]],hcol[1]); }
}
const BACK_JESUS={kind:'robe',top:['#f3ead6','#cfc3dc'],bottom:['#f3ead6','#cfc3dc'],shoe:'#8a5a2a',skin:'#e0aa86',hair:{col:['#4a2a16','#2c160a'],style:'long'},hairLen:1.08,h:1.06};
const BACK_YOUNG={kind:'hoodie',top:['#34406a','#1f2646'],bottom:['#3c4770','#283050'],shoe:'#ecebf4',skin:'#e8b896',hair:{col:['#262a44','#151830'],style:'messy'},h:.98};
const BACK_OLD={kind:'coat',top:['#5a5242','#3c3628'],bottom:['#4a4a58','#3a3a46'],shoe:'#5a3a24',skin:'#d8a07c',hair:{col:['#b8b4c0','#86828e'],style:'beanie'},h:.95};
const BACK_WOMAN={kind:'skirt',top:['#b8566a','#8a3a52'],bottom:['#3a3e6e','#282b52'],shoe:'#4a1c2a',skin:'#f0c4a4',hair:{col:['#4a2416','#2c130b'],style:'long'},h:.94,w:.92};
const BACK_GIRL={kind:'coat',top:['#f2c230','#c8901c'],bottom:['#3a3a6a','#262650'],shoe:'#d8343a',skin:'#f4caa8',hair:{col:['#5a2e18','#381a0c'],style:'pony'},h:.68,w:.85};
const BACK_BOY={kind:'hoodie',top:['#d8424a','#a82a3a'],bottom:['#3a4a78','#283458'],shoe:'#f0f0f4',skin:'#d8a07a',hair:{col:['#1c1a2a','#0e0c18'],style:'messy'},h:.72,w:.85};
const BACK_SMALL={kind:'coat',top:['#4aa86a','#2e7a4a'],bottom:['#4a3a2a','#32261a'],shoe:'#3a6ad8',skin:'#c8865c',hair:{col:['#16120e','#0a0806'],style:'short'},h:.6,w:.82};
const BACK_MOURN={kind:'coat',top:['#3c4262','#2a2e48'],bottom:['#2a2a3a','#1e1e2c'],shoe:'#1e1a26',skin:'#f2c8aa',hair:{col:['#231e2e','#120f1a'],style:'long'},h:.96,hat:null};
