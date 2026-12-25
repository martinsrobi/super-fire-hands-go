// Super Fire Hands Go — guarda o jogo para abrir sem internet.
// A página sempre tenta a versão nova primeiro. Imagens e sons (assets/) têm nome único por conteúdo:
// vêm da cópia guardada e só são baixados uma vez, um de cada vez, para não pesar na memória do iPad/iPhone.
const CACHE = 'sfhg-v49b';
const FILES = ['./', './manifest.webmanifest', './icon-192.png', './icon-512.png', './icon-maskable-512.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    const ks = await caches.keys();
    const keep = ks.filter(k => k.startsWith('sfhg-assets'));
    await Promise.all(ks.filter(k => k !== CACHE && !keep.includes(k)).map(k => caches.delete(k)));
    await self.clients.claim();
    try { // guarda o resto aos poucos, para jogar sem internet
      const list = await (await fetch('./assets/lista.json', {cache: 'no-store'})).json();
      const c = await caches.open('sfhg-assets');
      const have = new Set((await c.keys()).map(r => new URL(r.url).pathname.split('/').pop()));
      for (const k of await c.keys()) if (!list.some(f => k.url.endsWith(f))) await c.delete(k);
      for (const f of list) if (!have.has(f.split('/').pop())) { try { await c.add('./' + f) } catch (_) {} }
    } catch (_) {}
  })());
});
self.addEventListener('fetch', e => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin) return;
  if (url.pathname.includes('/assets/') && !url.pathname.endsWith('lista.json')) {
    e.respondWith(caches.open('sfhg-assets').then(c => c.match(req).then(hit => hit || fetch(req).then(res => {
      if (res.ok) c.put(req, res.clone());
      return res;
    }))));
    return;
  }
  e.respondWith(
    fetch(req).then(res => {
      if (res.ok && url.pathname.endsWith('/') ) { const copy = res.clone(); caches.open(CACHE).then(c => c.put('./', copy)); }
      return res;
    }).catch(() => caches.match(req).then(r => r || caches.match('./')))
  );
});
