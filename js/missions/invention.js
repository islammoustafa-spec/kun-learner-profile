// World 5 · Transferable Capabilities — "LUMI's Invention Bench" (Innovator).
// The child builds a machine to carry a parcel across the river. LUMI's own idea is shown and can
// be auto-built. Innovator = creating something new, not trying something that exists:
//   tested build is the child's own combination (≥2 parts, not LUMI's set) → own_invention
//   tested build is LUMI's idea (or auto-built and changed by only one part)  → copied
//   nothing tested                                                           → idle

const PARTS = {
  box:       { cat: 'body', word: 'A box', svg: `<rect x="14" y="26" width="72" height="54" rx="12" fill="#FF9F43" stroke="#B35F00" stroke-width="5"/><circle cx="50" cy="52" r="12" fill="#BDEBFF" stroke="#B35F00" stroke-width="4"/>` },
  pod:       { cat: 'body', word: 'A round pod', svg: `<circle cx="50" cy="52" r="34" fill="#38C6B5" stroke="#1E8578" stroke-width="5"/><circle cx="50" cy="48" r="13" fill="#E6FBFF" stroke="#1E8578" stroke-width="4"/><circle cx="45" cy="44" r="4" fill="#fff"/>` },
  hull:      { cat: 'body', word: 'A boat', svg: `<path d="M8 40 L92 40 L78 80 L22 80Z" fill="#B07A45" stroke="#7A4B2A" stroke-width="5" stroke-linejoin="round"/><rect x="12" y="48" width="76" height="8" fill="#FFD43B"/>` },
  wheels:    { cat: 'add', word: 'Wheels', svg: `<rect x="20" y="46" width="60" height="8" rx="4" fill="#5C5277"/><circle cx="26" cy="54" r="18" fill="#2A1F45"/><circle cx="74" cy="54" r="18" fill="#2A1F45"/><circle cx="26" cy="54" r="7" fill="#FFD43B"/><circle cx="74" cy="54" r="7" fill="#FFD43B"/>` },
  wings:     { cat: 'add', word: 'Wings', svg: `<path d="M50 52 Q20 14 4 30 Q14 52 50 60Z" fill="#9775FA" stroke="#5B2D91" stroke-width="4"/><path d="M50 52 Q80 14 96 30 Q86 52 50 60Z" fill="#FFD43B" stroke="#C7951B" stroke-width="4"/>` },
  balloon:   { cat: 'add', word: 'A balloon', svg: `<path d="M50 66 Q46 80 52 96" stroke="#5C5277" stroke-width="3" fill="none"/><ellipse cx="50" cy="36" rx="26" ry="30" fill="#FF6B6B" stroke="#C94242" stroke-width="4"/><path d="M38 22 q6 -8 14 -6" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M45 66 L55 66 L50 72Z" fill="#C94242"/>` },
  spring:    { cat: 'add', word: 'A spring', svg: `<path d="M50 12 L72 22 L28 34 L72 46 L28 58 L72 70 L50 80" stroke="#8A82A3" stroke-width="8" fill="none" stroke-linejoin="round" stroke-linecap="round"/><rect x="26" y="80" width="48" height="10" rx="5" fill="#5C5277"/>` },
  propeller: { cat: 'add', word: 'A propeller', svg: `<g class="prop-spin" style="transform-origin:50px 50px"><ellipse cx="50" cy="26" rx="10" ry="24" fill="#4DABF7" stroke="#1C6FB0" stroke-width="4"/><ellipse cx="50" cy="74" rx="10" ry="24" fill="#4DABF7" stroke="#1C6FB0" stroke-width="4"/></g><circle cx="50" cy="50" r="9" fill="#FFD43B" stroke="#C7951B" stroke-width="4"/>` },
  sail:      { cat: 'add', word: 'A sail', svg: `<line x1="40" y1="8" x2="40" y2="92" stroke="#7A4B2A" stroke-width="6"/><path d="M44 12 L88 78 L44 78Z" fill="#fff" stroke="#4DABF7" stroke-width="4"/><path d="M44 50 L66 50" stroke="#4DABF7" stroke-width="5"/>` },
  lights:    { cat: 'add', word: 'Lights', svg: `<path d="M6 30 Q50 62 94 30" stroke="#5C5277" stroke-width="3" fill="none"/><g stroke="#5C5277" stroke-width="2"><circle cx="18" cy="42" r="9" fill="#FF6B6B"/><circle cx="38" cy="50" r="9" fill="#FFD43B"/><circle cx="62" cy="50" r="9" fill="#69DB7C"/><circle cx="82" cy="42" r="9" fill="#4DABF7"/></g>` },
};
const SLOT_DEFS = {
  top:    { left: '32%', top: '2%',  accepts: 'add' },
  body:   { left: '32%', top: '34%', accepts: 'body' },
  bottom: { left: '32%', top: '66%', accepts: 'add' },
  side:   { left: '66%', top: '34%', accepts: 'add' },
};
const LUMI_IDEA = { body: 'box', bottom: 'wheels', top: 'balloon' };

