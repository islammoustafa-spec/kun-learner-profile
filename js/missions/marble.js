// World 5 · Transferable Capabilities — "The Marble Run" (Reflective).
// The first release always lands gently in a soft basket. Reflective = noticing and changing the
// approach, not simply repeating the same attempt.
//   changed ramps after a miss (and reached the cup, or finished) → changed
//   only released the same set-up again                          → repeated
//   WIKI's help (glowing ramp) used before success               → with_hint

const TAN = Math.tan(12 * Math.PI / 180);
const HALF = 150, THICK = 14, R = 24;
const RAMPS = [{ cx: 650, cy: 300 }, { cx: 850, cy: 470 }, { cx: 650, cy: 640 }];
const START = ['R', 'R', 'L'];
const TARGET = ['R', 'L', 'R'];
const CUP = { x1: 790, x2: 910, cx: 850, y: 778 };
const BASKETS = [{ cx: 450, y: 800 }, { cx: 1060, y: 800 }];

function computePath(cfg) {
  const pts = [{ x: 420, y: 112, k: 'roll' }, { x: 600, y: 140, k: 'roll' }];
  let x = 600, y = 140;
  for (let guard = 0; guard < 6; guard++) {
    const cands = RAMPS.map((r, i) => ({ r, i, s: cfg[i] === 'R' ? 1 : -1 }))
      .filter(({ r, s }) => x >= r.cx - HALF && x <= r.cx + HALF && (r.cy + (x - r.cx) * TAN * s - THICK - R) > y)
      .sort((a, b) => a.r.cy - b.r.cy);
    if (!cands.length) break;
    const { r, s } = cands[0];
    const surf = xx => r.cy + (xx - r.cx) * TAN * s - THICK - R;
    pts.push({ x, y: surf(x), k: 'fall' });
    const endX = r.cx + HALF * s;
    pts.push({ x: endX, y: surf(endX), k: 'roll' });
    x = endX + 22 * s; y = surf(endX) + 6;
    pts.push({ x, y, k: 'roll' });
  }
  let result;
  if (x >= CUP.x1 && x <= CUP.x2) { result = 'cup'; pts.push({ x: CUP.cx, y: CUP.y, k: 'fall' }); }
  else { result = 'basket'; const b = BASKETS.reduce((a, c) => (Math.abs(c.cx - x) < Math.abs(a.cx - x) ? c : a)); pts.push({ x: (x + b.cx) / 2, y: b.y - 10, k: 'fall' }); pts.push({ x: b.cx, y: b.y, k: 'roll' }); }
  return { pts, result };
}

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="mwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FD6C2"/><stop offset="1" stop-color="#C9F1E6"/></linearGradient>
    <linearGradient id="mboard" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E9B872"/><stop offset="1" stop-color="#C98B4E"/></linearGradient>
    <pattern id="mholes" width="50" height="50" patternUnits="userSpaceOnUse"><circle cx="25" cy="25" r="5" fill="#9A6233" opacity=".55"/></pattern>
    <radialGradient id="mrug" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#F4A6C8"/><stop offset=".7" stop-color="#E77FB0"/><stop offset="1" stop-color="#C95E92"/></radialGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#mwall)"/>
  <g fill="#fff" opacity=".35"><circle cx="90" cy="120" r="8"/><circle cx="1500" cy="160" r="10"/><circle cx="1420" cy="80" r="6"/><circle cx="160" cy="300" r="6"/></g>
  <rect x="0" y="820" width="1600" height="80" fill="#9A6233"/>
  <ellipse cx="800" cy="860" rx="560" ry="40" fill="url(#mrug)"/>
  <rect x="300" y="40" width="1000" height="790" rx="30" fill="url(#mboard)" stroke="#8D5428" stroke-width="10"/>
  <rect x="300" y="40" width="1000" height="790" rx="30" fill="url(#mholes)"/>
  <!-- chute -->
  <path d="M330 90 L610 140" stroke="#5B2D91" stroke-width="64" stroke-linecap="round"/>
  <path d="M330 90 L610 140" stroke="#9775FA" stroke-width="44" stroke-linecap="round"/>
  <!-- ramp pegs -->
  <g fill="#5C5277"><circle cx="650" cy="300" r="12"/><circle cx="850" cy="470" r="12"/><circle cx="650" cy="640" r="12"/></g>
  <!-- soft baskets -->
  <g><path d="M370 780 Q450 850 530 780 L520 820 Q450 860 380 820Z" fill="#69DB7C" stroke="#3E9B5F" stroke-width="6"/><ellipse cx="450" cy="782" rx="80" ry="16" fill="#B8F5C4" stroke="#3E9B5F" stroke-width="6"/></g>
  <g><path d="M980 780 Q1060 850 1140 780 L1130 820 Q1060 860 990 820Z" fill="#69DB7C" stroke="#3E9B5F" stroke-width="6"/><ellipse cx="1060" cy="782" rx="80" ry="16" fill="#B8F5C4" stroke="#3E9B5F" stroke-width="6"/></g>
  <!-- the cup -->
  <g><path d="M782 740 L918 740 L900 815 L800 815Z" fill="#FFD43B" stroke="#C7951B" stroke-width="7" stroke-linejoin="round"/><path d="M918 755 q40 10 0 40" stroke="#C7951B" stroke-width="8" fill="none"/><path d="M820 760 l10 0" stroke="#fff" stroke-width="6" stroke-linecap="round"/><text x="850" y="800" text-anchor="middle" font-size="34">⭐</text></g>
