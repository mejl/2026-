// ===== townsfolk of Jesus' time for crowd scenes: anime proportions, a real head from the head rig, robe, belt, mantle, headcloth or veil,
// sleeves that fall back from a raised arm, a hand holding a palm frond. townsfolk(c,x,y,s,o): feet at (x,y), s = full height in px.
// o: {k: variety seed, t: seconds (for the wave), toward: x the face turns to, wave: 0..1}
const TF_ROBES=[['#c79a68','#9a7048'],['#7a8a62','#58683f'],['#b06a52','#844838'],['#e2d4b4','#b4a280'],['#62749a','#46557a'],['#946c94','#6e4c6e'],['#d2a848','#a67e2a'],['#a8b8c8','#7a8aa0']];
const TF_MANTLES=[['#8a4a3a','#62302a'],['#3e5a7a','#2a3e58'],['#c8b48a','#9a8660'],['#5a6a3a','#3e4c26'],['#7a3a5a','#562640']];
const TF_CLOTH=[['#efe6d2','#c2b498'],['#d6b27e','#a8844e'],['#a6bcd2','#7a90a8'],['#e6c8b0','#b89880'],['#c8d0b0','#98a080']];
const TF_SKIN=[{skin:'#d49a72',skinS:'#aa7356',skinS2:'#8a5a44'},{skin:'#c88a62',skinS:'#9e6648',skinS2:'#80503a'},{skin:'#e0aa86',skinS:'#b97d66',skinS2:'#9c6152'},{skin:'#b87a52',skinS:'#8e5a3c',skinS2:'#72462e'}];
const TF_HAIR=[{base:'#1e140e',shadow:'#120a06',deep:'#080402',light:'#4a3224',shine:'#6a4a34',line:'#080402'},{base:'#3a2416',shadow:'#24140a',deep:'#120a04',light:'#6a4430',shine:'#8a6040',line:'#100804'},{base:'#8a8690',shadow:'#5e5a66',deep:'#3a3844',light:'#c4c0cc',shine:'#e0dce6',line:'#2a2832'}];
const _h=(k,q)=>{ const x=Math.sin((k*12.9898+q*78.233))*43758.5453; return x-Math.floor(x); };
function tfFrond(c,x0,y0,ang,len,lw,sw){ const pts=[]; for(let k=0;k<=10;k++){ const u=k/10, a=ang+sw*u*u; pts.push([x0+Math.cos(a)*len*u,y0+Math.sin(a)*len*u]); }
  for(let k=2;k<10;k++){ const p=pts[k], q=pts[k+1], a=Math.atan2(q[1]-p[1],q[0]-p[0]), l=len*.24*(1-Math.abs(k-5.5)/8); for(const sd of [-1,1]){ c.strokeStyle=k%2?'#3e8a3a':'#5aa84a'; c.lineWidth=Math.max(1.5,lw*.7); c.beginPath(); c.moveTo(p[0],p[1]); c.quadraticCurveTo(p[0]+Math.cos(a+sd*.9)*l*.6,p[1]+Math.sin(a+sd*.9)*l*.6,p[0]+Math.cos(a+sd*.6)*l,p[1]+Math.sin(a+sd*.6)*l+l*.3); c.stroke(); } }
  ink(c,pts,lw,'#2e5a28',[.05,.4]); }
