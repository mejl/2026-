// ===== Jesus full figure v3: a 3/4 walking pose turned toward screen-left (toward the one He comes for) =====
// laid out in body space (metres, origin on the ground under the body, x to screen-right, y up), the way an animator
// draws a pose: a tapering silhouette (shoulders > waist, robe flaring with the step), cloth that follows the body,
// a mantle draped over the shoulders, a reaching arm with an open hand, the other hand open at His side.

// an open hand, drawn in hand space (cm-ish units, wrist at the origin, fingers along +x), palm toward the viewer
function openHand(X,x,y,s,ang,flip,col,shade,line){ X.save(); X.translate(x,y); X.rotate(ang); X.scale(flip?-s:s,s);
  const lw=1.1/s*s; // keep in hand units
  const palm=[[0,-3.2],[3.8,-4.2],[8.2,-3.6],[9.6,-.6],[9.2,2.6],[6.2,4.2],[2.2,3.6],[0,2.6]];
  // fingers: base on the palm edge, slight curl, decreasing length (index, middle, ring, little)
  const F=[[[8.4,-3.4],[12.6,-4.6],[16.4,-5.0]],[[9.3,-1.4],[14.2,-1.9],[18.2,-1.8]],[[9.3,.8],[13.8,1.0],[17.2,1.6]],[[8.6,2.7],[12.0,3.4],[14.6,4.4]]];
  const th=[[3.2,-3.6],[6.2,-6.6],[9.0,-8.6]];
  const finger=(pts,w)=>{ ink(X,pts,w,col,[.02,.28]); };
  X.lineJoin='round';
  // outline pass: draw slightly thicker dark shapes first, then the skin on top (gives a clean ink contour)
  for(const f of F) ink(X,f,3.3,line,[.02,.28]); ink(X,th,3.6,line,[.02,.3]); fillS(X,palm,line); X.save(); X.lineWidth=1.2; X.strokeStyle=line; pathOf(X,cr(palm,true)); X.stroke(); X.restore();
  for(const f of F) finger(f,2.5); finger(th,2.8); fillS(X,palm,col);
  // shading: the heel of the palm and the little-finger side
  inside(X,palm,()=>{ fillS(X,[[0,1.2],[5,2.2],[9.4,1.6],[9.6,5],[0,5]],shade); });
  ink(X,[[2.6,-1.2],[5.4,-.2],[8.2,-.6]],.55,'rgba(110,60,45,.6)',[.3,.3]);      // palm crease
  for(const f of F){ const a=f[1]; ink(X,[[a[0]-.4,a[1]-.9],[a[0]+.3,a[1]+.9]],.45,'rgba(110,60,45,.45)',[.3,.3]); }   // knuckle creases
  X.restore(); }

