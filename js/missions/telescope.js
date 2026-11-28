// World 4 · Interests & Aspirations — "The Big Telescope" (Curious explorer, official situation).
// The child picks a topic from a menu (a choice most children make → waits for confirmation).
// Narration never suggests a topic: an adult-suggested topic is not counted.
//   picked a topic and explored → 'picked_topic' { firstTopic, topic, taps, switched, explored }
//   nothing picked              → 'idle'

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <radialGradient id="tsNight" cx=".5" cy=".2" r=".9"><stop offset="0" stop-color="#4A2F9A"/><stop offset=".6" stop-color="#2B1B5A"/><stop offset="1" stop-color="#160E33"/></radialGradient>
    <linearGradient id="tsWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E4A8C"/><stop offset="1" stop-color="#3B2D63"/></linearGradient>
    <linearGradient id="tsFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A5A3A"/><stop offset="1" stop-color="#4E3824"/></linearGradient>
    <linearGradient id="tsBrass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE08A"/><stop offset=".5" stop-color="#F2B233"/><stop offset="1" stop-color="#B8791A"/></linearGradient>
    <radialGradient id="tsMoon" cx=".4" cy=".4" r=".6"><stop offset="0" stop-color="#FFFBE6"/><stop offset="1" stop-color="#FFE08A"/></radialGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#tsNight)"/>
  <!-- dome ribs -->
  <path d="M0 0 H1600 V560 Q800 380 0 560Z" fill="none"/>
  <g fill="#fff">${Array.from({ length: 70 }, (_, i) => { const x = (i * 233) % 1600, y = (i * 137) % 520; const r = (i % 5) / 2 + 1; return `<circle cx="${x}" cy="${y}" r="${r}" opacity="${0.4 + (i % 4) * 0.15}"/>`; }).join('')}</g>
  <circle cx="1380" cy="130" r="64" fill="url(#tsMoon)"/><circle cx="1360" cy="118" r="10" fill="#F2D27A" opacity=".6"/><circle cx="1400" cy="150" r="7" fill="#F2D27A" opacity=".6"/>
  <path d="M220 90 l6 14 15 2 -11 10 3 15 -13 -7 -13 7 3 -15 -11 -10 15 -2z" fill="#FFD86B"/>
  <!-- observatory walls (curved) -->
  <path d="M0 560 Q800 470 1600 560 V900 H0Z" fill="url(#tsWall)"/>
  <g stroke="#2E2250" stroke-width="6" opacity=".6"><path d="M200 900 L240 540"/><path d="M560 900 L580 500"/><path d="M1040 900 L1020 500"/><path d="M1400 900 L1360 540"/></g>
  <!-- round windows -->
  <g><circle cx="110" cy="650" r="46" fill="#FFD86B" stroke="#2E2250" stroke-width="8"/><circle cx="1490" cy="650" r="46" fill="#FFD86B" stroke="#2E2250" stroke-width="8"/>
     <path d="M110 604 V696 M64 650 H156 M1490 604 V696 M1444 650 H1536" stroke="#2E2250" stroke-width="6"/></g>
  <path d="M0 780 Q800 720 1600 780 V900 H0Z" fill="url(#tsFloor)"/>
  <g stroke="#3E2A18" stroke-width="3" opacity=".5"><path d="M0 820 Q800 760 1600 820"/><path d="M0 860 Q800 800 1600 860"/></g>
  <!-- star map on wall -->
  <rect x="1150" y="600" width="160" height="110" rx="10" fill="#1F1640" stroke="#F2B233" stroke-width="5"/>
  <g fill="#FFD86B"><circle cx="1180" cy="630" r="4"/><circle cx="1220" cy="650" r="4"/><circle cx="1260" cy="625" r="4"/><circle cx="1290" cy="670" r="4"/><circle cx="1200" cy="685" r="4"/></g>
  <path d="M1180 630 L1220 650 L1260 625 M1220 650 L1290 670 M1220 650 L1200 685" stroke="#FFD86B" stroke-width="2" opacity=".7"/>
  <!-- the big telescope -->
  <g transform="translate(800 760)">
    <path d="M-120 0 L-40 -180 L40 -180 L120 0" fill="none" stroke="#2E2250" stroke-width="16" stroke-linecap="round"/>
    <circle cx="0" cy="-190" r="34" fill="url(#tsBrass)" stroke="#8A5A10" stroke-width="5"/>
    <g transform="rotate(-32 0 -190)">
      <rect x="-60" y="-236" width="330" height="92" rx="30" fill="url(#tsBrass)" stroke="#8A5A10" stroke-width="6"/>
      <rect x="250" y="-250" width="70" height="120" rx="20" fill="#5B2D91" stroke="#3D1C66" stroke-width="6"/>
      <rect x="-120" y="-220" width="70" height="60" rx="16" fill="#5B2D91" stroke="#3D1C66" stroke-width="6"/>
      <rect x="60" y="-236" width="20" height="92" fill="#B8791A" opacity=".6"/><rect x="160" y="-236" width="20" height="92" fill="#B8791A" opacity=".6"/>
    </g>
  </g>
