// ===== background v3: rainy night street in TRUE one-point perspective (a pinhole camera: every receding line meets one vanishing point),
// painted WITHOUT ink lines, the way anime background art is painted (only characters carry line art),
// with mirror-exact reflections on the wet road (the scene is re-projected with height negated) =====
const hx=c=>{ c=c.replace('#',''); return [0,2,4].map(i=>parseInt(c.slice(i,i+2),16)); };
const rgbA=(h,a='A')=>{ const c=hx(h); return `rgba(${c.join(',')},${a})`; };
const mixc=(a,b,t,al=1)=>{ const A=hx(a),B=hx(b); return `rgba(${A.map((v,i)=>Math.round(v+(B[i]-v)*t)).join(',')},${al})`; };

function bgStreet3(X,o={}){ SEED=o.seed||31;
  const f=o.f||1500, hc=o.hc||1.0, VX=o.vx||1100, VY=o.vy||500, CX=o.cx||0, LK=o.lightsK??1, wh=(a,c)=>{ const x=Math.sin(a*12.9898+c*78.233)*43758.5453; return x-Math.floor(x); }, RW=3.0, KW=.2, KH=.13, PW=5.2, ZEND=50, ZN=1.0, GF=3.4, FH=3.0;
  const P=(x,y,z,m=1)=>[VX+f*(x-CX)/z, VY+f*(hc-m*y)/z];               // world (x right, y up, z forward, metres) -> screen; m=-1 mirrors in the wet ground
  const yg=z=>VY+f*hc/z;                                           // screen y of the ground at depth z
  const poly=(C,pts)=>{ C.beginPath(); pts.forEach((p,i)=>i?C.lineTo(p[0],p[1]):C.moveTo(p[0],p[1])); C.closePath(); };
  const mk=()=>{ const c=document.createElement('canvas'); c.width=W; c.height=H; return c; };
  const facing=(C,m,z,fn)=>{ if(m>0){ fn(); return; } C.save(); C.translate(0,2*yg(z)); C.scale(1,-1); fn(); C.restore(); };   // camera-facing plane: its mirror is a flip about its ground line
  const HAZE='#4a3a8a', hz=z=>clamp((z-7)/50)*.6; const LETTERS=[];

  // ---------- scene data (generated once so the reflection matches the scene exactly) ----------
  const winCol=lit=>{ const r=R(); if(r>lit) return null; const q=R(); return q<.55?['#ffc56e','#ffe2a6']:q<.78?['#7fcfff','#d2f2ff']:['#ff7fc4','#ffc4e6']; };
  const SPEC={ L:[ [1,7.5,22,'#1b1949','grid','#ecd2a6',null,null],
      [7.5,13,13,'#221d54','balcony',null,null,['CAFE','#ff5cb4',12.2]],
      [13,19.5,17,'#1a1745','strip','#c9f1ff',null,['24H','#3fc6ff',18.9]],
      [19.5,26,10,'#262058','grid',null,'#3a7ad8',null],
      [26,33,13,'#1e1a4d','balcony','#ffcf8a',null,['BAR','#ffb347',32.2]],
      [33,41,8,'#241f57','grid',null,null,null],
      [41,50,11,'#1c1949','strip','#ffd79a',null,null] ],
    R:[ [1,9,19,'#1f1b52','balcony','#ffe0a8',null,null],
      [9,15,24,'#19174a','grid',null,null,['MOTEL','#ff5f8a',14.3]],
      [15,21,12,'#25205a','strip','#ffd08a','#e0a03a',null],
      [21,28,16,'#1c1a4c','grid','#c9f1ff',null,['HOPE','#ffb45a',27.3,[1]]],
      [28,36,9,'#221d55','balcony',null,null,null],
      [36,50,5.5,'#1e1a50','grid','#ffd79a',null,null] ] };
  const mkB=(spec,s)=>spec.map(([z0,z1,h,col,style,shop,awn,sign],i,arr)=>{ const b={s,z0,z1,h,col,style,shop,awn,sign,wins:[],acs:[],rails:[],side:i>0&&arr[i-1][2]<h,shut:[],tank:R()<.5,notes:[...Array(3)].map(()=>[R()*.8,.9+R()*.9,.25+R()*.3,.35+R()*.25,.18+R()*.2])};
    for(let yf=GF; yf+FH<=h+.05; yf+=FH){ const k=Math.round((yf-GF)/FH), lit=.46-k*.04;
      if(style==='strip'){ const n=Math.max(2,Math.round((z1-z0)/1.4)); for(let j=0;j<n;j++) b.wins.push({za:z0+.35+(z1-z0-.7)*j/n+.04,zb:z0+.35+(z1-z0-.7)*(j+1)/n-.04,ya:yf+.95,yb:yf+2.25,c:winCol(lit+.08),d:R()}); }
      else { const n=Math.max(1,Math.round((z1-z0)/1.8)), dz=(z1-z0)/n, tall=style==='balcony'; for(let j=0;j<n;j++){ b.wins.push({za:z0+dz*(j+.2),zb:z0+dz*(j+.8),ya:yf+(tall?.2:.85),yb:yf+(tall?2.3:2.35),c:winCol(lit),d:R()}); if(style==='grid'&&R()<.3) b.acs.push({za:z0+dz*(j+.22),y:yf+.2}); } }
      if(style==='balcony') b.rails.push(yf); }
    return b; });
  const BL=mkB(SPEC.L,-1), BR=mkB(SPEC.R,1);
  const towers=[]; for(let i=0;i<40;i++) towers.push({x:-260+i*13+R()*8,w:7+R()*12,h:20+R()*95,z:240+R()*320,l:[...Array(10)].map(()=>[R(),R(),R()])}); towers.sort((a,b)=>b.z-a.z);
  const poles=[14,22,38].map((z,i)=>({x:-(RW+.55),z,lamp:i<2}));
  const puddles=[]; for(let i=0;i<16;i++){ const z=3.2+Math.pow(R(),1.25)*26, x=(R()*2-1)*(RW-.5), r=.5+R()*1.5*Math.min(1,z/8); const pts=[]; for(let k=0;k<11;k++){ const t=k/11*Math.PI*2, rr=r*(.62+R()*.5); pts.push([x+Math.cos(t)*rr*1.25,z+Math.sin(t)*rr*.9]); } puddles.push(pts); }
  (o.puddles||[]).forEach(([x,z,rx,rz])=>{ const pts=[]; for(let k=0;k<12;k++){ const t=k/12*Math.PI*2, j=.8+R()*.32; pts.push([x+Math.cos(t)*rx*j,z+Math.sin(t)*rz*j]); } puddles.push(pts); });
  for(let i=0;i<5;i++){ const s=R()<.5?-1:1, z=7+R()*14, x=s*(RW+KW+.4+R()*1.2), r=.35+R()*.6; const pts=[]; for(let k=0;k<9;k++){ const t=k/9*Math.PI*2, rr=r*(.6+R()*.5); pts.push([x+Math.cos(t)*rr,z+Math.sin(t)*rr*.8]); } puddles.push(pts); }

  // ---------- painters ----------
  const sky=(C,m)=>{ const g=m>0?C.createLinearGradient(0,0,0,VY):C.createLinearGradient(0,2*VY,0,VY); const SKY=o.sky||['#06072a','#1c165a','#4f2c84','#9a4d92']; g.addColorStop(0,SKY[0]); g.addColorStop(.5,SKY[1]); g.addColorStop(.82,SKY[2]); g.addColorStop(1,SKY[3]); C.fillStyle=g; if(m>0) C.fillRect(0,0,W,VY+3); else C.fillRect(0,VY,W,H-VY); };
  const skyline=(C,m)=>{ towers.forEach(t=>facing(C,m,t.z,()=>{ const a=P(t.x,0,t.z), c=P(t.x+t.w,t.h,t.z); C.fillStyle=mixc('#2a2068','#6a3f9a',.45); C.fillRect(a[0],c[1],c[0]-a[0],a[1]-c[1]);
      t.l.forEach(([u,v,q])=>{ if(q<.45) return; C.fillStyle=q>.8?'rgba(255,214,150,.75)':'rgba(255,170,220,.5)'; C.fillRect(lerp(a[0],c[0],u)-1,lerp(a[1],c[1],v*.9),2.2,1.6); });
      if(t.h>80){ C.fillStyle='rgba(255,70,90,.9)'; C.fillRect((a[0]+c[0])/2-1.5,c[1]-3,3,3); } })); };
  const endHall=(C,m)=>{ const z=ZEND, h=4.6; facing(C,m,z,()=>{ const a=P(-30,0,z), c=P(30,h,z); let g=C.createLinearGradient(0,c[1],0,a[1]); g.addColorStop(0,'#2a2262'); g.addColorStop(1,'#3a2c72'); C.fillStyle=g; C.fillRect(a[0],c[1],c[0]-a[0],a[1]-c[1]);
      for(let i=-9;i<=9;i++){ if(Math.abs(i)<1) continue; const w0=P(i*1.6-.45,1.6,z), w1=P(i*1.6+.45,3.4,z); C.fillStyle=(i*7+3)%5===0?'#ffcf86':'#1e1850'; C.fillRect(w0[0],w1[1],w1[0]-w0[0],w0[1]-w1[1]); }
      const d0=P(-1.1,0,z), d1=P(1.1,2.7,z); g=C.createLinearGradient(0,d1[1],0,d0[1]); g.addColorStop(0,'#ffe2a0'); g.addColorStop(1,'#fff6dc'); C.fillStyle=g; C.fillRect(d0[0],d1[1],d1[0]-d0[0],d0[1]-d1[1]);
      glow(C,(d0[0]+d1[0])/2,(d0[1]+d1[1])/2,60,'rgba(255,205,130,A)',.55);
      // rooftop sign frame with the neon words
      const f0=P(-4.6,h,z), f1=P(4.6,h+3.5,z); C.fillStyle='#120e30'; [[-4.2],[4.0]].forEach(([x])=>{ const p=P(x,h,z), q=P(x+.18,h+3.4,z); C.fillRect(p[0],q[1],q[0]-p[0],p[1]-q[1]); });
      C.fillStyle='rgba(18,14,48,.85)'; C.fillRect(f0[0],f1[1],f1[0]-f0[0],(f0[1]-f1[1])*.92);
      const neon=(t,y,sz,col,gl)=>{ C.save(); C.font=`900 ${sz}px "Inter Display","Inter",sans-serif`; C.textAlign='center'; C.textBaseline='middle'; C.letterSpacing='2px'; C.shadowColor=gl; C.shadowBlur=24; C.lineWidth=sz*.16; C.strokeStyle=col; C.lineJoin='round'; const sx=P(0,0,z)[0]; C.strokeText(t,sx,y); C.shadowBlur=8; C.lineWidth=sz*.055; C.strokeStyle='#fff'; C.strokeText(t,sx,y); C.restore(); };
      neon('JESUS CHRIST',P(0,h+2.55,z)[1],27,'#6aa6ff','#3a7bff'); neon('LOVES YOU',P(0,h+1.15,z)[1],33,'#ff6ad8','#ff2fb8'); }); };
  const bld=(C,b,m)=>{ const T=mk(), c=T.getContext('2d'), s=b.s, Xf=s*PW, F=(z,y)=>P(Xf,y,z,m), {z0,z1,h}=b, zm=(z0+z1)/2, lw=z=>Math.max(.5,16/z);
    if(b.side){ poly(c,[P(Xf,0,z0,m),P(Xf+s*14,0,z0,m),P(Xf+s*14,h,z0,m),P(Xf,h,z0,m)]); c.fillStyle=mixc(b.col,'#05041a',.5); c.fill(); }
    poly(c,[F(z0,0),F(z1,0),F(z1,h),F(z0,h)]); { const a=F(zm,0), q=F(zm,h); const g=c.createLinearGradient(a[0],a[1],q[0],q[1]); g.addColorStop(0,mixc(b.col,'#8a62b4',.4)); g.addColorStop(Math.min(.9,5/h),b.col); g.addColorStop(1,mixc(b.col,'#04031a',.45)); c.fillStyle=g; c.fill(); }
    // floor ledges (a darker band with a thin lit underside: the street light comes from below)
    for(let yf=GF; yf<h-.5; yf+=FH){ poly(c,[F(z0,yf-.16),F(z1,yf-.16),F(z1,yf),F(z0,yf)]); c.fillStyle='rgba(8,6,30,.45)'; c.fill(); c.strokeStyle='rgba(170,150,240,.22)'; c.lineWidth=lw(zm)*.8; c.beginPath(); const p=F(z0,yf-.16), q=F(z1,yf-.16); c.moveTo(p[0],p[1]); c.lineTo(q[0],q[1]); c.stroke(); }
    // windows
    b.wins.forEach(w0=>{ const hk=wh(w0.za*1.7+s*3.1,w0.ya*2.3); let wc=w0.c; if(LK<1&&wc&&hk>LK) wc=null; if(LK>1&&!wc&&hk<(LK-1)*.75) wc=hk<.25?['#ffcf86','#fff0c8']:['#ffbe78','#ffe2b0']; const w=Object.assign({},w0,{c:wc});
      const q=[F(w.za,w.ya),F(w.zb,w.ya),F(w.zb,w.yb),F(w.za,w.yb)]; poly(c,q);
      if(w.c){ const a=F((w.za+w.zb)/2,w.ya), t=F((w.za+w.zb)/2,w.yb); const g=c.createLinearGradient(a[0],a[1],t[0],t[1]); g.addColorStop(0,w.c[1]); g.addColorStop(1,w.c[0]); c.fillStyle=g; c.fill();
        if(w.d<.35){ poly(c,[F(w.za,w.ya),F(lerp(w.za,w.zb,.42),w.ya),F(lerp(w.za,w.zb,.42),w.yb),F(w.za,w.yb)]); c.fillStyle='rgba(60,20,60,.35)'; c.fill(); }
        else if(w.d<.55){ c.strokeStyle='rgba(60,30,60,.3)'; c.lineWidth=lw(w.za)*.6; for(let y=w.ya+.15;y<w.yb;y+=.22){ const p=F(w.za,y), r=F(w.zb,y); c.beginPath(); c.moveTo(p[0],p[1]); c.lineTo(r[0],r[1]); c.stroke(); } } }
      else { const a=F(w.za,w.yb), t=F(w.za,w.ya); const g=c.createLinearGradient(a[0],a[1],t[0],t[1]); g.addColorStop(0,'#2c2766'); g.addColorStop(.5,'#16143c'); g.addColorStop(1,'#121032'); c.fillStyle=g; c.fill(); }
      poly(c,q); c.strokeStyle='rgba(6,4,24,.6)'; c.lineWidth=lw(w.za); c.stroke();
      const s0=F(w.za,w.ya-.06), s1=F(w.zb,w.ya-.06); c.strokeStyle='rgba(190,180,255,.18)'; c.lineWidth=lw(w.za)*1.2; c.beginPath(); c.moveTo(s0[0],s0[1]); c.lineTo(s1[0],s1[1]); c.stroke(); });
    // balconies: underside slab + railing (we look up at them: the camera is 1 m above the ground)
    b.rails.forEach(yf=>{ const za=z0+.25, zb=z1-.25, Xi=Xf-s*.9; poly(c,[P(Xf,yf,za,m),P(Xf,yf,zb,m),P(Xi,yf,zb,m),P(Xi,yf,za,m)]); c.fillStyle='#120f36'; c.fill();
      poly(c,[P(Xi,yf,za,m),P(Xi,yf,zb,m),P(Xi,yf+1.05,zb,m),P(Xi,yf+1.05,za,m)]); c.fillStyle='rgba(22,18,56,.78)'; c.fill();
      c.strokeStyle='rgba(120,110,200,.35)'; c.lineWidth=lw(za)*.5; for(let z=za;z<zb;z+=.35){ const p=P(Xi,yf,z,m), r=P(Xi,yf+1.05,z,m); c.beginPath(); c.moveTo(p[0],p[1]); c.lineTo(r[0],r[1]); c.stroke(); }
      c.strokeStyle='rgba(190,180,255,.5)'; c.lineWidth=lw(za)*1.1; { const p=P(Xi,yf+1.05,za,m), r=P(Xi,yf+1.05,zb,m); c.beginPath(); c.moveTo(p[0],p[1]); c.lineTo(r[0],r[1]); c.stroke(); }
      poly(c,[P(Xf,yf,za,m),P(Xi,yf,za,m),P(Xi,yf+1.05,za,m),P(Xf,yf+1.05,za,m)]); c.fillStyle='rgba(14,12,40,.85)'; c.fill(); });
    // air conditioners (3 faces: underside, side facing us, front)
    b.acs.forEach(a=>{ const Xi=Xf-s*.38, za=a.za, zb=a.za+.8, y=a.y; poly(c,[P(Xf,y,za,m),P(Xf,y,zb,m),P(Xi,y,zb,m),P(Xi,y,za,m)]); c.fillStyle='#24204e'; c.fill();
      poly(c,[P(Xi,y,za,m),P(Xi,y,zb,m),P(Xi,y+.58,zb,m),P(Xi,y+.58,za,m)]); c.fillStyle='#6c68a4'; c.fill();
      poly(c,[P(Xf,y,za,m),P(Xi,y,za,m),P(Xi,y+.58,za,m),P(Xf,y+.58,za,m)]); c.fillStyle='#3e3a74'; c.fill(); });
    // drain pipe at the far corner
    { const p=F(z1-.12,0), q=F(z1-.12,h); c.strokeStyle='rgba(10,8,30,.7)'; c.lineWidth=lw(z1)*2.2; c.beginPath(); c.moveTo(p[0],p[1]); c.lineTo(q[0],q[1]); c.stroke(); c.strokeStyle='rgba(160,150,230,.25)'; c.lineWidth=lw(z1)*.7; c.stroke(); }
    // ground floor: a lit shop or a closed shutter
    if(b.shop){ const za=z0+.35, zb=z1-.35, q=[F(za,.2),F(zb,.2),F(zb,2.55),F(za,2.55)]; poly(c,q); const a=F(zm,.2), t=F(zm,2.55); let g=c.createLinearGradient(a[0],a[1],t[0],t[1]); const nr=zm<9; g.addColorStop(0,mixc(b.shop,'#ffffff',nr?.05:.3)); g.addColorStop(.5,mixc(b.shop,'#8a6aa0',nr?.35:.12)); g.addColorStop(1,mixc(b.shop,'#5a3a58',nr?.6:.35)); c.fillStyle=g; c.fill();
      if(zm>=14){ c.fillStyle='rgba(70,40,70,.35)'; for(const y of [.85,1.5]){ poly(c,[F(za,y),F(lerp(za,zb,.7),y),F(lerp(za,zb,.7),y+.12),F(za,y+.12)]); c.fill(); } }
      else { // a late-night shop seen through the glass: drinks fridge, shelves of small goods with price tags, ceiling lights; soft focus, toned by the glass
        const hsh=(p,r)=>{ const x=Math.sin(p*91.7+r*47.3)*43758.55; return x-Math.floor(x); };
        const GOODS=['#c86a6a','#e8d8b8','#6a9ab8','#d8a060','#8ab89a','#f0ece0','#b87aa0','#a08060','#e06a40','#5a7ab0','#d8c070','#9a6ac0'];
        const T2=mk(), c2=T2.getContext('2d'), qd=(a1,y1,a2,y2)=>poly(c2,[F(a1,y1),F(a2,y1),F(a2,y2),F(a1,y2)]);
        { poly(c2,q); const a=F(zm,.2), t=F(zm,2.55), g=c2.createLinearGradient(a[0],a[1],t[0],t[1]); g.addColorStop(0,'rgba(60,30,60,.45)'); g.addColorStop(.45,'rgba(120,80,110,.12)'); g.addColorStop(.85,'rgba(255,246,228,.35)'); g.addColorStop(1,'rgba(255,250,240,.55)'); c2.fillStyle=g; c2.fill(); }
        c2.fillStyle='rgba(255,250,235,.9)'; for(let z=za+.3;z<zb-.4;z+=1.25){ qd(z,2.3,z+.85,2.37); c2.fill(); }
        const fz0=za+.08, fz1=Math.min(zb-.6,za+1.35); qd(fz0,.22,fz1,2.12); c2.fillStyle='rgba(222,238,255,.95)'; c2.fill();
        for(let y=.36;y<2.0;y+=.25){ for(let z=fz0+.04;z<fz1-.05;z+=.068){ const hh=.11+hsh(z,y)*.08; qd(z,y,z+.044,y+hh); c2.fillStyle=['#d84a5a','#3a8ad8','#f0c040','#5ab07a','#f4f0e0','#e07a30'][Math.floor(hsh(y*3.1,z*1.7)*6)]; c2.fill(); }
          qd(fz0,y-.025,fz1,y); c2.fillStyle='rgba(120,130,170,.85)'; c2.fill(); }
        c2.strokeStyle='rgba(80,90,130,.95)'; c2.lineWidth=lw(fz0)*1.3; for(let k=0;k<=2;k++){ const z=lerp(fz0,fz1,k/2), p=F(z,.22), r=F(z,2.12); c2.beginPath(); c2.moveTo(p[0],p[1]); c2.lineTo(r[0],r[1]); c2.stroke(); }
        for(const y of [.3,.7,1.1,1.5]){ let z=fz1+.14; while(z<zb-.08){ const w=.045+hsh(z,y)*.08, hh=.07+hsh(y,z)*.17; qd(z,y+.035,z+w,y+.035+hh); c2.fillStyle=GOODS[Math.floor(hsh(z*3.3,y*1.9)*GOODS.length)]; c2.fill();
            if(hsh(z,y*2)>.5){ qd(z,y+.035+hh-.02,z+w,y+.035+hh); c2.fillStyle='rgba(255,255,255,.35)'; c2.fill(); } z+=w+.01; }
          qd(fz1+.1,y,zb,y+.035); c2.fillStyle='rgba(236,228,242,.92)'; c2.fill();
          for(let z=fz1+.2;z<zb-.1;z+=.32){ qd(z,y,z+.055,y+.03); c2.fillStyle='rgba(255,214,90,.95)'; c2.fill(); } }
        qd(fz1+.3,1.82,fz1+.75,2.18); c2.fillStyle='rgba(230,90,110,.7)'; c2.fill(); qd(fz1+.9,1.86,fz1+1.25,2.16); c2.fillStyle='rgba(90,150,220,.6)'; c2.fill();   // posters on the back wall
        const T3=mk(), c3=T3.getContext('2d'); c3.save(); poly(c3,q); c3.clip(); c3.filter='blur(1.2px)'; c3.drawImage(T2,0,0); c3.restore();
        c3.globalCompositeOperation='source-atop'; c3.fillStyle=rgbA(b.shop,.2); c3.fillRect(0,0,W,H); c.drawImage(T3,0,0);
        c.save(); c.globalCompositeOperation='screen'; for(const k of [.18,.6]){ const a1=lerp(za,zb,k); poly(c,[F(a1,.2),F(a1+.3,.2),F(a1+.85,2.55),F(a1+.55,2.55)]); c.fillStyle='rgba(255,255,255,.1)'; c.fill(); } c.restore();
        poly(c,[F(za,.0),F(zb,.0),F(zb,.22),F(za,.22)]); c.fillStyle='#2a2450'; c.fill(); }
      c.strokeStyle='rgba(40,24,50,.55)'; c.lineWidth=lw(za)*1.4; for(let z=za;z<=zb+.01;z+=(zb-za)/Math.max(1,Math.round((zb-za)/1.6))){ const p=F(z,.2), r=F(z,2.55); c.beginPath(); c.moveTo(p[0],p[1]); c.lineTo(r[0],r[1]); c.stroke(); }
      const fa=[F(z0+.2,2.68),F(z1-.2,2.68),F(z1-.2,3.2),F(z0+.2,3.2)]; poly(c,fa); c.fillStyle=mixc(b.shop,'#ffffff',.35); c.fill();
      if(zm<14){ poly(c,fa); c.fillStyle='#2c3f86'; c.fill(); poly(c,[F(z0+.2,2.7),F(z1-.2,2.7),F(z1-.2,2.75),F(z0+.2,2.75)]); c.fillStyle='#f2c64a'; c.fill();
        for(let z=z0+.9;z<z1-.6;z+=2.4){ const p=F(z,2.95), r=Math.abs(F(z+.22,2.95)[0]-p[0])*.5+.5, rv=Math.abs(F(z,3.12)[1]-p[1]); c.fillStyle='#fff6d8'; c.beginPath(); c.ellipse(p[0],p[1],r,rv,0,0,7); c.fill(); c.fillStyle='#2c3f86'; c.beginPath(); c.ellipse(p[0]+r*.45,p[1]-rv*.15,r*.85,rv*.85,0,0,7); c.fill(); } }
      c.save(); c.globalCompositeOperation='lighter'; c.filter='blur(10px)'; c.globalAlpha=(zm<9?.12:.3)*Math.min(1.6,LK); poly(c,q); c.fillStyle=b.shop; c.fill(); c.restore();
      if(LK<1){ poly(c,q); c.fillStyle=`rgba(14,10,36,${(1-LK)*.75})`; c.fill(); } }
    else { const za=z0+.3, zb=z1-.3; poly(c,[F(za,0),F(zb,0),F(zb,2.75),F(za,2.75)]); c.fillStyle='#3f3a78'; c.fill(); c.strokeStyle='rgba(20,16,50,.5)'; c.lineWidth=lw(za)*.6; for(let y=.12;y<2.75;y+=.14){ const p=F(za,y), r=F(zb,y); c.beginPath(); c.moveTo(p[0],p[1]); c.lineTo(r[0],r[1]); c.stroke(); }
      poly(c,[F(za,2.75),F(zb,2.75),F(zb,3.05),F(za,3.05)]); c.fillStyle='#2a2560'; c.fill();
      b.notes.forEach(([u,y,w,hh,a])=>{ const p=lerp(za,zb,u); poly(c,[F(p,y),F(p+w,y),F(p+w,y+hh),F(p,y+hh)]); c.fillStyle=`rgba(200,195,235,${a})`; c.fill(); }); }
    // awning (striped, its underside lit warm by the shop)
    if(b.awn){ const za=z0+.25, zb=z1-.25, Xi=Xf-s*1.15, n=Math.max(3,Math.round((zb-za)/.45));
      for(let j=0;j<n;j++){ const a=lerp(za,zb,j/n), e=lerp(za,zb,(j+1)/n); poly(c,[P(Xf,3.25,a,m),P(Xf,3.25,e,m),P(Xi,2.8,e,m),P(Xi,2.8,a,m)]); c.fillStyle=j%2?b.awn:mixc(b.awn,'#fff4e0',.7); c.fill(); }
      poly(c,[P(Xf,3.25,za,m),P(Xf,3.25,zb,m),P(Xi,2.8,zb,m),P(Xi,2.8,za,m)]); c.fillStyle='rgba(255,190,120,.22)'; c.fill();
      poly(c,[P(Xi,2.8,za,m),P(Xi,2.8,zb,m),P(Xi,2.52,zb,m),P(Xi,2.52,za,m)]); c.fillStyle=mixc(b.awn,'#000000',.25); c.fill(); }
    // rooftop props: water tank or antenna, set back from the edge (camera-facing silhouettes)
    { const zr=zm, xr=Xf+s*2.5; facing(c,m,zr,()=>{ const base=P(xr,h,zr); const u=f/zr; c.fillStyle='#0f0c2c';
      if(b.tank){ c.fillRect(base[0]-u*.9,base[1]-u*2.4,u*1.8,u*1.5); c.fillRect(base[0]-u*.8,base[1]-u*.9,u*.12,u*.9); c.fillRect(base[0]+u*.68,base[1]-u*.9,u*.12,u*.9); c.beginPath(); c.ellipse(base[0],base[1]-u*2.4,u*.9,u*.18,0,0,7); c.fill(); }
      else { c.fillRect(base[0]-u*.05,base[1]-u*3.2,u*.1,u*3.2); c.fillRect(base[0]-u*.7,base[1]-u*2.6,u*1.4,u*.07); c.fillRect(base[0]-u*.45,base[1]-u*2.0,u*.9,u*.07); } }); }
    // vertical sign sticking out over the pavement, facing us, readable
    if(b.sign){ const [txt,col,zs]=b.sign, x0=Xf, x1=Xf-s*.85, y0=3.4, y1=y0+.66*txt.length+.35; facing(c,m,zs,()=>{ const a=P(Math.min(x0,x1),y0,zs), q=P(Math.max(x0,x1),y1,zs), u=f/zs;
        c.fillStyle='#0e0b26'; c.fillRect(a[0],q[1],q[0]-a[0],a[1]-q[1]); c.fillStyle=mixc(col,'#0a0820',.8); c.fillRect(a[0]+u*.07,q[1]+u*.07,q[0]-a[0]-u*.14,a[1]-q[1]-u*.14);
        c.save(); c.font=`900 ${u*.5}px "Inter Display","Inter",sans-serif`; c.textAlign='center'; c.textBaseline='middle'; c.shadowColor=col; c.shadowBlur=u*.5; c.fillStyle='#fff';
        txt.split('').forEach((ch,i)=>{ const on=(o.signOn||[]).includes(txt), dark=!on&&((b.sign[3]||[]).includes(i)||(LK<1&&wh(zs,i)>LK*.8)); if(m>0) LETTERS.push({txt,i,ch,x:(a[0]+q[0])/2,y:q[1]+u*(.18+.33+.66*i),size:u*.5,col,dark,hz:hz(zm)}); c.shadowBlur=dark?0:u*.5; c.fillStyle=dark?'#6a5a74':'#fff'; c.fillText(ch,(a[0]+q[0])/2,q[1]+u*(.18+.33+.66*i)); }); c.restore();
        glow(c,(a[0]+q[0])/2,(a[1]+q[1])/2,(a[1]-q[1])*.75,rgbA(col),(o.signOn||[]).includes(txt)?.5:.35*Math.min(1.5,LK));
        const br=P(Xf,y0+.4,zs), bt=P(Xf,y1-.3,zs); c.fillStyle='#0e0b26'; c.fillRect(br[0]-u*.06,bt[1],u*.12,br[1]-bt[1]); }); }
    // atmospheric perspective: further buildings sink into the haze
    c.globalCompositeOperation='source-atop'; c.fillStyle=mixc(HAZE,HAZE,0,hz(zm)); c.fillRect(0,0,W,H);
    C.drawImage(T,0,0); };
  const lampHead=(C,p,m)=>{ const hx=p.x+1.15, y=5.55; facing(C,m,p.z,()=>{ const q=P(hx,y,p.z), u=f/p.z; C.fillStyle='#120e2e'; C.beginPath(); C.ellipse(q[0],q[1],u*.36,u*.11,0,0,7); C.fill(); C.fillStyle='#fff3d0'; C.beginPath(); C.ellipse(q[0],q[1]+u*.06,u*.26,u*.06,0,0,7); C.fill(); glow(C,q[0],q[1]+u*.1,u*1.3,'rgba(255,214,150,A)',.75); glow(C,q[0],q[1]+u*.1,u*.4,'rgba(255,250,230,A)',.9); }); };
  const scene=(C,m)=>{ skyline(C,m); endHall(C,m); for(let i=BL.length-1;i>=0;i--) bld(C,BL[i],m); for(let i=BR.length-1;i>=0;i--) bld(C,BR[i],m); if(m<0) poles.forEach(p=>{ const u=f/p.z, b=P(p.x,0,p.z,m), t=P(p.x,10.5,p.z,m); C.fillStyle='#0d0a26'; C.fillRect(b[0]-u*.15,b[1],u*.3,t[1]-b[1]); if(p.lamp) lampHead(C,p,m); }); };

  // ---------- 1) sky + scene ----------
  sky(X,1); for(let i=0;i<110;i++){ X.fillStyle=`rgba(255,248,230,${(.15+R()*.55)*(o.noStars?0:1)})`; X.beginPath(); X.arc(R()*W,R()*360,.6+R()*1.4,0,7); X.fill(); }
  if(o.clearing){ const sd=SEED; X.save(); X.filter='blur(7px)'; for(let k=0;k<12;k++){ const hh=Math.sin(k*91.3)*43758.5; const r1=hh-Math.floor(hh), r2=(r1*7.13)%1, r3=(r1*3.71)%1; const x=r1*W, y=40+r2*300, w=200+r3*360;
      const cg=X.createLinearGradient(0,y-30,0,y+30); cg.addColorStop(0,'rgba(120,120,190,.55)'); cg.addColorStop(1,'rgba(60,50,120,.25)'); X.fillStyle=cg; X.beginPath(); X.ellipse(x,y,w,26+r2*20,0,0,7); X.fill(); } X.restore(); SEED=sd;
    for(let k=0;k<60;k++){ const hh=Math.sin(k*17.7+3)*43758.5, r1=hh-Math.floor(hh), r2=(r1*5.17)%1; X.fillStyle=`rgba(255,250,236,${.3+.6*r2})`; X.beginPath(); X.arc(r1*W,r2*380,1+r2*1.6,0,7); X.fill(); } }
  scene(X,1);
  // ---------- 2) ground: road, kerbs, pavements (painted, no ink) ----------
  const ROAD=[P(-RW,0,ZEND),P(RW,0,ZEND),P(RW,0,ZN),P(-RW,0,ZN)];
  { poly(X,ROAD); const g=X.createLinearGradient(0,VY,0,H); g.addColorStop(0,'#4a3478'); g.addColorStop(.25,'#2e2160'); g.addColorStop(1,'#140e34'); X.fillStyle=g; X.fill(); }
  for(const s of [-1,1]){ const Xa=s*(RW+KW), Xb=s*PW;
    poly(X,[P(Xa,KH,ZEND),P(Xb,KH,ZEND),P(Xb,KH,ZN),P(Xa,KH,ZN)]); X.fillStyle='#2a2462'; X.fill();
    for(let z=ZN;z<36;z+=.6) for(let k=0;k<4;k++){ const x0=lerp(Xa,Xb,k/4), x1=lerp(Xa,Xb,(k+1)/4); poly(X,[P(x0,KH,z),P(x1,KH,z),P(x1,KH,z+.6),P(x0,KH,z+.6)]); X.fillStyle=`rgba(${R()<.5?'150,140,230':'10,8,30'},${.04+R()*.07})`; X.fill(); }
    X.strokeStyle='rgba(12,10,36,.45)'; for(let z=ZN;z<36;z+=.6){ X.lineWidth=Math.max(.4,10/z); const p=P(Xa,KH,z), q=P(Xb,KH,z); X.beginPath(); X.moveTo(p[0],p[1]); X.lineTo(q[0],q[1]); X.stroke(); }
    for(let k=1;k<4;k++){ const x=lerp(Xa,Xb,k/4); X.lineWidth=1; const p=P(x,KH,ZN), q=P(x,KH,36); X.beginPath(); X.moveTo(p[0],p[1]); X.lineTo(q[0],q[1]); X.stroke(); }
    // kerb: top face and the side face toward the road, cut into stones
    poly(X,[P(s*RW,KH,ZEND),P(Xa,KH,ZEND),P(Xa,KH,ZN),P(s*RW,KH,ZN)]); X.fillStyle='#7d70c2'; X.fill();
    poly(X,[P(s*RW,0,ZEND),P(s*RW,KH,ZEND),P(s*RW,KH,ZN),P(s*RW,0,ZN)]); X.fillStyle='#4b4290'; X.fill();
    X.strokeStyle='rgba(20,14,50,.6)'; for(let z=ZN+.5;z<40;z+=1){ X.lineWidth=Math.max(.4,12/z); const p=P(s*RW,0,z), q=P(s*RW,KH,z), r=P(Xa,KH,z); X.beginPath(); X.moveTo(p[0],p[1]); X.lineTo(q[0],q[1]); X.lineTo(r[0],r[1]); X.stroke(); }
    X.strokeStyle='rgba(220,210,255,.35)'; X.lineWidth=1.4; { const p=P(s*RW,KH,ZN), q=P(s*RW,KH,ZEND); X.beginPath(); X.moveTo(p[0],p[1]); X.lineTo(q[0],q[1]); X.stroke(); }
    // gutter + drain grates
    poly(X,[P(s*(RW-.35),0,ZEND),P(s*RW,0,ZEND),P(s*RW,0,ZN),P(s*(RW-.35),0,ZN)]); X.fillStyle='rgba(10,6,30,.3)'; X.fill();
    for(let z=4+(s>0?3:0);z<44;z+=9){ poly(X,[P(s*(RW-.42),0,z),P(s*(RW-.04),0,z),P(s*(RW-.04),0,z+.7),P(s*(RW-.42),0,z+.7)]); X.fillStyle='#120c2c'; X.fill(); X.strokeStyle='rgba(150,140,230,.3)'; X.lineWidth=Math.max(.4,8/z); for(let k=1;k<6;k++){ const x=s*lerp(RW-.42,RW-.04,k/6), p=P(x,0,z), q=P(x,0,z+.7); X.beginPath(); X.moveTo(p[0],p[1]); X.lineTo(q[0],q[1]); X.stroke(); } } }
  // asphalt grain (denser + bigger near the camera)
  for(let i=0;i<7000;i++){ const y=VY+8+Math.pow(R(),.75)*(H-VY-8), x=R()*W, z=f*hc/(y-VY), xw=(x-VX)*z/f+CX; if(Math.abs(xw)>RW) continue; const sz=.4+(y-VY)/(H-VY)*2.2; X.fillStyle=R()<.5?`rgba(170,150,240,${.05+R()*.1})`:`rgba(5,3,20,${.1+R()*.15})`; X.fillRect(x,y,sz,sz*.6); }
  // road paint: worn edge lines + centre dashes
  const paint=(x0,x1,za,zb,a)=>{ poly(X,[P(x0,0,za),P(x1,0,za),P(x1,0,zb),P(x0,0,zb)]); X.fillStyle=`rgba(235,228,255,${a})`; X.fill(); };
  for(const s of [-1,1]) for(let z=ZN;z<ZEND;z+=2.2){ if(R()<.15) continue; paint(s*(RW-.62),s*(RW-.5),z,z+2.2*(.6+R()*.4),.32); }
  for(let z=2;z<ZEND;z+=8) paint(-.08,.08,z,z+3.2,.34);
  // manholes
  for(const [x,z] of [[-1.3,9],[1.4,21]]){ const c=P(x,0,z), u=f/z; X.fillStyle='#120c2e'; X.beginPath(); X.ellipse(c[0],c[1],u*.34,u*.34*hc/z,0,0,7); X.fill(); X.strokeStyle='rgba(160,150,230,.35)'; X.lineWidth=Math.max(.5,10/z); X.beginPath(); X.ellipse(c[0],c[1],u*.28,u*.28*hc/z,0,0,7); X.stroke(); }

  // ---------- 3) wet surface: reflectance mask (Fresnel: stronger toward the horizon), puddle mask ----------
  const WM=mk(), wm=WM.getContext('2d'); { const g=wm.createLinearGradient(0,VY,0,H); g.addColorStop(0,'rgba(0,0,0,.92)'); g.addColorStop(.3,'rgba(0,0,0,.55)'); g.addColorStop(1,'rgba(0,0,0,.3)'); poly(wm,ROAD); wm.fillStyle=g; wm.fill();
    const g2=wm.createLinearGradient(0,VY,0,H); g2.addColorStop(0,'rgba(0,0,0,.6)'); g2.addColorStop(1,'rgba(0,0,0,.14)'); wm.fillStyle=g2; for(const s of [-1,1]){ poly(wm,[P(s*RW,0,ZEND),P(s*PW,0,ZEND),P(s*PW,0,ZN),P(s*RW,0,ZN)]); wm.fill(); } }
  const PM=mk(), pm=PM.getContext('2d'); puddles.forEach(pd=>{ const pts=cr(pd.map(([x,z])=>P(x,0,z)),true,8); pathOf(pm,pts); pm.fillStyle='rgba(0,0,0,.95)'; pm.fill(); });
  const smear=(S,n=16,st=5)=>{ const T=mk(), t=T.getContext('2d'); t.globalCompositeOperation='lighter'; for(let k=0;k<n;k++){ t.globalAlpha=1/n; t.drawImage(S,0,(k-n*.35)*st); } return T; };
  // irregular row breakup (smoothed noise, not a sine: a sine reads as an artificial zig-zag)
  const RN=[]; { let v=0; for(let y=0;y<H;y++){ v=v*.55+(R()*2-1)*.45; RN.push(v); } }
  const ripple=(S,amp,ph=0)=>{ const T=mk(), t=T.getContext('2d'); const o=Math.floor(ph*37)%H; for(let y=0;y<H;y+=2){ const k=clamp((y-VY)/(H-VY)); const dx=RN[(y+o)%H]*amp*(.6+k*4.5); t.drawImage(S,0,y,W,2,dx,y,W,2); } return T; };
  const masked=(S,M)=>{ const t=S.getContext('2d'); t.globalCompositeOperation='destination-in'; t.drawImage(M,0,0); return S; };
  const reflectInto=(RF,a=1,ph=0,ch=null)=>{ const soft=masked(ripple(ch?smear(RF,ch.n,ch.st):smear(RF),1.2,ph),WM); X.save(); X.globalAlpha=a*(ch?ch.k:1); X.filter='blur(1.2px)'; X.drawImage(soft,0,0); X.restore();
    const sharp=masked(ripple(RF,.35,ph),PM); X.save(); X.globalAlpha=a*(ch?.85:1); if(ch) X.filter='blur(.6px)'; X.drawImage(sharp,0,0); X.restore(); };
  { const RF=mk(), rc=RF.getContext('2d'); sky(rc,-1); scene(rc,-1); reflectInto(RF,1,o.t||0); }
  // puddle edges: a dark wet rim and a thin light lip on the far side
  puddles.forEach(pd=>{ const pts=cr(pd.map(([x,z])=>P(x,0,z)),true,8); pathOf(X,pts); X.strokeStyle='rgba(8,4,24,.22)'; X.lineWidth=2.5; X.stroke(); X.save(); X.clip(); X.strokeStyle='rgba(210,200,255,.14)'; X.lineWidth=1.6; X.translate(0,1.5); pathOf(X,pts); X.stroke(); X.restore(); });
  // shop light spilling out onto the pavement and road
  X.save(); X.globalCompositeOperation='lighter'; [...BL,...BR].forEach(b=>{ if(!b.shop) return; const s=b.s, za=b.z0+.35, zb=b.z1-.35; const a=P(s*PW,0,(za+zb)/2), q=P(s*(RW-1.2),0,(za+zb)/2); const g=X.createLinearGradient(a[0],a[1],q[0],q[1]); g.addColorStop(0,rgbA(b.shop,.28)); g.addColorStop(1,'rgba(0,0,0,0)');
    poly(X,[P(s*PW,KH,za),P(s*PW,KH,zb),P(s*(RW-1.2),0,zb+1.5),P(s*(RW-1.2),0,za-1)]); X.fillStyle=g; X.filter='blur(6px)'; X.fill(); }); X.restore();
  // vending machine against the right-hand shutter: side faces us, glowing front faces the road
  { const s=1, x0=s*4.5, x1=s*PW, za=10.5, zb=11.35, ht=1.85; poly(X,[P(x0,0,za),P(x1,0,za),P(x1,ht,za),P(x0,ht,za)]); X.fillStyle='#3a3a7a'; X.fill();
    poly(X,[P(x0,0,za),P(x0,0,zb),P(x0,ht,zb),P(x0,ht,za)]); X.fillStyle='#dff3ff'; X.fill();
    for(let r=0;r<3;r++) for(let k=0;k<4;k++){ const y=1.05+r*.22, z0=lerp(za+.08,zb-.08,k/4), z1=lerp(za+.08,zb-.08,(k+.7)/4); poly(X,[P(x0,y,z0),P(x0,y,z1),P(x0,y+.13,z1),P(x0,y+.13,z0)]); X.fillStyle=['#ff6a8a','#4ab0ff','#ffd04a','#6ae0a0'][(r+k)%4]; X.fill(); }
    poly(X,[P(x0,.3,za+.08),P(x0,.3,zb-.08),P(x0,.6,zb-.08),P(x0,.6,za+.08)]); X.fillStyle='#2a2a5a'; X.fill();
    X.save(); X.globalCompositeOperation='lighter'; X.filter='blur(14px)'; X.globalAlpha=.5; poly(X,[P(x0,0,za),P(x0,0,zb),P(x0,ht,zb),P(x0,ht,za)]); X.fillStyle='#bfe6ff'; X.fill();
    X.filter='blur(10px)'; X.globalAlpha=.35; poly(X,[P(x0,0,za-.6),P(x0,0,zb+.6),P(x0-s*2.2,0,zb+1.2),P(x0-s*2.2,0,za-1.2)]); X.fillStyle='#9fd8ff'; X.fill(); X.restore(); }
  // ---------- 4) utility poles with lamps, wires converging on the vanishing point ----------
  const wires=[[-.85,9.1],[-.1,9.1],[.7,9.1],[-.5,7.9]];
  X.save(); X.strokeStyle='rgba(12,9,32,.85)'; wires.forEach(([dx,y])=>{ X.lineWidth=1.3; X.beginPath(); let first=true; for(let i=0;i<poles.length+1;i++){ const za=i?poles[i-1].z:1.2, zb=i<poles.length?poles[i].z:ZEND+40; for(let k=0;k<=12;k++){ const z=lerp(za,zb,k/12), sag=Math.sin(k/12*Math.PI)*(zb-za)*.018; const p=P(poles[0].x+dx,y-sag,z); if(first){ X.moveTo(p[0],p[1]); first=false; } else X.lineTo(p[0],p[1]); } } X.stroke(); });
    for(const z of [30,46]){ X.beginPath(); for(let k=0;k<=16;k++){ const t=k/16, x=lerp(poles[0].x,PW+1,t), y=lerp(8.6,9.6,t)-Math.sin(t*Math.PI)*.5, p=P(x,y,z+t*.6); k?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]); } X.lineWidth=1.1; X.stroke(); } X.restore();
  for(let i=poles.length-1;i>=0;i--){ const p=poles[i], u=f/p.z, b=P(p.x,0,p.z), t=P(p.x,10.5,p.z);
    // cone of lamp light + pool on the ground
    const hd=P(p.x+1.15,5.55,p.z), gr=P(p.x+1.15,0,p.z); if(p.lamp){ X.save(); X.globalCompositeOperation='lighter'; let g=X.createLinearGradient(0,hd[1],0,gr[1]); g.addColorStop(0,'rgba(255,210,150,.22)'); g.addColorStop(1,'rgba(255,210,150,.04)'); X.fillStyle=g; X.beginPath(); X.moveTo(hd[0]-u*.2,hd[1]); X.lineTo(hd[0]+u*.2,hd[1]); X.lineTo(gr[0]+u*1.9,gr[1]); X.lineTo(gr[0]-u*1.9,gr[1]); X.closePath(); X.filter='blur(4px)'; X.fill();
      X.filter='blur(8px)'; X.fillStyle='rgba(255,205,140,.3)'; X.beginPath(); X.ellipse(gr[0],gr[1],u*2.2,u*2.2*hc/p.z,0,0,7); X.fill(); X.restore(); }
    X.fillStyle='#0d0a26'; X.fillRect(b[0]-u*.15,t[1],u*.3,b[1]-t[1]); X.fillStyle='rgba(150,140,230,.25)'; X.fillRect(b[0]+u*.06,t[1],u*.06,b[1]-t[1]);
    const ca=P(p.x-.9,9.2,p.z), cb=P(p.x+.9,9.35,p.z); X.fillStyle='#0d0a26'; X.fillRect(ca[0],cb[1],cb[0]-ca[0],u*.12); X.fillRect(b[0]-u*.32,P(0,7.2,p.z)[1],u*.64,u*.9);
    if(p.lamp){ X.strokeStyle='#0d0a26'; X.lineWidth=u*.07; X.beginPath(); const a0=P(p.x,6.3,p.z); X.moveTo(a0[0],a0[1]); X.quadraticCurveTo(P(p.x+.4,6.0,p.z)[0],P(p.x,5.95,p.z)[1],hd[0],hd[1]); X.stroke(); lampHead(X,p,1); } }
  // fine background rain, brighter inside the lamp cones
  if(!o.noRain){ X.save(); for(let i=0;i<520;i++){ const x=R()*W, y=R()*H*.95, l=8+R()*22; let a=.12+R()*.16; poles.forEach(p=>{ if(!p.lamp) return; const hd=P(p.x+1.15,5.55,p.z), u=f/p.z; if(y>hd[1]&&Math.abs(x-hd[0])<u*(.3+(y-hd[1])/(P(0,0,p.z)[1]-hd[1]+1)*1.8)) a+=.35; }); X.strokeStyle=`rgba(210,220,255,${Math.min(.7,a)})`; X.lineWidth=.9; X.beginPath(); X.moveTo(x,y); X.lineTo(x-l*.12,y+l); X.stroke(); } X.restore(); }
  // rain rings on the puddles and the road
  const ring=(xw,z,a)=>{ const c=P(xw,0,z), r=f*(.02+R()*.045)/z; X.strokeStyle=`rgba(225,220,255,${a})`; X.lineWidth=Math.max(.5,r*.14); X.beginPath(); X.ellipse(c[0],c[1],r,r*hc/z,0,0,7); X.stroke(); if(R()<.4){ X.globalAlpha=.5; X.beginPath(); X.ellipse(c[0],c[1],r*1.8,r*1.8*hc/z,0,0,7); X.stroke(); X.globalAlpha=1; } };
  if(!o.noRings){ X.save(); puddles.forEach(pd=>{ const cx=pd.reduce((a,p)=>a+p[0],0)/pd.length, cz=pd.reduce((a,p)=>a+p[1],0)/pd.length, rr=Math.min(...pd.map(p=>Math.hypot(p[0]-cx,(p[1]-cz)*1.2))); for(let k=0;k<7;k++){ const t=R()*7, d=Math.sqrt(R())*rr*.85; ring(cx+Math.cos(t)*d,cz+Math.sin(t)*d*.75,.18+R()*.22); } });
    for(let i=0;i<90;i++){ const z=2.6+Math.pow(R(),1.4)*30, xw=(R()*2-1)*RW; ring(xw,z,.06+R()*.1); } X.restore(); }
  // haze toward the vanishing point
  { const g=X.createRadialGradient(VX,VY,10,VX,VY,620); g.addColorStop(0,'rgba(170,120,210,.32)'); g.addColorStop(1,'rgba(170,120,210,0)'); X.fillStyle=g; X.fillRect(0,0,W,H); }

  // ---------- helpers for characters placed in this street ----------
  return { P, yg, f, hc, VX, VY, RW, PW, cx:CX, blds:{L:BL,R:BR}, letters:LETTERS, puddles, poles, lampHeadAt:p=>P(p.x+1.15,5.55,p.z), groundAt:p=>P(p.x+1.15,0,p.z),
    // mirror a character layer about its feet line into the wet road / puddles
    reflect:(layer,yb,a=.8,ph=0)=>{ const RF=mk(), rc=RF.getContext('2d'); rc.translate(0,2*yb); rc.scale(1,-1); rc.drawImage(layer,0,0); reflectInto(RF,a,ph,{n:6,st:3,k:1.6}); },   // characters keep their shape on the wet road; a puddle only makes it sharper
    // a light pool on the ground around a world point
    groundGlow:(xw,z,r,col,a)=>{ const c=P(xw,0,z), u=f*r/z; X.save(); X.globalCompositeOperation='lighter'; X.translate(c[0],c[1]); X.scale(1,hc/z); const g=X.createRadialGradient(0,0,0,0,0,u); g.addColorStop(0,col.replace('A',a)); g.addColorStop(1,col.replace('A',0)); X.fillStyle=g; X.fillRect(-u,-u,2*u,2*u); X.restore(); },
    // light from a world point falling on both facades and the kerbs (inverse-square-ish falloff)
    wallLight:(lx,ly,lz,col,I=1,r=5)=>{ X.save(); X.globalCompositeOperation='lighter'; for(const s of [-1,1]) for(let z=Math.max(ZN,lz-14);z<lz+22;z+=.5){ const xf=s*PW, d2=(xf-lx)**2+(z-lz)**2; const a=I/(1+d2/(r*r)); if(a<.02) continue;
        const p0=P(xf,0,z), p1=P(xf,0,z+.5); const g=X.createLinearGradient(0,p0[1],0,P(xf,8,z)[1]); g.addColorStop(0,col.replace('A',a)); g.addColorStop(.25,col.replace('A',a*.8)); g.addColorStop(1,col.replace('A',0)); X.fillStyle=g; poly(X,[p0,p1,P(xf,8,z+.5),P(xf,8,z)]); X.fill();
        const k0=P(s*RW,0,z), k1=P(s*RW,0,z+.5), k2=P(s*RW,KH,z+.5), k3=P(s*(RW+KW),KH,z+.5), k4=P(s*(RW+KW),KH,z), k5=P(s*RW,KH,z); X.fillStyle=col.replace('A',a*1.2); poly(X,[k0,k1,k2,k3,k4,k5]); X.fill(); } X.restore(); } };
}
