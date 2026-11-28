// Minimal hash router.
const routes = [];
let notFound = () => {};

export function route(pattern, handler) {
  const keys = [];
  const re = new RegExp('^' + pattern.replace(/:(\w+)/g, (_, k) => (keys.push(k), '([^/?]+)')) + '/?(?:\\?(.*))?$');
  routes.push({ re, keys, handler });
}
export function fallback(fn) { notFound = fn; }

export function navigate(hash) {
  if (location.hash === hash) dispatch(); else location.hash = hash;
}

export function dispatch() {
  const hash = location.hash || '#/';
  for (const r of routes) {
    const m = hash.match(r.re);
    if (m) {
      const params = {};
      r.keys.forEach((k, i) => (params[k] = decodeURIComponent(m[i + 1])));
      const query = Object.fromEntries(new URLSearchParams(m[r.keys.length + 1] || ''));
      window.scrollTo(0, 0);
      return r.handler(params, query);
    }
  }
  notFound();
}

window.addEventListener('hashchange', dispatch);
