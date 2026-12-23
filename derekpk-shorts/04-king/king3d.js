// king3d.js - the king's head as a real sculpted form, turned into a cel drawing. Everything lives in K3. Wrappers at the end: k3TQ, k3Side, k3Back, k3Head.
// Head space: x = picture units from the middle (his left is +x), y = down (skull top 100, eyes 578, nose tip 735, mouth 810, chin 940), z = towards us when yaw is 0.
const K3=(()=>{
// ---------------------------------------------------------------- tables and small maths
const TN=1700, tab=pts=>{ const T=new Float32Array(TN), n=pts.length; let i=0; for(let y=0;y<TN;y++){ while(i<n-2&&y>pts[i+1][0]) i++; const [y1,v1]=pts[i],[y2,v2]=pts[i+1],h=y2-y1,u=Math.min(1,Math.max(0,(y-y1)/h)), a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+2)], m1=(v2-a[1])/((y2-a[0])||1)*h, m2=(b[1]-v1)/((b[0]-y1)||1)*h, u2=u*u,u3=u2*u; T[y]=(2*u3-3*u2+1)*v1+(u3-2*u2+u)*m1+(-2*u3+3*u2)*v2+(u3-u2)*m2; } return T; };
const at=(T,y)=>{ if(y<=0) return T[0]; if(y>=TN-1.01) return T[TN-1]; const i=y|0; return T[i]+(T[i+1]-T[i])*(y-i); };
const smin=(a,b,k)=>{ const h=k-Math.abs(a-b); return h>0?Math.min(a,b)-h*h/(4*k):Math.min(a,b); }, smax=(a,b,k)=>-smin(-a,-b,k);
const ss=(a,b,x)=>{ x=(x-a)/(b-a); x=x<0?0:x>1?1:x; return x*x*(3-2*x); };
const V3={sub:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],add:(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],mul:(a,k)=>[a[0]*k,a[1]*k,a[2]*k],dot:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],len:a=>Math.hypot(a[0],a[1],a[2]),nrm:a=>{ const l=Math.hypot(a[0],a[1],a[2])||1; return [a[0]/l,a[1]/l,a[2]/l]; },mix:(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k]};
// ---------------------------------------------------------------- the sculpture (signed distance, y down)
// half width and front depth of the face at each height
const FW=tab([[200,176],[260,214],[320,238],[400,251],[480,250],[560,247],[640,250],[710,240],[780,220],[840,190],[890,152],[930,112],[970,84]]);
const FF=tab([[200,226],[260,274],[330,307],[420,326],[490,332],[545,312],[600,300],[660,303],[720,314],[770,328],[810,330],[850,318],[890,326],[925,322],[960,300]]);
const FB=tab([[200,250],[400,300],[520,285],[620,258],[700,225],[780,180],[960,140]]);
const JY=tab([[0,740],[60,752],[120,775],[200,818],[280,862],[360,898],[440,922],[520,938],[600,944],[700,948]]);   // underside of the jaw over z+200
const NZ=tab([[520,308],[545,314],[575,328],[610,350],[640,365],[680,379],[712,393],[730,398],[760,392]]);              // ridge of the nose
const NW=tab([[520,15],[560,12],[600,12],[640,14],[690,14],[720,17],[760,18]]);
let TH=0, THIN=0, CUT=1;                                                                                                        // jaw angle, hollow cheeks
const EYE=[119,581,200,76], JO=[650,-20], PM=Math.atan2(161,344);
const g3=(x,y,z,cx,cy,cz,rx,ry,rz)=>{ x=(x-cx)/rx; y=(y-cy)/ry; z=(z-cz)/rz; const q=x*x+y*y+z*z; return q>7?0:Math.exp(-q); };
const EAR={c:[257,628,-46]}; { const a=.16,b=.52; EAR.e1=[0,-Math.cos(a),-Math.sin(a)]; EAR.e2=[Math.sin(b),-Math.sin(a)*Math.cos(b)*-1*0,-Math.cos(b)]; const d=V3.dot(EAR.e1,EAR.e2); EAR.e2=V3.nrm(V3.sub(EAR.e2,V3.mul(EAR.e1,d))); EAR.e3=V3.nrm(V3.cross(EAR.e2,EAR.e1)); if(EAR.e3[0]<0) EAR.e3=V3.mul(EAR.e3,-1); }
const earP=(a,b,c)=>V3.add(EAR.c,V3.add(V3.add(V3.mul(EAR.e1,a),V3.mul(EAR.e2,b)),V3.mul(EAR.e3,c)));
const earR=(a,b)=>{ const ra=a>0?82:76, rb=b>0?(a>0?54:54-24*Math.min(1,-a/76)):34; return Math.sqrt(a*a/(ra*ra)+b*b/(rb*rb)); };
function dEar(ax,y,z){ const px=ax-EAR.c[0],py=y-EAR.c[1],pz=z-EAR.c[2]; if(px*px+py*py+pz*pz>19000) return 60; const a=px*EAR.e1[0]+py*EAR.e1[1]+pz*EAR.e1[2], b=px*EAR.e2[0]+py*EAR.e2[1]+pz*EAR.e2[2], c=px*EAR.e3[0]+py*EAR.e3[1]+pz*EAR.e3[2]; const q=earR(a,b), h=10*Math.exp(-Math.pow((q-.88)/.16,2))-16*Math.exp(-(Math.pow((a+8)/26,2)+Math.pow((b+2)/17,2))); return smax((q-1)*38,Math.abs(c-h+b*.10)-7,9); }
function jawInv(y,z){ if(y<560) return [y,z]; const dy=y-JO[0],dz=z-JO[1],r=Math.hypot(dy,dz),f=Math.atan2(dy,dz),g=f-TH*ss(PM-.05,PM+TH+.05,f)*(1-ss(1.5,2.2,f)); return [JO[0]+r*Math.sin(g),JO[1]+r*Math.cos(g)]; }
// soft = the simplified form that only the light sees (no small bumps, so shadow edges stay clean)
function dFace(ax,y,z,soft){ if(TH>0){ const q=jawInv(y,z); y=q[0]; z=q[1]; }
  const w=at(FW,y), f=at(FF,y), p=z>0?2.35:2, ez=z>0?f:at(FB,y), q=Math.pow(Math.pow(ax/w,p)+Math.pow(Math.abs(z)/ez,p),1/p); let d=q<.05?-200:(1-1/q)*Math.hypot(ax,z);
  if(d<70&&d>-90){ const k=soft?1:0;
    d-=15*g3(ax,y,z,86,510,300,92,24+14*k,90);                      // brow ridge
    d+=(soft?22:36)*g3(ax,y,z,120,578,290,60,33,95);                // eye socket
    d-=19*g3(ax,y,z,192,655,205,62,36,95);                          // cheekbone
    d+=(15+THIN*14)*(soft?.5:1)*g3(ax,y,z,188,752,190,52,52,95);                // hollow under it
    d+=9*g3(ax,y,z,250,470,130,60,70,90);                           // temple
    if(!soft){ d-=11*g3(ax,y,z,0,800,330,72,46,90); d-=5*g3(ax,y,z,0,796,345,40,8,50); d-=9*g3(ax,y,z,0,827,345,38,10,50); d+=8*g3(ax,y,z,0,811,345,56,5,60); d+=8*g3(ax,y,z,0,853,330,52,13,60); }
    d-=14*g3(ax,y,z,0,908,315,58,34,80); d-=9*g3(ax,y,z,205,800,30,40,40,90); }
  d=smax(d,(y-at(JY,z+200))*.9,34); return smax(d,(265-y)*.8,60); }
function dNose(ax,y,z){ if(z<230||y<480||y>800) return 80; const nz=at(NZ,y), side=(ax-at(NW,y)-(nz-z)*(.33+.10*ss(640,720,y)))*.93, d1=smax(side,(z-nz)*.92,15), yb=744+.10*(396-z)-6*ss(12,0,ax); let d=smax(d1,(y-yb),13);
  const tx=ax,ty=y-722,tz=z-385; d=smin(d,Math.hypot(tx,ty*1.04,tz)-24,14); const wx=(ax-33)/17,wy=(y-727)/20,wz=(z-354)/30,wq=Math.sqrt(wx*wx+wy*wy+wz*wz); d=smin(d,(wq-1)*17,11);
  const hx=(ax-17)/10,hy=(y-750)/9,hz=(z-372)/19; return smax(d,-(Math.sqrt(hx*hx+hy*hy+hz*hz)-1)*9,5); }
function dNeck(ax,y,z){ const t=Math.min(1,Math.max(0,(y-760)/420)), cz=-92-34*t, r=134+16*t*t, q=Math.hypot(ax/1.02,z-cz); let d=q-r; d=smax(d,700-y,60); const u=Math.min(1,Math.max(0,((ax-205)*-172+(y-742)*400+(z+62)*120)/(172*172+400*400+120*120))), sx=ax-205+172*u, sy=y-742-400*u, sz=z+62-120*u; d=smin(d,Math.hypot(sx,sy,sz)-9,70); const ay=(y-925)/26, a2=Math.hypot(ax/22,ay,(z-44)/20); d=smin(d,(a2-1)*18,30); return d; }
function dHead(x,y,z,soft){ const ax=x<0?-x:x; const sx=ax/258,sy=(y-395)/295,sz=(z+42)/340,s1=Math.sqrt(sx*sx+sy*sy+sz*sz); let d=s1<.1?-200:(s1-1)*Math.hypot(ax,y-395,z+42)/s1;
  if(y>150) d=smin(d,dFace(ax,y,z,soft),44); if(TH>0&&!soft&&CUT){ d=smax(d,-dMouth(ax,y,z),8); }
  if(!soft&&y>480&&y<800&&z>110){ const ex=ax-EYE[0],ey=y-EYE[1],ez=z-EYE[2]; d=smin(d,Math.sqrt(ex*ex+ey*ey+ez*ez)-EYE[3],16); d=smin(d,dNose(ax,y,z),20); } if(y>660) d=smin(d,dNeck(ax,y,z),soft?26:14); if(!soft) d=smin(d,dEar(ax,y,z),12); return d; }
// the hole of the open mouth, from the fixed upper lip to the lowered lower lip
function dMouth(ax,y,z){ if(z<120||TH<=0) return 60; const r=Math.hypot(y-JO[0],z-JO[1]), f=Math.atan2(y-JO[0],z-JO[1]), a0=PM-.012, a1=PM+TH-.004, m=(a0+a1)/2, hh=(a1-a0)/2*r, w=68+12*Math.min(1,TH/.36), v=(f-m)*r/hh, lo=v>0?1:.92, u=ax/(w*lo), q=Math.pow(Math.pow(u,2.4)+Math.pow(Math.abs(v),2.4),1/2.4); return Math.max((q-1)*Math.min(w,hh),190-z); }
const grad=(f,x,y,z,e=1.5)=>{ const a=f(x+e,y,z)-f(x-e,y,z),b=f(x,y+e,z)-f(x,y-e,z),c=f(x,y,z+e)-f(x,y,z-e),l=Math.hypot(a,b,c)||1; return [a/l,b/l,c/l]; };
// ---------------------------------------------------------------- surface nets: a mesh from the distance function (symmetric in x)
function netMesh(f,lo,hi,h){ const nx=Math.ceil((hi[0]-lo[0])/h)+1, ny=Math.ceil((hi[1]-lo[1])/h)+1, nz=Math.ceil((hi[2]-lo[2])/h)+1, N=nx*ny*nz, D=new Float32Array(N), B=8, act=[]; const half=(nx-1)/2;
  for(let bz=0;bz<nz;bz+=B) for(let by=0;by<ny;by+=B) for(let bx=Math.floor(half/B)*B;bx<nx;bx+=B){ const x1=Math.min(nx,bx+B),y1=Math.min(ny,by+B),z1=Math.min(nz,bz+B), cx=lo[0]+(bx+B/2)*h,cy=lo[1]+(by+B/2)*h,cz=lo[2]+(bz+B/2)*h, c=f(cx,cy,cz), near=Math.abs(c)<B*h*1.25; for(let z=bz;z<z1;z++) for(let y=by;y<y1;y++) for(let x=bx;x<x1;x++){ const v=near?f(lo[0]+x*h,lo[1]+y*h,lo[2]+z*h):c, o=(z*ny+y)*nx; D[o+x]=v; D[o+nx-1-x]=v; } }
  const id=new Int32Array(N).fill(-1), P=[], sx=1, sy=nx, sz=nx*ny; let n=0; const C=[0,sx,sy,sx+sy,sz,sx+sz,sy+sz,sx+sy+sz], E=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]];
  for(let z=0;z<nz-1;z++) for(let y=0;y<ny-1;y++){ let o=(z*ny+y)*nx; for(let x=0;x<nx-1;x++,o++){ const a=D[o]<0; if((D[o+sx]<0)===a&&(D[o+sy]<0)===a&&(D[o+sz]<0)===a&&(D[o+sx+sy]<0)===a&&(D[o+sx+sz]<0)===a&&(D[o+sy+sz]<0)===a&&(D[o+sx+sy+sz]<0)===a) continue; let px=0,py=0,pz=0,k=0; for(const [i,j] of E){ const u=D[o+C[i]],v=D[o+C[j]]; if((u<0)===(v<0)) continue; const t=u/(u-v); px+=(i&1)+((j&1)-(i&1))*t; py+=(i>>1&1)+((j>>1&1)-(i>>1&1))*t; pz+=(i>>2)+((j>>2)-(i>>2))*t; k++; } id[o]=n++; P.push(lo[0]+(x+px/k)*h,lo[1]+(y+py/k)*h,lo[2]+(z+pz/k)*h); } }
  const I=[]; for(let z=1;z<nz-1;z++) for(let y=1;y<ny-1;y++){ let o=(z*ny+y)*nx+1; for(let x=1;x<nx-1;x++,o++){ const a=D[o]<0; const q=(i,j,k,l)=>{ if(i<0||j<0||k<0||l<0) return; I.push(i,j,k,i,k,l); }; if((D[o+sx]<0)!==a) q(id[o],id[o-sy],id[o-sy-sz],id[o-sz]); if((D[o+sy]<0)!==a) q(id[o],id[o-sx],id[o-sx-sz],id[o-sz]); if((D[o+sz]<0)!==a) q(id[o],id[o-sx],id[o-sx-sy],id[o-sy]); } }
  const pos=new Float32Array(P), nr=new Float32Array(P.length); for(let i=0;i<pos.length;i+=3){ for(let k=0;k<2;k++){ const d=f(pos[i],pos[i+1],pos[i+2]), g=grad(f,pos[i],pos[i+1],pos[i+2]); if(k===0){ const s=Math.max(-h,Math.min(h,d)); pos[i]-=g[0]*s; pos[i+1]-=g[1]*s; pos[i+2]-=g[2]*s; } else { nr[i]=g[0]; nr[i+1]=g[1]; nr[i+2]=g[2]; } } }
  return {pos,nr,idx:new Uint32Array(I)}; }
