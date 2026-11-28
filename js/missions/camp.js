// World 6 · Learning Conditions & Access — "Camp Free Time" (Independent + support info).
// Observes whether the child chooses an activity and starts it on their own.
//   started an activity before "Show me first"  → Independent
//   used "Show me first" before starting        → support: "An example before starting helps"
//   nothing started                             → no observation

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="cp-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFC778"/><stop offset=".55" stop-color="#FFE3A3"/><stop offset="1" stop-color="#FFF3D1"/></linearGradient>
    <radialGradient id="cp-sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF8D6"/><stop offset=".55" stop-color="#FFD66B"/><stop offset="1" stop-color="#FFB547" stop-opacity="0"/></radialGradient>
    <linearGradient id="cp-ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9BCB62"/><stop offset="1" stop-color="#5E9E45"/></linearGradient>
    <linearGradient id="cp-tent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F6D9A0"/><stop offset=".5" stop-color="#EBC27E"/><stop offset="1" stop-color="#D9A75E"/></linearGradient>
    <radialGradient id="cp-sand" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="#FBE7B8"/><stop offset="1" stop-color="#E9C98A"/></radialGradient>
    <linearGradient id="cp-trunk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6A3F22"/><stop offset=".5" stop-color="#94603A"/><stop offset="1" stop-color="#5E361C"/></linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#cp-sky)"/>
  <circle cx="1240" cy="200" r="190" fill="url(#cp-sun)"/>
  <g fill="#fff" opacity=".75"><ellipse cx="300" cy="110" rx="110" ry="30"/><ellipse cx="370" cy="92" rx="70" ry="36"/></g>
  <path d="M0 480 Q260 380 520 460 T1040 440 T1600 470 V900 H0Z" fill="#A8C77A" opacity=".7"/>
  <g fill="#4F8A4B" opacity=".75">
    <path d="M80 470 l50 -150 50 150z"/><path d="M180 480 l40 -120 40 120z"/><path d="M1320 470 l45 -140 45 140z"/><path d="M1430 480 l55 -170 55 170z"/><path d="M1520 470 l40 -120 40 120z"/>
  </g>
  <path d="M0 560 Q400 500 800 540 T1600 540 V900 H0Z" fill="url(#cp-ground)"/>
  <!-- trees holding the lantern rope -->
  <rect x="525" y="140" width="34" height="440" rx="10" fill="url(#cp-trunk)"/>
  <rect x="1142" y="140" width="34" height="440" rx="10" fill="url(#cp-trunk)"/>
  <g fill="#3E7B4F"><ellipse cx="542" cy="120" rx="120" ry="90"/><ellipse cx="1160" cy="120" rx="120" ry="90"/></g>
  <g fill="#4F9A5C"><ellipse cx="500" cy="90" rx="70" ry="60"/><ellipse cx="1200" cy="90" rx="70" ry="60"/></g>
  <path d="M560 170 Q850 300 1140 170" stroke="#7A4B2A" stroke-width="5" fill="none"/>
  <!-- tent -->
  <path d="M40 640 L240 300 L470 640Z" fill="url(#cp-tent)" stroke="#B9873F" stroke-width="6" stroke-linejoin="round"/>
  <path d="M240 300 L200 640 L300 640Z" fill="#7A5130"/>
  <path d="M240 300 L180 640" stroke="#B9873F" stroke-width="5"/>
  <line x1="240" y1="300" x2="240" y2="270" stroke="#7A4B2A" stroke-width="8" stroke-linecap="round"/>
  <path d="M244 272 L300 286 L244 300Z" fill="#7B3FC4"/>
  <!-- sand patch for pebble art -->
  <ellipse cx="330" cy="760" rx="250" ry="100" fill="url(#cp-sand)"/>
  <!-- path to dig spot -->
  <path d="M900 900 Q980 760 1200 700 T1450 620" stroke="#E9C98A" stroke-width="70" fill="none" stroke-linecap="round" opacity=".8"/>
  <!-- flowers & grass -->
  <g fill="#F6A6C1"><circle cx="640" cy="640" r="9"/><circle cx="660" cy="650" r="7"/><circle cx="1500" cy="780" r="9"/><circle cx="1480" cy="792" r="7"/></g>
  <g fill="#FFD43B"><circle cx="760" cy="860" r="8"/><circle cx="1050" cy="600" r="7"/></g>
  <path d="M600 820 q12 -24 24 0 M1300 850 q12 -24 24 0 M820 640 q10 -20 20 0" stroke="#4E8A3C" stroke-width="5" fill="none" stroke-linecap="round"/>
  <!-- backpack -->
  <g transform="translate(470 600)"><rect x="0" y="0" width="80" height="90" rx="20" fill="#F2A541"/><rect x="14" y="40" width="52" height="34" rx="8" fill="#E08E2B"/><path d="M20 0 Q40 -26 60 0" stroke="#B66E1C" stroke-width="7" fill="none"/></g>
