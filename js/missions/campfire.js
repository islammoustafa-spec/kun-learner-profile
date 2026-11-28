// World 6 · Learning Conditions & Access — "Campfire Story" (support information only).
// The child chooses how to enjoy a short picture story: Listen (read aloud) or Look (pictures,
// turning pages themselves). Mostly Listen → "Hearing a story or instructions aloud helps";
// mostly Look → "Pictures to look at help". Not an attribute.

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="cf-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140B3A"/><stop offset=".6" stop-color="#2E1C6B"/><stop offset="1" stop-color="#4B2C7E"/></linearGradient>
    <radialGradient id="cf-glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFB547" stop-opacity=".75"/><stop offset="1" stop-color="#FFB547" stop-opacity="0"/></radialGradient>
    <radialGradient id="cf-moon" cx=".4" cy=".4" r=".6"><stop offset="0" stop-color="#FFFBE6"/><stop offset="1" stop-color="#F3E3A6"/></radialGradient>
    <linearGradient id="cf-ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F5A3C"/><stop offset="1" stop-color="#1D3A28"/></linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#cf-sky)"/>
  <circle cx="1380" cy="140" r="70" fill="url(#cf-moon)"/><circle cx="1405" cy="125" r="62" fill="#2A1A63" opacity=".0"/>
  <g fill="#FFF6C8">
    <circle cx="120" cy="90" r="3"/><circle cx="260" cy="170" r="2.5"/><circle cx="400" cy="70" r="3.5"/><circle cx="560" cy="140" r="2"/><circle cx="700" cy="60" r="3"/>
    <circle cx="860" cy="120" r="2.5"/><circle cx="1000" cy="80" r="3"/><circle cx="1140" cy="170" r="2"/><circle cx="1240" cy="60" r="2.5"/><circle cx="1520" cy="250" r="3"/>
    <circle cx="80" cy="260" r="2"/><circle cx="640" cy="230" r="2"/><circle cx="1500" cy="60" r="2"/>
  </g>
  <path d="M0 520 L120 400 L230 500 L360 360 L500 520 L640 420 L760 520 L900 380 L1040 520 L1180 410 L1320 520 L1450 390 L1600 510 V900 H0Z" fill="#1E2F52"/>
  <path d="M0 600 Q400 540 800 580 T1600 570 V900 H0Z" fill="url(#cf-ground)"/>
  <ellipse cx="800" cy="760" rx="420" ry="190" fill="url(#cf-glow)"/>
  <!-- logs to sit on -->
  <g><rect x="250" y="760" width="260" height="56" rx="28" fill="#7A4B2A"/><ellipse cx="510" cy="788" rx="22" ry="28" fill="#C98B4E"/><ellipse cx="510" cy="788" rx="12" ry="16" fill="#9A6233"/></g>
  <g><rect x="1090" y="760" width="260" height="56" rx="28" fill="#7A4B2A"/><ellipse cx="1090" cy="788" rx="22" ry="28" fill="#C98B4E"/><ellipse cx="1090" cy="788" rx="12" ry="16" fill="#9A6233"/></g>
  <!-- fire pit -->
  <g><ellipse cx="800" cy="840" rx="130" ry="30" fill="#4A4A5A"/>
    <g fill="#6E6E80"><ellipse cx="690" cy="840" rx="26" ry="16"/><ellipse cx="740" cy="856" rx="26" ry="16"/><ellipse cx="800" cy="862" rx="26" ry="16"/><ellipse cx="860" cy="856" rx="26" ry="16"/><ellipse cx="910" cy="840" rx="26" ry="16"/></g>
    <rect x="720" y="815" width="160" height="22" rx="11" fill="#7A4B2A" transform="rotate(12 800 826)"/><rect x="720" y="815" width="160" height="22" rx="11" fill="#8D5A30" transform="rotate(-12 800 826)"/></g>
  <!-- tents in the dark -->
  <path d="M60 640 L170 470 L290 640Z" fill="#6B4E8C" opacity=".8"/>
  <path d="M1330 640 L1440 480 L1560 640Z" fill="#6B4E8C" opacity=".8"/>