return {TN,tab,at,smin,smax,ss,V3,dHead,dFace,dNeck,dMouth,grad,netMesh,earP,earR,EAR,EYE,JO,PM,set:(t,th)=>{ TH=t; THIN=th; },get TH(){ return TH; },set cut(v){ CUT=v; }};
})();
// ---------------------------------------------------------------- the renderer (own WebGL2 context)
// vertex: pos3 normal3 lightNormal3 attr4(part, u, v, seed) tangent3 = 16 floats
const K3R=(()=>{
const PIV=[0,560,-20], cv=document.createElement('canvas'); cv.width=16; cv.height=16; const G=cv.getContext('webgl2',{antialias:false,alpha:true,premultipliedAlpha:false,preserveDrawingBuffer:true}); G.getExtension('EXT_color_buffer_float'); G.getExtension('OES_texture_float_linear');
const prog=(vs,fs,at)=>{ const s=(t,c)=>{ const o=G.createShader(t); G.shaderSource(o,c); G.compileShader(o); if(!G.getShaderParameter(o,G.COMPILE_STATUS)) console.log('K3 shader',G.getShaderInfoLog(o)); return o; }, p=G.createProgram(); G.attachShader(p,s(G.VERTEX_SHADER,vs)); G.attachShader(p,s(G.FRAGMENT_SHADER,fs)); at.forEach((n,i)=>G.bindAttribLocation(p,i,n)); G.linkProgram(p); if(!G.getProgramParameter(p,G.LINK_STATUS)) console.log('K3 link',G.getProgramInfoLog(p)); const u={}, n=G.getProgramParameter(p,G.ACTIVE_UNIFORMS); for(let i=0;i<n;i++){ const a=G.getActiveUniform(p,i); u[a.name.replace('[0]','')]=G.getUniformLocation(p,a.name); } return {p,u}; };
const AT=['P','N','S','A','T'], HEAD='#version 300 es\nprecision highp float; precision highp int;\n';
const pGeo=prog(HEAD+`in vec3 P,N,S; in vec4 A; in vec3 T; uniform mat3 R; uniform vec3 piv; uniform vec4 cam; uniform vec4 fr; out vec3 vP,vN,vS,vT; out vec4 vA; out float vZ;
void main(){ vec3 q=R*(P-piv); float w=(cam.x-q.z)/cam.x; vec2 s=vec2(cam.z+cam.y*q.x/w,cam.w+cam.y*q.y/w); vec2 n=(s-fr.xy)/fr.zw*2.-1.; vP=P; vN=R*N; vS=R*S; vT=R*T; vA=A; vZ=q.z; gl_Position=vec4(n.x*w,-n.y*w,w*1.2-.44,w); }`,
 HEAD+`in vec3 vP,vN,vS,vT; in vec4 vA; in float vZ; uniform vec4 cam; layout(location=0) out vec4 o0; layout(location=1) out vec4 o1; layout(location=2) out vec4 o2; layout(location=3) out vec4 o3; void main(){ o0=vec4(vP,vZ); o1=vec4(normalize(vS),vA.x); vec3 n=normalize(vN); o2=vec4(n.xy,normalize(vT+1e-5).xy); o3=vec4(vA.y,vA.z,vA.w,n.z); }`,AT);
const pShd=prog(HEAD+`in vec3 P,N,S; in vec4 A; in vec3 T; uniform mat3 R; uniform vec3 piv; uniform vec4 box; out float d; out float id; void main(){ vec3 q=R*(P-piv); d=q.z; id=A.x; gl_Position=vec4((q.x-box.x)/box.z,(q.y-box.y)/box.z,-q.z/2000.,1.); }`,HEAD+`in float d; in float id; out vec4 o; void main(){ float z=d/400.; o=vec4(z,z*z,0.,1.); }`,AT);
const QV=HEAD+'in vec2 P; out vec2 v; void main(){ v=P*.5+.5; gl_Position=vec4(P,0.,1.); }';
const pBlur=prog(QV,HEAD+`in vec2 v; uniform sampler2D T; uniform vec2 st; out vec4 o; void main(){ vec4 s=vec4(0.); float w=0.; for(int i=-5;i<=5;i++){ float k=exp(-float(i*i)/9.); s+=k*texture(T,v+st*float(i)); w+=k; } o=s/w; }`,['P']);
const quad=G.createBuffer(); G.bindBuffer(G.ARRAY_BUFFER,quad); G.bufferData(G.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),G.STATIC_DRAW); const vaQ=G.createVertexArray(); G.bindVertexArray(vaQ); G.enableVertexAttribArray(0); G.vertexAttribPointer(0,2,G.FLOAT,false,0,0); G.bindVertexArray(null);
const tex=(w,h,f,lin)=>{ const t=G.createTexture(); G.bindTexture(G.TEXTURE_2D,t); G.texStorage2D(G.TEXTURE_2D,1,f,w,h); const l=lin?G.LINEAR:G.NEAREST; G.texParameteri(G.TEXTURE_2D,G.TEXTURE_MIN_FILTER,l); G.texParameteri(G.TEXTURE_2D,G.TEXTURE_MAG_FILTER,l); G.texParameteri(G.TEXTURE_2D,G.TEXTURE_WRAP_S,G.CLAMP_TO_EDGE); G.texParameteri(G.TEXTURE_2D,G.TEXTURE_WRAP_T,G.CLAMP_TO_EDGE); return t; };
const fbo=(ts,w,h,depth)=>{ const f=G.createFramebuffer(); G.bindFramebuffer(G.FRAMEBUFFER,f); ts.forEach((t,i)=>G.framebufferTexture2D(G.FRAMEBUFFER,G.COLOR_ATTACHMENT0+i,G.TEXTURE_2D,t,0)); if(depth){ const r=G.createRenderbuffer(); G.bindRenderbuffer(G.RENDERBUFFER,r); G.renderbufferStorage(G.RENDERBUFFER,G.DEPTH_COMPONENT24,w,h); G.framebufferRenderbuffer(G.FRAMEBUFFER,G.DEPTH_ATTACHMENT,G.RENDERBUFFER,r); } G.drawBuffers(ts.map((_,i)=>G.COLOR_ATTACHMENT0+i)); const s=G.checkFramebufferStatus(G.FRAMEBUFFER); if(s!==G.FRAMEBUFFER_COMPLETE) console.log('K3 fbo',s); return f; };
let gb=null; const need=(w,h)=>{ if(gb&&gb.w===w&&gb.h===h) return gb; if(gb){ gb.t.forEach(t=>G.deleteTexture(t)); G.deleteFramebuffer(gb.f); } cv.width=w; cv.height=h; const t=[tex(w,h,G.RGBA32F),tex(w,h,G.RGBA16F),tex(w,h,G.RGBA16F),tex(w,h,G.RGBA16F)]; return gb={w,h,t,f:fbo(t,w,h,true)}; };
const SM=1024, sm={t:tex(SM,SM,G.RGBA32F,true),u:tex(SM,SM,G.RGBA32F,true)}; sm.f=fbo([sm.t],SM,SM,true); sm.g=fbo([sm.u],SM,SM); sm.b=fbo([sm.t],SM,SM);
const upload=(v,ix)=>{ const va=G.createVertexArray(); G.bindVertexArray(va); const b=G.createBuffer(); G.bindBuffer(G.ARRAY_BUFFER,b); G.bufferData(G.ARRAY_BUFFER,v,G.STATIC_DRAW); [3,3,3,4,3].reduce((o,n,i)=>{ G.enableVertexAttribArray(i); G.vertexAttribPointer(i,n,G.FLOAT,false,64,o); return o+n*4; },0); const e=G.createBuffer(); G.bindBuffer(G.ELEMENT_ARRAY_BUFFER,e); G.bufferData(G.ELEMENT_ARRAY_BUFFER,ix,G.STATIC_DRAW); G.bindVertexArray(null); return {va,n:ix.length,b,e}; };
const rot=(yaw,pitch,roll)=>{ const [a,b,c]=[yaw,pitch,roll].map(v=>v*Math.PI/180), ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(b),sb=Math.sin(b),cc=Math.cos(c),sc=Math.sin(c); // rows
  const Y=[[ca,0,sa],[0,1,0],[-sa,0,ca]], X=[[1,0,0],[0,cb,-sb],[0,sb,cb]], Z=[[cc,-sc,0],[sc,cc,0],[0,0,1]], m=(A,B)=>A.map(r=>[0,1,2].map(j=>r[0]*B[0][j]+r[1]*B[1][j]+r[2]*B[2][j])); return m(Z,m(X,Y)); };
const ap=(R,v)=>R.map(r=>r[0]*v[0]+r[1]*v[1]+r[2]*v[2]), col=R=>new Float32Array([R[0][0],R[1][0],R[2][0],R[0][1],R[1][1],R[2][1],R[0][2],R[1][2],R[2][2]]);
// the camera: project(p) -> [x, y, depth, scale]
const camera=({yaw=0,pitch=0,roll=0,x=540,y=760,s=1,D=2000})=>{ const R=rot(yaw,pitch,roll); return {R,D,s,x,y,pr:p=>{ const q=ap(R,[p[0]-PIV[0],p[1]-PIV[1],p[2]-PIV[2]]), k=D/(D-q[2]); return [x+s*k*q[0],y+s*k*q[1],q[2],s*k]; },dir:v=>ap(R,v)}; };
const drawGeo=(C,list,fr,w,h)=>{ const g=need(w,h); G.bindFramebuffer(G.FRAMEBUFFER,g.f); G.viewport(0,0,w,h); G.enable(G.DEPTH_TEST); G.disable(G.BLEND); G.clearColor(0,0,0,0); for(let i=0;i<4;i++) G.clearBufferfv(G.COLOR,i,i?[0,0,0,0]:[0,0,0,-5000]); G.clearBufferfv(G.DEPTH,0,[1]); G.useProgram(pGeo.p); G.uniformMatrix3fv(pGeo.u.R,false,col(C.R)); G.uniform3f(pGeo.u.piv,...PIV); G.uniform4f(pGeo.u.cam,C.D,C.s,C.x,C.y); G.uniform4f(pGeo.u.fr,...fr); for(const m of list){ G.bindVertexArray(m.va); G.drawElements(G.TRIANGLES,m.n,G.UNSIGNED_INT,0); } G.bindVertexArray(null); return g; };
// light camera: L = direction towards the light in view space
const drawShadow=(C,L,list,box)=>{ const l=K3.V3.nrm(L), f=K3.V3.nrm(K3.V3.cross([0,1,0],l)), u=K3.V3.cross(l,f), RL=[f,u,l], RR=RL.map(r=>[0,1,2].map(j=>r[0]*C.R[0][j]+r[1]*C.R[1][j]+r[2]*C.R[2][j])); G.bindFramebuffer(G.FRAMEBUFFER,sm.f); G.viewport(0,0,SM,SM); G.enable(G.DEPTH_TEST); G.clearBufferfv(G.COLOR,0,[-3,9,0,0]); G.clearBufferfv(G.DEPTH,0,[1]); G.useProgram(pShd.p); G.uniformMatrix3fv(pShd.u.R,false,col(RR)); G.uniform3f(pShd.u.piv,...PIV); G.uniform4f(pShd.u.box,...box,0); for(const m of list){ G.bindVertexArray(m.va); G.drawElements(G.TRIANGLES,m.n,G.UNSIGNED_INT,0); } G.bindVertexArray(vaQ); G.disable(G.DEPTH_TEST); G.useProgram(pBlur.p); G.activeTexture(G.TEXTURE0); G.uniform1i(pBlur.u.T,0); const r=.9/SM; G.bindFramebuffer(G.FRAMEBUFFER,sm.g); G.bindTexture(G.TEXTURE_2D,sm.t); G.uniform2f(pBlur.u.st,r,0); G.drawArrays(G.TRIANGLES,0,3); G.bindFramebuffer(G.FRAMEBUFFER,sm.b); G.bindTexture(G.TEXTURE_2D,sm.u); G.uniform2f(pBlur.u.st,0,r); G.drawArrays(G.TRIANGLES,0,3); return {RR,box}; };
return {G,cv,prog,QV,HEAD,vaQ,tex,fbo,sm,SM,upload,camera,drawGeo,drawShadow,col,PIV,rot,get gb(){ return gb; }};
})();
// ---------------------------------------------------------------- the other solid parts: robe, beard, locks, crown
const K3G=(()=>{
const {tab,at,smin,smax,ss,V3,dHead,grad,netMesh,JO,PM}=K3, {add,sub,mul,nrm,cross,mix,dot}=V3;
const ID={skin:1,hair:2,beard:3,gold:4,stone:5,robe:6,collar:7,ring:8,lash:9};
// shoulders and robe
const BW=tab([[1000,150],[1060,170],[1110,232],[1160,330],[1220,452],[1290,556],[1380,622],[1500,650],[1690,660]]), BD=tab([[1000,140],[1060,152],[1110,180],[1170,212],[1250,250],[1400,292],[1690,320]]);
const dBody=(x,y,z)=>{ const w=at(BW,y),b=at(BD,y),ax=Math.abs(x),dz=Math.abs(z+112),q=Math.pow(Math.pow(ax/w,2.15)+Math.pow(dz/b,2.15),1/2.15); let d=q<.05?-150:(1-1/q)*Math.hypot(ax,dz)*.62; return smax(d,1040-y,30); };
// beard: a coat over the jaw that gets thicker away from its edge, plus a long squared block
const edgeB=(th,y)=>{ const a=Math.abs(th); return y-(a>1.28?640:a>.92?lerp(748,640,sm((a-.92)/.36)):a>.36?lerp(790,748,sm((a-.36)/.56)):lerp(800,790,a/.36)); };   // how far below the cheek line
const BBW=tab([[700,196],[780,206],[860,196],[940,176],[1020,160],[1100,150],[1200,142],[1300,136]]), BBF=tab([[700,300],[800,330],[880,346],[960,350],[1040,344],[1120,328],[1200,308],[1300,290]]), BBB=tab([[700,-20],[820,30],[900,95],[960,130],[1040,150],[1120,160],[1300,150]]);
let BL=1190; const inJaw=(y,z)=>{ if(K3.TH<=0) return [y,z]; const dy=y-JO[0],dz=z-JO[1],r=Math.hypot(dy,dz),f=Math.atan2(dy,dz),g=f-K3.TH*ss(PM-.05,PM+K3.TH+.05,f)*(1-.55*ss(330,620,r)); return [JO[0]+r*Math.sin(g),JO[1]+r*Math.cos(g)]; };
const outJaw=p=>{ if(K3.TH<=0) return p; const dy=p[1]-JO[0],dz=p[2]-JO[1],r=Math.hypot(dy,dz),f=Math.atan2(dy,dz),g=f+K3.TH*ss(PM-.02,PM+.04,f)*(1-.55*ss(330,620,r)); return [p[0],JO[0]+r*Math.sin(g),JO[1]+r*Math.cos(g)]; };
const dBeard=(x,y,z)=>{ const h=dHead(x,y,z), ax=Math.abs(x), [y0,z0]=inJaw(y,z), th=Math.atan2(ax,z0), e=edgeB(th,y0); let t=-6+34*ss(0,95,e)-60*Math.max(0,1-Math.hypot(ax/(72+14*Math.min(1,K3.TH*3)),(y0-812)/27))-40*ss(1.35,1.7,th); let d=Math.max(h-t,-(h+14));
  const w=at(BBW,y0),f=at(BBF,y0),b=at(BBB,y0),c=(f+b)/2,r=(f-b)/2,q=Math.pow(Math.pow(ax/w,2.3)+Math.pow(Math.abs(z0-c)/r,2.3),1/2.3); let l=q<.05?-90:(1-1/q)*Math.hypot(ax,z0-c)*.9; l=smax(l,y0-BL+22*Math.cos(x/31+1)+14*Math.cos(x/13),26); l=smax(l,860-y0,40); return smin(d,l,30); };
const dAll=(x,y,z)=>smin(dHead(x,y,z),dBody(x,y,z),40);
// the volume of the hair: a cap over the skull and a curtain behind the face; the locks lie on it
const HV={glory:{w:tab([[200,250],[340,284],[450,298],[600,314],[760,326],[900,322],[1020,300],[1120,268]]),b:tab([[200,-380],[340,-424],[500,-446],[700,-436],[900,-396],[1060,-350],[1120,-330]]),f:tab([[100,420],[300,60],[400,40],[500,12],[570,-50],[640,-104],[760,-100],[900,-70],[1020,-30],[1120,0]]),bot:1070,cap:[262,300,346,0]},
 beast:{w:tab([[200,262],[340,302],[450,318],[600,336],[760,352],[900,360],[1100,366],[1500,350]]),b:tab([[200,-390],[340,-440],[500,-462],[700,-460],[900,-440],[1100,-430],[1500,-420]]),f:tab([[100,420],[230,372],[296,312],[360,244],[440,150],[520,66],[570,-20],[640,-80],[760,-84],[900,-50],[1050,-10],[1500,20]]),bot:1420,cap:[284,322,366,0]},
 humble:{w:tab([[200,258],[340,296],[450,310],[600,324],[760,336],[900,338],[1100,330],[1500,300]]),b:tab([[200,-388],[340,-436],[500,-456],[700,-450],[900,-424],[1100,-400],[1500,-380]]),f:tab([[100,420],[230,372],[296,312],[360,244],[440,150],[520,66],[570,-20],[640,-90],[760,-92],[900,-60],[1050,-20],[1500,10]]),bot:1300,cap:[278,316,362,0]}};
let HS=HV.glory; const dMane=(x,y,z)=>{ const ax=Math.abs(x),w=at(HS.w,y),b=at(HS.b,y),cz=-70,dz=z-cz,e=dz<0?-(b-cz):180+90*ss(700,300,y),q=Math.pow(Math.pow(ax/w,2.2)+Math.pow(Math.abs(dz)/e,2.2),1/2.2); let d=q<.05?-150:(1-1/q)*Math.hypot(ax,dz); d=smax(d,260-y,80); const [rx,ry,rz]=HS.cap,sx=ax/rx,sy=(y-395)/ry,sz=(z+46)/rz,s1=Math.sqrt(sx*sx+sy*sy+sz*sz)||.01; const aq=Math.atan2(x,z+46); d=smin(d,(1-1/s1)*Math.hypot(ax,y-395,z+46)-(HS===HV.glory?0:5*Math.sin(ax/31+y/47)+5*Math.sin(z/43+ax/90+1)),40); d=smax(d,(z-at(HS.f,y))*.8,26); return smax(d,y-HS.bot-14*Math.sin(ax/38),40); };
// ---- mesh bags
const bag=()=>({v:[],i:[],n:0}), vert=(b,p,n,s,a,t)=>{ b.v.push(p[0],p[1],p[2],n[0],n[1],n[2],s[0],s[1],s[2],a[0],a[1],a[2],a[3],t[0],t[1],t[2]); return b.n++; }, up=b=>K3R.upload(new Float32Array(b.v),new Uint32Array(b.i));
const mass=p=>{ const y=clamp(p[1],330,1100), cz=-50-20*ss(500,1000,y); return nrm([p[0]/1.0,(p[1]-y)*1.0-20,(p[2]-cz)*.92]); };
// one lock of hair: a tapered, slightly domed ribbon along pts; w(u) half width, th(u) height of the dome
function ribbon(b,pts,nr,w,th,id,seed,sn){ const n=pts.length-1,K=12; let base=b.n; for(let i=0;i<=n;i++){ const u=i/n,T=nrm(sub(pts[Math.min(n,i+1)],pts[Math.max(0,i-1)])),S=nrm(cross(T,nr[i])),N=nrm(cross(S,T)),W=w(u),H=Math.min(th(u),W*.95),M=sn?sn(pts[i],N):mass(pts[i]); for(let k=0;k<=K;k++){ const f=k/K*TAU, v=Math.cos(f), z=Math.sin(f), h=z>0?H:H*.7, p=add(add(pts[i],mul(S,W*v)),mul(N,h*z)), q=nrm(add(mul(N,z/h),mul(S,v/W))), qs=nrm(add(mul(N,.55+.45*z),mul(S,v*.9))); vert(b,p,q,nrm(add(mul(M,.80),mul(qs,.36))),[id,u,v*(z<-.01?1:1),seed],T); } } for(let i=0;i<n;i++) for(let k=0;k<K;k++){ const a=base+i*(K+1)+k,c=a+K+1; b.i.push(a,a+1,c,a+1,c+1,c); } }
// let a strand fall: it starts at root, leaves in direction dir, is pulled down and stays outside the body
let HX=null; function grow(root,dir,o){ const N=Math.round((o.n||22)*1.5),L=o.len,ds=L/N,co=o.co||dAll; let p=root.slice(),d=nrm(dir); const P=[p.slice()],Q=[]; for(let i=1;i<=N;i++){ const u=i/N; d=nrm(add(add(mul(d,o.stiff??1.6),[0,(o.grav??.5),0]),mul(o.wind||[0,0,0],u))); if(HX) d=nrm(add(d,mul([HX.x-HX.w*p[2]/300,HX.y,HX.z+HX.w*p[0]/300],Math.min(1,u*1.3)))); let q=add(p,mul(d,ds)); const off=(o.off??20)*(o.offU?o.offU(u):1); for(let k=0;k<2;k++){ const h=co(q[0],q[1],q[2]); if(h<off){ const g=grad(co,q[0],q[1],q[2],6); q=add(q,mul(g,off-h)); } } d=nrm(add(mul(d,.45),mul(nrm(sub(q,p)),.55))); p=q; P.push(p.slice()); }
  for(let i=0;i<=N;i++) Q.push(P[i]); const nr=Q.map((p,i)=>{ const h=co(p[0],p[1],p[2]), g=h<90?grad(co,p[0],p[1],p[2],8):mass(p); return nrm(mix(g,mass(p),clamp((h-20)/70)*.8+.1)); });
  if(o.amp) for(let i=0;i<=N;i++){ const u=i/N,T=nrm(sub(Q[Math.min(N,i+1)],Q[Math.max(0,i-1)])),S=nrm(cross(T,nr[i])),a=o.amp*Math.min(1,u*2.2)*(o.ampU?o.ampU(u):1),f=u*L/(o.wl||360)*TAU+(o.ph||0); P[i]=add(Q[i],add(mul(S,a*Math.sin(f)),mul(nr[i],a*.45*(1+Math.cos(f*1.0+.8))))); }
  if(o.curl){ const m=Math.floor(N*(1-(o.curlU||.22))),T=nrm(sub(P[m],P[m-1])),S=nrm(cross(T,nr[m])); let a=0,q=P[m]; const st=L*(o.curlU||.22)/(N-m); for(let i=m+1;i<=N;i++){ const k=(i-m)/(N-m); a+=o.curl*(.25+1.1*k)/(N-m)*2; q=add(q,mul(add(mul(T,Math.cos(a)),mul(S,Math.sin(a))),st*(1-.45*k))); P[i]=q; nr[i]=nr[m]; } }
  return {P,nr}; }
const taper=(w,a=.55,c=.3,e=.8)=>u=>w*(u<c?lerp(a,1,sm(u/c)):Math.pow(1-(u-c)/(1-c),e))+.4;
const onHead=(th,y,off=0)=>{ let r=60,s=Math.sin(th),c=Math.cos(th); let lo=40,hi=520; for(let k=0;k<22;k++){ const m=(lo+hi)/2; if(dHead(s*m,y,c*m,true)<off) lo=m; else hi=m; } r=(lo+hi)/2; return [s*r,y,c*r]; };
const jt=(s,a)=>(rnd(s)-.5)*2*a;
return {setHX:v=>{ HX=v||null; },ID,dBody,dBeard,dAll,bag,vert,up,ribbon,grow,taper,onHead,mass,jt,edgeB,outJaw,inJaw,setBL:v=>{ BL=v; },dMane,setHS:v=>{ HS=HV[v]; }};
})();
// ---------------------------------------------------------------- building all parts of one figure
const K3B=(()=>{
const {tab,at,ss,V3,dHead,grad,netMesh}=K3, {add,sub,mul,nrm,cross,mix,dot}=V3, {ID,bag,vert,up,ribbon,grow,taper,onHead,mass,jt,dBody,dBeard,dAll,dMane}=K3G, cache={}, D=Math.PI/180;
const LRU=[], keep=(k,f)=>{ if(cache[k]) return cache[k]; if(/^(skin|beard)/.test(k)){ LRU.push(k); while(LRU.length>10){ const q=LRU.shift(),c=cache[q]; delete cache[q]; const G=K3R.G; if(c&&c.gl){ G.deleteVertexArray(c.gl.va); G.deleteBuffer(c.gl.b); G.deleteBuffer(c.gl.e); } } } return cache[k]=f(); };
// skin: the mesh, the real normals (for lines) and the simplified normals (for light)
const skin=(th,thin)=>keep('skin'+th.toFixed(3)+thin,()=>{ K3.set(th,thin); const m=netMesh(dHead,[-330,70,-420],[330,1190,460],6), n=m.pos.length/3, vb=new Float32Array(n*16), sf=(x,y,z)=>dHead(x,y,z,true), e3=K3.EAR.e3; for(let i=0;i<n;i++){ const p=[m.pos[i*3],m.pos[i*3+1],m.pos[i*3+2]], g=[m.nr[i*3],m.nr[i*3+1],m.nr[i*3+2]], ds=sf(...p), k=ss(5,24,ds), q=grad(sf,p[0],p[1],p[2],5); let sn=nrm(mix(q,g,k)); { const ax=Math.abs(p[0]), nk=k*ss(12,24,ax)*(1-ss(58,70,ax))*ss(560,600,p[1])*(p[2]>250?1:0); if(nk) sn=nrm(mix(sn,[Math.sign(p[0])*.88,.06,.46],nk*.92)); } const ear=Math.hypot(Math.abs(p[0])-K3.EAR.c[0],p[1]-K3.EAR.c[1],p[2]-K3.EAR.c[2])<120&&p[2]<20?k:0; if(ear) sn=nrm(mix(sn,[Math.sign(p[0])*e3[0],e3[1],e3[2]],.6*ear)); vb.set(p,i*16); vb.set(g,i*16+3); vb.set(sn,i*16+6); vb[i*16+9]=ID.skin; vb[i*16+10]=ear; vb[i*16+11]=ear?0:k; vb[i*16+13]=1; } return {gl:up2(vb,m.idx),m,lines:edges(m.idx)}; });
const up2=(v,i)=>K3R.upload(v,i);
// which triangles share which edges (needed to chain the outline into long pen strokes)
const edges=ix=>{ const T=ix.length/3, te=new Int32Array(ix.length), M=new Map(), ea=[]; let n=0; for(let t=0;t<T;t++) for(let k=0;k<3;k++){ let a=ix[t*3+k],b=ix[t*3+(k+1)%3]; if(a>b){ const c=a; a=b; b=c; } const key=a*1048576+b; let e=M.get(key); if(e===undefined){ e=n++; M.set(key,e); ea.push(a,b); } te[t*3+k]=e; } return {te,ev:new Int32Array(ea),n}; };
const solid=(key,f,lo,hi,h,id,uv)=>keep(key,()=>{ const m=netMesh(f,lo,hi,h), n=m.pos.length/3, vb=new Float32Array(n*16); for(let i=0;i<n;i++){ const p=[m.pos[i*3],m.pos[i*3+1],m.pos[i*3+2]], g=[m.nr[i*3],m.nr[i*3+1],m.nr[i*3+2]], a=uv(p,g); vb.set(p,i*16); vb.set(g,i*16+3); vb.set(a.s||g,i*16+6); vb.set([id,...a.a],i*16+9); vb.set(a.t||[0,1,0],i*16+13); } return {gl:up2(vb,m.idx),m,lines:null}; });
const robe=()=>solid('robe',dBody,[-680,1030,-460],[680,1690,300],14,ID.robe,(p,g)=>({a:[p[1]/100,Math.atan2(p[0],p[2]+112),0]}));
const beard=(bl,th,thin=0)=>(K3.set(th,thin),K3G.setBL(bl),solid('beard'+bl+th.toFixed(3)+thin,dBeard,[-300,560,-100],[300,1330,440],8,ID.beard,(p,g)=>({a:[(p[1]-700)/500,Math.atan2(p[0],p[2]-120)*3.2,.5],s:nrm(mix(g,mass(p),.35))})));
const mane=st=>(K3G.setHS(st),solid('mane'+st,dMane,[-400,50,-520],[400,1460,460],10,ID.hair,(p,g)=>({a:[(p[1]-200)/1000,Math.atan2(p[0],-(p[2]+60))*2.6,.5],s:nrm(mix(g,mass(p),.4)),t:[0,1,0]})));
// ---- crown
const CR={z:-48,a:304,b:392,y:394,bh:80,mh:150,n:10}, crP=(t,h,o=0)=>{ const f=1+h*.00042, a=(CR.a*f+o), b=(CR.b*f+o); return [Math.sin(t)*a,CR.y+8*Math.cos(t)-h,CR.z+Math.cos(t)*b]; };
const crN=t=>nrm([Math.sin(t)/CR.a,-.0003,Math.cos(t)/CR.b]);
const crP0=crP; const crown=(up0=0)=>keep('crown'+up0,()=>{ const crP=(t,h,o)=>{ const p=crP0(t,h,o); return [p[0],p[1]-up0,p[2]]; }; const b=bag(), g=bag(), prof=[[0,-8],[0,4],[5,10],[13,11],[18,5],[19,3],[61,3],[62,5],[67,11],[75,10],[80,4],[80,-8]], N=150; for(let i=0;i<=N;i++) for(let k=0;k<prof.length;k++){ const t=i/N*TAU, [h,o]=prof[k], p=crP(t,h,o), q0=prof[Math.max(0,k-1)],q1=prof[Math.min(prof.length-1,k+1)], dn=[q1[0]-q0[0],q1[1]-q0[1]], l=Math.hypot(...dn)||1, out=crN(t), n=nrm(add(mul(out,dn[0]/l),[0,dn[1]/l,0])); vert(b,p,n,n,[ID.gold,h/80,t,0],[0,1,0]); if(i&&k){ const m=prof.length,c=b.n-1; b.i.push(c,c-1,c-m,c-1,c-m-1,c-m); } }
  const lines=[]; const quad=(P,n,s=0)=>{ const o=b.n; for(const p of P) vert(b,p,n,n,[ID.gold,2,0,s],[0,1,0]); b.i.push(o,o+1,o+2,o,o+2,o+3); };
  // stepped battlements
  const pitch=TAU/CR.n, W=[.43,.285,.14], R=(CR.a+CR.b)/2; for(let m=0;m<CR.n;m++){ const t0=m*pitch, Q=[]; for(let s=0;s<3;s++){ const h0=CR.bh+s*CR.mh/3, h1=h0+CR.mh/3; Q.push([t0-W[s]*pitch,h0],[t0-W[s]*pitch,h1]); } const P=[...Q,...Q.slice().reverse().map(([t,h])=>[2*t0-t,h])]; const F=P.map(([t,h])=>crP(t,h,6)), I=P.map(([t,h])=>crP(t,h,-10)); lines.push({p:F.concat([]),k:1,t:t0}); lines.push({p:I,k:.6,t:t0}); { const e=.045*pitch,hh=9,K=[]; for(let s=0;s<3;s++){ const h0=CR.bh+s*CR.mh/3-(s?hh:-hh), h1=CR.bh+(s+1)*CR.mh/3-hh; K.push([t0-W[s]*pitch+e,h0],[t0-W[s]*pitch+e,h1]); } const q=[...K,...K.slice().reverse().map(([t,h])=>[2*t0-t,h])]; lines.push({p:q.map(([t,h])=>crP(t,h,6.5)),k:.42,t:t0}); }
    for(let s=0;s<3;s++){ const h0=CR.bh+s*CR.mh/3-(s?2:0), h1=CR.bh+(s+1)*CR.mh/3, D=6-s; for(let j=0;j<D;j++){ const a=t0+W[s]*pitch*(j/D*2-1),c=t0+W[s]*pitch*((j+1)/D*2-1); quad([crP(a,h0,6),crP(c,h0,6),crP(c,h1,6),crP(a,h1,6)],crN(t0),1); quad([crP(a,h0,-10),crP(c,h0,-10),crP(c,h1,-10),crP(a,h1,-10)],mul(crN((a+c)/2),-1),2); } }
    for(let i=0;i<P.length-1;i++){ const e=nrm(sub(F[i+1],F[i])), n=nrm(cross(e,crN(P[i][0]))); quad([F[i],F[i+1],I[i+1],I[i]],n[1]>0.5?mul(n,-1):n,3); lines.push({p:[F[i],I[i]],k:.5,t:t0}); } }
  // eight-petal flowers and the blue stone in front
  const flowers=20; for(let f=0;f<flowers;f++){ const t=f/flowers*TAU; const big=f===0, c=crP(t,40,4), n=crN(t), sx=nrm([n[2],0,-n[0]]), sy=[0,-1,0]; if(big){ for(const [rad,hh,id] of [[34,9,ID.gold],[26,17,ID.stone]]){ const o=b.n; for(let i=0;i<=5;i++) for(let j=0;j<=20;j++){ const r=i/5*rad,a=j/20*TAU,z=hh*Math.sqrt(Math.max(0,1-Math.pow(i/5,3))); const p=add(c,add(add(mul(sx,Math.cos(a)*r*.86),mul(sy,Math.sin(a)*r)),mul(n,z))), nn=nrm(add(mul(n,1.1-.7*i/5),add(mul(sx,Math.cos(a)*i/5),mul(sy,Math.sin(a)*i/5)))); vert(b,p,nn,nn,[id,i/5,a,4],[0,1,0]); if(i&&j){ const q=b.n-1; b.i.push(q,q-1,q-21,q-1,q-22,q-21); } } } continue; }
    for(let k=0;k<8;k++){ const a=k/8*TAU+.2,o=b.n, ca=Math.cos(a),sa=Math.sin(a); for(let i=0;i<=4;i++) for(let j=0;j<=4;j++){ const u=i/4,v=j/2-1, r=5+20*u, w=9.6*Math.pow(Math.sin(Math.PI*Math.min(.96,.10+u*.80)),.7)*v, h=6*(1-v*v)*Math.sin(Math.PI*(.12+u*.8)); const X1=ca*r-sa*w,Y1=sa*r+ca*w; const p=add(c,add(add(mul(sx,X1),mul(sy,Y1)),mul(n,h))), nn=nrm(add(n,add(mul(sx,(-sa*v*.8+ca*(u-.4)*.9)),mul(sy,(ca*v*.8+sa*(u-.4)*.9))))); vert(b,p,nn,nn,[ID.gold,u,v,5],[0,1,0]); if(i&&j){ const q=b.n-1; b.i.push(q,q-1,q-5,q-1,q-6,q-5); } } } }
  return {gl:up(b),lines}; });
// ---- the gold ring in the ear
const ring=()=>keep('ring',()=>{ const b=bag(); for(const s of [-1,1]) { const c=K3.earP(-88,-6,6); for(let i=0;i<=28;i++) for(let j=0;j<=8;j++){ const a=i/28*TAU,q=j/8*TAU,R=22,r=4.6; const e=[Math.sin(a)*.25,-Math.cos(a),Math.sin(a)*.97]; const n=nrm(add(mul(e,Math.cos(q)),mul([.97,0,-.25],Math.sin(q)))), p=add(add(c,mul(e,R)),mul(n,r)); vert(b,[p[0]*s,p[1],p[2]],[n[0]*s,n[1],n[2]],[n[0]*s,n[1],n[2]],[ID.ring,a,0,6],[0,1,0]); if(i&&j){ const k=b.n-1; b.i.push(k,k-1,k-9,k-1,k-10,k-9); } } } return {gl:up(b)}; });
return {cache,skin,robe,beard,mane,crown,ring,CR,crP,crN,solid,edges};
})();
// ---------------------------------------------------------------- hair and beard, lock by lock
const K3H=(()=>{
const {ss,V3,dHead,grad}=K3, {add,sub,mul,nrm,cross,mix}=V3, {ID,bag,up,ribbon,grow,taper,onHead,mass,jt,dBody,dBeard,dAll,edgeB,outJaw}=K3G, DG=Math.PI/180;
// a point on the closed face seen from the front, lifted off the skin
const front=(x,y,off=0)=>{ const t=K3.TH; if(t) K3.set(0,0); let a=460,b=40; for(let k=0;k<20;k++){ const m=(a+b)/2; if(dHead(x,y,m)<off) b=m; else a=m; } if(t) K3.set(t,0); return [x,y,(a+b)/2]; };
const path=(P,nr,N=14)=>{ const q=cr3(P,N), n=q.map(p=>nr?nr(p):mass(p)); return {P:q,nr:n}; };
const cr3=(p,N)=>{ const n=p.length,g=i=>p[Math.max(0,Math.min(n-1,i))],o=[]; for(let i=0;i<=N;i++){ const f=i/N*(n-1),k=Math.min(n-2,f|0),t=f-k,a=g(k-1),b=g(k),c=g(k+1),d=g(k+2); o.push([0,1,2].map(j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t*t*t))); } return o; };
function hair(o){ const b=bag(), t=(o.t||0)*TAU, w=o.wind??.3, st=o.stage; let sd=1; const wd=(k,ph)=>mul(o.windDir||[-1,-.25,-.35],k*w*(.55+.45*Math.sin(t+ph)));
  const add1=(root,dir,p,W,T,g=0)=>{ const L=grow(root,dir,{...p,ph:(p.ph||0)+ (w>0?Math.sin(t+sd)*.35*Math.min(1,w):0)}); ribbon(b,L.P,L.nr,W,typeof T==='function'?T:()=>T,ID.hair,sd+g*1000); };
  const cm=(x,y,z)=>Math.min(K3G.dMane(x,y,z),dBody(x,y,z)-6); const onM=(th,y,off)=>{ const c=Math.sin(th),d=Math.cos(th); let lo=20,hi=620; for(let k=0;k<20;k++){ const m=(lo+hi)/2; if(K3G.dMane(c*m,y,d*m-70)<off) lo=m; else hi=m; } return [c*lo,y,d*lo-70]; };
  if(st==='glory'){ for(const s of [-1,1]){ const R=(th,y,off)=>onM(th*DG*s,y,off);
      // lower row: heavy waves that end on the shoulders
      [[92,60,760],[112,74,790],[134,66,745],[156,78,800],[174,60,770]].forEach(([th,W,l],i)=>{ sd++; add1(R(th+(s>0?4:0),412,0),[s*.3*Math.sin(th*DG),1,.3*Math.cos(th*DG)],{co:cm,len:l-64+jt(sd,46),off:4,offU:u=>1+5*u*u,amp:30,wl:440,ph:i*1.35+(s>0?.9:0),grav:.6,n:26,wind:wd(.10,sd)},taper(W*1.12,.85,.45,.92),22); });
      // upper row: shorter, broad, turned outwards at the ends
      [[80,52,640],[101,70,560],[126,62,650],[150,72,590],[170,58,640]].forEach(([th,W,l],i)=>{ sd++; add1(R(th,414,0),[s*.5*Math.sin(th*DG),1,.5*Math.cos(th*DG)],{co:cm,len:l-64+jt(sd,50),off:16,offU:u=>1+.5*u,amp:36,wl:460,ph:i*1.8+(s>0?1.6:.4),grav:.6,n:24,wind:wd(.14,sd)},taper(W,.8,.4,.95),24); });
      // from the temple back over the ear
      [[60,420,30,500],[67,416,44,580],[74,412,50,660]].forEach(([th,y,W,l],i)=>{ sd++; add1(onHead(th*DG*s,y,3),[s*.15,.34,-1],{co:(x,y,z)=>Math.min(cm(x,y,z),dHead(x,y,z)),len:l,off:8+i*5,amp:14,wl:430,ph:sd+(s>0?.5:0),grav:.30,stiff:2.2,n:24,wind:wd(.10,sd)},taper(W,.45,.35,.95),20); });
    } }
  else { const beast=st==='beast'; for(const s of [-1,1]){ const R=(th,y,off)=>onHead(th*DG*s,y,off);
      const LEN=beast?980:o.nocrown?760:900, RM=(th,y,off)=>onM(th*DG*s,y,off);
      // curtain behind the face: broad, uneven, overlapping
      [[88,66],[104,84],[121,70],[138,92],[156,74],[173,80]].forEach(([th,W],i)=>{ sd++; add1(RM(th+jt(sd,4),330,0),[s*.4*Math.sin(th*DG),1,.4*Math.cos(th*DG)],{co:cm,len:LEN+jt(sd+.3,90),off:5,offU:u=>1+8*u*u,amp:beast?36:30,wl:beast?560:520,ph:i*1.7+s*.8,grav:.6,n:26,wind:wd(.16,sd)},taper(W*(beast?1.32:1.26),.85,.4,.66),18); });
      // from the hairline up, back over the head and down the sides
      [[13,276,44],[30,286,58],[46,300,62],[62,330,60],[78,372,60],[40,150,66],[80,170,70],[120,170,74],[160,180,70]].forEach(([th,y,W],i)=>{ sd++; add1(RM(th,y,-4),[s*(.75+.25*Math.sin(th*DG)),-.10,.30*Math.cos(th*DG)-.62],{co:cm,len:LEN+60+jt(sd+.3,100),off:12+(i%3)*4,offU:u=>.6+1.3*u,amp:beast?34:30,wl:beast?540:500,ph:i*2.1+s*.7,grav:.46,stiff:1.5,n:28,wind:add(wd(.2,sd),[0,0,beast?-.34:-.26])},taper(W*1.2*(1+jt(sd+.1,.12)),.40,.32,.66),16); });
      // loose locks beside and over the face
      const F=beast?[[11,286,360,26,.34,s>0],[26,294,300,17,.55,s<0],[58,324,820,50,.95,1],[69,348,880,58,1.05,1]]:[[57,320,760,42,.95,1],[67,340,840,52,1.05,1],[14,290,270,17,.45,s>0]]; F.forEach(([th,y,len,W,k,on],i)=>{ sd++; if(!on) return; add1(onHead(th*DG*s,y,14),[s*(.35+.8*k),-.20,.34],{len,off:9+4*i,amp:9,wl:330,ph:sd*1.7,grav:.75,stiff:1.7,n:24,wind:wd(.22,sd)},taper(W,.42,.35,.62),9); }); }
    // short tufts that break the round top
    for(let i=0;i<10;i++){ sd++; const th=(i-4.5)*36+jt(sd,10); const p=onM(th*DG,136+jt(sd,20),-4); add1(p,[Math.sin(th*DG)*.8,-.42,Math.cos(th*DG)*.6-.7],{co:cm,len:170+jt(sd,50),off:4,offU:u=>1+3.6*u*u,amp:5,wl:300,ph:sd,grav:.42,stiff:1.2,wind:wd(.3,sd)},taper(24,.7,.35,.75),9); } }
  return {gl:up(b)}; }
function beardL(o){ const b=bag(), st=o.stage, t=(o.t||0)*TAU, w=o.wind??.3; let sd=100; const co=(x,y,z)=>Math.min(dBeard(x,y,z),dHead(x,y,z)), BLN=o.bl; const J=p=>outJaw(p);
  const lk=(root,dir,p,W,T)=>{ const L=grow(root,dir,{co,...p}); ribbon(b,L.P,L.nr,W,()=>T,ID.beard,sd,(p,n)=>mix(mass(p),n,.35)); };
  const RT=(th,y,off)=>{ const T=K3.TH; if(T) K3.set(0,0); let lo=60,hi=480; const s=Math.sin(th),c=Math.cos(th); for(let k=0;k<18;k++){ const m=(lo+hi)/2; if(co(s*m,y,c*m)<off) lo=m; else hi=m; } if(T) K3.set(T,0); return J([s*lo,y,c*lo]); };
  if(st==='glory'){ // big flat waves in three rows, each ends in a curl, squared at the bottom
    [[8,884,.98,42,64,3],[7,850,.70,40,70,10],[8,0,.34,30,80,8],[4,872,.86,32,24,20]].forEach(([n,yb,dn,W,span,off],r)=>{ for(let i=0;i<n;i++){ sd++; const a=i/(n-1)*2-1; if(r===2&&Math.abs(a)<(K3.TH>0?.66:.4)) continue; const th=a*span*DG+jt(sd,.05), y0=r===2?(-edgeB(th,0)+16):yb-Math.abs(a)*(r?84:70)+jt(sd,9); if(K3.TH>0&&r===1&&Math.abs(a)<.5&&Math.abs(a)>.2) continue; const p=RT(th,y0,-3); const bot=lerp(r===2?800:p[1],BLN+16*Math.cos(a*1.2),dn)+jt(sd+.4,r?26:9), L=Math.max(150,bot-p[1]); lk(p,[Math.sin(th)*.25,1,.1],{len:L*1.06+20,off,offU:u=>u<.12?.2+u*6.6:1,amp:13+jt(sd+.6,4),wl:300+jt(sd,50),ph:i*.9+r*2.0,grav:1.0,curl:(a<0?-1:1)*(.45+.6*rnd(sd)),curlU:.16,n:30,wind:[-.05*w*Math.sin(t+i),0,0]},taper(W*(.90+.34*rnd(sd+.8)),.40,.42,.95),r===2?26:16); } }); }
  else { const beast=st==='beast'; for(let r=0;r<3;r++) for(let i=0;i<9;i++){ sd++; const a=(i-4)/4+(r%2?.13:0)+jt(sd,.05); if(Math.abs(a)>1.06) continue; const th=a*72*DG, y0=[838,868,900][r]-Math.abs(a)*150+jt(sd,10); const p=RT(th,y0,0); lk(p,[Math.sin(th)*(beast?.8:.35),1,beast?.55:.35],{len:(beast?[250,330,350]:[240,320,330])[r]*(1-.25*Math.abs(a))+jt(sd+.2,beast?90:50),off:6+r*5,amp:beast?17:12,wl:beast?230:300,ph:sd*2.3,grav:beast?.7:.8,stiff:1.8,wind:mul(o.windDir||[-1,-.2,-.2],(beast?.10:.42)*w*(.6+.4*Math.sin(t+i)))},taper(beast?34:32,.45,.35,.6),8); } }
  // moustache: leaves the mouth free
  for(const s of [-1,1]){ const M=st==='glory'?[[[3,768],[30,769],[60,779],[88,803],[106,834],[112,862]],[[10,782],[34,786],[58,797],[78,818],[90,846]]]:[[[5,772],[30,777],[56,790],[78,815],[92,856],[96,900],[90,940]],[[8,782],[32,788],[53,801],[70,824],[78,862],[70,898]],[[20,766],[46,769],[74,788],[104,826],[122,876],[128,915]]]; M.forEach((P,i)=>{ sd++; const sp=K3.TH>0?Math.min(1,K3.TH/.36):0, q=P.map(([x,y],j)=>{ const p=front(s*x*(1+.34*sp*ss(40,85,x))+jt(sd+j,2),y,[11,17,9][i]+(j>3?14*(j-3):0)); const g=ss(800,850,y)*.85; return mix(p,J(p),g); }); const L=path(q,null,26); ribbon(b,L.P,L.nr,u=>[22,13,13][i]*(u<.25?lerp(.35,1,u/.25):Math.pow(1-(u-.25)/.75,.55))+.4,()=>7,ID.beard,sd,(p,n)=>mix(mass(p),n,.5)); }); }
  // the tuft under the lower lip
  for(const [x,W,l] of [[-10,10,0],[9,11,6],[0,9,14]]){ sd++; const q=[[x*.6,850],[x,868],[x*1.6,892],[x*1.2,918+l]].map(([x,y],j)=>J(front(x,y,7+j*9))); const L=path(q,null,8); ribbon(b,L.P,L.nr,taper(W,.6,.3,.7),()=>4,ID.beard,sd,(p,n)=>mix(mass(p),n,.5)); }
  return {gl:up(b)}; }
const free=m=>{ const G=K3R.G; G.deleteVertexArray(m.gl.va); G.deleteBuffer(m.gl.b); G.deleteBuffer(m.gl.e); };
return {hair,beardL,front,cr3,free};
})();
// ---------------------------------------------------------------- flat paint that lies on the skin: where hair and beard start (unrolled round the head)
const K3P=(()=>{ const memo={}; const W=2048,H=1024,Y0=60, X=(th)=>(th/TAU+.5)*W;
const hairY=(a,st)=>{ const T=st==='glory'?[[0,336],[.5,338],[.9,346],[1.15,384],[1.25,470],[1.34,560],[1.40,655],[1.62,655],[1.72,560],[1.80,540],[1.95,640],[2.1,820],[3.2,900]]:[[0,322],[.20,312],[.42,336],[.66,330],[.68,344],[.76,404],[.84,520],[.96,610],[1.30,650],[1.40,655],[1.62,655],[1.72,560],[1.80,540],[1.95,640],[2.1,820],[3.2,900]]; let i=0; while(i<T.length-2&&a>T[i+1][0]) i++; return lerp(T[i][1],T[i+1][1],clamp((a-T[i][0])/(T[i+1][0]-T[i][0]))); };
function map(st){ if(memo[st]) return memo[st]; const C=['#f00','#0f0'].map((c,q)=>{ const m=mk(W,H,1),x=m.x; x.fillStyle=c; x.beginPath(); const N=512; if(q===0){ x.moveTo(0,0); for(let i=0;i<=N;i++){ const th=(i/N-.5)*TAU; x.lineTo(X(th),hairY(Math.abs(th),st)-Y0); } x.lineTo(W,0); } else { let on=false; for(let i=0;i<=N;i++){ const th=(i/N-.5)*TAU; if(Math.abs(th)>1.5) continue; x[on?'lineTo':'moveTo'](X(th),K3G.edgeB(th,0)*-1-Y0+4); on=true; } x.lineTo(X(1.5),H); x.lineTo(X(-1.5),H); } x.fill();
      // uneven strokes over the edge
      for(let i=0;i<(q?70:74);i++){ const s=q*300+i; if(!q&&i>30&&i%5) continue; let a=(rnd(s)*2-1)*(q?1.42:1.36); const A=Math.abs(a), y=(q?-K3G.edgeB(a,0):hairY(A,st))-Y0, l=(q?(A<.32?5:7+26*Math.pow(rnd(s+.2),2)):8+26*Math.pow(rnd(s+.2),2))*(.6+.8*rnd(s+.7)), w=(q?6:8)+10*rnd(s+.4), dx=q?Math.sign(a)*l*.75*Math.min(1,A*1.4):-Math.sign(a)*l*(A>1.0?.75:.25), dy=q?-l:l*(A>1.0?1.15:.8); const cx=X(a); x.beginPath(); x.moveTo(cx-w,y+(q?10:-10)); x.quadraticCurveTo(cx-w*.3+dx*.3,y+dy*.4,cx+dx,y+dy); x.quadraticCurveTo(cx+w*.7+dx*.4,y+dy*.3,cx+w,y+(q?10:-10)); x.fill(); }
      if(q){ x.globalCompositeOperation='destination-out'; x.beginPath(); for(let i=0;i<60;i++){ const a=i/60*TAU, px=Math.cos(a)*(61+3*Math.sin(a*5)), py=Math.sin(a)>0?814+Math.sin(a)*27:812+Math.sin(a)*24; x.lineTo(X(Math.atan2(px,326)),py-Y0); } x.fill(); }
      return m; });
  const m=mk(W,H,1),x=m.x; x.fillStyle='#000'; x.fillRect(0,0,W,H); x.globalCompositeOperation='lighter'; x.filter='blur(1.1px)'; C.forEach(c=>x.drawImage(c,0,0)); x.filter='blur(30px)'; for(const c of C){ const b=mk(W,H,1); b.x.drawImage(c,0,0); b.x.globalCompositeOperation='source-in'; b.x.fillStyle='#00f'; b.x.fillRect(0,0,W,H); x.drawImage(b,0,0); } x.filter='none';
  const G=K3R.G,t=G.createTexture(); G.bindTexture(G.TEXTURE_2D,t); G.pixelStorei(G.UNPACK_FLIP_Y_WEBGL,false); G.texImage2D(G.TEXTURE_2D,0,G.RGBA,G.RGBA,G.UNSIGNED_BYTE,m); G.texParameteri(G.TEXTURE_2D,G.TEXTURE_MIN_FILTER,G.LINEAR); G.texParameteri(G.TEXTURE_2D,G.TEXTURE_WRAP_S,G.REPEAT); G.texParameteri(G.TEXTURE_2D,G.TEXTURE_WRAP_T,G.CLAMP_TO_EDGE); return memo[st]={t,c:m}; }
return {map}; })();
// ---------------------------------------------------------------- colour: flat cel tones from the solid form
const K3C=(()=>{
// palettes: names are the slots of the shader. L = where the light comes from (screen: right, down, towards us)
const PAL={
 gold:{L:[.72,-.46,.32],t0:.30,rimL:[-.75,-.45],skin:'#cf9160',skinS:'#824a36',skinD:'#4a2726',skinR:'#a2644a',skinH:'#eebb84',hair:'#211c22',hairS:'#0f0d12',hairH:'#84583e',hairM:'#32292e',g1:'#fbe0a0',g2:'#d8a14a',g3:'#a4692b',g4:'#5f351f',g5:'#331a17',robe:'#263f78',robeS:'#131f40',robeD:'#0b1228',stone:'#2f66bd',stoneH:'#a9cdf5',ink:'#140a0c',rim:'#ffd592',blush:'#b0502f',grey:'#7d7672'},
 storm:{L:[.66,-.56,.34],t0:.20,rimL:[-.7,-.5],skin:'#c6ab97',skinS:'#7c676c',skinD:'#443c4c',skinR:'#a08282',skinH:'#e2d2c2',hair:'#1f1e25',hairS:'#0e0d13',hairH:'#626473',hairM:'#2f303a',g1:'#f1ecd4',g2:'#b8a67a',g3:'#7f6f50',g4:'#474035',g5:'#24222a',robe:'#26365a',robeS:'#141d36',robeD:'#0b1020',stone:'#35598f',stoneH:'#c4d8ee',ink:'#0f0d13',rim:'#d9e4f2',blush:'#8d6a66',grey:'#8b8a90'},
 dawn:{L:[.68,-.54,.36],t0:.16,rimL:[-.75,-.35],skin:'#dcb18c',skinS:'#9a6a60',skinD:'#5b3f4a',skinR:'#ba8a7c',skinH:'#f6d9b4',hair:'#242027',hairS:'#110f16',hairH:'#75676a',hairM:'#373038',g1:'#fff2c4',g2:'#eac070',g3:'#b8843f',g4:'#704630',g5:'#3c2528',robe:'#33507f',robeS:'#1d2b4c',robeD:'#111a30',stone:'#3b70bd',stoneH:'#c2dcf6',ink:'#160d12',rim:'#fff0cf',blush:'#c06a55',grey:'#8f878a'}};
const SL=['skin','skinS','skinD','skinR','skinH','hair','hairS','hairH','g1','g2','g3','g4','g5','robe','robeS','robeD','stone','stoneH','ink','rim','blush','grey','hairM'];
const pC=K3R.prog(K3R.QV,K3R.HEAD+`in vec2 v; out vec4 o; uniform sampler2D GA,GB,GC,GD,SMP,PM; uniform vec3 pal[23]; uniform vec3 L; uniform mat3 RR,Ri; uniform vec3 piv,box; uniform vec2 px; uniform vec2 rimL; uniform float s,t0,TH,dirt,rimW,rimA,greyK,mode,side,dusk; uniform float beast,dbg,crownS;
#define C(i) pal[i]
float h1(float n){ return fract(sin(n*127.1+311.7)*43758.5453); } float n1(float x){ float i=floor(x),f=x-i; return mix(h1(i),h1(i+1.),f*f*(3.-2.*f)); }
float h2(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); } float n2(vec2 p){ vec2 i=floor(p),f=p-i; f=f*f*(3.-2.*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y); } float fb(vec2 p){ return .5*n2(p)+.3*n2(p*2.1+7.)+.2*n2(p*4.3+3.); }
float g1s(float x,float y,float a,float b){ return exp(-x*x/(a*a)-y*y/(b*b)); } float aa(float x){ float w=clamp(fwidth(x),1e-4,.35); return clamp(x/w+.5,0.,1.); }
vec3 mx(vec3 a,vec3 b,float k){ return sqrt(mix(a*a,b*b,clamp(k,0.,1.))); }
float vis(vec3 p,float bias){ vec3 q=RR*(p-piv); vec2 u=vec2((q.x-box.x)/box.z,(q.y-box.y)/box.z)*.5+.5; vec2 m=texture(SMP,u).xy; float t=q.z/400.,d=m.x-t-bias/400.; if(d<=0.) return 1.; float va=max(m.y-m.x*m.x,4e-5); return va/(va+d*d); }
vec2 inv(vec2 yz){ if(TH<=0.) return yz; vec2 d=yz-vec2(650.,-20.); float r=length(d),f=atan(d.x,d.y); f-=TH*smoothstep(.387,.487+TH,f)*(1.-smoothstep(1.5,2.2,f)); return vec2(650.+r*sin(f),-20.+r*cos(f)); }
void main(){ vec4 a=texture(GA,v),b=texture(GB,v),c=texture(GC,v),d=texture(GD,v); float id=floor(b.w+.5); if(id<.5){ o=vec4(0.); return; }
 vec3 p=a.xyz,N=normalize(b.xyz),n=normalize(vec3(c.xy,d.w)); 
 if(mode>.5){ bool sk=id<1.5; float al=sk?1.:0.; if(mode>1.5){ al*=smoothstep(12.,20.,p.x*side); } o=vec4(vec3(0.),al); return; }
 float ndl=dot(N,L), fr=1.-clamp(N.z,0.,1.); vec3 col; float u=d.x,w=d.y,sd=d.z; vec2 yz=inv(p.yz); float th=atan(p.x,yz.y); float jf=atan(p.y-650.,p.z+20.),jg=TH>0.?smoothstep(.36,.42,jf)*(1.-smoothstep(.42+TH,.60+TH,jf)):0.; vec4 pm=texture(PM,vec2(th/6.2831853+.5,(yz.x+jg*46.*smoothstep(58.,80.,abs(p.x))-60.)/1024.)); float hr=0.;
 bool isH=(id>1.5&&id<3.5);
 if(id<1.5){ // ---- skin
   float sh=vis(p,16.); bool neck=p.y>mix(960.,800.,smoothstep(260.,20.,p.z))&&d.x<.5; float ax=abs(p.x), nk=d.y*(1.-smoothstep(56.,70.,ax)); float so=exp(-pow((ax-84.)/44.,2.)-pow((yz.x-553.)/17.,2.)); float f=min(ndl-t0-.10*nk*smoothstep(8.,24.,ax)-.42*so,(sh-.50)*.8+nk*.12); if(crownS>0.) f=min(f,(yz.x-(394.+8.*cos(th)+crownS*(.55+.45*smoothstep(-.9,.7,th*-sign(L.x)))))/90.); float lit=aa(f);
   float deepF=max(max(-ndl-.22,neck?(.62-sh)*1.2-.0:-1.),-1.); 
   vec3 A=C(0); float air=smoothstep(.15,.95,fr)*.50+smoothstep(.02,.55,pm.b)*.60; A=mx(A,mix(C(20),C(1),.35),min(air,1.)*.46); A=mx(A,C(4),smoothstep(300.,420.,p.z)*.30+smoothstep(.75,1.,ndl)*.22); vec3 S=C(1); S=mx(S,C(2),pm.b*.35+smoothstep(.35,-.5,ndl)*.35);
   // light that comes back from below on the dark side
   vec3 Rl=normalize(vec3(-L.x*.9,.55,.12)); float rl=smoothstep(.52,.93,dot(N,Rl))*(neck?0.:1.); S=mx(S,C(3),rl*.45);
   col=mix(S,A,lit); if(neck) col=mix(col,C(2),aa(.50-sh)*.9); 
   if(dirt>0.){ vec2 g=vec2(p.x+p.z*.5,yz.x); float a1=fb(vec2(g.x+g.y*.5,g.y-g.x*.5)/vec2(90.,34.)+3.),a2=fb(g/17.+9.); float zone=.55*g1s(p.x-150.,yz.x-690.,90.,60.)+.55*g1s(p.x+165.,yz.x-640.,80.,80.)+.45*g1s(p.x+70.,yz.x-400.,110.,46.)+.45*g1s(p.x-120.,yz.x-440.,80.,50.)+.35*g1s(p.x-10.,yz.x-700.,40.,50.)+.10; float q=a1*.75+a2*.35-.86+zone*.62; col=mx(col,C(2)*vec3(1.15,1.05,.85),(smoothstep(-.10,.22,q)*.34+aa(q-.12)*.10)*dirt); }
   hr=max(aa(pm.r-.5),aa(pm.g-.5)*(1.-step(1.5,abs(th)))); if(d.x>.5) hr=0.; // painted roots
   if(TH>0.&&p.z>150.&&yz.x>0.){ }
   if(hr>0.) { float bq=(pm.g>pm.r?atan(p.x,p.z-90.)*5.5:atan(p.x,p.z+70.)*7.); float nn=n1(bq*1.2)*.62+n1(bq*3.7+5.)*.38; float f0=min(ndl-.06,(sh-.34)*1.1); vec3 H=mix(C(6),mix(C(5),C(22),aa(f0-.46+(nn-.5)*.7)),aa(f0+(nn-.5)*.62)); col=mix(col,H,hr); }
   if(dusk>0.) col=mx(col,C(2),dusk*.8*smoothstep(640.,470.,p.y));
 } else if(isH){ // ---- hair: one dark mass, spiky shadow edges along the strands, broken shine
   bool base=abs(sd-.5)<.01; float az=atan(p.x,(id>2.5?p.z-90.:p.z+70.)); float sw=.16*sin(p.y/88.+az*2.)+.07*sin(p.y/37.+1.); float q=(az+sw*(id>2.5?.5:.35))*(id>2.5?5.5:7.); float nn=n1(q*1.2+(base?0.:sd*.31))*.62+n1(q*3.7+5.+(base?0.:sd*.7))*.38; float sh=vis(p,44.); float f0=min(ndl-.06,(sh-.34)*1.1); float f=f0+(nn-.5)*.62; float dk=1.-aa(f);
   vec3 tone=C(5); float gk=greyK*step(.80,h1(sd*3.7+1.))*(base?0.:1.)*aa(.30-abs(w-.2)+.5*(nn-.5))*smoothstep(.05,.3,u); tone=mix(tone,C(21)*.66,gk); vec3 S=mix(C(6),C(21)*.32,gk);
   float md=aa(f0-(id>2.5?.56:.38)+(nn-.5)*.70); tone=mix(tone,mix(C(22),C(21)*.8,gk),md);
   // shine: two or three broken patches with long teeth across the whole mass, never on single locks
   float piece=smoothstep(.40,.62,n1(az*2.3+3.7+(id>2.5?4.:0.))); float al=id>2.5?abs(p.y-905.+40.*cos(az*2.)+46.*(n1(az*7.)-.5))/190.:abs(N.y+.36+.08*sin(az*5.)); float shn=aa((id>2.5?.40*pow(n1(q*5.3+2.),2.2):.15*(.10+1.5*nn*nn))*piece-al)*aa(ndl-.40)*(base?(id>2.5?0.:.7):1.);
   S=mix(S,mix(C(5),C(22),.35),aa(nn-.60+.10*sin(p.y/60.+sd))*.75); col=mix(tone,S,dk); col=mix(col,C(7),shn*(1.-dk)*(id>2.5?.5:.85));
   { float lit=1.-dk; for(int i=0;i<2;i++){ float fq=i==0?(id>2.5?2.6:3.0):(id>2.5?6.1:7.3); float qq=q*fq+.30*n1(p.y/52.+float(i)*9.+sd*3.)+sd*5.; float cell=floor(qq),rr=h1(cell*1.37+float(i)*17.+sd); float ds=abs(fract(qq)-.5-(rr-.5)*.5)/(fwidth(qq)+1e-4); float run=smoothstep(.52,.66,n1(p.y/(i==0?95.:60.)+cell*5.3+sd*2.)); float wd=s*(i==0?1.5:.8)*(.35+.65*run); float l3=clamp(wd-ds+.5,0.,1.)*run*step(.30,rr)*step(fwidth(qq),.30); vec3 hi=mix(C(22),C(7),i==0?.85:.45); col=mix(col,mix(mix(C(6),C(22),.55),hi,lit),l3*(base?.85:.55)*(id>2.5?.62:1.)*mix(.55,1.,lit)); } }
   if(id<2.5){ float has=step(.45,h1(sd*1.9+4.))*(base?0.:1.)*(beast>.5?1.:aa(f0-.02)); float sf=aa(.040-abs(w))*smoothstep(.20,.4,u)*smoothstep(.98,.7,u)*smoothstep(.30,.36,n1(u*7.+sd)); col=mix(col,C(7),sf*.75*has); float br=aa(.09-abs(fract(u*34.+abs(w)*1.5+h1(sd)*3.+.5*n1(u*20.+sd))-.5))*step(.30,abs(w)-.3*n1(u*40.))*smoothstep(.50,.56,n1(u*8.+sd*3.));  }
   // ink on both edges of the lock, thicker towards the root side, gone at some places
   if(dbg>.5&&!base){ col=.5+.5*cos(vec3(sd*2.1,sd*3.3+1.,sd*4.7+2.)); }
   float e=1.-abs(w),pw=fwidth(w)+1e-4; float lw=s*(1.0+1.9*n1(u*4.+sd*3.)); float ln=max(clamp(lw-e/pw*.6+.5,0.,1.)*0.,clamp(lw-n.z/(fwidth(n.z)+1e-4)+.5,0.,1.)); ln*=smoothstep(.10,.34,u+.25*n1(sd*5.))*(.45+.55*smoothstep(.30,.42,n1(u*5.+sd*2.7))); if(!base) col=mix(col,C(18)*.45,ln);
   // two or three thin inner lines near the tip
   float c1=(h1(sd*2.3)-.5)*1.1; float l2=clamp(s*.8-abs(w-c1-(u-.6)*.5*(h1(sd)-.5))/pw+.5,0.,1.)*smoothstep(.35,.55,u)*smoothstep(1.,.85,u)*step(pw,.045/max(s,.5)*1.5); if(!base) col=mix(col,C(18)*.45,l2*.85);
   col=mx(col,C(7),pow(fr,3.)*.12);
 } else if(id<4.5||id>7.5){ // ---- gold
   float sh=vis(p,14.); float f=dot(n,L); vec3 rb=normalize(vec3(-L.x,.5,.2)); if(sd>.5&&sd<1.5){ // stepped points: one tone each, a slanting streak on those in the light
     col=mix(C(11),C(10),aa(f-.04)); col=mix(col,C(9),aa(f-.42)); float st=p.x*C(0).x*0.+dot(p,vec3(.62,-.55,-.35)); float k1=aa(.17-abs(fract(st/150.)-.5)),k2=aa(.035-abs(fract(st/150.+.32)-.5)); col=mix(col,f>.42?C(8):C(9),max(k1,k2)*step(.12,f)); col=mix(col,mx(col,C(11),.6),smoothstep(170.,275.,p.y)*.35); }
   else { vec3 r=reflect(vec3(0.,0.,-1.),n); float k=dot(r,normalize(L+vec3(0.,0.,.25))); float zz=(.10*sin(atan(p.x,p.z)*17.)+.07*sin(atan(p.x,p.z)*41.+1.))*(sd<.5?step(.25,u)*step(u,.76):0.); col=mix(C(11),C(10),aa(f-.10+zz)); col=mix(col,C(9),aa(f-.50+zz)); col=mix(col,C(8),aa(k-.93)); col=mix(col,C(12),aa(-f-.20)); }
   float cs=aa(.46-sh); col=mix(col,mix(C(11),C(12),aa(-f+.15)),cs*.85); if(sd>1.5&&sd<2.5) col=mix(col,C(12),.65); col=mx(col,C(9),smoothstep(.6,.95,dot(n,rb))*.25);
 } else if(id<5.5){ float f=dot(n,L); col=mix(C(16)*.45,C(16),aa(f-.15)); col=mix(col,mx(C(16),C(17),.35),aa(dot(n,normalize(vec3(-L.x,.6,.5)))-.62)); col=mix(col,C(17),aa(dot(n,normalize(L+vec3(0.,0.,.6)))-.955)); }
 else { // ---- robe with the broad collar
   float r=length(vec2(p.x,(p.z+112.)*1.12)); float az=atan(p.x,p.z+112.); float sh=vis(p,24.); float ed=r+18.*cos(az)-0.; 
   if(beast>.5||greyK>.5){ float g=fb(vec2(az*9.,r/210.))-.5; float f=dot(n,L)+g*1.7; float nk=234.+(beast>.5?46.*(n1(az*9.)-.5)+20.*n1(az*31.):4.*n1(az*6.)); if(r<nk){ col=mix(C(1),C(0),aa(min(dot(N,L)-.16,(sh-.45)*1.2))); col=mix(col,C(2),aa(.46-sh)*.8); if(beast>.5) col=mx(col,C(2),.30*smoothstep(.45,.6,fb(p.xy/46.))); } else { vec3 a=beast>.5?mix(C(13),C(2),.55):vec3(.70,.62,.52), b=beast>.5?mix(C(14),C(2),.40):vec3(.42,.35,.33); col=mix(b,a,aa(min(f-.20,(sh-.45)*1.2))); col=mix(col,b*.62,aa(-f-.05)); } float lw=fwidth(r)+1e-4; col=mix(col,C(18),clamp(s*2.-abs(r-nk)/lw+.5,0.,1.)*.9); }
   else if(ed<318.){ float f=dot(n,L)+.10*sin(az*9.+1.); col=mix(C(11),C(10),aa(f-.02)); col=mix(col,C(9),aa(f-.40)); col=mix(col,C(8),aa(f-.80)); float ring=ed; float ln=0.; float wv=fwidth(ring); for(int i=0;i<4;i++){ float y0=318.-float(i)*42.-(i>0?6.:0.); ln=max(ln,clamp(s*1.6-abs(ring-y0)/wv+.5,0.,1.)); ln=max(ln,clamp(s*1.-abs(ring-y0+8.)/wv+.5,0.,1.)); } 
     float bnd=floor((318.-ring)/42.); float cell=az*(ring/ (bnd<1.?26.:34.)); float cf=abs(fract(cell)-.5); if(bnd<1.){ float dr=length(vec2((fract(cell)-.5)*26.,(ring-292.)*.9)); col=mix(col,C(16)*mix(.55,1.,aa(f-.2)),aa(9.-dr)); ln=max(ln,clamp(s*1.1-abs(dr-9.)/max(wv,.001)+.5,0.,1.)); } else if(bnd<2.) { float tri=cf*2.*30.-(306.-ring-34.); ln=max(ln,clamp(s*1.-abs(tri)/ (fwidth(tri)+1e-4)+.5,0.,1.)); }
     col=mix(col,C(12),aa(.46-sh)*.80); col=mix(col,C(18),ln*.85); }
   else { float g=fb(vec2(az*7.,r/260.))-.5, g2=fb(vec2(az*15.+4.,r/340.))-.5; float f=dot(n,L)+g*1.5+g2*.5; col=mix(C(14),C(13),aa(min(f-.22,(sh-.45)*1.2))); col=mix(col,C(15),aa(-f-.05)); float fl=abs(f-.22); col=mix(col,C(13)*1.25,aa(f-.95)*.6); col=mix(col,C(9),0.); }
 }
 // ---- thin bright edge where the light from behind catches the outline
 if(rimW>0.){ float cov=0.; vec2 dir=normalize(rimL); float wn=rimW*(.35+1.1*n2(p.yz/70.+p.x/90.))*(isH||hr>.5?.55:1.); vec2 st=vec2(dir.x,-dir.y)*px; float hit=99.; for(int i=1;i<=9;i++){ float k=float(i)/9.*wn; vec2 q=v+st*k; float z=texture(GA,q).w; float i2=texture(GB,q).w; if((!isH&&a.w-z>55.)||i2<.5){ hit=k; break; } } float g=dot(normalize(n.xy+1e-4),dir); float al=(hit<98.?clamp((wn-hit)/1.6+.3,0.,1.):0.)*smoothstep(.10,.45,g); col=mx(col,C(19),al*rimA*(isH||hr>.5?.55:1.)); }
 o=vec4(col,1.); }`,['P']);
return {PAL,SL,pC};
})();
// ---------------------------------------------------------------- the drawing: camera, colours, then pen lines, eyes, brows and mouth on top
const K3D=(()=>{
const {ss,V3}=K3, {add,sub,mul,nrm,cross,mix,dot}=V3, {ID,outJaw,mass}=K3G, {front}=K3H, D2=Math.PI/180;
const st={};
// smooth 3D curve
const cv3=(p,n=8)=>K3H.cr3(p,Math.max(2,(p.length-1)*n));
// pen stroke with its own width at every point: pts [[x,y,w]]
function stroke(X,p,c){ if(p.length<2) return; const L=[],R=[],n=p.length-1; for(let i=0;i<=n;i++){ const a=p[Math.max(0,i-1)],b=p[Math.min(n,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,h=p[i][2]/2; L.push([p[i][0]-(b[1]-a[1])/l*h,p[i][1]+(b[0]-a[0])/l*h]); R.push([p[i][0]+(b[1]-a[1])/l*h,p[i][1]-(b[0]-a[0])/l*h]); } X.beginPath(); L.forEach((q,i)=>i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1])); R.reverse().forEach(q=>X.lineTo(q[0],q[1])); X.closePath(); X.fillStyle=c; X.fill(); }
const poly=(X,q,c)=>{ X.beginPath(); q.forEach((v,i)=>i?X.lineTo(v[0],v[1]):X.moveTo(v[0],v[1])); X.closePath(); X.fillStyle=c; X.fill(); };
// outline of a solid: the places where the surface turns away from us, chained into long lines
function silhouettes(S,C){ const {m,lines}=S,{te,ev,n}=lines,V=m.pos.length/3,g=new Float32Array(V),R=C.R,P=K3R.PIV, e=[0,1,2].map(j=>R[2][j]*C.D+P[j]); for(let i=0;i<V;i++){ const k=i*3; g[i]=m.nr[k]*(e[0]-m.pos[k])+m.nr[k+1]*(e[1]-m.pos[k+1])+m.nr[k+2]*(e[2]-m.pos[k+2]); }
  const nx=new Int32Array(n*2).fill(-1), used=new Uint8Array(n), on=[]; const T=te.length/3; for(let t=0;t<T;t++){ let a=-1,b=-1; for(let k=0;k<3;k++){ const q=te[t*3+k]; if((g[ev[q*2]]<0)!==(g[ev[q*2+1]]<0)){ if(a<0) a=q; else b=q; } } if(b<0) continue; for(const [x,y] of [[a,b],[b,a]]){ if(nx[x*2]<0) { nx[x*2]=y; } else nx[x*2+1]=y; } on.push(a,b); }
  const pt=q=>{ const a=ev[q*2],b=ev[q*2+1],t=g[a]/(g[a]-g[b]); return [0,1,2].map(j=>m.pos[a*3+j]+(m.pos[b*3+j]-m.pos[a*3+j])*t); }; const out=[]; const run=q=>{ const c=[]; let p=-1; while(q>=0&&!used[q]){ used[q]=1; c.push(pt(q)); const a=nx[q*2],b=nx[q*2+1]; const w=a!==p&&a>=0&&!used[a]?a:b!==p&&b>=0&&!used[b]?b:-1; p=q; q=w; } return c; };
  for(const q of on) if(!used[q]&&nx[q*2+1]<0){ const c=run(q); if(c.length>6) out.push(c); } for(const q of on) if(!used[q]){ const c=run(q); if(c.length>6) out.push(c); } return out; }
// eyes: control points round the middle of the eye, a = away from the nose, b = down
const LID={ soft:{u:[[-54,14],[-42,-1],[-22,-13],[6,-17],[36,-12],[56,4]],l:[[-54,14],[-34,20],[-4,23],[28,19],[56,4]],ir:26,crease:1},
 calm:{u:[[-54,15],[-42,2],[-22,-9],[6,-13],[36,-11],[56,1]],l:[[-54,15],[-34,18],[-4,20],[28,17],[56,1]],ir:26,crease:1},
 angry:{u:[[-55,15],[-40,2],[-18,-8],[10,-14],[36,-13],[56,0]],l:[[-55,15],[-34,18],[-4,20],[28,16],[56,0]],ir:23,crease:.6},
 wild:{u:[[-55,10],[-42,-14],[-18,-32],[10,-35],[38,-24],[55,0]],l:[[-55,10],[-34,24],[-4,31],[28,26],[55,0]],ir:19,crease:1},
 rage:{u:[[-55,9],[-41,-10],[-17,-20],[10,-24],[37,-19],[57,-3]],l:[[-55,9],[-34,24],[-4,30],[28,24],[57,-3]],ir:19.5,crease:.7},
 tears:{u:[[-55,11],[-42,-8],[-20,-21],[8,-25],[34,-18],[55,3]],l:[[-55,11],[-34,18],[-4,22],[28,19],[55,3]],ir:25,crease:1},
 closed:{u:[[-55,10],[-42,13.8],[-22,17.4],[6,18.8],[36,15.2],[55,5]],l:[[-55,10],[-36,16],[-6,20],[26,18],[55,5]],ir:0,crease:.8}};
const mxL=(A,B,k)=>A.map((p,i)=>[lerp(p[0],B[i][0],k),lerp(p[1],B[i][1],k)]);
const lidMix=(A,B,k)=>k<=0?A:k>=1?{...B,ir:A.ir||B.ir}:{u:mxL(A.u,B.u,k),l:mxL(A.l,B.l,B===LID.closed?k*.85:k),ir:B===LID.closed?A.ir:lerp(A.ir||B.ir,B.ir||A.ir,k),crease:lerp(A.crease,B.crease,k)};
const eyeP=(s,a,b,up=0)=>{ const R=K3.EYE[3]+up, w=.20, z=Math.sqrt(Math.max(0,R*R-a*a-b*b)); return [s*(K3.EYE[0]+a*Math.cos(w)+z*Math.sin(w)),K3.EYE[1]+b,K3.EYE[2]+z*Math.cos(w)-a*Math.sin(w)]; };
function eye(X,C,s,o,pal,seed){ const lk=e=>LID[e==='angry'&&o.mouth==='shout'?'rage':o.stage==='humble'&&e==='calm'?'soft':e]||LID.calm, bk=o.eye==='closed'?1:clamp(o.blink||0), L=lidMix(o.eye2?lidMix(lk(o.eye),lk(o.eye2),clamp(o.eyeK||0)):lk(o.eye),LID.closed,o.eye==='closed'?0:bk), wK=(o.eye==='wild'?1-(o.eye2&&o.eye2!=='wild'?clamp(o.eyeK||0):0):0)+(o.eye2==='wild'&&o.eye!=='wild'?clamp(o.eyeK||0):0), W=C.s, pr=p=>C.pr(p), up=crv(L.u,8), lo=crv(L.l,8), E=(q,h=0)=>q.map(([a,b])=>pr(eyeP(s,a,b,h))), am=o.amber??(o.stage==='beast'?1:0), amber=am>.5, I=['#64786c','#232d2b','#9db3a0','#151c1d'].map((a,i)=>css(mix2(a,['#d8a63a','#7a4a16','#f3d27a','#2a160c'][i],am),1)), ink=pal.ink, white=o.light==='storm'?'#cfccc6':o.light==='dawn'?'#eadfd0':'#d9c3a6', whiteS=o.light==='storm'?'#85828a':o.light==='dawn'?'#a08a86':'#8a6250';
  const op=E(up).concat(E(lo).reverse());
  if(bk<.93){ poly(X,op,white); X.save(); X.beginPath(); op.forEach((v,i)=>i?X.lineTo(v[0],v[1]):X.moveTo(v[0],v[1])); X.closePath(); X.clip();
    const [gx,gy]=[(o.jx||0)*s,(o.jy||0)]; const c0=[gx*20-2,gy*12-1+-2*wK], R0=K3.EYE[3], ax=nrm([c0[0],c0[1],Math.sqrt(R0*R0-c0[0]**2-c0[1]**2)]), e1=nrm(cross([0,1,0],ax)), e2=cross(ax,e1), disc=(r,dx=0,dy=0,sx=1,sy=1,n=36)=>{ const Q=[]; for(let i=0;i<n;i++){ const t=i/n*TAU,p=add(mul(ax,Math.sqrt(R0*R0-r*r)),add(mul(e1,Math.cos(t)*r*sx+dx),mul(e2,Math.sin(t)*r*sy+dy))); const q=mul(nrm(p),R0); Q.push(pr(eyeP(s,q[0],q[1]))); } return Q; };
    const r=L.ir; poly(X,disc(r+1.6),ink); poly(X,disc(r-1.4),I[1]); // iris: dark top, light bowl below
    X.save(); const q=disc(r-1.4); X.beginPath(); q.forEach((v,i)=>i?X.lineTo(v[0],v[1]):X.moveTo(v[0],v[1])); X.clip(); poly(X,disc(r*.92,0,r*.42,1.02,.82),I[0]); poly(X,disc(r*.50,0,r*.72,1.1,.52),I[2]); X.restore(); poly(X,disc(r*(amber?.30:lerp(.42,.30,wK))*(o.pup||1)),'#0d0a0c');
    // o.refl: a picture that is mirrored in the wet ball of the eye
    if(o.refl){ const Q=disc(r-1.4), xs=Q.map(v=>v[0]), ys=Q.map(v=>v[1]), x0=Math.min(...xs), x1=Math.max(...xs), y0=Math.min(...ys), y1=Math.max(...ys); X.save(); X.beginPath(); Q.forEach((v,i)=>i?X.lineTo(v[0],v[1]):X.moveTo(v[0],v[1])); X.clip(); X.globalAlpha=o.reflA??.9; X.drawImage(o.refl,x0,y0,x1-x0,y1-y0); X.restore(); }
    // shadow of the lid on the ball
    const h=lerp(11,7,wK); poly(X,E(up.map(([a,b])=>[a,b-14])).concat(E(up.map(([a,b])=>[a+2,b+h*(a>40?.4:1)])).reverse()),'rgba(38,18,22,.50)'); poly(X,E([[-60,-8],[-44,-10],[-41,4],[-48,18],[-60,20]]),whiteS+'99');
    if(!(o.stage==='beast'&&o.eye==='calm')||1){ const w=o.stage==='beast'?.7:1; poly(X,disc(r*.24*w,-r*.36*s*1,-r*.36,1,1.15,16),'#fffaf0'); poly(X,disc(r*.11*w,r*.40*s,r*.44,1,1,12),'rgba(255,248,236,.85)'); }
    if(o.eye==='tears'||o.eye2==='tears'){ poly(X,E(lo.map(([a,b])=>[a,b-5-2*Math.sin(a*.2)])).concat(E(lo.map(([a,b])=>[a,b+2])).reverse()),'rgba(255,250,240,.75)'); }
    X.restore(); }
  // upper lid: heavy black shape, thicker outside
  const cl=bk>=.93; const T=u=>lerp(lerp(6,14,ss(.05,.62,u))*(1-.70*ss(.80,1,u)),lerp(2.5,5.5,ss(0,.5,u))*(1-.6*ss(.8,1,u)),bk); const N=up.length-1; const top=up.map(([a,b],i)=>[a+(i/N>.9?(i/N-.9)*26:0),b-T(i/N)+(i/N>.9?(i/N-.9)*-6:0)]), bot=up.map(([a,b],i)=>[a,b+(cl?1.5:1.2)]); const lash=()=>poly(X,E(bot,1).concat(E(top,2).reverse()),ink); lash();
  if(!cl){ poly(X,E([[40,-9],[55,4],[62,3],[55,-7]],2),ink); } else { for(const [a,l] of [[26,9],[40,10],[52,9]]) stroke(X,[[a,18],[a+4,22],[a+9,18+l]].map(([x,y],i)=>{ const q=pr(eyeP(s,x,y-3,1)); return [q[0],q[1],[3,2,.5][i]*W]; }),ink); }
  // crease above, thin line below
  if(L.crease){ if(!cl){ const c0=crv([L.u[0],...L.u.slice(1,-1).map(([a,b],i)=>[a,b-[13,17,18,15][i]]),[L.u[5][0]+13,L.u[5][1]-1]],8); poly(X,E(c0,2).concat(E(up,2).reverse()),css(mix2(pal.skinS,pal.skinD,.25),.62)); lash(); poly(X,E([[40,-9],[55,4],[62,3],[55,-7]],2),ink); } const cr=crv(L.u.slice(1).map(([a,b],i)=>[a+(i===4?6:0),b-lerp(15,22,bk)-(i===0?-2:3)]),8), n=cr.length-1; stroke(X,cr.map(([a,b],i)=>{ const q=pr(eyeP(s,a,b,2)); return [q[0],q[1],Math.sin(Math.PI*clamp(i/n*.9+.08))*2.6*L.crease*W*q[3]/C.s]; }),ink); }
  const n=lo.length-1; if(!cl) stroke(X,lo.map(([a,b],i)=>{ const u=i/n,q=pr(eyeP(s,a,b+1.4,1)); return [q[0],q[1],W*(u<.30?lerp(1.6,.4,u/.3):u<.45?.5:lerp(.6,4.2,(u-.45)/.55))]; }),ink);
  // one soft fold under the eye
  if(o.stage==='glory'&&o.eye!=='wild') return; const fo=crv([[-40,30],[-18,37],[8,38],[26,34]],6), m=fo.length-1; stroke(X,fo.map(([a,b],i)=>{ const q=pr(eyeP(s,a,Math.min(b,60),0)); return [q[0],q[1],Math.sin(Math.PI*i/m)*1.7*W]; }),css(mix2(pal.skinD,pal.ink,.3),.75)); }
const mix2=(a,b,k)=>mixC(a,b,k), mixC=(a,b,k)=>{ a=rgb(a); b=rgb(b); return [0,1,2].map(i=>Math.sqrt(lerp(a[i]*a[i],b[i]*b[i],k))); };
const crv=(p,n)=>{ const o=[],m=p.length; for(let i=0;i<m-1;i++) for(let k=0;k<n+(i===m-2?1:0);k++){ const t=k/n,g=j=>p[Math.max(0,Math.min(m-1,j))],a=g(i-1),b=g(i),c=g(i+1),d=g(i+2); o.push([0,1].map(j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t*t*t))); } return o; };
function figure(o){ if(o.only==='crown'&&K3R.PIV[1]===560){ const k=K3R.PIV.slice(); K3R.PIV.splice(0,3,0,330,-48); try{ return figure(o); } finally{ K3R.PIV.splice(0,3,...k); } } const LONE=o.only==='crown'; o={stage:'glory',light:'gold',eye:'calm',mouth:'shut',op:0,t:0,wind:.3,body:1,yaw:35,pitch:0,roll:0,x:540,y:700,s:1,D:2000,...o}; const T0=performance.now();
  const pal=K3C.PAL[o.light], C=K3R.camera(o), G=K3R.G, th=o.mouth==='shout'?.40*Math.min(1.25,o.op||.02):0, thin=o.stage==='beast'?1:o.stage==='humble'?.5:0, bl=o.bl??(o.stage==='glory'?1120:1130); if(th>0||o.mouth!=='shout') K3.set(th,thin);
  const HS=o.nocrown&&o.stage==='glory'?'humble':o.stage; const sk=K3B.skin(th,thin); K3G.setBL(bl); const bd=K3B.beard(bl,th,thin), mn=K3B.mane(HS); K3.set(th,thin); K3G.setHX(o.hx); const hr=K3H.hair({...o,stage:HS}); K3G.setHX(o.hx&&{x:o.hx.x*.45,y:o.hx.y*.45,z:o.hx.z*.45,w:o.hx.w*.45}); const be=K3H.beardL({...o,bl}); K3G.setHX(null); const M=[sk.gl,bd.gl,mn.gl,hr.gl,be.gl]; let cr=null; if(o.body) M.push(K3B.robe().gl); if(o.stage==='glory'||o.lift!=null){ if(!o.nocrown){ cr=K3B.crown(o.lift||0); M.push(cr.gl); } M.push(K3B.ring().gl); } if(LONE) M.splice(0,M.length,cr.gl); const T1=performance.now();
  // the part of the plate that is needed
  let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9; const bb=LONE?[[-340,120,-470],[340,430,380]]:o.lift?[[-460,60-o.lift,-560],[460,1500,420]]:o.body?[[-700,60,-480],[700,1690,460]]:[[-420,40,-520],[420,1700,470]]; for(let i=0;i<8;i++){ const q=C.pr([bb[i&1][0],bb[i>>1&1][1],bb[i>>2][2]]); x0=Math.min(x0,q[0]); x1=Math.max(x1,q[0]); y0=Math.min(y0,q[1]); y1=Math.max(y1,q[1]); } x0=Math.max(-OX,Math.floor(x0-20)); y0=Math.max(-OY,Math.floor(y0-40*o.s)); x1=Math.min(V+OX,x1+20); y1=Math.min(U+OY,y1+20); const w=Math.ceil((x1-x0)*PS), h=Math.ceil((y1-y0)*PS), fr=[x0,y0,w/PS,h/PS];
  const fs=o.yaw<0?-1:1, L=nrm(o.L||[pal.L[0]*fs,pal.L[1],pal.L[2]]), sh=K3R.drawShadow(C,L,M,[0,150,820]), gb=K3R.drawGeo(C,M,fr,w,h), P=K3C.pC; const depth=new Float32Array(w*h*4); G.bindFramebuffer(G.FRAMEBUFFER,gb.f); G.readBuffer(G.COLOR_ATTACHMENT0); G.readPixels(0,0,w,h,G.RGBA,G.FLOAT,depth);
  const cu=P.u, pass=(mode,side=0)=>{ G.bindFramebuffer(G.FRAMEBUFFER,null); G.viewport(0,0,w,h); G.disable(G.DEPTH_TEST); G.useProgram(P.p); gb.t.forEach((t,j)=>{ G.activeTexture(G.TEXTURE0+j); G.bindTexture(G.TEXTURE_2D,t); G.uniform1i(cu['G'+'ABCD'[j]],j); }); G.activeTexture(G.TEXTURE4); G.bindTexture(G.TEXTURE_2D,K3R.sm.t); G.uniform1i(cu.SMP,4); G.activeTexture(G.TEXTURE5); G.bindTexture(G.TEXTURE_2D,K3P.map(o.stage).t); G.uniform1i(cu.PM,5); G.activeTexture(G.TEXTURE0);
    G.uniform3fv(cu.pal,new Float32Array(K3C.SL.flatMap(k=>rgb(pal[k]).map(v=>v/255)))); G.uniform3f(cu.L,...L); G.uniformMatrix3fv(cu.RR,false,K3R.col(sh.RR)); G.uniform3f(cu.piv,...K3R.PIV); G.uniform3f(cu.box,...sh.box); G.uniform2f(cu.px,1/w,1/h); G.uniform2f(cu.rimL,...(o.rimL||[pal.rimL[0]*fs,pal.rimL[1]])); G.uniform1f(cu.s,Math.max(.6,o.s*PS)); G.uniform1f(cu.t0,o.t0??pal.t0); G.uniform1f(cu.TH,th); G.uniform1f(cu.dirt,0); G.uniform1f(cu.rimW,(o.rimW??5)*PS*Math.sqrt(o.s)); G.uniform1f(cu.rimA,o.rimA??.9); G.uniform1f(cu.greyK,o.stage==='humble'?1:0); G.uniform1f(cu.beast,o.stage==='beast'||o.noshine?1:0); G.uniform1f(cu.dusk,o.dusk||0); G.uniform1f(cu.dbg,o.dbg||0); G.uniform1f(cu.crownS,cr?(o.crownS??46):0); G.uniform1f(cu.mode,mode); G.uniform1f(cu.side,side); G.bindVertexArray(K3R.vaQ); G.drawArrays(G.TRIANGLES,0,3); G.bindVertexArray(null); };
  const pl=plate(), X=pl.x, put=(Y,c)=>Y.drawImage(c,0,0,w,h,x0,y0,w/PS,h/PS); pass(0); put(X,K3R.cv); const T2=performance.now();
  const lay=()=>{ const c=mk(w/PS,h/PS,PS); c.x.translate(-x0,-y0); return c; }, mask=(c,mode,side)=>{ pass(mode,side); c.x.globalCompositeOperation='destination-in'; put(c.x,K3R.cv); c.x.globalCompositeOperation='source-over'; put(X,c); };
  // is a point of the form in sight?
  const see=(p,e=9,r=0)=>{ const q=C.pr(p),ix=Math.round((q[0]-x0)*PS),iy=h-1-Math.round((q[1]-y0)*PS); let ok=0; for(let a=-r;a<=r;a+=Math.max(1,r)) for(let b=-r;b<=r;b+=Math.max(1,r)){ const x=ix+a,y=iy+b; if(x<0||y<0||x>=w||y>=h) continue; if(depth[(y*w+x)*4+3]<=q[2]+e) ok=1; } return ok; };
  // draw a curve that lies on the form: w = widest place, tapers a and b at the ends, hidden parts are left out
  const ln=(Y,p,wd,a=.2,b=.2,c=pal.ink,e=9,vr=.35)=>{ const q=p.length<14?cv3(p,8):p, vi=q.map(v=>see(v,e,2)); let i=0; while(i<q.length){ if(!vi[i]){ i++; continue; } let j=i; while(j+1<q.length&&vi[j+1]) j++; const n=j-i; if(n>=3){ const S=[]; for(let k=0;k<=n;k++){ const u=k/n,z=C.pr(q[i+k]); const tp=Math.min(1,lerp(a,1,Math.min(1,u*4)),lerp(b,1,Math.min(1,(1-u)*4))); S.push([z[0],z[1],wd*z[3]*tp*(1+vr*n1(k*.09+q[i][0]*.1,3))]); } stroke(Y,S,c); } i=j+1; } };
  const S=(x,y,off=0)=>front(x,y,off), Jw=(x,y,off=0)=>outJaw(front(x,y,off));
  // ---- eyes, masked per side so that the nose covers the far one
  const beast=o.stage==='beast', EK=o.eye2?clamp(o.eyeK||0):0, eV=f=>lerp(f(o.eye),f(o.eye2||o.eye),EK);
  for(const s of LONE?[]:[-1,1]){ const e=eyeP(s,0,0), nz=C.dir([Math.sin(.2)*s,0,Math.cos(.2)])[2]; if(nz<-.35) continue; const c=lay(), Y=c.x; const sock=eV(e=>e==='wild'?.62:e==='angry'?(o.stage==='glory'?.30:.50):o.stage==='beast'?.42:0); if(sock){ const q=C.pr(eyeP(s,-6,6)), R=C.s*118; Y.save(); Y.translate(q[0],q[1]); Y.scale(Math.max(.35,Math.abs(nz)),.74); const g=Y.createRadialGradient(0,0,0,0,0,R); g.addColorStop(0,css(rgb(pal.skinD),sock)); g.addColorStop(.52,css(rgb(pal.skinD),sock*.72)); g.addColorStop(1,css(rgb(pal.skinD),0)); Y.fillStyle=g; Y.fillRect(-R,-R,2*R,2*R); Y.restore(); }
    eye(Y,C,s,o,pal); 
    // brow: heavy and straight, with a few rough corners
    const an=eV(e=>e==='angry'?1:e==='wild'?.25:0)+(o.frown||0), sad=eV(e=>e==='tears'||(o.stage==='humble'&&e==='closed')?1:o.stage==='humble'?1.15:0)+(o.sad||0), wl=eV(e=>e==='wild'?1:0), bd0=o.browDy||0, by=(x,y)=>{ const u=(x-30)/175; return y+an*lerp(20,-8,u)+sad*lerp(-13,9,u)+-9*wl+bd0; };
    const top=[[27,560],[37,545],[54,532],[98,517],[142,507],[176,508],[204,527]], bot=[[204,528],[176,525],[143,529],[104,540],[76,551],[58,560],[49,556],[42,565],[34,562],[30,566]]; const br=crv(top,2).concat(crv(bot,2)); const B=br.map(([x,y])=>C.pr(S(s*x,by(x,y),1)));
    poly(Y,B,css(mix2(pal.hair,pal.hairS,.6))); for(const [x,y,dx,dy] of [[196,514,18,10]]) stroke(Y,[[x,y+6],[x+dx*.5,y+dy*.5],[x+dx,y+dy]].map(([a,b],i)=>{ const q=C.pr(S(s*a,by(a,b),1)); return [q[0],q[1],[6,4,.6][i]*C.s]; }),pal.hairS);
    if(s===1){ // the old scar: cuts the brow, crosses the lid, ends on the cheek
      const sc=[[128,470],[134,496],[139,520],[142,548]], sd=[[146,604],[150,628],[153,652]]; for(const [P,w0] of [[sc,8],[sd,6]]){ const q=cv3(P.map(([x,y])=>S(x,by(x,y)*(y<540?1:0)+(y<540?0:y),2)),6), n=q.length-1; stroke(Y,q.map((p,i)=>{ const z=C.pr(p); return [z[0],z[1],w0*z[3]*Math.sin(Math.PI*clamp(.12+.8*i/n))]; }),pal.skinS); stroke(Y,q.map((p,i)=>{ const z=C.pr(add(p,[2.5,0,0])); return [z[0],z[1],w0*.42*z[3]*Math.sin(Math.PI*clamp(.12+.8*i/n))]; }),css(mix2(pal.skinS,pal.skinH,beast?.30:.75))); } }
    mask(c,2,s); }
  // ---- lines and small shadow shapes on the skin
  const c=lay(), Y=c.x, SD=pal.skinD, W=1;
  // pen hatching that lies on the form: from (x0,y0) to (x1,y1), n strokes along (dx,dy)
  const hat=(x0,y0,x1,y1,n,dx,dy,w,col,sd=1)=>{ for(let i=0;i<n;i++){ const k=n>1?i/(n-1):0, R=j=>rnd(sd*13.7+i*3.1+j), l=(.30+1.0*R(1)*R(1)+.25*R(5))*Math.sin(Math.PI*clamp(.14+.72*k)), sp=Math.hypot(x1-x0,y1-y0)/Math.max(1,n-1), x=lerp(x0,x1,k)+(R(2)-.5)*sp*.9, y=lerp(y0,y1,k)+(R(3)-.5)*12; if(R(6)<.10) continue;  ln(Y,[0,.33,.66,1].map(u=>S(x+dx*l*u,y+dy*l*u,1.2)),w*(.7+.5*R(4)),.25,.04,col,9,.1); } };
  if(!LONE){ const EY=EK>.5?o.eye2:o.eye, wild=EY==='wild'||(EY==='angry'&&o.mouth==='shout'), hc=css(mix2(SD,pal.ink,.45),.78), hl=css(mix2(pal.skinS,SD,.6),.80);
    if(wild&&o.stage==='glory') hat(-120,o.stage==='glory'&&!o.nocrown?430:372,122,o.stage==='glory'&&!o.nocrown?430:372,34,3,112,1.9,hc,3);
    for(const s of [-1,1]){ if(wild){ hat(s*52,566,s*150,552,11,s*2,24,1.8,hc,5+s); hat(s*58,646,s*166,640,13,-s*9,34,2.0,hc,8+s); hat(s*182,560,s*206,650,8,s*-26,10,1.8,hc,11+s); }
      else if(EY==='angry'||o.stage==='beast'&&EY!=='closed'){ hat(s*66,640,s*158,634,10,-s*9,26,1.8,o.stage==='glory'?hl:hc,8+s); }
      else if(EY==='tears'||o.stage==='humble') hat(s*92,668,s*176,660,10,-s*10,24,2.2,css(mix2(pal.skinS,pal.blush,.6),.70),20+s); }
  }
  if(!LONE){ const an=(EK>.5?o.eye2:o.eye)==='angry'||o.mouth==='shout'; 
    // nose: wing, nostril, tip
    for(const s of [-1,1]){ const N=(x,y,z)=>[s*x,y,z]; ln(Y,[N(45,706,338),N(53,722,338),N(50,741,342),N(38,748,352)],3.0,.1,.5,pal.ink,14); const nq=[[14,749,380],[24,744,372],[33,744,358],[30,750,356],[20,752,370]].map(p=>[s*p[0],p[1],p[2]]); if(see(nq[1],16,2)) poly(Y,crv(nq.map(p=>C.pr(p)).concat([C.pr(nq[0])]),5),pal.ink); }
    ln(Y,[[-10,749,388],[0,752,392],[10,749,388]],2.2,.1,.1,pal.ink,14);
    { const sd=L[0]*Math.cos(o.yaw*D2)-L[2]*Math.sin(o.yaw*D2)>0?1:-1, q=[[sd*5,664,370],[sd*6,684,381],[sd*7,704,390]]; if(see(q[1],14,2)){ const z=cv3(q,5), n=z.length-1; stroke(Y,z.map((p,i)=>{ const v=C.pr(p); return [v[0],v[1],Math.sin(Math.PI*clamp(.08+.84*i/n))*5.5*C.s*Math.abs(C.dir([0,0,1])[2]*.7+.3)]; }),pal.skinH); } }
    // brow furrow
    if(o.stage!=='humble') ln(Y,[S(-14,528,1),S(-18,508,1),S(-15,490,1)],an?3.4:2.4,.6,.05,css(mix2(SD,pal.ink,.5))); if(an) ln(Y,[S(14,530,1),S(19,512,1),S(17,498,1)],3.0,.6,.05,css(mix2(SD,pal.ink,.5)));
    // mouth
    if(o.mouth==='shout'){ mouthOpen(Y,X,C,o,pal,{ln,see,th,S,Jw}); }
    else if(o.mouth==='grit') grit(Y,C,o,pal,{ln,S});
    else { const q=[[-60,814],[-46,811],[-22,809],[-8,808],[0,810],[9,808],[24,809],[46,811],[60,815]].map(([x,y])=>S(x,y,1.5)); const upq=[[-52,810],[-24,801],[-8,797],[0,800],[8,797],[24,801],[52,810]].map(([x,y])=>C.pr(S(x,y,1))); poly(Y,crv(upq,5).concat(crv(q.map(p=>C.pr(p)),4).reverse()),css(mix2(pal.skinS,pal.blush,.25),.92)); ln(Y,q,4.6,.35,.35); const lw=[[-30,836],[-12,840],[10,840],[30,836],[14,848],[-10,848]].map(([x,y])=>C.pr(S(x,y,1))); poly(Y,crv(lw.concat([lw[0]]),5),pal.skinS); }
    // ears
    for(const s of [-1,1]) if(C.dir(nrm([s*.8,0,.35]))[2]>-.2){ const E=(a,b,c=8)=>{ const p=K3.earP(a,b,c); return [p[0]*s,p[1],p[2]]; }; const inn=[[44,-8],[52,14],[36,30],[8,28],[-20,16],[-34,2],[-30,-14],[-10,-20],[6,-8],[26,-14]].map(([a,b])=>E(a,b,2)); if(see(inn[2],26,3)&&see(inn[7],26,3)) { poly(Y,crv(inn.concat([inn[0]]).map(p=>C.pr(p)),5),pal.skinD); poly(Y,crv([[30,2],[34,14],[14,18],[-8,10],[-14,-2],[4,2],[30,2]].map(([a,b])=>C.pr(E(a,b,0))),5),css(mix2(pal.skinD,pal.ink,.55))); }
      ln(Y,[[-30,-24],[10,-29],[48,-24],[64,2],[56,30],[24,40],[-10,34],[-34,18]].map(([a,b])=>E(a,b,7)),2.6,.1,.1,pal.ink,22); ln(Y,[[-14,-20],[-20,-8],[-34,-2]].map(([a,b])=>E(a,b,6)),2.4,.3,.1,pal.ink,22); }
    // cheek and jaw: only two short, faint lines
    if(o.stage!=='glory') for(const s of [-1,1]) ln(Y,[S(s*206,672,1),S(s*190,694,1),S(s*170,712,1)],2.2,.05,.05,css(mix2(SD,pal.ink,.25)),9);
    if(beast||an) for(const s of [-1,1]) ln(Y,[S(s*62,742,1),S(s*78,762,1),S(s*86,784,1)],2.4,.1,.05,css(mix2(SD,pal.ink,.4)),9); }
  // the outline of the form itself
  if(!LONE) for(const q0 of silhouettes(sk,C)){ const q=th>0?q0.filter(p=>K3.dMouth(Math.abs(p[0]),p[1],p[2])>9):q0; if(q.length<7) continue; const sm=smooth3(q,3); ln(Y,sm.filter((_,i)=>i%2===0||i===sm.length-1),3.6,.12,.12,pal.ink,16,.5); }
  if(o.eye==='tears'||o.eye2==='tears'){ tears(Y,C,o,pal,{S,see}); }
  if(!LONE) mask(c,1,0);
  // ---- crown: ruler lines with a steady hand
  if(cr){ const c2=lay(), Z=c2.x; for(const l of cr.lines) ln(Z,l.p.length>2?dense(l.p,6):dense(l.p,4),3.0*l.k,.9,.9,pal.ink,7,.15); for(const h of [0,17.5,62.5,80]){ const q=[]; for(let i=0;i<=120;i++) q.push(add(K3B.crP(i/120*TAU,h,[2,4,4,5][[0,17.5,62.5,80].indexOf(h)]),[0,-(o.lift||0),0])); ln(Z,q,h===0||h===80?3:2.2,.5,.5,pal.ink,9,.3); } put(X,c2); }
  K3H.free(hr); K3H.free(be); st.last={build:T1-T0|0,gl:T2-T1|0,ink:performance.now()-T2|0,w,h}; return pl; }
const smooth3=(q,n)=>{ for(let k=0;k<n;k++) q=q.map((p,i)=>i&&i<q.length-1?[0,1,2].map(j=>(q[i-1][j]+2*p[j]+q[i+1][j])/4):p); return q; };
const dense=(p,n)=>{ const o=[]; for(let i=0;i<p.length-1;i++) for(let k=0;k<n;k++) o.push(mix(p[i],p[i+1],k/n)); o.push(p[p.length-1]); return o; };
// a point on the lips of the open mouth: x and the angle round the jaw joint, pushed in by `deep`
const lipP=(x,f,deep=0)=>{ let a=200,b=520; const c=Math.cos(f),s=Math.sin(f); K3.cut=0; for(let k=0;k<20;k++){ const m=(a+b)/2; if(K3.dHead(x,K3.JO[0]+m*s,K3.JO[1]+m*c)<0) a=m; else b=m; } K3.cut=1; const r=(a+b)/2-deep; return [x,K3.JO[0]+r*s,K3.JO[1]+r*c]; };
function mouthOpen(Y,X,C,o,pal,{ln,see,th}){ const PM=K3.PM,a0=PM-.012,a1=PM+th-.004,m=(a0+a1)/2,hf=(a1-a0)/2,W=68+12*Math.min(1,th/.36); // x along the lips, k -1 top .. 1 bottom
  const edge=(x,k)=>{ const u=Math.min(1,Math.abs(x)/(W*(k>0?1:.92))); return m+k*hf*Math.pow(1-Math.pow(u,2.4),1/2.4); }, N=20, xs=Array.from({length:N+1},(_,i)=>-Math.cos(i/N*Math.PI)), UP=xs.map(t=>lipP(t*W*.92*.999,edge(t*W*.92*.999,-1))), LO=xs.map(t=>lipP(t*W*.999,edge(t*W*.999,1))), q=UP.concat(LO.slice().reverse()), Q=q.map(p=>C.pr(p)), pp=p=>C.pr(p);
  poly(Y,Q,pal===K3C.PAL.storm?'#2b1a20':'#34121a'); Y.save(); Y.beginPath(); Q.forEach((v,i)=>i?Y.lineTo(v[0],v[1]):Y.moveTo(v[0],v[1])); Y.closePath(); Y.clip();
  const rad=370, band=(k,h,deep,wd,n=14)=>{ const A=[],B=[]; for(let i=0;i<=n;i++){ const t=i/n*2-1,x=t*W*wd,e=edge(x*.98,k),a=lipP(x,e,deep*(1+.9*t*t)),hh=h*(1-.35*t*t)*(1+(k<0?.06*Math.cos(t*9):.05*Math.cos(t*13))); const b=lipP(x,e-k*hh/rad,deep*(1+.9*t*t)+3); A.push(a); B.push(b); } return [A,B]; };
  // throat, tongue, teeth
  const tg=[]; for(let i=0;i<=16;i++){ const t=i/16*2-1; tg.push(pp(lipP(t*W*.74,m+hf*(.98-.98*Math.sqrt(1-t*t)*(.95+.10*Math.cos(t*3.1))),46))); } const tb=[]; for(let i=0;i<=8;i++){ const t=1-i/8*2; tb.push(pp(lipP(t*W*.78,m+hf*1.25,30))); } poly(Y,tg.concat(tb),css(mix2('#4a1f27',pal.skinD,.25)));
  // one quiet strip of upper teeth, half in the shadow of the lip; no gaps, no lower row (nothing disgusting)
  const tooth=o.light==='storm'?'#a9a4a6':'#c9b8a2', toothS=o.light==='storm'?'#5e5a66':'#6e5650'; { const [A,B]=band(-1,24,13,.80); poly(Y,A.concat(B.slice().reverse()).map(pp),tooth); const B2=band(-1,13,13,.80)[1]; poly(Y,A.concat(B2.slice().reverse()).map(pp),toothS); }
  // the cheek's shadow falls into the corner
  Y.restore();
  // lips
  const lipU=UP.map((p,i)=>{ const u=i/N*2-1; return lipP(p[0]*1.02,edge(p[0],-1)-(.030-.012*Math.exp(-u*u*60))*(1-.6*u*u)); }); poly(Y,UP.concat(lipU.slice().reverse()).map(pp),css(mix2(pal.skinS,pal.blush,.30))); const lipL=LO.map((p,i)=>{ const u=i/N*2-1; return lipP(p[0]*1.02,edge(p[0],1)+.036*(1-.7*u*u)); }); poly(Y,LO.concat(lipL.slice().reverse()).map(pp),css(mix2(pal.skin,pal.blush,.40)));
  ln(Y,UP,4.6,.5,.5,pal.ink,30); ln(Y,LO,4.2,.5,.5,pal.ink,30); ln(Y,lipL.slice(4,17),2.0,.05,.05,css(mix2(pal.skinD,pal.ink,.3)),20);
  for(const s of [-1,1]) ln(Y,[[s*(W+6),PM-.10],[s*(W+17),PM-.02],[s*(W+21),PM+.09],[s*(W+16),PM+.20]].map(([x,f])=>lipP(x,f,-1)),3.4,.05,.05,css(mix2(pal.skinD,pal.ink,.4)),16); }
// clenched teeth: small and square, corners a little down, four lines at most
function grit(Y,C,o,pal,{ln,S}){ const up=[[-58,822],[-52,804],[-26,797],[0,799],[26,797],[52,804],[58,822]], lo=[[58,822],[50,834],[24,836],[0,834],[-24,836],[-50,834],[-58,822]], U1=crv(up,5),L1=crv(lo,5), P=(q,z=1)=>q.map(([x,y])=>C.pr(S(x,y,z))), Q=P(U1.concat(L1)); poly(Y,Q,'#34121a'); Y.save(); Y.beginPath(); Q.forEach((v,i)=>i?Y.lineTo(v[0],v[1]):Y.moveTo(v[0],v[1])); Y.closePath(); Y.clip(); poly(Y,P([[-51,790],[51,790],[49,817],[-49,817]],-4),'#e3d6bf'); poly(Y,P([[-48,819],[48,819],[44,840],[-44,840]],-4),'#cdbda8'); poly(Y,P([[-60,790],[60,790],[60,805],[24,803],[0,805],[-24,803],[-60,805]],-4),'rgba(70,36,40,.55)'); stroke(Y,P([[-50,818],[-20,817],[14,819],[50,818]],-3).map((v,i)=>[v[0],v[1],[1,2.8,2.8,1][i]*C.s]),pal.ink); for(const [x,a,b] of [[-24,805,816],[2,806,816],[27,805,816],[-10,820,833]]) stroke(Y,P([[x,a],[x+1,b]],-3).map((v,i)=>[v[0],v[1],[.6,1.7][i]*C.s]),'rgba(50,26,28,.8)'); Y.restore();
  ln(Y,U1.map(([x,y])=>S(x,y,1.5)),4.4,.5,.5); ln(Y,L1.map(([x,y])=>S(x,y,1.5)),3.6,.5,.5); }
function tears(Y,C,o,pal,{S,see}){ const run=o.tear??1; for(const s of [-1,1]){ const Q=[[104,600],[107,626],[113,660],[118,696],[116,728],[110,752]].map(([x,y])=>S(s*x,y,3)); if(!see(Q[1],16,2)) continue; const A=cr2(Q), n=Math.max(6,Math.round((A.length-1)*run)), a=[],b=[]; // a thin wet trail that ends in one heavy drop
  for(let i=0;i<=n;i++){ const v=C.pr(A[Math.min(i,A.length-1)]), k=i/n, w=C.s*(k<.80?lerp(3.4,2.2,k/.8)*(1+.25*Math.sin(k*17)):2.2+6.4*Math.sin(Math.PI*Math.min(1,(k-.80)/.20*.62+.0))); const e=k>.97?.55:1; a.push([v[0]-w*e,v[1]]); b.push([v[0]+w*e,v[1]]); }
  const tip=C.pr(A[Math.min(n,A.length-1)]), dr=C.s*7.6; poly(Y,a.concat(b.slice().reverse()),'rgba(255,247,236,.50)'); Y.beginPath(); Y.arc(tip[0],tip[1],dr,0,TAU); Y.fillStyle='rgba(255,247,236,.62)'; Y.fill(); Y.beginPath(); Y.arc(tip[0],tip[1],dr,.15*Math.PI,.95*Math.PI); Y.strokeStyle=css(mix2(pal.skinS,pal.ink,.25),.85); Y.lineWidth=C.s*2; Y.stroke(); Y.beginPath(); Y.arc(tip[0]-dr*.30,tip[1]-dr*.30,dr*.30,0,TAU); Y.fillStyle='#fffdf6'; Y.fill(); stroke(Y,b.map((v,i)=>[v[0]-1,v[1],C.s*1.9*Math.abs(Math.sin(i*.23+1))]),'rgba(255,252,244,.9)'); stroke(Y,a.map(v=>[v[0],v[1],C.s*1.1]),css(mix2(pal.skinS,pal.ink,.2),.6)); } }
const cr2=q=>cv3(q,8);
return {figure,st,stroke,poly,crv};
})();