</svg>`;

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.style.background = 'linear-gradient(#7FD6C2, #9A6233)';
    const box = h('div', { class: 'scene-box m-marble' });
    box.append(svg(BG));
    box.append(h('style', {}, `
      .m-marble .ramp { position:absolute; width:${(HALF * 2) / 16}%; height:${(THICK * 2) / 9}%; border-radius:16px; background:linear-gradient(#FF9F43,#E4572E); border:4px solid #B53A1A; box-shadow:0 6px 0 rgba(0,0,0,.18); transition:transform .45s cubic-bezier(.3,1.5,.5,1); z-index:5; }
      .m-marble .ramp::before { content:''; position:absolute; inset:-160% -6%; }
      .m-marble .ramp::after { content:'➜'; position:absolute; top:50%; left:50%; transform:translate(-50%,-50%) scaleX(var(--dir,1)); color:#fff; font-weight:800; font-size:clamp(.8rem,1.8vw,1.5rem); opacity:.9; }
      .m-marble .ramp.locked { cursor:default; }
      .m-marble .ramp.ready { animation: mmNudge 1.2s ease-in-out 2; }
      @keyframes mmNudge { 50% { filter:brightness(1.25); } }
      .m-marble .marble { position:absolute; width:${(R * 2) / 16}%; aspect-ratio:1; border-radius:50%; background:radial-gradient(circle at 32% 30%,#fff,#7B9CFF 35%,#3949AB 80%); box-shadow:0 4px 6px rgba(0,0,0,.3); z-index:8; pointer-events:none; }
      .m-marble .lever { position:absolute; left:3%; top:15%; width:13%; aspect-ratio:1; border-radius:50%; background:radial-gradient(circle at 35% 30%,#B8F5C4,#3E9B5F 70%); border:6px solid #fff; box-shadow:0 8px 0 #2A6E42, 0 12px 20px rgba(0,0,0,.2); color:#fff; font-family:var(--font-fun); font-weight:800; font-size:clamp(1.1rem,2.6vw,2.2rem); z-index:10; }
      .m-marble .lever:active { transform:translateY(5px); box-shadow:0 3px 0 #2A6E42; }
      .m-marble .lever:disabled { filter:grayscale(.6); opacity:.7; }
      .m-marble .lever.pulse { animation: pulse 1.3s ease-in-out infinite; }
      .m-marble .ramp.glow-hint { animation:none; }
    `));
    stage.append(box);

    const wiki = ctx.char('wiki', 'bob');
    Object.assign(wiki.style, { left: '83%', top: '56%', height: '24%' });
    box.append(wiki);

    const cfg = START.slice();
    const rampEls = RAMPS.map((r, i) => {
      const el = h('button', { class: 'ramp locked', 'aria-label': `Ramp ${i + 1}`, style: { left: `${(r.cx - HALF) / 16}%`, top: `${(r.cy - THICK) / 9}%` } });
      el.addEventListener('click', () => {
        if (!unlocked || rolling) return;
        cfg[i] = cfg[i] === 'R' ? 'L' : 'R';
        el.classList.remove('glow-hint', 'ready');
        sfx.tap();
        drawRamp(i);
      });
      box.append(el);
      return el;
    });
    const drawRamp = i => { const s = cfg[i] === 'R' ? 1 : -1; rampEls[i].style.transform = `rotate(${12 * s}deg)`; rampEls[i].style.setProperty('--dir', s); };
    rampEls.forEach((_, i) => drawRamp(i));

    const marble = h('div', { class: 'marble' });
    const placeMarble = (x, y) => { marble.style.left = `${(x - R) / 16}%`; marble.style.top = `${(y - R) / 9}%`; };
    placeMarble(420, 112);
    box.append(marble);

    const lever = h('button', { class: 'lever pulse', 'aria-label': 'Go' }, 'Go!');
    box.append(lever);

    let unlocked = false, rolling = false, finished = false, hintUsed = false, helpShown = false;
    const releases = [];

    lever.addEventListener('click', async () => {
      if (rolling || finished) return;
      rolling = true; lever.disabled = true; lever.classList.remove('pulse');
      stage.querySelector('.finish-btn')?.remove();
      const conf = cfg.join('');
      const { pts, result } = computePath(cfg);
      releases.push({ config: conf, result });
      sfx.pop();
      // timing weighted by distance (falls quicker than rolls)
      let total = 0; const segs = [0];
      for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i].x - pts[i - 1].x, pts[i].y - pts[i - 1].y) * (pts[i].k === 'fall' ? .55 : 1); total += d; segs.push(total); }
      const anim = marble.animate(pts.map((p, i) => ({ left: `${(p.x - R) / 16}%`, top: `${(p.y - R) / 9}%`, offset: segs[i] / total })), { duration: Math.max(1800, total * 3.2), easing: 'linear', fill: 'forwards' });
      const tick = setInterval(() => sfx.tap(), 420);
      await anim.finished.catch(() => {});
      clearInterval(tick);
      if (ctx.signal.aborted) return;
      const last = pts[pts.length - 1];
      placeMarble(last.x, last.y); anim.cancel();
      if (result === 'cup') {
        finished = true;
        sfx.fanfare();
        wiki.classList.add('hop');
        await say('Plink! The marble landed in the cup!', 'ref-cup');
        ctx.done(hintUsed ? 'with_hint' : 'changed', { releases: releases.length, configs: releases });
        return;
      }
      sfx.soft();
      const misses = releases.filter(r => r.result === 'basket').length;
      if (!unlocked) {
        unlocked = true;
        rampEls.forEach(el => el.classList.remove('locked'));
        rampEls.forEach(el => el.classList.add('ready'));
        await say('Plop! The marble landed in the soft basket. What will you do now?', 'ref-miss1');
      } else {
        await say('Plop! Into the soft basket.', 'ref-miss');
      }
      await wait(300);
      placeMarble(420, 112);
      marble.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 400 });
      rolling = false; lever.disabled = false; lever.classList.add('pulse');
      if (misses >= 2 && !helpShown) showHelp();
      if (releases.length >= 2) ctx.showFinish("I'm finished ✓", finish);
    });

    function showHelp() {
      helpShown = true;
      const btn = h('button', { class: 'help-btn', style: { left: '2%', bottom: '4%' }, 'aria-label': 'Ask WIKI for help' }, ctx.char('wiki'), '🔔 Ask WIKI');
      btn.querySelector('img').style.cssText = 'position:static;height:44px;filter:none';
      btn.addEventListener('click', () => {
        if (rolling || finished) return;
        hintUsed = true; btn.remove(); sfx.pop();
        const i = cfg.findIndex((c, k) => c !== TARGET[k]);
        if (i >= 0) rampEls[i].classList.add('glow-hint');
        say('Thank you for asking! Try turning the glowing ramp.', 'ref-help');
      });
      box.append(btn);
    }

    function changedAfterMiss() {
      for (let i = 1; i < releases.length; i++) if (releases[i - 1].result === 'basket' && releases[i].config !== releases[i - 1].config) return true;
      const lastMiss = [...releases].reverse().find(r => r.result === 'basket');
      return !!lastMiss && cfg.join('') !== lastMiss.config;
    }

    function finish() {
      if (finished || rolling) return;
      finished = true;
      let outcome;
      if (hintUsed) outcome = 'with_hint';
      else if (changedAfterMiss()) outcome = 'changed';
      else if (releases.length) outcome = 'repeated';
      else outcome = 'idle';
      ctx.done(outcome, { releases: releases.length, configs: releases, finalConfig: cfg.join('') });
    }

    let reminders = 0;
    ctx.idle(24000, function remind() {
      reminders++;
      if (!releases.length) say('Press the green Go button!', 'ref-remind0');
      else if (reminders <= 2) say('You can tap the ramps, and press Go.', 'ref-remind');
      else if (!finished) ctx.showFinish("I'm finished ✓", finish);
      ctx.idle(24000, remind);
    });

    (async () => {
      await wait(400);
      await say(`Hi ${ctx.childName}! WIKI built a marble run. Can the marble reach the star cup?`, 'ref-1');
      await say('Press the green Go button to see where the marble rolls!', 'ref-2');
    })();
  },
};
