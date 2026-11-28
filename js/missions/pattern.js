// World 5 · Transferable Capabilities — "The Gear Machine" (Thinker).
// The conveyor shows a repeating pattern with the next spots empty. The child drags pieces
// from the tray. A piece that does not fit simply floats back ("Hmm, let's look again").
//   completed a pattern without WIKI's hint → 'solved_own' (Thinker)
//   used the hint                           → 'with_hint' (not counted)
//   nothing placed                          → 'idle'

function gear(cx, cy, r, teeth, fill, cls) {
  const pts = [];
  const ro = r, ri = r * 0.82;
  for (let i = 0; i < teeth * 2; i++) {
    const a1 = (i / (teeth * 2)) * Math.PI * 2, a2 = ((i + 1) / (teeth * 2)) * Math.PI * 2;
    const rr = i % 2 ? ri : ro;
    pts.push(`${(cx + Math.cos(a1) * rr).toFixed(1)},${(cy + Math.sin(a1) * rr).toFixed(1)}`, `${(cx + Math.cos(a2) * rr).toFixed(1)},${(cy + Math.sin(a2) * rr).toFixed(1)}`);
  }
  return `<g class="${cls}" style="transform-origin:${cx}px ${cy}px"><polygon points="${pts.join(' ')}" fill="${fill}" stroke="#5A3A22" stroke-width="5" stroke-linejoin="round"/><circle cx="${cx}" cy="${cy}" r="${r * 0.42}" fill="#FFF3D6" stroke="#5A3A22" stroke-width="5"/><circle cx="${cx}" cy="${cy}" r="${r * 0.14}" fill="#5A3A22"/></g>`;
}

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="ptWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE1A6"/><stop offset="1" stop-color="#F4B866"/></linearGradient>
    <linearGradient id="ptPlank" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9773E"/><stop offset="1" stop-color="#8D5428"/></linearGradient>
    <linearGradient id="ptMach" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A5CF6"/><stop offset="1" stop-color="#5B2D91"/></linearGradient>
    <linearGradient id="ptBelt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4E4A5E"/><stop offset="1" stop-color="#2F2B3D"/></linearGradient>
    <radialGradient id="ptLamp" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF6C2" stop-opacity=".9"/><stop offset="1" stop-color="#FFF6C2" stop-opacity="0"/></radialGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#ptWall)"/>
  <g stroke="#E09B4A" stroke-width="4" opacity=".55">${Array.from({ length: 9 }, (_, i) => `<line x1="${i * 200}" y1="0" x2="${i * 200}" y2="640"/>`).join('')}</g>
  <!-- window -->
  <rect x="1250" y="60" width="260" height="200" rx="20" fill="#AEE2FF" stroke="#8D5428" stroke-width="12"/>
  <path d="M1380 60 V260 M1250 160 H1510" stroke="#8D5428" stroke-width="10"/>
  <ellipse cx="1330" cy="120" rx="40" ry="14" fill="#fff" opacity=".9"/>
  <!-- tool wall -->
  <rect x="60" y="70" width="300" height="200" rx="14" fill="#C98B4E" stroke="#8D5428" stroke-width="8"/>
  <g fill="#8D5428">${Array.from({ length: 20 }, (_, i) => `<circle cx="${90 + (i % 5) * 60}" cy="${100 + Math.floor(i / 5) * 46}" r="5"/>`).join('')}</g>
  <path d="M110 110 l40 120" stroke="#6C757D" stroke-width="14" stroke-linecap="round"/><rect x="96" y="96" width="34" height="30" rx="6" fill="#495057"/>
  <path d="M220 110 v100" stroke="#F08C00" stroke-width="16" stroke-linecap="round"/><path d="M200 210 h40 l-6 40 h-28z" fill="#ADB5BD"/>
  <circle cx="310" cy="160" r="30" fill="none" stroke="#F6C23E" stroke-width="10"/>
  <!-- lamp glow -->
  <circle cx="800" cy="40" r="240" fill="url(#ptLamp)"/>
  <path d="M800 0 v40" stroke="#5A3A22" stroke-width="6"/><path d="M760 40 h80 l-20 34 h-40z" fill="#5A3A22"/>
  <!-- floor -->
  <rect x="0" y="640" width="1600" height="260" fill="url(#ptPlank)"/>
  <g stroke="#6E3F1E" stroke-width="4" opacity=".6">${Array.from({ length: 5 }, (_, i) => `<line x1="0" y1="${690 + i * 50}" x2="1600" y2="${690 + i * 50}"/>`).join('')}</g>
  <!-- the gear machine body -->
  <rect x="150" y="250" width="290" height="420" rx="30" fill="url(#ptMach)" stroke="#3D1C66" stroke-width="8"/>
  <path d="M190 250 L230 170 H360 L400 250Z" fill="#7B4FC2" stroke="#3D1C66" stroke-width="8"/>
  <circle cx="230" cy="320" r="18" fill="#69DB7C" stroke="#3D1C66" stroke-width="5"/><circle cx="290" cy="320" r="18" fill="#FFD43B" stroke="#3D1C66" stroke-width="5"/><circle cx="350" cy="320" r="18" fill="#4DABF7" stroke="#3D1C66" stroke-width="5"/>
  <!-- output chute -->
  <rect x="1180" y="330" width="250" height="340" rx="30" fill="url(#ptMach)" stroke="#3D1C66" stroke-width="8"/>
  <rect x="1215" y="520" width="180" height="110" rx="18" fill="#2F2B3D" stroke="#3D1C66" stroke-width="6"/>
  <path d="M1250 330 v-60 h110 v60" fill="#7B4FC2" stroke="#3D1C66" stroke-width="8"/>
  <!-- conveyor -->
  <rect x="400" y="470" width="820" height="70" rx="35" fill="url(#ptBelt)" stroke="#1F1B2B" stroke-width="6"/>
  <g fill="#6B6680"><circle cx="440" cy="505" r="24"/><circle cx="1180" cy="505" r="24"/></g>
  <g stroke="#6B6680" stroke-width="4">${Array.from({ length: 19 }, (_, i) => `<line x1="${470 + i * 38}" y1="478" x2="${462 + i * 38}" y2="532"/>`).join('')}</g>
  <g stroke="#5A3A22" stroke-width="12"><line x1="520" y1="540" x2="510" y2="660"/><line x1="1100" y1="540" x2="1110" y2="660"/></g>
  <!-- tray table -->
  <rect x="420" y="700" width="760" height="40" rx="14" fill="#E0A458" stroke="#8D5428" stroke-width="6"/>
