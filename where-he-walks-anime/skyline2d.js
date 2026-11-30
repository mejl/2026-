// ===== a painted city skyline seen across the rooftops, with a time of day (k: 0 = night, .5 = dawn, 1 = sunrise) =====
// layers of buildings (far to near) with stepped tops, water tanks, antennas, rooftop signs and window grids; the sun lights the right faces
// and slides down from the tops as it rises; lit windows go out one by one; glass reflects the sky.
const SKY_N=['#05061e','#141048','#3a2266','#6a3278'], SKY_D=['#2a2a6a','#7a4a8a','#e08a8a','#ffc89a'], SKY_S=['#4a7ac8','#a8a0d0','#ffc8a0','#fff0c0'];
const _hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)), _mix=(a,b,t)=>{ const A=_hx(a),B=_hx(b); return [0,1,2].map(i=>Math.round(A[i]+(B[i]-A[i])*t)); };
const _rgb=(c,a=1)=>`rgba(${c[0]},${c[1]},${c[2]},${a})`;
function skyCol(k,i){ return k<.5?_mix(SKY_N[i],SKY_D[i],k/.5):_mix(SKY_D[i],SKY_S[i],(k-.5)/.5); }
function makeSkyline(seed){ const R=k=>{ let x=Math.sin((k+seed)*127.1+311.7)*43758.5453; return x-Math.floor(x); }; const L=[];
  const layers=[{y:760,hmin:60,hmax:260,wmin:40,wmax:110,base:[40,36,96],d:0},{y:820,hmin:90,hmax:380,wmin:60,wmax:150,base:[34,30,84],d:1},{y:900,hmin:120,hmax:520,wmin:90,wmax:220,base:[28,24,70],d:2},{y:1010,hmin:150,hmax:420,wmin:160,wmax:340,base:[22,18,56],d:3}];
  layers.forEach((ly,li)=>{ L.push({baseRow:true,y:ly.y-40,d:ly.d,base:ly.base}); let x=-60; let k=0; while(x<2000){ const w=ly.wmin+R(li*500+k)*(ly.wmax-ly.wmin), tall=R(li*500+k+.3)<.12?1.6:1, h=(ly.hmin+Math.pow(R(li*500+k+.6),1.6)*(ly.hmax-ly.hmin))*tall;
      L.push({x,w,top:ly.y-h,bot:li===3?H+40:ly.y+40,d:ly.d,base:ly.base,step:R(li*500+k+.9)<.35,tank:R(li*500+k+.15)<.3,ant:R(li*500+k+.45)<.25,sign:li===2&&R(li*500+k+.75)<.12,id:li*1000+k,R:q=>R(li*500+k+q)});
      x+=w+(R(li*500+k+.2)<.3?R(li*500+k+.4)*30:0); k++; } });
  return L; }
