// main.js - 6 second anime test: the star appears, the boy and his lamb see it, and run.
const LEN=6, CARDLEN=2, N=(LEN+CARDLEN)*FPS, T2=2.2, T3=3.2, T4=4.2;
const OF=mk(W,H), OG=mk(W,H);
const clr=c=>{ c.x.setTransform(SS,0,0,SS,0,0); c.x.globalCompositeOperation='source-over'; c.x.globalAlpha=1; c.x.clearRect(0,0,W,H); return c.x; };
const key=(t,ks,e=sm)=>{ if(t<=ks[0][0]) return ks[0][1]; for(let i=1;i<ks.length;i++) if(t<ks[i][0]) return lerp(ks[i-1][1],ks[i][1],e(P01(t,ks[i-1][0],ks[i][0]))); return ks[ks.length-1][1]; };
// ---- sky things
function star4(X,x,y,r,rot,c,thin=.09){ X.fillStyle=c; X.beginPath(); for(let i=0;i<8;i++){ const a=rot+i/8*TAU-Math.PI/2, q=i%2?r*thin*1.5:r; X.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q); } X.closePath(); X.fill(); }
function bigStar(X,x,y,s,t){ const f=1+.05*Math.sin(t*23)+.03*Math.sin(t*37); X.save(); X.globalCompositeOperation='lighter'; glow(X,x,y,520*s*f,'#ff9a3c',.55); glow(X,x,y,260*s*f,'#ffd98a',.9); X.globalCompositeOperation='source-over'; X.translate(x,y); for(let i=0;i<14;i++){ const a=i/14*TAU+t*.25, L=(270+90*(i%2)+30*Math.sin(t*9+i))*s; X.fillStyle=rg(X,0,0,0,L,[[0,css('#ffe7a8',.30)],[.6,css('#ffe7a8',.14)],[1,css('#ffe7a8',0)]]); X.beginPath(); X.moveTo(0,0); X.lineTo(Math.cos(a-.05)*L,Math.sin(a-.05)*L); X.lineTo(Math.cos(a+.05)*L,Math.sin(a+.05)*L); X.fill(); }
  X.fillStyle='#ffe9b0'; for(const [L,w] of [[215,20],[-330,22]]){ X.beginPath(); X.moveTo(-w*s,0); X.lineTo(0,L*s*f); X.lineTo(w*s,0); X.fill(); } star4(X,0,0,215*s*f,0,'#ffe9b0',.12); star4(X,0,0,105*s*f,TAU/8,'#fff6d8',.18); star4(X,0,0,165*s*f,0,'#fffdf4',.10); X.beginPath(); X.arc(0,0,34*s,0,TAU); X.fill(); X.restore(); }
// flat two-tone cartoon cloud with a flat base
function cloud(X,x,y,s,sd,c,cs,cl){ const p=[]; const n=7; for(let i=0;i<n;i++){ const u=i/(n-1)*2-1; p.push([u*150,-(1-u*u)*62*(.7+.6*rnd(sd+i)),34+34*(1-u*u)*(.6+.7*rnd(sd+i*3.3))]); } X.save(); X.translate(x,y); X.scale(s,s); X.beginPath(); X.rect(-260,-260,520,282); X.clip(); const go=(dx,dy,k,col)=>{ X.fillStyle=col; X.beginPath(); for(const [a,b,r] of p){ X.moveTo(a+dx+r*k,b+dy); X.arc(a+dx,b+dy,r*k,0,TAU); } X.fill(); }; go(0,0,1,css(cs)); go(9,-9,.86,css(c)); if(cl) go(19,-19,.58,css(cl)); X.restore(); }
const LS=Array.from({length:90},(_,i)=>[rnd(i+.1)*W*1.2-70,rnd(i+.4)*620,.8+2*Math.pow(rnd(i+.7),3),rnd(i)*TAU]);
function sky(X,t,k,o={}){ // k: 0 night .. 1 lit by the star at (o.x,o.y)
  X.fillStyle=lg(X,0,0,0,H,[[0,css(mix('#0d1a66','#1b1a6b',k))],[.45,css(mix('#2546b0','#6b3a9e',k))],[.78,css(mix('#4f78d0','#ff8f6b',k))],[1,css(mix('#6f95dc','#ffd27a',k))]]); X.fillRect(-80,-80,W+160,H+160);
  if(k>0){ X.fillStyle=rg(X,o.x,o.y,0,760,[[0,css('#ffe9a6',.95*k)],[.22,css('#ffb25e',.75*k)],[.55,css('#f0638a',.34*k)],[1,css('#6b3a9e',0)]]); X.fillRect(-80,-80,W+160,H+160); }
  for(const [x,y,r,a] of LS){ const v=.55+.45*Math.sin(t*3+a); X.fillStyle=css('#eaf0ff',v*(1-.45*k)); if(r>1.7) star4(X,x,y,r*4,0,css('#eaf0ff',v*(1-.4*k)),.14); else { X.beginPath(); X.arc(x,y,r,0,TAU); X.fill(); } } }
