// node make_map.js <folder with world-atlas and topojson-client> : writes map.json (public domain Natural Earth shapes, disputed areas split off)
const fs=require('fs'),R=process.argv[2]+'/',tj=require(R+'topojson-client-3.1.0/package/dist/topojson-client.js');
const load=r=>{ const w=JSON.parse(fs.readFileSync(R+`world-atlas-2.0.2/package/countries-${r}.json`)); return tj.feature(w,w.objects.countries).features; };
const polys=f=>(f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates).map(p=>p[0]);
const clip=(P,a,b,c)=>{ const o=[],f=p=>a*p[0]+b*p[1]-c; P.forEach((p,i)=>{ const q=P[(i+1)%P.length],u=f(p),v=f(q); if(u>=0) o.push(p); if((u>=0)!==(v>=0)){ const t=u/(u-v); o.push([p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t]); } }); return o; };
const A=load('10m'),B=load('50m'),near=['Israel','Palestine','Egypt','Syria','Lebanon','Jordan','Saudi Arabia','Iraq','Cyprus','Turkey'],rnd=P=>P.map(p=>[+p[0].toFixed(3),+p[1].toFixed(3)]);
const big=P=>Math.max(...P.map(p=>p[0]))-Math.min(...P.map(p=>p[0]))+Math.max(...P.map(p=>p[1]))-Math.min(...P.map(p=>p[1]));
const out=[]; for(const f of B){ const n=f.properties.name; const src=near.includes(n)?A.find(x=>x.properties.name===n):f; let P=(n==='Antarctica'?f.geometry.coordinates.flat().filter(q=>q.some(v=>v[1]>-89)):polys(src)).filter(p=>big(p)>.35||near.includes(n)&&big(p)>.12||polys(src).length===1);
  if(n==='Israel'){ const I=P[0]; // the Golan lies east of the upper Jordan and north of the Yarmouk
    const g=clip(clip(I,1,0,35.63),0,1,32.69), _=0; out.push({n:'Israel',p:[rnd(I)]},{n:'Golan',p:[rnd(g)]}); continue; }
  if(n==='Palestine'){ const ar=q=>Math.abs(q.reduce((m,v,i)=>{ const w=q[(i+1)%q.length]; return m+v[0]*w[1]-w[0]*v[1]; },0)); for(const p of P){ const gz=p[0][0]<34.7; out.push({n:gz?'Gaza':'West Bank',p:[rnd(p)]}); if(gz){ let lo=-10,hi=10,q=p; for(let i=0;i<40;i++){ const m=(lo+hi)/2; q=clip(p,.73,-.68,m); if(ar(q)>.65*ar(p)) lo=m; else hi=m; } out.push({n:'Gaza 2026',p:[rnd(q)]}); } } continue; } // about 65 % held in autumn 2026
  if(n==='Lebanon'){ out.push({n,p:P.map(rnd)},{n:'South Lebanon',p:[rnd(clip(clip(P[0],.75,-1,.75*35.15-33.17),-1,0,-35.85))]},{n:'Lebanon 2026 W',p:[rnd(clip(clip(P[0],-1,0,-35.45),0,-1,-33.18))]},{n:'Lebanon 2026 E',p:[rnd(clip(clip(clip(P[0],1,0,35.45),1,-1,35.45-33.18),-1,0,-35.72))]}); // zone of about 10 km in 2026
    continue; } // held 1982 to 2000
  if(n==='Egypt'){ const s=clip(clip(clip(P[0],1,0,32.36),1,.614,50.9),0,1,27.6); out.push({n,p:P.map(rnd)},{n:'Sinai',p:[rnd(s)]}); continue; } // east of the canal and the Gulf of Suez
  out.push({n,p:P.map(rnd)}); }
fs.writeFileSync(__dirname+'/map.json',JSON.stringify(out)); console.log(out.length,'areas',(fs.statSync(__dirname+'/map.json').size/1e6).toFixed(2)+' MB');
