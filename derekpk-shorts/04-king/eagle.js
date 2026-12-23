// eagle.js: the eagle over Babylon (Daniel 4: "his hair grew like eagles' feathers"). Bones in the wings, one strip per feather, tips that follow late.
const EAGLE=(()=>{ const {nm,ad,sb,ml,cx,dt,mx,ma,frame,cone,ball,egg,MESH,nets,camera,render,put}=K_B, lock3=K_B.lock3, D=Math.PI/180;
const FE=v=>v<.10?lerp(.55,1,v/.10):v<.72?1:Math.sqrt(Math.max(0,1-Math.pow((v-.72)/.28,2)))*.96+.04, NAR=v=>v<.08?lerp(.6,1,v/.08):v<.45?1:lerp(1,.62,sm(clamp((v-.45)/.2)))*(v<.86?1:Math.sqrt(Math.max(0,1-Math.pow((v-.86)/.14,2)))*.95+.05);
// beat: 0..1 = how hard he beats (0 = he glides), ph = place in the wingbeat
function wing(s,ph,beat,o,M,id){ const up=Math.sin(ph), v=Math.cos(ph), fold=beat*Math.max(0,v)*.9, g=(1-beat);
  const t1=(5+36*up*beat+9*g)*D, t2=t1+(-10+20*Math.sin(ph-.75)*beat-4*g)*D, t3=t2+(-2+27*Math.sin(ph-1.35)*beat+5*g)*D, bend=-.30*Math.cos(ph-1.25)*beat-.16*g;
  const a1=.20+.42*fold,a2=.42-.10*fold,a3=.16+.75*fold, V=(e,a)=>[s*Math.cos(e)*Math.cos(a),Math.sin(e),a>0?Math.sin(a):Math.sin(a)]; const S=[s*.075,.045,-.13],E=ad(S,ml(V(t1,a1),.30)),W=ad(E,ml(V(t2,-a2),.37)),T=ad(W,ml(V(t3,a3),.25));
  const nA=(a,b)=>{ let n=nm(cx(sb(b,a),[0,0,1])); if(n[1]*Math.cos((t1+t2)/2)<0) n=ml(n,-1); return n; }, n1=nA(S,E),n2=nA(E,W),n3=nA(W,T), n12=nm(ad(n1,n2)), n23=nm(ad(n2,n3)); const P=[S,E,W,T],Nn=[n1,n12,n23,n3];
  const on=u=>{ const k=Math.min(2,Math.floor(u)),f=u-k; return [mx(P[k],P[k+1],f),nm(mx(Nn[k],Nn[k+1],f))]; };
  const feather=(p,d,n,len,w,mat,b,prof,lift=0)=>{ const C=[]; for(let j=0;j<=5;j++){ const u=j/5; C.push(ad(ad(p,ml(d,len*u)),ml(n,lift+b*len*u*u-.02*len*u))); } lock3(C,w,mat,id.v++,M,{flat:.10,up:n,seed:id.v*1.7,n:12,m:6,prof}); };
  // long feathers of the arm, from the body to the wrist
  for(let i=0;i<15;i++){ const u=.10+1.90*i/14,[p,n]=on(u), out=lerp(.02,.34,i/14)-.25*fold, d=nm(ad(ad([s*out,0,1],ml(n,-dt([s*out,0,1],n))),ml(n,-.04))); feather(ad(p,ml(d,.02)),d,n,lerp(.30,.37,Math.sin(i/14*2.4)),.040,0,bend*.35,FE); }
  // the fingers of the hand: they spread like a fan
  for(let i=0;i<10;i++){ const f=i/9,[p,n]=on(2+.98*f), ax=nm(sb(T,W)), bk=nm(ad([0,0,1],ml(ax,-dt([0,0,1],ax)))), a=lerp(1.12,.10,Math.pow(f,.85))+.32*fold, d=nm(ad(ml(ax,Math.cos(a)),ml(bk,Math.sin(a)))); feather(p,d,n,lerp(.40,.60,Math.sin(Math.min(1,f*1.25)*1.57))*(f>.92?.86:1),.034,0,bend*(.7+.5*f),NAR); }
  // two rows of short feathers over them
  for(let r=0;r<3;r++){ const N=[19,21,22][r]; for(let i=0;i<N;i++){ const u=.04+2.86*i/(N-1),[p,n]=on(Math.min(2.98,u)), out=lerp(.0,.55,Math.pow(i/(N-1),1.6))-.2*fold, d0=[s*out,0,1], d=nm(ad(d0,ml(n,-dt(d0,n)))); feather(ad(p,ml(d,-.015)),d,n,[.20,.13,.075][r]*(1+.12*Math.sin(i*2.3)),[.032,.028,.025][r],r===0?1:r===1?2:1,bend*.12,FE,[.007,.014,.020][r]); } }
  nets([cone(S,E,.034,.026,.02),cone(E,W,.027,.022,.02),cone(W,T,.022,.010,.02)],.010,1,id.v++,M); }
function mesh(t,o){ const M=MESH(), id={v:20}, ph=o.ph, beat=o.beat, bob=.020*Math.cos(ph)*beat, F=frame([0,bob,0],[0,1,0],[0,0,1]);
  nets([egg(frame([0,bob,.02],nm([0,1,.06]),[0,0,1]),[.092,.088,.25],.05),egg(frame([0,bob+.012,-.16],[0,1,0],[0,0,1]),[.082,.080,.14],.06),cone([0,bob+.020,-.22],[0,bob+.045,-.34],.066,.046,.05),cone([0,bob,.20],[0,bob+.006,.36],.050,.026,.05)],.011,2,2,M);
  const H=frame([o.look*.02,bob+.052,-.375],[0,1,0],nm([-o.look,.10,1])); nets([egg(H,[.043,.041,.060],.02),cone(H.at(0,0,.03),[0,bob+.035,-.29],.038,.052,.03)],.007,5,3,M); nets([cone(H.at(0,-.004,-.052),H.at(0,-.012,-.092),.017,.009,.01),cone(H.at(0,-.012,-.092),H.at(0,-.034,-.100),.009,.003,.01)],.004,3,4,M);
  for(let i=0;i<26;i++){ const a=rnd(i*3.1)*TAU,z=-.33+.50*((i*7)%26)/26,r=.082+.012*Math.sin((z+.2)*8),p=[Math.cos(a)*r*.92,bob+.01+Math.abs(Math.sin(a))*r*.80,z],n=nm([Math.cos(a),Math.abs(Math.sin(a))+.4,0]),C=[]; for(let j=0;j<=4;j++) C.push(ad(p,[0,0,.10*j/4].map((q,k)=>q+n[k]*(.006+.006*Math.sin(j)))));  lock3(C,.024,z<-.24?5:i%2?1:2,id.v++,M,{flat:.16,up:n,seed:i,n:10,m:6,prof:FE}); }
  const sp=lerp(.20,.34,o.fan); for(let i=0;i<11;i++){ const f=i/10*2-1,a=f*sp*1.5,d=[Math.sin(a),0,Math.cos(a)],n=nm([-Math.sin(o.tail)*1+f*.10,1,0]),C=[]; for(let j=0;j<=5;j++){ const u=j/5; C.push([d[0]*.36*u+f*.022,bob+.012+(-.02+.05*Math.sin(ph-.8)*beat)*u*u+f*Math.sin(o.tail)*.10*u-.004*Math.abs(i-5),.27+d[2]*(.36-.04*f*f)*u]); } lock3(C,.034,i%2?0:0,id.v++,M,{flat:.10,up:n,seed:i*2.2,n:12,m:6,prof:FE}); }
  wing(1,ph,beat,o,M,id); wing(-1,ph+.05,beat,o,M,id); return M; }
const C=[['#74492f','#3f261f','#1c1015','#ffc684'],['#a87246','#613b29','#2d1a1c','#ffd79c'],['#8a5a38','#4c2e24','#241519','#ffcf90'],['#ffc75c','#a86c2c','#50301a','#fff3c4'],['#74492f','#3f261f','#1c1015','#ffc684'],['#dcaa64','#95633a','#472b20','#ffeec0']];
let last=null;
return {draw(o,cam,light={}){ if(last) for(const c of [last.im,last.ms]) if(c) c.width=c.height=1; const c=camera(cam), r=last=render(mesh(0,o),c,{...K_B.I_.GOLDL,C,L:[-.80,.42,-.36],D:[-.62,.42,.66],th:.10,td:.10,R1:[-1,.35,4.2,1,'#ffdc94'],R2:[.9,.5,1.6,.7,'#e89a4c'],refl:'#3a2014',air:1,wt:1,lw:1.0,ink:'#160a0c',aa:3,...light}); return (Y,m)=>put(Y,r,m); }}; })();
