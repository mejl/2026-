// ===== verse background: the Sea of Galilee at dawn, a warm painted "memory" (no ink lines, soft edges, gold/peach/teal) =====
// layers drawn with parallax: pan (metres the camera has moved to the right) shifts each layer by its own factor.
function bgGalilee(X,o={}){ const pan=o.pan||0, HZ=o.hz??560, sun=o.sun??[1240,500];
  const hsh=(a,b=0)=>{ const x=Math.sin(a*127.1+b*311.7)*43758.5453; return x-Math.floor(x); };
  const wrap=(x,w)=>((x%w)+w)%w;
  // sky: dawn gradient, sun glow, soft streaks of cloud lit from below
  let g=X.createLinearGradient(0,0,0,HZ); g.addColorStop(0,'#5a6aa8'); g.addColorStop(.45,'#c99ab4'); g.addColorStop(.8,'#f4c49a'); g.addColorStop(1,'#ffe2b4'); X.fillStyle=g; X.fillRect(0,0,W,HZ+4);
  glow(X,sun[0],sun[1],700,'rgba(255,214,160,A)',.55); glow(X,sun[0],sun[1],170,'rgba(255,250,230,A)',.95);
  X.save(); X.filter='blur(6px)'; for(let k=0;k<12;k++){ const y=80+hsh(k)*320, x=wrap(hsh(k+.3)*W*1.6-pan*4,W*1.6)-W*.3, w=260+hsh(k+.5)*520, h=16+hsh(k+.7)*30;
    const cg=X.createLinearGradient(0,y-h,0,y+h); cg.addColorStop(0,'rgba(255,236,214,.55)'); cg.addColorStop(.6,'rgba(214,150,170,.55)'); cg.addColorStop(1,'rgba(150,110,160,.35)'); X.fillStyle=cg; X.beginPath(); X.ellipse(x,y,w,h,0,0,7); X.fill(); } X.restore();
  // far hills across the lake: three layers fading into the haze
  const hills=(base,amp,col,par,seed)=>{ X.beginPath(); X.moveTo(0,HZ+2); for(let x=0;x<=W;x+=8){ const wx=x+pan*par; const y=base-amp*(.5+.3*Math.sin(wx*.0021+seed)+.15*Math.sin(wx*.0063+seed*2)+.05*Math.sin(wx*.017+seed*3)); X.lineTo(x,y); } X.lineTo(W,HZ+2); X.closePath(); X.fillStyle=col; X.fill(); };
  hills(HZ,120,'#c8a2b8',6,1); hills(HZ,80,'#b0889e',9,4); hills(HZ+2,40,'#94728a',13,7);
  // a village on the far shore: a few pale houses catching the sun
  X.save(); X.filter='blur(1px)'; for(let k=0;k<9;k++){ const x=wrap(160+k*95+hsh(k+9)*40-pan*13,W+200)-100, y=HZ-4-hsh(k+10)*10, w=6+hsh(k+11)*6; X.fillStyle='rgba(255,226,196,.55)'; X.fillRect(x,y-w*.6,w,w*.6); X.fillStyle='rgba(150,110,130,.45)'; X.fillRect(x+w*.65,y-w*.6,w*.35,w*.6); } X.restore();
  // the lake: sky colours mirrored, a path of sunlight broken into glints, soft ripple bands
  g=X.createLinearGradient(0,HZ,0,H); g.addColorStop(0,'#f2c6a2'); g.addColorStop(.25,'#9aa8c4'); g.addColorStop(1,'#4a6a8e'); X.fillStyle=g; X.fillRect(0,HZ,W,H-HZ);
  X.save(); X.globalCompositeOperation='lighter'; for(let k=0;k<260;k++){ const t=hsh(k+20), y=HZ+4+Math.pow(t,1.6)*(H-HZ), spread=30+Math.pow(t,1.6)*420, x=sun[0]+(hsh(k+21)-.5)*2*spread, w=6+Math.pow(t,1.6)*60, a=.25+.6*(1-t);
    X.fillStyle=`rgba(255,236,190,${a})`; X.fillRect(x-w/2,y,w,1.5+t*3); } X.restore();
  X.strokeStyle='rgba(60,80,120,.25)'; X.lineWidth=1.5; for(let k=0;k<60;k++){ const t=hsh(k+40), y=HZ+8+Math.pow(t,1.5)*(H-HZ), x=wrap(hsh(k+41)*W*1.3-pan*(20+t*60),W*1.3)-W*.15, w=40+t*200; X.beginPath(); X.moveTo(x,y); X.lineTo(x+w,y); X.stroke(); }
  // fishing boats on the water (small wooden hulls, a furled sail on a mast), with soft reflections
  for(const [bx,by,s,par] of [[520,HZ+40,.8,22],[1500,HZ+70,1.1,26],[900,HZ+22,.55,18]]){ const x=wrap(bx-pan*par,W+300)-150, y=by;
    X.fillStyle='rgba(70,50,60,.35)'; X.beginPath(); X.ellipse(x,y+10*s,70*s,6*s,0,0,7); X.fill();
    X.fillStyle='#6a4a3a'; X.beginPath(); X.moveTo(x-70*s,y-10*s); X.quadraticCurveTo(x,y+14*s,x+70*s,y-14*s); X.lineTo(x+60*s,y); X.quadraticCurveTo(x,y+12*s,x-60*s,y); X.closePath(); X.fill();
    X.fillStyle='#8a6a50'; X.fillRect(x-60*s,y-10*s,120*s,3*s); X.fillStyle='#4a3428'; X.fillRect(x-2*s,y-110*s,4*s,100*s); X.fillStyle='#e8d6bc'; X.beginPath(); X.ellipse(x+2*s,y-62*s,9*s,46*s,.05,0,7); X.fill(); X.fillStyle='rgba(180,140,120,.5)'; X.beginPath(); X.ellipse(x+6*s,y-62*s,4*s,44*s,.05,0,7); X.fill(); }
  // the shore: a stony path along the water, grass and reeds, a boat pulled up with a net drying on it
  const SH=o.shore??860;
  g=X.createLinearGradient(0,SH-40,0,H); g.addColorStop(0,'#c8a080'); g.addColorStop(.3,'#a88066'); g.addColorStop(1,'#6a4e46'); X.fillStyle=g;
  X.beginPath(); X.moveTo(0,H); for(let x=0;x<=W;x+=10){ const wx=x+pan*60; X.lineTo(x,SH-14*Math.sin(wx*.004)-8*Math.sin(wx*.013)); } X.lineTo(W,H); X.closePath(); X.fill();
  X.fillStyle='rgba(255,240,210,.5)'; for(let x=0;x<=W;x+=10){ const wx=x+pan*60, y=SH-14*Math.sin(wx*.004)-8*Math.sin(wx*.013); X.fillRect(x,y-2,10,3); }   // wet edge catching the sun
  for(let k=0;k<160;k++){ const x=wrap(hsh(k+60)*W*1.5-pan*(60+hsh(k+61)*30),W*1.5)-W*.25, y=SH+8+hsh(k+62)*(H-SH), r=3+hsh(k+63)*10*(y-SH)/(H-SH)+2;
    X.fillStyle=hsh(k+64)<.5?'#d8b896':'#8a6a5a'; X.beginPath(); X.ellipse(x,y,r*1.4,r*.8,0,0,7); X.fill(); X.fillStyle='rgba(255,240,210,.45)'; X.beginPath(); X.ellipse(x-r*.3,y-r*.3,r*.6,r*.3,0,0,7); X.fill(); }
  // a boat pulled up on the shore with a net over its side
  { const x=wrap(1320-pan*60,W+700)-350, y=SH+30, s=1.6; X.fillStyle='rgba(60,40,40,.35)'; X.beginPath(); X.ellipse(x,y+18*s,120*s,10*s,0,0,7); X.fill();
    X.fillStyle='#7a5440'; X.beginPath(); X.moveTo(x-120*s,y-24*s); X.quadraticCurveTo(x,y+26*s,x+120*s,y-30*s); X.lineTo(x+105*s,y+2*s); X.quadraticCurveTo(x,y+22*s,x-105*s,y); X.closePath(); X.fill();
    X.fillStyle='#a07858'; X.beginPath(); X.moveTo(x-120*s,y-24*s); X.quadraticCurveTo(x,y-8*s,x+120*s,y-30*s); X.lineTo(x+118*s,y-24*s); X.quadraticCurveTo(x,y-2*s,x-118*s,y-18*s); X.closePath(); X.fill();
    X.strokeStyle='rgba(230,210,180,.55)'; X.lineWidth=1.2; for(let k=0;k<14;k++){ X.beginPath(); X.moveTo(x-40*s+k*7*s,y-14*s); X.quadraticCurveTo(x-30*s+k*7*s,y+4*s,x-38*s+k*7*s,y+24*s); X.stroke(); } for(let k=0;k<5;k++){ X.beginPath(); X.moveTo(x-42*s,y-8*s+k*7*s); X.lineTo(x+56*s,y-10*s+k*7*s); X.stroke(); } }
  // reeds and tall grass in the foreground (fast parallax), lit at their tips
  for(let k=0;k<70;k++){ const x=wrap(hsh(k+80)*W*1.6-pan*(110+hsh(k+81)*40),W*1.6)-W*.3, y=H+10, h=120+hsh(k+82)*260, bend=(hsh(k+83)-.5)*60+(o.wind||0)*20;
    X.strokeStyle=hsh(k+84)<.5?'#5a6a3a':'#7a7a44'; X.lineWidth=3+hsh(k+85)*4; X.beginPath(); X.moveTo(x,y); X.quadraticCurveTo(x+bend*.3,y-h*.5,x+bend,y-h); X.stroke();
    X.strokeStyle='rgba(255,220,160,.6)'; X.lineWidth=2; X.beginPath(); X.moveTo(x+bend*.6,y-h*.75); X.quadraticCurveTo(x+bend*.8,y-h*.88,x+bend,y-h); X.stroke();
    if(hsh(k+86)<.3){ X.fillStyle='#7a5a3a'; X.beginPath(); X.ellipse(x+bend,y-h-14,5,18,bend*.004,0,7); X.fill(); } }
  return {HZ,SH}; }