// ---- manga lines towards a point
function speed(X,cx,cy,r,seed,col,n=70,rx=1){ X.fillStyle=col; for(let i=0;i<n;i++){ const a=(i+rnd(seed+i)*.9)/n*TAU, w=.006+.022*rnd(seed*3+i), q=r*(.85+.6*rnd(seed*7+i)); X.beginPath(); X.moveTo(cx+Math.cos(a)*q*rx,cy+Math.sin(a)*q); X.lineTo(cx+Math.cos(a-w)*1300,cy+Math.sin(a-w)*1300); X.lineTo(cx+Math.cos(a+w)*1300,cy+Math.sin(a+w)*1300); X.fill(); } }
function tone(X,x0,y0,x1,y1,g,col,fn){ X.fillStyle=col; X.beginPath(); let r=0; for(let y=y0;y<y1;y+=g*.5,r++) for(let x=x0+(r%2)*g/2;x<x1;x+=g){ const q=g*.5*clamp(fn(x,y)); if(q>.35){ X.moveTo(x+q,y); X.arc(x,y,q,0,TAU); } } X.fill(); }
const POSE=(a,b,k)=>{ const o={}; for(const q in a) o[q]=lerp(a[q],b[q]??a[q],k); return o; };
const SAD={pitch:-1,open:.55,gx:3,gy:12,brow:0,mouth:0,smile:0,grin:0,det:0,wind:.12,is:1,pu:1,star:0,tear:0,drop:0,lopen:0,lear:.08,ltilt:-.12};
const AWE={pitch:.7,open:1.04,gx:9,gy:-5,brow:1,mouth:.6,smile:.1,grin:0,det:0,wind:.9,is:1.04,pu:.82,star:1,tear:0,drop:0,lopen:1,lear:.95,ltilt:.08};
const GRIN={pitch:.35,open:.88,gx:9,gy:-3,brow:.7,mouth:0,smile:1,grin:1,det:.9,wind:1.15,is:1.02,pu:.9,star:1,tear:0,drop:0,lopen:1,lear:.95,ltilt:.05};
// ---- shot 1: dark hill, then the light sweeps in from the right
function hillsBack(X,k,dx){ const a=mix('#2c3f94','#8a4a8c',k), b=mix('#1d2a70','#5c2f70',k); poly(X,spline([[-120,700],[60,640],[230,690],[420,628],[610,672],[840,620]].map(q=>[q[0]+dx*.4,q[1]])).concat([[840,1100],[-120,1100]]),css(a)); poly(X,spline([[-120,780],[120,742],[340,790],[560,736],[840,770]].map(q=>[q[0]+dx*.8,q[1]])).concat([[840,1100],[-120,1100]]),css(b)); }
function s1(X,t,tq){ const lk=sm(P01(t,1.05,1.42)), rim=sm(P01(t,.62,1.05)), z=lerp(1,1.07,t/2.2);
  X.save(); X.translate(W/2,H/2); X.scale(z,z); X.translate(-W/2,-H/2);
  sky(X,t,lk*.95+.10*rim,{x:760,y:180}); for(const [x,y,s,d] of [[130,330,1.0,3],[560,250,.8,9],[420,520,1.25,14],[690,470,.9,21]]) cloud(X,x-t*7,y,s,d,mix('#5f86d8','#ffb48a',lk),mix('#3c5cb8','#c85f94',lk),lk>.3?mix('#5f86d8','#ffe7b0',lk):null);
  hillsBack(X,lk,-t*10);
  const k=eback(P01(tq,1.22,1.52),1.2), p=POSE(SAD,AWE,k); p.wind=key(tq,[[0,.12],[.9,.15],[1.25,1.1],[1.7,.8],[2.2,.95]]); p.open=key(tq,[[0,.55],[.35,.55],[.42,.04],[.5,.04],[.58,.55],[1.1,.5],[1.18,.02],[1.26,.02],[1.44,1.14],[1.6,1.02]]); p.star=P01(tq,1.35,1.55); p.lopen=key(tq,[[.8,0],[.92,1.25],[1.05,1]]); p.lear=key(tq,[[0,.08],[.76,.08],[.86,1.25],[1,.95]]); p.ltilt=key(tq,[[0,-.12],[.78,-.12],[.94,.1]]);
  const rot=lerp(.05,-.045,k), put=(Y,P)=>{ Y.save(); Y.translate(366,412+key(tq,[[0,6],[1.22,10],[1.36,-10],[1.52,0]])); Y.scale(1.22,1.22); Y.rotate(rot); boy(Y,P,tq+1,p); Y.restore(); };
  put(X,PN); const A=clr(OF);
  if(rim>0&&lk<1){ put(A,PD); A.globalCompositeOperation='source-in'; A.fillStyle='#ffc46b'; A.fillRect(0,0,W,H); const B=clr(OG); put(B,PD); A.globalCompositeOperation='destination-out'; A.setTransform(1,0,0,1,0,0); A.drawImage(OG,-9*SS*rim,4*SS*rim); A.setTransform(SS,0,0,SS,0,0); X.globalAlpha=rim*(1-lk); X.drawImage(OF,0,0,W,H); X.globalAlpha=1; }
  if(lk>0){ const Y=clr(OF); put(Y,PD); Y.globalCompositeOperation='destination-in'; const x=lerp(900,-260,lk); Y.fillStyle=lg(Y,x,0,x+110,40,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,1)']]); Y.fillRect(0,0,W,H); X.drawImage(OF,0,0,W,H); }
  // three little "noticed it" strokes by the lamb's ear
  const n=P01(tq,.82,.92)*(1-P01(tq,1.25,1.35)); if(n>0) for(const [a,l] of [[-1.15,40],[-.72,52],[-.3,40]]){ const cx=520,cy=768; S(X,[[cx+Math.cos(a)*26,cy+Math.sin(a)*26],[cx+Math.cos(a)*(26+l*.5),cy+Math.sin(a)*(26+l*.5)],[cx+Math.cos(a)*(26+l*n),cy+Math.sin(a)*(26+l*n)]],8,'#ffffff'); }
  X.restore(); if(lk>0&&lk<1){ X.fillStyle=css('#ffe2a0',.35*Math.sin(lk*Math.PI)); X.fillRect(0,0,W,H); } }
// ---- shot 2: comic panels, his eyes and the lamb's
function panel(X,p,fn){ X.save(); X.beginPath(); p.forEach((q,i)=>i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1])); X.closePath(); X.clip(); fn(); X.restore(); poly(X,p,null,'#0b0814',11); }
function s2(X,t,tq){ const u=t-T2, a=eo5(P01(u,0,.16)), b=eo5(P01(u,.24,.40)), sd=Math.floor(t*15), sh=(1-P01(u,0,.2))*10+(u>.24?(1-P01(u,.24,.44))*10:0); X.fillStyle='#fffdf6'; X.fillRect(0,0,W,H); X.save(); X.translate(n1(t*40,1)*sh,n1(t*40,2)*sh);
  const o={...AWE,wind:.8,open:key(u,[[0,.9],[.12,1.14],[.3,1.04]]),is:key(u,[[0,1.12],[.5,1.0]]),star:1}, dx=(1-a)*-760; panel(X,[[22+dx,24],[698+dx,24],[698+dx,470],[22+dx,560]],()=>{ X.fillStyle='#ff9a4d'; X.fillRect(0,0,W,H); X.save(); X.translate(290+dx-u*14,232); const s=2.75+u*.12; X.scale(s,s); X.rotate(-.04); boy(X,PD,tq+1,{...o,body:0}); X.restore(); });
  if(b>0){ const ex=(1-b)*760; panel(X,[[22+ex,596],[698+ex,506],[698+ex,936],[22+ex,936]],()=>{ X.fillStyle='#4a2f9a'; X.fillRect(0,0,W,H); tone(X,0,480,W,H,15,'#7a4fd0',(x,y)=>(y-560)/420); speed(X,360+ex,740,330,sd,'#ffd45e',60,1.25); X.save(); X.translate(352+ex,772+n1(t*30)*3); X.scale(2.9,2.9); lamb(X,PD,0,0,1,tq,{open:key(u,[[.24,.6],[.36,1.28],[.5,1.1]]),ear:key(u,[[.24,.2],[.36,1.3],[.52,1]]),tilt:.05}); X.restore(); }); }
  X.restore(); }
