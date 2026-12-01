// ===== townspeople for cut-ins: drawn on the same head rig with their own palettes, hair and clothes =====
// swap the shared palettes (skin, beard, long-hair colours) for one character, then restore them
function withLook(look,fn){ const sP=Object.assign({},PAL), sH=Object.assign({},HC); Object.assign(PAL,look.pal||{}); Object.assign(HC,look.hc||{}); try{ return fn(); } finally{ Object.assign(PAL,sP); Object.assign(HC,sH); } }
const LOOK_WOMAN={ pal:{skin:'#f0c4a4',skinS:'#c99382',skinS2:'#a8705f',skinL:'#fde0c8',line:'#4a2418',hair:'#4a2416',hairS:'#2c130b',hairLine:'#1c0a06'}, hc:{base:'#4a2416',shadow:'#2c130b',deep:'#1c0b06',light:'#8a4a2c',shine:'#b0704a',line:'#1c0a06'} };
const LOOK_OLD={ pal:{skin:'#d8a07c',skinS:'#ad7660',skinS2:'#8e5a48',line:'#3a1e14',hair:'#c8c4cc',hairS:'#8e8a98',hairL:'#eeeaf2',hairLine:'#4a4656'} };
// a woman leaning at an open window, one hand on the sill, a cardigan over a blouse
function windowWoman(X,o){ const S=o.S; return withLook(LOOK_WOMAN,()=>drawHead(X,Object.assign({cx:o.cx,cy:o.cy,S,yaw:.35,pitch:-.12,chinK:.86,eyeK:1.1,eyeH:1.05,iris:['#1c0e08','#5a3418','#c48a52'],fem:true,kind:true,lookX:.7,lookY:.5,neckK:.78,
  body:(v,P)=>{ const BY=o.bodyY||6; const pt=(x,y,z=0)=>{ const p=P(x*.8,(y-2)*.8+1.56,z); return [p[0],p[1]]; };
    const B=[pt(-2.5+(BY-6)*.05,BY),pt(-2.45,3.4),pt(-2.2,2.6),pt(-1.6,2.12),pt(-.55,1.92),pt(.55,1.92),pt(1.6,2.12),pt(2.2,2.6),pt(2.45,3.4),pt(2.5-(BY-6)*.05,BY)];
    fillS(X,B,'#b8566a'); inside(X,B,()=>{ fillS(X,[pt(.5,1.8),pt(2.8,1.8),pt(2.8,BY+.2),pt(.9,BY+.2),pt(1.0,3.4)],'#8a3a52'); fillS(X,[pt(-2,2.3),pt(-1.4,2.1),pt(-1.1,2.6),pt(-1.7,2.8)],'#d47a8a');
      fillS(X,[pt(-.62,1.9),pt(0,3.6),pt(.62,1.9)],'#f4ece2'); fillS(X,[pt(.05,1.95),pt(.62,1.9),pt(.1,3.4)],'#d6cad8'); fillS(X,[pt(-.4,1.9),pt(0,2.6),pt(.4,1.9)],PAL.skin); });
    inkC(X,B,.022*S,'#3a1424'); ink(X,[pt(-.62,1.95),pt(-.1,3.6),pt(-.05,BY)],.02*S,'#3a1424',[.05,.05]); ink(X,[pt(.62,1.95),pt(.1,3.6),pt(.05,BY)],.02*S,'#3a1424',[.05,.05]);
    for(let y=3.9;y<BY-.3;y+=.8){ const b=pt(-.25,y); X.fillStyle='#f0e2c8'; X.beginPath(); X.arc(b[0],b[1],.06*S,0,7); X.fill(); }
    if(o.wave) wavingArm(X,pt,S,o.wave.k,o.wave.w); }},o.head||{}))); }
// her left arm raised and waving (screen-right side): shoulder at the bust edge, elbow out to the side, forearm up, an open hand
// k: 0 arm down .. 1 raised; w: -1..1 the wave (forearm and hand swing about the elbow)
function _tube(pts,ws){ const n=pts.length, A=[], B=[]; for(let i=0;i<n;i++){ const a=pts[Math.max(0,i-1)], b=pts[Math.min(n-1,i+1)]; let dx=b[0]-a[0], dy=b[1]-a[1]; const l=Math.hypot(dx,dy)||1; dx/=l; dy/=l;
  A.push([pts[i][0]-dy*ws[i]/2,pts[i][1]+dx*ws[i]/2]); B.push([pts[i][0]+dy*ws[i]/2,pts[i][1]-dx*ws[i]/2]); } return A.concat(B.reverse()); }