function townsfolk(c,x,y,s,o={}){ const k=o.k||0, t=o.t||0, r=q=>_h(k,q);
  const kind=o.kind||(r(1)<.14?'child':r(1)<.55?'man':'woman'), child=kind==='child', fem=kind==='woman'||(child&&r(2)<.5);
  if(child) s*=.64;   // children stand shorter
  const hu=child?s/4.6:s/6.3, ln='#3a2418', lw=Math.max(1.3,hu*.035);
  const R=TF_ROBES[Math.floor(r(3)*TF_ROBES.length)], M=TF_MANTLES[Math.floor(r(4)*TF_MANTLES.length)], CL=TF_CLOTH[Math.floor(r(5)*TF_CLOTH.length)];
  const SK=TF_SKIN[Math.floor(r(6)*TF_SKIN.length)], HR=TF_HAIR[!child&&!fem&&r(7)<.2?2:Math.floor(r(8)*2)];
  const cover=fem?'veil':(!child&&r(9)<.55?'cloth':'none'), mantle=!child&&r(10)<.55, both=r(11)<.3, side=r(12)<.5?-1:1, beard=!fem&&!child&&r(13)<.7;
  const sway=Math.sin(t*5.2+k*1.7)*(o.wave??1), lift=(o.wave??1);
  const top=y-s, SH=top+hu*1.3, WA=top+hu*(child?2.55:2.95), HEM=y-hu*.12, sw=hu*(fem?.92:1.06)*(child?.95:1);
  const skin=SK.skin, skinS=SK.skinS;
  // ---- arms (behind or beside the body): a raised arm with the sleeve fallen back to the elbow, the fist round a frond ----
  const arm=(sd,raised)=>{ const shp=[x+sd*sw*.86,SH+hu*.22];
    if(raised){ const hand=[x+sd*(sw*.72+hu*.1*sway*sd)+sway*hu*.14,top-hu*(.55+.12*lift)], el=[x+sd*(sw+hu*.3),top+hu*.42];
      tfFrond(c,hand[0],hand[1]-hu*.05,-Math.PI/2+sd*.25+sway*.35,hu*3.0,hu*.06,(.55+sway*.4)*sd);
      const dirF=[hand[0]-el[0],hand[1]-el[1]], lf=Math.hypot(...dirF), uf=[dirF[0]/lf,dirF[1]/lf];
      const FA=_capsule(el,hand,hu*.15,hu*.12,uf); c.lineWidth=2*lw; c.strokeStyle=ln; c.stroke(FA); c.fillStyle=skin; c.fill(FA);       // the bare forearm
      c.save(); c.clip(FA); c.fillStyle=skinS; c.globalAlpha=.6; c.beginPath(); c.moveTo(el[0]+sd*hu*.3,el[1]); c.lineTo(hand[0]+sd*hu*.3,hand[1]); c.lineTo(hand[0]+sd*hu*.05,hand[1]); c.lineTo(el[0]+sd*hu*.05,el[1]); c.fill(); c.restore();
      // the sleeve: a wide tube over the upper arm whose open end hangs back from the elbow
      // the sleeve: a wide tube over the upper arm; the loose cloth hangs down from it toward the shoulder
      const SLT=_capsule(shp,el,hu*.3,hu*.24,[0,-1]); const DR=[[el[0]-sd*hu*.2,el[1]-hu*.05],[el[0]+sd*hu*.26,el[1]+hu*.1],[lerp(el[0],shp[0],.4)+sd*hu*.42,lerp(el[1],shp[1],.4)+hu*.25],[lerp(el[0],shp[0],.75)+sd*hu*.25,lerp(el[1],shp[1],.75)+hu*.15]];
      c.lineWidth=2*lw; c.strokeStyle=ln; c.stroke(SLT); const dp=cr(DR,true); pathOf(c,dp); c.stroke(); c.fillStyle=R[0]; c.fill(SLT); pathOf(c,dp); c.fill();
      c.save(); pathOf(c,dp); c.clip(); c.fillStyle=R[1]; c.fillRect(Math.min(el[0],shp[0])-hu,lerp(el[1],shp[1],.3),hu*3,hu*2); c.restore();
      c.strokeStyle='rgba(60,30,20,.35)'; c.lineWidth=lw*.8; c.beginPath(); c.moveTo(el[0]+sd*hu*.05,el[1]+hu*.12); c.quadraticCurveTo(lerp(el[0],shp[0],.5)+sd*hu*.3,lerp(el[1],shp[1],.5)+hu*.1,shp[0]+sd*hu*.2,shp[1]); c.stroke();
      // the fist round the stem: a rounded block, the thumb over it, knuckle lines
      const FS=_capsule([hand[0]-sd*hu*.1,hand[1]+hu*.02],[hand[0]+sd*hu*.1,hand[1]-hu*.02],hu*.15,hu*.14,[sd,0]); c.lineWidth=2*lw; c.strokeStyle=ln; c.stroke(FS); c.fillStyle=skin; c.fill(FS);
      c.strokeStyle='rgba(110,60,45,.6)'; c.lineWidth=lw*.8; for(const q of [-.08,0,.08]){ c.beginPath(); c.moveTo(hand[0]+sd*hu*(.04+q*.3),hand[1]-hu*.13+hu*(q+.08)); c.lineTo(hand[0]+sd*hu*.2,hand[1]-hu*.1+hu*(q+.08)); c.stroke(); }
      ink(c,[[hand[0]-sd*hu*.16,hand[1]+hu*.06],[hand[0]+sd*hu*.06,hand[1]+hu*.02]],hu*.09,skinS,[.1,.3]);
    } else { const hand=[x+sd*sw*.98,WA+hu*.78]; const SL=[[shp[0]-sd*hu*.22,shp[1]-hu*.12],[shp[0]+sd*hu*.24,shp[1]],[hand[0]+sd*hu*.3,hand[1]-hu*.05],[hand[0]+sd*hu*.18,hand[1]+hu*.08],[hand[0]-sd*hu*.24,hand[1]+hu*.05],[hand[0]-sd*hu*.22,WA]];
      const HD=_capsule([hand[0],hand[1]],[hand[0]+sd*hu*.03,hand[1]+hu*.2],hu*.11,hu*.12,[0,1]); c.lineWidth=2*lw; c.strokeStyle=ln; c.stroke(HD); c.fillStyle=skin; c.fill(HD);
      fillS(c,SL,R[0]); inside(c,SL,()=>fillS(c,[[x+sd*sw*.9,top],[x+sd*sw*2,top],[x+sd*sw*2,y],[x+sd*sw*.9,y]],R[1])); inkC(c,SL,lw,ln); } };
  // the veil / headcloth falls behind the shoulders: its back part first
  const hc=x+(o.toward!=null?clamp((o.toward-x)/1400,-.4,.4):0)*hu*.25;
  if(cover!=='none'){ const BK=[[hc-hu*.62,top+hu*.2],[hc-hu*.86,top+hu*1.2],[x-sw*1.0,SH+hu*.5],[x+sw*1.0,SH+hu*.5],[hc+hu*.86,top+hu*1.2],[hc+hu*.62,top+hu*.2]]; fillS(c,BK,(cover==='veil'?M:CL)[1]); inkC(c,BK,lw,ln); }
  if(!both) arm(-side,false);
  // ---- the head (from the head rig), turned toward Him, smiling and cheering ----
  const S=hu/2.3, cy=top+1.15*S, yaw=o.toward!=null?clamp((o.toward-x)/1300,-.45,.45):0, cheer=Math.max(0,Math.sin(t*3.1+k*2.3));
  withLook({pal:Object.assign({line:'#3a1e14',hair:HR.base,hairS:HR.shadow,hairLine:HR.line},SK),hc:HR},()=>{
    drawHead(c,{cx:hc,cy,S,yaw,pitch:.06,chinK:child?.74:fem?.86:.95,eyeK:child?1.3:fem?1.1:.92,eyeH:child?1.15:fem?1.02:.9,fem,kind:true,age:!fem&&!child&&HR===TF_HAIR[2]?.6:0,
      beard:beard&&cover!=='veil',hair:fem?'long':'short',noBangs:cover!=='none',hairLen:1.7,iris:['#140c08','#4a2e1a','#9a7048'],lookX:yaw*1.2,lookY:.15,smile:.85,smileEye:.55,open:.1+.22*cheer,happyEyes:r(14)<.3,neckK:child?.7:fem?.78:.92}); });
  // ---- the robe: shoulders, a belted waist, falling to the ankles; cel shadow on the side away from the light; folds ----
  const RB=[[x-hu*.26,SH-hu*.1],[x-sw+hu*.16,SH],[x-sw,SH+hu*.32],[x-sw*.9,WA-hu*.5],[x-hu*.72,WA],[x-hu*.86,y-hu*1.3],[x-hu*.98,HEM],[x+hu*.98,HEM],[x+hu*.86,y-hu*1.3],[x+hu*.72,WA],[x+sw*.9,WA-hu*.5],[x+sw,SH+hu*.32],[x+sw-hu*.16,SH],[x+hu*.26,SH-hu*.1]];
  fillS(c,RB,R[0]); inside(c,RB,()=>{ fillS(c,[[x+hu*.28,top],[x+hu*2,top],[x+hu*2,y+5],[x+hu*.38,y+5]],R[1]);
    for(const [fx,cv] of [[-.42,.1],[.08,-.06],[.5,.08]]) ink(c,[[x+fx*hu,WA+hu*.25],[x+(fx+cv)*hu,y-hu*1.4],[x+(fx-cv*.5)*hu,HEM]],Math.max(1,lw*.9),'rgba(60,30,20,.35)',[.2,.4]);
    // the inner tunic at the neck
    fillS(c,[[x-hu*.24,SH-hu*.12],[x,SH+hu*.5],[x+hu*.24,SH-hu*.12]],CL[0]); fillS(c,[[x-hu*.14,SH-hu*.12],[x,SH+hu*.3],[x+hu*.14,SH-hu*.12]],skinS); });
  inkC(c,RB,lw,ln);
  // belt with hanging ends
  { const B=[[x-hu*.76,WA-hu*.12],[x+hu*.76,WA-hu*.12],[x+hu*.74,WA+hu*.12],[x-hu*.74,WA+hu*.12]], bc=M[0]; fillS(c,B,bc); inkC(c,B,lw*.9,ln); ink(c,[[x+hu*.2,WA+hu*.08],[x+hu*.26,WA+hu*.6]],hu*.09,bc,[.1,.3]); }
  // the mantle over one shoulder, falling across to the other hip
  if(mantle){ const ms=side, MT=[[x+ms*hu*.22,SH-hu*.08],[x+ms*sw*1.02,SH+hu*.2],[x+ms*sw*1.0,WA+hu*.4],[x+ms*hu*.6,y-hu*.8],[x+ms*hu*.2,y-hu*.75],[x-ms*hu*.66,WA+hu*.25],[x-ms*hu*.05,SH+hu*.6]];
    fillS(c,MT,M[0]); inside(c,MT,()=>fillS(c,[[x+ms*hu*.5,top],[x+ms*hu*2,top],[x+ms*hu*2,y],[x+ms*hu*.62,y]],M[1])); inkC(c,MT,lw,ln);
    ink(c,[[x+ms*hu*.3,SH+hu*.25],[x-ms*hu*.3,WA+hu*.3]],Math.max(1,lw*.8),'rgba(40,20,20,.4)',[.2,.3]); }
  // sandalled feet at the hem
  for(const sd of [-1,1]){ c.fillStyle=skin; c.beginPath(); c.ellipse(x+sd*hu*.36,y-hu*.02,hu*.2,hu*.09,0,0,7); c.fill(); c.strokeStyle=ln; c.lineWidth=lw*.8; c.stroke(); c.strokeStyle='#5a3a22'; c.lineWidth=lw; c.beginPath(); c.moveTo(x+sd*hu*.36-hu*.12,y-hu*.06); c.lineTo(x+sd*hu*.36+hu*.12,y-hu*.06); c.stroke(); }
  // the front of the headcloth / veil: over the crown and down the sides of the face, a cord band on the cloth
  if(cover!=='none'){ const C2=cover==='veil'?M:CL; const FR=[[hc-hu*.62,top+hu*.62],[hc-hu*.6,top+hu*.08],[hc,top-hu*.06],[hc+hu*.6,top+hu*.08],[hc+hu*.62,top+hu*.62],[hc+hu*.74,top+hu*1.25],[hc+hu*.5,top+hu*1.05],[hc+hu*.44,top+hu*.4],[hc,top+hu*.3],[hc-hu*.44,top+hu*.4],[hc-hu*.5,top+hu*1.05],[hc-hu*.74,top+hu*1.25]];
    fillS(c,FR,C2[0]); inside(c,FR,()=>fillS(c,[[hc+hu*.2,top-hu],[hc+hu*2,top-hu],[hc+hu*2,SH+hu],[hc+hu*.34,SH+hu]],C2[1])); inkC(c,FR,lw,ln);
    if(cover==='cloth'){ ink(c,[[hc-hu*.58,top+hu*.3],[hc,top+hu*.24],[hc+hu*.58,top+hu*.3]],hu*.08,'#3a2a20',[.05,.05]); } }
  // the arm(s) raised in front
  arm(side,true); if(both) arm(-side,true);
}
// ===== the same townsfolk sitting cross-legged on the grass (for the feeding of the crowd): s = seated height in px (ground to crown).
// o: {k, t, face: -1/0/1 the way they turn (toward the middle of their ring), back: seen from behind, sun: x of the light}
function townsfolkSit(c,x,y,s,o={}){ const k=o.k||0, t=o.t||0, r=q=>_h(k,q), f=o.face||0, back=!!o.back;
  const kind=r(1)<.16?'child':r(1)<.55?'man':'woman', child=kind==='child', fem=kind==='woman'||(child&&r(2)<.5);
  if(child) s*=.75;
  const hu=child?s/3.0:s/3.45, ln='#3a2418', lw=Math.max(1,hu*.05);
  const R=TF_ROBES[Math.floor(r(3)*TF_ROBES.length)], M=TF_MANTLES[Math.floor(r(4)*TF_MANTLES.length)], CL=TF_CLOTH[Math.floor(r(5)*TF_CLOTH.length)];
  const SK=TF_SKIN[Math.floor(r(6)*TF_SKIN.length)], HR=TF_HAIR[!child&&!fem&&r(7)<.2?2:Math.floor(r(8)*2)], cover=fem?'veil':(!child&&r(9)<.55?'cloth':'none'), beard=!fem&&!child&&r(13)<.7;
  const top=y-s, SH=top+hu*1.2, HIP=y-hu*.42, sw=hu*(fem?.86:.98)*(child?.92:1), sd=(o.sun??960)>x?1:-1, hc=x+f*hu*.12;
  // crossed legs under the robe: knees out to the sides, the cloth sagging between them in a lap, one bare foot tucked in front
  { const kx=hu*(child?1.0:1.2), LG=[[x-sw*.86,HIP-hu*.12],[x-kx*.92,y-hu*.58],[x-kx*1.04,y-hu*.36],[x-kx,y-hu*.1],[x-kx*.7,y+hu*.02],[x,y-hu*.04],[x+kx*.7,y+hu*.02],[x+kx,y-hu*.1],[x+kx*1.04,y-hu*.36],[x+kx*.92,y-hu*.58],[x+sw*.86,HIP-hu*.12]];
    fillS(c,LG,R[0]); inside(c,LG,()=>{ fillS(c,sd>0?[[x-kx*1.3,y-hu],[x-hu*.1,y-hu],[x+hu*.1,y+hu],[x-kx*1.3,y+hu]]:[[x+hu*.1,y-hu],[x+kx*1.3,y-hu],[x+kx*1.3,y+hu],[x-hu*.1,y+hu]],R[1]);
      // the lap: a sag of cloth between the knees, and folds running from each knee into it
      ink(c,[[x-kx*.92,y-hu*.42],[x-kx*.4,y-hu*.24],[x,y-hu*.2],[x+kx*.4,y-hu*.24],[x+kx*.92,y-hu*.42]],lw*1.1,'rgba(50,26,16,.4)',[.2,.2]);
      for(const q of [-1,1]){ ink(c,[[x+q*kx*.95,y-hu*.3],[x+q*kx*.55,y-hu*.12],[x+q*kx*.2,y-hu*.05]],lw*.9,'rgba(50,26,16,.35)',[.2,.4]); ink(c,[[x+q*kx*1.0,y-hu*.4],[x+q*kx*1.0,y-hu*.2]],lw*1.4,'rgba(255,236,210,.25)',[.3,.3]); } });
    inkC(c,LG,lw,ln);
    if(!back){ const fx=x-hu*.26*sd, fy=y-hu*.1, FT=[[fx-hu*.24,fy+hu*.04],[fx-hu*.2,fy-hu*.06],[fx+hu*.14,fy-hu*.07],[fx+hu*.26,fy-hu*.01],[fx+hu*.2,fy+hu*.06]];
      fillS(c,FT,SK.skin); inside(c,FT,()=>fillS(c,[[fx-hu*.3,fy+hu*.01],[fx+hu*.3,fy+hu*.01],[fx+hu*.3,fy+hu*.1],[fx-hu*.3,fy+hu*.1]],SK.skinS)); inkC(c,FT,lw*.8,ln);
      for(let q=0;q<3;q++) ink(c,[[fx+hu*(.12+q*.045),fy-hu*.06],[fx+hu*(.13+q*.045),fy-hu*.02]],lw*.6,'rgba(110,60,45,.6)',[.3,.3]); } }
  // veil / headcloth behind the shoulders
  const hk=o.headK||1, S0=hu/2.3, cy0=top+1.15*S0, hdy=-(S0*hk-S0)*.6, headT=fn=>{ c.save(); c.translate(hc,cy0+hdy); c.scale(hk,hk); c.translate(-hc,-cy0); fn(); c.restore(); };
  if(cover!=='none') headT(()=>{ const BK=[[hc-hu*.62,top+hu*.2],[hc-hu*.84,top+hu*1.1],[x-sw*.98,SH+hu*.45],[x+sw*.98,SH+hu*.45],[hc+hu*.84,top+hu*1.1],[hc+hu*.62,top+hu*.2]]; fillS(c,BK,(cover==='veil'?M:CL)[1]); inkC(c,BK,lw,ln); });
  // the head first (the robe covers the neck); from behind: the back of the head
  if(!back){ const S=hu/2.3*(o.headK||1), cy=top+1.15*hu/2.3-(S-hu/2.3)*.6;
    withLook({pal:Object.assign({line:'#3a1e14',hair:HR.base,hairS:HR.shadow,hairLine:HR.line},SK),hc:HR},()=>{
      drawHead(c,{cx:hc,cy,S,yaw:f*.5,pitch:.1,chinK:child?.74:fem?.86:.95,eyeK:child?1.3:fem?1.1:.92,eyeH:child?1.15:fem?1.02:.9,fem,kind:true,beard:beard&&cover!=='veil',hair:fem?'long':'short',noBangs:cover!=='none',hairLen:1.6,
        iris:['#140c08','#4a2e1a','#9a7048'],lookX:f*.6,lookY:.25,smile:.8,smileEye:.5,open:.08+.12*Math.max(0,Math.sin(t*2.6+k)),happyEyes:r(14)<.3,neckK:child?.7:fem?.78:.92}); }); }
  else { const hy=top+hu*.52; c.fillStyle=cover==='none'?HR.base:(cover==='veil'?M:CL)[0]; c.beginPath(); c.ellipse(hc,hy,hu*.5,hu*.56,0,0,7); c.fill(); c.strokeStyle=ln; c.lineWidth=lw; c.stroke(); }
  // the torso in its robe: sloping shoulders, narrowing to a belted waist; cel shade on the side away from the light; folds from the neck
  const lean=f*hu*.1, wst=sw*.8, TB=[[hc-hu*.24,SH-hu*.1],[x-sw*.7+lean,SH-hu*.02],[x-sw+lean+hu*.06,SH+hu*.14],[x-sw*.96+lean,SH+hu*.5],[x-wst,HIP-hu*.36],[x-sw*.9,HIP],[x+sw*.9,HIP],[x+wst,HIP-hu*.36],[x+sw*.96+lean,SH+hu*.5],[x+sw+lean-hu*.06,SH+hu*.14],[x+sw*.7+lean,SH-hu*.02],[hc+hu*.24,SH-hu*.1]];
  fillS(c,TB,R[0]); inside(c,TB,()=>{ fillS(c,sd>0?[[x-hu*2,top],[x-hu*.32,top],[x-hu*.4,y],[x-hu*2,y]]:[[x+hu*.32,top],[x+hu*2,top],[x+hu*2,y],[x+hu*.4,y]],R[1]);
    if(!back){ fillS(c,[[hc-hu*.22,SH-hu*.12],[hc,SH+hu*.42],[hc+hu*.22,SH-hu*.12]],CL[0]); fillS(c,[[hc-hu*.13,SH-hu*.12],[hc,SH+hu*.26],[hc+hu*.13,SH-hu*.12]],SK.skinS);
      for(const q of [-1,1]) ink(c,[[hc+q*hu*.2,SH+hu*.1],[x+q*hu*.32,SH+hu*.55],[x+q*hu*.28,HIP-hu*.42]],lw*.8,'rgba(50,26,16,.3)',[.2,.4]); }
    else ink(c,[[x,SH+hu*.2],[x+hu*.04,HIP]],lw*.8,'rgba(40,20,10,.35)',[.2,.2]);
    // the belt
    fillS(c,[[x-sw,HIP-hu*.44],[x+sw,HIP-hu*.44],[x+sw,HIP-hu*.3],[x-sw,HIP-hu*.3]],M[1]); });
  inkC(c,TB,lw,ln);
  if(!child&&r(10)<.5){ const ms=r(12)<.5?-1:1, MT=[[hc+ms*hu*.2,SH-hu*.08],[x+ms*sw*1.02+lean,SH+hu*.22],[x+ms*sw,HIP],[x-ms*hu*.3,HIP],[x-ms*hu*.05,SH+hu*.5]]; fillS(c,MT,M[0]); inkC(c,MT,lw,ln); }
  // arms in wide sleeves: upper arm down the side, elbow out a little, forearm in to the lap; the hands folded together in the lap
  // (or, on the hillside, one forearm reaching toward the middle of the ring)
  if(!back){ const handsAt=[x+lean*.5,HIP-hu*.02];
    for(const q of [-1,1]){ const reach=!o.noReach&&f!==0&&q===f, sh=[x+q*sw*.82+lean,SH+hu*.24], el=[x+q*sw*1.04,HIP-hu*.38], hand=reach?[x+q*hu*1.3,y-hu*.78]:[handsAt[0]+q*hu*.1,handsAt[1]];
      const UA=_capsule(sh,el,hu*.17,hu*.16,[0,1]), FA=_capsule(el,hand,hu*.16,hu*.13,[0,1]);
      c.lineWidth=2*lw; c.strokeStyle=ln; c.stroke(UA); c.stroke(FA); c.fillStyle=R[0]; c.fill(UA); c.fill(FA);
      if(q===-sd){ c.save(); c.clip(UA); c.fillStyle=R[1]; c.fill(UA); c.restore(); c.save(); c.clip(FA); c.fillStyle=R[1]; c.globalAlpha=.6; c.fill(FA); c.restore(); }
      // the wide sleeve opening hanging under the forearm
      const DR=[[el[0],el[1]+hu*.1],[lerp(el[0],hand[0],.55),lerp(el[1],hand[1],.55)+hu*.14],[lerp(el[0],hand[0],.85),lerp(el[1],hand[1],.85)+hu*.2],[lerp(el[0],hand[0],.85),lerp(el[1],hand[1],.85)+hu*.05]];
      fillS(c,DR,R[1]); inkC(c,DR,lw*.8,ln);
      if(reach){ c.fillStyle=SK.skin; c.beginPath(); c.ellipse(hand[0],hand[1],hu*.14,hu*.11,0,0,7); c.fill(); c.strokeStyle=ln; c.lineWidth=lw*.9; c.stroke(); } }
    // the folded hands: the far one under, the near one over it, knuckle creases
    if(o.noReach||f===0){ for(const [dx,dy,col] of [[-hu*.06,hu*.02,SK.skinS],[hu*.05,-hu*.02,SK.skin]]){ c.fillStyle=col; c.beginPath(); c.ellipse(handsAt[0]+dx,handsAt[1]+dy,hu*.19,hu*.11,-.15,0,7); c.fill(); c.strokeStyle=ln; c.lineWidth=lw*.85; c.stroke(); }
      for(let q=0;q<3;q++) ink(c,[[handsAt[0]+hu*(-.04+q*.07),handsAt[1]-hu*.1],[handsAt[0]+hu*(-.03+q*.07),handsAt[1]-hu*.04]],lw*.6,'rgba(110,60,45,.6)',[.3,.3]); } }
  // the front of the veil / headcloth over the crown
  if(!back&&cover!=='none') headT(()=>{ const C2=cover==='veil'?M:CL; const FR=[[hc-hu*.62,top+hu*.62],[hc-hu*.6,top+hu*.08],[hc,top-hu*.06],[hc+hu*.6,top+hu*.08],[hc+hu*.62,top+hu*.62],[hc+hu*.72,top+hu*1.2],[hc+hu*.5,top+hu*1.02],[hc+hu*.44,top+hu*.4],[hc,top+hu*.3],[hc-hu*.44,top+hu*.4],[hc-hu*.5,top+hu*1.02],[hc-hu*.72,top+hu*1.2]];
    fillS(c,FR,C2[0]); inkC(c,FR,lw,ln); if(cover==='cloth') ink(c,[[hc-hu*.58,top+hu*.3],[hc,top+hu*.24],[hc+hu*.58,top+hu*.3]],hu*.08,'#3a2a20',[.05,.05]); }); }
