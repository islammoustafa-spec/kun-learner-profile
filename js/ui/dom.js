// Small DOM helpers shared by all screens and missions.
import { CHARACTERS } from '../data/framework.js';

export function h(tag, attrs = {}, ...children) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k === 'class') el.className = v;
    else if (k === 'style' && typeof v === 'object') Object.assign(el.style, v);
    else if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2).toLowerCase(), v);
    else if (k === 'html') el.innerHTML = v;
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const c of children.flat(Infinity)) {
    if (c == null || c === false) continue;
    el.append(c instanceof Node ? c : document.createTextNode(String(c)));
  }
  return el;
}

export const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

export function charImg(id, cls = '', alt = null) {
  const c = CHARACTERS[id];
  return h('img', { src: c.img, alt: alt ?? c.name, class: cls, draggable: 'false' });
}

export function svg(markup) {
  const t = document.createElement('template');
  t.innerHTML = markup.trim();
  return t.content.firstElementChild;
}

export function modal(content, { dismissable = true, onClose } = {}) {
  const root = document.getElementById('overlay-root');
  const back = h('div', { class: 'modal-back', role: 'dialog', 'aria-modal': 'true' });
  const box = h('div', { class: 'modal' }, content);
  back.append(box);
  const close = () => { back.remove(); onClose && onClose(); };
  if (dismissable) back.addEventListener('click', e => { if (e.target === back) close(); });
  root.append(back);
  setTimeout(() => box.querySelector('button, input')?.focus(), 50);
  return { close, el: box };
}

export function confetti(n = 70) {
  const wrap = h('div', { class: 'confetti' });
  const colors = ['#F6C23E', '#7B4FC2', '#FF9F43', '#3E9B5F', '#F4A6C8', '#5BC0EB'];
  for (let i = 0; i < n; i++) {
    wrap.append(h('i', { style: { left: Math.random() * 100 + 'vw', background: colors[i % colors.length],
      animationDuration: 2.2 + Math.random() * 2 + 's', animationDelay: Math.random() * .6 + 's',
      transform: `rotate(${Math.random() * 360}deg)` } }));
  }
  document.body.append(wrap);
  setTimeout(() => wrap.remove(), 5200);
}

export const wait = ms => new Promise(r => setTimeout(r, ms));

export function fmtDate(iso) {
  if (!iso) return '';
  const d = new Date(iso);
  return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
}

/**
 * Pointer-based drag helper used by missions (works for mouse + touch).
 * opts: { targets: () => Element[], onDrop(target, el) → bool (true keeps it there), onStart, onMove, clone }
 */
export function draggable(el, opts = {}) {
  let sx, sy, ox, oy, dragging = false, ghost = null;
  const stage = opts.stage || el.closest('.stage') || document.body;
  el.style.touchAction = 'none';
  el.addEventListener('pointerdown', e => {
    if (opts.enabled && !opts.enabled()) return;
    e.preventDefault();
    dragging = true;
    const r = el.getBoundingClientRect();
    ghost = opts.clone ? el.cloneNode(true) : el;
    if (opts.clone) {
      ghost.classList.add('drag-ghost');
      Object.assign(ghost.style, { position: 'fixed', left: r.left + 'px', top: r.top + 'px', width: r.width + 'px', height: r.height + 'px', margin: 0, zIndex: 60, pointerEvents: 'none' });
      (el.closest('.stage') || document.body).append(ghost);
    }
    sx = e.clientX; sy = e.clientY;
    ox = parseFloat(ghost.dataset.tx || 0); oy = parseFloat(ghost.dataset.ty || 0);
    if (opts.clone) { ox = 0; oy = 0; }
    ghost.classList.add('dragging');
    el.setPointerCapture(e.pointerId);
    opts.onStart && opts.onStart(el);
  });
  el.addEventListener('pointermove', e => {
    if (!dragging) return;
    const dx = e.clientX - sx + ox, dy = e.clientY - sy + oy;
    ghost.dataset.tx = dx; ghost.dataset.ty = dy;
    ghost.style.transform = `translate(${dx}px, ${dy}px) scale(1.06)`;
    const t = hit(e.clientX, e.clientY);
    (opts.targets ? opts.targets() : []).forEach(x => x.classList.toggle('drop-hover', x === t));
    opts.onMove && opts.onMove(e);
  });
  const end = e => {
    if (!dragging) return;
    dragging = false;
    ghost.classList.remove('dragging');
    const t = hit(e.clientX, e.clientY);
    (opts.targets ? opts.targets() : []).forEach(x => x.classList.remove('drop-hover'));
    let kept = false;
    if (t && opts.onDrop) kept = opts.onDrop(t, el, e) === true;
    if (opts.clone) ghost.remove();
    else if (!kept) { el.style.transition = 'transform .3s'; el.style.transform = ''; el.dataset.tx = 0; el.dataset.ty = 0; setTimeout(() => (el.style.transition = ''), 320); }
  };
  el.addEventListener('pointerup', end);
  el.addEventListener('pointercancel', end);
  function hit(x, y) {
    const ts = opts.targets ? opts.targets() : [];
    return ts.find(t => { const r = t.getBoundingClientRect(); const pad = opts.pad ?? 20; return x >= r.left - pad && x <= r.right + pad && y >= r.top - pad && y <= r.bottom + pad; }) || null;
  }
  return el;
}