function wavingArm(X,pt,S,k,w){ const sh=pt(1.75,2.45), el0=pt(2.3,4.4), el1=pt(3.25,2.15), el=[lerp(el0[0],el1[0],k),lerp(el0[1],el1[1],k)];
  const fa=lerp(Math.PI*.5,-Math.PI*.5+.12*w,k), fl=1.45*S, wr=[el[0]+Math.cos(fa)*fl,el[1]+Math.sin(fa)*fl];
  // the sleeve: upper arm and forearm, tapering, the cuff turned back at the wrist
  const SL=_tube([sh,[lerp(sh[0],el[0],.5),lerp(sh[1],el[1],.5)],el,[lerp(el[0],wr[0],.5),lerp(el[1],wr[1],.5)],wr],[.62*S,.58*S,.52*S,.46*S,.42*S]);
  fillS(X,SL,'#b8566a'); inside(X,SL,()=>{ fillS(X,_tube([[sh[0]+.12*S,sh[1]],[el[0]+.14*S,el[1]],[wr[0]+.12*S,wr[1]]],[.3*S,.28*S,.22*S]),'#8a3a52');
    ink(X,[[el[0]-.18*S,el[1]+.05*S],[el[0]+.02*S,el[1]-.06*S],[el[0]+.18*S,el[1]+.04*S]],.025*S,'rgba(58,20,36,.55)',[.2,.3]); }); inkC(X,SL,.022*S,'#3a1424');
  const cf=_tube([[lerp(el[0],wr[0],.86),lerp(el[1],wr[1],.86)],wr],[.48*S,.5*S]); fillS(X,cf,'#d47a8a'); inkC(X,cf,.02*S,'#3a1424');
  // the open hand, palm toward us, fingers up, tilting with the wave
  handPalm(X,wr[0],wr[1]+.04*S,S/13,fa+Math.PI+.1*w,{flip:true,col:PAL.skin,shade:PAL.skinS,line:'#4a2418',px:.018*S,fw:2.4,curl:.08,thumb:.1}); }
// an old man sitting under an awning: grey short hair under a knitted beanie, grey stubble beard, a worn jacket with the collar up
function oldMan(X,o){ const S=o.S; return withLook(LOOK_OLD,()=>{ const v=drawHead(X,Object.assign({cx:o.cx,cy:o.cy,S,yaw:-.4,pitch:.12,chinK:.95,eyeK:.82,eyeH:.85,iris:['#1a1612','#4a4038','#8a7a66'],age:1,kind:true,beard:true,hair:'short',noBangs:true,hairCol:{base:'#b8b4c0',shadow:'#86828e',light:'#e6e2ec'},
    lookX:.5,lookY:-.6,neckK:1.05,
    body:(v,P)=>{ const pt=(x,y,z=0)=>{ const p=P(x*.95,(y-2)*.95+1.5,z); return [p[0],p[1]]; };
      const B=[pt(-2.6,6),pt(-2.6,3.4),pt(-2.35,2.6),pt(-1.7,2.12),pt(-.6,1.95),pt(.6,1.95),pt(1.7,2.12),pt(2.35,2.6),pt(2.6,3.4),pt(2.6,6)];
      fillS(X,B,'#5a5242'); inside(X,B,()=>{ fillS(X,[pt(-.5,1.8),pt(-2.9,1.8),pt(-2.9,6.2),pt(-.9,6.2),pt(-1.0,3.4)],'#3c3628'); fillS(X,[pt(1.4,2.15),pt(2.0,2.4),pt(2.25,2.9),pt(1.8,2.8)],'#7a7058');
        for(const [a,b] of [[[1.6,3.2],[1.2,4.2]],[[-1.4,3.4],[-1.0,4.6]]]) ink(X,[pt(...a),pt(...b)],.016*S,'rgba(20,16,10,.6)',[.25,.4]); });
      inkC(X,B,.024*S,'#1c180e');
      // turned-up collar
      for(const sd of [-1,1]){ const C=[pt(.5*sd,1.95),pt(1.05*sd,1.72),pt(1.25*sd,2.1),pt(.8*sd,2.42),pt(.32*sd,2.25)]; fillS(X,C,sd>0?'#6a6250':'#4a4334'); inkC(X,C,.02*S,'#1c180e'); }
      ink(X,[pt(0,2.4),pt(0,6)],.018*S,'#1c180e',[.05,.05]); } },o.head||{}));
    drawBeanie(X,v,S,o.hatLift||0);
    return v; }); }
