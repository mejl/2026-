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
    const ROBE=L(K([[-.06,1.455],[-.15,1.43],[-.2,1.37],[-.18,1.2],[-.155,1.03],[-.17,.9],[-.21,.62],[-.235,.48],[-.26,.3],[-.3,.12],[-.285,.06],[-.2,.035],[-.1,.03],[.0,.045],[.1,.07],[.2,.11],[.255,.15],[.245,.42],[.215,.72],[.195,.92],[.175,1.03],[.195,1.2],[.235,1.36],[.16,1.44],[.05,1.46]],
      [[-.06,1.455],[-.15,1.43],[-.2,1.37],[-.18,1.2],[-.155,1.03],[-.17,.9],[-.19,.62],[-.2,.48],[-.215,.3],[-.235,.12],[-.23,.06],[-.18,.03],[-.09,.0],[.0,.01],[.09,.04],[.18,.1],[.24,.15],[.24,.42],[.215,.72],[.195,.92],[.175,1.03],[.195,1.2],[.235,1.36],[.16,1.44],[.05,1.46]]));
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
    part(NA([[.15,1.42],[.235,1.39],[.27,1.25],[.285,1.06],[.31,.87],[.255,.84],[.2,.86],[.19,1.05],[.18,1.25]]),RB.b,[[NA([[.24,1.5],[.4,1.5],[.4,.8],[.27,.85],[.26,1.1]]),RB.s],[NA([[.2,.9],[.33,.9],[.33,.8],[.2,.8]]),RB.d]],
      ()=>{ ink(X,NA([[.22,1.2],[.235,1.06],[.25,.9]]),lw(.0022),'rgba(96,80,120,.7)',[.2,.35]); ink(X,NA([[.26,1.0],[.28,.9]]),lw(.002),'rgba(96,80,120,.7)',[.2,.35]); },.0034);
    openHand(X,...NA([[.26,.86]])[0],u*.0105,1.75-sw*1.2,false,SK,SKS,INK);
    // ---- mantle: draped round the shoulders, hanging in two panels to the knees (blue stripes near the ends, fringes)
    const NP=L([[.03,1.46],[.13,1.445],[.2,1.41],[.185,1.2],[.175,.98],[.165,.7],[.15,.56],[.07,.55],[.05,.7],[.04,1.0],[.02,1.25]]);   // near panel
    part(NP,MT.b,[[L([[.11,1.5],[.3,1.5],[.3,.5],[.12,.5],[.13,.9],[.13,1.25]]),MT.s]],()=>{ for(const y of [.64,.67,.7]) ; for(const y of [.655,.695]) part(L([[.0,y],[.3,y],[.3,y+.018],[.0,y+.018]]),BLUE);
      fold([[.08,1.3],[.09,1.0],[.1,.62]],.002,'rgba(110,100,150,.55)'); ink(X,L([[.035,1.4],[.04,1.0],[.06,.58]]),lw(.0024),'rgba(150,140,200,.6)',[.1,.1]); },.003);
    const FP=L([[-.05,1.455],[-.13,1.44],[-.195,1.39],[-.19,1.2],[-.17,.95],[-.15,.68],[-.135,.56],[-.07,.55],[-.055,.7],[-.045,1.0],[-.03,1.3]]);  // far panel
    part(FP,MT.b,[[L([[-.3,1.5],[-.13,1.5],[-.14,1.2],[-.12,.9],[-.1,.5],[-.3,.5]]),'rgba(214,208,234,.55)']],()=>{ for(const y of [.655,.695]) part(L([[-.3,y],[.0,y],[.0,y+.018],[-.3,y+.018]]),BLUE);
      fold([[-.1,1.3],[-.1,1.0],[-.1,.62]],.002,'rgba(110,100,150,.5)'); },.003);
    // collar: the mantle rolls round the back of the neck
    part(L([[-.1,1.47],[-.05,1.5],[.04,1.505],[.13,1.475],[.17,1.44],[.08,1.445],[0,1.45],[-.07,1.445]]),MT.b,[[L([[.04,1.55],[.25,1.55],[.25,1.4],[.06,1.44]]),MT.s]],null,.003);
    // fringes at the panel corners
    for(const [x0,x1] of [[.075,.145],[-.13,-.075]]) for(let k=0;k<4;k++){ const x=lerp(x0,x1,k/3); ink(X,L([[x,.555],[x+.004,.5],[x+.002,.46]]),lw(.0045),'#f6f1e4',[.05,.4]); ink(X,L([[x,.555],[x+.004,.5],[x+.002,.46]]),lw(.0012),'rgba(90,80,120,.6)',[.05,.4]); }
    // ---- far arm (screen-left): reaching out toward the young person; the wide sleeve hangs below the forearm
    const ex=lerp(-.3,-.4,R), ey=lerp(1.05,1.19,R), wx=lerp(-.36,-.6,R), wy=lerp(.92,1.12,R);
    part(L([[-.13,1.42],[-.22,1.405],[ex-.02,ey+.07],[wx-.03,wy+.05],[wx-.06,wy-.02],[wx-.02,wy-.1],[wx+.06,wy-.16],[ex+.06,ey-.17],[ex+.1,ey-.06],[-.18,1.22]]),RB.b,
      [[L([[ex+.15,ey-.06],[wx+.1,wy-.08],[wx+.06,wy-.25],[ex+.2,ey-.3]]),RB.s],[L([[-.3,1.5],[-.13,1.5],[-.17,1.3],[-.3,1.25]]),RB.s]],
      ()=>{ fold([[ex+.04,ey-.02],[wx+.06,wy-.06],[wx+.02,wy-.12]],.0022); fold([[ex+.07,ey-.1],[wx+.08,wy-.14]],.002); fold([[-.2,1.33],[ex+.03,ey+.03]],.002,'rgba(120,104,150,.5)'); },.0034);
    openHand(X,...T(wx-.035,wy+.005),u*.0105,-.12,true,SK,SKS,INK);
  };
  // head on top: long hair, beard, a gentle look toward the young person
  drawHead(X,Object.assign({cx:ox-.005*u,cy:oy-(1.645+bob)*u,S:u*.108,yaw:.32,beard:true,lookX:-.65,lookY:.45,smile:.55,body:body},o.headOpt||{})); }
