// App entry: welcome / profile selection, grown-up gate, routes.
import { h, charImg, modal } from './ui/dom.js';
import { route, dispatch, navigate, fallback } from './router.js';
import { state, createProfile, setActive, activeProfile, deleteProfile, resetAll } from './engine.js';
import { setCaptionElement, unlockAudio, stop } from './audio.js';
import { renderMap, renderWorld, renderShelf, renderChildReport } from './ui/child.js';
import { runMission, teardownMission } from './ui/mission-runner.js';
import { renderSituations, renderSituationForm, renderCardTab, renderReportsTab, renderAbout } from './ui/adult.js';
import { renderAdultReport } from './ui/reports.js';

const app = document.getElementById('app');
setCaptionElement(document.getElementById('caption'));
document.addEventListener('pointerdown', unlockAudio, { once: true });

function childMode() { document.body.classList.remove('adult-mode', 'map-mode'); }
function needProfile() { if (!activeProfile()) { navigate('#/'); return true; } return false; }

// ───────── Welcome ─────────
function renderWelcome() {
  teardownMission(); stop(); childMode();
  const p = activeProfile();
  const cast = h('div', { class: 'cast', 'aria-hidden': 'true' }, ['kuni', 'lumi', 'wiki', 'lexi', 'betti', 'novi'].map(c => charImg(c, '', '')));
  const profileBar = h('div', { class: 'profile-bar' },
    state.profiles.map(pr => h('button', { class: 'chip' + (pr.id === state.active ? ' active' : ''), onclick: () => { setActive(pr.id); renderWelcome(); } }, `🧒 ${pr.name}`)),
    h('button', { class: 'chip', onclick: addProfile }, '＋ Add child'));

  const who = (cls, icon, title, desc, go, gated) => h('button', { class: `who ${cls}`, onclick: () => {
    if (!activeProfile()) return addProfile(go, gated);
    gated ? grownUpGate(go) : navigate(go);
  } }, h('span', { class: 'who-ic' }, icon), h('span', {}, h('h2', {}, title), h('p', {}, desc)));

  app.replaceChildren(h('div', { class: 'welcome' }, h('div', { class: 'welcome-card' },
    h('div', { class: 'brand' }, h('span', { class: 'brand-logo' }, 'KUN', h('span', { class: 'smile' })), h('span', {}, '|  Learner Profile · KG1')),
    cast,
    h('h1', {}, p ? `Who is exploring with ${p.name}?` : 'Welcome to the seven worlds!'),
    h('p', { class: 'lead' }, 'A discovery journey that shows each child’s strengths — from the child, home and the classroom.'),
    profileBar,
    h('div', { class: 'who-grid' },
      who('child', '🧒', 'Child', 'Go on adventures across the seven worlds.', '#/child/map', false),
      who('home', '🏠', 'Parent', 'Share what you see at home and read the profile.', '#/adult/home/situations', true),
      who('classroom', '🏫', 'Teacher', 'Add classroom observations and see reports.', '#/adult/classroom/situations', true)),
    h('p', { class: 'footnote' }, 'DRAFT for review · progress is saved on this device. ',
      p ? h('a', { href: '#', onclick: e => { e.preventDefault(); manageProfiles(); } }, 'Manage profiles') : null))));
}

function addProfile(go, gated) {
  const input = h('input', { class: 'field', placeholder: "Child's first name", 'aria-label': "Child's first name", maxlength: 24 });
  const m = modal(h('div', {},
    charImg('kuni'), h('h2', {}, 'Who is our explorer?'),
    h('p', {}, 'Type the child’s first name (or a nickname).'),
    input,
    h('div', { class: 'dcard-actions', style: { marginTop: '16px' } },
      h('button', { class: 'btn', onclick: () => { createProfile(input.value || 'Explorer'); m.close(); if (typeof go === 'string') (gated ? grownUpGate(go) : navigate(go)); else renderWelcome(); } }, 'Start'))));
  m.el.querySelector('img').style.height = '100px';
  input.addEventListener('keydown', e => { if (e.key === 'Enter') m.el.querySelector('.btn').click(); });
}

function manageProfiles() {
  grownUpGate(null, () => {
    const m = modal(h('div', {}, h('h2', {}, 'Profiles on this device'),
      h('div', { class: 'sit-list', style: { textAlign: 'left', margin: '12px 0' } }, state.profiles.map(p => h('div', { class: 'sit-item' }, h('span', { class: 'si-t' }, h('b', {}, p.name)),
        h('button', { class: 'btn ghost small', onclick: e => { if (confirmTap(e.currentTarget, 'Tap again to delete')) { deleteProfile(p.id); m.close(); renderWelcome(); } } }, 'Delete')))),
      h('button', { class: 'btn ghost small', onclick: e => { if (confirmTap(e.currentTarget, 'Tap again to erase everything')) resetAll(); } }, 'Erase everything')));
  });
}

// Two-tap confirmation built into the page (system confirm dialogs are not available everywhere).
function confirmTap(btn, label) {
  if (btn.dataset.armed) return true;
  btn.dataset.armed = '1'; const old = btn.textContent; btn.textContent = label;
  setTimeout(() => { delete btn.dataset.armed; btn.textContent = old; }, 4000);
  return false;
}

// Simple grown-up check before parent/teacher areas.
function grownUpGate(go, cb) {
  const a = 3 + Math.floor(Math.random() * 6), b = 2 + Math.floor(Math.random() * 6);
  const ans = a + b;
  const opts = [...new Set([ans, ans + 1, ans - 2, ans + 3])].sort(() => Math.random() - .5);
  const m = modal(h('div', {}, h('h2', {}, 'Grown-ups only'),
    h('p', {}, `To continue, tap the answer: ${a} + ${b}`),
    h('div', { class: 'gate-nums' }, opts.map(n => h('button', { onclick: () => { if (n === ans) { m.close(); if (cb) cb(); else navigate(go); } else { m.el.querySelector('p').textContent = `Not quite — try again: ${a} + ${b}`; } } }, n)))));
}

// ───────── routes ─────────
route('#/', renderWelcome);
route('#/child/map', () => { if (needProfile()) return; teardownMission(); childMode(); renderMap(app); });
route('#/child/world/:domain', ({ domain }) => { if (needProfile()) return; teardownMission(); childMode(); renderWorld(app, domain); });
route('#/child/mission/:id', ({ id }) => { if (needProfile()) return; childMode(); runMission(app, id); });
route('#/child/shelf', () => { if (needProfile()) return; teardownMission(); childMode(); renderShelf(app); });
route('#/child/report/:domain', ({ domain }, q) => { if (needProfile()) return; teardownMission(); childMode(); renderChildReport(app, domain, q); });
const roleOk = r => r === 'home' || r === 'classroom';
route('#/adult/:role/situations', ({ role }) => { if (needProfile() || !roleOk(role)) return; teardownMission(); stop(); renderSituations(app, role); });
route('#/adult/:role/situation/:id', ({ role, id }) => { if (needProfile() || !roleOk(role)) return; renderSituationForm(app, role, id); });
route('#/adult/:role/card', ({ role }) => { if (needProfile() || !roleOk(role)) return; renderCardTab(app, role); });
route('#/adult/:role/reports', ({ role }) => { if (needProfile() || !roleOk(role)) return; renderReportsTab(app, role); });
route('#/adult/:role/report/:domain', ({ role, domain }) => { if (needProfile() || !roleOk(role)) return; renderAdultReport(app, role, domain); });
route('#/adult/:role/about', ({ role }) => { if (needProfile() || !roleOk(role)) return; renderAbout(app, role); });
fallback(() => navigate('#/'));

dispatch();