// the old man's knitted beanie on a drawn head view v (hl 0..1 lifts it off in his hand)
function drawBeanie(X,v,S,hl){
    // knitted beanie over the crown, folded brim, ribbing (o.hatLift 0..1 lifts it off the head in his hand)
    const P0=(x,y,z)=>{ const r=v.P(V3(x,y,z)); return [r[0],r[1]]; }, hc=P0(0,-1.0,.3), ang=-.5*hl, P=(x,y,z)=>{ const q=P0(x,y,z), dx=q[0]-hc[0], dy=q[1]-hc[1]; return [hc[0]+dx*Math.cos(ang)-dy*Math.sin(ang)+hl*.9*S, hc[1]+dx*Math.sin(ang)+dy*Math.cos(ang)-hl*.55*S]; };
    // the arm raised to the cap: a sleeve from the side of the shoulder, out and up to a bent elbow, the forearm up to a cuff at the brim
    let HAND=null; if(hl>.05){ const sh=P0(2.15,2.0,0), hd=P(.95,-.62,.42), el=[lerp(sh[0],hd[0],.42)+.62*S,lerp(sh[1],hd[1],.42)+.18*S], ct='#5a5242', cs='#3c3628', ln='#1c180e';
      const UA=_capsule(sh,el,.42*S,.34*S,[0,-1]), wr=[hd[0]+.1*S,hd[1]+.78*S], FA=_capsule(el,wr,.34*S,.28*S,[0,-1]);
      X.lineWidth=.045*S; X.strokeStyle=ln; X.stroke(UA); X.stroke(FA); X.fillStyle=ct; X.fill(UA); X.fill(FA);
      X.save(); X.clip(UA); X.fillStyle=cs; X.beginPath(); X.moveTo(sh[0]+.5*S,sh[1]); X.lineTo(el[0]+.5*S,el[1]); X.lineTo(el[0]+.12*S,el[1]); X.lineTo(sh[0]+.12*S,sh[1]); X.fill(); X.restore();
      X.save(); X.clip(FA); X.fillStyle=cs; X.beginPath(); X.moveTo(el[0]+.45*S,el[1]); X.lineTo(wr[0]+.4*S,wr[1]); X.lineTo(wr[0]+.1*S,wr[1]); X.lineTo(el[0]+.12*S,el[1]); X.fill(); X.restore();
      ink(X,[[el[0]-.28*S,el[1]+.06*S],[el[0]-.05*S,el[1]-.08*S],[el[0]+.1*S,el[1]+.12*S]],.03*S,'rgba(20,16,10,.55)',[.2,.3]); ink(X,[[el[0]-.2*S,el[1]+.22*S],[el[0]+.05*S,el[1]+.14*S]],.025*S,'rgba(20,16,10,.45)',[.2,.3]);
      // the shoulder seam where the sleeve meets the coat
      ink(X,[[sh[0]-.3*S,sh[1]-.2*S],[sh[0]+.05*S,sh[1]-.35*S],[sh[0]+.35*S,sh[1]-.1*S]],.03*S,ln,[.1,.1]);
      // a knitted cuff at the wrist
      const u=[wr[0]-el[0],wr[1]-el[1]], l=Math.hypot(...u), d=[u[0]/l,u[1]/l], n=[-d[1],d[0]], c0=[wr[0]-d[0]*.16*S,wr[1]-d[1]*.16*S], cw=.3*S;
      const CF=[[c0[0]+n[0]*cw,c0[1]+n[1]*cw],[wr[0]+n[0]*cw*.92,wr[1]+n[1]*cw*.92],[wr[0]-n[0]*cw*.92,wr[1]-n[1]*cw*.92],[c0[0]-n[0]*cw,c0[1]-n[1]*cw]];
      fillS(X,CF,'#4a4334'); for(let k=1;k<4;k++){ const f=k/4; ink(X,[[lerp(CF[0][0],CF[1][0],f),lerp(CF[0][1],CF[1][1],f)],[lerp(CF[3][0],CF[2][0],f),lerp(CF[3][1],CF[2][1],f)]],.015*S,'rgba(10,8,4,.6)',[.1,.1]); } inkC(X,CF,.03*S,ln);
      HAND={wr,ang:Math.atan2(d[1],d[0])}; }
    const BE=[P(-1.02,-.5,.42),P(-.98,-1.0,.22),P(-.6,-1.38,.1),P(0,-1.48,.05),P(.6,-1.38,.1),P(.98,-1.0,.22),P(1.02,-.5,.42),P(.6,-.62,.84),P(0,-.66,.98),P(-.6,-.62,.84)];
    fillS(X,BE,'#2f6a78'); inside(X,BE,()=>{ fillS(X,[P(-1.2,-1.6,0),P(-.2,-1.6,0),P(-.3,-.4,.9),P(-1.2,-.4,.4)],'#1f4a56'); for(let k=-5;k<=5;k++) ink(X,[P(k*.16,-1.3+.02*Math.abs(k),.4),P(k*.18,-.78,.92)],.012*S,'rgba(10,30,36,.45)',[.1,.1]); });
    inkC(X,BE,.022*S,'#0e2228');
    const BR=[P(-1.04,-.48,.44),P(-.62,-.6,.86),P(0,-.64,1.0),P(.62,-.6,.86),P(1.04,-.48,.44),P(1.02,-.72,.4),P(.6,-.84,.84),P(0,-.88,.98),P(-.6,-.84,.84),P(-1.02,-.72,.4)];
    fillS(X,BR,'#3a7c8a'); inside(X,BR,()=>{ for(let k=-6;k<=6;k++) ink(X,[P(k*.15,-.86,.95),P(k*.16,-.62,.97)],.014*S,'rgba(10,30,36,.4)',[.1,.1]); }); inkC(X,BR,.022*S,'#0e2228');
    // the hand gripping the brim, fingers curled over it toward the crown
    if(HAND) handBack(X,HAND.wr[0],HAND.wr[1],S/19,HAND.ang-.25,{flip:false,curl:.6,col:PAL.skin,shade:PAL.skinS,line:PAL.line,px:.025*S,fw:2.5});
}
// a fisherman sitting in a boat (seen from the waist up behind the gunwale): a tunic with the sleeves pushed up, forearms down to the net
// on his lap, a headcloth held by a cord; beard and skin from his own look.
function fisherman(X,o){ const S=o.S, look=o.look; return withLook(look,()=>{ const v=drawHead(X,Object.assign({cx:o.cx,cy:o.cy,S,yaw:o.yaw??-.3,pitch:-.1,chinK:.98,eyeK:.9,eyeH:.9,iris:['#1a1008','#4a2a14','#9a6a3a'],beard:true,hair:'short',noBangs:true,hairCol:look.hairCol,kind:true,neckK:1.08,
    body:(v,P)=>{ const pt=(x,y,z=0)=>{ const p=P(x*.98,(y-2)*.98+1.5,z); return [p[0],p[1]]; }, C=look.tunic;
      // forearms reaching down to the net (behind the torso edge, drawn first)
      for(const sd of [-1,1]){ const A=[pt(1.9*sd,2.9),pt(2.5*sd,3.6),pt(2.0*sd,5.6),pt(1.2*sd,6.4),pt(.9*sd,5.9),pt(1.4*sd,4.4)]; fillS(X,A,PAL.skin); inside(X,A,()=>fillS(X,[pt(1.6*sd,3.0),pt(3*sd,3.0),pt(3*sd,6.6),pt(1.5*sd,6.6)],PAL.skinS)); inkC(X,A,.02*S,PAL.line); }
      const B=[pt(-2.55,6.6),pt(-2.6,3.4),pt(-2.35,2.6),pt(-1.7,2.12),pt(-.6,1.95),pt(.6,1.95),pt(1.7,2.12),pt(2.35,2.6),pt(2.6,3.4),pt(2.55,6.6)];
      fillS(X,B,C[0]); inside(X,B,()=>{ fillS(X,[pt(.4,1.8),pt(2.9,1.8),pt(2.9,6.8),pt(.9,6.8),pt(1.0,3.6)],C[1]); for(const [a,b,c] of [[[-1.6,2.6],[-1.2,3.8],[-1.3,5.2]],[[1.3,2.7],[.9,4.0],[1.0,5.6]],[[-.3,3.0],[-.2,4.4]]]) ink(X,c?[pt(...a),pt(...b),pt(...c)]:[pt(...a),pt(...b)],.016*S,'rgba(40,24,16,.45)',[.25,.4]);
        for(const sd of [-1,1]) fillS(X,[pt(1.9*sd,2.5),pt(2.65*sd,3.0),pt(2.6*sd,3.5),pt(1.95*sd,3.2)],C[1]); });   // pushed-up sleeve rolls
      inkC(X,B,.022*S,'#2a1810'); fillS(X,[pt(-.5,1.95),pt(0,2.6),pt(.5,1.95)],PAL.skin); ink(X,[pt(-.5,1.98),pt(0,2.6),pt(.5,1.98)],.018*S,'#2a1810',[.05,.05]); } },o.head||{}));
    // headcloth: over the crown and down the back to the shoulders, a cord around the head
    const P=(x,y,z)=>{ const r=v.P(V3(x,y,z)); return [r[0],r[1]]; }, C=look.cloth;
    const HC2=[P(-1.06,-.42,.4),P(-1.02,-.95,.25),P(-.6,-1.36,.1),P(0,-1.46,.05),P(.6,-1.36,.1),P(1.02,-.95,.25),P(1.06,-.42,.4),P(1.2,.4,.0),P(1.3,1.3,-.2),P(.6,1.5,-.6),P(-.6,1.5,-.6),P(-1.3,1.3,-.2),P(-1.2,.4,.0)];
    X.save(); X.globalCompositeOperation='destination-over'; fillS(X,[P(-1.25,-.2,-.2),P(-1.5,1.9,-.4),P(0,2.1,-.8),P(1.5,1.9,-.4),P(1.25,-.2,-.2),P(0,-1.0,-.9)],C[1]); X.restore();   // the drape behind the neck
    // the cloth over the crown, falling past the ears to the shoulders on both sides; the face shows in the opening
    for(const sd of [-1,1]){ const SP=[P(1.0*sd,-.75,.45),P(1.2*sd,-.1,.25),P(1.38*sd,.8,.0),P(1.62*sd,1.8,-.2),P(1.25*sd,1.92,.0),P(.98*sd,1.85,.1),P(.9*sd,.9,.38),P(.82*sd,.15,.6),P(.8*sd,-.45,.66)];
      fillS(X,SP,sd*(o.yaw??-.3)>0?C[1]:C[0]); inside(X,SP,()=>{ ink(X,[P(1.08*sd,-.2,.4),P(1.18*sd,.8,.2),P(1.25*sd,1.7,0)],.014*S,'rgba(40,24,16,.35)',[.2,.3]); }); inkC(X,SP,.02*S,'#2a1810'); }
    const FR=[P(-1.06,-.42,.4),P(-1.0,-.98,.26),P(-.6,-1.38,.1),P(0,-1.48,.05),P(.6,-1.38,.1),P(1.0,-.98,.26),P(1.06,-.42,.4),P(.92,-.3,.6),P(.6,-.6,.84),P(0,-.66,.98),P(-.6,-.6,.84),P(-.92,-.3,.6)];
    fillS(X,FR,C[0]); inside(X,FR,()=>{ fillS(X,[P(.1,-1.6,.3),P(1.3,-1.2,.2),P(1.3,.8,0),P(.4,.2,.6)],C[1]); for(const x of [-.5,0,.5]) ink(X,[P(x*.9,-1.3,.3),P(x*1.1,-.7,.9)],.012*S,'rgba(40,24,16,.35)',[.2,.3]); }); inkC(X,FR,.02*S,'#2a1810');
    const CORD=[P(-1.06,-.5,.42),P(-.6,-.72,.86),P(0,-.76,.99),P(.6,-.72,.86),P(1.06,-.5,.42)]; ink(X,CORD,.06*S,'#2a1810',[.02,.02]); ink(X,CORD,.04*S,C[2],[.02,.02]);
    return v; }); }
const LOOK_FISH1={ pal:{skin:'#c88a62',skinS:'#9a6248',skinS2:'#7a4a38',line:'#3a1e14',hair:'#1c120c',hairS:'#0e0806',hairL:'#4a3020',hairLine:'#0a0604'}, hairCol:{base:'#1c120c',shadow:'#0e0806',light:'#4a3020'}, tunic:['#b88a5a','#8a6040'], cloth:['#e8dcc4','#b8a888','#6a4a2a'] };
const LOOK_FISH2={ pal:{skin:'#d49a72',skinS:'#a86e54',skinS2:'#8a5440',line:'#3a1e14',hair:'#6a3a1c',hairS:'#3a1e0e',hairL:'#9a6a3a',hairLine:'#1c0e06'}, hairCol:{base:'#6a3a1c',shadow:'#3a1e0e',light:'#9a6a3a'}, tunic:['#6a7a5a','#4a5a40'], cloth:['#c8a070','#9a7448','#3a2a1a'] };
