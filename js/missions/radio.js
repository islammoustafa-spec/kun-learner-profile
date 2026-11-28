// World 5 · Transferable Capabilities — "BETTI's Radio" (Communicator).
// The child sees a secret picture BETTI cannot see, and tells BETTI about it with picture tiles
// (colour · thing · place). BETTI draws exactly what was sent.
//   all three parts sent clearly on the first send   → clear
//   BETTI asked "Tell me more?" and the child completed it → added_more
//   stopped / nothing                                  → stopped / idle

const COLORS = {
  red: { hex: '#FF6B6B', word: 'Red' }, yellow: { hex: '#FFD43B', word: 'Yellow' },
  blue: { hex: '#4DABF7', word: 'Blue' }, green: { hex: '#69DB7C', word: 'Green' },
};
const THINGS = { ball: 'A ball', cat: 'A cat', car: 'A car' };
const PLACES = { tree: 'Under a tree', boat: 'On a boat', house: 'By a house' };
const SECRETS = [
  { color: 'red', thing: 'ball', place: 'tree' },
  { color: 'yellow', thing: 'cat', place: 'boat' },
  { color: 'blue', thing: 'car', place: 'house' },
];

function thingSVG(thing, fill, stroke = '#3B2A5C') {
  if (thing === 'ball') return `<circle r="22" fill="${fill}" stroke="${stroke}" stroke-width="3"/><path d="M-20 -6 Q0 6 20 -6 M-14 14 Q0 2 14 14" stroke="#fff" stroke-width="4" fill="none" opacity=".85"/>`;
  if (thing === 'cat') return `<path d="M-26 14 Q-34 -4 -22 -8" stroke="${stroke}" stroke-width="5" fill="none" stroke-linecap="round"/><ellipse cx="-6" cy="10" rx="22" ry="14" fill="${fill}" stroke="${stroke}" stroke-width="3"/><path d="M6 -20 L10 -34 L18 -22 L26 -34 L30 -18Z" fill="${fill}" stroke="${stroke}" stroke-width="3" stroke-linejoin="round"/><circle cx="18" cy="-10" r="15" fill="${fill}" stroke="${stroke}" stroke-width="3"/><circle cx="13" cy="-12" r="2.4" fill="${stroke}"/><circle cx="23" cy="-12" r="2.4" fill="${stroke}"/><path d="M15 -5 q3 3 6 0" stroke="${stroke}" stroke-width="2" fill="none"/>`;
  if (thing === 'car') return `<path d="M-28 6 L-28 -6 Q-26 -10 -18 -10 L-12 -22 Q-10 -26 -4 -26 L12 -26 Q18 -26 20 -20 L24 -10 Q30 -10 30 -4 L30 6Z" fill="${fill}" stroke="${stroke}" stroke-width="3" stroke-linejoin="round"/><path d="M-8 -12 L-4 -22 L4 -22 L4 -12Z M8 -12 L8 -22 L14 -22 L18 -12Z" fill="#E6F6FF"/><circle cx="-16" cy="8" r="8" fill="#3B2A5C"/><circle cx="18" cy="8" r="8" fill="#3B2A5C"/><circle cx="-16" cy="8" r="3" fill="#ddd"/><circle cx="18" cy="8" r="3" fill="#ddd"/>`;
  return '';
}

function placeSVG(place) {
  if (place === 'tree') return `<rect x="56" y="70" width="18" height="62" rx="6" fill="#9C6638"/><circle cx="65" cy="58" r="34" fill="#4FA65A"/><circle cx="42" cy="72" r="20" fill="#62B86A"/><circle cx="90" cy="70" r="22" fill="#5BB063"/>`;
  if (place === 'boat') return `<rect x="0" y="118" width="200" height="42" fill="#5EC4F0"/><path d="M10 128 q15 -8 30 0 t30 0 t30 0 t30 0 t30 0 t30 0" stroke="#BDEBFF" stroke-width="4" fill="none"/><line x1="100" y1="30" x2="100" y2="108" stroke="#7A4B2A" stroke-width="5"/><path d="M104 34 L150 96 L104 96Z" fill="#fff" stroke="#9BB7D4" stroke-width="3"/><path d="M40 108 L160 108 L144 132 L56 132Z" fill="#B07A45" stroke="#7A4B2A" stroke-width="4" stroke-linejoin="round"/>`;
  if (place === 'house') return `<rect x="22" y="70" width="72" height="62" fill="#FFE7A0" stroke="#7A4B2A" stroke-width="4"/><path d="M14 74 L58 36 L102 74Z" fill="#8A5CF6" stroke="#5B2D91" stroke-width="4" stroke-linejoin="round"/><rect x="48" y="96" width="20" height="36" fill="#C98B4E"/><rect x="30" y="82" width="14" height="14" fill="#BDEBFF"/>`;
  return '';
}

