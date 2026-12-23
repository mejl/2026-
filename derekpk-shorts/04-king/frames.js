// node frames.js dir from-to[,from-to] [workers] [redo]   draws film frames at full size into dir/0000.jpg ...; frames that are there already are kept (redo: draw them again)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'); const [,,dir,R,W=2,redo]=process.argv; fs.mkdirSync(dir,{recursive:true});
(async()=>{ const f=n=>`${dir}/${String(n).padStart(4,'0')}.jpg`, L=R.split(',').flatMap(r=>{ const [a,z]=r.split('-').map(Number); return Array.from({length:(z??a+1)-a},(_,i)=>a+i); }).filter(n=>redo||!fs.existsSync(f(n))), t0=Date.now(); let k=0;
 // each worker takes a run of 9 neighbours: a performance is simulated once per page and shot
 const Q=[]; for(let i=0;i<L.length;i+=9) Q.push(L.slice(i,i+9));
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 await Promise.all(Array.from({length:+W},async()=>{ const p=await b.newPage(); p.on('pageerror',e=>console.log('ERR',e.message)); p.on('console',m=>{ const t=m.text(); if(/err|not a|undefined/i.test(t)) console.log(t); }); await p.goto('file://'+path.resolve(__dirname,'edit.html')); await p.waitForFunction('window.READY===true',null,{timeout:120000});
  while(Q.length){ for(const n of Q.shift()){ const s=await p.evaluate(`shot(${n},.96)`); fs.writeFileSync(f(n)+'.t',Buffer.from(s.split(',')[1],'base64')); fs.renameSync(f(n)+'.t',f(n)); k++; if(k%20===0) console.log(k+'/'+L.length,Math.round((Date.now()-t0)/1000)+'s'); } } }));
 console.log('drawn',k,Math.round((Date.now()-t0)/1000)+'s'); await b.close(); })();