// draw: k time of day 0..1, sunX/sunY sun position, t seconds (for twinkles)
function drawSkyline(X,L,k,sun,t){ const lit=Math.max(0,(k-.45)/.55);   // how far the sunlight has come down the buildings (0..1)
  for(const b of L){ if(b.baseRow){ const c0=_mix(`#${b.base.map(v=>v.toString(16).padStart(2,'0')).join('')}`,'#4a3a6a',Math.min(1,k*.9)*.4).map(v=>Math.round(v*(1-b.d*.07))); X.fillStyle=_rgb(c0); X.fillRect(0,b.y,W,H-b.y); continue; }
    const {x,w,top,bot,d}=b, h=bot-top, dk=1-d*.07;
    // the face colour warms from night blue toward dawn violet
    const c=_mix(`#${b.base.map(v=>v.toString(16).padStart(2,'0')).join('')}`,'#5a4a80',Math.min(1,k*.9)*(.5-d*.1)).map(v=>Math.round(v*dk));
    X.fillStyle=_rgb(c); X.fillRect(x,top,w,h);
    if(b.step){ X.fillRect(x+w*.2,top-h*.12,w*.6,h*.12+2); X.fillRect(x+w*.35,top-h*.2,w*.3,h*.08+2); }
    const ttop=b.step?top-h*.2:top;
    // the side face toward the sun (a narrow strip on the right), and the sunlight sliding down from the top
    const sw=Math.max(6,w*.12); X.fillStyle=_rgb(c.map(v=>Math.round(v*.72))); X.fillRect(x+w-sw,top,sw,h);
    if(lit>0){ const reach=Math.min(h,(lit*(.95-d*.16))*h+20); const g=X.createLinearGradient(0,ttop,0,ttop+reach+1); g.addColorStop(0,`rgba(255,180,110,${.5-.07*d})`); g.addColorStop(.6,`rgba(255,150,110,${.2-.03*d})`); g.addColorStop(1,'rgba(255,150,110,0)');
      X.fillStyle=g; X.fillRect(x,ttop,w,reach+2); X.fillStyle=`rgba(255,226,170,${.75-.1*d})`; X.fillRect(x+w-sw,top,sw,Math.min(h,reach)); if(b.step){ X.fillRect(x+w*.8-4,top-h*.12,4,h*.12); }
      X.fillStyle=`rgba(255,240,200,${.9-.12*d})`; X.fillRect(x,top-1,w,3); }
    // windows: warm at night, going out one by one; after that the glass catches the sky
    const cols=Math.max(2,Math.floor(w/(14+d*4))), rows=Math.max(2,Math.floor(h/(18+d*5))), ww=w/cols*.48, wh=h/rows*.42;
    for(let i=0;i<cols;i++) for(let j=0;j<rows;j++){ const r=b.R(i*37+j*11+.5); if(r<.35) continue; const off=.15+b.R(i*13+j*7+.2)*.5, on=k<off, wx=x+(i+.26)*w/cols, wy=top+(j+.3)*h/rows; if(wy>bot-10) continue;
      if(on){ X.fillStyle=r<.7?'rgba(255,214,150,.85)':'rgba(255,240,200,.8)'; } else { const sk=skyCol(k,2); X.fillStyle=_rgb(sk,.18+.25*lit*(j<rows*lit?1:.3)); }
      X.fillRect(wx,wy,ww,wh); }
    // rooftop details
    if(b.tank){ const tx=x+w*.25, tw=Math.min(40,w*.3); X.fillStyle=_rgb(c.map(v=>Math.round(v*.8))); X.fillRect(tx,ttop-tw*.9,tw,tw*.7); X.beginPath(); X.moveTo(tx-3,ttop-tw*.9); X.lineTo(tx+tw/2,ttop-tw*1.25); X.lineTo(tx+tw+3,ttop-tw*.9); X.fill();
      for(const lx of [tx+3,tx+tw-5]) X.fillRect(lx,ttop-tw*.2,3,tw*.2); if(lit>0){ X.fillStyle=`rgba(255,220,160,${.6*lit})`; X.fillRect(tx+tw-5,ttop-tw*.9,5,tw*.7); } }
    if(b.ant){ const ax=x+w*.7; X.fillStyle=_rgb(c.map(v=>Math.round(v*.7))); X.fillRect(ax,ttop-60-d*20,3,60+d*20); X.fillRect(ax-10,ttop-40-d*14,23,2);
      const blink=Math.sin(t*4+b.id)>.6&&k<.7; if(blink){ X.fillStyle='#ff5050'; X.beginPath(); X.arc(ax+1.5,ttop-62-d*20,3,0,7); X.fill(); } }
    if(b.sign){ const sx=x+w*.15, sy=top+20, s2=Math.min(w*.7,140); X.fillStyle='#120e2a'; X.fillRect(sx,sy,s2,40); const on=k<.75; X.font='900 28px "Inter",sans-serif'; X.textBaseline='middle';
      X.fillStyle=on?'#ff9a3c':'rgba(200,170,150,.6)'; if(on){ X.shadowColor='#ff9a3c'; X.shadowBlur=14; } X.fillText('HOPE',sx+8,sy+21); X.shadowBlur=0; } }
}
function drawSky(X,k,sun,t,stars){ const g=X.createLinearGradient(0,0,0,860); g.addColorStop(0,_rgb(skyCol(k,0))); g.addColorStop(.45,_rgb(skyCol(k,1))); g.addColorStop(.8,_rgb(skyCol(k,2))); g.addColorStop(1,_rgb(skyCol(k,3))); X.fillStyle=g; X.fillRect(0,0,W,H);
  for(const s of stars){ const a=s[2]*(1-Math.min(1,k*1.6)); if(a<.02) continue; X.fillStyle=`rgba(255,250,235,${a})`; X.fillRect(s[0],s[1],1.7,1.7); }
  // the sun: a soft glow on the horizon that becomes a disc as it clears the skyline
  const sg=Math.max(0,(k-.3)/.7); if(sg>0){ glow(X,sun[0],sun[1],500+500*sg,'rgba(255,190,120,A)',.55*sg); glow(X,sun[0],sun[1],160+60*sg,'rgba(255,240,200,A)',.8*sg); X.fillStyle=`rgba(255,248,224,${sg})`; X.beginPath(); X.arc(sun[0],sun[1],46,0,7); X.fill(); } }