function jesusWalk(X,o){ const u=o.u, ox=o.ox, oy=o.oy;
  // walk cycle: phase 0 = contact with the far leg forward (key A), 0.5 = contact with the near leg forward (key B); in-betweens blend the drawings
  const ph=((o.phase||0)%1+1)%1, tB=(1-Math.cos(ph*Math.PI*2))/2, bob=.014*Math.sin(tB*Math.PI), lift=.045*Math.sin(tB*Math.PI);
  const T=(x,y)=>[ox+x*u,oy-(y+bob*clamp(y/.7))*u];
  const K=(a,b)=>a.map((p,i)=>[lerp(p[0],b[i][0],tB),lerp(p[1],b[i][1],tB)]); const L=pts=>pts.map(p=>T(p[0],p[1]));
  const lw=a=>a*u, INK='#3a2a40', SK='#e0aa86', SKS='#b57d66';
  const RB={b:'#f3ead6',s:'#cfc3dc',d:'#ad9fc6',l:'#fffaf0'}, MT={b:'#fdfbf6',s:'#d9d3ea',d:'#bcb3d6'}, BLUE='#2d5fd8', SASH={b:'#8c5c2c',s:'#6a421e'};
  const part=(pts,col,shadows,inner,w=.0034)=>{ fillS(X,pts,col); if(shadows) inside(X,pts,()=>shadows.forEach(([sh,c])=>fillS(X,sh,c))); if(inner) inside(X,pts,inner); inkC(X,pts,lw(w),INK); };
  const fold=(pts,w=.0022,c='rgba(96,80,120,.7)')=>ink(X,L(pts),lw(w),c,[.2,.35]);
  const R=o.reach??1;   // how far the far arm reaches out (0..1)

  const body=()=>{
    const FOOT=[[-.21,.015],[-.2,.05],[-.13,.065],[-.06,.05],[-.035,.025],[-.06,.005],[-.15,.0]];
    const foot=(dx,dy,heel,col)=>{ const Q=pts=>L(pts.map(p=>[p[0]+dx,p[1]+dy+heel*clamp((p[0]+.21)/.17)]));
      part(Q(FOOT),col,[[Q([[-.23,.0],[-.1,.0],[-.12,.03],[-.23,.03]]),SKS]],()=>{ for(const x of [-.075,-.1,-.122]) ink(X,Q([[x,.045],[x-.004,.01]]),lw(.0014),'rgba(110,60,45,.5)',[.2,.2]); },.003);
      ink(X,Q([[-.215,.0],[-.04,.005]]),lw(.008),'#6a4424',[.05,.05]); ink(X,Q([[-.15,.06],[-.13,.02],[-.1,.06]]),lw(.005),'#7a4c26',[.1,.1]); };
    const FRONT=[0,0], BACK=[.22,.06];
    const farF=[lerp(FRONT[0],BACK[0],tB),lerp(FRONT[1],BACK[1],tB)+(ph>=.5?lift:0),ph<.5?.05*tB:0];
    const nearF=[lerp(BACK[0],FRONT[0],tB)+.06,lerp(BACK[1],FRONT[1],tB)-.02+(ph<.5?lift:0),ph>=.5?.05*(1-tB):0];
    const feet=[[farF,SKS],[nearF,SK]], behind=feet.filter(f=>f[0][0]>.09), front=feet.filter(f=>f[0][0]<=.09);
    behind.forEach(([f,c])=>foot(f[0],f[1],f[2],SKS));
    // ---- the robe: tapering from the shoulders to the sash, flaring with the step; the forward (far) leg pushes the cloth forward
    const hemSw=.022*Math.sin(ph*Math.PI*2-.9), HS=pts=>pts.map(p=>[p[0]+hemSw*clamp((.5-p[1])/.42),p[1]]);   // the hem swings a little behind the step
    const ROBE=L(HS(K([[-.06,1.455],[-.15,1.43],[-.2,1.37],[-.18,1.2],[-.155,1.03],[-.17,.9],[-.21,.62],[-.235,.48],[-.26,.3],[-.3,.12],[-.285,.06],[-.2,.035],[-.1,.03],[.0,.045],[.1,.07],[.2,.11],[.255,.15],[.245,.42],[.215,.72],[.195,.92],[.175,1.03],[.195,1.2],[.235,1.36],[.16,1.44],[.05,1.46]],
      [[-.06,1.455],[-.15,1.43],[-.2,1.37],[-.18,1.2],[-.155,1.03],[-.17,.9],[-.19,.62],[-.2,.48],[-.215,.3],[-.235,.12],[-.23,.06],[-.18,.03],[-.09,.0],[.0,.01],[.09,.04],[.18,.1],[.24,.15],[.24,.42],[.215,.72],[.195,.92],[.175,1.03],[.195,1.2],[.235,1.36],[.16,1.44],[.05,1.46]])));
    part(ROBE,RB.b,[
      [L([[.06,1.5],[.3,1.5],[.3,.0],[.15,.07],[.12,.3],[.09,.6],[.11,.85],[.1,.97],[.07,1.1],[.08,1.3]]),RB.s],                       // near side turned from the light
      [L([[.18,1.5],[.3,1.5],[.3,.0],[.23,.12],[.22,.45],[.19,.85],[.17,1.0],[.165,1.2]]),RB.d],[L([[-.2,.99],[.22,.99],[.22,.95],[.1,.93],[-.05,.95],[-.2,.94]]),'rgba(160,145,195,.55)'],
      [L(K([[-.13,.98],[-.07,.98],[-.11,.6],[-.2,.15],[-.25,.1],[-.22,.5]],[[-.06,.98],[.0,.98],[-.02,.6],[-.08,.1],[-.13,.06],[-.11,.5]])),RB.l]],                                    // light on the forward thigh/knee
      ()=>{ fold([[-.02,.98],[-.035,.6],[-.06,.3],[-.07,.05]],.0026); fold([[.06,.97],[.07,.62],[.1,.3],[.13,.08]],.0026);   // long folds from the sash to the hem
        fold([[-.12,.85],[-.16,.55],[-.2,.25]],.002,'rgba(120,104,150,.55)'); fold([[.15,.9],[.18,.5],[.21,.18]],.002);
        fold([[-.03,.4],[.0,.2],[.02,.06]],.0022);
        fillS(X,L(K([[.1,.07],[.2,.11],[.255,.15],[.25,.2],[.18,.15],[.12,.11]],[[.09,.04],[.18,.1],[.24,.15],[.235,.2],[.17,.14],[.11,.08]])),RB.d);                                                                     // the deep fold between the legs
        fold([[-.08,1.3],[-.05,1.18],[-.06,1.07]],.002); fold([[.08,1.3],[.07,1.15]],.002);                            // chest folds above the sash
        for(const [a,b] of [[[-.14,1.08],[-.08,1.05]],[[.1,1.07],[.16,1.08]],[[-.05,1.09],[.04,1.085]]]) fold([a,b],.002);   // blousing over the sash
        ink(X,L(K([[-.28,.1],[-.2,.05],[-.08,.045],[.04,.06],[.14,.09],[.24,.14]],[[-.225,.1],[-.17,.04],[-.08,.015],[.04,.03],[.14,.08],[.23,.14]])),lw(.003),'rgba(150,130,180,.55)',[.1,.1]); });   // hem thickness
    // the forward foot + sandal in front of the hem
    front.forEach(([f,c])=>foot(f[0],f[1],f[2],c));
    // ---- sash: wrapped cloth belt, knot on the near side, the end hanging over the hip
    const SA=L([[-.158,1.06],[.18,1.065],[.185,1.0],[-.162,.995]]); part(SA,SASH.b,[[L([[.06,1.1],[.25,1.1],[.25,.95],[.06,.95]]),SASH.s]],()=>{ for(const x of [-.1,-.03,.05,.12]) fold([[x,1.06],[x+.01,1.0]],.0016,'rgba(50,28,10,.5)'); },.003);
    part(L([[.1,1.03],[.135,1.035],[.15,.86],[.12,.78],[.095,.85]]),SASH.b,[[L([[.125,1.1],[.2,1.1],[.2,.7],[.13,.7]]),SASH.s]],null,.0028);
    part(L([[.085,1.06],[.13,1.07],[.14,1.02],[.1,1.0]]),SASH.s,null,null,.0028);
    // ---- near arm (screen-right): hangs relaxed in a wide sleeve, the hand open toward the viewer
    const sw=lerp(-.05,.06,tB), NA=pts=>L(pts.map(p=>[p[0]+sw*(1.42-p[1]),p[1]]));
    if(!o.noArms){
    part(NA([[.15,1.42],[.235,1.39],[.27,1.25],[.285,1.06],[.31,.87],[.255,.84],[.2,.86],[.19,1.05],[.18,1.25]]),RB.b,[[NA([[.24,1.5],[.4,1.5],[.4,.8],[.27,.85],[.26,1.1]]),RB.s],[NA([[.2,.9],[.33,.9],[.33,.8],[.2,.8]]),RB.d]],
      ()=>{ ink(X,NA([[.22,1.2],[.235,1.06],[.25,.9]]),lw(.0022),'rgba(96,80,120,.7)',[.2,.35]); ink(X,NA([[.26,1.0],[.28,.9]]),lw(.002),'rgba(96,80,120,.7)',[.2,.35]); },.0034);
    openHand(X,...NA([[.26,.86]])[0],u*.0105,1.75-sw*1.2,false,SK,SKS,INK); }
    // ---- mantle: draped round the shoulders, hanging in two panels to the knees (blue stripes near the ends, fringes)
    // mantle panels: cloth hanging from the shoulders, square corners, a slightly wavy hem, folds with a lit edge; the hems swing a little behind the step
    const msw=.012*Math.sin(ph*Math.PI*2-.7), D=pts=>L(pts.map(p=>[p[0]+msw*clamp((1.0-p[1])/.45),p[1]]));
    const stripFold=(x0,x1,b0,b1)=>{ fillS(X,D([[x0,1.38],[x0+.011,1.38],[b0+.013,.552],[b0,.552]]),MT.s); ink(X,D([[x0+.013,1.36],[b1,.56]]),lw(.003),'rgba(255,255,255,.9)',[.15,.15]); };
    const NP=D([[.03,1.46],[.13,1.445],[.2,1.41],[.192,1.2],[.188,.98],[.184,.76],[.18,.6],[.178,.552],[.178,.552],[.15,.558],[.12,.549],[.09,.556],[.06,.55],[.05,.553],[.05,.553],[.047,.7],[.042,.95],[.035,1.2],[.024,1.35]]);   // near panel
    part(NP,MT.b,[[D([[.162,1.5],[.3,1.5],[.3,.5],[.166,.5],[.168,.9],[.172,1.25]]),MT.s]],()=>{ stripFold(.082,.094,.086,.106); stripFold(.132,.144,.138,.154);
      for(const y of [.655,.695]) part(D([[.0,y],[.3,y],[.3,y+.018],[.0,y+.018]]),BLUE); ink(X,D([[.036,1.4],[.042,1.0],[.054,.58]]),lw(.0024),'rgba(150,140,200,.6)',[.1,.1]); },.003);
    const FP=D([[-.05,1.455],[-.13,1.44],[-.195,1.39],[-.192,1.2],[-.18,.95],[-.168,.7],[-.16,.56],[-.158,.553],[-.158,.553],[-.13,.558],[-.1,.549],[-.075,.556],[-.06,.552],[-.06,.552],[-.056,.7],[-.048,1.0],[-.035,1.3]]);  // far panel
    part(FP,MT.b,[[D([[-.3,1.5],[-.14,1.5],[-.15,1.2],[-.14,.9],[-.13,.5],[-.3,.5]]),'rgba(214,208,234,.55)']],()=>{ stripFold(-.112,-.1,-.112,-.094);
      for(const y of [.655,.695]) part(D([[-.3,y],[.0,y],[.0,y+.018],[-.3,y+.018]]),BLUE); },.003);
    // collar: the mantle rolls round the back of the neck
    part(L([[-.1,1.47],[-.05,1.5],[.04,1.505],[.13,1.475],[.17,1.44],[.08,1.445],[0,1.45],[-.07,1.445]]),MT.b,[[L([[.04,1.55],[.25,1.55],[.25,1.4],[.06,1.44]]),MT.s]],null,.003);
    // fringes: a knotted tassel at each corner of the panels
    for(const x of [.172,.056,-.152,-.064]){ const sway=msw*1.6; const top=[x,.552], knot=[x+sway*.4,.522], end=[x+sway,.45];
      ink(X,D([top,knot,end]),lw(.011),'#f6f1e4',[.05,.35]); ink(X,D([top,knot,end]),lw(.0016),'rgba(90,80,120,.6)',[.05,.35]);
      const k=D([knot])[0]; X.fillStyle='#f6f1e4'; X.beginPath(); X.ellipse(k[0],k[1],lw(.0075),lw(.006),0,0,7); X.fill(); X.lineWidth=lw(.0012); X.strokeStyle='rgba(90,80,120,.7)'; X.stroke(); }
    // ---- far arm (screen-left): reaching out toward the young person; the wide sleeve hangs below the forearm
    if(!o.noArms){ const ex=lerp(-.3,-.4,R), ey=lerp(1.05,1.19,R), wx=lerp(-.36,-.6,R), wy=lerp(.92,1.12,R);
    part(L([[-.13,1.42],[-.22,1.405],[ex-.02,ey+.07],[wx-.03,wy+.05],[wx-.06,wy-.02],[wx-.02,wy-.1],[wx+.06,wy-.16],[ex+.06,ey-.17],[ex+.1,ey-.06],[-.18,1.22]]),RB.b,
      [[L([[ex+.15,ey-.06],[wx+.1,wy-.08],[wx+.06,wy-.25],[ex+.2,ey-.3]]),RB.s],[L([[-.3,1.5],[-.13,1.5],[-.17,1.3],[-.3,1.25]]),RB.s]],
      ()=>{ fold([[ex+.04,ey-.02],[wx+.06,wy-.06],[wx+.02,wy-.12]],.0022); fold([[ex+.07,ey-.1],[wx+.08,wy-.14]],.002); fold([[-.2,1.33],[ex+.03,ey+.03]],.002,'rgba(120,104,150,.5)'); },.0034);
    openHand(X,...T(wx-.035,wy+.005),u*.0105,-.12,true,SK,SKS,INK); }
    if(o.extra) o.extra(T,u,X);
  };
  // head on top: long hair, beard, a gentle look toward the young person
  drawHead(X,Object.assign({cx:ox-.005*u,cy:oy-(1.645+bob)*u,S:u*.108,yaw:.32,beard:true,lookX:-.65,lookY:.55,smile:.7,kind:true,smileEye:.6,eyeOpen:.86,body:body},o.headOpt||{})); }

