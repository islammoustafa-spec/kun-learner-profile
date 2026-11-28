// World 7 · Interaction with Others — "The Party Banner" (Cooperative).
// The child and BETTI paint a flag banner, taking turns. BETTI asks to share the blue paint.
//   shared the paint OR respected at least 2 of BETTI's turns → Cooperative
//   painted the flags alone, ignoring turns, without sharing  → not counted
//   nothing painted                                          → no observation
// The child is never blocked: painting on BETTI's turn simply works.

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="bn-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9B6FF"/><stop offset=".6" stop-color="#F3E8FF"/><stop offset="1" stop-color="#FFF4FA"/></linearGradient>
    <linearGradient id="bn-grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9BD77A"/><stop offset="1" stop-color="#5FAE55"/></linearGradient>
    <linearGradient id="bn-wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D9A066"/><stop offset="1" stop-color="#B07A45"/></linearGradient>
    <linearGradient id="bn-roof" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9F7AEA"/><stop offset="1" stop-color="#6B46C1"/></linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#bn-sky)"/>
  <g fill="#fff" opacity=".85"><ellipse cx="900" cy="90" rx="120" ry="30"/><ellipse cx="970" cy="72" rx="70" ry="34"/></g>
  <path d="M0 600 Q500 540 1000 580 T1600 560 V900 H0Z" fill="url(#bn-grass)"/>
  <!-- clubhouse -->
  <rect x="1230" y="300" width="330" height="330" rx="12" fill="url(#bn-wood)" stroke="#8D5A30" stroke-width="7"/>
  <g stroke="#B07A45" stroke-width="5" opacity=".6"><line x1="1230" y1="370" x2="1560" y2="370"/><line x1="1230" y1="440" x2="1560" y2="440"/><line x1="1230" y1="510" x2="1560" y2="510"/><line x1="1230" y1="580" x2="1560" y2="580"/></g>
  <path d="M1190 320 L1395 150 L1600 320Z" fill="url(#bn-roof)" stroke="#5B2D91" stroke-width="8" stroke-linejoin="round"/>
  <rect x="1350" y="470" width="90" height="160" rx="14" fill="#7A4B2A"/><circle cx="1425" cy="555" r="7" fill="#FFD43B"/>
  <rect x="1260" y="370" width="70" height="70" rx="10" fill="#FFF3C4" stroke="#8D5A30" stroke-width="5"/>
  <rect x="1460" y="370" width="70" height="70" rx="10" fill="#FFF3C4" stroke="#8D5A30" stroke-width="5"/>
  <path d="M1210 330 Q1300 380 1395 330 T1580 330" stroke="#5B2D91" stroke-width="3" fill="none"/>
  <g><path d="M1240 340 l18 0 -9 26z" fill="#FFD43B"/><path d="M1290 352 l18 0 -9 26z" fill="#F4A6C8"/><path d="M1345 352 l18 0 -9 26z" fill="#69DB7C"/><path d="M1420 350 l18 0 -9 26z" fill="#4DABF7"/><path d="M1480 345 l18 0 -9 26z" fill="#FFD43B"/><path d="M1535 335 l18 0 -9 26z" fill="#F4A6C8"/></g>
  <!-- banner posts and string -->
  <rect x="186" y="130" width="16" height="490" rx="8" fill="#8D5A30"/><rect x="1146" y="130" width="16" height="490" rx="8" fill="#8D5A30"/>
  <circle cx="194" cy="128" r="14" fill="#FFD43B"/><circle cx="1154" cy="128" r="14" fill="#FFD43B"/>
  <path d="M200 150 Q675 260 1150 150" stroke="#7A4B2A" stroke-width="5" fill="none"/>
  <!-- painting table -->
  <rect x="120" y="700" width="640" height="34" rx="12" fill="#C98B4E" stroke="#8D5A30" stroke-width="6"/>
  <rect x="160" y="734" width="22" height="120" fill="#8D5A30"/><rect x="700" y="734" width="22" height="120" fill="#8D5A30"/>
  <!-- balloons & flowers -->
  <g><line x1="1180" y1="560" x2="1170" y2="660" stroke="#5B2D91" stroke-width="3"/><ellipse cx="1180" cy="530" rx="34" ry="42" fill="#F4A6C8"/>
     <line x1="1215" y1="580" x2="1200" y2="660" stroke="#5B2D91" stroke-width="3"/><ellipse cx="1215" cy="555" rx="30" ry="38" fill="#FFD43B"/></g>
  <g fill="#F6A6C1"><circle cx="900" cy="820" r="9"/><circle cx="920" cy="830" r="7"/><circle cx="1500" cy="800" r="9"/></g>
  <g fill="#B197FC"><circle cx="1000" cy="700" r="8"/><circle cx="60" cy="760" r="8"/></g>
