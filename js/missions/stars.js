// World 7 · Interaction with Others — "KUNI's Friend" (official situation: choosing to help
// KUNI's friend → Caring, a "weak" choice that waits for confirmation from another source).
//   collected ≥ 2 stars for NOVI → helped     go to the party → continued     nothing → idle
// Narration stays neutral; both endings are a happy party. No guilt.

const BG = `
<svg class="scene-bg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>
    <linearGradient id="st-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD3FF"/><stop offset="1" stop-color="#E8F7FF"/></linearGradient>
    <linearGradient id="st-hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A6DE7E"/><stop offset="1" stop-color="#6CB85A"/></linearGradient>
    <linearGradient id="st-path" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3DDB0"/><stop offset="1" stop-color="#E2C285"/></linearGradient>
    <linearGradient id="st-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FD4F7"/><stop offset="1" stop-color="#3FA3D9"/></linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#st-sky)"/>
  <g fill="#fff" opacity=".9"><ellipse cx="260" cy="120" rx="120" ry="32"/><ellipse cx="330" cy="100" rx="70" ry="38"/><ellipse cx="1000" cy="90" rx="100" ry="28"/></g>
  <path d="M0 420 Q300 330 700 400 T1600 360 V900 H0Z" fill="#BFE39A"/>
  <!-- distant clubhouse -->
  <g transform="translate(1330 230)"><rect x="0" y="60" width="170" height="130" rx="8" fill="#D9A066" stroke="#8D5A30" stroke-width="5"/>
    <path d="M-20 70 L85 -10 L190 70Z" fill="#8A5CF6" stroke="#5B2D91" stroke-width="5"/><rect x="65" y="110" width="40" height="80" rx="8" fill="#7A4B2A"/>
    <path d="M-10 78 Q40 100 85 78 T180 78" stroke="#5B2D91" stroke-width="2" fill="none"/>
    <g><path d="M5 82 l12 0 -6 16z" fill="#FFD43B"/><path d="M40 92 l12 0 -6 16z" fill="#F4A6C8"/><path d="M110 92 l12 0 -6 16z" fill="#69DB7C"/><path d="M150 84 l12 0 -6 16z" fill="#4DABF7"/></g>
    <g><line x1="200" y1="120" x2="196" y2="190" stroke="#5B2D91" stroke-width="2"/><ellipse cx="200" cy="106" rx="18" ry="22" fill="#F4A6C8"/></g></g>
  <path d="M0 520 Q400 460 800 500 T1600 480 V900 H0Z" fill="url(#st-hill)"/>
  <!-- stream & bridge -->
  <path d="M1080 480 Q1040 640 1120 900 L1300 900 Q1220 640 1250 480Z" fill="url(#st-water)"/>
  <path d="M1110 560 q20 -8 40 0 M1150 700 q20 -8 40 0 M1170 820 q20 -8 40 0" stroke="#C9F0FF" stroke-width="5" fill="none" stroke-linecap="round"/>
  <!-- path -->
  <path d="M-40 900 Q200 700 600 700 Q1000 700 1160 640 Q1300 590 1420 430" stroke="url(#st-path)" stroke-width="150" fill="none" stroke-linecap="round"/>
  <g transform="translate(1100 600) rotate(-24)"><rect x="0" y="0" width="230" height="70" rx="10" fill="#C98B4E" stroke="#7A4B2A" stroke-width="6"/>
    <g stroke="#7A4B2A" stroke-width="4"><line x1="46" y1="0" x2="46" y2="70"/><line x1="92" y1="0" x2="92" y2="70"/><line x1="138" y1="0" x2="138" y2="70"/><line x1="184" y1="0" x2="184" y2="70"/></g>
    <path d="M0 -6 Q115 -40 230 -6" stroke="#7A4B2A" stroke-width="6" fill="none"/></g>
  <!-- flowers -->
  <g><circle cx="120" cy="620" r="13" fill="#F4A6C8"/><circle cx="120" cy="620" r="5" fill="#FFD43B"/><circle cx="420" cy="590" r="13" fill="#B197FC"/><circle cx="420" cy="590" r="5" fill="#FFD43B"/>
     <circle cx="860" cy="590" r="13" fill="#F4A6C8"/><circle cx="860" cy="590" r="5" fill="#FFD43B"/><circle cx="980" cy="860" r="13" fill="#B197FC"/><circle cx="980" cy="860" r="5" fill="#FFD43B"/>
     <circle cx="1480" cy="760" r="13" fill="#F4A6C8"/><circle cx="1480" cy="760" r="5" fill="#FFD43B"/></g>
  <path d="M200 860 q12 -24 24 0 M700 860 q12 -24 24 0 M1400 850 q12 -24 24 0 M560 600 q10 -20 20 0" stroke="#4E8A3C" stroke-width="5" fill="none" stroke-linecap="round"/>
</svg>`;