</svg>`;

const STYLE = `
.cp .lantern { position:absolute; width:6.2%; aspect-ratio: 3 / 4; transform: translateX(-50%); transform-origin: top center; animation: sway 3s ease-in-out infinite; }
.cp .lantern svg { width:100%; height:100%; display:block; overflow: visible; }
.cp .lantern .body { fill:#C9B8E8; transition: fill .4s; }
.cp .lantern .glow { opacity:0; transition: opacity .4s; }
.cp .lantern.lit .body { fill:#FFD43B; }
.cp .lantern.lit .glow { opacity:1; }
.cp .compass { position:absolute; width:10%; aspect-ratio:1; border-radius:50%; }
.cp .compass .needle { transform-origin: 50% 50%; transition: transform 1.4s cubic-bezier(.3,1.6,.5,1); }
.cp .arrow-step { position:absolute; font-size: clamp(1.4rem, 3.4vw, 2.8rem); transform: translate(-50%,-50%) rotate(-20deg); animation: pop .4s backwards; pointer-events:none; filter: drop-shadow(0 3px 3px rgba(0,0,0,.2)); }
.cp .dig { position:absolute; width:12%; aspect-ratio: 1.4; transform: translate(-50%,-50%); border-radius: 50%; }
.cp .dig svg { width:100%; height:100%; display:block; overflow:visible; }
.cp .dig .mound { transform-origin: 50% 100%; transition: transform .3s; }
.cp .chest { position:absolute; width:9%; transform: translate(-50%,-80%); animation: pop .6s; pointer-events:none; }
.cp .pebble { position:absolute; width:4.4%; aspect-ratio:1.15; border-radius: 50% 46% 52% 48%; box-shadow: inset -5px -6px 0 rgba(0,0,0,.18), inset 4px 4px 0 rgba(255,255,255,.45), 0 4px 5px rgba(0,0,0,.25); margin: -1.91% 0 0 -2.2%; }
.cp .pebble.placed { transition: left .25s, top .25s; }
.cp .ptarget { position:absolute; width:4.6%; aspect-ratio:1.15; border-radius:50%; border:4px dashed rgba(122,75,42,.55); margin: -2% 0 0 -2.3%; }
.cp .ptarget.filled { border-color: transparent; }
.cp .basket { position:absolute; left:43%; top:86%; width:14%; aspect-ratio: 2.2; transform: translate(-50%,-50%); pointer-events:none; }
.cp .demo-hand { position:absolute; font-size: clamp(1.6rem, 4vw, 3rem); pointer-events:none; transition: left .8s ease-in-out, top .8s ease-in-out; z-index: 30; transform: translate(-30%, -10%); }
`;

const LANTERN_SVG = `<svg viewBox="0 0 60 80" aria-hidden="true">
  <circle class="glow" cx="30" cy="44" r="40" fill="#FFE27A" opacity=".5"/>
  <line x1="30" y1="0" x2="30" y2="12" stroke="#7A4B2A" stroke-width="3"/>
  <rect x="20" y="10" width="20" height="7" rx="3" fill="#7B3FC4"/>
  <ellipse class="body" cx="30" cy="44" rx="22" ry="27"/>
  <path d="M30 17 Q16 44 30 71 M30 17 Q44 44 30 71" stroke="rgba(90,50,140,.35)" stroke-width="2.5" fill="none"/>
  <rect x="20" y="69" width="20" height="7" rx="3" fill="#7B3FC4"/>
</svg>`;

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.classList.add('cp');
    stage.style.background = 'linear-gradient(#FFC778, #9BCB62)';
    stage.append(h('style', {}, STYLE));
    const box = h('div', { class: 'scene-box' });
    box.append(svg(BG));
    stage.append(box);

    let firstActionAt = 0, demoAt = 0, actions = 0, demoRunning = false;
    const played = new Set();
    const t0 = Date.now();

    function act(kind) {
      if (demoRunning) return;
      actions++;
      if (!firstActionAt) firstActionAt = Date.now();
      played.add(kind);
      if (actions >= 3) later(() => ctx.showFinish("I'm finished ✓", finish), 1200);
    }

    function burst(x, y, emo) {
      const s = h('div', { class: 'sparkle-burst', style: { left: `calc(${x}% - 16px)`, top: `calc(${y}% - 30px)` } }, emo);
      box.append(s); setTimeout(() => s.remove(), 900);
    }

    // ── 1 · lanterns on the rope ──
    const ts = [0.15, 0.33, 0.5, 0.67, 0.85];
    const lanterns = ts.map((t, i) => {
      const x = 560 + 580 * t, y = 170 + 260 * t * (1 - t);
      const l = h('button', { class: 'lantern tap-target', 'aria-label': `Lantern ${i + 1}`, style: { left: (x / 16) + '%', top: (y / 9) + '%', animationDelay: (-i * 0.6) + 's' } });
      l.innerHTML = LANTERN_SVG;
      l.addEventListener('click', () => {
        if (demoRunning) return;
        const on = !l.classList.contains('lit');
        l.classList.toggle('lit', on);
        on ? sfx.chime(i) : sfx.soft();
        if (on) burst(x / 16, y / 9 + 6, '✨');
        act('lanterns');
        if (lanterns.every(z => z.classList.contains('lit'))) { sfx.sparkle(); say('All the lanterns are glowing!', 'cmp-lit'); }
      });
      box.append(l);
      return l;
    });

    // ── 2 · compass treasure ──
    const compass = h('button', { class: 'compass tap-target', 'aria-label': 'Compass', style: { left: '62%', top: '74%' } });
    compass.innerHTML = `<svg viewBox="0 0 100 100" width="100%" height="100%" aria-hidden="true">
      <ellipse cx="50" cy="94" rx="36" ry="5" fill="rgba(0,0,0,.2)"/>
      <circle cx="50" cy="50" r="46" fill="#C98B4E" stroke="#7A4B2A" stroke-width="4"/>
      <circle cx="50" cy="50" r="37" fill="#FFF8E6" stroke="#E9C98A" stroke-width="3"/>
      <g font-family="Baloo 2, sans-serif" font-weight="800" font-size="12" fill="#7A4B2A" text-anchor="middle"><text x="50" y="25">N</text><text x="80" y="54">E</text><text x="50" y="84">S</text><text x="20" y="54">W</text></g>
      <g class="needle"><path d="M50 18 L57 50 L50 82 L43 50Z" fill="#7B3FC4"/><path d="M50 18 L57 50 L43 50Z" fill="#E4572E"/><circle cx="50" cy="50" r="5" fill="#FFD43B"/></g></svg>`;
    box.append(compass);
    const dig = h('button', { class: 'dig tap-target', 'aria-label': 'Treasure spot', style: { left: '86%', top: '70%', display: 'none' } });
    dig.innerHTML = `<svg viewBox="0 0 140 100" aria-hidden="true"><ellipse cx="70" cy="70" rx="62" ry="22" fill="#B98552"/>
      <g class="mound"><ellipse cx="70" cy="64" rx="46" ry="16" fill="#9A6A3C"/></g>
      <path d="M48 46 L92 82 M92 46 L48 82" stroke="#E4572E" stroke-width="10" stroke-linecap="round" class="xmark"/></svg>`;
    box.append(dig);
    let compassOn = false, digs = 0, treasure = false;
    compass.addEventListener('click', () => {
      if (demoRunning) return;
      act('compass');
      sfx.whoosh();
      compass.querySelector('.needle').style.transform = `rotate(${compassOn ? 1520 : 785}deg)`;
      if (compassOn) return;
      compassOn = true;
      [[70, 72], [76, 69], [81, 68]].forEach(([x, y], i) => later(() => { box.append(h('div', { class: 'arrow-step', style: { left: x + '%', top: y + '%' } }, '➜')); sfx.tap(); }, 600 + i * 350));
      later(() => { dig.style.display = ''; dig.classList.add('pulse'); say('The arrows lead to an X! Tap the X to dig.', 'cmp-x'); }, 1700);
    });
    dig.addEventListener('click', () => {
      if (demoRunning || treasure) return;
      digs++; act('compass'); sfx.drum();
      dig.classList.remove('pulse');
      dig.querySelector('.mound').style.transform = `scale(${1 + digs * 0.35}, ${1 + digs * 0.5})`;
      dig.querySelector('.xmark').style.opacity = String(Math.max(0, 1 - digs * 0.4));
      burst(86, 66, '💨');
      if (digs >= 3) {
        treasure = true;
        const chest = h('div', { class: 'chest' });
        chest.innerHTML = `<svg viewBox="0 0 120 100" width="100%" aria-hidden="true"><rect x="10" y="40" width="100" height="56" rx="10" fill="#C98B4E" stroke="#7A4B2A" stroke-width="5"/>
          <path d="M10 44 Q60 0 110 44Z" fill="#E0A464" stroke="#7A4B2A" stroke-width="5"/><rect x="52" y="44" width="16" height="22" rx="4" fill="#FFD43B"/>
          <g><circle cx="38" cy="30" r="9" fill="#9775FA"/><circle cx="82" cy="28" r="8" fill="#4DABF7"/><path d="M58 8 l5 10 11 2 -8 7 2 11 -10 -5 -10 5 2 -11 -8 -7 11 -2z" fill="#FFD43B"/></g></svg>`;
        chest.style.left = '86%'; chest.style.top = '70%';
        box.append(chest);
        sfx.fanfare();
        say('You found the treasure!', 'cmp-treasure');
      }
    });

    // ── 3 · pebble art (a flower in the sand) ──
    const cx = 20, cy = 82;
    const spots = [[cx, cy], [cx - 4.6, cy - 4.5], [cx + 4.6, cy - 4.5], [cx - 6, cy + 3.5], [cx + 6, cy + 3.5], [cx, cy + 8]];
    const targets = spots.map(([x, y]) => { const t = h('div', { class: 'ptarget', style: { left: x + '%', top: y + '%' } }); box.append(t); return t; });
    const basket = svg(`<svg class="basket" viewBox="0 0 220 100" aria-hidden="true"><path d="M10 30 L210 30 L190 96 L30 96Z" fill="#C98B4E" stroke="#7A4B2A" stroke-width="6" stroke-linejoin="round"/><path d="M30 50 H190 M40 72 H180" stroke="#9A6233" stroke-width="5"/></svg>`);
    box.append(basket);
    const pebbleColors = ['#FFD43B', '#FF8FAB', '#9775FA', '#FF8FAB', '#9775FA', '#69DB7C'];
    const pebbles = pebbleColors.map((c, i) => {
      const p = h('div', { class: 'pebble draggable', role: 'button', tabindex: 0, 'aria-label': 'Pebble', style: { background: c, left: (37 + i * 2.4) + '%', top: (83 + (i % 2) * 2.5) + '%' } });
      box.append(p);
      ctx.draggable(p, {
        targets: () => targets.filter(t => !t.classList.contains('filled')),
        enabled: () => !demoRunning && !p.classList.contains('placed'),
        onDrop: t => { place(p, t); return true; },
      });
      p.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { const t = targets.find(x => !x.classList.contains('filled')); if (t) place(p, t); } });
      return p;
    });
    function place(p, t) {
      if (p.classList.contains('placed')) return;
      p.style.transform = ''; p.dataset.tx = 0; p.dataset.ty = 0;
      p.style.left = t.style.left; p.style.top = t.style.top;
      p.classList.add('placed'); p.classList.remove('draggable');
      t.classList.add('filled');
      sfx.place(); act('pebbles');
      if (targets.every(x => x.classList.contains('filled'))) { sfx.grow(); burst(cx, cy, '🌸'); say('You made a pebble flower!', 'cmp-flower'); }
    }

    // ── LEXI + "Show me first" ──
    const lexi = ctx.char('lexi', 'bob');
    Object.assign(lexi.style, { left: '30%', top: '30%', height: '16%' });
    box.append(lexi);
    const showBtn = h('button', { class: 'help-btn', style: { right: '2%', top: '15%' }, 'aria-label': 'Show me first' }, ctx.char('lexi'), 'Show me first');
    showBtn.querySelector('img').style.cssText = 'position:static;height:44px;filter:none';
    box.append(showBtn);
    showBtn.addEventListener('click', async () => {
      if (demoRunning) return;
      if (!demoAt) demoAt = Date.now();
      demoRunning = true; showBtn.disabled = true; showBtn.style.opacity = '.6';
      sfx.pop();
      const hand = h('div', { class: 'demo-hand', style: { left: '30%', top: '40%' } }, '👆');
      box.append(hand);
      lexi.style.left = '46%'; lexi.style.top = '30%';
      hand.style.left = '47%'; hand.style.top = '30%';
      await say('Watch me! You can tap a lantern to light it.', 'cmp-demo-1');
      if (ctx.signal.aborted) return;
      lanterns[2].classList.add('lit'); sfx.chime(2);
      await wait(700);
      lanterns[2].classList.remove('lit');
      lexi.style.left = '56%'; lexi.style.top = '55%';
      hand.style.left = '66%'; hand.style.top = '80%';
      await say('You can tap the compass to look for treasure.', 'cmp-demo-2');
      if (ctx.signal.aborted) return;
      lexi.style.left = '24%'; lexi.style.top = '58%';
      hand.style.left = '40%'; hand.style.top = '88%';
      await say('Or you can drag pebbles into the sand to make a picture.', 'cmp-demo-3');
      if (ctx.signal.aborted) return;
      await say('Now you choose!', 'cmp-demo-4');
      hand.remove();
      lexi.style.left = '30%'; lexi.style.top = '30%';
      demoRunning = false; showBtn.disabled = false; showBtn.style.opacity = '';
    });

    function finish() {
      if (!firstActionAt) return ctx.done('idle', { demo: !!demoAt });
      const details = { played: [...played], actions, secondsToStart: Math.round((firstActionAt - t0) / 1000), demo: !!demoAt };
      if (demoAt && demoAt < firstActionAt) ctx.done('example_first', { ...details, supports: ['example'] });
      else ctx.done('started_alone', details);
    }

    let reminders = 0;
    ctx.idle(24000, function remind() {
      reminders++;
      if (reminders === 1 && !firstActionAt) say('It is free time. You can do anything you like at camp.', 'cmp-remind');
      else ctx.showFinish("I'm finished ✓", finish);
      ctx.idle(24000, remind);
    });

    (async () => {
      await wait(400);
      await say(`Hi ${ctx.childName}! It's free time at camp!`, 'cmp-1');
      await say('There are lanterns, a compass, and pebbles. You can choose what to do.', 'cmp-2');
    })();
  },
};