// ===== Jesus kneeling on one knee (3/4, facing screen-left toward the one He comes for), holding out His hand =====
// body space: metres, origin on the ground under the hips, x to screen-right, y up.
function jesusKneel(X,o){ const u=o.u, ox=o.ox, oy=o.oy, R=o.reach??1; const T=(x,y)=>[ox+x*u,oy-y*u]; const L=pts=>pts.map(p=>T(p[0],p[1]));
  const lw=a=>a*u, INK='#3a2a40', SK='#e0aa86', SKS='#b57d66';
  const RB={b:'#f3ead6',s:'#cfc3dc',d:'#ad9fc6',l:'#fffaf0'}, MT={b:'#fdfbf6',s:'#d9d3ea'}, BLUE='#2d5fd8', SASH={b:'#8c5c2c',s:'#6a421e'};
  const part=(pts,col,shadows,inner,w=.0034)=>{ fillS(X,pts,col); if(shadows) inside(X,pts,()=>shadows.forEach(([sh,c])=>fillS(X,sh,c))); if(inner) inside(X,pts,inner); inkC(X,pts,lw(w),INK); };
  const fold=(pts,w=.0022,c='rgba(96,80,120,.7)')=>ink(X,L(pts),lw(w),c,[.2,.35]);
  const body=()=>{
    // the sole of the kneeling (near) foot shows behind, toes on the ground
    part(L([[.4,.0],[.43,.07],[.5,.09],[.53,.05],[.51,.0]]),SKS,null,null,.003);
    // the robe: over the raised far knee, pooled on the ground round the kneeling leg
    const ROBE=L([[-.1,1.01],[-.2,.99],[-.25,.93],[-.22,.78],[-.2,.63],[-.27,.57],[-.36,.53],[-.41,.47],[-.385,.26],[-.37,.07],[-.43,.0],[-.25,-.01],[-.08,.0],[.08,-.005],[.22,.0],[.38,.01],[.47,.05],[.42,.16],[.3,.3],[.22,.46],[.19,.62],[.17,.8],[.2,.94],[.13,1.0],[.0,1.02]]);
    part(ROBE,RB.b,[[L([[.02,1.1],[.3,1.1],[.5,.1],[.5,-.05],[.12,-.05],[.1,.3],[.06,.6],[.04,.85]]),RB.s],[L([[.15,1.1],[.3,1.1],[.5,.06],[.5,-.05],[.3,-.05],[.34,.12],[.24,.3],[.16,.55],[.13,.8]]),RB.d],
      [L([[-.36,.535],[-.27,.575],[-.2,.6],[-.12,.55],[-.2,.5],[-.3,.49]]),RB.l],[L([[-.42,.45],[-.37,.47],[-.33,.3],[-.32,.08],[-.38,.06],[-.39,.26]]),RB.l]],
      ()=>{ fold([[-.18,.55],[-.12,.4],[-.06,.2],[-.02,.04]],.0026); fold([[-.28,.5],[-.25,.3],[-.27,.06]],.0022); fold([[.05,.55],[.08,.3],[.12,.06]],.0024);   // folds falling from the knee and the sash
        fold([[.18,.3],[.3,.15],[.4,.06]],.0022); fold([[-.08,.85],[-.06,.72]],.002); fold([[.08,.85],[.07,.72]],.002);
        ink(X,L([[-.43,.005],[-.25,-.005],[-.05,.0],[.2,.005],[.42,.03]]),lw(.003),'rgba(150,130,180,.55)',[.1,.1]); });
    // the planted far foot, sandal, in front of the hem
    part(L([[-.5,.012],[-.49,.045],[-.43,.06],[-.37,.05],[-.35,.025],[-.37,.005],[-.45,.0]]),SK,[[L([[-.52,.0],[-.42,.0],[-.43,.025],[-.52,.025]]),SKS]],null,.003);
    ink(X,L([[-.505,.0],[-.35,.004]]),lw(.007),'#6a4424',[.05,.05]); ink(X,L([[-.45,.055],[-.43,.02],[-.4,.055]]),lw(.0045),'#7a4c26',[.1,.1]);
    // sash and its hanging end
    part(L([[-.205,.66],[.18,.665],[.185,.605],[-.21,.6]]),SASH.b,[[L([[.06,.7],[.25,.7],[.25,.55],[.06,.55]]),SASH.s]],null,.003);
    part(L([[.1,.63],[.135,.635],[.15,.47],[.12,.41],[.095,.47]]),SASH.b,[[L([[.125,.7],[.2,.7],[.2,.35],[.13,.35]]),SASH.s]],null,.0028);
    // near arm: resting, the hand open on the thigh
    part(L([[.12,.99],[.21,.95],[.25,.8],[.27,.62],[.26,.5],[.19,.48],[.15,.55],[.15,.75],[.14,.9]]),RB.b,[[L([[.2,1.1],[.35,1.1],[.35,.45],[.22,.5],[.22,.8]]),RB.s]],()=>{ fold([[.19,.85],[.21,.7],[.22,.56]],.002); },.0034);
    openHand(X,...T(.205,.5),u*.0105,1.45,false,SK,SKS,INK);
    // mantle panels: the far one falls onto the raised knee
    const NP=L([[.03,1.02],[.13,1.005],[.19,.97],[.185,.8],[.18,.6],[.172,.36],[.172,.36],[.14,.366],[.1,.357],[.07,.363],[.05,.36],[.05,.36],[.045,.6],[.035,.85],[.025,.95]]);
    part(NP,MT.b,[[L([[.155,1.1],[.3,1.1],[.3,.3],[.155,.3],[.165,.8]]),MT.s]],()=>{ for(const y of [.43,.47]) part(L([[.0,y],[.3,y],[.3,y+.016],[.0,y+.016]]),BLUE); },.003);
    const FP=L([[-.05,1.015],[-.13,1.0],[-.19,.96],[-.2,.8],[-.21,.66],[-.26,.585],[-.3,.56],[-.3,.56],[-.24,.54],[-.17,.545],[-.12,.55],[-.1,.552],[-.1,.552],[-.07,.7],[-.05,.85]]);
    part(FP,MT.b,[[L([[-.35,1.1],[-.14,1.1],[-.15,.8],[-.17,.6],[-.35,.5]]),'rgba(214,208,234,.55)']],()=>{ for(const y of [.7,.735]) part(L([[-.35,y],[0,y],[0,y+.016],[-.35,y+.016]]),BLUE); },.003);
    part(L([[-.1,1.03],[-.05,1.06],[.04,1.065],[.13,1.035],[.17,1.0],[.08,1.005],[0,1.01],[-.07,1.005]]),MT.b,[[L([[.04,1.1],[.25,1.1],[.25,.96],[.06,1.0]]),MT.s]],null,.003);
    for(const [x,y] of [[.168,.36],[.054,.36],[-.29,.56],[-.11,.552]]){ ink(X,L([[x,y],[x+.002,y-.03],[x,y-.075]]),lw(.011),'#f6f1e4',[.05,.35]); ink(X,L([[x,y],[x+.002,y-.03],[x,y-.075]]),lw(.0016),'rgba(90,80,120,.6)',[.05,.35]); }
    // far arm reaching out toward them, palm up; the wide sleeve hangs under the forearm
    const ex=lerp(-.3,-.38,R), ey=lerp(.74,.8,R), wx=lerp(-.42,-.56,R), wy=lerp(.62,.68,R);
    part(L([[-.13,.98],[-.22,.965],[ex-.02,ey+.06],[wx-.02,wy+.045],[wx-.05,wy-.02],[wx-.01,wy-.09],[wx+.06,wy-.15],[ex+.06,ey-.16],[ex+.1,ey-.06],[-.18,.8]]),RB.b,
      [[L([[ex+.15,ey-.06],[wx+.1,wy-.07],[wx+.06,wy-.24],[ex+.2,ey-.28]]),RB.s]],()=>{ fold([[ex+.04,ey-.02],[wx+.05,wy-.06],[wx+.02,wy-.11]],.0022); fold([[ex+.07,ey-.1],[wx+.08,wy-.13]],.002); },.0034);
    openHand(X,...T(wx-.03,wy+.004),u*.0105,-.25,true,SK,SKS,INK);
  };
  drawHead(X,Object.assign({cx:ox-.1*u,cy:oy-1.145*u,S:u*.108,yaw:.4,pitch:-.14,beard:true,lookX:-.7,lookY:.6,smile:.7,kind:true,smileEye:.6,eyeOpen:.84,body},o.headOpt||{})); }
