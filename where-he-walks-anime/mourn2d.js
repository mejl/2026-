// the woman from the corner (shot 23): her look and her coat-and-scarf bust
const LOOK_MOURN={ pal:{skin:'#f2c8aa',skinS:'#cf9c86',skinS2:'#ab7a66',skinL:'#ffe0cc',line:'#4a2418',hair:'#1e1a26',hairS:'#100e16',hairLine:'#08060c'},
  hc:{base:'#231e2e',shadow:'#120f1a',deep:'#08060c',light:'#4e4870',shine:'#6e6890',line:'#08060c'} };
// her coat and scarf, in head units on a body view turned a little less than the head
function mournBody(YC,P,S,BY=6.5){ const pt=(x,y,z=0)=>{ const p=P(x*.64,(y-2)*.66+1.62,z); return [p[0],p[1]]; };
  const B=[pt(-2.7-(BY-6.5)*.03,BY),pt(-2.65,3.4),pt(-2.35,2.55),pt(-1.6,2.1),pt(-.6,1.92),pt(.6,1.92),pt(1.7,2.1),pt(2.4,2.55),pt(2.7,3.4),pt(2.75+(BY-6.5)*.03,BY)];
  fillS(YC,B,'#3c4262'); inside(YC,B,()=>{ fillS(YC,[pt(-.6,1.8),pt(-3,1.8),pt(-3,BY+.3),pt(-1.2,BY+.3),pt(-1.1,3.6)],'#2a2e48'); fillS(YC,[pt(1.5,2.1),pt(2.2,2.4),pt(2.5,3.0),pt(1.9,2.9)],'#5a6290');
    ink(YC,[pt(.2,3.6),pt(.3,BY)],.022*S,'#141628',[.05,.05]); for(const [a,b] of [[[1.4,3.4],[1.0,4.6]],[[-1.6,3.6],[-1.2,4.8]],[[2.1,3.2],[2.3,4.4]]]) ink(YC,[pt(...a),pt(...b)],.016*S,'rgba(14,16,30,.55)',[.25,.4]);
    // lapels
    for(const sd of [-1,1]){ const Lp=[pt(.75*sd,2.2),pt(1.35*sd,2.35),pt(.95*sd,3.4),pt(.3*sd,3.7)]; fillS(YC,Lp,sd>0?'#4a5278':'#30354f'); inkC(YC,Lp,.016*S,'#141628'); } });
  inkC(YC,B,.024*S,'#141628');
  // the knitted scarf: wrapped round the neck, one end hanging down the front
  const SC=[pt(-1.05,1.75),pt(-.4,1.6),pt(.45,1.62),pt(1.1,1.8),pt(1.25,2.35),pt(.5,2.55),pt(-.4,2.55),pt(-1.15,2.3)];
  fillS(YC,SC,'#d89a2c'); inside(YC,SC,()=>{ fillS(YC,[pt(.3,1.5),pt(1.4,1.5),pt(1.4,2.7),pt(.4,2.7)],'#b07a1c'); for(let k=-4;k<=4;k++) ink(YC,[pt(k*.26,1.7),pt(k*.27,2.5)],.012*S,'rgba(120,70,10,.45)',[.1,.1]); }); inkC(YC,SC,.02*S,'#3a2408');
  const EN=[pt(-.55,2.3),pt(.1,2.35),pt(.2,4.6),pt(-.45,4.7)]; fillS(YC,EN,'#d89a2c'); inside(YC,EN,()=>{ fillS(YC,[pt(-.05,2.2),pt(.4,2.2),pt(.4,4.8),pt(0,4.8)],'#b07a1c'); for(let y=2.6;y<4.6;y+=.28) ink(YC,[pt(-.52,y),pt(.15,y+.04)],.011*S,'rgba(120,70,10,.45)',[.1,.1]); }); inkC(YC,EN,.02*S,'#3a2408');
  for(let k=0;k<5;k++) ink(YC,[pt(-.5+k*.15,4.66),pt(-.52+k*.15,4.95)],.02*S,'#b07a1c',[.05,.3]); }