// ---- shot 3: impact, then the grin
function s3(X,t,tq){ const u=t-T3, f=Math.round(u*FPS), sd=Math.floor(t*15), sh=14*(1-P01(u,0,.35)); const put=(P,o,s)=>{ X.save(); X.translate(362+n1(t*37,1)*sh,430+n1(t*37,2)*sh); X.scale(s,s); X.rotate(-.05); boy(X,P,tq+1,o); X.restore(); };
  if(f<3){ X.fillStyle='#ffffff'; X.fillRect(0,0,W,H); speed(X,380,380,350,sd+f,'#08060e',110); tone(X,0,600,W,H,14,'#08060e',(x,y)=>(y-640)/620); put(PB,{...GRIN,wind:1.4},1.42); return; }
  const z=lerp(1.36,1.25,eo(P01(u,.1,.5))); X.fillStyle=rg(X,380,400,60,760,[[0,'#fff3b8'],[.35,'#ffc93f'],[.7,'#ff7a35'],[1,'#e0304a']]); X.fillRect(0,0,W,H); tone(X,0,560,W,H,17,'#ffffff55',(x,y)=>(y-600)/520); speed(X,380,400,330,sd,'#fffbe8',64); speed(X,380,400,460,sd+50,'#d8263f',34);
  const nod=key(tq-T3,[[.1,0],[.3,0],[.42,1],[.6,0]]); put(PD,{...GRIN,pitch:.35-.5*nod,wind:1.2},z); }
