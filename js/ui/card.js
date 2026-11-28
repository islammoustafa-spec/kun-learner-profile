// Character / Attribute Discovery Card shown after EVERY completed mission.
import { h, confetti } from './dom.js';
import { say, sfx } from '../audio.js';

const CARD_COLORS = {
  lexi: ['#FFE9A8', '#F7B733'], novi: ['#FFF1B8', '#F6C23E'], kuni: ['#E3D4FF', '#9C7BE0'],
  wiki: ['#EDE7FF', '#B9A3E8'], lumi: ['#FFF6C2', '#F2D04B'], betti: ['#FFE0BD', '#F4A04A'],
};

// How each character "loves" its attribute — used when the card introduces a character
// without claiming the attribute about the child (Explored / Clue modes).
export const CHAR_LOVES = {
  initiator: 'loves trying new things',
  persistent: 'keeps going, even when it is tricky',
  resourceful: 'tries first, then asks for help',
  organised: 'loves following the steps in order',
  curious: 'loves exploring favourite things',
  thinker: 'uses what they know to work things out',
  communicator: 'loves telling ideas so friends understand',
  innovator: 'loves making brand-new ideas',
  reflective: 'notices when something goes wrong and tries a new way',
  independent: 'loves choosing and starting on their own',
  cooperative: 'loves sharing and playing with friends',
  caring: 'loves helping friends who need it',
};

/**
 * @param card result of engine.recordMission
 * @returns Promise<'next'|'world'>
 */
export function showDiscoveryCard(card, { hasNext = true } = {}) {
  return new Promise(resolve => {
    const { mode, attribute: A, character: C, reflect } = card;
    const [c1, c2] = CARD_COLORS[C.id] || CARD_COLORS.kuni;
    const kicker = { discovered: '✨ New discovery!', again: '🌟 You did it again!', clue: '🔍 You found a clue!', explored: '🗺️ Adventure card' }[mode];
    const mainLine = (mode === 'discovered' || mode === 'again')
      ? `${A.icon} ${A.badge}`
      : `${C.name} ${CHAR_LOVES[A.id]}!`;
    const sub = mode === 'clue' ? `Keep exploring — ${C.name} wants to see more!` : '';

    const overlay = h('div', { class: 'card-overlay', role: 'dialog', 'aria-label': 'Discovery card' },
      h('div', { class: 'dcard', style: { '--c1': c1, '--c2': c2, '--banner': c2 } },
        h('div', { class: 'dcard-top' },
          h('div', { class: 'rays' }),
          h('div', { class: 'dcard-kicker' }, kicker),
          h('div', {}, h('img', { src: C.img, alt: C.name, draggable: 'false' })),
        ),
        h('div', { class: 'dcard-name' }, A.name),
        h('div', { class: 'dcard-body' },
          h('div', { class: 'char-name' }, `${C.name} · ${C.role}`),
          h('div', { class: 'reflect' }, reflect),
          h('div', { class: 'badge-line' }, mainLine),
          sub ? h('div', { class: 'reflect', style: { marginTop: '4px' } }, sub) : null,
          h('div', { class: 'dcard-actions' },
            hasNext ? h('button', { class: 'btn yellow big', onclick: () => done('next') }, 'Next adventure ➜') : null,
            h('button', { class: 'btn white', onclick: () => done('world') }, '🏡 Back to the world'),
          ),
        ),
      ),
    );
    document.getElementById('overlay-root').append(overlay);
    overlay.querySelector('.btn')?.focus();
    if (mode === 'discovered') { confetti(90); sfx.fanfare(); } else { sfx.sparkle(); if (mode !== 'explored') confetti(40); }

    const spoken = {
      discovered: `${reflect} You found a new badge! ${A.badge}`,
      again: `${reflect} ${C.name} is cheering for you! ${A.badge}`,
      clue: `${reflect} You found a clue! ${C.name} ${CHAR_LOVES[A.id]}. Keep exploring!`,
      explored: `${reflect} Meet ${C.name}! ${C.name} ${CHAR_LOVES[A.id]}.`,
    }[mode];
    setTimeout(() => say(spoken, `card-${mode}-${A.id}`), 500);

    function done(v) { overlay.remove(); resolve(v); }
  });
}
