const INK='#1b0c14';
// tools.js - pen and shape helpers
function arcs(p){ const q=[p[0]]; for(let i=1;i<p.length;i++){ const a=p[i-1],c=p[i],b=c[2]||0,dx=c[0]-a[0],dy=c[1]-a[1],m=[(a[0]+c[0])/2+dy*b,(a[1]+c[1])/2-dx*b]; for(let k=1;k<=14;k++){ const t=k/14,s=1-t; q.push([s*s*a[0]+2*s*t*m[0]+t*t*c[0],s*s*a[1]+2*s*t*m[1]+t*t*c[1]]); } } return q; }
const trace=(X,q)=>{ X.beginPath(); q.forEach((v,i)=>i?X.lineTo(v[0],v[1]):X.moveTo(v[0],v[1])); };
function fillP(X,q,c){ trace(X,q); X.closePath(); X.fillStyle=c; X.fill(); }
let LWK=1,NOINK=0; // LWK: all lines thinner or thicker, NOINK: draw only the colours (used by rough() in fig.js)
function lineP(X,q,w=3.1,closed=false,c=INK){ if(NOINK) return; trace(X,q); if(closed) X.closePath(); X.strokeStyle=c; X.lineWidth=w*LWK; X.lineJoin='round'; X.lineCap='round'; X.stroke(); }
function pen(X,p,w=3.1,a=.15,b=.15,c=INK){ if(NOINK) return; w*=LWK; const q=cr(p),n=q.length-1,L=[],R=[]; q.forEach((v,i)=>{ const s=q[Math.max(0,i-1)],e=q[Math.min(n,i+1)],l=Math.hypot(e[0]-s[0],e[1]-s[1])||1,u=i/n,h=w/2*(u<.5?lerp(a,1,sm(Math.min(1,u*2.4))):lerp(b,1,sm(Math.min(1,(1-u)*2.4)))); L.push([v[0]-(e[1]-s[1])/l*h,v[1]+(e[0]-s[0])/l*h]); R.push([v[0]+(e[1]-s[1])/l*h,v[1]-(e[0]-s[0])/l*h]); }); fillP(X,[...L,...R.reverse()],c); }
const within=(X,q,fn)=>{ X.save(); trace(X,q); X.closePath(); X.clip(); fn(); X.restore(); };