const STYLE = `
.st .cookie { position:absolute; width:6.4%; aspect-ratio:1; margin: -3.2% 0 0 -3.2%; padding:0; transition: left .7s cubic-bezier(.3,1.3,.5,1), top .7s cubic-bezier(.3,1.3,.5,1), transform .3s; z-index: 8; }
.st .cookie svg { width:100%; height:100%; display:block; overflow:visible; }
.st .cookie.in { transform: scale(.55) !important; pointer-events:none; }
.st .basket { position:absolute; width:12%; aspect-ratio: 1.6; transform: translate(-50%,-50%); z-index: 7; }
.st .basket svg { width:100%; height:100%; display:block; overflow:visible; }
.st .basket.tip svg { transform: rotate(-28deg); transition: transform .3s; transform-origin: 50% 90%; }
.st .sign { position:absolute; left:83%; top:56%; width:14%; aspect-ratio: 1; padding:0; z-index: 9; }
.st .sign svg { width:100%; height:100%; display:block; overflow:visible; }
.st .sign:hover { transform: translateY(-4px); }
.st .balloon { position:absolute; font-size: clamp(1.6rem, 4vw, 3.4rem); animation: stRise 4s ease-in forwards; pointer-events:none; z-index: 20; }
@keyframes stRise { from { transform: translateY(0); opacity: 1; } to { transform: translateY(-110vh); opacity: .8; } }
`;

const COOKIE = `<svg viewBox="0 0 100 100" aria-hidden="true">
  <path d="M50 4 l13 28 31 4 -23 21 6 31 -27 -15 -27 15 6 -31 -23 -21 31 -4z" fill="#F2B653" stroke="#C9822E" stroke-width="5" stroke-linejoin="round"/>
  <path d="M50 18 l9 19 21 3 -15 14 4 21 -19 -10 -19 10 4 -21 -15 -14 21 -3z" fill="#FFE29A"/>
  <g><rect x="40" y="40" width="8" height="3" rx="1.5" fill="#F4A6C8" transform="rotate(30 44 41)"/><rect x="55" y="52" width="8" height="3" rx="1.5" fill="#9775FA" transform="rotate(-20 59 53)"/><rect x="44" y="60" width="8" height="3" rx="1.5" fill="#4DABF7"/></g></svg>`;

