// 인터넷이 되면 항상 새 내용을, 안 되면 마지막으로 본 내용을 보여 준다
const C='lotto-1';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','f/4Regular.woff2','f/6SemiBold.woff2','f/7Bold.woff2','f/Jua-num.woff2','f/sfx.js'])))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('lotto-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||!r.url.startsWith(self.registration.scope))return;
e.respondWith(fetch(r,r.mode==='navigate'?{cache:'no-cache'}:{}).then(x=>{if(x.ok){const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put(r.mode==='navigate'?'./':r,y)))}return x}).catch(()=>caches.match(r.mode==='navigate'?'./':r)))});