</svg>`;

const STYLE = `
.bn .flag { position:absolute; width:8%; aspect-ratio: .9; transform: translateX(-50%); transform-origin: top center; animation: sway 3.4s ease-in-out infinite; padding:0; }
.bn .flag svg { width:100%; height:100%; display:block; overflow:visible; }
.bn .flag .tri { fill:#fff; stroke:#D8CDEE; stroke-width:5; transition: fill .5s; }
.bn .flag .deco { opacity:0; transition: opacity .5s .3s; }
.bn .flag.painted .deco { opacity:1; }
.bn .pot { position:absolute; width:6.2%; aspect-ratio: .95; transform: translate(-50%, -100%); transition: transform .2s; padding:0; }
.bn .pot svg { width:100%; height:100%; display:block; overflow:visible; }
.bn .pot.sel { transform: translate(-50%, -118%); filter: drop-shadow(0 0 10px rgba(255,255,255,.95)); }
.bn .pot.with-betti { transition: left .8s, top .8s; }
.bn .turn-pill { position:absolute; left:50%; top:3%; transform: translateX(-50%); background:#fff; border-radius:999px; padding: .5% 1.6%; display:flex; align-items:center; gap:10px; font-family: var(--font-fun); font-weight:800; color: var(--purple); font-size: clamp(.9rem, 1.8vw, 1.4rem); box-shadow: var(--shadow-sm); z-index: 12; transition: background .3s; }
.bn .turn-pill img { height: 2.2em; width:auto; }
.bn .turn-pill.betti { background:#FFE0BD; }
.bn .brush { position:absolute; font-size: clamp(1.4rem, 3.6vw, 3rem); pointer-events:none; z-index: 14; transition: left .7s, top .7s; }
.bn .betti-zone { position:absolute; border-radius: 30px; }
.bn .banner-glow .flag { animation: sway 1.2s ease-in-out infinite; filter: drop-shadow(0 0 12px rgba(255, 230, 120, .9)); }
`;

const FLAG_SVG = `<svg viewBox="0 0 100 112" aria-hidden="true"><path class="tri" d="M4 4 H96 L50 108Z"/>
  <path class="deco" d="M50 30 l6 12 13 2 -9 9 2 13 -12 -6 -12 6 2 -13 -9 -9 13 -2z" fill="#fff" opacity=".9"/></svg>`;
const POT_SVG = c => `<svg viewBox="0 0 100 105" aria-hidden="true"><ellipse cx="50" cy="98" rx="40" ry="7" fill="rgba(0,0,0,.18)"/>
  <path d="M14 30 L22 94 Q50 104 78 94 L86 30Z" fill="#EDE7F6" stroke="#8D7FB0" stroke-width="5"/>
  <ellipse cx="50" cy="30" rx="36" ry="12" fill="${c}" stroke="#8D7FB0" stroke-width="5"/>
  <path d="M30 34 Q30 54 36 58 Q42 54 40 34" fill="${c}"/></svg>`;

const COLORS = { red: '#FF6B6B', yellow: '#FFD43B', green: '#69DB7C', blue: '#4DABF7', purple: '#9775FA' };

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.classList.add('bn');
    stage.style.background = 'linear-gradient(#C9B6FF, #9BD77A)';
    stage.append(h('style', {}, STYLE));
    const box = h('div', { class: 'scene-box' });
    box.append(svg(BG));
    stage.append(box);

    // flags on the string
    const flags = [];
    for (let i = 0; i < 6; i++) {
      const t = (i + 0.5) / 6;
      const x = (200 + 950 * t) / 16, y = (150 + 220 * t * (1 - t)) / 9;
      const f = h('button', { class: 'flag tap-target', 'aria-label': `Flag ${i + 1}`, style: { left: x + '%', top: y + '%', animationDelay: (-i * 0.5) + 's' } });
      f.innerHTML = FLAG_SVG;
      f.dataset.x = x; f.dataset.y = y;
      f.addEventListener('click', () => { if (selected) childPaint(f, COLORS[selected]); else nudgePots(); });
      box.append(f); flags.push(f);
    }
    const blank = () => flags.filter(f => !f.classList.contains('painted'));

    // BETTI
    const betti = ctx.char('betti');
    const BETTI_HOME = { left: '62%', top: '50%' };
    Object.assign(betti.style, BETTI_HOME, { height: '27%' });
    box.append(betti);
    const bettiZone = h('button', { class: 'betti-zone', 'aria-label': 'BETTI', style: { left: '60%', top: '48%', width: '16%', height: '32%' } });
    box.append(bettiZone);

    // turn indicator
    const pill = h('div', { class: 'turn-pill' });
    box.append(pill);
    const setTurn = who => {
      turn = who;
      pill.classList.toggle('betti', who === 'betti');
      pill.replaceChildren(...(who === 'betti' ? [ctx.char('betti'), "BETTI's turn"] : [h('span', {}, '🖌️'), 'Your turn!']));
      const img = pill.querySelector('img'); if (img) img.style.cssText = 'position:static;height:2.2em;filter:none';
    };

    // paint pots on the table
    let selected = null;
    const pots = {};
    Object.entries(COLORS).forEach(([name, c], i) => {
      const p = h('button', { class: 'pot tap-target', 'aria-label': `${name} paint`, style: { left: (12 + i * 7.6) + '%', top: '78.5%' } });
      p.innerHTML = POT_SVG(c);
      p.dataset.left = p.style.left; p.dataset.top = p.style.top;
      p.addEventListener('click', () => {
        if (p.classList.contains('with-betti-held')) return;
        if (name === 'blue' && waitingBlue && selected === 'blue') { share(); return; }
        selected = name;
        Object.values(pots).forEach(x => x.classList.toggle('sel', x === p));
        sfx.tap();
      });
      ctx.draggable(p, {
        clone: true,
        enabled: () => !p.classList.contains('with-betti-held'),
        targets: () => [...blank(), ...(waitingBlue && name === 'blue' ? [bettiZone] : [])],
        onDrop: t => {
          if (t === bettiZone) { share(); return false; }
          selected = name; Object.values(pots).forEach(x => x.classList.toggle('sel', x === p));
          childPaint(t, c); return false;
        },
      });
      box.append(p); pots[name] = p;
    });
    bettiZone.addEventListener('click', () => { if (waitingBlue && selected === 'blue') share(); else { sfx.pop(); betti.classList.remove('hop'); void betti.offsetWidth; betti.classList.add('hop'); } });

    function nudgePots() {
      Object.values(pots).forEach(p => { p.classList.remove('wiggle'); void p.offsetWidth; p.classList.add('wiggle'); });
      say('Tap a paint pot first, then tap a flag.', 'bn-pot-first');
    }

    let turn = 'child', bettiTurns = 0, respectedTurns = 0, interrupted = false, childPainted = 0, paintedOnBettiTurn = 0;
    let waitingBlue = false, askedBlue = false, shared = false, finished = false;
    setTurn('child');

    function paintFlag(f, color) {
      f.classList.add('painted');
      f.querySelector('.tri').style.fill = color;
      f.querySelector('.tri').style.stroke = 'rgba(0,0,0,.12)';
      sfx.place();
      const s = h('div', { class: 'sparkle-burst', style: { left: `calc(${f.dataset.x}% - 16px)`, top: `calc(${+f.dataset.y + 6}% )` } }, '✨');
      box.append(s); setTimeout(() => s.remove(), 900);
    }

    function childPaint(f, color) {
      if (finished || f.classList.contains('painted')) return;
      paintFlag(f, color);
      childPainted++;
      if (turn === 'betti') {
        interrupted = true; paintedOnBettiTurn++;
        if (paintedOnBettiTurn === 1) say('Wow, you painted one too! I will paint the next one.', 'bn-too');
      } else {
        startBettiTurn();
      }
      checkEnd();
    }

    function startBettiTurn() {
      if (!blank().length) return;
      setTurn('betti');
      bettiTurns++;
      interrupted = false;
      if (bettiTurns === 2 && !askedBlue) {
        askedBlue = true; waitingBlue = true;
        later(() => say('Can I use the blue paint, please?', 'bn-ask'), 700);
        later(() => {
          if (!waitingBlue || finished) return;
          waitingBlue = false;
          say("That's okay! I'll use purple.", 'bn-ok');
          later(() => bettiPaint(COLORS.purple), 1400);
        }, 14000);
      } else {
        later(() => bettiPaint([COLORS.yellow, COLORS.green, COLORS.red, COLORS.purple][bettiTurns % 4]), 2400);
      }
    }

    async function share() {
      if (!waitingBlue || shared) return;
      waitingBlue = false; shared = true;
      const pot = pots.blue;
      pot.classList.add('with-betti', 'with-betti-held'); pot.classList.remove('sel');
      if (selected === 'blue') selected = null;
      pot.style.left = '72%'; pot.style.top = '80%';
      sfx.pop();
      await say('Thank you for sharing!', 'bn-thanks');
      bettiPaint(COLORS.blue, () => {
        pot.style.left = pot.dataset.left; pot.style.top = pot.dataset.top;
        later(() => pot.classList.remove('with-betti', 'with-betti-held'), 800);
      });
    }

    async function bettiPaint(color, after) {
      if (finished) return;
      const f = blank()[0];
      if (!f) { checkEnd(); return; }
      betti.style.left = (f.dataset.x - 6) + '%'; betti.style.top = '38%';
      const brush = h('div', { class: 'brush', style: { left: '66%', top: '60%' } }, '🖌️');
      box.append(brush);
      await wait(800);
      brush.style.left = (f.dataset.x - 1) + '%'; brush.style.top = (+f.dataset.y + 3) + '%';
      await wait(750);
      if (!f.classList.contains('painted')) paintFlag(f, color);
      brush.remove();
      await wait(400);
      Object.assign(betti.style, BETTI_HOME);
      if (!interrupted) respectedTurns++;
      after && after();
      if (blank().length) setTurn('child');
      checkEnd();
    }

    async function checkEnd() {
      if (finished || blank().length) return;
      finished = true;
      waitingBlue = false;
      box.classList.add('banner-glow');
      pill.replaceChildren('🎉 Party time!');
      sfx.fanfare();
      betti.classList.add('hop');
      await say('What a beautiful banner! The party can start!', 'bn-done');
      complete();
    }

    function complete() {
      const details = { shared, respectedTurns, childPainted, paintedOnBettiTurn, bettiTurns };
      if (shared || respectedTurns >= 2) ctx.done('shared_turns', details);
      else if (childPainted > 0) ctx.done('solo', details);
      else ctx.done('idle', details);
    }

    let reminders = 0;
    ctx.idle(25000, function remind() {
      reminders++;
      if (reminders === 1 && !childPainted) say('Tap a paint pot, then tap a flag.', 'bn-remind');
      else if (!finished) ctx.showFinish("I'm finished ✓", () => { finished = true; complete(); });
      ctx.idle(25000, remind);
    });

    (async () => {
      await wait(400);
      await say(`Hi ${ctx.childName}! BETTI is making a party banner.`, 'bn-1');
      await say("Let's paint the flags together and take turns. You go first! Tap a paint pot, then a flag.", 'bn-2');
    })();
  },
};