export default {
  mount(stage, ctx) {
    const { h, svg, sfx, say, wait, later } = ctx;
    stage.classList.add('st');
    stage.style.background = 'linear-gradient(#8FD3FF, #6CB85A)';
    stage.append(h('style', {}, STYLE));
    const box = h('div', { class: 'scene-box' });
    box.append(svg(BG));
    stage.append(box);

    const kuni = ctx.char('kuni');
    Object.assign(kuni.style, { left: '-10%', top: '50%', height: '25%' });
    box.append(kuni);
    const novi = ctx.char('novi');
    Object.assign(novi.style, { left: '72%', top: '40%', height: '22%', opacity: '0' });
    box.append(novi);

    const basket = h('div', { class: 'basket', style: { left: '57%', top: '76%', opacity: '0' } });
    basket.innerHTML = `<svg viewBox="0 0 160 100" aria-hidden="true"><path d="M40 40 Q80 -10 120 40" stroke="#8D5A30" stroke-width="8" fill="none"/>
      <path d="M10 40 L150 40 L134 96 L26 96Z" fill="#C98B4E" stroke="#7A4B2A" stroke-width="6" stroke-linejoin="round"/>
      <path d="M22 58 H138 M30 78 H130" stroke="#9A6233" stroke-width="5"/></svg>`;
    box.append(basket);

    const sign = h('button', { class: 'sign tap-target', 'aria-label': 'Go to the party', style: { opacity: '0', pointerEvents: 'none' } });
    sign.innerHTML = `<svg viewBox="0 0 120 120" aria-hidden="true"><rect x="54" y="40" width="12" height="80" rx="5" fill="#8D5A30"/>
      <path d="M8 18 H92 L114 40 L92 62 H8Z" fill="#C98B4E" stroke="#7A4B2A" stroke-width="5" stroke-linejoin="round"/>
      <text x="52" y="48" text-anchor="middle" font-family="Baloo 2, sans-serif" font-size="30" font-weight="800" fill="#fff">🎉 ➜</text></svg>`;
    box.append(sign);

    const SPOTS = [[36, 82], [44, 66], [67, 84], [74, 72], [48, 86], [24, 80]];
    const cookies = [];
    let collected = 0, phase = 'intro', finished = false;

    function collect(c) {
      if (c.classList.contains('in') || phase !== 'choose') return;
      c.classList.add('in');
      c.style.left = (55.5 + (collected % 3) * 1.6) + '%'; c.style.top = (73 - Math.floor(collected / 3) * 1.6) + '%';
      collected++;
      sfx.place();
      if (collected === 2) { novi.classList.remove('hop'); void novi.offsetWidth; novi.classList.add('hop'); }
      if (collected === cookies.length) endHelped();
    }

    async function scatter() {
      basket.style.opacity = '1';
      basket.classList.add('tip');
      sfx.tumble();
      novi.classList.add('wiggle');
      SPOTS.forEach(([x, y], i) => {
        const c = h('button', { class: 'cookie tap-target', 'aria-label': 'Star cookie', style: { left: '57%', top: '74%' } });
        c.innerHTML = COOKIE;
        box.append(c); cookies.push(c);
        ctx.draggable(c, {
          enabled: () => phase === 'choose' && !c.classList.contains('in'),
          targets: () => [basket],
          onDrop: () => { c.style.transform = ''; c.dataset.tx = 0; c.dataset.ty = 0; collect(c); return true; },
        });
        c.addEventListener('click', () => collect(c));
        setTimeout(() => { c.style.left = x + '%'; c.style.top = y + '%'; }, 60 + i * 70);
      });
      await wait(700);
      novi.classList.remove('wiggle');
      basket.classList.remove('tip');
    }

    async function walkToParty(withSparkle) {
      finished = true;
      phase = 'party';
      sign.style.pointerEvents = 'none';
      stage.querySelector('.finish-btn')?.remove();
      if (withSparkle) {
        // the remaining cookies twinkle back into the basket by themselves
        cookies.filter(c => !c.classList.contains('in')).forEach((c, i) => setTimeout(() => {
          c.classList.add('in'); c.style.left = (55.5 + (i % 3) * 1.6) + '%'; c.style.top = '73%'; sfx.chime(i);
        }, i * 180));
        await say("Twinkle, twinkle! NOVI's star cookies jumped back into the basket!", 'car-twinkle');
      }
      basket.style.opacity = '0';
      cookies.forEach(c => (c.style.opacity = '0'));
      kuni.style.left = '70%'; kuni.style.top = '38%';
      novi.style.left = '78%'; novi.style.top = '30%';
      sign.style.opacity = '0';
      sfx.fanfare();
      ['🎈', '🎉', '🎈', '✨', '🎈'].forEach((b, i) => later(() => {
        const el = h('div', { class: 'balloon', style: { left: (64 + i * 6) + '%', top: '70%' } }, b);
        box.append(el); setTimeout(() => el.remove(), 4200);
      }, 300 + i * 250));
      await wait(1000);
      await say('Everyone is at the party! Hooray!', 'car-party');
    }

    async function endHelped() {
      if (finished) return;
      phase = 'party';
      novi.classList.add('hop');
      await say('NOVI says, thank you!', 'car-thanks');
      await walkToParty(false);
      ctx.done('helped', { collected });
    }

    sign.addEventListener('click', async () => {
      if (phase !== 'choose' || finished) return;
      sfx.tap();
      const helped = collected >= 2;
      phase = 'party';
      if (helped) { novi.classList.add('hop'); await say('NOVI says, thank you!', 'car-thanks'); }
      await walkToParty(true);
      ctx.done(helped ? 'helped' : 'continued', { collected });
    });

    let reminders = 0;
    ctx.idle(25000, function remind() {
      if (phase === 'choose' && !finished) {
        reminders++;
        if (reminders === 1) say('What will you do?', 'car-remind');
        else ctx.showFinish("I'm finished ✓", async () => {
          if (finished) return;
          const helped = collected >= 2;
          await walkToParty(true);
          ctx.done(helped ? 'helped' : 'idle', { collected });
        });
      }
      ctx.idle(25000, remind);
    });

    (async () => {
      await wait(300);
      kuni.style.left = '22%';
      await say(`Hi ${ctx.childName}! KUNI is walking to the party at the clubhouse.`, 'car-1');
      if (ctx.signal.aborted) return;
      novi.style.opacity = '1';
      novi.style.left = '50%'; novi.style.top = '46%';
      await wait(1000);
      await scatter();
      if (ctx.signal.aborted) return;
      await say("KUNI's friend NOVI dropped the star cookies. The party is starting soon!", 'car-2');
      sign.style.opacity = '1'; sign.style.pointerEvents = '';
      phase = 'choose';
    })();
  },
};
