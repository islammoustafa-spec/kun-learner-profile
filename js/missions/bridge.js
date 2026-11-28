// World 2 · Learning Habits — "KUNI's Bridge" (official example situation).
// "KUNI's bridge fell: did the child rebuild it on their own?"
//   rebuilt on their own                → Persistent
//   tried (≥1 plank), then asked help   → Resourceful
//   asked for help before trying        → not counted (boundary: asking straight away)
//   stopped                             → not counted
// Help shows where planks go (= solution explained) so Persistent is never counted after help.

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="sky2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ED8FF"/><stop offset="1" stop-color="#E4F6FF"/></linearGradient>
    <linearGradient id="riv2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5EC4F0"/><stop offset="1" stop-color="#2E8FCB"/></linearGradient>
    <linearGradient id="trunk2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7A4B2A"/><stop offset=".5" stop-color="#9C6638"/><stop offset="1" stop-color="#6A3F22"/></linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#sky2)"/>
  <g fill="#fff" opacity=".9"><ellipse cx="700" cy="110" rx="120" ry="34"/><ellipse cx="780" cy="90" rx="70" ry="40"/></g>
  <path d="M0 640 Q400 560 800 640 T1600 630 V900 H0Z" fill="#7CC36E"/>
  <rect x="0" y="720" width="1600" height="180" fill="url(#riv2)"/>
  <path d="M80 760 q40 -14 80 0 t80 0 M600 800 q40 -14 80 0 t80 0 M1100 770 q40 -14 80 0 t80 0" stroke="#BDEBFF" stroke-width="6" fill="none" stroke-linecap="round"/>
  <!-- left tree platform -->
  <rect x="150" y="380" width="70" height="380" fill="url(#trunk2)"/>
  <ellipse cx="185" cy="230" rx="230" ry="170" fill="#4FA65A"/><ellipse cx="90" cy="280" rx="120" ry="100" fill="#62B86A"/><ellipse cx="300" cy="200" rx="130" ry="110" fill="#5BB063"/>
  <rect x="40" y="430" width="380" height="34" rx="10" fill="#B07A45" stroke="#7A4B2A" stroke-width="6"/>
  <g stroke="#7A4B2A" stroke-width="6"><line x1="70" y1="464" x2="150" y2="540"/><line x1="390" y1="464" x2="220" y2="560"/></g>
  <!-- right treehouse -->
  <rect x="1360" y="380" width="80" height="380" fill="url(#trunk2)"/>
  <ellipse cx="1400" cy="200" rx="260" ry="180" fill="#4FA65A"/><ellipse cx="1520" cy="260" rx="130" ry="110" fill="#62B86A"/><ellipse cx="1260" cy="190" rx="120" ry="100" fill="#5BB063"/>
  <rect x="1180" y="430" width="380" height="34" rx="10" fill="#B07A45" stroke="#7A4B2A" stroke-width="6"/>
  <rect x="1250" y="250" width="240" height="180" rx="14" fill="#C98B4E" stroke="#7A4B2A" stroke-width="6"/>
  <path d="M1230 260 L1370 160 L1510 260Z" fill="#8A5CF6" stroke="#5B2D91" stroke-width="6"/>
  <rect x="1290" y="300" width="70" height="70" rx="8" fill="#FFE7A0" stroke="#7A4B2A" stroke-width="5"/>
  <g><rect x="1385" y="300" width="14" height="60" fill="#E4572E"/><rect x="1401" y="306" width="14" height="54" fill="#4DABF7"/><rect x="1417" y="296" width="14" height="64" fill="#69DB7C"/><rect x="1433" y="304" width="14" height="56" fill="#FFD43B"/></g>
  <!-- rope posts -->
  <g fill="#7A4B2A"><rect x="400" y="380" width="14" height="60" rx="5"/><rect x="1186" y="380" width="14" height="60" rx="5"/></g>
