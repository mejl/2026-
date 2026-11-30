// ===== the young person sitting on the kerb, hugging the knees (3/4 view, facing screen-right) =====
// drawn the way an animator draws a pose: shapes laid out in body space (metres from the seat point, x forward, y up),
// cel-shaded for a key light from screen-right (His light) with the cool night ambient on the near side.

// ---------- wet, messy short hair (clumps form the silhouette: no smooth helmet outline) ----------
function drawHairMessyBack(X,v,o){ const P=(x,y,z)=>{ const r=v.P(V3(x,y,z)); return [r[0],r[1]]; }; const C=o.hairCol;
  const bk=[[-.97,-.4,-.05],[-.98,.05,-.3],[-.74,.34,-.6],[0,.56,-.75],[.74,.34,-.6],[.98,.05,-.3],[.97,-.4,-.05],[.7,-1.1,-.2],[0,-1.3,-.12],[-.7,-1.1,-.2]].map(p=>P(...p));
  fillS(X,bk,C.shadow);
  // nape: pointed wet clumps hanging past the hairline
  for(const [x,len] of [[-.7,.1],[-.42,.22],[-.12,.3],[.2,.26],[.48,.2],[.74,.08]]) hairClump(X,v,v.S,[[x*.9,.2,-.6],[x,.55,-.68],[x*1.04,.62+len,-.62]],.34,{base:C.shadow,shadow:C.deep,lightRight:o.lightRight}); }

function drawHairMessy(X,v,o,S){ const C=o.hairCol, P=(x,y,z)=>{ const r=v.P(V3(x,y,z)); return [r[0],r[1]]; };
  const op=e=>Object.assign({base:C.base,shadow:C.shadow,lightRight:o.lightRight,streak:'rgba(110,125,190,.7)'},e||{});
  // cap over the skull (kept inside the clumps so the outline is made by the clumps)
  fillS(X,[[-.97,.15,.25],[-.95,-.3,.35],[-.88,-.88,.3],[-.48,-1.2,.25],[0,-1.27,.2],[.48,-1.2,.25],[.88,-.88,.3],[.95,-.3,.35],[.97,.15,.25],[.9,-.2,.55],[.8,-.62,.72],[.4,-.86,.88],[0,-.9,.92],[-.4,-.86,.88],[-.8,-.62,.72]].map(p=>P(...p)),C.base);
  // crown: clumps sweeping back from the whorl, three of them sticking up (messy, wet)
  for(const [x,y,z,tx,ty,tz,w] of [[-.55,-1.12,-.05,-.72,-1.36,-.42,.4],[-.2,-1.25,-.1,-.32,-1.52,-.4,.38],[.15,-1.28,-.1,.16,-1.56,-.38,.34],[.5,-1.15,-.05,.66,-1.42,-.36,.36],[.85,-.9,0,1.02,-1.12,-.36,.34]])
    hairClump(X,v,S,[[x*.5,-1.2,.25],[x,y,z],[tx,ty,tz]],w,op());
  // sides: clumps over the ears, tips pointing down-forward
  for(const sd of [-1,1]) for(const [z,ty,w] of [[-.2,.24,.36],[.05,.22,.36],[.3,.12,.32]]) hairClump(X,v,S,[[.6*sd,-1.12,.35+z*.5],[.94*sd,-.62,.32+z],[1.0*sd,-.1,.28+z],[.95*sd,ty,.32+z]],w,op({rim:false}));
  // bangs: seven clumps of uneven length falling over the forehead, gaps between them, one long clump between the eyes
  const B=[[-.78,-.22,.36],[-.52,-.02,.4],[-.27,-.16,.38],[-.05,.1,.36],[.2,-.12,.38],[.45,-.04,.36],[.72,-.28,.34]];
  B.forEach(([x,tip,w],i)=>{ const j=.06*Math.sin(i*2.7); hairClump(X,v,S,[[x*.45,-1.2,.5],[x*.85,-.98,.84],[x*1.0+j,-.6,.97],[x*1.04+j*1.6+.05*Math.sign(x||1),tip,1.0]],w,op()); });
  // wet: a few thin strands stuck together, crossing the clumps
  for(const [a,b,c] of [[[-.3,-.9,.95],[-.36,-.4,1.02],[-.3,-.02,1.03]],[[.32,-.88,.95],[.4,-.42,1.02],[.36,-.06,1.03]],[[-.9,-.7,.5],[-1.04,-.2,.42],[-1.02,.28,.38]]]){ const q=[a,b,c].map(p=>P(...p)); ink(X,q,.022*S,C.base,[.1,.6]); ink(X,q,.008*S,'#0b0c18',[.1,.6]); }
  // wet shine: sharp streaks running down the clumps (wet hair shines in long thin strips, not a neat ring)
  for(const [x,y0,y1,z,w] of [[-.58,-1.02,-.7,.75,.045],[-.3,-1.12,-.62,.88,.05],[-.02,-1.14,-.74,.92,.04],[.26,-1.1,-.56,.9,.05],[.52,-1.02,-.7,.8,.04],[.8,-.86,-.5,.55,.035]]){
    const pts=[0,.5,1].map(t=>P(x*(1+.06*t),lerp(y0,y1,t),z+.08*t)); ink(X,pts,w*S,C.light,[.35,.6]); ink(X,pts.slice(0,2),w*.35*S,'rgba(225,232,255,.9)',[.3,.5]); }
}