const THING_POS = { tree: [118, 112], boat: [100, 92], house: [146, 112], none: [100, 108] };

/** Full picture. color/thing/place may be null (BETTI draws only what was told). */
function pictureSVG({ color, thing, place }, empty = false) {
  const ground = place === 'boat' ? '' : `<rect x="0" y="126" width="200" height="34" fill="#9FD86B"/>`;
  const [tx, ty] = THING_POS[place || 'none'];
  const fill = color ? COLORS[color].hex : '#FFFFFF';
  const th = thing ? `<g transform="translate(${tx} ${ty})">${thingSVG(thing, fill, color ? '#3B2A5C' : '#8A82A3')}</g>` : '';
  const q = empty || (!thing && !place) ? `<text x="100" y="95" text-anchor="middle" font-family="Baloo 2, sans-serif" font-size="54" font-weight="800" fill="#D5C9EF">?</text>` : '';
  return `<svg viewBox="0 0 200 160" width="100%" height="100%" aria-hidden="true"><rect width="200" height="160" rx="10" fill="#EAF7FF"/><circle cx="170" cy="28" r="14" fill="#FFD43B"/>${ground}${placeSVG(place)}${th}${q}</svg>`;
}

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="rwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5A3A9E"/><stop offset="1" stop-color="#8E6BD6"/></linearGradient>
    <linearGradient id="rfloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C98B4E"/><stop offset="1" stop-color="#9A6233"/></linearGradient>
    <radialGradient id="rlamp" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#FFF3C4" stop-opacity=".55"/><stop offset="1" stop-color="#FFF3C4" stop-opacity="0"/></radialGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#rwall)"/>
  <g stroke="#fff" stroke-width="5" fill="none" opacity=".09">
    <path d="M0 120 q50 -40 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0"/>
    <path d="M0 260 q50 -40 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0"/>
    <path d="M0 400 q50 -40 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0"/>
  </g>
  <path d="M520 0 L1080 0 L1260 900 L340 900Z" fill="url(#rlamp)"/>
  <g transform="translate(720 26)"><rect width="160" height="54" rx="14" fill="#2A1F45" stroke="#FFD43B" stroke-width="4"/><circle cx="26" cy="27" r="9" fill="#FF6B6B"/><text x="92" y="38" text-anchor="middle" font-family="Baloo 2, sans-serif" font-size="30" font-weight="800" fill="#FFD43B">ON AIR</text></g>
  <g><rect x="40" y="96" width="250" height="12" rx="5" fill="#7A4B2A"/><circle cx="80" cy="76" r="20" fill="#2A1F45"/><circle cx="80" cy="76" r="6" fill="#FFD43B"/><circle cx="130" cy="76" r="20" fill="#2A1F45"/><circle cx="130" cy="76" r="6" fill="#F4A6C8"/><rect x="170" y="54" width="16" height="42" fill="#69DB7C"/><rect x="188" y="60" width="16" height="36" fill="#4DABF7"/><rect x="206" y="50" width="16" height="46" fill="#FF9F43"/></g>
  <g><rect x="1310" y="96" width="250" height="12" rx="5" fill="#7A4B2A"/><path d="M1340 96 q10 -40 20 0 M1380 96 q10 -50 20 0" stroke="#69DB7C" stroke-width="10" fill="none"/><rect x="1440" y="56" width="40" height="40" rx="8" fill="#F4A6C8"/><rect x="1490" y="64" width="40" height="32" rx="8" fill="#FFD43B"/></g>
  <rect x="0" y="760" width="1600" height="140" fill="url(#rfloor)"/>
  <g stroke="#7A4B2A" stroke-width="3" opacity=".5"><line x1="0" y1="800" x2="1600" y2="800"/><line x1="0" y1="850" x2="1600" y2="850"/></g>
  <!-- folding screen so BETTI can't peek -->
  <g transform="translate(1060 150)"><path d="M0 0 L60 20 L60 560 L0 540Z" fill="#F4A6C8" stroke="#C2619A" stroke-width="5"/><path d="M60 20 L120 0 L120 540 L60 560Z" fill="#F9C5DD" stroke="#C2619A" stroke-width="5"/><g fill="#fff" opacity=".7"><circle cx="30" cy="120" r="10"/><circle cx="90" cy="200" r="10"/><circle cx="30" cy="320" r="10"/><circle cx="90" cy="420" r="10"/></g></g>
