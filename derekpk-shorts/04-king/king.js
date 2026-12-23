// king.js - Nebuchadnezzar's head and shoulders drawn by hand: three-quarter view (facing left, his left side near, scar brow near) and profile.
// Head units: skull top y=100, eyes y=578, nose tip about y=720, mouth y=815, chin y=940. Everything lives in KG; public: kingTQ(o), kingSide(o).
const KG=(()=>{
const PAL={
 gold:{skin:'#cd8f5c',hi:'#eab883',red:'#a9562f',S:'#61342b',Sred:'#8a3f28',D:'#33181d',refl:'#8a4d38',hair:'#1d1a1f',hairS:'#100e13',hairL:'#3a2c2a',hairH:'#7a553c',white:'#c9ae8c',whiteS:'#694a42',iris:'#7f938a',irisL:'#a9b9a6',irisD:'#2a3432',lip:'#a5604a',
   au:'#b0762e',auL:'#e3b254',auH:'#fff0b8',auS:'#66391c',auD:'#2f1713',robe:'#25407c',robeL:'#3a5a9c',robeS:'#152347',robeD:'#0d1430',st:'#2456a8',stL:'#7fb0ee',stD:'#10244e',ink:'#130a0c',rim:'#ffe2a4'},
 storm:{skin:'#b3a59a',hi:'#cfc4b8',red:'#94776f',S:'#5d555f',Sred:'#6d5c5f',D:'#312e3b',refl:'#7d7986',hair:'#1d1a1f',hairS:'#100e13',hairL:'#33343d',hairH:'#6a6e7c',white:'#bdbcba',whiteS:'#615e6a',iris:'#80938d',irisL:'#aebdb6',irisD:'#2a3432',lip:'#8d6d6a',
   au:'#a08a5c',auL:'#cdbb8c',auH:'#f2ead0',auS:'#5f5244',auD:'#2f2a30',robe:'#1f3564',robeL:'#345084',robeS:'#131f40',robeD:'#0b1228',st:'#2456a8',stL:'#86a8d8',stD:'#10244e',ink:'#100d12',rim:'#dfe6f2'},
 dawn:{skin:'#d9ae86',hi:'#f3d4ac',red:'#b97558',S:'#7b5149',Sred:'#9a5a48',D:'#442a31',refl:'#a87262',hair:'#1d1a1f',hairS:'#100e13',hairL:'#40322f',hairH:'#8b6a56',white:'#e2d0ba',whiteS:'#86695f',iris:'#889c93',irisL:'#bccbba',irisD:'#2a3432',lip:'#b47462',
   au:'#cf9c4c',auL:'#f4d488',auH:'#fff4cc',auS:'#86562c',auD:'#4a2a22',robe:'#2b4682',robeL:'#4668a8',robeS:'#1a2a52',robeD:'#10183a',st:'#2456a8',stL:'#8fbcf0',stD:'#10244e',ink:'#150c10',rim:'#fff0cc'}};
let C=PAL.gold, O={}, M=false;
// ---- drawing helpers. Points [x,y] are smooth, [x,y,1] is a corner
const sp=(p,cl=false,n=10)=>{ const N=p.length,g=i=>cl?p[(i+N)%N]:p[clamp(i,0,N-1)],o=[],d=(a,b)=>Math.hypot(b[0]-a[0],b[1]-a[1])||1e-6;
  for(let i=0;i<(cl?N:N-1);i++){ const a=g(i-1),b=g(i),c=g(i+1),e=g(i+2),l=d(b,c),k1=b[2]===1?null:l/(d(a,b)+l)/3,k2=c[2]===1?null:l/(l+d(c,e))/3;
    const p1=k1===null?[lerp(b[0],c[0],.33),lerp(b[1],c[1],.33)]:[b[0]+(c[0]-a[0])*k1,b[1]+(c[1]-a[1])*k1], p2=k2===null?[lerp(c[0],b[0],.33),lerp(c[1],b[1],.33)]:[c[0]-(e[0]-b[0])*k2,c[1]-(e[1]-b[1])*k2];
    for(let k=0;k<n;k++){ const t=k/n,s=1-t,q=[0,1].map(j=>s*s*s*b[j]+3*s*s*t*p1[j]+3*s*t*t*p2[j]+t*t*t*c[j]); o.push(q); } } if(!cl) o.push([p[N-1][0],p[N-1][1]]); return o; };
const pa=(X,q)=>{ X.beginPath(); q.forEach((v,i)=>i?X.lineTo(v[0],v[1]):X.moveTo(v[0],v[1])); X.closePath(); };
const f=(X,q,c)=>{ pa(X,q); X.fillStyle=M?'#fff':c; X.fill(); };          // finished polygon
const fs=(X,p,c)=>f(X,sp(p,true),c);                                       // smooth shape from few points
const inn=(X,q,fn)=>{ X.save(); pa(X,q); X.clip(); fn(); X.restore(); };
const scl=X=>{ const t=X.getTransform(); return Math.hypot(t.a,t.b); };
const soft=(X,p,b,c,a=1,mode)=>{ X.save(); if(mode) X.globalCompositeOperation=mode; X.globalAlpha=a; X.filter=`blur(${(b*scl(X)).toFixed(2)}px)`; pa(X,sp(p,true)); X.fillStyle=c; X.fill(); X.restore(); };
const softl=(X,p,w,b,c,a=1)=>{ X.save(); X.globalAlpha=a; X.filter=`blur(${(b*scl(X)).toFixed(2)}px)`; const q=sp(p); X.beginPath(); q.forEach((v,i)=>i?X.lineTo(v[0],v[1]):X.moveTo(v[0],v[1])); X.strokeStyle=c; X.lineWidth=w; X.lineCap='round'; X.lineJoin='round'; X.stroke(); X.restore(); };
const air=(X,x,y,r,c,a,sx=1,sy=1,ro=0)=>{ X.save(); X.translate(x,y); X.rotate(ro); X.scale(sx,sy); X.fillStyle=rg(X,0,0,0,r,[[0,css(c,a)],[.35,css(c,a*.72)],[.7,css(c,a*.22)],[1,css(c,0)]]); X.fillRect(-r,-r,2*r,2*r); X.restore(); };
// line with its own thickness at every point: [x,y,w]
const li=(X,p,c=C.ink,k=1)=>{ if(M) return; const q=sp(p.map(v=>[v[0],v[1],v[3]])),n=q.length-1,L=[],R=[]; q.forEach((v,i)=>{ const u=i/10,j=Math.min(p.length-2,Math.floor(u)),w=lerp(p[j][2]??3,p[j+1][2]??3,sm(clamp(u-j)))*k/2,a=q[Math.max(0,i-1)],b=q[Math.min(n,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/l*w,ny=(b[0]-a[0])/l*w; L.push([v[0]+nx,v[1]+ny]); R.push([v[0]-nx,v[1]-ny]); }); f(X,[...L,...R.reverse()],c); };
const hat=(X,L,w,c=C.ink,a=1)=>{ X.save(); X.globalAlpha=a; for(const p of L) li(X,[[p[0],p[1],w*.3],[(p[0]+p[2])/2+(p[4]||0),(p[1]+p[3])/2,w],[p[2],p[3],.2]],c); X.restore(); };
// wind: how far a point of loose hair moves. g grows from the root to the tip, the loop closes at t=1
const sway=(p,g,k=0)=>{ const w=O.wind??.5,a=(O.t||0)*TAU,y=p[1]*.0075; return [p[0]+w*g*(16+15*Math.sin(a-y+k)+5*Math.sin(2*a-y*1.7+k*2)),p[1]+w*g*(5*Math.cos(a-y+k)),p[2],p[3]]; };
// one heavy lock: centre points [x,y,width]; mp = where the wind moves a point. Returns its sides so that shade, sheen and lines can follow it
const lockG=(p,mp=v=>v)=>{ const n=p.length-1,q=sp(p.map(v=>[v[0],v[1]])),N=q.length-1,L=[],R=[]; const at=(u,h)=>{ const i=clamp(u)*N,a=Math.floor(i),v=q[a],e=q[Math.min(N,a+1)],r=i-a,s=q[Math.max(0,a-2)],z=q[Math.min(N,a+2)],l=Math.hypot(z[0]-s[0],z[1]-s[1])||1,j=Math.min(n-1,Math.floor(clamp(u)*n)),w=lerp(p[j][2],p[j+1][2],sm(clamp(clamp(u)*n-j)))/2*h; return mp([lerp(v[0],e[0],r)-(z[1]-s[1])/l*w,lerp(v[1],e[1],r)+(z[0]-s[0])/l*w]); };
  const K=n*9; for(let i=0;i<=K;i++){ L.push(at(i/K,1)); R.push(at(i/K,-1)); } return {at,L,R,body:[...L,...R.slice().reverse()]}; };
const band=(G,h0,h1,u0,u1,n=16)=>{ const A=[],B=[]; for(let i=0;i<=n;i++){ const u=lerp(u0,u1,i/n),e=Math.pow(Math.sin(Math.PI*i/n),.7); A.push(G.at(u,h0)); B.push(G.at(u,lerp(h0,h1,e))); } return [...A,...B.reverse()]; };
// sheen: a few pointed slivers side by side, uneven, following the lock
const sheen=(X,G,u,l,c,sd=1,n=4,h0=-.6,h1=.6,a=1)=>{ if(M) return; X.save(); X.globalAlpha=a; for(let i=0;i<n;i++){ const h=lerp(h0,h1,(i+.5)/n),w=(h1-h0)/n*.46*(.6+.8*rnd(sd+i*1.7)),a0=u-l*(.35+.65*rnd(sd+i*2.3)),b0=u+l*(.35+.65*rnd(sd+i*3.1)),A=[],B=[]; for(let k=0;k<=8;k++){ const t=k/8,e=Math.sin(Math.PI*Math.pow(t,.8)); A.push(G.at(lerp(a0,b0,t),h-w*e)); B.push(G.at(lerp(a0,b0,t),h+w*e)); } f(X,[...A,...B.reverse()],c); } X.restore(); };

// jagged edge: walks along p and throws long uneven spikes in direction v (hair shading, never a smooth border). Returns points for a polygon
const jag=(p,v,sd=1,n=12,lo=.25)=>{ const q=sp(p),N=q.length-1,o=[]; let u=0; const st=[]; for(let i=0;i<=n;i++) st.push(i/n+(i&&i<n?(rnd(sd+i*1.31)-.5)*.75/n:0)); st.forEach((a,i)=>{ const b=q[Math.round(clamp(a)*N)]; o.push([b[0],b[1]]); if(i<n){ const m=lerp(a,st[i+1],.35+.4*rnd(sd+i*2.7)),c=q[Math.round(clamp(m)*N)],k=lo+(1-lo)*Math.pow(rnd(sd+i*3.9),1.4); o.push([c[0]+v[0]*k,c[1]+v[1]*k]); } }); return o; };
// shine: the broken light on black hair. One ragged band along the line p, long uneven teeth up and down in direction v, thin at both ends, loose slivers beside it
const glint=(X,p,v0,c,sd=1,n=11,a=1,mp=z=>z)=>{ if(M) return; const vf=typeof v0==='function'?v0:()=>v0; let v=vf(0); const q=sp(p),N=q.length-1,pt=u=>q[Math.round(clamp(u)*N)],A=[],B=[]; X.save(); X.globalAlpha*=a; const e=u=>Math.pow(Math.sin(Math.PI*clamp(u*.96+.02)),.6);
  for(let i=0;i<=n;i++){ const u=(i+(i&&i<n?.7*(rnd(sd+i)-.5):0))/n,b=pt(u); v=vf(u); const k=(rnd(sd+i*8.3)<.25?.02:.10+.28*rnd(sd+i*7.7))*e(u); A.push([b[0]-v[0]*k,b[1]-v[1]*k]); B.push([b[0]+v[0]*k,b[1]+v[1]*k]); if(i<n){ const m=u+(.2+.6*rnd(sd+i*2.7))/n,d=pt(m),k1=e(m)*(.12+.9*Math.pow(rnd(sd+i*3.9),1.5)),d2=pt(u+(.2+.6*rnd(sd+i*1.7))/n),k2=e(m)*(.15+1.0*Math.pow(rnd(sd+i*4.7),1.4)); A.push([d[0]-v[0]*k1,d[1]-v[1]*k1]); B.push([d2[0]+v[0]*k2,d2[1]+v[1]*k2]); } }
  f(X,[...A,...B.reverse()].map(mp),c); for(let i=0;i<4;i++){ const u=i<2?-.05-.05*i:1.04+.05*(i-2),b=pt(clamp(u)),g=q[Math.min(N,4)],h=i<2?[q[0][0]-g[0],q[0][1]-g[1]]:[q[N][0]-q[N-4][0],q[N][1]-q[N-4][1]],l=Math.hypot(h[0],h[1])||1,o=(10+13*(i%2)),x=b[0]+h[0]/l*o,y=b[1]+h[1]/l*o,k=.25+.25*rnd(sd+i),w=2.2; f(X,[[x-v[0]*k,y-v[1]*k],[x+w,y],[x+v[0]*k,y+v[1]*k],[x-w,y]].map(mp),c); } X.restore(); };
// one drawn lock: body, dark side, small shine, its own outline that dies out towards the root. sh = [[place, length, strength]]
const lockD=(X,G,{c=C.hair,d=C.hairS,side=-1,sh=[],sd=1,w=3.2,w0=.16,core=1}={})=>{ f(X,G.body,c); if(M) return; inn(X,G.body,()=>{ f(X,band(G,side*1.15,side*.18,.04,1.05),d); for(const [u,l,k] of sh){ sheen(X,G,u,l,C.hairL,sd+u*9,4,side<0?-.1:-.85,side<0?.85:.1,1); if(k) sheen(X,G,u,l*.5,C.hairH,sd+u*17,3,side<0?.1:-.7,side<0?.8:-.1,k); } });
  const n=G.L.length-1,E=q=>li(X,q.filter((_,i)=>i%3===0||i===n).map((p,i,A)=>[p[0],p[1],w*clamp((i/(A.length-1)-w0+.12)/.2)*(i===A.length-1?.5:1)]),'#060407'); E(G.L); E(G.R); if(core) li(X,[.35,.5,.66,.82].map((u,j)=>[...G.at(u,-side*(.05+.12*rnd(sd+j))),[.4,2,1.8,.3][j]]),'#060407'); };
// a matted clump, broad and pointed like an eagle's feather: the end splits into three uneven points, a slanting nick in the edge, a faint light shaft
const feather=(X,p,mp,{sd=1,c=C.hair,shaft=1,side=-1,w=3.2,sh=[]}={})=>{ const G=lockG(p,mp),r=k=>rnd(sd*1.7+k),L=[],R=[],n=30,e0=.70+.08*r(1),e1=.66+.08*r(2),nk=.42+.18*r(3); for(let i=0;i<=n;i++){ const u=e0*i/n; L.push(G.at(u,1)); } for(let i=0;i<=n;i++){ const u=e1*i/n,d=u-nk; R.push(G.at(u,-(d>-.02&&d<.10?lerp(.62,1,clamp(d/.10)):1))); }
  const tip=[G.at(e0+.10+.10*r(4),1.25+.3*r(5)),G.at(e0+.07,.34+.2*r(6)),G.at(1,0),G.at(e1+.09,-.30-.2*r(7)),G.at(e1+.12+.08*r(8),-1.2-.3*r(9))], q=[...L,...tip,...R.slice().reverse()]; f(X,q,c); if(M) return G;
  inn(X,q,()=>{ f(X,[...jag([G.at(0,side*.2),G.at(.3,side*.25),G.at(.6,side*.1),G.at(.98,side*.05)],[(G.at(.5,1)[0]-G.at(.5,-1)[0])*-.10*side*-1,30],sd,6,.2),G.at(1,side*1.6),G.at(.5,side*1.8),G.at(0,side*1.6)],C.hairS); for(const [u,l,k] of sh){ sheen(X,G,u,l,C.hairL,sd+u*9,5,side<0?-.2:-.9,side<0?.9:.2,1); if(k) sheen(X,G,u,l*.5,C.hairH,sd+u*17,3,side<0?.1:-.7,side<0?.8:-.1,k); }
    if(shaft) li(X,[.50,.66,.82,.99].map((u,i)=>[...G.at(u,.05*Math.sin(i*2+sd)-side*.12),[.4,3,2.4,.3][i]]),C.hairH,shaft); li(X,[.12,.35,.6].map((u,i)=>[...G.at(u,-side*(.45-.2*r(i+11))),[.4,2,.3][i]]),'#060407'); });
  const E=a=>li(X,a.map((v,i,A)=>[v[0],v[1],w*clamp((i/(A.length-1)-.08)/.25),0]),'#060407'); E(L.filter((_,i)=>i%3===0)); E(R.filter((_,i)=>i%3===0)); li(X,[L[n],...tip,R[n]].map(p=>[p[0],p[1],2.4,1]),'#060407'); return G; };
// ---- the crown: a gold ring round the head seen from a little below. ring(a,h) = point at angle a (0 = towards the camera, minus = picture left), height h
const mkRing=({cx,cy,R,front,cam,pitch})=>(a,h,dr=0)=>{ const r=R+.13*h+dr, p=pitch; return [cx+r*Math.sin(a)-Math.sin(front)*p*h, cy-r*(cam*Math.cos(a)+p*Math.cos(a-front))-.985*h]; };
const arcR=(rg,a0,a1,h,dr=0,n=26)=>Array.from({length:n+1},(_,i)=>rg(lerp(a0,a1,i/n),h,dr));
function crown(X,cfg){ const G=mkRing(cfg), F0=cfg.front, E=1.53, HB=86, light=cfg.light??-1.05;
  const mer=[]; for(let k=-6;k<=6;k++){ const a=F0+k*.485; if(a>-1.5&&a<1.5) mer.push(a); }
  const stepP=(a,dr=0,ins=0)=>{ const W=.226-ins*.0030, p=[], S=[[1,HB-6],[1,HB+66-ins],[.72,HB+66-ins],[.72,HB+130-ins],[.42,HB+130-ins],[.42,HB+196-ins]]; for(const [w,h] of S) p.push([a-W*w,h]); for(const [w,h] of S.slice().reverse()) p.push([a+W*w,h]); const o=[]; p.forEach(([x,h],i)=>{ const q=p[(i+1)%p.length]; for(let j=0;j<4;j++) o.push(G(clamp(lerp(x,q[0],j/4),-E,E),lerp(h,q[1],j/4),dr)); }); return o; };
  const bandP=(h0,h1,dr=0)=>[...arcR(G,-E,E,h0,dr),...arcR(G,E,-E,h1,dr)];
  if(M){ for(const a of mer){ f(X,stepP(a)); f(X,stepP(a,-16)); } f(X,bandP(0,HB,2)); return; }
  // light and dark run round the ring as upright bars, as on polished metal. d = angle away from the light
  const tone=(a0,a1,c,al=1)=>{ X.globalAlpha=al; f(X,[...arcR(G,a0,a1,-10,8,8),...arcR(G,a1+.03,a0+.03,300,8,8)],c); X.globalAlpha=1; };
  const metal=()=>{ tone(-1.6,1.6,C.au); tone(-1.6,light-.34,C.auS,.85); tone(light-.20,light+.30,C.auL); tone(light+.02,light+.09,C.auH); tone(light+.42,light+.50,C.auL,.8); tone(light+.98,1.6,C.auS); tone(light+.88,light+.93,C.auS); tone(light+1.55,light+2.25,C.auD); tone(light+2.38,1.6,C.au,.45); };
  // the walls of Babylon: stepped points, each with its thickness behind it
  for(const a of mer){ const q=stepP(a,-17); f(X,q,C.auD); li(X,[...q.slice(0,-4),q[0]].map(p=>[p[0],p[1],3,1]),C.ink); }
  for(const a of mer){ const q=stepP(a); inn(X,q,()=>{ metal(); // each plate is flat, so it has its own light: one brighter, one darker
      const d=Math.abs(a-light); if(d>.55) f(X,stepP(a+.17,0,0),css(C.auD,.34)); }); const i=stepP(a,0,15); X.save(); X.globalAlpha=.6; li(X,[...i,i[0]].map(p=>[p[0],p[1],1.8,1]),C.auD); X.restore();
    // a small lit edge on the steps that face the light
    const t=q.slice(4,24); li(X,t.map((p,j)=>[p[0]+1.5,p[1]+3.5,j%8<4?3.4:1.2,1]),a-light>1.6?C.au:C.auH,.8);
    li(X,[...q,q[0]].map(p=>[p[0],p[1],3.4,1]),C.ink); }
  // the band
  const b=bandP(0,HB,2); f(X,b,C.au); inn(X,b,()=>{ metal(); f(X,bandP(HB-20,HB-12,3),css(C.auD,.75)); f(X,bandP(14,20,3),css(C.auD,.55));
    // eight-petal flowers, bent round the ring
    const flower=(a,h,s)=>{ const mp=(u,v)=>G(a+u/cfg.R,h+v,3), d=Math.abs(a-light); for(let k=0;k<8;k++){ const t=k/8*TAU+.39, pt=[[.22,-.10],[.62,-.27],[.92,-.20],[1.02,0],[.92,.20],[.62,.27],[.22,.10]].map(([r,w])=>mp((Math.cos(t)*r-Math.sin(t)*w)*s,(Math.sin(t)*r+Math.cos(t)*w)*s)); fs(X,pt.map(p=>[p[0]+1.5,p[1]+3.5]),C.auD); fs(X,pt,d<.62?C.auL:d<1.2?mix(C.au,C.auL,.45).map?css(mix(C.au,C.auL,.45)):C.au:a>light+1.75?css(mix(C.auS,C.auD,.25)):css(mix(C.au,C.auS,.5))); li(X,[...pt,pt[0]].map(p=>[p[0],p[1],1.7]),C.auD); const r=[mp(Math.cos(t)*.35*s,Math.sin(t)*.35*s),mp(Math.cos(t)*.74*s,Math.sin(t)*.74*s)]; li(X,[[...r[0],1.6],[...r[1],.4]],C.auD); }
      const c=mp(0,0),w=Math.max(.2,Math.cos(a)); f(X,Array.from({length:14},(_,j)=>[c[0]+Math.cos(j/14*TAU)*s*.27*w,c[1]+Math.sin(j/14*TAU)*s*.27]),C.auD); f(X,Array.from({length:14},(_,j)=>[c[0]-1+Math.cos(j/14*TAU)*s*.20*w,c[1]-1.5+Math.sin(j/14*TAU)*s*.20]),d<1?C.auL:C.au); };
    for(let k=-6;k<=6;k++) if(k){ const a=F0+k*.235+(k>0?.05:-.05); if(Math.abs(a)<1.42) flower(a,43,25); }
    // shade at the end that turns away, and the glow of the skin from below
  });
  for(const [h,w] of [[HB,9],[2,10]]){ const q=arcR(G,-E,E,h,3,30); li(X,q.map(p=>[p[0],p[1],w+5]),C.ink); li(X,q.map((p,i)=>[p[0],p[1],w]),C.au); li(X,q.slice(3,14).map((p,i,A)=>[p[0],p[1]-1.5,i?i<A.length-1?w*.55:0:0]),C.auH); li(X,q.slice(17).map(p=>[p[0],p[1]+.5,w]),C.auS); li(X,q.slice(24).map((p,i,A)=>[p[0],p[1]-2,i?2.4:0]),C.au); }
  // the blue stone in front
  { const mp=(u,v)=>G(F0+u/cfg.R,45+v,8), el=(r,s,ox=0,oy=0)=>Array.from({length:28},(_,j)=>{ const t=j/28*TAU,c=Math.cos(t),z=Math.sin(t); return mp(ox+Math.sign(c)*Math.pow(Math.abs(c),.75)*r,oy+Math.sign(z)*Math.pow(Math.abs(z),.75)*s); });
    f(X,el(46,54),C.ink); f(X,el(43,51),C.au); f(X,el(43,51).slice(12,26).concat([mp(-20,0)]),C.auL); f(X,el(33,41),C.ink); const st=el(30,38); f(X,st,C.st); inn(X,st,()=>{ f(X,el(30,38,9,-9),C.stD); f(X,el(24,30,0,-1),C.st); soft(X,[mp(-6,-30),mp(16,-22),mp(18,-6),mp(0,-14)],3,C.stL,.75); f(X,[mp(-20,24),mp(-6,29),mp(-3,20),mp(-16,10)],'#eaf4ff'); f(X,[mp(5,28),mp(10,27),mp(10,22),mp(6,22)],C.stL); }); }
}
// ================= three-quarter head, facing left =================
// jaw: everything under the upper lip drops when he shouts
const jaw=()=>O.mouth==='shout'?92*(O.op??1):O.mouth==='grit'?14:0;
const J=p=>{ const d=jaw(); return d?[p[0]+d*.10*sm(clamp((p[1]-800)/120)),p[1]+d*sm(clamp((p[1]-792)/60)),p[2],p[3]]:p; };
const FACE=[[340,280],[290,316],[264,372],[255,430],[246,478],[243,506],[250,534],[258,560],[252,588],[238,618],[230,650],[232,690],[242,726],[254,768],[268,830],[298,900],[340,934],[392,944],[470,930],[590,890],[676,836],[720,760],[738,660],[742,520],[740,380],[600,290]];
const crownTQ={cx:548,cy:452,R:314,front:-.61,cam:.075,pitch:.135,light:-1.05};
// ---- eyes: every state is a set of hand-placed points. W opening, U heavy upper lid, L lower lid, F fold, I iris [x,y,rx,ry]
const EYN={
 calm:{W:[[415,597,1],[429,582],[450,573],[484,571],[514,579],[540,594,1],[522,601],[488,607],[452,606],[432,602]],U:[[401,606,1],[417,587],[440,572],[466,565],[492,564],[520,571],[546,586],[558,600,1],[542,597],[514,583],[484,575],[452,577],[432,586],[418,601]],L:[[440,605,.8],[460,609,2.2],[490,610,2.6],[516,603,1.8],[530,597,.5]],F:[[428,563,.5],[452,552,1.8],[486,548,2.2],[522,556,2],[550,574,.5]],I:[458,586,20,25]},
 angry:{W:[[417,603,1],[432,589],[456,580],[486,575],[514,577],[540,588,1],[524,601],[490,609],[454,609],[432,607]],U:[[401,609,1],[414,594],[438,579],[466,569],[496,564],[526,566],[550,577],[561,589,1],[542,590],[514,582],[486,580],[456,585],[434,595],[419,608]],L:[[438,610,.8],[458,613,2.4],[490,613,3],[522,603,2],[536,593,.5]],F:[[470,556,.4],[496,551,2],[528,555,2],[554,567,.5]],I:[460,590,18.5,23.5]},
 wild:{W:[[412,602,1],[422,572],[448,552],[484,545],[518,553],[544,580,1],[536,606],[506,624],[466,627],[432,617]],U:[[400,608,1],[410,574],[438,547],[466,538],[496,537],[526,548],[548,570],[558,588,1],[542,582],[516,558],[484,551],[450,558],[426,576],[416,602]],L:[[428,618,1],[466,630,3],[508,627,3.4],[538,606,2],[548,586,.6]],F:[[420,544,.5],[452,526,2.2],[492,522,2.4],[532,536,2],[556,560,.5]],I:[460,586,15,19],pin:.30},
 tears:{W:[[414,598,1],[427,580],[450,569],[484,566],[514,575],[541,594,1],[524,604],[488,611],[452,610],[430,605]],U:[[401,607,1],[416,585],[440,569],[466,560],[492,559],[520,567],[546,585],[558,601,1],[542,598],[514,580],[484,571],[452,574],[431,585],[417,601]],L:[[436,608,1],[460,614,2.4],[490,615,2.8],[518,607,2],[532,599,.5]],F:[[426,558,.5],[452,546,1.8],[486,542,2.2],[522,551,2],[550,571,.5]],I:[457,585,21,26]},
};
const EYF={
 calm:{W:[[319,597,1],[311,584],[297,575],[281,573],[269,579],[261,589,1],[268,599],[284,605],[304,603]],U:[[328,605,1],[319,587],[304,573],[284,567],[267,571],[255,581],[250,592,1],[260,590],[269,583],[281,577],[298,580],[311,589],[320,601]],L:[[312,602,.6],[300,606,2],[283,606.5,2.2],[269,600,.8]],F:[[318,564,.5],[303,551,1.8],[282,548,2],[264,556,.6]],I:[286,586,12,24]},
 angry:{W:[[319,603,1],[310,589],[296,580],[280,577],[268,581],[260,589,1],[268,601],[284,608],[304,607]],U:[[329,609,1],[319,593],[303,578],[284,571],[267,573],[254,581],[248,591,1],[260,590],[269,585],[281,582],[297,585],[310,594],[320,608]],L:[[312,607,.6],[300,610,2],[283,610,2.2],[269,602,.8]],F:[[296,557,.4],[280,554,1.8],[264,558,.5]],I:[285,589,11,22.5]},
 wild:{W:[[321,600,1],[313,568],[298,552],[280,549],[264,560],[256,582,1],[263,605],[282,621],[306,616]],U:[[329,607,1],[322,570],[304,546],[282,540],[262,550],[251,568],[247,586,1],[256,582],[266,564],[281,555],[297,558],[310,574],[319,602]],L:[[314,615,.8],[298,622,2.4],[280,623,2.6],[264,609,1.4],[257,592,.5]],F:[[320,546,.5],[304,528,2],[282,524,2.2],[262,533,.5]],I:[285,586,9,18.5],pin:.30},
 tears:{W:[[320,598,1],[311,582],[297,572],[281,570],[268,577],[260,589,1],[268,602],[284,609],[305,606]],U:[[329,606,1],[319,585],[304,570],[284,563],[267,568],[255,579],[250,592,1],[260,590],[269,581],[281,574],[298,577],[311,587],[320,601]],L:[[314,606,.6],[300,611,2.2],[283,611,2.4],[268,603,.8]],F:[[318,561,.5],[303,547,1.8],[282,544,2],[264,552,.6]],I:[286,586,12.5,25]},
};
const eyeKey=()=>O.eye==='closed'?'closed':O.eye&&EYN[O.eye]?O.eye:O.mouth==='shout'?'wild':O.mouth==='grit'?'angry':'calm';
// brows follow the feeling: k>0 pressed down between the eyes, k<0 lifted there (grief). u=0 at the nose, 1 at the tail
const browK=()=>{ const e=eyeKey(); return O.brow??(O.mouth==='shout'?.95:e==='angry'?1:e==='wild'?.5:e==='tears'?-1:e==='closed'?-.25:0); };
const bn=p=>{ const k=browK(),u=clamp((p[0]-368)/240),g=clamp((575-p[1])/36); return [p[0]-(k>0?7*k*(1-u):0)*g,p[1]+g*(k>0?lerp(17,-9,u)*k:lerp(17,-9,Math.pow(u,.8))*k),p[2],p[3]]; };
const bf=p=>{ const k=browK(),u=clamp((338-p[0])/100),g=clamp((575-p[1])/36); return [p[0]+(k>0?4*k*(1-u):0)*g,p[1]+g*(k>0?lerp(17,-7,u)*k:lerp(15,-7,u)*k),p[2],p[3]]; };
function iris(X,[x,y,rx,ry],o={}){ const am=O.stage==='beast', ring=am?'#3a2410':C.irisD, base=am?'#d8a63a':C.iris, lt=am?'#f6d77a':C.irisL, el=(cx,cy,a,b,c)=>{ X.fillStyle=c; X.beginPath(); X.ellipse(cx,cy,a,b,0,0,TAU); X.fill(); };
  el(x,y,rx+1.5,ry+1.5,C.ink); el(x,y,rx-1.2,ry-1.2,ring); X.save(); X.beginPath(); X.ellipse(x,y,rx-3,ry-3,0,0,TAU); X.clip(); X.fillStyle=lg(X,0,y-ry,0,y+ry,[[0,css(mix(base,ring,.8))],[.45,css(mix(base,ring,.25))],[1,css(lt)]]); X.fillRect(x-rx,y-ry,2*rx,2*ry);
  X.globalAlpha=.4; for(let i=0;i<13;i++){ const a=i/13*TAU+.2,r0=.42,r1=.98; f(X,[[x+Math.cos(a-.05)*rx*r0,y+Math.sin(a-.05)*ry*r0],[x+Math.cos(a+.07)*rx*r1,y+Math.sin(a+.07)*ry*r1],[x+Math.cos(a+.05)*rx*r0,y+Math.sin(a+.05)*ry*r0]],ring); } X.globalAlpha=1;
  const p=o.pin??(am?.24:.40); el(x,y,rx*p+1,ry*p*.98+1,'#0c0a0d'); X.restore();
}
function eye(X,E,near){ const I=[...E.I]; I[0]+=(O.jx||0)*(near?1:.62); I[1]+=O.jy||0; const w=sp(E.W,true); f(X,w,C.white);
  inn(X,w,()=>{ // the ball: shaded at both ends, dark under the lid
    const xs=E.W.map(p=>p[0]),x0=Math.min(...xs),x1=Math.max(...xs); X.fillStyle=lg(X,x0,0,x1,0,near?[[0,css(C.whiteS,.95)],[.2,css(C.whiteS,.0)],[.60,css(C.whiteS,0)],[.80,css(C.whiteS,.85)],[1,css(C.whiteS,1)]]:[[0,css(C.whiteS,.5)],[.3,css(C.whiteS,0)],[.7,css(C.whiteS,.1)],[1,css(C.whiteS,.9)]]); X.fillRect(x0,400,x1-x0,400);
    iris(X,I,{stage:O.stage,pin:E.pin}); X.save(); X.translate(0,near?15:13); f(X,sp(E.U,true),css(C.D,.62)); X.restore(); X.save(); X.translate(0,near?7:6); f(X,sp(E.U,true),css(C.ink,.6)); X.restore();
    const h=(x,y,r,s,a=1)=>{ X.globalAlpha=a; X.fillStyle='#fffaf0'; X.beginPath(); X.ellipse(x,y,r,s,-.2,0,TAU); X.fill(); X.globalAlpha=1; }; const [x,y,rx,ry]=I; h(x-rx*.42,y-ry*.10,rx*.20,ry*.17); h(x+rx*.42,y+ry*.45,rx*.10,ry*.09,.7); });
  li(X,[...E.L],C.ink,1); fs(X,E.U,C.ink); if(E.F) li(X,E.F,C.ink); }
// ---- nose, sockets, shade: all in one logic, the sun stands low on the left in front of him
function faceTQ(X){ const o=O, cr0=!O.stage||O.stage==='glory', fc=sp(FACE.map(J),true); f(X,fc,C.skin); if(M) return;
  inn(X,fc,()=>{
    // soft airbrush on the light side first: red towards the edges and the hair, light where the face comes nearest
    soft(X,cr0?[[220,360],[600,360],[600,470],[470,440],[330,430],[256,450],[254,520],[264,580],[248,640],[250,720],[280,800],[200,860],[180,600]]:[[220,260],[600,260],[600,470],[520,420],[440,356],[330,356],[270,420],[254,520],[264,580],[248,640],[250,720],[280,800],[200,860],[180,600]],12,C.red,.34);
    air(X,478,662,95,C.hi,.34,1.1,.8,-.5); air(X,300,680,60,C.hi,.34,.6,1.2,.2); air(X,360,cr0?478:440,80,C.hi,.28,1.6,cr0?.4:.8);
    soft(X,[[556,560],[566,600],[566,650],[530,690],[470,722],[430,740],[500,760],[600,700],[620,560]],9,C.red,.26);
    // the shade plane: under the crown, temple, round the cheekbone, down to the jaw
    fs(X,[...(cr0?[[225,350,1],[225,456,1],[250,455],[300,446],[352,441],[410,444],[470,454],[530,472,1]]:[[225,250,1],[225,452,1],[258,440],[270,396],[292,360],[330,338],[384,330],[440,336],[494,356],[526,384],[536,420],[540,456,1]]),[548,496],[560,530],[557,560],[566,590],[579,620,1],[570,652],[544,680],[506,704],[470,732],[450,772,1],[400,860],[520,990],[860,980],[860,340,1]],C.S);
    // eye sockets: brow to lid, dark towards the nose
    fs(X,[[372,526,1],[400,514],[452,500],[520,492],[572,506],[574,560,1],[552,566],[522,551],[486,544],[448,549],[424,563],[404,588],[400,610,1],[386,594],[370,560]].map(bn),C.S);
    fs(X,[[340,526,1],[318,514],[286,504],[254,506],[252,560,1],[264,556],[282,547],[302,551],[318,566],[328,594],[336,608,1],[338,570]].map(bf),C.S);
    // nose: dark side plane, the ball, the wing, the shadow it throws on the cheek
    fs(X,[[372,530,1],[364,560],[352,594],[343,624],[336,656],[326,684],[318,704],[326,718],[346,722],[366,714],[380,700,1],[396,712],[416,736],[446,752,1],[430,722],[412,690],[399,660],[395,634],[400,612,1],[404,590],[400,556]],C.S);
    fs(X,[[262,728,1],[276,734],[300,734],[322,730],[344,734],[368,732],[388,716,1],[400,736],[384,752],[340,758],[300,754],[274,744]],C.S);
    // darker inside the shade: temple under the hair, hollow of the cheek, under the crown
    soft(X,[[590,440],[616,520],[610,580],[620,630],[700,700],[760,700],[780,440]],6,C.D,.75);
    fs(X,[[660,628,1],[634,650],[600,688],[556,722],[506,752,1],[566,752],[620,726],[660,690,1]],css(C.D,.85));
    if(cr0) fs(X,[[225,350,1],[225,430,1],[252,428],[300,420],[360,416],[420,420],[480,430],[540,448],[600,474,1],[680,350,1]],css(C.D,.75));
    fs(X,[[374,538,1],[392,532],[412,534],[402,556],[394,586],[390,602,1],[376,582],[372,560]],C.D);
    fs(X,[[342,536,1],[330,530],[318,532],[326,556],[334,586,1],[340,566]],C.D);
    if(cr0) hat(X,Array.from({length:20},(_,i)=>{ const x=404+i*7+3*rnd(i),y=444+Math.max(0,x-440)*.22; return [x,y-22,x-5-3*rnd(i+.4),y+6+11*rnd(i*2.1)]; }),1.7,C.S,.9);
    if(eyeKey()==='wild'){ f(X,[...jag([[404,600],[414,626],[446,642],[492,646],[534,634],[560,604]],[-3,26],5,15,.1),...sp([[576,570],[552,520],[486,506],[424,522],[392,560]])],css(C.D,.66)); f(X,[...jag([[330,606],[312,626],[284,634],[258,618],[240,596]],[-3,20],8,9,.1),...sp([[244,540],[262,512],[290,508],[322,526],[336,560]])],css(C.D,.60)); }
    if(O.mouth==='shout'||O.mouth==='grit'){ fs(X,[[398,738,1],[424,744],[450,764],[466,792,1],[440,780],[414,764]],C.D); li(X,[[400,734,1],[428,745,3],[452,766,3],[468,796,.6]],C.ink); }
    // warm line where light turns into shade
    softl(X,[[566,592],[577,620],[569,652],[543,680],[505,704],[472,730]],6,2.5,C.Sred,.6);
    // reflected light low on the cheek
    soft(X,[[590,620],[622,600],[628,630],[596,670],[552,704],[530,716],[570,670]],6,C.refl,.6);
    // the bridge catches the light: one hard small highlight
    fs(X,[[306,622,1],[314,628],[306,656],[297,672,1],[298,646]],C.hi);
    if(O.stage==='beast') wildSkin(X);
    // under the lower lid
    fs(X,[[436,608,1],[488,615],[526,602,1],[500,622],[460,621]],css(C.S,.75)); fs(X,[[310,604,1],[284,610],[266,600,1],[276,616],[298,615]],css(C.S,.65));
  });
}
function shutEye(X,near){ const lid=near?[[398,598,1],[424,576],[456,563],[492,561],[526,572],[556,592,1],[526,606],[492,614],[456,613],[424,606]]:[[328,602,1],[314,580],[298,569],[278,568],[262,577],[250,592,1],[262,603],[278,611],[298,612],[314,608]]; fs(X,lid,css(mix(C.S,C.skin,near?.42:.55)));
  if(near){ li(X,[[400,597,1],[424,608,6],[456,615,8],[492,615.5,9],[526,607,8],[558,588,1.4]],C.ink); hat(X,[[540,601,556,606],[526,609,540,617],[508,614,518,623]],3,C.ink); li(X,[[424,570,.5],[456,556,2],[492,554,2.4],[528,564,2],[552,580,.5]],C.ink); }
  else { li(X,[[330,601,1],[314,610,5],[296,614,7],[277,612.5,7],[262,604,6],[250,592,1]],C.ink); hat(X,[[262,605,253,612],[272,611,265,619]],2.6,C.ink); li(X,[[316,572,.5],[300,561,1.8],[280,560,2],[262,569,.5]],C.ink); } }
function tearsTQ(X){ // water stands on the lower lid, then runs down along the cheek into the beard
  const drop=(P,w)=>{ const G=lockG(P.map(([x,y,k])=>[x,y,w*k])); X.save(); X.globalAlpha=.26; f(X,G.body,'#fff6e6'); X.restore(); li(X,G.L.filter((_,i)=>i%4===0).map((p,i)=>[p[0],p[1],i%3?1.6:.5]),'#fff6e6'); li(X,G.R.filter((_,i)=>i%4===0).map(p=>[p[0],p[1],1.5]),css(C.S,.8)); const e=P[P.length-1]; X.fillStyle='#fffaf0'; X.beginPath(); X.ellipse(e[0]-2,e[1]-6,3.4,5.4,0,0,TAU); X.fill(); };
  const a=(O.t||0), q=.5+.5*Math.sin(a*TAU);
  drop([[466,612,1.5],[461,626,.7],[458,650,.55],[448,676,.7],[438,700,.6],[434,722,.8],[438,744,1],[442,756,.7]],10); drop([[533,600,.9],[540,618,.5],[538,650,.6],[530,684,.5],[518,712,.9],[514,722,.7]],7); drop([[288,611,1.3],[284,628,.6],[274,654,.6],[266,682,.8],[260,706,1],[259,718,.6]],8);
  li(X,[[426,604,.6],[452,609,4.4],[488,610.5,4.8],[520,603,3],[534,597,.5]],'#fff4e2'); li(X,[[310,605,.6],[298,608.5,3.2],[283,609,3.6],[268,601,.6]],'#fff4e2'); glow(X,470,610,16+4*q,'#fff2d8',.5,'screen'); glow(X,286,608,12+3*q,'#fff2d8',.5,'screen'); }
function wildSkin(X){ // seven years outside: hollow cheeks, tired eyes, earth on the skin
  fs(X,[[566,640,1],[540,668],[506,692],[476,716],[462,750],[452,776,1],[478,768],[520,734],[566,700],[600,650,1]],css(C.D,.55)); fs(X,[[246,694,1],[262,716],[270,750],[266,780,1],[250,760],[240,724]],css(C.S,.9)); fs(X,[[424,618,1],[452,632],[492,634],[526,620,1],[500,644],[456,646]],css(C.S,.55));
  const d='#4a2f1e'; X.save(); X.globalAlpha=.5; for(const [x,y,l,a,n,q] of [[478,648,86,.55,7,1],[270,640,60,1.3,5,2],[400,430,110,-.12,7,3],[540,600,50,.9,4,4]]) for(let i=0;i<n;i++){ const o=(i-n/2)*7+5*rnd(q+i),u=l*(.4+.6*rnd(q*3+i)),c=Math.cos(a),z=Math.sin(a),x0=x-z*o+c*l*.3*rnd(q+i*2),y0=y+c*o+z*l*.3*rnd(q+i*2); li(X,[[x0,y0,1],[x0+c*u*.5,y0+z*u*.5+2,3+5*rnd(q+i*4)],[x0+c*u,y0+z*u,.5]],css(d,.30+.3*rnd(q+i*5))); } X.restore();
  for(let i=0;i<26;i++){ const z=i%4,o=[[525,655,46,26],[278,668,16,40],[450,440,56,24],[540,610,20,20]][z],x=o[0]+(rnd(i*1.3)-.5)*2*o[2],y=o[1]+(rnd(i*2.9)-.5)*2*o[3],r=1.2+2.6*rnd(i*4.7); f(X,Array.from({length:6},(_,k)=>{ const a=k/6*TAU,q=r*(.6+.7*rnd(i*7+k)); return [x+Math.cos(a)*q*1.3,y+Math.sin(a)*q]; }),css(d,.55)); }
}
function eyesTQ(X){ const st=eyeKey(); if(st==='closed'){ shutEye(X,false); shutEye(X,true); return; } eye(X,EYF[st],false); eye(X,EYN[st],true); if(st==='tears') tearsTQ(X); }
function browsTQ(X){ if(M) return; const hb=css(mix(C.hair,C.S,.08));
  // heavy straight brows that press on the lids, rough at the inner end, thin at the tail
  fs(X,[[368,551,1],[369,530],[378,508,1],[384,514,1],[388,501,1],[400,506,1],[430,498],[482,486],[532,477],[572,486],[610,514,1],[590,508],[566,504],[530,506],[484,518],[438,533],[402,547],[396,543,1],[384,553,1],[380,547,1]].map(bn),hb);
  fs(X,[[368,551,1],[380,530],[430,518],[490,505],[540,496],[604,511,1],[566,504],[530,506],[484,518],[438,533],[402,547],[396,543,1],[384,553,1],[380,547,1]].map(bn),C.hairS);
  fs(X,[[337,553,1],[340,530],[333,510,1],[327,515,1],[322,504,1],[300,496],[272,491],[250,497],[238,510,1],[256,511],[278,515],[304,528],[322,542],[327,540,1]].map(bf),hb); fs(X,[[337,553,1],[334,530],[310,515],[280,506],[250,504],[238,510,1],[256,511],[278,515],[304,528],[322,542],[327,540,1]].map(bf),C.hairS);
  // one crease between the brows, one fold under the near eye; no more lines than that
  const bk=browK(); if(bk>.3){ li(X,[[366,520,.5],[358,544,3.4],[364,566,.6]],C.D); li(X,[[346,526,.5],[350,544,2.8],[344,562,.5]],C.D); li(X,[[352,508,.4],[355,520,1.8],[353,532,.4]],C.D); } else if(bk<-.3){ li(X,[[366,496,.5],[357,512,2.6],[360,530,.5]],C.D); li(X,[[340,498,.4],[345,512,2],[343,526,.4]],C.D); } else li(X,[[362,512,.4],[357,528,2.4],[361,545,.5]],C.D); li(X,[[424,622,.4],[452,631,1.8],[492,632,.4]],C.S);
  // the old scar through the brow
  fs(X,[[516,446,1],[519,450],[509,486],[500,522],[494,542,1],[494,520],[502,482]].map(bn),css(mix(C.skin,C.S,.35))); li(X,[[519,448,.5],[509,486,2],[500,522,1.8],[494,542,.4]].map(bn),C.D);
}
function noseTQ(X){ if(M) return;
  // the line of the bridge stands in front of the far eye
  li(X,[[340,540,.8],[335,560,2.2],[329,584,3],[317,610,2.4],[305,638,2.8],[293,672,2.6],[277,702,3.4],[266,720,4.4],[265,732,4],[277,744,3.2],[294,748,.8]],C.ink);
  li(X,[[312,754,.6],[328,757,2],[342,753,.8]],C.ink); li(X,[[388,698,.4],[397,714,2.4],[397,732,3.2],[385,743,2.8],[372,745,.6]],C.ink); fs(X,[[334,749,1],[348,739],[366,737],[376,742,1],[360,747],[346,752]],C.ink); }
const LIP=()=>css(mix(C.skin,C.S,.25));
function mouthTQ(X){ if(M) return; const k=O.mouth, op=O.op??1;
  if(k==='shout'){ const Y=y=>816+(y-816)*(.42+.58*op); // the hole, teeth in the light, tongue, the lower lip
    fs(X,[[240,790,1],[340,790],[470,800,1],[480,880],[450,Y(950)],[360,Y(980)],[270,Y(950)],[236,870]],C.S);
    const mo=[[258,838,1],[276,812],[308,800],[346,801],[394,812],[438,846,1],[444,Y(884)],[430,Y(926)],[394,Y(954)],[342,Y(960)],[298,Y(948)],[270,Y(912)],[256,Y(868)]], q=sp(mo,true); f(X,q,'#17070a');
    inn(X,q,()=>{ soft(X,[[300,Y(880)],[420,Y(880)],[430,Y(960)],[290,Y(960)]],8,'#3a1214',.9); fs(X,[[292,Y(960),1],[300,Y(906)],[330,Y(884)],[352,Y(890)],[376,Y(884)],[406,Y(904)],[420,Y(960),1]],'#8a3a30'); fs(X,[[306,Y(912)],[330,Y(892)],[350,Y(898)],[344,Y(920)],[316,Y(930)]],'#b0564a'); li(X,[[352,Y(892),1],[350,Y(920),3],[344,Y(946),1]],'#4c1717');
      fs(X,[[254,842,1],[270,790],[330,780],[400,790],[440,850,1],[418,848],[390,838],[346,831],[308,831],[284,840]],'#dcc7a4'); fs(X,[[254,790,1],[340,786],[440,800],[446,856,1],[418,848],[390,838],[378,834],[392,824],[346,811],[308,811],[280,824],[262,844,1]],'#8d6f58');
      for(const [x,y] of [[294,816],[320,812],[346,812],[374,818]]) li(X,[[x,y,1.6],[x+1,y+14,.4]],'#6b4f42');
      fs(X,[[290,Y(960),1],[296,Y(930)],[330,Y(936)],[380,Y(932)],[404,Y(918)],[410,Y(960),1]],'#a68a70'); });
    li(X,[[256,842,1],[276,812,4],[308,800,4.4],[346,801,4.4],[394,812,5],[438,846,5],[445,Y(884),3.4],[430,Y(926),3],[394,Y(954),3.4],[342,Y(960),4],[298,Y(948),3.4],[270,Y(912),2.6],[256,Y(868),1.6]]);
    fs(X,[[300,Y(954),1],[342,Y(964)],[392,Y(959),1],[364,Y(974)],[328,Y(973)]],LIP()); return; }
  if(k==='grit'){ // bared, clenched teeth: high in the middle, the corners pulled down
    fs(X,[[240,790,1],[340,790],[470,800,1],[480,880],[400,896],[320,890],[240,870]],C.S);
    const mo=[[254,858,1],[262,828],[284,808],[316,801],[352,804],[396,818],[432,842],[448,880,1],[420,874],[384,864],[344,858],[304,856],[276,860]], q=sp(mo,true); f(X,q,'#17070a'); inn(X,q,()=>{ fs(X,[[262,866,1],[272,832],[290,817],[316,811],[350,813],[392,826],[424,848],[438,878,1],[400,862],[344,852],[300,850]],'#d2bd9a'); fs(X,[[376,800,1],[460,830,1],[460,890,1],[402,872],[384,846]],'#8e7058'); fs(X,[[250,850,1],[262,826],[284,806],[330,798],[400,814],[446,850,1],[424,842],[392,826],[350,818],[316,816],[290,822],[272,838]],'#836650'); li(X,[[264,850,2.4],[300,836,2.8],[346,838,3],[392,848,2.8],[436,870,2]],'#3a1a18'); for(const [x,y,h] of [[296,816,20],[326,812,24],[360,815,24],[396,828,20],[312,838,14],[346,839,15],[382,847,14]]) li(X,[[x,y,1.6],[x+1,y+h,.8]],'#6f5242'); });
    li(X,[[253,862,1.5],[262,828,4],[284,808,4.4],[316,801,4.4],[352,804,4.6],[396,818,5],[432,842,5],[449,884,3]]); li(X,[[448,882,1.5],[420,875,3],[384,865,3.4],[344,859,3.8],[304,857,3.4],[276,861,2.6],[254,862,1]]); return; }
  // shut: a thin firm mouth between moustache and beard: the line, a narrow lit lower lip on the side of the sun, the rest in shade
  fs(X,[[250,800,1],[320,800],[450,800,1],[450,850,1],[410,868],[330,880],[270,850,1]],C.S);
  fs(X,[[290,829,1],[322,827],[346,826],[360,828,1],[348,834],[324,837],[302,834]],LIP());
  fs(X,[[282,843,1],[330,846],[400,841,1],[380,862],[320,866]],C.D);
  li(X,[[262,828,1],[278,822,3.4],[304,820,2.8],[322,823,4],[346,820,3],[388,826,3.6],[418,835,4.6],[428,841,1.4]],C.ink); }
// ---- beard and moustache: one dark mass with a lit front and a dark side; the bottom is cut square and ends in heavy curled locks
const BE=[[244,724,1],[250,748],[258,776],[264,802],[266,824],[276,834],[296,848],[318,853],[350,852],[378,847],[400,839],[420,834],[438,818],[444,792,1],[490,800],[540,786],[588,756],[624,712],[644,652],[652,590],[652,520,1],[700,520],[712,600],[712,700],[704,780],[688,840],[664,900],[648,960],[640,1030],[640,1100],[628,1170],[580,1214],[480,1230],[400,1232],[320,1222],[274,1186],[258,1110],[246,1040],[232,980],[222,910],[216,850],[222,794],[234,750]];
const bW=p=>{ const q=J(p); return sway(q,.62*Math.pow(clamp((q[1]-930)/330),1.4),1); };
const BL=[ // curled locks at the bottom: back row, then front row
 [[[640,900,30],[634,1000,60],[626,1080,60],[634,1140,40],[656,1184,2]],1,[]], [[[560,960,30],[568,1050,66],[590,1130,62],[596,1184,42],[578,1230,2]],-1,[]], [[[330,960,30],[330,1050,60],[340,1140,56],[338,1196,36],[318,1232,2]],-1,[]], [[[470,960,30],[486,1070,64],[480,1160,60],[492,1216,40],[522,1256,2]],1,[]],
 [[[250,860,20],[240,960,44],[256,1060,54],[268,1136,46],[252,1188,24],[226,1206,2]],-1,[[.46,.10,.7]]], [[[596,880,30],[594,1000,64],[572,1090,62],[588,1160,44],[618,1206,2]],1,[]], [[[300,890,20],[290,990,58],[314,1090,68],[318,1170,56],[290,1222,26],[262,1230,2]],-1,[[.50,.10,.8]]], [[[516,890,30],[532,1010,72],[518,1110,72],[540,1190,50],[528,1246,24],[498,1262,2]],-1,[[.54,.08,0]]], [[[372,890,20],[386,1000,66],[366,1100,72],[388,1180,60],[424,1228,30],[456,1236,2]],1,[[.50,.10,.6]]], [[[440,900,20],[454,1010,60],[436,1110,64],[444,1190,52],[420,1250,24],[392,1262,2]],-1,[[.50,.09,.25]]]];
function beardTQ(X){ const b=sp(BE,true).map(bW); f(X,b,C.hair);
  // short uneven hairs break the edge on the cheek
  const e=jag([[446,802],[490,806],[540,792],[588,762],[626,718],[646,658],[652,600]],[16,-9],4,13,.1); f(X,[...e,[660,700],[600,800],[500,830]].map(bW),C.hair);
  if(M){ beardLocks(X); return; } const T=q=>sp(q,true).map(bW), G=(p,v,c,sd,n,a)=>glint(X,p,v,c,sd,n,a,bW);
  hat(X,[[468,806,484,788],[476,808,498,790],[546,792,572,768],[556,790,588,764],[604,752,622,722],[640,682,648,650],[644,690,656,660]],2.6,C.hair);
  inn(X,b,()=>{ soft(X,[[226,800],[300,880],[420,880],[430,980],[400,1080],[260,1080],[220,940]],18,C.hairL,.38); // the lit front
    // the side plane turns away from the sun: its border is a row of long spikes, following the hair
    f(X,[...jag([[446,800],[456,870],[474,930],[470,1000],[484,1080],[478,1160],[484,1280]],[-26,50],9,8,.1),[760,1280],[760,500],[640,500],[634,700],[560,800]].map(bW),C.hairS); });
  beardLocks(X);
  // the chin pushes the beard forward: there the light breaks on it
  G([[238,900],[270,922],[322,938],[372,938],[416,922]],[3,64],C.hairL,3,24,1); G([[250,906],[290,924],[340,932],[380,930]],[2,30],C.hairH,7,18,.7);
  G([[500,966],[560,956],[616,922]],[6,60],C.hairL,31,15,.5);
  for(const p of [[[300,870,.6],[288,920,2.2],[294,980,.5]],[[366,868,.6],[380,930,2.2],[376,990,.5]],[[438,862,.6],[458,930,2.4],[450,1000,.5]],[[552,800,.6],[570,880,2.4],[552,960,.5]],[[640,740,.6],[646,820,2.2],[622,900,.5]]]) li(X,p.map(bW).map((q,i)=>[q[0],q[1],p[i][2]]),'#060407');
  li(X,BE.slice(4,15).map(bW).map(p=>[p[0],p[1],2.4])); }
const mW=p=>{ const q=J(p),k=O.mouth==='shout'?.10:.4; return [lerp(p[0],q[0],k),lerp(p[1],q[1],k),p[2]]; };
function stacheTQ(X){ const near=sp([[320,768,1],[356,762],[400,765],[440,778],[468,802],[484,838],[486,884,1],[468,860],[448,846],[420,832],[384,822],[350,818],[318,816,1]].map(mW),true), far=sp([[320,768,1],[300,764],[280,768],[260,784],[248,810],[240,852,1],[256,836],[272,824],[296,818],[318,816,1]].map(mW),true);
  f(X,near,C.hair); f(X,far,C.hair); if(M) return; inn(X,near,()=>{ f(X,[...jag([[330,800],[380,800],[430,814],[480,860]],[20,-13],5,8,.2),[480,900],[300,840]],C.hairS); }); glint(X,[[338,778],[372,776],[410,784],[440,800]],[14,14],C.hairL,3,14,1); glint(X,[[268,788],[290,778],[308,780]],[-10,14],C.hairL,8,9,1);
  li(X,[[320,768,1],[356,762,2.4],[400,765,2.8],[440,778,2.8],[468,802,2.4],[484,838,1]].map((p,i)=>[...mW(p).slice(0,2),p[2]]),C.ink);  }
// ---- near ear, half under the hair, with the gold ring
function earTQ(X){ const e=sp([[712,650,1],[712,616],[728,586],[754,574],[778,586],[788,618],[782,664],[766,712],[748,748],[730,764],[714,756],[708,730]],true); f(X,e,C.S); if(M) return; inn(X,e,()=>{ fs(X,[[720,640],[728,606],[750,592],[768,604],[770,640],[758,684],[742,712],[728,716],[724,690],[736,664],[734,640]],C.D); fs(X,[[738,640],[752,622],[760,640],[752,676],[738,694],[734,680],[744,660]],C.S); soft(X,[[778,590],[792,620],[782,690],[752,752],[770,690],[780,630]],3,C.refl,.8); });
  li(X,[[712,650,1],[712,616,3],[728,586,4],[754,574,4],[778,586,4.4],[788,618,4.4],[782,664,4.4],[766,712,4.4],[748,748,4.4],[730,764,4],[714,756,3],[708,730,1]]); li(X,[[722,622,1],[738,596,2.6],[760,596,2.6],[770,622,2.4],[766,664,1.6],[752,696,.6]]); }
function ringTQ(X){ const c=[732,788]; const el=(r,s,w,cl)=>{ X.strokeStyle=M?'#fff':cl; X.lineWidth=w; X.beginPath(); X.ellipse(c[0],c[1],r,s,.12,0,TAU); X.stroke(); }; el(19,25,11,C.ink); if(M) return; el(19,25,6,C.au); X.strokeStyle=C.auS; X.lineWidth=6; X.beginPath(); X.ellipse(c[0],c[1],19,25,.12,-.9,1.4); X.stroke(); X.strokeStyle=C.auH; X.lineWidth=3; X.beginPath(); X.ellipse(c[0],c[1],19,25,.12,2.5,3.7); X.stroke(); }
// ---- neck
function neckTQ(X){ const n=sp([[420,820,1],[420,1000],[380,1120],[330,1200,1],[930,1200,1],[860,1110],[828,1000],[820,880],[816,760,1],[700,700,1]],true); f(X,n,C.S); if(M) return; inn(X,n,()=>{ fs(X,[[380,800,1],[640,860],[720,860],[760,800],[840,740,1],[840,860],[790,960],[742,1040],[700,1120],[660,1200,1],[300,1200,1]],C.D); fs(X,[[742,1040],[766,1080],[720,1170],[690,1200],[660,1200],[700,1120]],C.S); soft(X,[[812,900],[830,1000],[870,1110],[840,1110],[806,1010]],6,C.refl,.6); li(X,[[772,820,1],[752,920,3.4],[718,1020,3.6],[672,1130,2.6],[640,1200,1]]); }); li(X,[[816,820,3],[822,900,4],[830,1000,4.4],[862,1110,4.4]]); }
// ---- hair, stage glory: swept back under the crown, a few big heavy waves to the shoulder
const hW=p=>sway(p,.9*Math.pow(clamp((p[1]-600)/560),1.5),0);
const HM=[[852,430,1],[886,520],[910,600],[906,680],[888,744],[902,816],[926,880],[924,950],[900,1010],[880,1060],[800,1060],[760,1020],[764,950],[752,890],[748,830],[772,760],[792,680],[796,620],[770,560],[700,520],[700,430,1]];
const HL=[ // [points, dark side, shine] back to front
 [[[884,560,40],[912,680,96],[900,800,110],[930,920,116],[916,1020,92],[942,1090,48],[990,1126,2]],1,[[.62,.07,0]]],
 [[[762,800,30],[768,880,60],[760,960,60],[772,1030,44],[748,1086,22],[720,1100,2]],-1,[]],
 [[[850,560,50],[868,690,100],[846,800,112],[866,920,122],[852,1030,100],[876,1110,56],[856,1176,26],[822,1192,2]],-1,[[.24,.06,.3],[.56,.07,.4]]],
 [[[780,600,40],[812,700,76],[792,800,88],[808,910,96],[794,1010,80],[814,1080,46],[846,1116,2]],1,[[.55,.08,.3]]]];
function hairBackTQ(X){ const h=sp(HM,true).map(hW); f(X,h,C.hairS);
  // the far side: a little hair behind the temple
  fs(X,[[262,390,1],[240,420],[226,470],[220,520],[222,566],[232,610,1],[252,590],[262,560],[250,520],[256,440]],C.hairS); }
function hairTQ(X){ const d=sp([[248,440],[240,340],[262,250],[330,190],[430,160],[548,150],[666,160],[768,196],[840,260],[872,350],[874,470],[700,470],[500,400],[360,390]],true); f(X,d,C.hair); if(M) return; inn(X,d,()=>{ f(X,[...jag([[520,130],[600,200],[640,300],[640,420]],[-60,20],3,7,.2),[920,480],[920,100]],C.hairS); glint(X,[[300,250],[370,214],[450,200],[540,200]],[6,50],C.hairL,3,20,1); }); }
function hairSideTQ(X){
  const h=sp(HM,true).map(hW); f(X,h,C.hairS); const G=(p,v,c,sd,n,a)=>glint(X,p,v,c,sd,n,a,hW);
  for(const [p,sd,sh] of HL) lockD(X,lockG(p,hW),{side:sd,sh,sd:p[1][0],w:3.4,c:sd>0?css(mix(C.hair,C.hairS,.45)):C.hair});
  // the hair line on the temple: swept back from under the crown over the top of the ear
  const tm=sp([[552,446,1],[572,466],[590,494],[588,512,1],[604,500],[622,520],[632,552],[628,574,1],[642,560],[652,590],[652,622,1],[676,626],[690,594],[716,574],[752,584],[790,630],[812,690],[806,760,1],[838,700],[850,620],[880,560],[872,430,1],[700,400]],true).map(hW); f(X,tm,C.hair); if(M) return;
  inn(X,tm,()=>{ f(X,[...jag([[560,440],[640,476],[720,504],[800,540],[870,600]],[30,24],7,9,.15),[900,400],[600,380]],C.hairS); });
  G([[684,560],[720,540],[768,554],[816,594],[848,640]],[44,54],C.hairL,3,22,1); G([[712,548],[760,552],[806,584]],[20,25],C.hairH,9,15,.55);
  for(const p of [[[566,462,.6],[640,498,2.6],[720,530,3],[784,584,3],[816,650,2.6],[812,740,.6]],[[640,462,.6],[740,498,2.6],[820,556,2.8],[856,630,2.4],[850,700,.6]]]) li(X,p.map(hW).map((q,i)=>[q[0],q[1],p[i][2]]),'#060407');
}
function headTQ(X,o){ const st=O.stage||'glory';
  if(st==='glory') hairTQ(X);
  faceTQ(X); if(!M){ mouthTQ(X); eyesTQ(X); browsTQ(X); noseTQ(X); }
  beardTQ(X); stacheTQ(X); earTQ(X);
  if(st==='glory'){ hairSideTQ(X); ringTQ(X); crown(X,crownTQ); }
  else { domeTQ(X,st==='beast'); if(st==='beast'){ wildFrontTQ(X); wildFaceTQ(X); } else humbleFrontTQ(X); }
}
function kingTQ(o){ return (X,m)=>{ const st=o.stage||'glory', r=o.rot??(st==='humble'?.10:st==='beast'?-.03:.04), H=fn=>{ X.save(); X.translate(530,860); X.rotate(r); X.translate(-530,-860); fn(); X.restore(); }; X.save(); X.translate(o.x??540,o.y??760); X.scale(o.s??.9,o.s??.9); X.translate(-540,-600); M=m; O=o; C=PAL[o.light||'gold'];
  H(()=>{ (st==='glory'?hairBackTQ:st==='beast'?wildBackTQ:humbleBackTQ)(X); neckTQ(X); }); bodyTQ(X); H(()=>headTQ(X,o)); if(!m) gradeK(X,-60,300,1000,1300); X.restore(); M=false; }; }
// one big soft light over the finished figure: warm from the sun side, dark towards the far low corner
function gradeK(X,x0,y0,x1,y1){ X.save(); X.globalCompositeOperation='source-atop'; X.fillStyle=lg(X,x0,y0,x1,y1,[[0,'rgba(12,6,10,0)'],[.45,'rgba(12,6,10,.05)'],[1,'rgba(12,6,10,.55)']]); X.fillRect(-1500,-1500,4500,5000); X.globalCompositeOperation='source-atop'; X.fillStyle=lg(X,x0,y0,x0+560,y0+200,[[0,css(C.rim,.16)],[1,css(C.rim,0)]]); X.fillRect(-1500,-1500,4500,5000); X.restore(); }
// ---- hair without the crown (beast, humble): the same skull, hair swept back from the forehead, long
const wW=p=>sway(p,1.15*Math.pow(clamp((p[1]-430)/1100),1.25),0);
const HAIRLINE=[[246,470,1],[252,430],[262,386],[284,346],[322,322],[374,312],[430,318],[482,336],[524,366],[552,402],[574,420],[606,436],[634,470],[646,520],[654,580,1]];
const DOMEo=[[246,470,1],[226,420],[230,340],[252,262],[300,190],[372,138],[462,108],[572,98],[684,114],[780,164],[850,240],[892,336],[910,446],[908,560],[884,640,1],[700,640,1],[690,590]];
function domeTQ(X,wild){ const q=[...sp(DOMEo),...jag(HAIRLINE,[14,-30],wild?5:3,wild?26:30,.1).reverse()]; f(X,q,C.hair);
  // the outline is broken by loose hair lying back
  const T=wild?[[300,196,40,40,276,160],[430,118,60,30,380,92],[600,98,60,30,552,70],[740,138,50,30,812,122],[846,232,30,60,896,238],[900,370,10,60,940,410]]:[[430,116,46,10,520,84],[610,100,50,10,712,92],[772,158,30,30,852,176],[866,270,14,40,920,318]];
  for(const [x,y,dx,dy,tx,ty] of T) f(X,sp([[x-dx,y+dy,1],[lerp(x,tx,.4)-dx*.2,lerp(y,ty,.5)-4],[tx,ty,1],[lerp(x,tx,.45)+dx*.5,lerp(y,ty,.4)+dy*.3],[x+dx,y+dy*.8,1]],true),C.hair);
  if(M) return;
  inn(X,q,()=>{ // strands run from the hair line over the skull to the back
    soft(X,[[230,420],[240,260],[340,140],[500,110],[560,180],[420,260],[330,340]],22,C.hairL,.35);
    f(X,[...jag([[520,90],[640,180],[720,280],[752,400],[740,560]],[-110,-4],3,12,.1),[960,560],[960,60]],C.hairS);
    f(X,[...jag(HAIRLINE.slice(1,14).map(p=>[p[0],p[1]]),(wild?[30,-74]:[40,-60]),11,21,.12),[600,600],[400,500]],C.hairS);
    glint(X,[[250,290],[288,228],[350,184],[432,160]],u=>[lerp(-14,16,u),-60],C.hairL,3,22,1); glint(X,[[268,268],[326,204],[400,176]],u=>[4,-28],C.hairH,8,15,.65); glint(X,[[494,156],[566,164],[636,196]],[28,-44],C.hairL,23,15,.8);
    for(const p of [[[290,344,.5],[320,250,2.4],[410,180,2.6],[530,146,.5]],[[374,312,.5],[420,240,2.4],[520,190,2.6],[640,176,.5]],[[466,330,.5],[530,270,2.4],[630,236,2.6],[750,262,.5]],[[548,396,.5],[630,340,2.4],[730,350,2.6],[810,440,.5]],[[250,420,.5],[246,330,2],[276,250,2.4],[340,180,.5]]]) li(X,p,'#060407'); });
  if(wild) for(const p of [[[470,110,2.6],[430,70,2],[372,66,.4]],[[700,122,2.6],[764,86,2],[824,96,.4]],[[880,300,2.6],[950,280,2],[992,310,.4]],[[262,236,2.4],[226,190,1.8],[216,150,.4]]]) li(X,p,'#0b090c'); }
// beast: rows of matted locks, broad and pointed like an eagle's feathers, one row over the other
const WB=[[[[840,420,90],[960,740,150],[1000,1080,160],[1050,1400,140],[1130,1690,2]],7,1],[[[760,560,90],[850,860,150],[880,1180,164],[900,1480,140],[950,1770,2]],11,1]];
const WS=[[[[700,640,80],[742,900,130],[748,1180,146],[776,1420,120],[770,1680,2]],5,-1,[[.42,.05,.3]]],[[[800,330,80],[910,560,130],[970,800,140],[1040,1010,110],[1120,1210,2]],21,1,[[.34,.06,.3]]],[[[720,400,80],[806,660,136],[830,930,150],[872,1170,126],[900,1400,2]],9,-1,[[.30,.05,.4],[.56,.05,.3]]],[[[640,440,60],[702,700,110],[700,940,122],[728,1130,100],[716,1330,2]],15,-1,[[.32,.05,.4]]],[[[660,250,70],[756,450,124],[790,680,132],[846,880,106],[904,1070,2]],31,-1,[[.36,.06,.5]]]];
const WF=[[[[330,170,30],[256,290,66],[214,460,84],[196,660,86],[190,820,66],[146,990,2]],3,-1]];
const WX=[[[[560,330,50],[628,460,80],[646,600,86],[640,740,66],[606,900,2]],22,-1,[[.30,.05,.3]]]];
function wildBackTQ(X){ f(X,sp([[600,300],[860,300],[930,560],[980,860],[1010,1100],[1000,1340],[880,1340],[820,1000],[760,900],[700,700]],true).map(wW),C.hairS); for(const [p,s,d] of WB) feather(X,p,wW,{sd:s,side:d,c:C.hairS,shaft:.35}); feather(X,WF[0][0],wW,{sd:3,side:-1,c:C.hairS,shaft:.5}); }
function wildFrontTQ(X){ for(const [p,s,d,sh] of WS) feather(X,p,wW,{sd:s,side:d,sh,shaft:.7,c:d>0?css(mix(C.hair,C.hairS,.5)):C.hair}); }
// loose locks over the face: one between the eyes made of three strands, one at the temple
function wildFaceTQ(X){ const [p,s,d,sh]=WX[0]; feather(X,p,wW,{sd:s,side:d,shaft:.6,sh}); for(const q of [[[430,316,30],[372,380,40],[344,470,34],[338,560,24],[318,650,2]],[[452,322,30],[410,400,34],[392,490,24],[356,590,2]],[[470,330,24],[452,410,24],[462,480,16],[442,560,2]]].slice(0,3)) lockD(X,lockG(q,wW),{side:-1,sd:q[0][0],w:2.4,core:0}); }
// humble: the same length, but combed back behind the ear by the wind, a few grey strands
const HB=[[[850,420,60],[920,640,110],[920,860,124],[960,1080,120],[1010,1290,84],[1040,1420,40],[1110,1500,2]],[[790,560,60],[866,800,116],[866,1020,124],[906,1230,104],[926,1390,56],[990,1500,2]]];
const HS=[[[[760,780,30],[776,920,66],[768,1060,70],[800,1210,52],[850,1310,2]],0],[[[820,480,50],[874,660,100],[850,820,110],[884,980,116],[880,1140,96],[930,1290,50],[1000,1370,2]],0],[[[780,560,40],[816,700,74],[796,820,86],[820,950,92],[814,1090,80],[856,1220,42],[910,1290,2]],0]];
const GREY=[[[562,398,2],[660,404,30],[780,470,36],[850,590,38],[846,740,36],[886,890,34],[886,1040,24],[936,1200,2]],[[640,468,2],[712,510,14],[780,570,18],[800,680,18],[784,800,14],[806,920,2]]];
const GREYS=[[[690,402,2],[590,424,28],[470,480,36],[360,570,38],[330,710,36],[340,860,34],[290,1010,26],[280,1140,2]],[[640,470,2],[560,506,14],[470,540,18],[420,640,18],[424,760,14],[400,900,2]]];
// a lock that has gone grey: the same drawing, only the tone is lighter
const greyLock=(X,p,mp)=>{ const G=lockG(p,mp),a='#a8a19f'; f(X,G.body,css(mix(C.hair,a,.30))); if(M) return; inn(X,G.body,()=>{ f(X,band(G,1.2,.15,0,1),css(mix(C.hair,a,.10))); for(const u of [.2,.36,.55,.72]) sheen(X,G,u,.13,css(mix(C.hair,'#d2cbc8',.55)),u*31,5,-.9,.5,.9); }); const n=G.L.length-1,E=q=>li(X,q.filter((_,i)=>i%3===0||i===n).map((v,i,A)=>[v[0],v[1],2.6*clamp(i/(A.length-1)/.2)]),'#060407'); E(G.L); E(G.R); };
function humbleBackTQ(X){ f(X,sp([[600,300],[860,300],[930,560],[950,860],[960,1060],[900,1160],[820,1100],[780,960],[760,860],[700,700]],true).map(wW),C.hairS); HB.forEach((p,i)=>lockD(X,lockG(p,wW),{side:1,sd:i+3,c:C.hairS,w:3.2})); f(X,sp([[262,380,1],[240,420],[228,470],[224,520],[230,580,1],[246,560],[254,520],[250,450]],true),C.hairS); }
function humbleFrontTQ(X){ HS.forEach(([p],i)=>lockD(X,lockG(p,wW),{side:-1,sd:i*3+2,sh:[[.34,.06,.4],[.66,.05,.3]]}));
  const tm=sp([[540,380,1],[574,420],[606,436],[628,470],[622,500,1],[640,516],[650,560],[652,622,1],[676,626],[690,594],[716,574],[752,584],[790,630],[812,690],[806,760,1],[838,700],[860,620],[900,560],[890,360,1],[700,300]],true).map(wW); f(X,tm,C.hair); if(M) return;
  inn(X,tm,()=>{ f(X,[...jag([[540,400],[640,430],[740,470],[820,520],[880,600]],[34,26],7,10,.15),[920,400],[700,300],[560,330]],C.hairS); });
  const G=(p,v,c,sd,n,a)=>glint(X,p,v,c,sd,n,a,wW); G([[676,556],[720,528],[772,540],[820,584],[852,640]],[44,54],C.hairL,3,22,1); G([[708,538],[762,540],[810,576]],[20,25],C.hairH,9,15,.55);
  for(const p of [[[560,420,.6],[650,470,2.6],[730,516,3],[790,576,3],[818,650,2.6],[812,740,.6]],[[600,390,.6],[740,450,2.6],[830,540,2.8],[862,630,2.4],[856,700,.6]]]) li(X,p.map(wW).map((q,i)=>[q[0],q[1],p[i][2]]),'#060407');
  // grey strands
  for(const p of GREY) greyLock(X,p,wW);
  for(const q of [[[400,312,16],[350,370,22],[336,440,16],[352,520,2]],[[424,314,14],[388,380,18],[384,450,11],[406,506,2]]]) lockD(X,lockG(q,wW),{side:-1,sd:q[0][0],w:2.2,core:0}); }
// beards of the later years
const BLb=[ // beast: longer, tangled, every lock its own way
 [[[640,880,50],[668,1010,86],[676,1130,84],[700,1230,50],[756,1310,2]],1,3],[[[290,900,40],[262,1020,78],[250,1130,80],[226,1230,50],[180,1300,2]],-1,5],[[[560,940,50],[590,1080,96],[596,1220,90],[610,1320,54],[640,1420,2]],1,7],[[[244,820,24],[212,920,50],[196,1020,54],[170,1100,34],[126,1140,2]],-1,9],
 [[[360,900,40],[350,1050,92],[352,1190,96],[334,1310,62],[312,1420,2]],-1,11],[[[490,900,40],[500,1050,92],[506,1200,98],[500,1340,66],[520,1470,2]],1,13],[[[424,890,30],[430,1030,70],[424,1160,76],[430,1290,50],[408,1400,2]],-1,15]];
const BLh=[ // humble: combed by the wind to the side
 [[[640,880,40],[670,1000,66],[690,1110,62],[750,1200,40],[830,1240,2]],1],[[[560,940,40],[590,1070,74],[620,1180,68],[690,1280,44],[770,1320,2]],1],[[[250,840,20],[240,950,46],[270,1060,54],[310,1160,44],[380,1230,2]],-1],[[[300,890,20],[296,1000,58],[336,1110,66],[380,1220,50],[460,1290,2]],-1],[[[480,890,30],[510,1030,72],[530,1150,74],[600,1270,50],[684,1330,2]],-1],[[[380,880,20],[390,1010,66],[424,1130,72],[480,1250,52],[566,1330,2]],-1]];
function beardLocks(X){ if(O.stage==='beast'){ for(const [p,s,d] of BLb) feather(X,p,bW,{sd:d,side:s,shaft:.4,c:p[0][0]>520?css(mix(C.hair,C.hairS,.5)):C.hair}); if(M) return; // grass that got caught
    for(const [a,b,c,w,g] of [[[290,940],[330,986],[372,1000],7,0],[[372,1070],[340,1110],[336,1176],7,1],[[470,960],[520,990],[552,1052],7,1],[[430,1180],[470,1204],[486,1270],7,0]]){ const q=[a,b,c].map(bW); li(X,q.map((p,i)=>[p[0]+1,p[1]+3,[1,w+3,.5][i]]),'#0a0a08'); li(X,q.map((p,i)=>[p[0],p[1],[1,w,.4][i]]),g?'#6e6a34':'#8d8246'); } return; }
  if(O.stage==='humble'){ for(const [p,s] of BLh) lockD(X,lockG(p,bW),{side:s,sd:p[0][0],sh:[[.5,.08,.4]],c:p[0][0]>520?css(mix(C.hair,C.hairS,.5)):C.hair}); if(!M) for(const p of [[[338,868,1],[330,960,8],[356,1060,10],[396,1170,8],[470,1262,1]],[[430,862,1],[456,980,7],[472,1090,8],[528,1200,1]]]){ const q=p.map(bW).map((v,i)=>[v[0],v[1],p[i][2]]); li(X,q,css(mix(C.hair,'#a39c9a',.30))); li(X,q.map(v=>[v[0]-1,v[1],v[2]*.32]),css(mix(C.hair,'#c5bebc',.5))); } return; }
  for(const [p,sd,sh] of BL){ const k=p[0][0]; lockD(X,lockG(p,bW),{c:k>480?css(mix(C.hair,C.hairS,.6)):C.hair,side:sd,sh,sd:k,w:3}); } }
// ---- shoulders. glory: lapis robe, broad gold collar, heavy gold fringe over his left shoulder, lion clasp. beast: rags of the same robe. humble: plain wool
const TORSO=[[340,1080,1],[250,1128],[140,1180],[60,1268],[10,1400],[-30,1600],[-60,1950,1],[1290,1950,1],[1262,1600],[1226,1400],[1160,1280],[1050,1200],[920,1150],[820,1080,1],[600,1160]];
function folds(X,D,dk,w=3.2){ for(const p of D){ fs(X,p,dk); const n=Math.floor(p.length/2); li(X,p.slice(0,n+1).map((q,i,A)=>[q[0],q[1],i===0?.6:i===A.length-1?.6:w])); } }
function lionClasp(X,x,y,r){ const el=(a,b,cx,cy,n=20)=>Array.from({length:n},(_,i)=>[x+cx*r+Math.cos(i/n*TAU)*a*r,y+cy*r+Math.sin(i/n*TAU)*b*r]);
  f(X,Array.from({length:36},(_,i)=>{ const a=i/36*TAU,k=r*(i%3===0?1.12:.96); return [x+Math.cos(a)*k,y+Math.sin(a)*k]; }),M?0:C.ink); if(M) return;
  for(let i=0;i<13;i++){ const a=i/13*TAU+.2,b=a+.24,l=Math.cos(a+2.4)>0; fs(X,[[x+Math.cos(a-.26)*r*.55,y+Math.sin(a-.26)*r*.55],[x+Math.cos(a-.1)*r*.86,y+Math.sin(a-.1)*r*.86],[x+Math.cos(b)*r*1.04,y+Math.sin(b)*r*1.04,1],[x+Math.cos(a+.3)*r*.8,y+Math.sin(a+.3)*r*.8],[x+Math.cos(a+.28)*r*.5,y+Math.sin(a+.28)*r*.5]],l?C.au:C.auS); }
  f(X,el(.60,.64,0,.02),C.auD); f(X,el(.56,.60,-.02,0),C.au); inn(X,el(.56,.60,-.02,0),()=>{ fs(X,[[x+r*.08,y-r*.7],[x+r*.16,y],[x+r*.05,y+r*.7],[x+r*.8,y+r*.7],[x+r*.8,y-r*.7]],C.auS); fs(X,[[x-r*.46,y-r*.40],[x-r*.2,y-r*.5],[x-r*.12,y-r*.2],[x-r*.40,y-r*.12]],C.auL); });
  for(const s of [-1,1]){ fs(X,[[x+s*r*.12,y-r*.02,1],[x+s*r*.24,y-r*.16],[x+s*r*.42,y-r*.14,1],[x+s*r*.28,y-r*.0]],C.auD); f(X,el(.12,.11,s*.44,-.44,10),C.auD); }
  fs(X,[[x-r*.14,y+r*.10,1],[x+r*.14,y+r*.10,1],[x,y+r*.26,1]],C.auD); li(X,[[x,y+r*.24,2.4],[x,y+r*.36,2],[x-r*.2,y+r*.42,.6]],C.auD); li(X,[[x,y+r*.36,2],[x+r*.2,y+r*.42,.6]],C.auD); f(X,el(.10,.06,-.3,-.34,10),C.auH); }
function fringe(X,path,len,n,a0=0){ const q=sp(path),N=q.length-1,at=u=>q[Math.round(clamp(u)*N)], T=i=>{ const u=(i+.5)/n,b=at(u),k=len*(.86+.26*rnd(i*1.7+a0)),w=(Math.hypot(at(1)[0]-at(0)[0],at(1)[1]-at(0)[1])/n)*(.78+.3*rnd(i*2.9)),lean=-8+10*rnd(i*3.3)+(O.wind??.5)*6*Math.sin((O.t||0)*TAU-i*.35); return [[b[0]-w*.45,b[1]-6],[b[0]-w*.55+lean*.3,b[1]+k*.5],[b[0]-w*.62+lean,b[1]+k*.96],[b[0]+lean,b[1]+k*1.02],[b[0]+w*.62+lean,b[1]+k*.95],[b[0]+w*.55+lean*.3,b[1]+k*.5],[b[0]+w*.45,b[1]-6]]; };
  for(let i=0;i<n;i++){ const t=sp(T(i),true),u=i/n; f(X,t,u<.30?C.auS:u<.62?css(mix(C.au,C.auS,.55)):C.au); if(M) continue; inn(X,t,()=>{ const p=T(i); f(X,[p[6],[p[5][0]+3,p[5][1]],[p[4][0]+3,p[4][1]+9],[p[3][0]+2,p[3][1]+9],[(p[1][0]+p[5][0])/2+3,p[1][1]],[(p[0][0]+p[6][0])/2+2,p[0][1]]],C.auD); if(u>.5) f(X,[p[0],[p[0][0]+5,p[0][1]],[p[1][0]+6,p[1][1]],[p[2][0]+5,p[2][1]],p[2],p[1]],C.auL); }); li(X,[...t.filter((_,j)=>j%6===0)].map(p=>[p[0],p[1],2.2])); } }
function bodyTQ(X){ const st=O.stage||'glory', b=sp(TORSO,true);
  if(st==='glory'){ f(X,b,C.robe); if(M) return;
    inn(X,b,()=>{ f(X,[...jag([[540,1100],[620,1300],[590,1460],[650,1640],[620,1950]],[-70,60],5,7,.1),[1340,1950],[1340,1100]],C.robeS);
      folds(X,[[[150,1186,1],[182,1330],[128,1500],[146,1700],[100,1950,1],[40,1950,1],[64,1600],[92,1400]],[[318,1330,1],[352,1500],[314,1700],[336,1950,1],[250,1950,1],[262,1650]]],C.robeS); folds(X,[[[470,1346,1],[486,1500],[440,1700],[470,1950,1],[380,1950,1],[408,1640]]],C.robeS);
      soft(X,[[60,1268],[160,1190],[250,1140],[280,1180],[150,1280],[90,1420],[40,1600],[0,1600]],12,C.robeL,.75); soft(X,[[190,1300],[250,1290],[270,1420],[230,1600],[200,1500]],12,C.robeL,.35); });
    // the shawl: a woven gold border with fringe, from the shoulder down across the chest
    const up=[[1140,1262],[1040,1300],[900,1380],[740,1470],[560,1540],[380,1580],[180,1590]], lo=up.map(([x,y])=>[x+16,y+58]);
    inn(X,b,()=>{ soft(X,[...lo.map(([x,y])=>[x+10,y+60]),...lo.slice().reverse().map(([x,y])=>[x+20,y+190])],12,C.robeD,.8); fringe(X,lo.slice().reverse(),128,38); f(X,sp([...up.map((p,i)=>i===0||i===up.length-1?[...p,1]:p),...lo.slice().reverse().map((p,i)=>i===0||i===up.length-1?[...p,1]:p)],true),C.au);
      const U=sp(up),L=sp(lo),n=U.length-1,seg=(a,b,v0,v1)=>[[lerp(U[a][0],L[a][0],v0),lerp(U[a][1],L[a][1],v0)],[lerp(U[b][0],L[b][0],v0),lerp(U[b][1],L[b][1],v0)],[lerp(U[b][0],L[b][0],v1),lerp(U[b][1],L[b][1],v1)],[lerp(U[a][0],L[a][0],v1),lerp(U[a][1],L[a][1],v1)]];
      for(let i=0;i<n;i++) f(X,seg(i,i+1,0,1),i<n*.34?C.auS:i<n*.55?css(mix(C.au,C.auS,.5)):C.au); for(let i=1;i<n-1;i+=3) f(X,seg(i,i+1,.30,.72),i<n*.5?C.robeD:C.robe); for(const [q,w] of [[U,4],[L,4]]) li(X,q.filter((_,i)=>i%5===0).map(p=>[p[0],p[1],w])); li(X,U.slice(Math.round(n*.45)).filter((_,i)=>i%5===0).map(p=>[p[0]+2,p[1]+6,2.4]),C.auL); });
    collarTQ(X); lionClasp(X,1000,1292,54); return; }
  if(st==='beast'){ const sk=sp([[360,1080,1],[270,1140],[150,1200],[80,1290],[40,1430],[10,1640],[0,1950,1],[1230,1950,1],[1210,1640],[1184,1420],[1130,1310],[1030,1226],[920,1160],[820,1080,1],[600,1160]],true); f(X,sk,C.skin); if(!M) inn(X,sk,()=>{ f(X,[...jag([[420,1100],[470,1260],[430,1420],[520,1600],[500,1950]],[-40,40],5,8,.1),[1300,1950],[1300,1100]],C.S); fs(X,[[760,1100,1],[860,1240],[1010,1330],[1070,1500],[1040,1700],[1080,1950,1],[960,1950,1],[930,1640],[860,1440],[700,1340],[560,1240],[520,1120,1]],C.D); soft(X,[[1180,1360],[1210,1500],[1230,1900],[1190,1900],[1170,1500]],8,C.refl,.6); soft(X,[[120,1240],[240,1170],[260,1210],[150,1300],[90,1500],[60,1500]],10,C.hi,.5);
        li(X,[[340,1200,.6],[430,1246,3.4],[560,1262,3],[640,1244,.6]]); li(X,[[700,1244,.6],[830,1236,3],[960,1270,3],[1050,1330,.6]]); for(let i=0;i<40;i++){ const x=120+1000*rnd(i*1.9),y=1220+300*rnd(i*3.7),r=2+5*rnd(i*5.1); f(X,Array.from({length:6},(_,k)=>[x+Math.cos(k/6*TAU)*r*(.6+.8*rnd(i+k))*1.4,y+Math.sin(k/6*TAU)*r*(.6+.8*rnd(i+k+.5))]),css('#2c2018',.5)); } });
    // what is left of the blue robe hangs from his right shoulder
    const top=[[196,1150],[270,1240],[400,1340],[560,1420],[760,1480],[940,1570],[1120,1600],[1260,1590]], q=[...jag(top,[14,-30],3,24,.1),[1330,1950],[-80,1950],[-40,1620],[10,1420],[60,1280],[130,1186]]; f(X,q,C.robe); if(M) return; inn(X,q,()=>{ f(X,[...jag([[330,1290],[400,1480],[350,1660],[420,1950]],[-50,50],8,6,.1),[1400,1950],[1400,1200]],C.robeS); folds(X,[[[180,1190,1],[230,1380],[170,1560],[200,1950,1],[120,1950,1],[130,1500]],[[560,1430,1],[590,1600],[540,1950,1],[460,1950,1],[510,1640]],[[860,1530,1],[880,1700],[830,1950,1],[740,1950,1],[800,1700]]],C.robeD); soft(X,[[60,1290],[140,1190],[190,1180],[170,1300],[90,1480],[20,1600]],10,C.robeL,.5); for(let i=0;i<30;i++) soft(X,[[80+1000*rnd(i),1500+300*rnd(i+.3)],[110+1000*rnd(i),1510+300*rnd(i+.3)],[90+1000*rnd(i),1530+300*rnd(i+.3)]],8,'#2a2118',.6); });
    li(X,q.slice(0,48).filter((_,i)=>i%2===0).map(p=>[p[0],p[1],3])); const g=[[300,1262],[360,1312],[430,1356],[500,1392]]; fringe(X,g,96,9,5); li(X,g.map(([x,y])=>[x,y-2,22]),C.ink); li(X,g.map(([x,y])=>[x,y-2,15]),C.auS); li(X,g.slice(0,3).map(([x,y])=>[x,y-5,5]),C.au); return; }
  // humble: undyed wool, a plain cloak
  const w={gold:['#8a7256','#4a3830','#2c2023','#b89a74'],storm:['#77726e','#484650','#2b2a34','#9a958e'],dawn:['#a48c70','#634c44','#3a2b30','#d8bd98']}[O.light||'gold']; f(X,b,w[0]); if(M) return;
  inn(X,b,()=>{ f(X,[...jag([[540,1100],[600,1300],[560,1480],[620,1640],[600,1950]],[-60,60],5,7,.1),[1340,1950],[1340,1100]],w[1]); folds(X,[[[150,1186,1],[200,1340],[150,1520],[170,1950,1],[70,1950,1],[96,1500]],[[340,1240,1],[380,1420],[340,1640],[380,1950,1],[290,1950,1],[290,1600]]],w[1]); folds(X,[[[720,1230,1],[770,1400],[730,1620],[790,1950,1],[680,1950,1],[680,1600]],[[1000,1200,1],[1060,1380],[1030,1620],[1090,1950,1],[960,1950,1],[960,1580]]],w[2]); soft(X,[[60,1268],[160,1190],[250,1140],[290,1180],[170,1290],[100,1440],[40,1600],[0,1600]],12,w[3],.7);
    // the neck opening, a rough folded edge
    fs(X,[[330,1070,1],[400,1190],[500,1270],[600,1290],[720,1230],[830,1070,1]],C.S); fs(X,[[330,1070,1],[450,1150],[620,1200],[760,1130],[830,1070,1]],C.D); });
  const nk=[[300,1090],[350,1190],[460,1290],[590,1318],[740,1262],[860,1090]]; li(X,nk.map(([x,y])=>[x,y,44])); li(X,nk.map(([x,y])=>[x,y,36]),w[0]); li(X,nk.slice(2).map(([x,y],i)=>[x,y,i?36:4]),w[1]); li(X,nk.slice(0,3).map(([x,y])=>[x-6,y-8,6]),w[3]); hat(X,[[330,1140,352,1120],[380,1216,398,1192],[450,1272,462,1246],[540,1304,544,1276],[640,1298,630,1270],[740,1254,722,1230]],2.6,w[2]); }
function collarTQ(X){ const O1=[[250,1130],[232,1180],[290,1262],[400,1322],[540,1340],[700,1306],[840,1236],[910,1160]],I1=[[322,1086],[340,1120],[390,1160],[460,1194],[600,1196],[690,1170],[770,1134],[846,1094]], o=sp(O1),i=sp(I1),n=o.length-1,at=(u,v)=>{ const a=o[Math.round(clamp(u)*n)],c=i[Math.round(clamp(u)*n)]; return [lerp(c[0],a[0],v),lerp(c[1],a[1],v)]; }, co=[...o,...i.slice().reverse()];
  soft(X,o.map(([x,y])=>[x+14,y+26]).concat(i.slice().reverse()),12,C.robeD,.75); f(X,co,C.au); inn(X,co,()=>{ f(X,[...jag([[500,1100],[540,1240],[520,1360]],[-26,20],3,5,.1),[960,1360],[960,1060]],C.auS); soft(X,[[640,1060],[700,1260],[660,1360],[960,1300],[960,1060]],8,C.auD,.75); });
  // three rows: beads, lapis plates, a rolled edge
  const row=(v0,v1,n,fn)=>{ for(let k=0;k<n;k++){ const a=k/n,b=(k+1)/n,e=.10/n; fn(k,[at(a+e,v0),at(b-e,v0),at(b-e,v1),at(a+e,v1)],(a+b)/2); } };
  row(.38,.72,26,(k,q,u)=>{ f(X,q.map(([x,y])=>[x+1,y+3]),C.auD); f(X,q,u<.45?C.st:C.stD); if(u<.42) f(X,[q[0],q[1],[lerp(q[1][0],q[2][0],.3),lerp(q[1][1],q[2][1],.3)],[lerp(q[0][0],q[3][0],.3),lerp(q[0][1],q[3][1],.3)]],C.stL); });
  row(.10,.28,44,(k,q,u)=>{ const x=(q[0][0]+q[2][0])/2,y=(q[0][1]+q[2][1])/2,r=5.6; X.fillStyle=C.auD; X.beginPath(); X.arc(x+1,y+2,r+1.4,0,TAU); X.fill(); X.fillStyle=u<.48?C.auL:C.au; X.beginPath(); X.arc(x,y,r-.6,0,TAU); X.fill(); });
  for(const [v,w] of [[.33,2.4],[.78,2.6]]) li(X,Array.from({length:19},(_,j)=>[...at(j/18,v),w]),C.auD); li(X,Array.from({length:19},(_,j)=>[...at(j/18*.46,.88),j?j<18?6:0:0]),C.auH); li(X,O1.map(p=>[p[0],p[1],4.4])); li(X,I1.map(p=>[p[0],p[1],3.4])); }
// ================= profile, facing right =================
// the jaw turns round the joint in front of the ear
const jawS=()=>O.mouth==='shout'?.25*(O.op??1):O.mouth==='grit'?.045:0;
const JS=p=>{ const a=jawS()*sm(clamp((p[1]-806+Math.max(0,760-p[0])*.12)/34)); if(!a) return p; const c=Math.cos(a),s=Math.sin(a),x=p[0]-505,y=p[1]-700; return [505+x*c-y*s,700+x*s+y*c,p[2],p[3]]; };
const SF=[[600,280],[748,290],[776,336],[794,392],[806,446],[815,488],[813,514],[800,540],[797,556],[806,580],[824,612],[840,640],[851,668],[868,700],[879,718],[879,731],[866,743],[842,750],[824,752,1],[822,768],[830,786],[836,800],[828,808,1]];
const SL=[[820,814,1],[832,822],[832,836],[816,850],[808,862],[816,888],[818,918],[802,944],[768,956],[700,942],[620,906],[560,862],[528,816]];
const faceS=()=>{ const sh=O.mouth==='shout'||O.mouth==='grit', c=sh?[[O.mouth==='shout'?742:752,826,1]]:[]; return [...sp(SF),...c.map(p=>[p[0],p[1]+(O.mouth==='shout'?14:4)]),...sp(SL.map(JS)),[500,760],[440,700],[440,300]]; };
const EYS={
 calm:{W:[[712,598,1],[732,583],[756,574],[778,574,1],[785,587],[780,602,1],[756,608],[730,605]],U:[[699,604,1],[716,587],[740,572],[766,564],[790,563],[797,572,1],[778,574],[754,580],[732,590],[714,603]],L:[[722,607,.6],[750,612,2.2],[776,608,2.4],[785,601,.8]],F:[[718,574,.5],[744,559,2],[776,551,1.8],[790,551,.5]],I:[773,589,8.5,24]},
 angry:{W:[[712,599,1],[732,587],[756,581],[779,585,1],[785,593],[780,605,1],[756,611],[730,608]],U:[[699,603,1],[718,586],[744,573],[770,571],[794,578],[798,588,1],[779,587],[756,585],[732,593],[715,604]],L:[[722,610,.8],[750,615,2.6],[776,611,2.6],[785,604,.8]],F:[[712,574,.5],[736,562,2],[762,559,.6]],I:[772,594,8,22]},
 wild:{W:[[708,598,1],[726,566],[752,549],[778,547,1],[789,576],[782,612,1],[754,626],[726,617]],U:[[696,602,1],[712,570],[738,546],[766,535],[792,536],[797,547,1],[778,549],[754,555],[730,572],[712,602]],L:[[718,618,.8],[750,630,3],[776,620,2.8],[786,606,.8]],F:[[708,552,.5],[738,528,2],[772,520,1.8]],I:[776,582,6.5,18],pin:.30},
 tears:{W:[[712,599,1],[730,582],[756,571],[778,571,1],[786,587],[781,605,1],[756,612],[730,608]],U:[[699,605,1],[715,586],[740,570],[766,561],[790,560],[797,569,1],[778,572],[754,577],[732,589],[714,604]],L:[[722,611,.6],[750,616,2.2],[776,612,2.4],[785,604,.8]],F:[[718,571,.5],[744,555,2],[776,547,1.8],[790,547,.5]],I:[773,589,9,25]},
};
const bs=p=>{ const k=browK(),u=clamp((816-p[0])/126),g=clamp((575-p[1])/36); return [p[0]+(k>0?4*k*(1-u):0)*g,p[1]+g*(k>0?lerp(18,-8,u)*k:lerp(17,-8,u)*k),p[2],p[3]]; };
function faceSide(X){ const q=faceS(), cr0=!O.stage||O.stage==='glory';
  if(O.mouth==='shout'||O.mouth==='grit') mouthIn(X); f(X,q,C.skin); if(M) return;
  inn(X,q,()=>{
    soft(X,[[600,240],[820,240],[830,cr0?470:420],[780,cr0?450:380],[700,470],[640,520],[600,520]],12,C.red,.34); air(X,748,664,92,C.hi,.36,1,.8,.6); air(X,838,680,40,C.hi,.4,.7,1.3,-.4); air(X,770,cr0?476:420,60,C.hi,.3,1,.7);
    soft(X,[[660,520],[676,600],[700,640],[690,690],[640,740],[600,760],[600,520]],10,C.red,.4);
    // the shade plane: temple, behind the eye, round the cheek bone, down into the beard
    fs(X,[...(cr0?[[860,350,1],[860,452,1],[812,452],[770,450],[724,456],[684,474,1]]:[[640,250,1],[700,360,1],[690,420],[676,470,1]]),[676,510],[684,546],[676,576],[684,606],[704,632,1],[698,664],[672,694],[644,720],[624,744],[616,790,1],[560,1000],[380,900],[380,300,1]],C.S);
    // socket under the brow, dark at the root of the nose
    fs(X,[[826,520,1],[800,506],[760,498],[716,494],[686,512],[690,560,1],[712,566],[744,552],[776,546],[794,556],[790,574,1],[796,590],[806,584],[800,560]].map(bs),C.S); fs(X,[[812,524,1],[798,528],[784,540],[788,556],[796,574,1],[797,552],[804,538]].map(bs),C.D);
    // the nose: wing, underside, the shadow it throws
    fs(X,[[884,728,1],[862,730],[846,724],[838,708,1],[826,702],[814,712],[808,732],[800,752,1],[830,760],[870,752]],C.S); fs(X,[[838,706,1],[832,686],[818,672],[806,680],[798,704],[790,736],[784,760,1],[800,752],[810,732],[816,712],[826,704]],css(C.S,.85));
    // darker inside the shade
    soft(X,[[460,300],[650,440],[640,560],[660,640],[620,720],[560,800],[440,800]],7,C.D,.72); fs(X,[[600,650,1],[640,668],[668,700],[676,724,1],[650,736],[620,760],[590,760,1]],css(C.D,.8)); if(cr0) fs(X,[[860,350,1],[860,428,1],[810,426],[760,424],[700,436],[660,456,1],[600,350,1]],css(C.D,.75));
    if(eyeKey()==='wild') f(X,[...jag([[700,606],[722,634],[754,644],[786,630]],[-2,24],5,10,.1),[806,560],[790,520],[740,512],[700,546]].map(bs),css(C.D,.62));
    if(O.stage==='beast'){ fs(X,[[704,640,1],[690,680],[670,716],[660,756],[680,770,1],[700,730],[714,690]],css(C.D,.5)); X.save(); X.globalAlpha=.5; for(let i=0;i<14;i++){ const x=716+70*rnd(i),y=634+60*rnd(i+.4),l=20+40*rnd(i+.7); li(X,[[x,y,1],[x-l*.4,y+l*.4,3+4*rnd(i+.2)],[x-l*.9,y+l*.8,.5]],'rgba(74,47,30,.4)'); } X.restore(); }
    softl(X,[[684,546],[676,576],[684,606],[704,632],[698,664],[672,694],[644,720]],6,2.5,C.Sred,.6); soft(X,[[600,600],[630,610],[650,650],[640,680],[600,700]],7,C.refl,.4);
    fs(X,[[812,600,1],[824,616],[836,640],[844,662,1],[832,650],[820,628]],C.hi); fs(X,[[868,706,1],[874,718],[868,726,1],[862,716]],C.hi);
    fs(X,[[726,612,1],[752,619],[780,612,1],[760,628],[738,624]],css(C.S,.7));
    if(O.mouth!=='shout') fs(X,[[800,856,1],[830,846],[840,870],[800,880]].map(JS),C.S);
  });
  li(X,[[812,524,.8],[800,541,2.6],[797,556,3],[806,580,3],[824,612,3],[840,640,3.4],[851,668,3],[868,700,3.4],[880,718,4.4],[880,731,4],[866,744,3.4],[842,751,2.4],[824,753,1]]); li(X,[[833,698,.4],[815,706,2.4],[808,726,3.2],[815,744,3],[828,750,.8]]); fs(X,[[834,748,1],[842,737],[858,736],[866,740,1],[852,746]],C.ink); }
function mouthIn(X){ const g=O.mouth==='grit', b=g?[[748,830,1],[790,806],[826,804,1],[822,824],[816,834],...[[822,824,1],[790,836]].map(JS)]:[[738,838,1],[780,806],[830,800,1],[818,830],[800,870],...[[812,836,1],[770,846]].map(JS)]; const q=sp(b,true); f(X,q,'#17070a'); if(M) return; inn(X,q,()=>{ if(!g) fs(X,[[750,850,1],[790,824],[806,838],[800,880],[760,900]].map(JS),'#8a3a30');
    fs(X,g?[[750,828,1],[790,812],[830,806,1],[826,824],[790,828]]:[[752,836,1],[790,814],[832,802,1],[828,826],[800,832],[776,840]],'#d6c19e'); fs(X,(g?[[752,836,1],[790,836],[824,828],[820,814,1],[780,824]]:[[770,848,1],[800,838],[818,830],[820,818,1],[790,826]]).map(JS),'#a68a70'); if(g) li(X,[[752,832,2],[790,829,2.6],[826,824,2.4]],'#3a1a18'); for(const x of [778,796,812]) li(X,[[x,800,1.4],[x,g?826:830,.8]],'#6f5242'); }); }
function eyeSide(X){ const k=eyeKey(); if(k==='closed'){ fs(X,[[704,594,1],[724,574],[752,563],[780,566],[790,586,1],[778,606],[750,612],[722,606]],css(mix(C.S,C.skin,.45))); li(X,[[704,593,1],[724,606,6],[752,614,8],[776,610,7],[790,600,1.2]]); hat(X,[[776,611,786,620],[762,614,770,626],[744,613,748,624]],3,C.ink); li(X,[[720,572,.5],[750,556,2.2],[784,554,.8]]); return; }
  const E=EYS[k], I=[...E.I]; I[0]+=(O.jx||0)*.5; I[1]+=O.jy||0; const w=sp(E.W,true); f(X,w,C.white); inn(X,w,()=>{ X.fillStyle=lg(X,704,0,792,0,[[0,css(C.whiteS,1)],[.45,css(C.whiteS,.5)],[.8,css(C.whiteS,0)]]); X.fillRect(690,500,120,150); iris(X,I,{stage:O.stage,pin:E.pin}); X.save(); X.translate(0,13); f(X,sp(E.U,true),css(C.D,.62)); X.restore(); X.save(); X.translate(0,6); f(X,sp(E.U,true),css(C.ink,.6)); X.restore(); X.fillStyle='#fffaf0'; X.beginPath(); X.ellipse(I[0]+2,I[1]-I[3]*.10,2.6,4.6,0,0,TAU); X.fill(); });
  const e=E.W; li(X,[[e[3][0],e[3][1],1.6],[e[4][0]+1,e[4][1],2],[e[5][0],e[5][1],1.4]]); li(X,E.L); fs(X,E.U,C.ink); li(X,E.F);
  if(k==='tears'){ const G=lockG([[768,612,10],[764,636,7],[752,664,6],[744,700,7],[730,730,9],[726,752,6]]); X.save(); X.globalAlpha=.28; f(X,G.body,'#fff6e6'); X.restore(); li(X,G.L.filter((_,i)=>i%4===0).map((p,i)=>[p[0],p[1],i%3?1.6:.5]),'#fff6e6'); li(X,G.R.filter((_,i)=>i%4===0).map(p=>[p[0],p[1],1.4]),css(C.S,.8)); li(X,[[724,609,.6],[750,613,4],[776,609,4],[784,602,.6]],'#fff4e2'); glow(X,770,608,16,'#fff2d8',.5,'screen'); } }
function browSide(X){ if(M) return; const hb=css(mix(C.hair,C.S,.08)), B=[[818,540,1],[812,512],[806,498,1],[800,503,1],[793,491,1],[764,483],[724,479],[680,504,1],[700,500],[728,500],[762,509],[790,523],[797,519,1],[806,537,1]].map(bs); fs(X,B,hb); fs(X,[[818,540,1],[806,518],[770,502],[726,490],[680,504,1],[728,500],[762,509],[790,523],[797,519,1],[806,537,1]].map(bs),C.hairS);
  if(browK()>.3) li(X,[[812,540,.5],[803,552,2.6],[806,566,.5]].map(bs),C.D);
  if(O.dir<0){ fs(X,[[738,440,1],[742,444],[748,482],[752,518],[756,544,1],[744,520],[740,482]].map(bs),css(mix(C.skin,C.S,.35))); li(X,[[742,444,.5],[749,482,2],[753,518,1.8],[757,544,.4]].map(bs),C.D); } }
function mouthSide(X){ if(M) return; const k=O.mouth; if(k==='shout'||k==='grit'){ const cx=k==='shout'?742:752, y=k==='shout'?840:830; li(X,[[cx-4,y+4,2],[780,806,4.4],[828,802,4]]); li(X,[[cx-4,y,2],[780,846,3.4],[822,824,3.4]].map((p,i)=>i?JS(p):p)); return; }
  fs(X,[[774,824,1],[800,822],[826,818,1],[833,828],[828,842],[800,848],[780,842,1]],C.S); fs(X,[[800,824,1],[826,820,1],[833,828],[826,838],[806,836]],LIP()); fs(X,[[780,842,1],[806,848],[824,846,1],[812,862],[790,860]],C.D); li(X,[[760,834,1],[776,824,3.4],[800,819,3.4],[822,815,4],[836,810,2]]); li(X,[[832,820,1.4],[835,830,2.6],[828,842,2.6],[814,852,1]]); }
// ---- beard, moustache
const SB=[[828,846,1],[806,852],[786,846],[770,838],[752,834],[744,810],[748,790,1],[700,796],[650,778],[610,738],[586,680],[574,620],[572,540,1],[520,540],[514,620],[506,700],[498,780],[500,860],[508,940],[522,1020],[538,1100],[566,1170],[620,1214],[700,1230],[780,1222],[826,1190],[846,1110],[862,1030],[868,960],[858,900],[836,862]];
const sW=p=>{ const q=JS(p); return sway(q,.62*Math.pow(clamp((q[1]-930)/330),1.4),2); };
const SBL={glory:[[[[540,920,40],[552,1040,66],[560,1130,60],[580,1190,40],[556,1232,2]],-1],[[[850,900,30],[862,1010,56],[846,1110,60],[850,1190,44],[884,1236,2]],1],[[[620,930,40],[628,1060,72],[634,1160,66],[640,1218,42],[610,1254,2]],-1],[[[780,900,30],[796,1020,70],[776,1130,74],[790,1212,50],[826,1262,2]],1],[[[700,910,30],[706,1040,72],[704,1150,72],[718,1226,48],[686,1266,2]],-1]],
 beast:[[[[540,920,50],[530,1060,90],[520,1180,84],[536,1290,50],[500,1380,2]],-1],[[[850,890,40],[880,1010,76],[892,1130,78],[880,1240,50],[916,1320,2]],1],[[[620,930,50],[626,1080,96],[620,1220,92],[636,1340,56],[606,1450,2]],-1],[[[790,900,40],[812,1050,92],[806,1190,94],[820,1300,60],[800,1420,2]],1],[[[706,910,40],[712,1070,96],[716,1220,98],[704,1360,62],[730,1480,2]],-1]],
 humble:[[[[850,890,30],[850,1010,60],[820,1110,64],[780,1190,44],[716,1240,2]],1],[[[790,900,30],[790,1030,72],[756,1150,74],[706,1240,50],[620,1290,2]],1],[[[706,910,30],[700,1040,74],[666,1160,76],[610,1256,50],[520,1306,2]],1],[[[620,930,40],[610,1050,70],[574,1160,66],[510,1240,42],[430,1276,2]],1]]};
function beardSide(X){ const st=O.stage||'glory', b=sp(SB,true).map(sW); f(X,b,C.hair); const e=jag([[748,794],[700,800],[652,782],[614,742],[590,684],[578,620]],[-14,-10],4,13,.1); f(X,[...e,[540,640],[560,760],[640,830],[740,840]].map(sW),C.hair);
  const lk=()=>{ for(const [p,s] of SBL[st]) st==='beast'?feather(X,p,sW,{sd:p[0][0],side:s,shaft:.4}):lockD(X,lockG(p,sW),{side:s,sd:p[0][0],sh:p[0][0]>650?[[.5,.09,.5]]:[],c:p[0][0]<640?css(mix(C.hair,C.hairS,.6)):C.hair,w:3}); }; if(M){ lk(); return; }
  hat(X,[[744,800,726,786],[730,803,708,790],[660,792,634,772],[600,716,584,694],[584,660,574,636]],2.6,C.hair); inn(X,b,()=>{ soft(X,[[860,880],[780,870],[720,900],[700,1000],[720,1100],[840,1100],[880,980]],18,C.hairL,.38); f(X,[...jag([[640,790],[656,860],[640,930],[656,1000],[644,1080],[652,1160],[640,1240]],[34,50],9,8,.1),[440,1300],[440,500],[590,500],[590,680]].map(sW),C.hairS); });
  lk(); const G=(p,v,c,sd,n,a)=>glint(X,p,v,c,sd,n,a,sW); G([[858,908],[820,930],[770,942],[716,940],[676,922]],[-2,64],C.hairL,3,24,1); G([[848,912],[806,930],[760,936],[716,932]],[-2,30],C.hairH,7,18,.7); G([[610,930],[580,914],[540,880]],[4,50],C.hairL,31,12,.5);
  if(st==='beast') for(const [a,b,c,w,g] of [[[790,950],[750,990],[700,1000],7,0],[[720,1080],[750,1120],[752,1190],7,1],[[830,1050],[860,1090],[850,1150],7,0]]){ const q=[a,b,c].map(sW); li(X,q.map((p,i)=>[p[0]+1,p[1]+3,[1,w+3,.5][i]]),'#0a0a08'); li(X,q.map((p,i)=>[p[0],p[1],[1,w,.4][i]]),g?'#6e6a34':'#8d8246'); }
  li(X,SB.slice(1,7).map(sW).map(p=>[p[0],p[1],2.4])); }
function stacheSide(X){ const u=O.mouth==='shout'?-4:0, near=sp([[828,752,1],[840,766],[850,784],[852,804],[844,816,1],[826,806],[800,804],[770,816],[746,840],[728,880,1],[724,846],[734,812],[756,782],[790,760]].map(p=>[p[0],p[1]+u,p[2]]),true); f(X,near,C.hair); if(M) return; inn(X,near,()=>f(X,[...jag([[840,800],[800,792],[760,804],[730,850]],[-16,-12],5,8,.2),[700,900],[840,830]],C.hairS)); glint(X,[[838,776+u],[804,770+u],[772,782+u],[746,804+u]],[-14,13],C.hairL,3,13,1); li(X,[[828,752+u,1],[790,760+u,2.6],[756,782+u,2.8],[734,812+u,2.6],[724,846+u,1]]); }
function earSide(X){ const e=sp([[534,650,1],[536,612],[524,580],[498,566],[472,576],[460,612],[466,660],[482,708],[498,744],[516,758],[530,748],[534,716]],true); f(X,e,C.S); if(M) return; inn(X,e,()=>{ fs(X,[[528,636],[520,602],[498,586],[478,600],[476,640],[488,684],[504,712],[520,716],[522,690],[512,664],[514,640]],C.D); fs(X,[[508,640],[494,618],[486,640],[494,676],[508,694],[512,680],[502,660]],C.S); soft(X,[[466,590],[456,620],[466,690],[492,752],[480,690],[470,630]],3,C.refl,.8); });
  li(X,[[534,650,1],[536,612,3],[524,580,4],[498,566,4],[472,576,4.4],[460,612,4.4],[466,660,4.4],[482,708,4.4],[498,744,4.4],[516,758,4],[530,748,3],[534,716,1]]); li(X,[[526,622,1],[512,596,2.6],[490,594,2.6],[480,620,2.4],[484,664,1.6],[496,696,.6]]); }
function ringSide(X){ X.save(); X.translate(512-732,-4); ringTQ(X); X.restore(); }
function neckSide(X){ const n=sp([[470,720,1],[400,860],[380,1000],[350,1130],[300,1240,1],[760,1290,1],[700,1160],[660,1060],[650,960],[660,880,1]],true); f(X,n,C.S); if(M) return; inn(X,n,()=>{ fs(X,[[700,860,1],[560,880],[500,800],[440,740,1],[420,900],[470,1000],[540,1100],[620,1200],[660,1290,1],[800,1290,1]],C.D); li(X,[[496,800,1],[540,940,3.4],[600,1080,3.6],[660,1200,1]]); soft(X,[[400,900],[380,1040],[340,1150],[380,1150],[420,1020]],6,C.refl,.5); }); }
// ---- hair
const swS=p=>sway(p,-1.0*Math.pow(clamp((p[1]-600)/600),1.4),0);   // the wind comes from the front: it carries the hair back
const SM=[[190,430,1],[168,520],[166,610],[186,690],[202,760],[186,840],[164,920],[176,1000],[204,1060],[290,1070],[360,1050],[400,980],[414,900],[440,820],[462,740],[462,660],[470,590],[540,540],[560,430,1]];
const SH=[[[[204,520,60],[172,660,104],[196,790,114],[160,920,120],[184,1040,96],[150,1116,46],[96,1140,2]],-1,[[.62,.06,.3]]],[[[420,780,40],[404,890,70],[376,990,68],[388,1070,44],[350,1130,2]],1,[[.5,.08,.3]]],[[[300,560,70],[252,690,112],[276,820,120],[240,950,124],[262,1060,96],[226,1150,48],[250,1206,2]],1,[[.30,.05,.4],[.62,.06,.4]]],[[[390,620,50],[340,730,84],[360,850,92],[330,970,94],[342,1070,74],[300,1140,36],[262,1170,2]],-1,[[.52,.07,.4]]]];
function hairBackS(X){ f(X,sp(SM,true).map(swS),C.hairS); }
function hairS(X){ const tm=sp([[700,430,1],[672,452],[646,470],[636,496,1],[612,512],[596,548],[590,600],[566,622,1],[552,590],[530,560],[494,548],[462,570],[440,620],[436,690],[440,760,1],[400,720],[372,640],[340,560],[300,430,1]],true).map(swS);
  f(X,sp(SM,true).map(swS),C.hairS); for(const [p,s,sh] of SH) lockD(X,lockG(p,swS),{side:s,sh,sd:p[1][0],c:s<0?C.hair:css(mix(C.hair,C.hairS,.4))}); f(X,tm,C.hair); if(M) return;
  inn(X,tm,()=>{ f(X,[...jag([[690,436],[620,470],[540,500],[450,530],[380,590]],[-30,24],7,10,.15),[260,420],[600,380]],C.hairS); }); const G=(p,v,c,sd,n,a)=>glint(X,p,v,c,sd,n,a,swS); G([[572,566],[536,530],[484,526],[436,560],[404,620]],[-44,54],C.hairL,3,24,1); G([[548,536],[500,526],[452,546]],[-20,25],C.hairH,9,16,.55);
  for(const p of [[[690,448,.6],[600,486,2.6],[520,516,3],[452,570,3],[424,650,2.6],[430,740,.6]],[[600,450,.6],[500,484,2.6],[414,550,2.8],[380,640,2.4],[392,700,.6]]]) li(X,p.map(swS).map((q,i)=>[q[0],q[1],p[i][2]]),'#060407'); }
function domeGlS(X){ const d=sp([[800,430],[806,340],[770,250],[700,188],[600,156],[490,146],[380,156],[284,196],[214,264],[180,350],[176,470],[400,470],[640,400]],true); f(X,d,C.hair); if(M) return; inn(X,d,()=>{ f(X,[...jag([[520,130],[450,200],[410,300],[410,420]],[60,20],3,7,.2),[140,480],[140,100]],C.hairS); glint(X,[[750,256],[680,214],[600,196],[510,198]],[-6,50],C.hairL,3,20,1); }); }
const SHL=[[786,372,1],[776,336],[750,322],[722,336],[702,372],[688,410],[664,428],[646,452],[640,492],[624,520],[604,540],[590,570],[580,622,1]];
const SD=[[786,372,1],[788,300],[760,220],[700,154],[612,112],[500,98],[390,112],[292,160],[214,240],[172,340],[158,450],[162,560],[190,650,1],[430,650,1],[470,590],[540,560]];
const wS=p=>sway(p,-1.15*Math.pow(clamp((p[1]-430)/1100),1.25),0);
function domeSide(X,wild){ const q=[...sp(SD),...jag(SHL,[-26,-26],wild?5:3,24,.1).reverse()]; f(X,q,C.hair); for(const [x,y,dx,dy,tx,ty] of wild?[[720,170,-50,30,760,120],[600,106,-60,20,560,62],[470,102,-60,20,420,54],[330,140,-50,40,260,100],[210,250,-30,50,140,230],[164,400,-10,60,100,410]]:[[560,104,-50,10,480,78],[400,110,-50,14,310,96],[260,190,-34,34,176,190],[180,320,-16,50,116,350]]) f(X,sp([[x-dx,y+dy,1],[lerp(x,tx,.4)-dx*.2,lerp(y,ty,.5)-4],[tx,ty,1],[lerp(x,tx,.45)+dx*.5,lerp(y,ty,.4)+dy*.3],[x+dx,y+dy*.8,1]],true),C.hair); if(M) return;
  inn(X,q,()=>{ soft(X,[[790,360],[770,240],[680,140],[540,110],[480,180],[600,260],[700,330]],22,C.hairL,.35); f(X,[...jag([[540,90],[430,170],[350,270],[320,390],[330,560]],[110,-4],3,12,.1),[100,600],[100,60]],C.hairS); f(X,[...jag(SHL.map(p=>[p[0],p[1]]),[-54,-50],11,19,.12),[520,620],[500,480]],C.hairS);
    glint(X,[[766,284],[720,216],[654,174],[570,152]],u=>[lerp(14,-16,u),-60],C.hairL,3,22,1); glint(X,[[748,262],[694,202],[616,166]],[-4,-28],C.hairH,8,15,.65); glint(X,[[500,150],[430,164],[366,200]],[-28,-44],C.hairL,23,15,.8);
    for(const p of [[[744,326,.5],[700,250,2.4],[600,190,2.6],[480,150,.5]],[[704,372,.5],[640,290,2.4],[520,236,2.6],[380,220,.5]],[[648,452,.5],[560,370,2.4],[440,330,2.6],[320,330,.5]],[[620,524,.5],[520,460,2.4],[400,440,2.6],[290,480,.5]]]) li(X,p,'#060407'); }); }
const SWB=[[[[250,420,90],[160,740,150],[120,1080,160],[80,1400,140],[20,1690,2]],7,-1],[[[330,560,90],[260,860,150],[230,1180,160],[210,1480,130],[170,1760,2]],11,-1]], SWS=[[[[440,560,70],[420,760,110],[400,980,120],[410,1200,100],[380,1420,2]],5,1,[[.32,.05,.4]]],[[[240,330,80],[140,560,130],[90,800,136],[40,1010,100],[-40,1200,2]],21,-1,[[.34,.06,.3]]],[[[340,380,80],[250,640,130],[230,900,146],[190,1160,120],[160,1400,2]],9,1,[[.30,.05,.4],[.56,.05,.3]]],[[[420,300,70],[340,500,120],[330,730,130],[290,950,106],[240,1140,2]],31,1,[[.36,.06,.5]]]];
const SHB=[[[[230,420,60],[160,640,110],[170,860,124],[120,1080,120],[80,1290,84],[20,1470,2]],-1],[[[320,560,60],[250,800,116],[250,1020,120],[200,1230,100],[180,1400,50],[110,1500,2]],-1]], SHF=[[[[440,700,40],[416,860,70],[392,1010,78],[392,1160,56],[340,1290,2]],1,[[.5,.07,.3]]],[[[300,480,60],[226,660,104],[236,830,112],[190,1000,116],[180,1170,90],[110,1320,2]],1,[[.34,.06,.4],[.66,.05,.3]]],[[[390,580,50],[330,720,84],[340,860,92],[300,1010,92],[300,1150,66],[230,1290,2]],1,[[.5,.06,.4]]]];
function hairLongS(X,back){ const w=O.stage==='beast'; if(back){ f(X,sp([[200,300],[430,560],[430,760],[400,960],[330,1120],[200,1160],[110,1000],[140,700]],true).map(wS),C.hairS); (w?SWB:SHB).forEach(([p,s,d],i)=>w?feather(X,p,wS,{sd:s,side:d,c:C.hairS,shaft:.35}):lockD(X,lockG(p,wS),{side:s,sd:i+3,c:C.hairS})); return; }
  domeSide(X,w); if(w){ for(const [p,s,d,sh] of SWS) feather(X,p,wS,{sd:s,side:d,sh,shaft:.7,c:d<0?css(mix(C.hair,C.hairS,.5)):C.hair}); feather(X,[[600,340,50],[566,470,84],[560,620,90],[572,770,66],[604,920,2]],wS,{sd:22,side:-1,shaft:.6,sh:[[.30,.05,.3]]}); for(const q of [[[740,326,30],[772,400,38],[790,490,30],[782,580,20],[800,670,2]],[[716,340,26],[730,430,32],[728,520,22],[746,600,2]]]) lockD(X,lockG(q,wS),{side:1,sd:q[0][0],w:2.4,core:0}); return; }
  SHF.forEach(([p,s,sh],i)=>lockD(X,lockG(p,wS),{side:s,sd:i*3+2,sh})); const tm=sp([[690,404,1],[660,430],[644,460],[636,500,1],[612,512],[596,548],[590,600],[566,622,1],[552,590],[530,560],[494,548],[462,570],[440,620],[436,690],[440,760,1],[400,720],[360,640],[310,560],[300,360,1],[500,300]],true).map(wS); f(X,tm,C.hair); if(M) return;
  inn(X,tm,()=>{ f(X,[...jag([[690,410],[600,440],[500,470],[420,520],[350,600]],[-34,26],7,10,.15),[260,400],[500,300],[660,330]],C.hairS); }); const G=(p,v,c,sd,n,a)=>glint(X,p,v,c,sd,n,a,wS); G([[572,556],[530,516],[476,518],[430,556],[400,620]],[-44,54],C.hairL,3,24,1); G([[544,524],[496,516],[446,540]],[-20,25],C.hairH,9,16,.55); greyS(X); for(const q of [[[736,326,18],[766,386,24],[778,460,16],[764,540,2]]]) lockD(X,lockG(q,wS),{side:1,sd:7,w:2.2,core:0}); }
function greyS(X){ for(const p of GREYS) greyLock(X,p,wS); }
// ---- shoulders from the side, chest to the right
const STOR=[[300,1090,1],[200,1160],[120,1270],[70,1420],[40,1640],[30,1950,1],[930,1950,1],[930,1700],[912,1500],[872,1370],[800,1270],[700,1200,1],[560,1150]];
function bodySide(X){ const st=O.stage||'glory', b=sp(STOR,true), wool={gold:['#8a7256','#4a3830','#2c2023','#b89a74'],storm:['#77726e','#484650','#2b2a34','#9a958e'],dawn:['#a48c70','#634c44','#3a2b30','#d8bd98']}[O.light||'gold'], K=st==='humble'?wool:[C.robe,C.robeS,C.robeD,C.robeL]; f(X,b,st==='beast'?C.skin:K[0]); if(M) return;
  if(st==='beast'){ inn(X,b,()=>{ f(X,[...jag([[720,1160],[690,1320],[740,1460],[700,1640],[720,1950]],[40,40],5,8,.1),[-40,1950],[-40,1060]],C.S); fs(X,[[600,1130,1],[560,1280],[420,1360],[340,1500],[320,1700],[340,1950,1],[0,1950,1],[60,1300],[280,1060,1]],css(C.D,.7)); li(X,[[640,1220,.6],[720,1300,3.4],[800,1320,2.4],[850,1310,.6]]); li(X,[[480,1500,.6],[470,1640,3],[500,1800,2]]); });
    const top=[[250,1120],[330,1240],[460,1360],[600,1460],[760,1520],[950,1560]], q=[...jag(top,[14,-28],3,20,.1),[960,1960],[-20,1960],[0,1640],[60,1380],[150,1200]]; f(X,q,K[0]); inn(X,q,()=>{ f(X,[...jag([[720,1460],[690,1640],[730,1800],[700,1960]],[44,50],8,6,.1),[-60,1960],[-60,1100]],K[1]); folds(X,[[[300,1230,1],[260,1420],[300,1620],[260,1950,1],[160,1950,1],[190,1500]],[[560,1450,1],[540,1620],[580,1950,1],[480,1950,1],[500,1640]]],K[2]); }); li(X,q.slice(0,40).filter((_,i)=>i%2===0).map(p=>[p[0],p[1],3])); return; }
  inn(X,b,()=>{ f(X,[...jag([[700,1190],[680,1340],[730,1480],[690,1660],[710,1950]],[60,60],5,8,.1),[-60,1950],[-60,1060]],K[1]); folds(X,[[[330,1200,1],[260,1400],[300,1620],[250,1950,1],[150,1950,1],[180,1500]],[[560,1330,1],[520,1500],[560,1700],[530,1950,1],[430,1950,1],[450,1600]]],K[2]); soft(X,[[760,1240],[860,1350],[910,1500],[920,1800],[870,1700],[850,1480]],12,K[3],.6); });
  if(st==='humble'){ const nk=[[330,1070],[380,1170],[500,1240],[640,1270],[740,1230]]; li(X,nk.map(([x,y])=>[x,y,46])); li(X,nk.map(([x,y])=>[x,y,38]),K[1]); li(X,nk.slice(2).map(([x,y],i)=>[x,y-2,i?32:4]),K[0]); hat(X,[[380,1190,398,1160],[470,1246,482,1216],[570,1274,574,1244],[670,1276,664,1248]],2.6,K[2]); return; }
  const O1=[[250,1110],[300,1220],[430,1310],[600,1350],[740,1330],[800,1270]],I1=[[330,1066],[400,1150],[500,1200],[610,1224],[690,1210],[720,1180]],o=sp(O1),i=sp(I1),n=o.length-1,at=(u,v)=>{ const a=o[Math.round(clamp(u)*n)],c=i[Math.round(clamp(u)*n)]; return [lerp(c[0],a[0],v),lerp(c[1],a[1],v)]; };
  const up=[[830,1320],[760,1410],[620,1500],[440,1570],[240,1610],[40,1620]], lo=up.map(([x,y])=>[x-12,y+58]); inn(X,b,()=>{ fringe(X,lo.slice().reverse(),128,30); f(X,[...sp(up),...sp(lo).reverse()],C.au); const U=sp(up),L=sp(lo),m=U.length-1; for(let k=0;k<m;k++){ f(X,[U[k],U[k+1],L[k+1],L[k]],k>m*.45?C.auS:C.au); } for(let k=1;k<m-1;k+=3){ const z=(q,w,v)=>[lerp(q[0],w[0],v),lerp(q[1],w[1],v)]; f(X,[z(U[k],L[k],.3),z(U[k+1],L[k+1],.3),z(U[k+1],L[k+1],.72),z(U[k],L[k],.72)],K[k>m*.45?2:0]); } li(X,up.map(p=>[p[0],p[1],4])); li(X,lo.map(p=>[p[0],p[1],4])); });
  soft(X,o.map(([x,y])=>[x-6,y+24]).concat(i.slice().reverse()),12,C.robeD,.75); const co=[...o,...i.slice().reverse()]; f(X,co,C.au); inn(X,co,()=>{ f(X,[...jag([[700,1140],[680,1260],[690,1370]],[24,20],3,5,.1),[200,1400],[200,1040]],C.auS); soft(X,[[200,1060],[560,1160],[560,1360],[240,1300]],8,C.auD,.7); });
  for(let k=0;k<22;k++){ const a=k/22,e=.1/22,q=[at(a+e,.38),at(a+1/22-e,.38),at(a+1/22-e,.72),at(a+e,.72)]; f(X,q.map(([x,y])=>[x,y+3]),C.auD); f(X,q,a>.72?C.st:C.stD); } for(let k=0;k<36;k++){ const p=at((k+.5)/36,.19); X.fillStyle=C.auD; X.beginPath(); X.arc(p[0],p[1]+2,7,0,TAU); X.fill(); X.fillStyle=k>25?C.auL:C.au; X.beginPath(); X.arc(p[0],p[1],5,0,TAU); X.fill(); }
  for(const [v,w] of [[.33,2.4],[.78,2.6]]) li(X,Array.from({length:15},(_,j)=>[...at(j/14,v),w]),C.auD); li(X,O1.map(p=>[p[0],p[1],4.4])); li(X,I1.map(p=>[p[0],p[1],3.4])); }
const crownS={cx:-498,cy:436,R:316,front:-1.42,cam:.07,pitch:.075,light:-1.02};
function headSide(X){ const st=O.stage||'glory'; if(st==='glory') domeGlS(X); faceSide(X); if(!M){ mouthSide(X); eyeSide(X); browSide(X); } beardSide(X); stacheSide(X); earSide(X); if(st==='glory'){ hairS(X); ringSide(X); X.save(); X.scale(-1,1); crown(X,crownS); X.restore(); } else hairLongS(X,false); }
function kingSide(o){ return (X,m)=>{ const st=o.stage||'glory', d=o.dir??1, r=o.rot??(st==='humble'?-.16:st==='beast'?.05:-.05), H=fn=>{ X.save(); X.translate(500,860); X.rotate(r); X.translate(-500,-860); fn(); X.restore(); }; X.save(); X.translate(o.x??540,o.y??760); X.scale((o.s??.9)*d,o.s??.9); X.translate(-530,-600); M=m; O=o; C=PAL[o.light||'gold'];
  H(()=>{ st==='glory'?hairBackS(X):hairLongS(X,true); neckSide(X); }); bodySide(X); H(()=>headSide(X)); if(!m) gradeK(X,1000,300,0,1300); X.restore(); M=false; }; }
return {PAL,kingTQ,kingSide,crown,sp,f,li};
})();
const kingTQ=KG.kingTQ, kingSide=KG.kingSide;
