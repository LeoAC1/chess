import hashlib,json,re,base64,subprocess,shutil
h=open('My chess games.html',encoding='utf8').read();v=hashlib.sha1(h.encode()).hexdigest()[:10];h=h.replace('/*BUILD*/',v[:6])
open('phone/index.html','w',encoding='utf8').write(h)
open('phone/sw.js','w').write("""const V='chess-%s',F=['./','manifest.json','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(async c=>{const r=await fetch('./?v='+V,{cache:'reload'});if(!r.ok||!(await r.clone().text()).includes('App version: '+V.slice(6,12)))throw Error('old copy');await c.put('./',r);await c.addAll(F.slice(1).map(f=>new Request(f,{cache:'reload'})))}).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('chess-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 e.respondWith(caches.open(V).then(c=>c.match(e.request.mode==='navigate'?'./':e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)))});
"""%v)
json.dump({"name":"My chess games","short_name":"Chess games","id":"./","start_url":"./","scope":"./","display":"standalone","background_color":"#ffffff","theme_color":"#8f2f1f","icons":[{"src":f"icon-{n}.png","sizes":f"{n}x{n}","type":"image/png","purpose":p} for n in(192,512) for p in("any","maskable")]},open('phone/manifest.json','w'),indent=1)
