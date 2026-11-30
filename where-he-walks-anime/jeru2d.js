// Jerusalem in morning light (from shot 27): the far plate FAR (3200 px wide: sky, houses, the temple, the wall and its open gate),
// palm fronds, and simple standing people waving them
const hash=k=>{ let x=Math.sin(k*127.1+311.7)*43758.5453; return x-Math.floor(x); };
// ---------- far plate: sky, the city wall with its gate (slides slowly), houses behind ----------
const FAR=document.createElement('canvas'); FAR.width=3200; FAR.height=H; { const c=FAR.getContext('2d');
  let g=c.createLinearGradient(0,0,0,H); g.addColorStop(0,'#5a9ad8'); g.addColorStop(.55,'#bcd8ee'); g.addColorStop(1,'#f4e2c0'); c.fillStyle=g; c.fillRect(0,0,3200,H);
  c.save(); c.filter='blur(3px)'; for(let k=0;k<12;k++){ c.fillStyle='rgba(255,255,255,.7)'; c.beginPath(); c.ellipse(hash(k)*3200,80+hash(k+.4)*200,120+hash(k+.6)*200,22+hash(k+.8)*16,0,0,7); c.fill(); } c.restore();
  // houses and the temple roof beyond the wall
  for(let k=0;k<40;k++){ const x=hash(k)*3200, w=60+hash(k+.2)*110, h=60+hash(k+.5)*120; c.fillStyle=['#e8d0a8','#dcc098','#f0dcb8'][k%3]; c.fillRect(x,560-h,w,h+40); c.fillStyle='rgba(150,110,70,.35)'; c.fillRect(x+w*.6,560-h,w*.4,h+40); c.fillStyle='#8a6a4a'; c.fillRect(x+w*.3,560-h*.6,10,16); }
  c.fillStyle='#f4ecd8'; c.fillRect(1500,300,520,200); c.fillStyle='#d8b860'; c.fillRect(1480,290,560,18); for(let k=0;k<9;k++){ c.fillStyle='#e8dcc0'; c.fillRect(1520+k*58,330,22,170); }
  // the city wall with crenellations and the gate tower
  g=c.createLinearGradient(0,470,0,900); g.addColorStop(0,'#e6c48e'); g.addColorStop(1,'#c09a66'); c.fillStyle=g; c.fillRect(0,520,3200,400);
  for(let x=0;x<3200;x+=56){ c.fillStyle='#e6c48e'; c.fillRect(x,494,34,30); }
  c.strokeStyle='rgba(120,84,50,.35)'; c.lineWidth=2; for(let y=540;y<900;y+=36){ c.beginPath(); c.moveTo(0,y); c.lineTo(3200,y); c.stroke(); for(let x=(y/36%2)*40;x<3200;x+=80){ c.beginPath(); c.moveTo(x,y); c.lineTo(x,y+36); c.stroke(); } }
  const GX=900; c.fillStyle='#dcb882'; c.fillRect(GX-260,330,520,590); for(let x=GX-260;x<GX+260;x+=52){ c.fillStyle='#dcb882'; c.fillRect(x,300,32,34); }
  c.strokeStyle='rgba(120,84,50,.4)'; for(let y=350;y<900;y+=40){ c.beginPath(); c.moveTo(GX-260,y); c.lineTo(GX+260,y); c.stroke(); }
  c.fillStyle='#3a2a1e'; c.beginPath(); c.moveTo(GX-150,920); c.lineTo(GX-150,600); c.arc(GX,600,150,Math.PI,0); c.lineTo(GX+150,920); c.fill();   // the open gate
  g=c.createLinearGradient(0,500,0,920); g.addColorStop(0,'rgba(255,220,150,.55)'); g.addColorStop(1,'rgba(255,220,150,.1)'); c.fillStyle=g; c.beginPath(); c.moveTo(GX-120,920); c.lineTo(GX-120,610); c.arc(GX,610,120,Math.PI,0); c.lineTo(GX+120,920); c.fill();
  c.lineWidth=8; c.strokeStyle='#a8845a'; c.beginPath(); c.arc(GX,600,166,Math.PI,0); c.stroke(); for(let k=0;k<=8;k++){ const a=Math.PI+k/8*Math.PI; c.beginPath(); c.moveTo(GX+Math.cos(a)*150,600+Math.sin(a)*150); c.lineTo(GX+Math.cos(a)*182,600+Math.sin(a)*182); c.stroke(); }
  c.fillStyle='rgba(100,70,40,.25)'; c.fillRect(GX+120,330,140,590); }
