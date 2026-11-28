// Child-facing screens: World Map, World hubs, Badge Shelf, Child Domain Report.
import { h, charImg, confetti, modal } from './dom.js';
import { say, sfx, stop } from '../audio.js';
import { DOMAINS, ATTRIBUTES, CHARACTERS, domainById } from '../data/framework.js';
import { MISSIONS, missionsFor, missionById } from '../data/missions.js';
import { state, data, activeProfile, domainProgress, overallChildProgress, appearedAttributes,
         unannouncedShelf, markShelfAnnounced, setSetting } from '../engine.js';
import { navigate } from '../router.js';
import { CHAR_LOVES } from './card.js';

const BADGE_COLORS = { lexi: ['#FFE9A8', '#F7B733'], novi: ['#FFF1B8', '#F6C23E'], kuni: ['#E3D4FF', '#9C7BE0'], wiki: ['#EDE7FF', '#B9A3E8'], lumi: ['#FFF6C2', '#F2D04B'], betti: ['#FFE0BD', '#F4A04A'] };

function topbar(title, back = '#/child/map', extra = []) {
  const muteBtn = h('button', { class: 'icon-btn sm', 'aria-label': 'Sound on or off', onclick: () => { setSetting('muted', !state.settings.muted); muteBtn.textContent = state.settings.muted ? '🔇' : '🔈'; if (state.settings.muted) stop(); } }, state.settings.muted ? '🔇' : '🔈');
  return h('div', { class: 'topbar' },
    back ? h('button', { class: 'icon-btn', 'aria-label': 'Back', onclick: () => { stop(); navigate(back); } }, back === '#/' ? '👋' : '🗺️') : null,
    title ? h('div', { class: 'title-pill' }, title) : null,
    h('div', { class: 'spacer' }), ...extra, muteBtn);
}

function badgeEl(attrId, i = 0) {
  const A = ATTRIBUTES[attrId], C = CHARACTERS[A.character];
  const [c1, c2] = BADGE_COLORS[C.id];
  return h('button', { class: 'badge', style: { animationDelay: i * 0.08 + 's' }, 'aria-label': `${A.name}: ${A.badge}`,
    onclick: () => { sfx.sparkle(); say(`${A.name}! ${A.badge}`, `badge-${A.id}`); } },
    h('div', { class: 'medal', style: { '--c1': c1, '--c2': c2 } }, h('img', { src: C.img, alt: '' }), h('span', { class: 'em' }, A.icon)),
    h('b', {}, A.name), h('span', {}, A.badge));
}

// ───────── World Map ─────────
export function renderMap(app) {
  const pid = state.active;
  const name = activeProfile()?.name || 'friend';
  const d = data(pid);
  const prog = overallChildProgress(pid);
  const wrap = h('div', { class: 'map-wrap' }, h('img', { class: 'map', src: 'assets/world-map.webp', alt: 'The seven worlds map' }));
  const suggested = DOMAINS.find(dm => dm.status === 'active' && !domainProgress(pid, dm.id).child.complete);

  for (const dm of DOMAINS) {
    const p = domainProgress(pid, dm.id);
    const hs = dm.hotspot;
    const hot = h('button', {
      class: 'hotspot' + (dm.status !== 'active' ? ' on-hold' : ''),
      style: { left: hs.x + '%', top: hs.y + '%', width: hs.w + '%', height: hs.h + '%' },
      'aria-label': `World ${dm.num}: ${dm.name}${dm.status !== 'active' ? ' (on hold)' : ''}`,
      onclick: () => {
        sfx.tap();
        if (dm.status !== 'active') { say('This island is still getting ready. Let\'s explore another one!', 'onhold-child'); return; }
        navigate(`#/child/world/${dm.id}`);
      },
    });
    wrap.append(hot);
    if (dm.status === 'active') {
      const badge = h('div', { class: 'map-badge', style: { left: dm.label.x + '%', top: (dm.label.y + 5.5) + '%' } });
      const ms = p.child;
      const stars = Array.from({ length: ms.total }, (_, i) => h('span', { class: 'dot' + (i < ms.done ? ' done' : '') }, i < ms.done ? '★' : '☆'));
      badge.append(...stars);
      if (p.child.complete) badge.append(h('span', { class: 'dot report' }, '🏅'));
      wrap.append(badge);
      if (suggested && suggested.id === dm.id) wrap.append(h('div', { class: 'map-glow', style: { left: (dm.label.x - 8) + '%', top: dm.label.y + '%' } }));
    }
  }

  const dock = h('div', { class: 'map-dock' });
  if (d.resume?.missionId) {
    const rm = missionById(d.resume.missionId);
    if (rm && !d.missions[rm.id]) dock.append(h('button', { class: 'btn yellow', onclick: () => navigate(`#/child/mission/${rm.id}`) }, `▶ Continue: ${rm.title}`));
  }
  dock.append(h('button', { class: 'btn white', onclick: () => navigate('#/child/shelf') }, '🏅 My badges'));

  const screen = h('div', { class: 'map-screen' }, h('div', { class: 'map-bg' }), wrap, dock, h('div', { class: 'rotate-hint', 'aria-hidden': 'true' }, '📱↻ Turn sideways for a bigger map'),
    topbar(null, '#/', [h('div', { class: 'stars-pill', 'aria-label': `${prog.done} adventures done` }, `⭐ ${prog.done}`), h('div', { class: 'title-pill' }, `Hi, ${name}!`)]));
  app.replaceChildren(screen);
  document.body.classList.add('map-mode');

  // End-of-session announcement of new badges (KUNI's voice)
  const fresh = unannouncedShelf(pid);
  if (fresh.length) {
    setTimeout(() => announceBadges(fresh), 400);
  } else {
    const intro = prog.done === 0
      ? `Hi ${name}! Welcome to the seven worlds. Tap an island to start an adventure!`
      : `Welcome back, ${name}! Where do you want to go next? Tap an island!`;
    setTimeout(() => say(intro, prog.done === 0 ? 'map-intro' : 'map-back'), 300);
  }
}

