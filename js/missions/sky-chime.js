// World 1 · Motivation & Confidence — "The Sky Chime" (Initiator).
// Observes whether the child chooses, on their own, to uncover and try a brand-new thing.
// Both options are offered with equal, neutral wording — no push toward the new one.

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="sky1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7B5BD6"/><stop offset=".45" stop-color="#FF9E7A"/><stop offset="1" stop-color="#FFD58A"/></linearGradient>
    <radialGradient id="sun1" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF7C2"/><stop offset=".6" stop-color="#FFD25E"/><stop offset="1" stop-color="#FFB347" stop-opacity="0"/></radialGradient>
    <linearGradient id="rock1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9C8DB8"/><stop offset="1" stop-color="#6E5E8C"/></linearGradient>
    <linearGradient id="grass1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FD86B"/><stop offset="1" stop-color="#5DAA4A"/></linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#sky1)"/>
  <circle cx="800" cy="430" r="300" fill="url(#sun1)"/>
  <g fill="#fff" opacity=".85"><ellipse cx="260" cy="170" rx="110" ry="34"/><ellipse cx="330" cy="150" rx="70" ry="40"/><ellipse cx="1300" cy="220" rx="130" ry="36"/><ellipse cx="1380" cy="196" rx="80" ry="44"/></g>
  <path d="M0 620 L220 430 L380 540 L560 380 L760 560 L980 400 L1180 560 L1380 420 L1600 600 L1600 900 L0 900Z" fill="#8E7BB8" opacity=".55"/>
  <path d="M0 700 L300 520 L520 640 L800 470 L1100 650 L1350 540 L1600 690 L1600 900 L0 900Z" fill="url(#rock1)"/>
  <path d="M120 900 C200 700 420 640 800 640 C1180 640 1400 700 1480 900Z" fill="url(#grass1)"/>
  <path d="M260 770 q20 -30 40 0 M1240 760 q20 -30 40 0 M640 700 q14 -22 28 0 M980 700 q14 -22 28 0" stroke="#4E9440" stroke-width="6" fill="none" stroke-linecap="round"/>
  <g transform="translate(800 470)"><rect x="-6" y="0" width="12" height="190" rx="6" fill="#8A5A2B"/><path d="M6 6 L120 34 L6 66Z" fill="#7B3FC4"/><path d="M52 24 l7 14 15 2 -11 10 3 15 -14 -7 -14 7 3 -15 -11 -10 15 -2z" fill="#FFD43B"/></g>
  <g fill="#F6A6C1"><circle cx="330" cy="800" r="9"/><circle cx="350" cy="812" r="7"/><circle cx="1300" cy="800" r="9"/><circle cx="1280" cy="812" r="7"/></g>
</svg>`;

const DRUM = `
<svg viewBox="0 0 200 200" width="100%" height="100%" aria-hidden="true">
  <ellipse cx="100" cy="180" rx="78" ry="12" fill="rgba(0,0,0,.18)"/>
  <path d="M30 70 L30 150 Q100 185 170 150 L170 70Z" fill="#E4572E"/>
  <path d="M30 70 L30 150 Q100 185 170 150 L170 70" fill="none" stroke="#B53A1A" stroke-width="5"/>
  <path d="M30 90 L70 160 M70 85 L110 168 M110 85 L150 165 M150 85 L170 120 M30 120 L50 155" stroke="#FFD43B" stroke-width="6" stroke-linecap="round"/>
  <ellipse cx="100" cy="70" rx="70" ry="24" fill="#FFF3DC" stroke="#B53A1A" stroke-width="5"/>
