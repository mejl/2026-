// bench.js - draw single pictures.   node bench.js out.jpg "expression" [out2.jpg "expression2" ...]      (each expression must give a data URL)
// example: node bench.js a.jpg "still((X,t)=>{ X.fillStyle='#4a5260'; X.fillRect(0,0,V,U); layer(X,figPlate(kingF({x:540,y:760,s:.9,stage:'glory'}),{iw:3.2,ink:K.ink}),CAM,1); },{w:700})"
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{ const A=process.argv.slice(2), t0=Date.now(), b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}); const p=await b.newPage(); p.on('pageerror',e=>console.log('ERR',e.message)); p.on('console',m=>{ if(!/GL Driver/.test(m.text())) console.log(m.text()); });
 await p.goto('file://'+path.resolve(__dirname,'bench.html')); await p.waitForFunction('window.READY===true',null,{timeout:60000});
 for(let i=0;i+1<A.length;i+=2) try{ const s=await p.evaluate(A[i+1]); fs.writeFileSync(A[i],Buffer.from(s.split(',')[1],'base64')); console.log(A[i],((Date.now()-t0)/1000).toFixed(1)+'s'); }catch(e){ console.log('FAILED',A[i],e.message.split('\n').slice(0,4).join(' | ')); }
 await b.close(); })();