function announceBadges(attrs) {
  confetti(60); sfx.fanfare();
  const m = modal(h('div', {},
    charImg('kuni', '', 'KUNI'),
    h('h2', {}, 'New badges on your shelf!'),
    h('div', { class: 'discover-row', style: { margin: '10px 0 18px' } }, attrs.map((a, i) => badgeEl(a, i))),
    h('button', { class: 'btn yellow', onclick: () => { m.close(); } }, 'Yay!')), { onClose: () => markShelfAnnounced() });
  m.el.querySelector('img').style.height = '110px';
  const names = attrs.map(a => ATTRIBUTES[a].badge).join(' ');
  say(`Look! New badges for your shelf! ${names}`, 'kuni-announce');
  markShelfAnnounced();
}

// ───────── World hub ─────────
export function renderWorld(app, domainId) {
  const dm = domainById(domainId);
  if (!dm) return navigate('#/child/map');
  const pid = state.active;
  const d = data(pid);
  const hero = h('div', { class: 'world-hero', style: { backgroundPosition: dm.crop } },
    h('div', { class: 'wh-text' }, h('span', { class: 'wh-num' }, dm.num), h('h1', {}, dm.world), h('span', { class: 'wh-domain' }, dm.name)));

  if (dm.status !== 'active') {
    app.replaceChildren(h('div', { class: 'world', style: { background: `linear-gradient(${dm.palette[0]}, #fff)` } }, hero,
      h('div', { class: 'world-body on-hold-scene' }, h('div', { class: 'stone' }, '🪷'),
        h('h2', { style: { color: 'var(--purple)', fontSize: '2rem' } }, 'This island is still getting ready!'),
        h('p', { style: { fontWeight: 700, fontSize: '1.15rem', color: 'var(--ink-2)' } }, 'The lily pond is resting for now. Let\'s explore another world!'),
        h('button', { class: 'btn yellow big', onclick: () => navigate('#/child/map') }, '🗺️ Back to the map')),
      topbar(dm.world)));
    say('This island is still getting ready. Let\'s explore another world!', 'onhold-child');
    return;
  }

  const ms = missionsFor(domainId);
  const p = domainProgress(pid, domainId);
  const guide = { motivation: 'lexi', habits: 'wiki', interests: 'lexi', capabilities: 'lumi', conditions: 'lexi', interaction: 'betti' }[domainId] || 'kuni';
  const tiles = ms.map((m, i) => {
    const done = !!d.missions[m.id];
    return h('button', { class: 'mission-tile' + (done ? ' done' : ''), onclick: () => { sfx.tap(); navigate(`#/child/mission/${m.id}`); } },
      h('div', { class: 'mt-art', style: { background: `linear-gradient(135deg, ${dm.palette[0]}, ${dm.palette[1]})` } }, h('span', { 'aria-hidden': 'true' }, m.icon)),
      h('span', { class: 'mt-state' }, done ? '★ Done — play again' : `Adventure ${i + 1}`),
      h('div', { class: 'mt-body' }, h('h3', {}, m.title), h('p', {}, m.subtitle)));
  });
  const actions = h('div', { class: 'world-actions' });
  if (p.child.complete) actions.append(h('button', { class: 'btn yellow big', onclick: () => navigate(`#/child/report/${domainId}`) }, '🏅 My world discoveries'));
  actions.append(h('button', { class: 'btn white', onclick: () => navigate('#/child/map') }, '🗺️ Back to the map'));

  app.replaceChildren(h('div', { class: 'world', style: { background: `linear-gradient(180deg, ${dm.palette[0]}55, #fff 60%)` } },
    hero,
    h('div', { class: 'world-body' },
      h('div', { class: 'world-story' }, charImg(guide), h('p', {}, dm.story)),
      h('div', { class: 'mission-path' }, tiles), actions),
    topbar(dm.world)));
  const next = ms.find(m => !d.missions[m.id]);
  say(p.child.complete ? `You finished every adventure in ${dm.world}! Tap My world discoveries to see what you found.` : `${dm.story} ${next ? 'Tap an adventure to start!' : ''}`, `world-${domainId}`);
}

