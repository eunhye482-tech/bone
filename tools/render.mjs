import http from 'http';import fs from 'fs';import path from 'path';import pp from 'puppeteer-core';
const root=path.resolve(import.meta.dirname,'..'),mod=path.join(process.env.MODEL_DIR||root+'/../3d-anatomy','public/models');
const types={'.js':'text/javascript','.html':'text/html','.mjs':'text/javascript'};
const srv=http.createServer((q,s)=>{const u=decodeURIComponent(q.url.split('?')[0]);const f=u.startsWith('/m/')?path.join(mod,u.slice(3)):path.join(root,u);fs.readFile(f,(e,b)=>{if(e){s.writeHead(404);s.end();return}s.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream'});s.end(b)})}).listen(0);
const port=srv.address().port;
const br=await pp.launch({executablePath:process.env.CHROME,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],protocolTimeout:600000});
const pg=await br.newPage();pg.on('pageerror',e=>console.log('ERR',e.message));pg.on('console',m=>m.type()=='error'&&console.log(m.text()));
await pg.goto(`http://127.0.0.1:${port}/tools/render.html`);await pg.waitForFunction('window.ready');
console.log('meshes',await pg.evaluate('go()'));
const all=JSON.parse(fs.readFileSync(root+'/data/all.json'));const forces=fs.existsSync(root+'/data/views.json')?JSON.parse(fs.readFileSync(root+'/data/views.json')):{};
const only=process.argv[2]?.split(',');const img=root+'/img';fs.mkdirSync(img,{recursive:true});
const save=(f,u)=>fs.writeFileSync(f,Buffer.from(u.split(',')[1],'base64'));
if(!only||only.includes('hero'))save(img+'/hero.webp',await pg.evaluate('hero()'));
const t=Date.now();const log={};
for(const s of ['bone','joint','lig','muscle','nerve','lymph']){if(only&&!only.includes(s))continue;const L=all.filter(e=>e.s==s);
 for(let i=0;i<L.length;i+=12){const c=L.slice(i,i+12);const[v,u]=await pg.evaluate((c,f)=>sheetOf(c,f),c,c.map(e=>forces[e.id]||null));save(`${img}/${s}-${i/12|0}.webp`,u);c.forEach((e,j)=>log[e.id]=v[j]);}
 console.log(s,L.length,(Date.now()-t)/1000|0,'s')}
fs.writeFileSync(root+`/data/vl-${only?.[0]||'all'}.json`,JSON.stringify(log));await br.close();srv.close();