// ---------- the seated figure ----------
// pose: sitting on the kerb, knees up, arms crossed on top of the knees, chin resting on the forearms, looking down at the wet road
function seatedHug(X,o){ const u=o.u, sx=o.sx, sy=o.sy; const T=(x,y)=>[sx+x*u,sy-y*u]; const L=pts=>pts.map(p=>T(p[0],p[1]));
  const fo=o.far||[.09,.05];                                         // the far side of the body sits up-right (toward the vanishing point)
  const F=(pts,k=1)=>pts.map(p=>T(p[0]+fo[0]*k,p[1]+fo[1]*k));
  const lw=a=>a*u, LINE='#0f0f20';
  const JN=o.jn||{b:'#3c4770',s:'#283050',d:'#1b2038',l:'#5d6c9c'}, HD=o.hd||{b:'#2e3758',s:'#1e2442',d:'#151933',l:'#4a5788'}, SK=o.sk||{b:'#ecebf4',s:'#a9a7c4',d:'#7d7b9e'};
  const part=(pts,col,shadow,inner,w=.0042)=>{ fillS(X,pts,col); if(shadow) inside(X,pts,()=>shadow.forEach(([sh,c])=>fillS(X,sh,c))); if(inner) inside(X,pts,inner); inkC(X,pts,lw(w),LINE); };

  // ---- far leg: only the knee and shin show, right of the near ones
  part(F([[.2,.36],[.27,.44],[.33,.465],[.372,.42],[.395,.2],[.43,.02],[.45,-.045],[.375,-.05],[.36,.06],[.33,.2],[.28,.31]]),JN.s,[[F([[.15,.3],[.35,.36],[.375,.2],[.41,.0],[.2,-.1]]),JN.d]],()=>{ fillS(X,F([[.28,.44],[.33,.462],[.37,.43],[.34,.425]]),JN.l); });
  part(F([[.335,-.03],[.325,-.1],[.34,-.13],[.58,-.13],[.62,-.1],[.6,-.07],[.5,-.03],[.46,.0],[.37,.0]]),SK.s,[[F([[.3,-.1],[.64,-.1],[.64,-.15],[.3,-.15]]),SK.d]]);
  // ---- far arm: its sleeve and elbow stick out beyond the far knee, to the right of the face
  part(F([[.3,.47],[.4,.5],[.48,.5],[.53,.47],[.53,.42],[.47,.41],[.36,.42]],1.6),HD.b,[[F([[.28,.4],[.56,.4],[.56,.45],[.3,.44]],1.6),HD.s]],()=>{ ink(X,F([[.44,.495],[.5,.49]],1.6),lw(.0028),'rgba(150,170,240,.55)',[.3,.3]); });

  // ---- torso: the back curls forward; the hoodie ends at the hips, jeans below
  part(L([[-.1,.06],[-.13,.16],[-.12,.3],[-.07,.41],[.03,.51],[.13,.575],[.24,.57],[.3,.5],[.24,.36],[.1,.2],[.0,.1]]),HD.b,
    [[L([[-.3,0],[-.04,.08],[-.02,.3],[.06,.44],[.16,.52],[.3,.56],[.3,.8],[-.3,.8]]),'rgba(0,0,0,0)'],[L([[-.3,-.1],[-.05,.08],[-.06,.26],[-.01,.38],[.07,.47],[.18,.545],[-.3,.7]]),HD.s],[L([[-.3,-.1],[-.09,.1],[-.095,.24],[-.3,.3]]),HD.d]],
    ()=>{ fillS(X,L([[-.14,.3],[-.1,.4],[-.02,.48],[.08,.545],[.14,.565],[.09,.53],[0,.465],[-.08,.39],[-.12,.3]]),HD.l);
      ink(X,L([[-.06,.43],[.03,.5],[.12,.55]]),lw(.003),'rgba(140,160,230,.55)',[.3,.3]);
      ink(X,L([[-.13,.15],[-.04,.11],[.06,.12]]),lw(.0028),LINE,[.05,.3]); for(const [a,b] of [[[-.1,.2],[-.02,.19]],[[-.12,.25],[-.05,.26]]]) ink(X,L([a,b]),lw(.002),'rgba(10,12,30,.6)',[.2,.5]); });
  // hood bunched behind the neck, right behind the head
  part(L([[.08,.56],[.1,.63],[.17,.675],[.25,.67],[.29,.62],[.24,.58],[.16,.565]]),HD.b,[[L([[.04,.5],[.12,.62],[.2,.645],[.3,.63],[.3,.5]]),HD.s]],()=>{ fillS(X,L([[.1,.632],[.17,.668],[.25,.664],[.27,.645],[.2,.652],[.13,.638]]),HD.l); ink(X,L([[.12,.62],[.18,.645],[.25,.64]]),lw(.0024),LINE,[.2,.2]); ink(X,L([[.1,.635],[.16,.668],[.23,.668]]),lw(.0026),'rgba(150,170,240,.5)',[.3,.3]); });

  // ---- near leg: jeans, the knee up under the arms, the shin down to the road
  part(L([[-.08,.02],[-.1,.09],[-.05,.17],[.1,.31],[.24,.43],[.31,.465],[.36,.44],[.372,.36],[.39,.2],[.42,.05],[.435,-.035],[.365,-.045],[.35,.06],[.325,.17],[.29,.27],[.235,.31],[.11,.2],[.03,.07]]),JN.b,
    [[L([[-.2,-.1],[.37,-.1],[.335,.06],[.31,.17],[.27,.25],[.215,.27],[.1,.16],[.0,.04],[-.2,.1]]),JN.s],[L([[-.2,-.1],[.36,-.1],[.35,.0],[.32,.12],[.22,.04],[-.2,.0]]),JN.d]],
    ()=>{ fillS(X,L([[.368,.33],[.383,.2],[.41,.06],[.423,.0],[.405,.06],[.375,.2],[.36,.31]]),'rgba(120,140,200,.55)');
      for(const [a,b,c] of [[[.22,.29],[.245,.31],[.275,.325]],[[.2,.255],[.23,.28],[.26,.29]]]) ink(X,L([a,b,c]),lw(.0024),LINE,[.2,.4]);
      for(const [a,b] of [[[.37,.04],[.425,.032]],[[.368,.0],[.43,.008]]]) ink(X,L([a,b]),lw(.002),LINE,[.3,.3]);
      ink(X,L([[-.03,.15],[.1,.28],[.2,.37]]),lw(.0018),'rgba(150,170,230,.45)',[.3,.3]); });
  part(L([[.33,-.03],[.32,-.1],[.335,-.13],[.58,-.13],[.62,-.1],[.6,-.07],[.5,-.03],[.46,.0],[.36,.0]]),SK.b,[[L([[.3,-.04],[.4,-.05],[.62,-.08],[.64,-.15],[.3,-.15]]),SK.s]],
    ()=>{ fillS(X,L([[.32,-.1],[.62,-.1],[.62,-.135],[.32,-.135]]),'#d6d4e6'); ink(X,L([[.32,-.1],[.62,-.1]]),lw(.002),LINE,[.05,.05]);
      for(let k=0;k<3;k++) ink(X,L([[.46+k*.03,-.005-k*.012],[.48+k*.03,-.035-k*.008]]),lw(.0025),'#5a5a80',[.2,.2]); });

  // ---- head (own layer so it can tilt), chin on the forearms
  const HL=mkLayer(), hc=HL.getContext('2d'); const hx=sx+o.head[0]*u, hy=sy-o.head[1]*u;
  drawHead(hc,Object.assign({cx:hx,cy:hy,S:u*.116,yaw:-.55,pitch:-.18,hair:'messy',chinK:.82,eyeK:1.18,eyeH:1.05,iris:['#101a2e','#2c4a7a','#8fb6e8'],lookX:.5,lookY:.9,sad:true,neckK:.82,lightRight:true,
    hairCol:{base:'#262a44',shadow:'#151830',deep:'#0c0e1e',light:'#5d68a4'}},o.headOpt||{}));
  X.save(); X.translate(hx,hy); X.rotate((o.roll||0)*Math.PI/180); X.translate(-hx,-hy); X.drawImage(HL,0,0); X.restore();

  // ---- near arm: the big sleeve runs from the shoulder along the top of the knee; the forearm turns across the knees under the chin
  part(L([[.08,.575],[.18,.6],[.28,.575],[.37,.54],[.45,.52],[.5,.5],[.515,.455],[.48,.425],[.4,.425],[.31,.44],[.2,.47],[.1,.5],[.05,.53]]),HD.b,
    [[L([[0,.3],[.06,.5],[.16,.48],[.3,.45],[.42,.44],[.6,.44],[.6,.3]]),HD.s],[L([[0,.3],[.04,.51],[.1,.49],[.06,.4]]),HD.d]],
    ()=>{ fillS(X,L([[.06,.566],[.18,.596],[.28,.571],[.37,.537],[.45,.517],[.49,.5],[.44,.506],[.36,.526],[.27,.556],[.17,.578],[.08,.552]]),HD.l);
      ink(X,L([[.12,.59],[.22,.6],[.3,.58]]),lw(.003),'rgba(150,170,240,.6)',[.3,.3]);
      for(const [a,b,c] of [[[.3,.56],[.33,.5],[.32,.455]],[[.38,.53],[.4,.48],[.385,.44]],[[.22,.58],[.24,.53]]]) ink(X,L(c?[a,b,c]:[a,b]),lw(.0024),LINE,[.2,.45]);
      for(const y of [.47,.485,.5]) ink(X,L([[.47,y],[.505,y+.004]]),lw(.0016),'rgba(10,12,30,.5)',[.1,.1]); });
  // fingertips of the near hand peeking out of the cuff onto the far forearm
  part(L([[.5,.49],[.535,.5],[.55,.485],[.545,.465],[.515,.46]]),PAL.skin,[[L([[.5,.47],[.56,.47],[.56,.45],[.5,.45]]),PAL.skinS]],()=>{ ink(X,L([[.515,.48],[.545,.478]]),lw(.0015),'#6a3a30',[.2,.4]); },.0034);
  // wet drops
  X.save(); X.globalCompositeOperation='lighter'; for(const [x,y] of [[.17,.64],[.25,.56],[.42,.5],[-.08,.32],[.0,.45],[.36,.3]]){ const d=T(x,y); X.fillStyle='rgba(200,215,255,.6)'; X.beginPath(); X.ellipse(d[0],d[1],lw(.004),lw(.006),0,0,7); X.fill(); } X.restore();
}
