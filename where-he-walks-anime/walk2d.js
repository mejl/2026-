// ===== the young person walking (3/4, facing screen-left like Him), hands tucked in the hoodie pocket, head turned up toward Him =====
// body space: metres, origin on the ground under the body, x to screen-right, y up. phase: 0 = far leg forward, .5 = near leg forward.
function youngWalk(X,o){ const u=o.u, ox=o.ox, oy=o.oy, ph=((o.phase||0)%1+1)%1, tB=(1-Math.cos(ph*Math.PI*2))/2, bob=.012*Math.sin(tB*Math.PI);
  const T=(x,y)=>[ox+x*u,oy-(y+bob*clamp(y/.6))*u], L=pts=>pts.map(p=>T(p[0],p[1])), lw=a=>a*u, LINE='#0f0f20';
  const JN={b:'#3c4770',s:'#283050',d:'#1b2038',l:'#5d6c9c'}, HD={b:'#34406a',s:'#1f2646',d:'#151a33',l:'#5a6aa2'};
  const part=(pts,col,shadows,inner,w=.0036)=>{ fillS(X,pts,col); if(shadows) inside(X,pts,()=>shadows.forEach(([sh,c])=>fillS(X,sh,c))); if(inner) inside(X,pts,inner); inkC(X,pts,lw(w),LINE); };
  // a leg: hip -> knee -> ankle as a tapered jeans tube; the sneaker (side view, turned to face left) at the ankle
  const legAt=(k)=>{ // k: 0 = this leg forward, 1 = this leg back
    const knee=[lerp(-.1,.06,k),lerp(.46,.45,k)], ank=[lerp(-.19,.17,k),lerp(.075,.1,k)], ang=lerp(.22,-.42,k)*-1, lift=lerp(0,.03,k);
    return {knee,ank:[ank[0],ank[1]+lift],ang}; };
  const legs=[{hip:[-.05,.88],k:tB,col:JN,far:true},{hip:[.06,.87],k:1-tB,col:JN,far:false}];
  const drawLeg=(g)=>{ const l=legAt(g.k), h=g.hip, kn=l.knee, an=l.ank, c=g.far?{b:JN.s,s:JN.d}:{b:JN.b,s:JN.s};
    const P=[[h[0]-.075,h[1]],[h[0]+.075,h[1]],[kn[0]+.06,kn[1]],[an[0]+.045,an[1]+.03],[an[0]-.05,an[1]+.035],[kn[0]-.058,kn[1]+.01]];
    part(L(P),c.b,[[L([[h[0]+.02,h[1]+.1],[h[0]+.2,h[1]+.1],[kn[0]+.2,kn[1]],[an[0]+.2,an[1]],[an[0]+.015,an[1]+.03],[kn[0]+.01,kn[1]]]),c.s]],
      ()=>{ ink(X,L([[kn[0]-.04,kn[1]+.03],[kn[0]+.0,kn[1]-.005],[kn[0]+.045,kn[1]+.02]]),lw(.0024),'rgba(10,12,30,.55)',[.2,.3]);
        for(let i=0;i<2;i++) ink(X,L([[an[0]-.045,an[1]+.06+i*.03],[an[0]+.0,an[1]+.05+i*.03],[an[0]+.04,an[1]+.065+i*.03]]),lw(.0022),'rgba(10,12,30,.55)',[.2,.3]); },.0034);
    const a=T(an[0],an[1]); X.save(); X.translate(a[0],a[1]); X.scale(-1,1); sideFoot(X,0,0,u/100*.86,l.ang,{kind:'sneaker',px:lw(.003),shoe:g.far?'#c9c7dc':'#ecebf4'}); X.restore(); };
  const body=()=>{
    legs.forEach(drawLeg);
    // hoodie torso, a little hunched; the kangaroo pocket with both hands in it; the arms bent toward the pocket
    const TOR=L([[-.15,1.37],[-.185,1.29],[-.18,1.1],[-.16,.93],[-.15,.8],[.14,.79],[.165,.93],[.175,1.12],[.185,1.3],[.13,1.38],[.04,1.41],[-.07,1.41]]);
    part(TOR,HD.b,[[L([[.02,1.5],[.3,1.5],[.3,.7],[.06,.7],[.08,1.0],[.05,1.25]]),HD.s],[L([[.14,1.5],[.3,1.5],[.3,.7],[.16,.7],[.17,1.1]]),HD.d],[L([[-.2,1.37],[-.08,1.42],[.0,1.4],[-.1,1.33],[-.19,1.3]]),HD.l]],
      ()=>{ ink(X,L([[-.15,.86],[.0,.85],[.14,.86]]),lw(.0026),'rgba(10,12,30,.6)',[.1,.1]); ink(X,L([[-.02,1.36],[-.015,1.1],[-.01,.82]]),lw(.002),'rgba(10,12,30,.45)',[.05,.05]); },.0038);
    // far arm (behind), sleeve bent into the pocket
    part(L([[-.16,1.33],[-.215,1.2],[-.225,1.05],[-.15,.97],[-.09,1.0],[-.15,1.08],[-.14,1.2]]),HD.s,null,null,.0034);
    // pocket with the hands in it (just the cuffs showing at its openings)
    part(L([[-.11,1.01],[.1,1.01],[.13,.86],[-.13,.86]]),HD.b,[[L([[.02,1.1],[.3,1.1],[.3,.8],[.06,.8]]),HD.s]],()=>{ ink(X,L([[-.12,1.0],[-.15,.87]]),lw(.0024),LINE,[.1,.1]); ink(X,L([[.11,1.0],[.14,.87]]),lw(.0024),LINE,[.1,.1]); },.0032);
    // near arm in front: shoulder, elbow out a little, the forearm into the pocket
    part(L([[.11,1.38],[.2,1.33],[.245,1.18],[.235,1.04],[.15,.95],[.09,.97],[.155,1.06],[.155,1.2],[.09,1.3]]),HD.b,[[L([[.2,1.4],[.35,1.4],[.35,.9],[.2,.95],[.22,1.15]]),HD.s]],
      ()=>{ ink(X,L([[.2,1.12],[.23,1.06]]),lw(.0024),'rgba(10,12,30,.6)',[.2,.4]); ink(X,L([[.13,1.37],[.2,1.34],[.24,1.25]]),lw(.003),'rgba(150,170,240,.6)',[.3,.3]); },.0036);
    // the hood bunched behind the neck
    part(L([[-.1,1.4],[-.08,1.47],[.0,1.5],[.1,1.48],[.13,1.42],[.04,1.41]]),HD.b,[[L([[.0,1.55],[.2,1.55],[.2,1.38],[.03,1.42]]),HD.s]],null,.0034); };
  drawHead(X,Object.assign({cx:ox-.01*u,cy:oy-(1.535+bob)*u,S:u*.118,yaw:-.18,pitch:.1,hair:'messy',chinK:.82,eyeK:1.18,eyeH:1.08,iris:['#101a2e','#2c4a7a','#8fb6e8'],lookX:.85,lookY:-.45,
    sadK:.05,smile:.45,smileEye:.35,shine:.6,neckK:.85,lightRight:true,hairCol:{base:'#262a44',shadow:'#151830',deep:'#0c0e1e',light:'#5d68a4'},body},o.headOpt||{})); }
