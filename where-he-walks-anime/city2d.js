// ===== a painted night city seen across the rooftops from high up, in the manner of anime background art =====
// five rows of buildings from far to near; far rows sink into a violet haze, near rows are dark with rim light; small lit windows
// in clusters (warm, cool, a few TV-blue and pink); glowing mist rises from the streets between the rows; rooftop clutter (water tanks,
// AC boxes, railings, antennas with red beacons, billboard frames); vertical neon signs on the near rows; heavy rain clouds lit from below.
// makeCity(seed,w,h) -> scene; paintCity(X,scene,o) paints the static plate; cityWindows(scene) lists every window (for light that spreads);
// the per-frame parts (beacons, rain) are drawn by the shot.
function makeCity(seed,w,h,o={}){ const R=q=>{ const x=Math.sin((q+seed*13.37)*127.1+311.7)*43758.5453; return x-Math.floor(x); }; let n=0; const r=()=>R(n++ +.5);
  const base=o.base||h*.62;            // where the farthest row stands
  const LAY=[{s:.3,y:base,hmin:40,hmax:230,wmin:26,wmax:80},{s:.42,y:base+h*.05,hmin:60,hmax:330,wmin:36,wmax:110},{s:.58,y:base+h*.12,hmin:90,hmax:470,wmin:50,wmax:150},
             {s:.8,y:base+h*.22,hmin:130,hmax:560,wmin:80,wmax:220},{s:1.1,y:base+h*.36,hmin:160,hmax:640,wmin:140,wmax:330}];
  if(o.rowY) o.rowY.forEach((y,i)=>LAY[i].y=y);
  const rows=LAY.map((L,li)=>{ const B=[]; let x=-40-r()*60;
    while(x<w+40){ const bw=L.wmin+r()*(L.wmax-L.wmin), tall=r()<.1?1.7:1, bh=(L.hmin+Math.pow(r(),1.5)*(L.hmax-L.hmin))*tall;
      const style=r(), roof=r();
      B.push({x,w:bw,top:L.y-bh,bot:L.y+(o.botK??.2)*h,li,s:L.s,
        style:style<.55?'grid':style<.75?'band':style<.88?'strip':'dark', lit:.12+Math.pow(r(),1.3)*.5,
        roof:bh>L.hmax*.8&&roof<.35&&bw<L.wmax*.7?'spire':roof<.5?'step':roof<.62?'slant':'flat',
        tank:r()<.35, ac:Math.floor(r()*3), rail:r()<.4, ant:r()<.3, bill:li>=2&&r()<.12, neon:li>=3&&r()<.3, side:r()<.5?-1:1, k:r(), id:li*1000+B.length});
      x+=bw+(r()<.25?r()*24*L.s:0)-2; }
    return B; });
  return {w,h,rows,LAY,R,seed}; }

const _C=(w,h)=>{ const c=document.createElement('canvas'); c.width=w; c.height=h; return c; };
const _hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)), _mx=(a,b,t)=>{ const A=_hex(a),B=_hex(b); return `rgb(${A.map((v,i)=>Math.round(v+(B[i]-v)*t)).join(',')})`; };
const WINCOL=[['#ffd08a','#fff0c8'],['#ffc070','#ffe4a8'],['#f2f0ff','#ffffff'],['#9ad8ff','#e0f6ff'],['#ff9ad8','#ffe0f2']];
function winColour(q){ return q<.5?WINCOL[0]:q<.68?WINCOL[1]:q<.84?WINCOL[2]:q<.94?WINCOL[3]:WINCOL[4]; }
// every window of every building: {x,y,w,h,li,lit,col,b} (the shot decides which are lit)
function cityWindows(S){ const out=[];
  S.rows.forEach(row=>row.forEach(b=>{ if(b.style==='dark') return; const s=b.s, fx=12*s, fy=16*s, ww=6.5*s, wh=9*s, x0=b.x+b.w*.06, x1=b.x+b.w*.94-(b.w*.12);
    const y0=b.top+(b.roof==='step'?b.w*.3:0)+fy*.9, y1=Math.min(b.bot-4,S.h+20);
    const H=(a,c)=>{ const x=Math.sin((a*91.7+c*17.3+b.id*3.1)*12.9898)*43758.5453; return x-Math.floor(x); };
    let fl=0; for(let y=y0;y<y1;y+=fy,fl++){ const floorOn=H(fl,.5)<b.lit*1.6;
      if(b.style==='band'){ out.push({x:x0,y,w:x1-x0,h:wh*.8,li:b.li,lit:floorOn&&H(fl,.9)<.7,col:b.li>=3?['#b8c4f0','#dfe6ff']:WINCOL[2],b,band:true}); continue; }
      let c=0; for(let x=x0;x<x1-ww;x+=fx,c++){ if(b.style==='strip'&&c%3) continue;
        const on=floorOn?H(fl,c)<.72:H(fl,c+.3)<b.lit*.25; out.push({x,y,w:b.style==='strip'?ww*.6:ww,h:b.style==='strip'?fy*.95:wh,li:b.li,lit:on,col:winColour(H(c,fl+.7)),b,curtain:H(c+.2,fl)<.25}); } } }));
  return out; }