const partSVG = id => `<svg viewBox="0 0 100 100" width="100%" height="100%" aria-hidden="true">${PARTS[id].svg}</svg>`;

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="isky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFC371"/><stop offset=".6" stop-color="#FFE3A3"/><stop offset="1" stop-color="#FFF4D6"/></linearGradient>
    <linearGradient id="iriv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FD0F5"/><stop offset="1" stop-color="#2E8FCB"/></linearGradient>
    <linearGradient id="ibank" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD06F"/><stop offset="1" stop-color="#4E9440"/></linearGradient>
    <linearGradient id="iwood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C98B4E"/><stop offset="1" stop-color="#8D5428"/></linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#isky)"/>
  <g opacity=".22" fill="none" stroke="#B35F00" stroke-width="14">
    <circle cx="1460" cy="120" r="60" stroke-dasharray="20 14"/><circle cx="1360" cy="210" r="36" stroke-dasharray="14 10"/><circle cx="140" cy="90" r="44" stroke-dasharray="16 12"/>
  </g>
  <g fill="#fff" opacity=".8"><ellipse cx="760" cy="110" rx="110" ry="30"/><ellipse cx="820" cy="92" rx="60" ry="34"/></g>
  <path d="M0 560 L640 560 Q660 600 640 900 L0 900Z" fill="url(#ibank)"/>
  <path d="M1600 560 L980 560 Q950 600 975 900 L1600 900Z" fill="url(#ibank)"/>
  <path d="M640 560 Q660 600 640 900 L975 900 Q950 600 980 560Z" fill="url(#iriv)"/>
  <g stroke="#CDF1FF" stroke-width="7" fill="none" stroke-linecap="round" opacity=".9"><path d="M690 640 q30 -14 60 0 t60 0"/><path d="M720 740 q30 -14 60 0 t60 0 t60 0"/><path d="M700 840 q30 -14 60 0 t60 0"/></g>
  <g fill="#7A4B2A"><rect x="620" y="540" width="26" height="70" rx="6"/><rect x="972" y="540" width="26" height="70" rx="6"/></g>
  <!-- workbench -->
  <rect x="60" y="520" width="520" height="34" rx="10" fill="url(#iwood)" stroke="#7A4B2A" stroke-width="5"/>
  <rect x="90" y="554" width="26" height="140" fill="#8D5428"/><rect x="524" y="554" width="26" height="140" fill="#8D5428"/>
  <g transform="translate(470 470)"><rect width="70" height="50" rx="8" fill="#E4572E"/><rect x="10" y="-10" width="50" height="14" rx="5" fill="#B53A1A"/></g>
  <!-- delivery spot on the far bank -->
  <g transform="translate(1390 430)"><rect x="-8" y="0" width="16" height="140" fill="#7A4B2A"/><rect x="-60" y="-50" width="120" height="70" rx="20" fill="#8A5CF6" stroke="#5B2D91" stroke-width="5"/><rect x="60" y="-40" width="10" height="44" fill="#FF6B6B"/><path d="M70 -40 L100 -30 L70 -20Z" fill="#FF6B6B"/></g>
  <g fill="#F6A6C1"><circle cx="1150" cy="640" r="10"/><circle cx="1172" cy="652" r="8"/><circle cx="300" cy="780" r="10"/></g>
  <g fill="#4E9440"><path d="M1240 600 q10 -40 20 0 q10 -36 20 0"/><path d="M200 620 q10 -40 20 0 q10 -36 20 0"/></g>