// ───────── Shelf ─────────
export function renderShelf(app) {
  const pid = state.active;
  const name = activeProfile()?.name || 'friend';
  const d = data(pid);
  const attrs = Object.keys(d.shelf).sort((a, b) => d.shelf[b].localeCompare(d.shelf[a]));
  const rows = [];
  for (let i = 0; i < attrs.length; i += 4) rows.push(h('div', { class: 'shelf-row' }, attrs.slice(i, i + 4).map((a, j) => badgeEl(a, i + j))));
  app.replaceChildren(h('div', { class: 'shelf-screen' },
    h('div', { class: 'shelf-wrap' },
      h('div', { class: 'shelf-head' }, charImg('kuni'), h('h1', {}, `${name}'s badge shelf`)),
      attrs.length ? rows : h('div', { class: 'empty-shelf' }, h('div', { class: 'shelf-row' }), 'Your shelf is ready for badges! Go on adventures to find them.'),
      attrs.length ? h('p', { class: 'empty-shelf' }, 'Tap a badge to hear it. More adventures are waiting!') : null),
    topbar('🏅 My badges')));
  say(attrs.length ? `Here is your badge shelf, ${name}! Tap a badge to hear it.` : 'Your shelf is ready for badges! Go on adventures to find them.', 'shelf');
}

// ───────── Child Domain Report ─────────
export function renderChildReport(app, domainId, query = {}) {
  const dm = domainById(domainId);
  const pid = state.active;
  const name = activeProfile()?.name || 'friend';
  const d = data(pid);
  const ms = missionsFor(domainId);
  const found = appearedAttributes(pid, domainId).map(a => a.attr);
  const met = [...new Set(ms.map(m => ATTRIBUTES[m.focus].character))];

  const stamps = ms.filter(m => d.missions[m.id]).map((m, i) => h('div', { class: 'stamp', style: { animationDelay: i * 0.1 + 's' } }, h('div', { class: 'st' }, m.icon), h('b', {}, m.title)));
  app.replaceChildren(h('div', { class: 'creport' },
    h('div', { class: 'creport-wrap' },
      h('div', { class: 'world-hero', style: { backgroundPosition: dm.crop, height: '200px', borderRadius: '30px' } },
        h('div', { class: 'wh-text' }, h('span', { class: 'wh-num' }, dm.num), h('h1', {}, dm.world))),
      h('h1', { style: { marginTop: '20px' } }, `${name}'s ${dm.world} discoveries!`),
      h('p', { style: { fontWeight: 800, color: 'var(--ink-2)', fontSize: '1.15rem' } }, 'Adventures you went on:'),
      h('div', { class: 'stamp-row' }, stamps),
      found.length ? h('div', {},
        h('p', { style: { fontWeight: 800, color: 'var(--ink-2)', fontSize: '1.15rem' } }, 'Badges you found here:'),
        h('div', { class: 'discover-row' }, found.map((a, i) => badgeEl(a, i)))) : null,
      h('p', { style: { fontWeight: 800, color: 'var(--ink-2)', fontSize: '1.15rem', marginTop: '26px' } }, 'Friends you met:'),
      h('div', { class: 'discover-row' }, met.map(c => h('button', { class: 'badge', onclick: () => { const attr = ms.find(m => ATTRIBUTES[m.focus].character === c).focus; say(`${CHARACTERS[c].name} ${CHAR_LOVES[attr]}!`); } },
        h('div', { class: 'medal', style: { '--c1': BADGE_COLORS[c][0], '--c2': BADGE_COLORS[c][1] } }, h('img', { src: CHARACTERS[c].img, alt: '' })), h('b', {}, CHARACTERS[c].name)))),
      h('div', { class: 'world-actions' },
        h('button', { class: 'btn yellow big', onclick: () => navigate('#/child/map') }, '🗺️ Explore another world'),
        h('button', { class: 'btn white', onclick: () => navigate('#/child/shelf') }, '🏅 My badges'))),
    topbar(`🏅 ${dm.world}`, `#/child/world/${domainId}`)));
  if (query.fresh) { confetti(80); sfx.fanfare(); }
  const badgeText = found.length ? `${found.length === 1 ? 'You found a badge!' : 'You found badges!'} ${found.map(a => ATTRIBUTES[a].badge).join(' ')}` : '';
  say(`Hooray, ${name}! You explored ${dm.world}! ${badgeText} Tap a friend or a badge to hear more.`, `creport-${domainId}`);
}