// ---------------------------------------------------------------- what the edit calls
// k3Fig(o): the bare drawing on a plate. k3Head(o): the same with an outline, ready for layer(). k3Draw(o): (X,m) for figPlate.
// o = { x,y,s: place and size (y = where the eyes sit), yaw (0 to us, 90 to the right), pitch (+ looks up), roll, D: lens (1200 wide ... 3000 long), stage, light, eye, mouth, op, t, wind, windDir, dusk, jx, jy, body, L, rimL, rimW, iw, ink }
const k3Fig=o=>K3D.figure(o);
const k3Head=o=>{ const p=K3D.figure(o), out=plate(), X=out.x, a=mk(PW,PH,PS), A=a.x, iw=o.iw??2.6; for(let i=0;i<12;i++){ const t=i/12*TAU; A.drawImage(p,Math.cos(t)*iw,Math.sin(t)*iw,PW,PH); } A.globalCompositeOperation='source-in'; A.fillStyle=o.ink||K3C.PAL[o.light||'gold'].ink; A.fillRect(0,0,PW,PH); X.drawImage(a,-OX,-OY,PW,PH); X.drawImage(p,-OX,-OY,PW,PH); if(o.live){ a.width=a.height=1; p.width=p.height=1; } return out; };
const k3Draw=o=>{ let p=null,w=null; return (X,m)=>{ if(!p) p=K3D.figure(o); if(m&&!w){ w=mk(PW,PH,PS); w.x.drawImage(p,0,0,PW,PH); w.x.globalCompositeOperation='source-in'; w.x.fillStyle='#fff'; w.x.fillRect(0,0,PW,PH); } X.drawImage(m?w:p,-OX,-OY,PW,PH); }; };
const k3TQ=o=>k3Head({yaw:35,pitch:4,...o}), k3Side=o=>k3Head({yaw:90,...o}), k3Back=o=>k3Head({yaw:160,...o});