</svg>`;

const STYLE = `
.cf .flames { position:absolute; left:50%; top:76%; width:9%; aspect-ratio: .8; transform: translate(-50%,-75%); pointer-events:none; }
.cf .flames svg { width:100%; height:100%; overflow: visible; }
.cf .flame { transform-origin: 50% 100%; animation: cfFlick 1s ease-in-out infinite alternate; }
.cf .flame.f2 { animation-duration: .8s; animation-delay: -.3s; }
.cf .flame.f3 { animation-duration: 1.2s; animation-delay: -.6s; }
@keyframes cfFlick { 0% { transform: scale(1, 1) skewX(0); } 50% { transform: scale(.92, 1.08) skewX(4deg); } 100% { transform: scale(1.05, .95) skewX(-4deg); } }
.cf .book { position:absolute; left:50%; top:5%; width:50%; aspect-ratio: 16 / 10; transform: translateX(-50%); background:#FFF8E6; border-radius: 22px; border: 8px solid #C98B4E; box-shadow: 0 20px 40px rgba(0,0,0,.45); overflow:hidden; }
.cf .page { position:absolute; inset:0; animation: cfTurn .6s ease-out; }
@keyframes cfTurn { from { opacity:0; transform: perspective(900px) rotateY(-25deg); } to { opacity:1; transform:none; } }
.cf .page svg { position:absolute; inset:0; width:100%; height:100%; }
.cf .page .char { height: 34%; }
.cf .page-text { position:absolute; left:0; right:0; bottom:0; background: rgba(255,255,255,.9); padding: 1.2% 3%; font-family: var(--font-fun); font-weight:700; font-size: clamp(.8rem, 1.7vw, 1.3rem); color: var(--ink); text-align:center; }
.cf .dots { position:absolute; left:50%; top:63.5%; transform: translateX(-50%); display:flex; gap: 10px; }
.cf .dots i { width: 14px; height: 14px; border-radius:50%; background: rgba(255,255,255,.35); }
.cf .dots i.on { background: #FFD43B; }
.cf .mode-btn { position:absolute; top:58%; width:15%; aspect-ratio: 1; border-radius: 30px; background:#fff; border: 6px solid #fff; box-shadow: 0 10px 24px rgba(0,0,0,.35); display:flex; flex-direction:column; align-items:center; justify-content:center; font-family: var(--font-fun); font-weight:800; color: var(--purple); font-size: clamp(.9rem, 2vw, 1.5rem); transition: transform .2s, border-color .2s; }
.cf .mode-btn .ic { font-size: clamp(2rem, 5.5vw, 4.4rem); line-height: 1; }
.cf .mode-btn:hover { transform: translateY(-4px); }
.cf .mode-btn.active { border-color: #FFD43B; background: #FFF6D6; }
.cf .mode-btn.listen { left: 3%; }
.cf .mode-btn.look { right: 3%; }
.cf .turn-btn { position:absolute; top:28%; width:7%; aspect-ratio:1; border-radius:50%; background:#FFD43B; color: var(--ink); font-size: clamp(1.4rem, 3.5vw, 2.8rem); font-weight:900; box-shadow: 0 6px 0 #c7951b; display:grid; place-items:center; animation: pop .3s; }
.cf .turn-btn.next { right: 18.5%; }
.cf .turn-btn.prev { left: 18.5%; background:#fff; box-shadow: 0 6px 0 #d5c9ef; }
`;

const FEATHER = (x, y, s = 1, r = 0) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><path d="M0 0 Q30 -60 10 -120 Q-30 -60 0 0Z" fill="#FFD43B" stroke="#E0A800" stroke-width="4"/><path d="M0 0 L8 -112" stroke="#E0A800" stroke-width="3"/></g>`;

const PAGES = [
  { text: 'LEXI was flying over the camp. Whoosh! The wind blew away a shiny yellow feather.',
    lexi: { left: '18%', top: '18%' },
    art: `<rect width="1600" height="1000" fill="#BFE6FF"/><g fill="#fff"><ellipse cx="300" cy="200" rx="160" ry="50"/><ellipse cx="1200" cy="160" rx="180" ry="56"/></g>
      <path d="M0 760 Q400 680 800 740 T1600 720 V1000 H0Z" fill="#8BCB6A"/><path d="M200 800 L320 620 L450 800Z" fill="#F2D49A" stroke="#B9873F" stroke-width="8"/>
      <path d="M700 380 q120 -60 240 0 t240 0 M760 480 q100 -50 200 0 t200 0" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/>${FEATHER(1250, 470, 1.6, 40)}` },
  { text: 'LEXI looked in the tall grass. There were flowers and a little frog, but no feather.',
    lexi: { left: '58%', top: '14%' },
    art: `<rect width="1600" height="1000" fill="#DFF5D0"/><path d="M0 600 Q800 520 1600 600 V1000 H0Z" fill="#6DB255"/>
      <g stroke="#3E8A3A" stroke-width="16" stroke-linecap="round">${Array.from({ length: 16 }, (_, i) => `<path d="M${60 + i * 100} 1000 Q${40 + i * 100} 760 ${90 + i * 100} 560"/>`).join('')}</g>
      <g><circle cx="300" cy="640" r="34" fill="#FF8FAB"/><circle cx="300" cy="640" r="14" fill="#FFD43B"/><circle cx="1300" cy="600" r="34" fill="#9775FA"/><circle cx="1300" cy="600" r="14" fill="#FFD43B"/></g>
      <g transform="translate(820 760)"><ellipse rx="90" ry="62" fill="#69DB7C"/><circle cx="-40" cy="-54" r="26" fill="#69DB7C"/><circle cx="40" cy="-54" r="26" fill="#69DB7C"/><circle cx="-40" cy="-56" r="11" fill="#2A1F45"/><circle cx="40" cy="-56" r="11" fill="#2A1F45"/><path d="M-30 0 Q0 22 30 0" stroke="#2A1F45" stroke-width="7" fill="none"/></g>` },
  { text: 'LEXI looked by the river. A little fish splashed and said, "Look up!"',
    lexi: { left: '22%', top: '12%' },
    art: `<rect width="1600" height="1000" fill="#CDEBFF"/><path d="M0 520 Q800 460 1600 520 V1000 H0Z" fill="#7CC36E"/><path d="M0 640 Q800 580 1600 650 V1000 H0Z" fill="#4DABF7"/>
      <path d="M150 760 q60 -20 120 0 t120 0 M900 820 q60 -20 120 0 t120 0" stroke="#BDEBFF" stroke-width="10" fill="none" stroke-linecap="round"/>
      <g transform="translate(1050 700) rotate(-20)"><ellipse rx="110" ry="60" fill="#FFA94D"/><path d="M100 0 L180 -60 L180 60Z" fill="#FF922B"/><circle cx="-55" cy="-12" r="13" fill="#2A1F45"/></g>
      <g fill="#fff" opacity=".9"><circle cx="980" cy="560" r="16"/><circle cx="1010" cy="510" r="11"/><circle cx="1030" cy="470" r="7"/></g>
      <text x="1170" y="470" font-family="Baloo 2, sans-serif" font-size="80" font-weight="800" fill="#5B2D91">Look up!</text>` },
  { text: 'There was the feather, high in a tree! LEXI flew up and got it. Hooray!',
    lexi: { left: '40%', top: '10%' },
    art: `<rect width="1600" height="1000" fill="#FFE9B0"/><path d="M0 760 Q800 690 1600 760 V1000 H0Z" fill="#8BCB6A"/>
      <rect x="1080" y="380" width="80" height="420" rx="20" fill="#8D5A30"/><ellipse cx="1120" cy="300" rx="300" ry="210" fill="#4FA65A"/><ellipse cx="980" cy="350" rx="140" ry="110" fill="#62B86A"/>
      ${FEATHER(860, 330, 1.4, -20)}<g fill="#FFD43B"><path d="M300 200 l14 28 31 4 -23 21 6 30 -28 -15 -28 15 6 -30 -23 -21 31 -4z"/><path d="M1450 150 l10 20 22 3 -16 15 4 21 -20 -10 -20 10 4 -21 -16 -15 22 -3z"/></g>` },
];

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.classList.add('cf');
    stage.style.background = 'linear-gradient(#140B3A, #1D3A28)';
    stage.append(h('style', {}, STYLE));
    const box = h('div', { class: 'scene-box' });
    box.append(svg(BG));
    stage.append(box);

    const flames = h('div', { class: 'flames' });
    flames.innerHTML = `<svg viewBox="0 0 100 125" aria-hidden="true">
      <path class="flame" d="M50 125 C10 120 5 80 30 50 C35 70 45 70 42 40 C60 55 90 80 80 105 C76 118 64 125 50 125Z" fill="#FF7A3D"/>
      <path class="flame f2" d="M50 125 C25 120 22 95 38 75 C42 88 50 86 50 66 C64 80 76 98 70 112 C66 121 58 125 50 125Z" fill="#FFB547"/>
      <path class="flame f3" d="M50 125 C38 122 36 108 44 98 C47 106 52 104 53 92 C60 100 64 110 60 118 C57 123 54 125 50 125Z" fill="#FFE27A"/></svg>`;
    box.append(flames);

    const lexiFire = ctx.char('lexi', 'bob');
    Object.assign(lexiFire.style, { left: '21%', top: '71%', height: '13%' });
    box.append(lexiFire);
    const kuni = ctx.char('kuni');
    Object.assign(kuni.style, { left: '70%', top: '67%', height: '18%' });
    box.append(kuni);

    const book = h('div', { class: 'book', 'aria-live': 'polite' });
    const cover = svg(`<svg viewBox="0 0 1600 1000" style="position:absolute;inset:0;width:100%;height:100%" aria-hidden="true">
      <rect width="1600" height="1000" fill="#7B3FC4"/><rect x="60" y="60" width="1480" height="880" rx="40" fill="none" stroke="#FFD43B" stroke-width="14" stroke-dasharray="30 20"/>
      <text x="800" y="380" text-anchor="middle" font-family="Baloo 2, sans-serif" font-size="150" font-weight="800" fill="#FFE7A0">The Lost Feather</text>
      ${FEATHER(800, 800, 2.2, 15)}</svg>`);
    book.append(cover);
    box.append(book);
    const dots = h('div', { class: 'dots' }, PAGES.map(() => h('i')));
    box.append(dots);

    const listenBtn = h('button', { class: 'mode-btn listen', 'aria-label': 'Listen to the story' }, h('span', { class: 'ic' }, '👂'), 'Listen');
    const lookBtn = h('button', { class: 'mode-btn look', 'aria-label': 'Look at the pictures' }, h('span', { class: 'ic' }, '👀'), 'Look');
    box.append(listenBtn, lookBtn);

    let mode = null, page = -1, listenPages = 0, lookPages = 0, ended = false, runToken = 0;
    const seen = { listen: new Set(), look: new Set() };
    let nextBtn = null, prevBtn = null;

    function renderPage(i) {
      page = i;
      const P = PAGES[i];
      const el = h('div', { class: 'page' });
      el.append(svg(`<svg viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${P.art}</svg>`));
      const lx = ctx.char('lexi', 'bob'); Object.assign(lx.style, P.lexi); el.append(lx);
      if (mode === 'listen') el.append(h('div', { class: 'page-text' }, P.text));
      book.replaceChildren(el);
      [...dots.children].forEach((d, j) => d.classList.toggle('on', j <= i));
      sfx.whoosh();
      if (!seen[mode].has(i)) { seen[mode].add(i); mode === 'listen' ? listenPages++ : lookPages++; }
    }

    function clearTurnBtns() { nextBtn?.remove(); prevBtn?.remove(); nextBtn = prevBtn = null; }

    async function playListen() {
      const token = ++runToken;
      clearTurnBtns();
      let i = page < 0 || page >= PAGES.length - 1 && ended ? 0 : Math.max(page, 0);
      while (i < PAGES.length) {
        if (token !== runToken || ctx.signal.aborted) return;
        renderPage(i);
        await say(PAGES[i].text, `cf-p${i + 1}`);
        if (token !== runToken || ctx.signal.aborted) return;
        await wait(700);
        i++;
      }
      if (token === runToken) theEnd();
    }

    function showLook() {
      ++runToken;
      ctx.say('', null);
      if (page < 0) renderPage(0); else renderPage(page);
      drawTurnBtns();
    }
    function drawTurnBtns() {
      clearTurnBtns();
      nextBtn = h('button', { class: 'turn-btn next', 'aria-label': 'Next page' }, page >= PAGES.length - 1 ? '✓' : '›');
      nextBtn.addEventListener('click', () => {
        if (mode !== 'look') return;
        if (page >= PAGES.length - 1) return theEnd();
        renderPage(page + 1); drawTurnBtns();
      });
      box.append(nextBtn);
      if (page > 0) {
        prevBtn = h('button', { class: 'turn-btn prev', 'aria-label': 'Previous page' }, '‹');
        prevBtn.addEventListener('click', () => { if (mode === 'look' && page > 0) { renderPage(page - 1); drawTurnBtns(); } });
        box.append(prevBtn);
      }
    }

    function setMode(m) {
      if (ended) return;
      sfx.pop();
      mode = m;
      listenBtn.classList.toggle('active', m === 'listen');
      lookBtn.classList.toggle('active', m === 'look');
      if (m === 'listen') playListen(); else showLook();
    }
    listenBtn.addEventListener('click', () => setMode('listen'));
    lookBtn.addEventListener('click', () => setMode('look'));

    async function theEnd() {
      if (ended) return;
      ended = true; ++runToken; clearTurnBtns();
      sfx.fanfare();
      lexiFire.classList.add('hop');
      book.replaceChildren(svg(`<svg viewBox="0 0 1600 1000" style="position:absolute;inset:0;width:100%;height:100%" aria-hidden="true">
        <rect width="1600" height="1000" fill="#FFF3D1"/><text x="800" y="560" text-anchor="middle" font-family="Baloo 2, sans-serif" font-size="200" font-weight="800" fill="#7B3FC4">The End!</text>
        ${FEATHER(380, 760, 1.6, -25)}${FEATHER(1220, 760, 1.6, 25)}</svg>`));
      await say('The end! Thank you for story time by the campfire.', 'cf-end');
      finish();
    }

    function finish() {
      if (!listenPages && !lookPages) return ctx.done('idle', {});
      ctx.done(listenPages >= lookPages ? 'audio' : 'pictures', { listenPages, lookPages, lastMode: mode });
    }

    let reminders = 0;
    ctx.idle(24000, function remind() {
      reminders++;
      if (!mode && reminders === 1) say('Tap the ear to listen, or the eyes to look.', 'cf-remind');
      else if (!ended) ctx.showFinish("I'm finished ✓", () => { ended = true; ++runToken; finish(); });
      ctx.idle(24000, remind);
    });

    (async () => {
      await wait(400);
      await say(`Story time by the campfire, ${ctx.childName}!`, 'cf-1');
      if (mode) return;
      await say('Do you want to listen to the story, or look at the pictures? You can change any time.', 'cf-2');
    })();
  },
};