</svg>`;

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.style.background = 'linear-gradient(#7B5BD6, #FFD58A)';
    const box = h('div', { class: 'scene-box' });
    box.append(svg(BG));
    stage.append(box);

    const lexi = ctx.char('lexi', 'bob');
    Object.assign(lexi.style, { left: '6%', top: '8%', height: '20%' });
    box.append(lexi);

    // Familiar thing: KUNI's summit drum
    let drumTaps = 0, uncovered = false, chimeTaps = 0, acted = false;
    const drum = h('button', { class: 'abs drum tap-target', 'aria-label': "KUNI's drum", style: { left: '17%', top: '55%', width: '17%', height: '30%' } });
    drum.innerHTML = DRUM;
    drum.addEventListener('click', () => {
      drumTaps++; acted = true; sfx.drum();
      drum.classList.remove('boom'); void drum.offsetWidth; drum.classList.add('boom');
      burst(drum, '🥁');
      maybeFinish();
    });
    box.append(drum);

    // New thing: the sky chime under a cloth
    const chime = h('div', { class: 'abs', style: { left: '63%', top: '34%', width: '22%', height: '48%' } });
    const frame = svg(`<svg viewBox="0 0 220 300" width="100%" height="100%" style="position:absolute;inset:0" aria-hidden="true">
      <rect x="20" y="10" width="180" height="16" rx="8" fill="#8A5A2B"/><rect x="28" y="26" width="12" height="270" rx="6" fill="#8A5A2B"/><rect x="180" y="26" width="12" height="270" rx="6" fill="#8A5A2B"/>
      <ellipse cx="110" cy="296" rx="100" ry="8" fill="rgba(0,0,0,.18)"/></svg>`);
    chime.append(frame);
    const colors = ['#FF6B6B', '#FFA94D', '#FFD43B', '#69DB7C', '#4DABF7', '#9775FA'];
    const bars = colors.map((c, i) => {
      const b = h('button', { class: 'chime-bar', 'aria-label': `Chime ${i + 1}`, disabled: true,
        style: { left: `${22 + i * 10.2}%`, width: '8%', height: `${70 - i * 6}%`, top: '8%', background: `linear-gradient(90deg, ${c}, ${c}cc)` } });
      b.addEventListener('click', () => {
        if (!uncovered) return;
        chimeTaps++; acted = true; sfx.chime(i);
        b.classList.remove('ring'); void b.offsetWidth; b.classList.add('ring');
        burst(b, ['✨', '🎵', '⭐'][i % 3]);
        maybeFinish();
      });
      chime.append(b);
      return b;
    });
    const cloth = h('button', { class: 'cloth', 'aria-label': 'Something new under a cloth', style: { left: '-6%', top: '-4%', width: '112%', height: '100%' } });
    cloth.innerHTML = `<svg viewBox="0 0 240 300" width="100%" height="100%" aria-hidden="true">
      <path d="M20 20 Q120 -10 220 20 L236 290 Q180 270 150 292 Q110 270 80 292 Q40 272 4 290Z" fill="#7B3FC4"/>
      <path d="M20 20 Q120 -10 220 20 L236 290 Q180 270 150 292 Q110 270 80 292 Q40 272 4 290Z" fill="none" stroke="#5B2D91" stroke-width="6"/>
      <g fill="#FFD43B"><path d="M70 90 l6 12 13 2 -9 9 2 13 -12 -6 -12 6 2 -13 -9 -9 13 -2z"/><path d="M160 150 l5 10 11 2 -8 7 2 11 -10 -5 -10 5 2 -11 -8 -7 11 -2z"/><circle cx="120" cy="210" r="7"/><circle cx="60" cy="200" r="5"/><circle cx="180" cy="80" r="6"/></g>
      <text x="120" y="140" text-anchor="middle" font-family="Baloo 2, sans-serif" font-size="70" font-weight="800" fill="#FFE7A0">?</text></svg>`;
    cloth.classList.add('pulse');
    chime.append(cloth);
    box.append(chime);

    const uncover = () => {
      if (uncovered) return;
      uncovered = true; acted = true;
      cloth.classList.remove('pulse'); cloth.classList.add('off');
      sfx.whoosh(); setTimeout(() => sfx.sparkle(), 300);
      bars.forEach(b => (b.disabled = false));
      burst(chime, '🌟');
      later(() => say('Ooh, a sky chime! Tap the bars to make music.', 'ini-chime'), 700);
      maybeFinish();
    };
    cloth.addEventListener('click', uncover);
    // a pull/swipe on the cloth also uncovers it
    let down = null;
    cloth.addEventListener('pointerdown', e => { down = [e.clientX, e.clientY]; });
    cloth.addEventListener('pointermove', e => { if (down && Math.hypot(e.clientX - down[0], e.clientY - down[1]) > 30) { down = null; uncover(); } });
    cloth.addEventListener('pointerup', () => { down = null; });

    function burst(el, emo) {
      const r = el.getBoundingClientRect(), br = box.getBoundingClientRect();
      const s = h('div', { class: 'sparkle-burst', style: { left: (r.left - br.left + r.width / 2 - 16) + 'px', top: (r.top - br.top + 10) + 'px' } }, emo);
      box.append(s); setTimeout(() => s.remove(), 900);
    }

    let finishShown = false;
    function maybeFinish() {
      if (finishShown) return;
      if (drumTaps + chimeTaps + (uncovered ? 1 : 0) >= 4) {
        finishShown = true;
        later(() => ctx.showFinish("I'm finished ✓", finish), 1500);
      }
    }
    function finish() {
      if (uncovered) ctx.done('tried_new', { drumTaps, chimeTaps });
      else if (drumTaps > 0) ctx.done('familiar_only', { drumTaps });
      else ctx.done('idle', {});
    }

    // Gentle, neutral reminders if nothing happens (never pushes one choice)
    let reminders = 0;
    ctx.idle(22000, function remind() {
      reminders++;
      if (reminders === 1) say('You can play the drum, or peek under the cloth. Anything you like!', 'ini-remind');
      else if (!finishShown) { finishShown = true; ctx.showFinish("I'm finished ✓", finish); }
      ctx.idle(22000, remind);
    });

    (async () => {
      await wait(500);
      await say(`Good morning, ${ctx.childName}! The sun is coming up on the summit.`, 'ini-1');
      lexi.style.left = '38%'; lexi.style.top = '14%';
      await say("Here is KUNI's drum. And over here, something new is hiding under a cloth.", 'ini-2');
      await say('You can play with anything you like!', 'ini-3');
    })();
  },
};
