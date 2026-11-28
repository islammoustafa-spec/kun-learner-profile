// World 2 · Learning Habits — "WIKI's Seed Plan" (Organised).
// WIKI shows three picture steps: 1 dig · 2 drop the seed · 3 water.
// Any order is accepted and the sunflower always grows.
//   first three tool actions exactly 1→2→3 → 'in_order' (Organised)
//   completed in another order           → 'own_order' (valid observation, not counted)
//   finished without acting              → 'idle'

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="sdSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B8E6FF"/><stop offset=".7" stop-color="#EAF8E4"/></linearGradient>
    <linearGradient id="sdHill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8CCB6E"/><stop offset="1" stop-color="#5FA64F"/></linearGradient>
    <linearGradient id="sdLawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A6DB7A"/><stop offset="1" stop-color="#6DB655"/></linearGradient>
    <radialGradient id="sdSun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF6BF"/><stop offset=".7" stop-color="#FFE066"/><stop offset="1" stop-color="#FFE066" stop-opacity="0"/></radialGradient>
    <linearGradient id="sdWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C98B4E"/><stop offset="1" stop-color="#9A6233"/></linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#sdSky)"/>
  <circle cx="1400" cy="120" r="120" fill="url(#sdSun)"/>
  <g fill="#fff" opacity=".9"><ellipse cx="900" cy="110" rx="110" ry="30"/><ellipse cx="960" cy="92" rx="60" ry="34"/><ellipse cx="420" cy="80" rx="80" ry="24"/></g>
  <path d="M0 470 Q300 380 640 450 T1300 420 T1600 450 V900 H0Z" fill="url(#sdHill)"/>
  <!-- big treehouse trunk at the edge -->
  <rect x="1440" y="120" width="120" height="520" fill="#8A5A2B"/>
  <ellipse cx="1500" cy="110" rx="210" ry="150" fill="#4FA65A"/><ellipse cx="1380" cy="170" rx="110" ry="90" fill="#5BB063"/>
  <path d="M1420 300 L1420 640 M1470 300 L1470 640" stroke="#6A3F22" stroke-width="10"/>
  <g stroke="#6A3F22" stroke-width="8"><line x1="1420" y1="350" x2="1470" y2="350"/><line x1="1420" y1="410" x2="1470" y2="410"/><line x1="1420" y1="470" x2="1470" y2="470"/><line x1="1420" y1="530" x2="1470" y2="530"/></g>
  <path d="M0 560 Q800 500 1600 560 V900 H0Z" fill="url(#sdLawn)"/>
  <!-- picket fence -->
  <g fill="#FFF8EC" stroke="#E2D2B8" stroke-width="3">
    ${Array.from({ length: 16 }, (_, i) => `<path d="M${40 + i * 80} 560 l22 -26 22 26 v80 h-44z"/>`).join('')}
  </g>
  <rect x="20" y="575" width="1300" height="14" fill="#FFF8EC" stroke="#E2D2B8" stroke-width="3"/>
  <!-- flower beds -->
  <g><circle cx="140" cy="700" r="16" fill="#FF8FB1"/><circle cx="175" cy="716" r="13" fill="#FFD43B"/><circle cx="110" cy="722" r="12" fill="#B197FC"/>
     <circle cx="1240" cy="720" r="15" fill="#FF8FB1"/><circle cx="1275" cy="700" r="12" fill="#FFD43B"/><circle cx="1210" cy="740" r="11" fill="#74C0FC"/></g>
  <path d="M120 740 q8 -20 16 0 M1230 760 q8 -20 16 0" stroke="#3E8E3A" stroke-width="5" fill="none"/>
  <!-- garden bed frame -->
  <rect x="560" y="640" width="480" height="150" rx="24" fill="url(#sdWood)" stroke="#7A4B2A" stroke-width="6"/>
  <ellipse cx="800" cy="690" rx="210" ry="50" fill="#8B5A34"/>
  <ellipse cx="800" cy="684" rx="200" ry="42" fill="#A0693F"/>
  <g fill="#7A4B2A" opacity=".5"><circle cx="680" cy="690" r="5"/><circle cx="900" cy="680" r="6"/><circle cx="760" cy="700" r="4"/><circle cx="950" cy="696" r="4"/></g>
  <!-- tool shelf -->
  <rect x="1080" y="720" width="340" height="24" rx="10" fill="#B07A45" stroke="#7A4B2A" stroke-width="5"/>
  <g fill="#7A4B2A"><rect x="1100" y="744" width="16" height="70"/><rect x="1384" y="744" width="16" height="70"/></g>