// paint the plate. o.dark: 0..1 how many lit windows are switched off (the sad city); o.winOn(win) overrides per window; o.sky: gradient stops
function paintCity(X,S,o={}){ const {w,h,rows,LAY}=S; const GL=_C(w,h), gl=GL.getContext('2d');
  // sky: deep night, warmer and redder toward the city
  const SK=o.sky||['#05071e','#141244','#3a2462','#6a3a78']; let g; if(!o.noSky){ g=X.createLinearGradient(0,0,0,LAY[0].y); g.addColorStop(0,SK[0]); g.addColorStop(.45,SK[1]); g.addColorStop(.8,SK[2]); g.addColorStop(1,SK[3]); X.fillStyle=g; X.fillRect(0,0,w,h); }
  // rain clouds: dark masses lit from below by the city
  if(!o.noClouds&&!o.noSky) for(let k=0;k<12;k++){ const cx=S.R(500+k)*w*1.2-w*.1, cy=LAY[0].y*(.1+.6*S.R(520+k)), cw=320+S.R(540+k)*560, ch=50+S.R(560+k)*60, sp=cloudSprite(S,k,cw,ch,Math.pow(cy/LAY[0].y,1.3)); X.globalAlpha=.92; X.drawImage(sp,cx-sp.width/2,cy-sp.height/2); X.globalAlpha=1; }
  // the glow of the city on the low sky
  if(!o.noSky){ g=X.createLinearGradient(0,LAY[0].y-420,0,LAY[0].y); g.addColorStop(0,'rgba(200,90,150,0)'); g.addColorStop(1,'rgba(210,100,150,.4)'); X.fillStyle=g; X.fillRect(0,LAY[0].y-420,w,420); }
  const wins=o.wins||cityWindows(S);
  rows.forEach((row,li)=>{ if(o.onlyRow!=null&&li!==o.onlyRow) return; const L=LAY[li], haze=[.62,.46,.3,.14,0][li], s=L.s;
    const face=_mx('#120e30','#4a3c84',haze), sideC=_mx('#0a0820','#3a2e6c',haze), rim=`rgba(${li<2?'200,170,240':'230,170,230'},${.25+.2*li/4})`;
    row.forEach(b=>{ const {x,top,bot}=b, bw=b.w, sw=bw*.12;
      X.save();
      // silhouette with roof shape
      const path=new Path2D(); const tx=b.roof==='step'?bw*.3:0;
      if(b.roof==='step'){ path.rect(x,top+bw*.3,bw,bot-top); path.rect(x+bw*.18,top+bw*.12,bw*.64,bw*.2); path.rect(x+bw*.34,top,bw*.32,bw*.14); }
      else if(b.roof==='spire'){ path.rect(x,top,bw,bot-top); path.moveTo(x+bw*.2,top); path.lineTo(x+bw*.5,top-bw*.9); path.lineTo(x+bw*.8,top); path.closePath(); }
      else if(b.roof==='slant'){ path.moveTo(x,top+bw*.25); path.lineTo(x+bw,top); path.lineTo(x+bw,bot); path.lineTo(x,bot); path.closePath(); }
      else path.rect(x,top,bw,bot-top);
      // facade: a little lighter toward the street (light from below)
      const fg=X.createLinearGradient(0,top,0,L.y); fg.addColorStop(0,face); fg.addColorStop(1,_mx('#2a1e52','#5a4a90',haze)); X.fillStyle=fg; X.fill(path);
      // the side face in shade
      X.save(); X.clip(path); X.fillStyle=sideC; if(b.side>0) X.fillRect(x+bw-sw,top-bw,sw,bot-top+bw); else X.fillRect(x,top-bw,sw,bot-top+bw);
      // street glow climbing the lower facade
      const sg=X.createLinearGradient(0,L.y-160*s,0,L.y); sg.addColorStop(0,'rgba(230,120,180,0)'); sg.addColorStop(1,`rgba(230,120,180,${.22+.1*(1-haze)})`); X.fillStyle=sg; X.fillRect(x,L.y-160*s,bw,160*s+10);
      X.restore();
      // rim light along the roof edge and the lit side edge
      X.strokeStyle=rim; X.lineWidth=Math.max(1,1.6*s); X.beginPath();
      if(b.roof==='slant'){ X.moveTo(x,top+bw*.25); X.lineTo(x+bw,top); } else if(b.roof==='spire'){ X.moveTo(x+bw*.2,top); X.lineTo(x+bw*.5,top-bw*.9); X.lineTo(x+bw*.8,top); } else { X.moveTo(x+(b.roof==='step'?bw*.34:0),top); X.lineTo(x+(b.roof==='step'?bw*.66:bw),top); }
      X.stroke(); X.fillStyle=rim; X.fillRect(b.side>0?x+bw-sw-1.2*s:x+sw,top+tx,Math.max(1,1.2*s),L.y-top-tx);
      X.restore();
      // rooftop clutter
      const rt=top+(b.roof==='step'?0:0), rc=_mx('#0c0a24','#3a2e6c',haze);
      if(b.roof==='flat'||b.roof==='step'){ const ry=b.roof==='step'?top:top;
        if(b.tank){ const tw=Math.min(bw*.28,46*s), tx2=x+bw*(.15+.5*b.k); X.fillStyle=rc; X.fillRect(tx2,ry-tw*1.05,tw,tw*.75); X.beginPath(); X.moveTo(tx2-2*s,ry-tw*1.05); X.lineTo(tx2+tw/2,ry-tw*1.4); X.lineTo(tx2+tw+2*s,ry-tw*1.05); X.fill(); X.fillRect(tx2+2*s,ry-tw*.3,2.5*s,tw*.3); X.fillRect(tx2+tw-4.5*s,ry-tw*.3,2.5*s,tw*.3);
          X.fillStyle=rim; X.fillRect(tx2,ry-tw*1.05,Math.max(1,s),tw*.75); }
        for(let a=0;a<b.ac;a++){ const ax=x+bw*(.55+.15*a)-8*s; X.fillStyle=rc; X.fillRect(ax,ry-9*s,14*s,9*s); }
        if(b.rail){ X.strokeStyle=rc; X.lineWidth=Math.max(.8,1.2*s); X.beginPath(); X.moveTo(x,ry-8*s); X.lineTo(x+bw*.95,ry-8*s); for(let q=x;q<x+bw;q+=10*s){ X.moveTo(q,ry); X.lineTo(q,ry-8*s); } X.stroke(); } }
      if(b.ant){ const ax=x+bw*(.25+.5*b.k), ah=(50+60*b.k)*s*(b.roof==='spire'?1.4:1), ay=b.roof==='spire'?top-bw*.9:b.roof==='step'?top:top+(b.roof==='slant'?bw*.25*(1-(ax-x)/bw):0);
        X.strokeStyle=rc; X.lineWidth=Math.max(1,2*s); X.beginPath(); X.moveTo(ax,ay); X.lineTo(ax,ay-ah); X.moveTo(ax-8*s,ay-ah*.6); X.lineTo(ax+8*s,ay-ah*.6); X.stroke(); b.beacon=[ax,ay-ah]; }
      if(b.bill){ const bx=x+bw*.1, bw2=bw*.8, bh2=bw2*.42, by=top-bh2-14*s; X.strokeStyle=rc; X.lineWidth=Math.max(1,2*s); X.beginPath(); for(const q of [.15,.5,.85]){ X.moveTo(bx+bw2*q,top); X.lineTo(bx+bw2*q,by+bh2); } X.stroke();
        const bc=['#ff6ab4','#5ac8ff','#ffb04a'][Math.floor(b.k*3)]; X.fillStyle='#1a1430'; X.fillRect(bx,by,bw2,bh2); const bgr=X.createLinearGradient(bx,by,bx+bw2,by+bh2); bgr.addColorStop(0,bc); bgr.addColorStop(1,'#2a2050'); X.globalAlpha=.75; X.fillStyle=bgr; X.fillRect(bx+3*s,by+3*s,bw2-6*s,bh2-6*s); X.globalAlpha=1; { const hx=bx+bw2*(.3+.4*b.k), hy=by+bh2*.45, hg=X.createRadialGradient(hx,hy,0,hx,hy,bh2*.6); hg.addColorStop(0,'rgba(255,250,240,.55)'); hg.addColorStop(1,'rgba(255,250,240,0)'); X.fillStyle=hg; X.fillRect(bx+3*s,by+3*s,bw2-6*s,bh2-6*s); }
        X.fillStyle='rgba(255,255,255,.45)'; X.fillRect(bx+bw2*.1,by+bh2*.74,bw2*.42,bh2*.07); X.fillStyle='rgba(20,10,40,.35)'; X.fillRect(bx+3*s,by+bh2-10*s,bw2-6*s,7*s);
        gl.fillStyle=bc; gl.globalAlpha=.35; gl.fillRect(bx,by,bw2,bh2); gl.globalAlpha=1; }
    });
    // windows of this row
    wins.forEach(wd=>{ if(wd.li!==li) return; const on=o.winOn?o.winOn(wd):wd.lit; const b=wd.b; if(wd.y>b.bot) return;
      if(on){ const c=o.colOf?o.colOf(wd):wd.col; const gw=X.createLinearGradient(0,wd.y,0,wd.y+wd.h); gw.addColorStop(0,c[1]); gw.addColorStop(1,c[0]); X.fillStyle=gw; X.globalAlpha=(1-haze*.55)*(wd.band&&li>=3?.55:1); X.fillRect(wd.x,wd.y,wd.w,wd.h);
        if(wd.band){ X.globalAlpha=1; X.fillStyle='rgba(20,14,50,.55)'; for(let q=wd.x+14*s;q<wd.x+wd.w;q+=22*s) X.fillRect(q,wd.y,Math.max(1,2*s),wd.h); }
        if(wd.curtain&&!wd.band){ X.fillStyle='rgba(60,30,60,.35)'; X.fillRect(wd.x,wd.y,wd.w*.45,wd.h); } X.globalAlpha=1;
        gl.fillStyle=c[0]; gl.globalAlpha=.55*(1-haze*.5); gl.fillRect(wd.x-wd.w*.3,wd.y-wd.h*.2,wd.w*1.6,wd.h*1.4); gl.globalAlpha=1; }
      else if(li>=2){ X.fillStyle=`rgba(80,70,140,${.18+.1*(li-2)})`; X.fillRect(wd.x,wd.y,wd.w,wd.h); } });
    // vertical neon signs on the near rows
    row.forEach(b=>{ if(!b.neon) return; const s=b.s, nx=b.side>0?b.x+4*s:b.x+b.w-30*s, txt=['BAR','CAFE','24H','INN','HOTEL'][Math.floor(b.k*5)], nh=txt.length*30*s+16*s, ny=Math.min(b.top+40*s+b.k*120*s,b.bot-nh-10); const col=['#ff5cb4','#3fc6ff','#ffb347','#ff5f8a','#8affc8'][Math.floor(b.k*5)];
      X.fillStyle='#0e0b26'; X.fillRect(nx,ny,26*s,nh); X.save(); X.font=`900 ${24*s}px "Inter",sans-serif`; X.textAlign='center'; X.textBaseline='middle'; X.shadowColor=col; X.shadowBlur=14*s; X.fillStyle='#fff';
      txt.split('').forEach((ch,i)=>X.fillText(ch,nx+13*s,ny+8*s+15*s+i*30*s)); X.restore(); gl.fillStyle=col; gl.globalAlpha=.8; gl.fillRect(nx-8*s,ny-8*s,42*s,nh+16*s); gl.globalAlpha=1; });
    // this row's window and neon glow, bloomed now so the nearer rows cover it
    X.save(); X.globalCompositeOperation='lighter'; X.filter='blur(5px)'; X.globalAlpha=.65; X.drawImage(GL,0,0); X.filter='blur(18px)'; X.globalAlpha=.4; X.drawImage(GL,0,0); X.restore(); gl.clearRect(0,0,w,h);
    // glowing mist from the streets at the foot of this row (it silhouettes the next row against it)
    const mg=X.createLinearGradient(0,L.y-(150-20*li)*1.2,0,L.y+20); const MC=o.mist||[200,110,170]; mg.addColorStop(0,`rgba(${MC},0)`); mg.addColorStop(.7,`rgba(${MC},${.32-.06*li})`); mg.addColorStop(1,`rgba(${MC.map(v=>Math.min(255,v+30))},${.42-.08*li})`); X.fillStyle=mg; if(li<4) X.fillRect(0,L.y-(150-20*li)*1.2,w,(150-20*li)*1.2+20);
  });
  // a faint painted grain
  if(!o.noSky) for(let i=0;i<9000;i++){ const x=S.R(9000+i)*w, y=S.R(19000+i)*h; X.fillStyle=S.R(29000+i)<.5?'rgba(255,240,255,.035)':'rgba(0,0,20,.05)'; X.fillRect(x,y,2,2); }
  return wins; }
