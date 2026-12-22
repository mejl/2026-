// core.js - small toolkit for flat, lit 2D animation. Logical frame 720x960, drawn at SS x and scaled down to OUT x (1080x1440) for clean edges.
const W=720,H=960,FPS=30,OUT=1.5,SS=3,TAU=Math.PI*2;
const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x, lerp=(a,b,k)=>a+(b-a)*k, P01=(t,a,b)=>clamp((t-a)/(b-a));
const sm=k=>k*k*(3-2*k), eo=k=>1-Math.pow(1-k,3), eo5=k=>1-Math.pow(1-k,5), ei=k=>k*k*k, eio=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
const eback=(k,s=1.7)=>1+(s+1)*Math.pow(k-1,3)+s*Math.pow(k-1,2);
const elas=k=>k<=0?0:k>=1?1:Math.pow(2,-9*k)*Math.sin((k*8-.75)*TAU/3)+1;
const rnd=n=>{ const s=Math.sin(n*127.1+311.7)*43758.5453; return s-Math.floor(s); };
const n1=(x,s=0)=>{ const i=Math.floor(x),f=x-i; return lerp(rnd(i+s*57.3),rnd(i+1+s*57.3),f*f*(3-2*f))*2-1; };   // smooth 1D noise -1..1
// ---- 2D value noise on a table, fast enough for per-pixel passes at half size
const NT=new Float32Array(256*256); for(let i=0;i<65536;i++) NT[i]=rnd(i*1.37+.5);
function vn(x,y){ const xi=Math.floor(x),yi=Math.floor(y),fx=x-xi,fy=y-yi,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),a=xi&255,b=(xi+1)&255,c=(yi&255)<<8,d=((yi+1)&255)<<8;
  const p=NT[c+a],q=NT[c+b],r=NT[d+a],s=NT[d+b]; return p+(q-p)*u+(r-p)*v+(p-q-r+s)*u*v; }
function fbm(x,y,o=5){ let s=0,a=.5,n=0; for(let i=0;i<o;i++){ s+=a*vn(x,y); n+=a; a*=.5; const X=x*1.62+y*1.18+17.3; y=-x*1.18+y*1.62+9.1; x=X; } return s/n; }
// ---- colour
const rgb=h=>Array.isArray(h)?h:[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];
const mix=(a,b,k)=>{ a=rgb(a); b=rgb(b); return [0,1,2].map(i=>Math.sqrt(lerp(a[i]*a[i],b[i]*b[i],k))); };   // mixes in ~linear light
const css=(c,a=1)=>{ c=rgb(c); return `rgba(${c[0]|0},${c[1]|0},${c[2]|0},${a})`; };
const mixP=(A,B,k)=>{ const o={}; for(const q in A) o[q]=Array.isArray(rgbOr(A[q]))?mix(A[q],B[q],k):lerp(A[q],B[q],k); return o; };
const rgbOr=v=>typeof v==='string'?rgb(v):v;
// ---- canvas helpers
const mk=(w,h,s=SS)=>{ const c=document.createElement('canvas'); c.width=Math.round(w*s); c.height=Math.round(h*s); const x=c.getContext('2d',{willReadFrequently:false}); x.scale(s,s); c.x=x; return c; };
const lg=(X,x0,y0,x1,y1,st)=>{ const g=X.createLinearGradient(x0,y0,x1,y1); st.forEach(([p,c])=>g.addColorStop(p,c)); return g; };
const rg=(X,x,y,r0,r1,st)=>{ const g=X.createRadialGradient(x,y,Math.max(0,r0),x,y,Math.max(.01,r1)); st.forEach(([p,c])=>g.addColorStop(p,c)); return g; };
function poly(X,p,fill,stroke,w){ X.beginPath(); p.forEach((q,i)=>i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1])); X.closePath(); if(fill){ X.fillStyle=fill; X.fill(); } if(stroke){ X.strokeStyle=stroke; X.lineWidth=w||1; X.stroke(); } }
// smooth closed/open curve through points (Catmull-Rom as beziers)
function curve(X,p,closed=true,ten=.5){ const n=p.length, g=i=>closed?p[(i+n)%n]:p[clamp(i,0,n-1)]; X.moveTo(p[0][0],p[0][1]);
  for(let i=0;i<(closed?n:n-1);i++){ const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),k=ten/3; X.bezierCurveTo(b[0]+(c[0]-a[0])*k,b[1]+(c[1]-a[1])*k,c[0]-(d[0]-b[0])*k,c[1]-(d[1]-b[1])*k,c[0],c[1]); } if(closed) X.closePath(); }