</svg>`;

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.style.background = 'linear-gradient(#5A3A9E, #9A6233)';
    const box = h('div', { class: 'scene-box m-radio' });
    box.append(svg(BG));
    box.append(h('style', {}, `
      .m-radio .secret { position:absolute; left:3%; top:13%; width:22%; background:#fff; border-radius:22px; padding:1% 1% 1.2%; box-shadow:0 12px 24px rgba(20,10,50,.35); transform:rotate(-3deg); text-align:center; }
      .m-radio .secret .lbl { font-family:var(--font-fun); font-weight:800; color:var(--purple); font-size:clamp(.8rem,1.5vw,1.2rem); }
      .m-radio .secret .pic { aspect-ratio:200/160; border-radius:14px; overflow:hidden; border:4px solid #FFD43B; }
      .m-radio .board { position:absolute; right:3%; top:12%; width:23%; background:#fff; border-radius:18px; padding:1%; box-shadow:0 12px 24px rgba(20,10,50,.35); border:6px solid #9C6638; }
      .m-radio .board .pic { aspect-ratio:200/160; border-radius:10px; overflow:hidden; }
      .m-radio .board .pic.drawing svg { animation: mradioDraw 1.2s ease-out; }
      @keyframes mradioDraw { from { clip-path: inset(0 100% 0 0); } to { clip-path: inset(0 0 0 0); } }
      .m-radio .rows { position:absolute; left:28%; top:9%; width:43%; display:grid; gap:2.2%; }
      .m-radio .row { display:flex; align-items:center; gap:2.5%; background:rgba(255,255,255,.16); border-radius:22px; padding:1.2% 2%; transition:box-shadow .3s; }
      .m-radio .row.ask { box-shadow:0 0 0 5px rgba(255,230,120,.95), 0 0 26px 8px rgba(255,230,120,.6); }
      .m-radio .row .ric { width:11%; aspect-ratio:1; border-radius:50%; background:#2A1F45; color:#FFD43B; display:grid; place-items:center; font-size:clamp(1rem,2.4vw,1.9rem); flex:none; }
      .m-radio .tile { flex:1; aspect-ratio:1; max-width:19%; border-radius:20px; background:#fff; border:5px solid #fff; box-shadow:0 6px 0 rgba(0,0,0,.18); display:grid; place-items:center; transition:transform .15s, border-color .15s; padding:6%; }
      .m-radio .tile:active { transform:translateY(3px); }
      .m-radio .tile.sel { border-color:#FFD43B; transform:translateY(-4px) scale(1.06); box-shadow:0 0 0 4px #FFD43B, 0 10px 0 rgba(0,0,0,.15); }
      .m-radio .tile, .m-radio .msg .slot2 { position:relative; }
      .m-radio .tile > *, .m-radio .msg .slot2 > * { position:absolute; inset:12%; width:auto; height:auto; }
      .m-radio .tile .dot, .m-radio .slot2 .dot { inset:14%; border-radius:50%; box-shadow: inset -6px -6px 0 rgba(0,0,0,.12); }
      .m-radio .tile .em, .m-radio .slot2 .em { display:grid; place-items:center; font-size:clamp(1.4rem,3.6vw,3rem); line-height:1; }
      .m-radio .radio { position:absolute; left:29%; top:63%; width:42%; height:33%; background:linear-gradient(#F09A2A,#D97B12); border-radius:34px; box-shadow:0 14px 0 #A85A08, 0 22px 30px rgba(20,10,50,.35); display:flex; align-items:center; gap:3%; padding:0 3%; }
      .m-radio .radio::before { content:''; position:absolute; left:8%; top:-16%; width:4px; height:20%; background:#2A1F45; transform:rotate(-20deg); border-radius:4px; }
      .m-radio .speaker { width:18%; aspect-ratio:1; border-radius:50%; background:repeating-radial-gradient(circle,#2A1F45 0 3px,#4A3B6B 3px 7px); border:5px solid #FFE7A0; flex:none; }
      .m-radio .msg { flex:1; display:flex; gap:4%; justify-content:center; }
      .m-radio .msg .slot2 { width:28%; aspect-ratio:1; border-radius:18px; background:#FFF6DE; border:4px dashed #A85A08; display:grid; place-items:center; padding:6%; }
      .m-radio .msg .slot2.full { border-style:solid; background:#fff; animation: pop .35s; }
      .m-radio .send { width:22%; aspect-ratio:1; border-radius:50%; background:radial-gradient(circle at 35% 30%,#B8F5C4,#3E9B5F 70%); border:6px solid #fff; box-shadow:0 8px 0 #2A6E42; color:#fff; font-family:var(--font-fun); font-weight:800; font-size:clamp(.8rem,1.8vw,1.5rem); display:grid; place-items:center; flex:none; }
      .m-radio .send:disabled { filter:grayscale(.7); opacity:.6; }
      .m-radio .send:active { transform:translateY(4px); box-shadow:0 3px 0 #2A6E42; }
      .m-radio .send.pulse { animation:pulse 1.2s ease-in-out infinite; }
      .m-radio .waves { position:absolute; left:50%; top:52%; font-size:clamp(1.5rem,3vw,2.5rem); pointer-events:none; animation: mradioWave 1s ease-out forwards; }
      @keyframes mradioWave { from { transform:translate(-50%,0) scale(.5); opacity:1; } to { transform:translate(250%,-120%) scale(1.5); opacity:0; } }
    `));
    stage.append(box);

    const secret = SECRETS[Math.floor(Math.random() * SECRETS.length)];
    box.append(h('div', { class: 'secret', 'aria-label': 'Your secret picture' },
      h('div', { class: 'lbl' }, '🤫 👁️'), h('div', { class: 'pic', html: pictureSVG(secret) })));
    const boardPic = h('div', { class: 'pic', html: pictureSVG({}, true) });
    box.append(h('div', { class: 'board', 'aria-label': "BETTI's drawing board" }, boardPic));

    const betti = ctx.char('betti', 'bob');
    Object.assign(betti.style, { right: '8%', top: '58%', height: '28%' });
    box.append(betti);

    const sel = { color: null, thing: null, place: null };
    let picks = 0, sends = 0, askedMore = false, finished = false;
    const rowsEl = h('div', { class: 'rows' });
    const rowEls = {};
    const slotEls = {};
    const tilesOf = {};

    const mkRow = (key, icon, entries) => {
      const row = h('div', { class: 'row', role: 'group', 'aria-label': key });
      row.append(h('span', { class: 'ric', 'aria-hidden': 'true' }, icon));
      tilesOf[key] = [];
      for (const [id, inner, word] of entries) {
        const t = h('button', { class: 'tile', 'aria-label': word, 'aria-pressed': 'false' }, inner);
        t.addEventListener('click', () => {
          picks++;
          sel[key] = sel[key] === id ? null : id;
          tilesOf[key].forEach(x => { const on = x === t && sel[key] === id; x.classList.toggle('sel', on); x.setAttribute('aria-pressed', on); });
          sfx.pop();
          say(word + (sel[key] ? '!' : ''), `com-tile-${id}`);
          updateMsg();
        });
        tilesOf[key].push(t);
        row.append(t);
      }
      rowEls[key] = row;
      rowsEl.append(row);
    };
    mkRow('color', '🎨', Object.entries(COLORS).map(([id, c]) => [id, h('span', { class: 'dot', style: { background: c.hex } }), c.word]));
    mkRow('thing', '⭐', Object.entries(THINGS).map(([id, w]) => [id, svg(`<svg viewBox="-36 -40 72 64" width="100%" height="100%">${thingSVG(id, '#E8DEFF', '#5B2D91')}</svg>`), w]));
    mkRow('place', '📍', Object.entries(PLACES).map(([id, w]) => [id, h('span', { class: 'em' }, { tree: '🌳', boat: '⛵', house: '🏠' }[id]), w]));
    box.append(rowsEl);

    const msg = h('div', { class: 'msg' });
    for (const k of ['color', 'thing', 'place']) { slotEls[k] = h('div', { class: 'slot2' }); msg.append(slotEls[k]); }
    const send = h('button', { class: 'send', disabled: true, 'aria-label': 'Send to BETTI' }, '📡');
    box.append(h('div', { class: 'radio' }, h('div', { class: 'speaker' }), msg, send));

    function updateMsg() {
      const tileClone = (k) => { const t = tilesOf[k].find(x => x.classList.contains('sel')); return t ? t.firstElementChild.cloneNode(true) : null; };
      for (const k of ['color', 'thing', 'place']) {
        const c = tileClone(k);
        slotEls[k].replaceChildren(...(c ? [c] : []));
        slotEls[k].classList.toggle('full', !!c);
      }
      const any = sel.color || sel.thing || sel.place;
      send.disabled = !any;
      send.classList.toggle('pulse', !!any);
    }

    send.addEventListener('click', async () => {
      if (finished || send.disabled) return;
      sends++;
      sfx.whoosh();
      const w = h('div', { class: 'waves', 'aria-hidden': 'true' }, '〰️📶');
      box.append(w); setTimeout(() => w.remove(), 1000);
      Object.values(rowEls).forEach(r => r.classList.remove('ask'));
      send.disabled = true;
      await wait(700);
      boardPic.classList.remove('drawing'); void boardPic.offsetWidth;
      boardPic.innerHTML = pictureSVG({ ...sel });
      boardPic.classList.add('drawing');
      sfx.sparkle();
      await wait(1300);
      const match = sel.color === secret.color && sel.thing === secret.thing && sel.place === secret.place;
      if (match) {
        finished = true;
        stage.querySelector('.finish-btn')?.remove();
        sfx.fanfare();
        betti.classList.add('hop');
        await say('I drew it! Is it just like your picture? Thank you for telling me so clearly!', 'com-match');
        ctx.done(askedMore ? 'added_more' : 'clear', { sends, picks, secret });
        return;
      }
      askedMore = true;
      // BETTI kindly asks about one part (thing first, then colour, then place)
      let key, line;
      if (sel.thing !== secret.thing) { key = 'thing'; line = sel.thing ? `I drew ${THINGS[sel.thing].toLowerCase()}. What is in your picture? Tell me more!` : 'What is in your picture? Tell me more!'; }
      else if (sel.color !== secret.color) { key = 'color'; line = sel.color ? `I made it ${COLORS[sel.color].word.toLowerCase()}. What colour is it? Tell me more!` : 'What colour is it? Tell me more!'; }
      else { key = 'place'; line = 'Where is it? Tell me more!'; }
      rowEls[key].classList.add('ask');
      send.disabled = false;
      await say(line, `com-more-${key}`);
      later(() => { if (!finished) ctx.showFinish("I'm finished ✓", stopNow); }, 15000);
    });

    function stopNow() {
      if (finished) return;
      finished = true;
      ctx.done(sends > 0 || picks > 0 ? 'stopped' : 'idle', { sends, picks, secret });
    }

    let reminders = 0;
    ctx.idle(24000, function remind() {
      reminders++;
      if (reminders === 1 && !sends) say('Tap the pictures to tell BETTI about your secret picture.', 'com-remind');
      else if (!finished) ctx.showFinish("I'm finished ✓", stopNow);
      ctx.idle(24000, remind);
    });

    (async () => {
      await wait(400);
      await say(`Hi ${ctx.childName}! This is your secret picture. BETTI can't see it!`, 'com-1');
      await say('Tap the pictures to tell BETTI what is in your picture. Then press the big green button to send it!', 'com-2');
    })();
  },
};