// red aviation beacons on the antennas, blinking
function cityBeacons(X,S,t){ S.rows.forEach(row=>row.forEach(b=>{ if(!b.beacon) return; const on=((t*.8+b.k)%1)<.45; if(!on) return; const s=b.s; X.fillStyle='#ff4a4a'; X.beginPath(); X.arc(b.beacon[0],b.beacon[1],2.4*s+1,0,7); X.fill(); glow(X,b.beacon[0],b.beacon[1],16*s+6,'rgba(255,70,70,A)',.7); })); }
// one rain cloud as a sprite: a dark mass of puffs, its underside lit by the city below, a cooler top edge
function cloudSprite(S,k,cw,ch,glowK){ const SW=Math.ceil(cw*1.5+ch*3), SH=Math.ceil(ch*3.2), cx=SW/2, cy=SH*.58, C=_C(SW,SH), c=C.getContext('2d');
  const puffs=[]; for(let m=0;m<10;m++){ const u=m/9; puffs.push([cx+(u-.5)*cw+S.R(600+k*9+m)*30, cy-Math.sin(u*Math.PI)*ch*.55+S.R(700+k*9+m)*14, ch*(.45+.55*Math.sin(u*Math.PI))*(.8+.4*S.R(800+k*9+m))]); }
  const fill=(cc,dy,col)=>{ cc.fillStyle=col; cc.beginPath(); puffs.forEach(([x,y,r])=>{ cc.moveTo(x+r*1.4,y+dy); cc.ellipse(x,y+dy,r*1.4,r,0,0,7); }); cc.fill(); cc.fillRect(cx-cw*.45,cy+dy-ch*.1,cw*.9,ch*.42); };
  const T=_C(SW,SH), t=T.getContext('2d'); fill(t,0,`rgb(${Math.round(26+18*glowK)},${Math.round(22+10*glowK)},${Math.round(62+16*glowK)})`);
  const U=_C(SW,SH), u=U.getContext('2d'); fill(u,0,`rgba(${Math.round(110+80*glowK)},${Math.round(60+30*glowK)},${Math.round(120+20*glowK)},${.55+.35*glowK})`); u.globalCompositeOperation='destination-out'; fill(u,-ch*.22,'#000'); t.drawImage(U,0,0);
  const V=_C(SW,SH), v=V.getContext('2d'); fill(v,0,'rgba(90,90,160,.35)'); v.globalCompositeOperation='destination-out'; fill(v,ch*.12,'#000'); t.drawImage(V,0,0);
  c.filter='blur(4px)'; c.drawImage(T,0,0); return C; }
