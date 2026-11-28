// Runs one child mission: builds the stage, loads the mission module, captures the outcome,
// records evidence, then shows the Discovery Card.
import { h, svg, charImg, draggable, wait, modal } from './dom.js';
import { say, sfx, stop, repeatLast } from '../audio.js';
import { missionById, missionsFor } from '../data/missions.js';
import { recordMission, saveResume, data, state, activeProfile, setSetting, domainProgress } from '../engine.js';
import { showDiscoveryCard } from './card.js';
import { navigate } from '../router.js';

let cleanupFns = [];

export function teardownMission() {
  cleanupFns.forEach(f => { try { f(); } catch (e) { /* ignore */ } });
  cleanupFns = [];
  stop();
}

export async function runMission(app, missionId) {
  teardownMission();
  const m = missionById(missionId);
  if (!m) return navigate('#/child/map');
  const pid = state.active;
  saveResume(pid, m.id, null);

  const stage = h('div', { class: `stage scene-${m.scene}` });
  const muteBtn = h('button', { class: 'icon-btn sm', 'aria-label': 'Sound on or off', onclick: () => { setSetting('muted', !state.settings.muted); muteBtn.textContent = state.settings.muted ? '🔇' : '🔈'; if (state.settings.muted) stop(); } }, state.settings.muted ? '🔇' : '🔈');
  const top = h('div', { class: 'topbar' },
    h('button', { class: 'icon-btn', 'aria-label': 'Continue later', title: 'Continue later', onclick: () => { teardownMission(); navigate(`#/child/world/${m.domain}`); } }, '🏡'),
    h('div', { class: 'title-pill' }, `${m.icon} ${m.title}`),
    h('div', { class: 'spacer' }),
    h('button', { class: 'icon-btn', 'aria-label': 'Hear it again', title: 'Hear it again', onclick: () => repeatLast() }, '🔊'),
    muteBtn,
  );
  app.replaceChildren(h('div', { class: 'mission-screen' }, stage, top, h('div', { class: 'rotate-hint', 'aria-hidden': 'true' }, '📱↻ Turn sideways to play')));

  let finished = false;
  const timers = new Set();
  const signal = { aborted: false };
  cleanupFns.push(() => { signal.aborted = true; timers.forEach(t => clearTimeout(t)); timers.clear(); });

  let idleTimer = null, idleFn = null, idleMs = 0;
  const resetIdle = () => { if (idleTimer) clearTimeout(idleTimer); if (idleFn) idleTimer = setTimeout(() => { if (!signal.aborted) idleFn(); }, idleMs); };
  stage.addEventListener('pointerdown', resetIdle);
  cleanupFns.push(() => idleTimer && clearTimeout(idleTimer));

  const ctx = {
    mission: m,
    childName: activeProfile()?.name || 'friend',
    signal,
    h, svg, draggable, sfx,
    char: (id, cls = '') => charImg(id, 'char ' + cls),
    say: (text, id) => (signal.aborted ? Promise.resolve() : say(text, id)),
    wait: ms => new Promise(r => { const t = setTimeout(r, ms); timers.add(t); }),
    later: (fn, ms) => { const t = setTimeout(() => { timers.delete(t); if (!signal.aborted) fn(); }, ms); timers.add(t); return t; },
    idle: (ms, fn) => { idleMs = ms; idleFn = fn; resetIdle(); },
    onCleanup: fn => cleanupFns.push(fn),
    /** Shows the gentle "I'm finished" button; when tapped calls cb (or resolves). */
    showFinish: (label = "I'm finished ✓", cb) => {
      if (stage.querySelector('.finish-btn')) return;
      const b = h('button', { class: 'btn yellow finish-btn', onclick: () => { b.remove(); cb && cb(); } }, label);
      stage.append(b);
    },
    done: async (outcomeKey, details = {}) => {
      if (finished || signal.aborted) return;
      finished = true;
      idleFn = null;
      await wait(400);
      stop();
      const card = recordMission(pid, m.id, outcomeKey, details);
      const domainMissions = missionsFor(m.domain);
      const d = data(pid);
      const nextMission = domainMissions.find(x => !d.missions[x.id]);
      const choice = await showDiscoveryCard(card, { hasNext: true });
      teardownMission();
      const prog = domainProgress(pid, m.domain);
      // KUNI suggests a break after every two situations
      if (d.childSessionCount % 2 === 0) { const r = await kuniBreak(); if (r === 'stop') return; }
      if (choice === 'next' && nextMission) return navigate(`#/child/mission/${nextMission.id}`);
      if (choice === 'next' && !nextMission) return navigate(prog.child.complete ? `#/child/report/${m.domain}?fresh=1` : `#/child/map`);
      navigate(`#/child/world/${m.domain}`);
    },
  };

  try {
    const mod = await import(`../missions/${m.module}.js`);
    if (signal.aborted) return;
    const cleanup = await mod.default.mount(stage, ctx);
    if (typeof cleanup === 'function') cleanupFns.push(cleanup);
  } catch (err) {
    console.error(err);
    stage.append(h('div', { class: 'modal', style: { margin: '20vh auto' } }, h('h2', {}, 'This adventure is still being built'), h('p', {}, String(err.message || err))));
  }
}

function kuniBreak() {
  return new Promise(resolve => {
    const m = modal(h('div', { class: 'break-scene' },
      charImg('kuni'),
      h('h2', {}, 'Time for a little break?'),
      h('p', { style: { fontWeight: 700, fontSize: '1.1rem' } }, 'You did two adventures! Stretch, wiggle, and have a drink of water.'),
      h('div', { class: 'dcard-actions' },
        h('button', { class: 'btn yellow', onclick: () => { m.close(); resolve(); } }, 'Keep exploring'),
        h('button', { class: 'btn white', onclick: () => { m.close(); stop(); navigate('#/'); resolve('stop'); } }, '💤 Take a break'),
      )), { dismissable: false });
    say('You did two adventures! Do you want to take a little break? Stretch, wiggle, and have a drink of water.', 'kuni-break');
  });
}
