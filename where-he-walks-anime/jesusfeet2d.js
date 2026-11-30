// His sandalled feet under the swinging robe hem, at ground level (from shot 09, parametrised: w = {x, G ground line, s px/cm, P cycle, ph, A stride})
function drawJesus(th,w){ const JX=w.x, JG=w.G, JS=w.s, L=mkLayer(), c=L.getContext('2d'), js=JS, jg=JG, gs=[0,1].map(side=>leg(th/w.P+.5*side+w.ph,w.A));
  gs.forEach((g,side)=>{ const ax=JX+g.x*100*js, ay=jg-8.5*js-g.lift*100*js;
    ink(c,[[ax-.5*js,ay+2*js],[ax-.2*js,ay-16*js]],5.4*js,'#2a1c28',[.05,.05]); ink(c,[[ax-.5*js,ay+2*js],[ax-.2*js,ay-16*js]],4.5*js,side?'#b57d66':'#e0aa86',[.05,.05]);
    sideFoot(c,ax,ay,js,g.ang,{kind:'sandal',px:2.4,skin:side?'#c89272':'#e0aa86'}); });
  const fx=Math.max(gs[0].x,gs[1].x), bx=Math.min(gs[0].x,gs[1].x), ph=th/(2*PB)*Math.PI*2, R=(x,y)=>[JX+x*100*js,jg-y*100*js];
  const N=9, hem=[]; for(let k=0;k<=N;k++){ const u=k/N, x=lerp(-.42+.18*bx,.4+.3*fx,u), y=.1+.018*Math.sin(u*Math.PI*N*.5+ph)*(1-.5*Math.abs(u-.5))+(u>.85?.02*(u-.85)/.15:0); hem.push(R(x,y)); }
  const ROBE=[R(-.6,1.3),R(.65,1.3),R(.5+.22*fx,.3),...hem.slice().reverse(),R(-.5+.12*bx,.28)];
  fillS(c,ROBE,'#f3ead6');
  inside(c,ROBE,()=>{ // a few irregular folds of different widths that curve and narrow upward; the hem flips at their ends
    const FOLDS=[[.08,.09,.9],[.27,.06,.6],[.42,.12,1],[.62,.07,.7],[.8,.1,.85]];
    { const g=c.createLinearGradient(...R(-.5,0),...R(.6,0)); g.addColorStop(0,'rgba(140,125,185,.35)'); g.addColorStop(.45,'rgba(255,250,236,0)'); g.addColorStop(.8,'rgba(255,240,205,.25)'); g.addColorStop(1,'rgba(150,135,190,.3)'); c.fillStyle=g; c.fillRect(0,0,W,H); }
    FOLDS.forEach(([u,w,k],i)=>{ const xb=lerp(-.42+.18*bx,.4+.3*fx,u), xt=lerp(-.46,.52,u)+.02*Math.sin(ph+i*1.7), sway=.06*Math.sin(ph+i*1.3);
      const S=[R(xt,1.3),R(xt+.02*k,1.3),R(lerp(xt,xb,.55)+sway+w*.5,.3),R(xb+w*.8,.09),R(xb-w*.4,.085),R(lerp(xt,xb,.55)+sway-w*.25,.3)];
      fillS(c,S,'rgba(140,124,190,.55)'); fillS(c,[R(xt+.004,1.3),R(xt+.01*k,1.3),R(lerp(xt,xb,.55)+sway+w*.15,.3),R(xb+w*.2,.09),R(xb-w*.15,.087),R(lerp(xt,xb,.55)+sway-w*.05,.3)],'rgba(110,94,160,.45)');
      ink(c,[R(xt+.03*k,1.3),R(lerp(xt,xb,.55)+sway+w*.85,.3),R(xb+w*1.15,.095)],4+6*k,'rgba(255,252,242,.6)',[.4,.05]);   // lit ridge beside the fold
      ink(c,[R(xt+.004,1.3),R(lerp(xt,xb,.55)+sway+w*.1,.3),R(xb,.09)],1.6,'rgba(90,74,120,.55)',[.5,.1]); });
    fillS(c,[R(-.7,1.4),R(-.28,1.4),R(-.3+.12*bx,.05),R(-.7,.05)],'rgba(150,135,190,.5)'); fillS(c,[R(.3,1.4),R(.7,1.4),R(.6+.3*fx,.05),R(.3+.28*fx,.05)],'rgba(255,240,200,.35)');
    ink(c,hem.map(p=>[p[0],p[1]-3*js]),3.2,'rgba(150,130,180,.6)',[.05,.05]); });
  inkC(c,ROBE,3,'#3a2a40');
  inkOuter(L,1.3,'#1a1426'); lightLayer(L,{ambient:'#e0d6f4',ambientK:.16,key:[JX,jg-40*js,900,'rgba(255,224,176,1)',.4],rims:[{dx:-3,dy:0,col:'rgba(255,226,180,1)',a:.6}]}); return L; }
