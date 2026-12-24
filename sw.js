// Lo de internet va primero, así la app siempre abre lo último; sin internet, usa la copia guardada
const CAJA = "apps-1";
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil(self.clients.claim()));
const guardar = async (req, r) => { if (r.ok) try { await (await caches.open(CAJA)).put(req, r.clone()); } catch (_) {} return r; };
self.addEventListener("fetch", e => {
  const req = e.request, u = new URL(req.url);
  if (req.method !== "GET") return;
  const propio = u.origin === location.origin;
  if ((propio && req.mode === "navigate" && /(\/|\.html)$/.test(u.pathname)) || u.pathname.endsWith("/vacantes.json")) {
    const clave = u.origin + u.pathname.replace(/\/$/, "/index.html");
    e.respondWith(fetch(req).then(r => guardar(clave, r), async err => {
      const c = await caches.match(clave);
      if (c) return c;
      throw err;
    }));
  } else if (propio && req.destination === "image") {
    // La imagen ya vista sale al instante y se renueva por detrás
    const nueva = fetch(req).then(r => guardar(req, r));
    e.respondWith(caches.match(req).then(c => c || nueva));
    e.waitUntil(nueva.catch(() => {}));
  }
});
// Con la app instalada, Android trae las vacantes por detrás aunque no la abras (él decide la hora)
self.addEventListener("periodicsync", e => {
  if (e.tag.startsWith("vacantes ")) e.waitUntil(Promise.all(e.tag.split(" ").slice(1).map(u => fetch(u, { cache: "no-store" }).then(r => guardar(u, r)))));
});