</svg>`;

const SOIL = `
<svg viewBox="0 0 480 400" width="100%" height="100%" aria-hidden="true" style="overflow:visible">
  <ellipse class="sd-hole" cx="240" cy="340" rx="58" ry="18" fill="#5A361C" opacity="0"/>
  <ellipse class="sd-mound" cx="330" cy="330" rx="34" ry="12" fill="#8B5A34" opacity="0"/>
  <g class="sd-seed" opacity="0"><ellipse cx="240" cy="338" rx="12" ry="8" fill="#3B2A1A"/><ellipse cx="236" cy="335" rx="4" ry="2.5" fill="#F5E6C8"/></g>
  <g class="sd-wet" opacity="0"><ellipse cx="240" cy="340" rx="70" ry="20" fill="#4A2C16" opacity=".55"/></g>
  <g class="sd-plant">
    <path class="sd-stem" d="M240 338 C236 280 248 220 240 150" stroke="#3E9B3A" stroke-width="12" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
    <g class="sd-leaf sd-leaf1"><path d="M240 270 C200 250 180 262 172 280 C200 288 224 284 240 270Z" fill="#51B248"/></g>
    <g class="sd-leaf sd-leaf2"><path d="M242 220 C282 200 304 212 310 230 C282 238 258 234 242 220Z" fill="#51B248"/></g>
    <g class="sd-flower">
      ${Array.from({ length: 12 }, (_, i) => `<ellipse cx="240" cy="108" rx="16" ry="40" fill="${i % 2 ? '#FFC93C' : '#FFB20F'}" transform="rotate(${i * 30} 240 150)"/>`).join('')}
      <circle cx="240" cy="150" r="34" fill="#7A4B2A"/><circle cx="240" cy="150" r="26" fill="#5A361C"/>
      <g fill="#3B2412"><circle cx="232" cy="142" r="3"/><circle cx="248" cy="146" r="3"/><circle cx="240" cy="158" r="3"/><circle cx="228" cy="156" r="2.5"/><circle cx="252" cy="158" r="2.5"/></g>
    </g>
  </g>