// ---- shot 4: running to the star
const TOWN=Array.from({length:15},(_,i)=>[i*27-190+8*rnd(i),16+30*rnd(i+.3)*(1-Math.abs(i-7)/11),24+9*rnd(i+.6),rnd(i+.9)>.68]);
function ground(X,t,v){ const y=808; X.fillStyle=lg(X,0,y,0,H,[[0,'#ffb85c'],[.10,'#7fae4a'],[.5,'#3f7f4c'],[1,'#1f4a4a']]); X.beginPath(); X.moveTo(-60,H+60); X.lineTo(-60,y); for(let x=-60;x<=W+60;x+=12) X.lineTo(x,y+7*n1((x+v*t)/90,5)); X.lineTo(W+60,H+60); X.fill();
  for(let i=0;i<70;i++){ const d=rnd(i+.2), sp2=v*(1+d*.9), yy=y+6+d*150, L=40+170*rnd(i+.5), x=W+260-((rnd(i)*1240+sp2*t)%1240); X.fillStyle=css(i%3?'#a9d65a':'#2f6a4c',.75); X.beginPath(); X.ellipse(x,yy,L*.5,1.4+3*d,0,0,TAU); X.fill(); }
  for(let i=0;i<26;i++){ const x=W+160-((rnd(i+40)*980+v*1.0*t)%980), h=16+20*rnd(i+41); for(const a of [-.5,-.15,.2]) poly(X,[[x-4,y+14],[x+a*h-h*.55,y+10-h],[x+4,y+14]],i%2?'#8fc251':'#4f9150'); } }