</svg>`;

const GEARS = `
<svg class="abs pt-gears" viewBox="0 0 1600 900" style="left:0;top:0;width:100%;height:100%;pointer-events:none" aria-hidden="true">
  ${gear(250, 450, 70, 10, '#F6C23E', 'pt-g pt-g1')}
  ${gear(365, 540, 48, 8, '#FFA94D', 'pt-g pt-g2')}
  ${gear(300, 610, 34, 7, '#69DB7C', 'pt-g pt-g3')}
  ${gear(1300, 420, 52, 9, '#F6C23E', 'pt-g pt-g2')}
  ${gear(1050, 160, 60, 10, '#FFA94D', 'pt-g pt-g1')}
  ${gear(1140, 220, 38, 8, '#F6C23E', 'pt-g pt-g2')}
</svg>`;

const SHAPES = {
  circle: { label: 'orange circle', color: '#FF922B' },
  square: { label: 'teal square', color: '#20C997' },
  triangle: { label: 'yellow triangle', color: '#FCC419' },
  star: { label: 'purple star', color: '#9775FA' },
};
const ROUNDS = [
  { seq: ['circle', 'square', 'circle', 'square', 'circle', 'square'], empty: [4, 5], toy: '🚂' },
  { seq: ['triangle', 'star', 'circle', 'triangle', 'star', 'circle'], empty: [4, 5], toy: '🧸' },
];

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.classList.add('m-pat');
    stage.style.background = 'linear-gradient(#FFE1A6, #8D5428)';
    stage.append(h('style', {}, `
      .m-pat .pt-g { transform-box: view-box; }
      .m-pat .spinning .pt-g1 { animation: spin 2.4s linear infinite; }
      .m-pat .spinning .pt-g2 { animation: spin 1.6s linear infinite reverse; }
      .m-pat .spinning .pt-g3 { animation: spin 1.2s linear infinite; }
      .m-pat .pt-slot { position:absolute; top:47.5%; width:6.6%; aspect-ratio:1; border-radius:18px; display:grid; place-items:center; z-index:4; }
      .m-pat .pt-slot.empty { border:4px dashed #fff; background:rgba(255,255,255,.18); animation: pulse 1.8s ease-in-out infinite; }
      .m-pat .pt-piece { width:82%; height:82%; display:block; filter: drop-shadow(0 4px 4px rgba(0,0,0,.3)); }
      .m-pat .pt-tray { position:absolute; top:70.5%; width:7.4%; aspect-ratio:1; display:grid; place-items:center; background:rgba(255,255,255,.55); border-radius:20px; z-index:6; box-shadow:0 5px 10px rgba(0,0,0,.18); }
      .pt-tray.drag-ghost { display:grid; place-items:center; background:transparent; box-shadow:none; border-radius:20px; }
      .pt-tray.drag-ghost .pt-piece { width:82%; height:82%; filter: drop-shadow(0 8px 8px rgba(0,0,0,.35)); }
      .m-pat .pt-toy { position:absolute; left:79%; top:56%; font-size:clamp(2rem,6vw,5rem); z-index:8; animation: ptToy 1.2s cubic-bezier(.3,1.5,.5,1) forwards; }
      @keyframes ptToy { 0% { transform: translateY(-80%) scale(.2); opacity:0; } 100% { transform: translateY(0) scale(1); opacity:1; } }
      .m-pat .pt-belt-move .pt-slot:not(.empty) { animation: ptShake .3s ease-in-out 3; }
      @keyframes ptShake { 50% { transform: translateY(-6px); } }
    `));
    const box = h('div', { class: 'scene-box' });
    box.append(svg(BG));
    const gears = svg(GEARS);
    box.append(gears);
    stage.append(box);

    const lumi = ctx.char('lumi', 'bob');
    Object.assign(lumi.style, { left: '1%', top: '50%', height: '24%' });
    box.append(lumi);

    const shapeEl = type => {
      const c = SHAPES[type].color;
      const inner = {
        circle: `<circle cx="50" cy="50" r="42" fill="${c}" stroke="#fff" stroke-width="6"/>`,
        square: `<rect x="10" y="10" width="80" height="80" rx="14" fill="${c}" stroke="#fff" stroke-width="6"/>`,
        triangle: `<path d="M50 8 L94 88 H6Z" fill="${c}" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>`,
        star: `<path d="M50 6 l12 28 30 3 -23 20 7 30 -26 -16 -26 16 7 -30 -23 -20 30 -3z" fill="${c}" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>`,
      }[type];
      return svg(`<svg class="pt-piece" viewBox="0 0 100 100" aria-hidden="true">${inner}</svg>`);
    };

    let round = 0, helpUsed = false, solvedOwn = false, completedRounds = 0, placed = 0, finished = false, busy = false;
    let slots = [], helpBtn = null, lastHmm = 0;

    // tray (each piece type stays in the tray; a copy is dragged)
    const trayTypes = ['star', 'circle', 'triangle', 'square'];
    const trays = trayTypes.map((type, i) => {
      const t = h('div', { class: 'pt-tray draggable', role: 'button', tabindex: 0, 'aria-label': SHAPES[type].label, 'data-type': type, style: { left: `${33 + i * 10}%` } });
      t.append(shapeEl(type));
      box.append(t);
      ctx.draggable(t, {
        clone: true,
        targets: () => slots.filter(s => s.classList.contains('empty')),
        enabled: () => !busy && !finished,
        onDrop: slot => { tryPlace(type, slot); return false; },
      });
      t.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { const s = slots.find(x => x.classList.contains('empty')); if (s) tryPlace(type, s); } });
      return t;
    });

    function buildRound() {
      slots.forEach(s => s.remove());
      const R = ROUNDS[round];
      slots = R.seq.map((type, i) => {
        const s = h('div', { class: 'pt-slot' + (R.empty.includes(i) ? ' empty' : ''), 'data-want': type, style: { left: `${28.5 + i * 8.4}%` }, 'aria-label': R.empty.includes(i) ? 'Empty spot' : SHAPES[type].label });
        if (!R.empty.includes(i)) s.append(shapeEl(type));
        box.append(s);
        return s;
      });
    }

    function tryPlace(type, slot) {
      if (busy || finished || !slot.classList.contains('empty')) return;
      if (slot.dataset.want === type) {
        slot.classList.remove('empty', 'glow-hint');
        slot.append(shapeEl(type));
        trays.forEach(t => t.classList.remove('glow-hint'));
        placed++;
        sfx.place();
        if (!slots.some(s => s.classList.contains('empty'))) roundDone();
        else if (helpUsed && helpBtn === null) showHint();
      } else {
        sfx.soft();
        slot.classList.add('wiggle'); setTimeout(() => slot.classList.remove('wiggle'), 500);
        if (Date.now() - lastHmm > 6000) { lastHmm = Date.now(); say("Hmm, let's look again.", 'pt-hmm'); }
      }
    }

    async function roundDone() {
      busy = true;
      completedRounds++;
      if (!helpUsed) solvedOwn = true;
      helpBtn?.remove(); helpBtn = undefined;
      gears.classList.add('spinning');
      box.classList.add('pt-belt-move');
      sfx.grow();
      await say('Click, clack! The gears are turning!', 'pt-turn-' + round);
      const toy = h('div', { class: 'pt-toy' }, ROUNDS[round].toy);
      box.append(toy);
      sfx.fanfare();
      await wait(1200);
      await say(round === 0 ? 'The machine made a toy train!' : 'The machine made a teddy bear!', 'pt-toy-' + round);
      gears.classList.remove('spinning');
      box.classList.remove('pt-belt-move');
      if (round === 0) {
        await wait(400);
        toy.remove();
        round = 1;
        buildRound();
        busy = false;
        addHelp();
        await say('Here is a new pattern. What comes next?', 'pt-r2');
      } else {
        finished = true;
        ctx.done(solvedOwn && !helpUsed ? 'solved_own' : (helpUsed ? 'with_hint' : 'solved_own'), { rounds: completedRounds, helpUsed, placed });
      }
    }

    // WIKI's help: shows the next piece glowing (= the hint)
    function addHelp() {
      helpBtn?.remove();
      helpBtn = h('button', { class: 'help-btn', style: { left: '2%', bottom: '4%' }, 'aria-label': 'Ask WIKI for a hint' }, ctx.char('wiki'), '💡 Ask WIKI');
      helpBtn.querySelector('img').style.cssText = 'position:static;height:44px;filter:none';
      helpBtn.addEventListener('click', () => { helpUsed = true; helpBtn.remove(); helpBtn = null; sfx.pop(); showHint(); say('WIKI says: look at the glowing piece!', 'pt-hint'); });
      box.append(helpBtn);
    }
    function showHint() {
      const s = slots.find(x => x.classList.contains('empty'));
      if (!s) return;
      slots.forEach(x => x.classList.remove('glow-hint'));
      s.classList.add('glow-hint');
      trays.forEach(t => t.classList.toggle('glow-hint', t.dataset.type === s.dataset.want));
    }

    function finish() {
      if (finished) return;
      finished = true;
      if (completedRounds > 0 && solvedOwn) ctx.done('solved_own', { rounds: completedRounds, helpUsed, placed, stoppedEarly: true });
      else if (helpUsed) ctx.done('with_hint', { rounds: completedRounds, placed });
      else ctx.done('idle', { placed });
    }

    let reminded = false;
    ctx.idle(25000, function remind() {
      if (finished) return;
      if (!reminded) { reminded = true; say('Drag a piece from the table to an empty spot.', 'pt-remind'); }
      else ctx.showFinish("I'm finished ✓", finish);
      ctx.idle(25000, remind);
    });

    buildRound();
    (async () => {
      await wait(400);
      await say(`Hi ${ctx.childName}! LUMI's gear machine makes toys.`, 'pt-1');
      await say('But the pattern on the belt is not finished. What comes next?', 'pt-2');
      await say('Drag the pieces into the empty spots.', 'pt-3');
      if (!finished) addHelp();
    })();
  },
};