</svg>`;

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.style.background = 'linear-gradient(#FFC371, #4E9440)';
    const box = h('div', { class: 'scene-box m-inv' });
    box.append(svg(BG));
    box.append(h('style', {}, `
      .m-inv .plate { position:absolute; left:6%; top:20%; width:24%; aspect-ratio:1; background:#1C6FB0; border-radius:26px; border:6px solid #fff; box-shadow:0 12px 24px rgba(40,20,0,.3);
        background-image: linear-gradient(rgba(255,255,255,.12) 2px, transparent 2px), linear-gradient(90deg, rgba(255,255,255,.12) 2px, transparent 2px); background-size: 12.5% 12.5%; }
      .m-inv .machine { position:absolute; inset:0; }
      .m-inv .islot { position:absolute; width:34%; aspect-ratio:1; border-radius:18px; border:4px dashed rgba(255,255,255,.8); background:rgba(255,255,255,.1); display:grid; place-items:center; }
      .m-inv .islot.filled { border-color:transparent; background:transparent; cursor:pointer; }
      .m-inv .islot.filled svg { animation: pop .35s; }
      .m-inv .islot .plus { color:rgba(255,255,255,.85); font-size:clamp(1rem,2.4vw,2rem); font-weight:800; }
      .m-inv .tray { position:absolute; left:2%; right:2%; top:79%; height:19%; background:rgba(255,255,255,.9); border-radius:26px; box-shadow:0 10px 20px rgba(40,20,0,.25); display:flex; align-items:center; justify-content:space-around; padding:0 1%; }
      .m-inv .part { width:8.5%; aspect-ratio:1; border-radius:18px; background:#FFF6DE; border:4px solid #FFE7A0; padding:.6%; box-shadow:0 5px 0 #E8C977; }
      .m-inv .part.body { background:#EAF7FF; border-color:#BDE3FA; box-shadow:0 5px 0 #9CCDEB; }
      .m-inv .idea { position:absolute; left:39%; top:4%; width:22%; background:#fff; border-radius:22px; padding:1%; box-shadow:0 10px 20px rgba(40,20,0,.25); text-align:center; transform:rotate(2deg); }
      .m-inv .idea .ttl { font-family:var(--font-fun); font-weight:800; color:#B35F00; font-size:clamp(.8rem,1.5vw,1.2rem); display:flex; align-items:center; justify-content:center; gap:6px; }
      .m-inv .idea .mini { position:relative; width:58%; aspect-ratio:1; margin:0 auto; }
      .m-inv .idea .mini > div { position:absolute; width:34%; aspect-ratio:1; }
      .m-inv .idea .copy { margin-top:4%; font-size:clamp(.75rem,1.3vw,1rem); padding:6px 14px; }
      .m-inv .try { position:absolute; left:8%; top:63%; width:20%; font-size:clamp(1rem,2vw,1.6rem); background:radial-gradient(circle at 35% 30%,#B8F5C4,#3E9B5F 70%); color:#fff; box-shadow:0 6px 0 #2A6E42; }
      .m-inv .try:disabled { filter:grayscale(.8); opacity:.55; }
      .m-inv .flyer { position:absolute; z-index:20; pointer-events:none; }
      .m-inv .flyer .islot { border:none; background:transparent; }
      .m-inv .flyer .plus { display:none; }
      .m-inv .flyer .prop-spin { animation: spin .3s linear infinite; }
      .m-inv .parcel { position:absolute; width:26%; aspect-ratio:1; left:37%; top:-10%; z-index:2; }
      .m-inv .parcel-ground { position:absolute; left:31%; top:51%; width:5%; aspect-ratio:1; }
    `));
    stage.append(box);

    const PARCEL = `<svg viewBox="0 0 100 100" width="100%" height="100%" aria-hidden="true"><rect x="10" y="22" width="80" height="66" rx="8" fill="#E9B872" stroke="#9A6233" stroke-width="5"/><rect x="44" y="22" width="12" height="66" fill="#FF6B6B"/><path d="M50 22 q-20 -22 -26 -6 q10 8 26 6 q20 -22 26 -6 q-10 8 -26 6" fill="#FF6B6B"/></svg>`;
    const parcelGround = h('div', { class: 'parcel-ground', html: PARCEL });
    box.append(parcelGround);

    const lumi = ctx.char('lumi', 'bob');
    Object.assign(lumi.style, { left: '30%', top: '30%', height: '24%' });
    box.append(lumi);
    const novi = ctx.char('novi', 'bob');
    Object.assign(novi.style, { left: '69%', top: '44%', height: '22%' });
    box.append(novi);

    // build plate
    const plate = h('div', { class: 'plate', 'aria-label': 'Build plate' });
    const machine = h('div', { class: 'machine' });
    plate.append(machine);
    const build = { top: null, body: null, bottom: null, side: null };
    const slotEls = {};
    for (const [k, def] of Object.entries(SLOT_DEFS)) {
      const s = h('div', { class: 'islot', 'data-slot': k, role: 'button', 'aria-label': `${k} space`, style: { left: def.left, top: def.top } }, h('span', { class: 'plus' }, def.accepts === 'body' ? '▢' : '+'));
      s.addEventListener('click', () => { if (build[k] && !busy) { build[k] = null; sfx.soft(); renderSlots(); } });
      slotEls[k] = s; machine.append(s);
    }
    box.append(plate);

    let autoUsed = false, tested = null, tries = 0, busy = false, finished = false, placed = 0;

    function renderSlots() {
      for (const k of Object.keys(build)) {
        const s = slotEls[k];
        s.classList.toggle('filled', !!build[k]);
        s.innerHTML = build[k] ? partSVG(build[k]) : `<span class="plus">${SLOT_DEFS[k].accepts === 'body' ? '▢' : '+'}</span>`;
      }
      tryBtn.disabled = partsNow().length < 2 || busy;
    }
    const partsNow = () => Object.values(build).filter(Boolean);

    function put(partId, slotKey) {
      if (busy) return false;
      build[slotKey] = partId; placed++;
      sfx.place();
      say(PARTS[partId].word + '!', `inv-part-${partId}`);
      renderSlots();
      return true;
    }
    function firstSlotFor(partId) {
      const cat = PARTS[partId].cat;
      if (cat === 'body') return 'body';
      return ['bottom', 'top', 'side'].find(k => !build[k]) || 'side';
    }

    // parts tray
    const tray = h('div', { class: 'tray' });
    for (const id of Object.keys(PARTS)) {
      const p = h('button', { class: 'part draggable ' + PARTS[id].cat, 'aria-label': PARTS[id].word, html: partSVG(id) });
      let down = null, moved = false;
      p.addEventListener('pointerdown', e => { down = [e.clientX, e.clientY]; moved = false; });
      p.addEventListener('pointermove', e => { if (down && Math.hypot(e.clientX - down[0], e.clientY - down[1]) > 10) moved = true; });
      p.addEventListener('click', () => { if (!moved) put(id, firstSlotFor(id)); moved = false; });
      ctx.draggable(p, {
        clone: true,
        enabled: () => !busy,
        targets: () => Object.entries(slotEls).filter(([k]) => SLOT_DEFS[k].accepts === PARTS[id].cat).map(([, el]) => el),
        onDrop: (slot) => { put(id, slot.dataset.slot); return true; },
      });
      tray.append(p);
    }
    box.append(tray);

    // LUMI's idea card
    const mini = h('div', { class: 'mini' });
    for (const [k, id] of Object.entries(LUMI_IDEA)) mini.append(h('div', { style: { left: SLOT_DEFS[k].left, top: SLOT_DEFS[k].top }, html: partSVG(id) }));
    const copyBtn = h('button', { class: 'btn yellow copy' }, "🔧 Build LUMI's idea");
    copyBtn.addEventListener('click', () => {
      if (busy) return;
      autoUsed = true;
      for (const k of Object.keys(build)) build[k] = LUMI_IDEA[k] || null;
      sfx.place(); renderSlots();
      say("Here is LUMI's idea, all built!", 'inv-copy');
    });
    box.append(h('div', { class: 'idea' }, h('div', { class: 'ttl' }, '💡 LUMI'), mini, copyBtn));

    const tryBtn = h('button', { class: 'btn try', disabled: true }, '▶ Try it!');
    tryBtn.addEventListener('click', tryIt);
    box.append(tryBtn);

    function mode(parts) {
      if (parts.some(p => ['balloon', 'wings', 'propeller'].includes(p))) return 'fly';
      if (parts.includes('spring')) return 'bounce';
      if (parts.some(p => ['hull', 'sail'].includes(p))) return 'float';
      if (parts.includes('wheels')) return 'zoom';
      return 'hop';
    }

    async function tryIt() {
      const parts = partsNow();
      if (parts.length < 2 || busy) return;
      busy = true; tries++;
      tested = { ...build };
      renderSlots();
      stage.querySelector('.finish-btn')?.remove();
      const br = box.getBoundingClientRect(), pr = plate.getBoundingClientRect();
      const flyer = h('div', { class: 'flyer', style: { left: (pr.left - br.left) + 'px', top: (pr.top - br.top) + 'px', width: pr.width + 'px', height: pr.height + 'px' } });
      const clone = machine.cloneNode(true);
      clone.style.position = 'absolute'; clone.style.inset = '0';
      flyer.append(clone, h('div', { class: 'parcel', html: PARCEL }));
      box.append(flyer);
      parcelGround.style.visibility = 'hidden';
      machine.style.visibility = 'hidden';
      const dx = br.width * 0.64, W = br.height;
      const m = mode(parts);
      let frames;
      if (m === 'fly') frames = [[0, 0], [dx * .2, -W * .18], [dx * .5, -W * .26], [dx * .8, -W * .16], [dx, 0]];
      else if (m === 'bounce') frames = [[0, 0], [dx * .17, -W * .2], [dx * .33, 0], [dx * .5, -W * .24], [dx * .67, 0], [dx * .84, -W * .18], [dx, 0]];
      else if (m === 'float') frames = [[0, 0], [dx * .3, W * .22], [dx * .5, W * .25], [dx * .7, W * .22], [dx, 0]];
      else if (m === 'zoom') frames = [[0, 0], [dx * .3, 0], [dx * .55, -W * .14], [dx * .8, -W * .04], [dx, 0]];
      else frames = [[0, 0], [dx * .5, -W * .16], [dx, 0]];
      sfx.whoosh();
      const say1 = say({ fly: 'Up, up and away!', bounce: 'Boing, boing, boing!', float: 'Splish, splash, it floats!', zoom: 'Vroom! Zoom!', hop: 'Hop, hop, over the river!' }[m], `inv-go-${m}`);
      const anim = flyer.animate(frames.map(([x, y], i) => ({ transform: `translate(${x}px, ${y}px) rotate(${m === 'fly' ? (i % 2 ? -5 : 5) : 0}deg)` })), { duration: 3000, easing: 'ease-in-out', fill: 'forwards' });
      await anim.finished.catch(() => {});
      if (ctx.signal.aborted) return;
      sfx.fanfare();
      novi.classList.add('hop'); setTimeout(() => novi.classList.remove('hop'), 1300);
      await say1;
      await say('Your invention got the parcel across! NOVI says thank you!', 'inv-arrived');
      flyer.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 500, fill: 'forwards' });
      await wait(500);
      flyer.remove();
      parcelGround.style.visibility = '';
      machine.style.visibility = '';
      busy = false; renderSlots();
      if (tries === 1) say('You can change it and try again, or tap I\'m finished.', 'inv-again');
      ctx.showFinish("I'm finished ✓", finish);
    }

    function outcomeFor(b) {
      const parts = Object.values(b).filter(Boolean).sort();
      const idea = Object.values(LUMI_IDEA).sort();
      const same = parts.length === idea.length && parts.every((p, i) => p === idea[i]);
      if (same) return 'copied';
      if (autoUsed) {
        // auto-built LUMI's idea and changed only one part → still LUMI's machine
        const diff = parts.filter(p => !idea.includes(p)).length + idea.filter(p => !parts.includes(p)).length;
        if (diff <= 1) return 'copied';
      }
      return parts.length >= 2 ? 'own_invention' : 'idle';
    }

    function finish() {
      if (finished || busy) return;
      finished = true;
      if (!tested) return ctx.done('idle', { parts: partsNow(), placed });
      ctx.done(outcomeFor(tested), { parts: Object.values(tested).filter(Boolean), tries, autoUsed });
    }

    let reminders = 0;
    ctx.idle(25000, function remind() {
      reminders++;
      if (reminders === 1 && !tested) say('Drag parts onto the blue plate to build a machine.', 'inv-remind');
      else if (!finished && !busy) ctx.showFinish("I'm finished ✓", finish);
      ctx.idle(25000, remind);
    });

    renderSlots();
    (async () => {
      await wait(400);
      await say(`Hi ${ctx.childName}! NOVI is waiting for this parcel, across the river.`, 'inv-1');
      await say('Build a machine to carry it! Drag parts onto the blue plate. Then press Try it!', 'inv-2');
      await say('You can make your own idea, or build LUMI\'s idea.', 'inv-3');
    })();
  },
};
