// ===== townspeople for cut-ins: drawn on the same head rig with their own palettes, hair and clothes =====
// swap the shared palettes (skin, beard, long-hair colours) for one character, then restore them
function withLook(look,fn){ const sP=Object.assign({},PAL), sH=Object.assign({},HC); Object.assign(PAL,look.pal||{}); Object.assign(HC,look.hc||{}); try{ return fn(); } finally{ Object.assign(PAL,sP); Object.assign(HC,sH); } }
const LOOK_WOMAN={ pal:{skin:'#f0c4a4',skinS:'#c99382',skinS2:'#a8705f',skinL:'#fde0c8',line:'#4a2418',hair:'#4a2416',hairS:'#2c130b',hairLine:'#1c0a06'}, hc:{base:'#4a2416',shadow:'#2c130b',deep:'#1c0b06',light:'#8a4a2c',shine:'#b0704a',line:'#1c0a06'} };
const LOOK_OLD={ pal:{skin:'#d8a07c',skinS:'#ad7660',skinS2:'#8e5a48',line:'#3a1e14',hair:'#c8c4cc',hairS:'#8e8a98',hairL:'#eeeaf2',hairLine:'#4a4656'} };
// a woman leaning at an open window, one hand on the sill, a cardigan over a blouse
function windowWoman(X,o){ const S=o.S; return withLook(LOOK_WOMAN,()=>drawHead(X,Object.assign({cx:o.cx,cy:o.cy,S,yaw:.35,pitch:-.12,chinK:.86,eyeK:1.1,eyeH:1.05,iris:['#1c0e08','#5a3418','#c48a52'],fem:true,kind:true,lookX:.7,lookY:.5,neckK:.78,
  body:(v,P)=>{ const pt=(x,y,z=0)=>{ const p=P(x*.8,(y-2)*.8+1.56,z); return [p[0],p[1]]; };
    const B=[pt(-2.5,6),pt(-2.45,3.4),pt(-2.2,2.6),pt(-1.6,2.12),pt(-.55,1.92),pt(.55,1.92),pt(1.6,2.12),pt(2.2,2.6),pt(2.45,3.4),pt(2.5,6)];
    fillS(X,B,'#b8566a'); inside(X,B,()=>{ fillS(X,[pt(.5,1.8),pt(2.8,1.8),pt(2.8,6.2),pt(.9,6.2),pt(1.0,3.4)],'#8a3a52'); fillS(X,[pt(-2,2.3),pt(-1.4,2.1),pt(-1.1,2.6),pt(-1.7,2.8)],'#d47a8a');
      fillS(X,[pt(-.62,1.9),pt(0,3.6),pt(.62,1.9)],'#f4ece2'); fillS(X,[pt(.05,1.95),pt(.62,1.9),pt(.1,3.4)],'#d6cad8'); fillS(X,[pt(-.4,1.9),pt(0,2.6),pt(.4,1.9)],PAL.skin); });
    inkC(X,B,.022*S,'#3a1424'); ink(X,[pt(-.62,1.95),pt(-.1,3.6),pt(-.05,6)],.02*S,'#3a1424',[.05,.05]); ink(X,[pt(.62,1.95),pt(.1,3.6),pt(.05,6)],.02*S,'#3a1424',[.05,.05]);
    for(const y of [3.9,4.7,5.5]){ const b=pt(-.25,y); X.fillStyle='#f0e2c8'; X.beginPath(); X.arc(b[0],b[1],.06*S,0,7); X.fill(); } }},o.head||{}))); }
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
    // knitted beanie over the crown, folded brim, ribbing
    const P=(x,y,z)=>{ const r=v.P(V3(x,y,z)); return [r[0],r[1]]; };
    const BE=[P(-1.02,-.5,.42),P(-.98,-1.0,.22),P(-.6,-1.38,.1),P(0,-1.48,.05),P(.6,-1.38,.1),P(.98,-1.0,.22),P(1.02,-.5,.42),P(.6,-.62,.84),P(0,-.66,.98),P(-.6,-.62,.84)];
    fillS(X,BE,'#2f6a78'); inside(X,BE,()=>{ fillS(X,[P(-1.2,-1.6,0),P(-.2,-1.6,0),P(-.3,-.4,.9),P(-1.2,-.4,.4)],'#1f4a56'); for(let k=-5;k<=5;k++) ink(X,[P(k*.16,-1.3+.02*Math.abs(k),.4),P(k*.18,-.78,.92)],.012*S,'rgba(10,30,36,.45)',[.1,.1]); });
    inkC(X,BE,.022*S,'#0e2228');
    const BR=[P(-1.04,-.48,.44),P(-.62,-.6,.86),P(0,-.64,1.0),P(.62,-.6,.86),P(1.04,-.48,.44),P(1.02,-.72,.4),P(.6,-.84,.84),P(0,-.88,.98),P(-.6,-.84,.84),P(-1.02,-.72,.4)];
    fillS(X,BR,'#3a7c8a'); inside(X,BR,()=>{ for(let k=-6;k<=6;k++) ink(X,[P(k*.15,-.86,.95),P(k*.16,-.62,.97)],.014*S,'rgba(10,30,36,.4)',[.1,.1]); }); inkC(X,BR,.022*S,'#0e2228');
    return v; }); }