function s4(X,t,tq){ const u=t-T4, z=lerp(1.10,1,eo(P01(u,0,.6))), sx=n1(t*9,3)*5, sy=n1(t*11,4)*5, bx=548, by=214; X.save(); X.translate(W/2+sx,H/2+sy); X.scale(z,z); X.translate(-W/2,-H/2);
  sky(X,t,1,{x:bx,y:by}); bigStar(X,bx,by,1+.10*u,t); for(const [x,y,s,d,v] of [[70,250,.95,3,26],[690,520,.95,14,40],[150,590,1.35,21,56],[470,640,.8,30,56]]) cloud(X,x-u*v,y,s,d,'#ffc79a','#d9659a','#fff0c4');
  // town on the far hill, then nearer hills
  const tx=560-u*16; for(const [x,h,w,dome] of TOWN){ const y=672+Math.pow(x/210,2)*22; X.fillStyle='#6b2f74'; X.fillRect(tx+x-w/2-.5,y-h,w+1,h+90); if(dome){ X.beginPath(); X.arc(tx+x,y-h,w*.38,Math.PI,0); X.fill(); } X.fillStyle='#ffdf7a'; X.fillRect(tx+x-4,y-h+10,7,9); }
  X.fillStyle='#8c3f86'; X.beginPath(); X.ellipse(tx,770,460,92,0,0,TAU); X.fill(); 
  poly(X,spline([[-160,760],[20,716],[220,752],[430,708],[640,748],[900,716],[1120,752]].map(q=>[q[0]-u*70,q[1]])).concat([[1120,1100],[-160,1100]]),'#5b2a6e');
  ground(X,u+3,1150);
  const ph=tq*TAU*2.35, bob=Math.abs(Math.cos(ph)), lp=(tq*2.0%1)*TAU, xi=lerp(-90,0,eo(P01(u,0,.55)));
  const shd=(x,y,w,a)=>{ X.fillStyle=css('#1c3a44',a); X.beginPath(); X.ellipse(x,y,w,11,0,0,TAU); X.fill(); }; shd(268+xi,886,118-26*bob,.5); shd(592+xi*1.4,880,70-26*Math.max(0,Math.sin(lp)),.5);
  const sd=Math.floor(t*15); X.fillStyle='rgba(255,250,228,.75)'; for(let i=0;i<13;i++){ const y=rnd(sd*13+i)*H, x=rnd(sd*7+i*3)*W*1.2-120, L=130+260*rnd(sd+i), w=1.2+2.4*rnd(sd*5+i); X.beginPath(); X.moveTo(x,y); X.lineTo(x+L*.4,y-w); X.lineTo(x+L,y); X.lineTo(x+L*.4,y+w); X.fill(); }
  X.save(); X.translate(250+xi,692); X.rotate(.11); X.scale(.49,.49); runner(X,PD,tq+1,ph,{...GRIN,grin:1,wind:1.3,pitch:.5}); X.restore();
  X.save(); X.translate(592+xi*1.4,830); X.scale(.55,.55); lambRun(X,PD,tq,lp); X.restore();
  // dust kicks and wind lines
  for(let i=0;i<5;i++){ const q=u*2.35*2+i*.4, n=Math.floor(q/2), c=(q/2)%1, k=Math.sin(Math.PI*Math.min(1,c*.9+.1)); if(u*2.35*2+i*.4<.4) continue; cloud(X,212-c*300-26*rnd(n+i),900-14*rnd(n*3+i)-c*16,.05+.15*k*(.6+.6*rnd(n*5+i)),n*7+i,'#fff3cf','#e0b97c',null); }
  for(let i=0;i<14;i++){ const q=u*3.1+rnd(i), n=Math.floor(q), c=q%1, x=214-c*(150+190*rnd(n+i*3)), y=888-Math.sin(c*Math.PI)*(24+70*rnd(n*3+i)); X.save(); X.translate(x,y); X.rotate(c*9+i); X.fillStyle=i%2?'#b7e066':'#5fa34a'; X.beginPath(); X.ellipse(0,0,7,2.4,0,0,TAU); X.fill(); X.restore(); }
  X.restore(); if(u<.10){ X.fillStyle=css('#fff8df',1-u/.10); X.fillRect(0,0,W,H); } }