function glow(X,x,y,r,col,a=1,mode='lighter'){ if(a<=0||r<=0) return; X.save(); X.globalCompositeOperation=mode; X.fillStyle=rg(X,x,y,0,r,[[0,css(col,a)],[.25,css(col,a*.55)],[.55,css(col,a*.17)],[1,css(col,0)]]); X.fillRect(x-r,y-r,2*r,2*r); X.restore(); }
// a soft-edged pixel pass: fn(x,y) in logical px -> [r,g,b,a 0..1]; computed at 1/q size and scaled up
function pix(X,q,x0,y0,w,h,fn,mode='source-over',alpha=1){ const cw=Math.ceil(w/q),ch=Math.ceil(h/q), key=cw+'x'+ch, c=pix.c[key]||(pix.c[key]=mk(cw,ch,1)), im=c.x.createImageData(cw,ch), d=im.data; let i=0;
  for(let y=0;y<ch;y++) for(let x=0;x<cw;x++){ const v=fn(x0+(x+.5)*q,y0+(y+.5)*q); d[i++]=v[0]; d[i++]=v[1]; d[i++]=v[2]; d[i++]=v[3]*255; }
  c.x.putImageData(im,0,0); X.save(); X.globalCompositeOperation=mode; X.globalAlpha=alpha; X.imageSmoothingQuality='high'; X.drawImage(c,0,0,cw,ch,x0,y0,cw*q,ch*q); X.restore(); }
pix.c={};
// ---- finishing: bloom, vignette, film grain, tiny edge colour split
const BL=mk(W/4,H/4,1), GR=[0,1,2,3].map(k=>{ const c=mk(256,256,1), im=c.x.createImageData(256,256); for(let i=0;i<65536;i++){ const v=128+(rnd(i*3.1+k*777)-.5)*70; im.data[i*4]=im.data[i*4+1]=im.data[i*4+2]=v; im.data[i*4+3]=255; } c.x.putImageData(im,0,0); return c; });
function finish(X,cv,i,{bloom=.4,vig=.42,grain=.055}={}){
  BL.x.setTransform(1,0,0,1,0,0); BL.x.globalCompositeOperation='source-over'; BL.x.filter='brightness(.86) contrast(1.9) blur(7px)'; BL.x.drawImage(cv,0,0,W/4,H/4); BL.x.filter='none';
  X.save(); X.globalCompositeOperation='screen'; X.globalAlpha=bloom; X.imageSmoothingQuality='high'; X.drawImage(BL,0,0,W/4,H/4,0,0,W,H); X.restore();
  if(vig){ X.fillStyle=rg(X,W/2,H*.48,H*.32,H*.78,[[0,'rgba(4,3,16,0)'],[.6,`rgba(4,3,16,${vig*.35})`],[1,`rgba(4,3,16,${vig})`]]); X.fillRect(0,0,W,H); }
  X.save(); X.globalCompositeOperation='overlay'; X.globalAlpha=grain*2.2; const g=GR[i&3], ox=-(rnd(i)*200|0), oy=-(rnd(i+.5)*200|0); for(let y=oy;y<H;y+=256) for(let x=ox;x<W;x+=256) X.drawImage(g,x,y); X.restore(); }