</svg>`;

const SLOT_COUNT = 5;

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.style.background = 'linear-gradient(#9ED8FF, #7CC36E)';
    const box = h('div', { class: 'scene-box' });
    box.append(svg(BG));
    stage.append(box);

    // rope line for the bridge
    const rope = svg(`<svg class="abs" viewBox="0 0 1600 900" style="left:0;top:0;width:100%;height:100%;pointer-events:none" aria-hidden="true"><path id="ropeL" d="M407 392 Q800 470 1193 392" stroke="#7A4B2A" stroke-width="6" fill="none" stroke-dasharray="14 10" opacity=".55"/></svg>`);
    box.append(rope);

    const kuni = ctx.char('kuni');
    Object.assign(kuni.style, { left: '12%', top: '27%', height: '24%' });
    box.append(kuni);

    // slots across the gap (between x≈26% and x≈74%)
    const slots = [];
    for (let i = 0; i < SLOT_COUNT; i++) {
      const s = h('div', { class: 'slot', 'data-i': i, style: { left: `${26.5 + i * 9.3}%`, top: `${48.5 + Math.sin((i + .5) / SLOT_COUNT * Math.PI) * 3}%` } });
      box.append(s); slots.push(s);
    }

    // plank pile on the grass
    const pile = [];
    const pilePos = i => ({ left: `${30 + (i % 3) * 13 + (i > 2 ? 6 : 0)}%`, top: `${i > 2 ? 72 : 66}%`, transform: `rotate(${[-6, 4, -3, 7, -5][i]}deg)` });
    let phase = 'build1'; // build1 → fallen → build2 → crossing
    let placedAfterFall = 0, helpUsed = false, helpBeforeTry = false, finished = false;

    function makePlank(i) {
      const p = h('div', { class: 'plank draggable', role: 'button', 'aria-label': 'Wooden plank', tabindex: 0 });
      Object.assign(p.style, pilePos(i));
      box.append(p);
      ctx.draggable(p, {
        targets: () => slots.filter(s => !s.classList.contains('filled')),
        enabled: () => phase === 'build1' || phase === 'build2',
        onDrop: (slot) => { placeIn(p, slot); return true; },
      });
      // keyboard / tap fallback: tap a plank → goes to first empty slot
      p.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { const s = slots.find(x => !x.classList.contains('filled')); if (s) placeIn(p, s); } });
      return p;
    }
    for (let i = 0; i < SLOT_COUNT; i++) pile.push(makePlank(i));

    function placeIn(p, slot) {
      if (!(phase === 'build1' || phase === 'build2')) return;
      p.style.transform = ''; p.dataset.tx = 0; p.dataset.ty = 0;
      p.style.left = ''; p.style.top = '';
      slot.append(p); slot.classList.add('filled');
      p.classList.remove('draggable', 'glow-hint');
      sfx.place();
      if (phase === 'build2') placedAfterFall++;
      const filled = slots.filter(s => s.classList.contains('filled')).length;
      if (filled === SLOT_COUNT) onComplete();
    }

    async function onComplete() {
      if (phase === 'build1') {
        phase = 'crossing';
        await say('You built a bridge! Here goes KUNI...', 'brg-built');
        kuni.style.left = '30%'; kuni.style.top = '29%';
        await wait(900);
        slots.forEach(s => s.classList.add('wobble'));
        sfx.tumble();
        await wait(900);
        // gentle, safe fall: KUNI hops back to the platform, planks tumble to the grass
        kuni.style.left = '12%'; kuni.style.top = '27%'; kuni.classList.add('hop');
        slots.forEach(s => { s.classList.remove('wobble'); const p = s.querySelector('.plank'); if (p) p.classList.add('fall'); });
        await wait(1200);
        kuni.classList.remove('hop');
        slots.forEach((s, i) => { const p = s.querySelector('.plank'); if (p) p.remove(); s.classList.remove('filled'); });
        pile.length = 0;
        for (let i = 0; i < SLOT_COUNT; i++) pile.push(makePlank(i));
        phase = 'build2';
        await say("Oh no! KUNI's bridge fell! KUNI is safe. What will you do now?", 'brg-fell');
        showHelp();
        later(() => { if (!finished && phase === 'build2') ctx.showFinish("I'm finished ✓", stopNow); }, 20000);
      } else if (phase === 'build2') {
        phase = 'crossing';
        finished = true;
        document.querySelector('.help-btn')?.remove();
        stage.querySelector('.finish-btn')?.remove();
        await say('This time KUNI ties the ropes tight!', 'brg-tie');
        rope.querySelector('path').setAttribute('opacity', '1');
        rope.querySelector('path').removeAttribute('stroke-dasharray');
        kuni.style.left = '45%'; kuni.style.top = '29%';
        await wait(1000);
        kuni.style.left = '78%'; kuni.style.top = '27%';
        sfx.fanfare();
        await wait(1100);
        await say('KUNI made it across to the treehouse!', 'brg-across');
        let outcome;
        if (!helpUsed) outcome = 'rebuilt_alone';
        else if (!helpBeforeTry) outcome = 'tried_then_help';
        else outcome = 'help_first';
        ctx.done(outcome, { placedAfterFall, helpUsed });
      }
    }

    function showHelp() {
      const btn = h('button', { class: 'help-btn', style: { left: '2%', bottom: '4%' }, 'aria-label': 'Ask KUNI for help' }, ctx.char('kuni'), '🔔 Ask KUNI for help');
      btn.querySelector('img').style.cssText = 'position:static;height:44px;filter:none';
      btn.addEventListener('click', () => {
        if (helpUsed) return;
        helpUsed = true;
        helpBeforeTry = placedAfterFall === 0;
        btn.remove();
        sfx.pop();
        // KUNI shows the solution: glowing planks and glowing spaces
        slots.filter(s => !s.classList.contains('filled')).forEach(s => s.classList.add('glow-hint'));
        pile.filter(p => p.isConnected && !p.parentElement.classList.contains('slot')).forEach(p => p.classList.add('glow-hint'));
        say('Thank you for asking! Put each plank into a glowing space. KUNI will hold the ropes.', 'brg-help');
      });
      box.append(btn);
    }

    function stopNow() {
      if (finished) return;
      finished = true;
      if (helpUsed) ctx.done(helpBeforeTry ? 'help_first' : 'tried_then_help', { placedAfterFall, helpUsed, completed: false });
      else if (placedAfterFall === 0) ctx.done('stopped', { placedAfterFall });
      else ctx.done('stopped', { placedAfterFall });
    }

    // If nothing happens at the very start, a gentle reminder only (no hint).
    ctx.idle(25000, function remind() {
      if (phase === 'build1') say('Drag a plank into an empty space.', 'brg-remind');
      else if (phase === 'build2' && !finished) ctx.showFinish("I'm finished ✓", stopNow);
      ctx.idle(25000, remind);
    });

    (async () => {
      await wait(400);
      await say(`Hi ${ctx.childName}! KUNI wants to visit the treehouse.`, 'brg-1');
      await say("Let's build a bridge! Drag the wooden planks into the empty spaces.", 'brg-2');
    })();
  },
};