// ---------- standing people waving palm branches ----------
const ROBES=[['#b88a5a','#8a6040'],['#6a7a5a','#4a5a40'],['#a0604a','#784434'],['#d8c8a8','#a89878'],['#5a6a8a','#3e4a66'],['#8a6a8a','#664a66'],['#c8a040','#9a7a28']];
const CLOTHS=[['#e8dcc4','#b8a888'],['#c8a070','#9a7448'],['#9ab0c8','#6a8098'],['#d8b8a0','#a88870']];
const SKINS=['#c88a62','#d49a72','#b87a52','#e0aa86'];
function frond(c,x0,y0,ang,len,lw,sw){ const pts=[]; for(let k=0;k<=10;k++){ const u=k/10, a=ang+sw*u*u; pts.push([x0+Math.cos(a)*len*u,y0+Math.sin(a)*len*u]); }
  for(let k=2;k<10;k++){ const p=pts[k], q=pts[k+1], a=Math.atan2(q[1]-p[1],q[0]-p[0]), l=len*.22*(1-Math.abs(k-5)/8); for(const sd of [-1,1]){ c.strokeStyle=k%2?'#3e8a3a':'#5aa84a'; c.lineWidth=Math.max(1.5,lw*.6); c.beginPath(); c.moveTo(p[0],p[1]); c.quadraticCurveTo(p[0]+Math.cos(a+sd*.9)*l*.6,p[1]+Math.sin(a+sd*.9)*l*.6,p[0]+Math.cos(a+sd*.6)*l,p[1]+Math.sin(a+sd*.6)*l+l*.3); c.stroke(); } }
  ink(c,pts,lw,'#2e5a28',[.05,.4]); }
function waver(c,x,y,s,k,t){ const R=ROBES[k%7], CL=CLOTHS[(k>>2)%4], skn=SKINS[(k>>3)%4], lw=Math.max(1.4,s*.012), ln='#3a2418', sw=Math.sin(t*5+k)*.35;
  const B=[[x-.2*s,y],[x+.2*s,y],[x+.17*s,y-.45*s],[x+.15*s,y-.74*s],[x,y-.78*s],[x-.15*s,y-.74*s],[x-.17*s,y-.45*s]];
  fillS(c,B,R[0]); inside(c,B,()=>fillS(c,[[x+.04*s,y-.9*s],[x+.3*s,y-.9*s],[x+.3*s,y+.1*s],[x+.07*s,y+.1*s]],R[1])); inkC(c,B,lw,ln);
  // the raised arm with the frond swinging overhead
  const sh=[x+.13*s,y-.72*s], hd=[x+.2*s+sw*.12*s,y-1.02*s]; ink(c,[sh,[x+.24*s,y-.86*s],hd],.075*s,ln,[.1,.1]); ink(c,[sh,[x+.24*s,y-.86*s],hd],.058*s,R[0],[.1,.1]);
  frond(c,hd[0],hd[1],-Math.PI/2+sw,.55*s,.018*s,.5+sw*.4); c.fillStyle=skn; c.beginPath(); c.arc(hd[0],hd[1],.035*s,0,7); c.fill(); c.strokeStyle=ln; c.lineWidth=lw; c.stroke();
  const hx=x, hy=y-.88*s; c.fillStyle=skn; c.beginPath(); c.ellipse(hx,hy,.075*s,.09*s,0,0,7); c.fill(); c.stroke();
  if(k%3){ const T=[[hx-.09*s,hy+.0*s],[hx-.08*s,hy-.07*s],[hx,hy-.12*s],[hx+.08*s,hy-.07*s],[hx+.09*s,hy],[hx,hy-.04*s]]; fillS(c,T,CL[0]); inkC(c,T,lw,ln); for(const sd of [-1,1]){ const S_=[[hx+sd*.09*s,hy],[hx+sd*.11*s,hy+.16*s],[hx+sd*.07*s,hy+.15*s],[hx+sd*.07*s,hy+.02*s]]; fillS(c,S_,CL[1]); inkC(c,S_,lw,ln); } }
  else { c.fillStyle='#2a1a10'; c.beginPath(); c.ellipse(hx,hy-.035*s,.08*s,.06*s,0,Math.PI,2*Math.PI); c.fill(); }
  c.fillStyle='#1a1008'; for(const d of [-.028,.028]){ c.beginPath(); c.ellipse(hx+d*s,hy,.009*s,.014*s,0,0,7); c.fill(); }
  c.strokeStyle='#6a2a1a'; c.lineWidth=Math.max(1,s*.009); c.beginPath(); c.arc(hx,hy+.035*s,.03*s,.1,Math.PI-.1); c.stroke(); }