</svg>`;

const TOPIC_SCENES = {
  animals: { label: 'Animals', icon: '🦁', bg: 'radial-gradient(circle at 50% 30%, #FFE8A3, #F2B65A 55%, #9BC46A 56%, #6FA54A)', items: [
    ['🦁', 'The lion says ROAR! Lions live in big families.'], ['🐘', 'Elephants use their long trunks like a hand.'], ['🦒', 'Giraffes have the longest necks of all animals.'], ['🐢', 'Turtles carry their homes on their backs.']] },
  space: { label: 'Space', icon: '🪐', bg: 'radial-gradient(circle at 40% 40%, #3D2C8D, #1A1240 70%)', items: [
    ['🪐', 'Saturn has beautiful rings around it.'], ['🌙', 'The moon shines with light from the sun.'], ['🚀', 'Rockets zoom up into space. Whoosh!'], ['⭐', 'Stars are giant balls of light, far, far away.']] },
  vehicles: { label: 'Vehicles', icon: '🚗', bg: 'linear-gradient(#AEE2FF 0 55%, #7BC46A 55% 70%, #666 70% 100%)', items: [
    ['🚗', 'Cars go beep beep on the road!'], ['🚂', 'Trains run on long metal tracks. Choo choo!'], ['✈️', 'Airplanes fly high above the clouds.'], ['🚒', 'Fire trucks have long ladders and loud sirens.']] },
  nature: { label: 'Plants & nature', icon: '🌻', bg: 'linear-gradient(#C9F0FF 0 50%, #9EDB78 50%)', items: [
    ['🌻', 'Sunflowers turn to face the sun.'], ['🐝', 'Bees visit flowers and make sweet honey.'], ['🍄', 'Mushrooms grow in shady, damp places.'], ['🌳', 'Trees grow from tiny seeds into giants.']] },
  music: { label: 'Music', icon: '🎵', bg: 'radial-gradient(circle at 50% 20%, #FFE08A, #F08A5D 50%, #8A3F9E)', items: [
    ['🥁', 'Boom, boom! Drums keep the beat.'], ['🎺', 'A trumpet goes toot toot when you blow it.'], ['🎹', 'A piano has black and white keys.'], ['🎸', 'A guitar makes music when you strum its strings.']] },
  building: { label: 'Building', icon: '🧱', bg: 'linear-gradient(#BDE6FF 0 60%, #E8C79A 60%)', items: [
    ['🧱', 'Bricks stack up to make strong walls.'], ['🏰', 'Castles have tall towers and thick walls.'], ['🏗️', 'Cranes lift heavy things up high.'], ['🌉', 'Bridges help us cross rivers.']] },
};
const ORDER = ['animals', 'space', 'vehicles', 'nature', 'music', 'building'];

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.classList.add('m-tele');
    stage.style.background = '#160E33';
    stage.append(h('style', {}, `
      .m-tele .ts-planet { position:absolute; width:13%; aspect-ratio:1; border-radius:50%; display:grid; place-items:center; border:5px solid rgba(255,255,255,.85);
        box-shadow: 0 0 24px 6px rgba(255,216,107,.35), inset -12px -12px 0 rgba(0,0,0,.15); animation: floaty 3.5s ease-in-out infinite; z-index:5; cursor:pointer; transition: transform .2s; }
      .m-tele .ts-planet:hover { transform: scale(1.08); }
      .m-tele .ts-planet .ic { font-size: clamp(1.8rem, 5vw, 4rem); line-height:1; }
      .m-tele .ts-planet .lb { position:absolute; bottom:-26%; left:50%; transform:translateX(-50%); white-space:nowrap; background:rgba(255,255,255,.92); color:#5B2D91; border-radius:99px; padding:2px 12px; font-family:var(--font-fun); font-weight:800; font-size:clamp(.75rem,1.4vw,1.1rem); }
      .m-tele .ts-menu.hide .ts-planet { transform: scale(0); opacity:0; pointer-events:none; transition: .4s; }
      .m-tele .ts-lens { position:absolute; left:50%; top:47%; width:49%; aspect-ratio:1; transform:translate(-50%,-50%) scale(.1); opacity:0; border-radius:50%; overflow:hidden; z-index:12;
        border:14px solid #F2B233; box-shadow: 0 0 0 10px #5B2D91, 0 0 60px 20px rgba(255,216,107,.5); transition: transform .6s cubic-bezier(.3,1.4,.5,1), opacity .4s; pointer-events:none; }
      .m-tele .ts-lens.open { transform:translate(-50%,-50%) scale(1); opacity:1; pointer-events:auto; }
      .m-tele .ts-lens::after { content:''; position:absolute; inset:0; border-radius:50%; pointer-events:none; background: radial-gradient(circle at 30% 25%, rgba(255,255,255,.35), transparent 30%), radial-gradient(circle, transparent 60%, rgba(0,0,0,.35)); }
      .m-tele .ts-thing { position:absolute; width:24%; aspect-ratio:1; display:grid; place-items:center; font-size: clamp(2.2rem, 7vw, 6rem); border-radius:50%; cursor:pointer; transition: transform .2s; }
      .m-tele .ts-thing.seen::before { content:'✨'; position:absolute; top:0; right:0; font-size:.35em; }
      .m-tele .ts-thing.boing { animation: tsBoing .7s ease-in-out; }
      @keyframes tsBoing { 30% { transform: scale(1.3) rotate(-8deg); } 60% { transform: scale(.95) rotate(6deg); } }
      .m-tele .ts-more { position:absolute; z-index:14; right:6%; bottom:6%; display:flex; align-items:center; gap:8px; background:#fff; border-radius:999px; padding:10px 18px; font-family:var(--font-fun); font-weight:800; color:#5B2D91; box-shadow:var(--shadow); font-size:clamp(.9rem,1.6vw,1.2rem); animation: pop .4s; }
      .m-tele .ts-more .lensic { width:34px; height:34px; border-radius:50%; border:5px solid #F2B233; background: radial-gradient(circle at 35% 35%, #fff, #BDE6FF); }
    `));
    const box = h('div', { class: 'scene-box' });
    box.append(svg(BG));
    stage.append(box);

    const lexi = ctx.char('lexi', 'bob');
    Object.assign(lexi.style, { left: '4%', top: '62%', height: '18%' });
    box.append(lexi);

    const menu = h('div', { class: 'ts-menu' });
    const planetPos = [[10, 12], [26, 30], [40, 8], [60, 26], [73, 6], [80, 36]];
    const planetColors = ['#F7B05B', '#6F5BD6', '#4DABF7', '#69C27A', '#F07F9C', '#E0A458'];
    ORDER.forEach((id, i) => {
      const T = TOPIC_SCENES[id];
      const p = h('button', { class: 'ts-planet', 'aria-label': T.label, style: { left: planetPos[i][0] + '%', top: planetPos[i][1] + '%', background: `radial-gradient(circle at 35% 30%, #fff8, ${planetColors[i]} 55%)`, animationDelay: (-i * .6) + 's' } },
        h('span', { class: 'ic' }, T.icon), h('span', { class: 'lb' }, T.label));
      p.addEventListener('click', () => pick(id));
      menu.append(p);
    });
    box.append(menu);

    const lens = h('div', { class: 'ts-lens', role: 'region', 'aria-label': 'Telescope view' });
    box.append(lens);

    let firstTopic = null, current = null, taps = 0, switched = 0, finishShown = false, moreBtn = null;
    const tapsBy = {};
    const order = [];

    async function pick(id) {
      sfx.whoosh();
      if (!firstTopic) firstTopic = id;
      if (current && current !== id) switched++;
      current = id;
      if (!order.includes(id)) order.push(id);
      tapsBy[id] = tapsBy[id] || 0;
      menu.classList.add('hide');
      lexi.style.left = '78%'; lexi.style.top = '64%';
      buildLens(id);
      await wait(80);
      lens.classList.add('open');
      setTimeout(() => sfx.sparkle(), 300);
      later(() => say(`${TOPIC_SCENES[id].label}! Tap anything you see.`, 'ts-in-' + id), 400);
    }

    function buildLens(id) {
      const T = TOPIC_SCENES[id];
      lens.style.background = T.bg;
      lens.replaceChildren();
      const pos = [[16, 20], [56, 16], [18, 56], [58, 56]];
      T.items.forEach(([emo, fact], i) => {
        const t = h('button', { class: 'ts-thing', 'aria-label': fact, style: { left: pos[i][0] + '%', top: pos[i][1] + '%' } }, emo);
        t.addEventListener('click', () => {
          taps++; tapsBy[id]++;
          t.classList.remove('boing'); void t.offsetWidth; t.classList.add('boing', 'seen');
          sfx.chime(i + (taps % 3)); sfx.pop();
          say(fact, `ts-${id}-${i}`);
          if (taps >= 2 && !moreBtn) showMore();
          if (taps >= 3 && !finishShown) { finishShown = true; later(() => ctx.showFinish("I'm finished ✓", finish), 2500); }
        });
        lens.append(t);
      });
    }

    function showMore() {
      moreBtn = h('button', { class: 'ts-more', 'aria-label': 'Look at something else' }, h('span', { class: 'lensic' }), 'Look again');
      moreBtn.addEventListener('click', () => {
        sfx.whoosh();
        lens.classList.remove('open');
        menu.classList.remove('hide');
        lexi.style.left = '4%'; lexi.style.top = '62%';
        moreBtn.remove(); moreBtn = null;
        say('What do you want to look at now?', 'ts-again');
      });
      box.append(moreBtn);
    }

    function finish() {
      if (!firstTopic) return ctx.done('idle', {});
      // topic = the one explored most; ties → the last chosen
      let topic = current, best = -1;
      for (const id of order) if (tapsBy[id] >= best) { best = tapsBy[id]; topic = id; }
      ctx.done('picked_topic', { firstTopic, topic, taps, switched, explored: order, tapsBy, supports: [] });
    }

    ctx.idle(24000, function remind() {
      if (!firstTopic) say('You can tap any planet to look through the telescope.', 'ts-remind');
      if (!finishShown) { finishShown = true; later(() => ctx.showFinish("I'm finished ✓", finish), 4000); }
      ctx.idle(24000, remind);
    });

    (async () => {
      await wait(400);
      await say(`Welcome to the star observatory, ${ctx.childName}!`, 'ts-1');
      await say('This big telescope can look at anything. What would you like to look at?', 'ts-2');
      await say('Tap a planet to choose.', 'ts-3');
    })();
  },
};