// ---- end card, same as every video
const CARD={ made:{w:700,s:37.5,y:436.8,cx:358.8,ref:'Created with Gemini 4 Neon',rw:505.5,col:'#ffffff'}, eff:{w:600,s:30.5,y:483.8,cx:359,ref:'Effort: Extra',rw:183.5,col:'#fde497'}, dir:{w:900,s:43.3,y:564.6,cx:360.8,ref:'Directed by DerekPK',rw:449.5,col:'#ffffff'} };
function cardLine(X,o,s,a){ X.font=`${o.w} ${o.s}px NS`; X.letterSpacing='0px'; const ink=z=>{ const m=X.measureText(z); return m.actualBoundingBoxRight+m.actualBoundingBoxLeft; }; X.letterSpacing=(o.rw-ink(o.ref))/(o.ref.length-1)+'px'; const m=X.measureText(s), w=m.actualBoundingBoxRight+m.actualBoundingBoxLeft; X.globalAlpha=a; X.fillStyle=o.col; X.textAlign='left'; X.textBaseline='alphabetic'; X.fillText(s,o.cx-w/2+m.actualBoundingBoxLeft,o.y); X.globalAlpha=1; X.letterSpacing='0px'; }
function endcard(X,t){ const a=sm(clamp((t-LEN)/.35)); X.fillStyle='#000'; X.fillRect(0,0,W,H); cardLine(X,CARD.made,'Created with Claude Opus 5.6',a); cardLine(X,CARD.eff,'Effort: Extra',a); X.globalAlpha=a; X.strokeStyle='#8f7f52'; X.lineWidth=1.3; X.beginPath(); X.moveTo(269,511.6); X.lineTo(351,511.6); X.moveTo(369,511.6); X.lineTo(451,511.6); X.stroke(); X.fillStyle='#c9c6b4'; X.beginPath(); X.moveTo(360,507.4); X.lineTo(364.4,511.6); X.lineTo(360,515.8); X.lineTo(355.6,511.6); X.fill(); X.globalAlpha=1; cardLine(X,CARD.dir,'Directed by DerekPK',a); }
function render(X,cv,i){ const t=i/FPS, tq=Math.floor(i/2)*2/FPS; X.setTransform(SS,0,0,SS,0,0); X.globalCompositeOperation='source-over'; X.globalAlpha=1; X.fillStyle='#000'; X.fillRect(0,0,W,H); if(t>=LEN-1e-6) return endcard(X,t); if(t<T2-1e-6) s1(X,t,tq); else if(t<T3-1e-6) s2(X,t,tq); else if(t<T4-1e-6) s3(X,t,tq); else s4(X,t,tq); if(!(t>=T3-1e-6&&t<T3+.099)) finish(X,cv,i,{bloom:t<T2?.30:.20,vig:.22,grain:.02}); const fo=P01(t,LEN-.22,LEN-.02); if(fo>0){ X.fillStyle=`rgba(0,0,0,${fo})`; X.fillRect(0,0,W,H); } }