</svg>`;

const TOOL_ART = {
  dig: `<svg viewBox="0 0 120 160" width="100%" height="100%" aria-hidden="true"><rect x="52" y="6" width="16" height="86" rx="7" fill="#B07A45" stroke="#7A4B2A" stroke-width="4"/><rect x="38" y="4" width="44" height="16" rx="8" fill="#B07A45" stroke="#7A4B2A" stroke-width="4"/><path d="M30 92 h60 v24 q-30 44 -60 0z" fill="#9AA7B8" stroke="#5F6B7A" stroke-width="5"/><path d="M40 98 h14 v16 q-8 10 -14 0z" fill="#fff" opacity=".45"/></svg>`,
  seed: `<svg viewBox="0 0 120 160" width="100%" height="100%" aria-hidden="true"><path d="M18 26 h84 l-6 124 h-72z" fill="#FFE7A0" stroke="#C7951B" stroke-width="5"/><path d="M18 26 l10 -16 h64 l10 16z" fill="#F6C23E" stroke="#C7951B" stroke-width="5"/><g transform="translate(60 84)">${Array.from({ length: 10 }, (_, i) => `<ellipse cx="0" cy="-22" rx="7" ry="16" fill="#FFB20F" transform="rotate(${i * 36})"/>`).join('')}<circle r="13" fill="#7A4B2A"/></g><g fill="#3B2A1A"><ellipse cx="44" cy="134" rx="5" ry="3.5"/><ellipse cx="60" cy="138" rx="5" ry="3.5"/><ellipse cx="76" cy="134" rx="5" ry="3.5"/></g></svg>`,
  water: `<svg viewBox="0 0 160 160" width="100%" height="100%" aria-hidden="true"><path d="M30 60 h80 l-8 84 h-64z" fill="#74C0FC" stroke="#1C7ED6" stroke-width="5"/><path d="M110 76 l40 -34 l8 8 l-36 40z" fill="#74C0FC" stroke="#1C7ED6" stroke-width="5"/><ellipse cx="152" cy="44" rx="10" ry="6" fill="#1C7ED6" transform="rotate(-40 152 44)"/><path d="M44 60 q26 -44 52 0" fill="none" stroke="#1C7ED6" stroke-width="8"/><rect x="40" y="80" width="12" height="44" rx="6" fill="#fff" opacity=".5"/></svg>`,
};

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.classList.add('m-seed');
    stage.style.background = 'linear-gradient(#B8E6FF, #6DB655)';
    stage.append(h('style', {}, `
      .m-seed .sd-card { position:absolute; left:16%; top:15%; width:38%; height:24%; background:#FFFDF6; border-radius:22px; border:5px solid #B9A3E8; box-shadow:0 10px 24px rgba(60,30,110,.18); display:flex; gap:2%; padding:1.2% 1.6%; z-index:4; }
      .m-seed .sd-step { flex:1; background:#F3EEFF; border-radius:16px; position:relative; display:grid; place-items:center; transition:background .3s, transform .3s; }
      .m-seed .sd-step .n { position:absolute; left:-6px; top:-8px; width:clamp(22px,2.6vw,36px); height:clamp(22px,2.6vw,36px); border-radius:50%; background:#5B2D91; color:#fff; font-family:var(--font-fun); font-weight:800; display:grid; place-items:center; font-size:clamp(.8rem,1.5vw,1.2rem); border:3px solid #fff; }
      .m-seed .sd-step .art { width:62%; height:80%; }
      .m-seed .sd-step.used { background:#E1F6EA; }
      .m-seed .sd-step.used::after { content:'✓'; position:absolute; right:6px; bottom:2px; font-weight:900; color:#2E9E6A; font-size:clamp(1rem,2vw,1.6rem); }
      .m-seed .sd-soil { position:absolute; left:35%; top:38%; width:30%; height:45%; border-radius:30px; z-index:3; }
      .m-seed .sd-soil.drop-hover { outline-offset:-10px; }
      .m-seed .sd-tool { position:absolute; width:8.5%; height:16%; z-index:6; background:rgba(255,255,255,.55); border-radius:22px; padding:.6%; box-shadow:0 6px 14px rgba(0,0,0,.15); }
      .m-seed .sd-tool.busy { opacity:.0; pointer-events:none; }
      .m-seed .sd-anim { position:absolute; z-index:7; pointer-events:none; width:9%; height:16%; transition:transform .5s; }
      .m-seed .sd-anim.dig { animation: sdDig .5s ease-in-out 3; }
      .m-seed .sd-anim.pour { transform: rotate(-35deg); }
      @keyframes sdDig { 50% { transform: translateY(18%) rotate(-12deg); } }
      .m-seed .sd-drop { position:absolute; width:1.1%; height:2.4%; background:#4DABF7; border-radius:50% 50% 50% 50% / 60% 60% 40% 40%; z-index:8; animation: sdFall .7s ease-in forwards; }
      @keyframes sdFall { to { transform: translateY(260%); opacity:0; } }
      .m-seed .sd-hole, .m-seed .sd-seed, .m-seed .sd-wet, .m-seed .sd-mound { transition: opacity .6s; }
      .m-seed .sd-leaf, .m-seed .sd-flower { transform-box: fill-box; transform-origin: center bottom; transform: scale(0); transition: transform .8s cubic-bezier(.3,1.6,.5,1); }
      .m-seed .sd-flower { transform-origin: center center; }
      .m-seed .sd-stem { transition: stroke-dashoffset 1.6s ease-out; }
      .m-seed .grown .sd-stem { stroke-dashoffset: 0; }
      .m-seed .grown .sd-leaf1 { transform: scale(1); transition-delay: .8s; }
      .m-seed .grown .sd-leaf2 { transform: scale(1); transition-delay: 1.1s; }
      .m-seed .grown .sd-flower { transform: scale(1); transition-delay: 1.5s; animation: sway 3s ease-in-out 2.5s infinite; }
    `));
    const box = h('div', { class: 'scene-box' });
    box.append(svg(BG));
    stage.append(box);

    const wiki = ctx.char('wiki', 'bob');
    Object.assign(wiki.style, { left: '3%', top: '14%', height: '24%' });
    box.append(wiki);

    // WIKI's picture-step card
    const card = h('div', { class: 'sd-card', 'aria-label': "WIKI's plan: 1 dig, 2 drop the seed, 3 water" });
    const steps = {};
    [['dig', 1], ['seed', 2], ['water', 3]].forEach(([k, n]) => {
      const art = h('div', { class: 'art' }); art.innerHTML = TOOL_ART[k];
      const s = h('div', { class: 'sd-step' }, h('span', { class: 'n' }, n), art);
      steps[k] = s; card.append(s);
    });
    box.append(card);

    const soil = h('div', { class: 'sd-soil', 'aria-label': 'Garden soil' });
    soil.innerHTML = SOIL;
    box.append(soil);
    const q = sel => soil.querySelector(sel);

    // tools on the shelf — shuffled so the shelf order never "tells" the answer
    const order = [];
    let busy = false, grown = false, finishShown = false;
    const used = new Set();
    const shelf = { water: '68%', dig: '76%', seed: '84%' };
    const labels = { dig: 'Shovel', seed: 'Seed packet', water: 'Watering can' };
    for (const k of ['water', 'dig', 'seed']) {
      const t = h('div', { class: 'sd-tool draggable', role: 'button', tabindex: 0, 'aria-label': labels[k], style: { left: shelf[k], top: '64%' } });
      t.innerHTML = TOOL_ART[k];
      box.append(t);
      ctx.draggable(t, {
        targets: () => [soil],
        enabled: () => !busy && !grown,
        onDrop: () => { useTool(k, t); return false; },
      });
      t.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') useTool(k, t); });
    }

    async function useTool(k, t) {
      if (busy || grown) return;
      busy = true;
      order.push(k);
      t.classList.add('busy');
      const anim = h('div', { class: 'sd-anim' }); anim.innerHTML = TOOL_ART[k];
      if (k === 'dig') {
        Object.assign(anim.style, { left: '50%', top: '58%' });
        box.append(anim); anim.classList.add('dig');
        sfx.soft(); await wait(400); sfx.soft(); await wait(400); sfx.soft();
        await wait(700);
        q('.sd-hole').setAttribute('opacity', '1'); q('.sd-mound').setAttribute('opacity', '1');
        if (used.has('seed')) q('.sd-seed').setAttribute('opacity', '1');
      } else if (k === 'seed') {
        Object.assign(anim.style, { left: '47%', top: '50%', transform: 'rotate(120deg)' });
        box.append(anim);
        await wait(500); sfx.pop();
        q('.sd-seed').setAttribute('opacity', '1');
        await wait(500);
      } else {
        Object.assign(anim.style, { left: '54%', top: '50%' });
        box.append(anim);
        await wait(50); anim.classList.add('pour');
        for (let i = 0; i < 8; i++) {
          const d = h('div', { class: 'sd-drop', style: { left: `${48 + Math.random() * 5}%`, top: '64%', animationDelay: (i * .12) + 's' } });
          box.append(d); setTimeout(() => d.remove(), 1800);
        }
        sfx.whoosh(); await wait(1300);
        q('.sd-wet').setAttribute('opacity', '1');
      }
      anim.remove();
      t.classList.remove('busy');
      used.add(k);
      steps[k].classList.add('used');
      sfx.place();
      busy = false;
      if (used.size === 3) grow();
      else {
        const msg = { dig: 'Dig, dig! A little hole.', seed: 'Plop! The seed is in the garden.', water: 'Splash! The soil is wet.' }[k];
        say(msg, 'sd-' + k);
      }
    }

    async function grow() {
      grown = true;
      stage.querySelector('.finish-btn')?.remove();
      q('.sd-seed').setAttribute('opacity', '1');
      await say('Look! Something is growing!', 'sd-grow');
      soil.classList.add('grown');
      sfx.grow();
      await wait(2600);
      sfx.sparkle();
      wiki.style.left = '24%'; wiki.style.top = '30%';
      await say('A big sunflower! You grew it!', 'sd-done');
      const firstThree = order.slice(0, 3).join(',');
      ctx.done(firstThree === 'dig,seed,water' ? 'in_order' : 'own_order', { order });
    }

    function finish() {
      if (grown) return;
      // finished early: any action counts as their own order, none = idle
      if (order.length === 0) ctx.done('idle', {});
      else ctx.done('own_order', { order, completed: false });
    }

    ctx.idle(24000, function remind() {
      if (grown) return;
      if (!finishShown && order.length === 0) say("Here is WIKI's plan. You can use the tools in the garden.", 'sd-remind');
      if (!finishShown) { finishShown = true; later(() => ctx.showFinish("I'm finished ✓", finish), 4000); }
      ctx.idle(24000, remind);
    });

    (async () => {
      await wait(400);
      await say(`Hi ${ctx.childName}! WIKI has a plan to grow a sunflower.`, 'sd-1');
      await say('Here are the picture steps. One, two, three.', 'sd-2');
      steps.dig.style.transform = 'scale(1.06)'; await wait(500); steps.dig.style.transform = '';
      steps.seed.style.transform = 'scale(1.06)'; await wait(500); steps.seed.style.transform = '';
      steps.water.style.transform = 'scale(1.06)'; await wait(500); steps.water.style.transform = '';
      await say('Drag the tools to the garden to grow your sunflower.', 'sd-3');
    })();
  },
};
