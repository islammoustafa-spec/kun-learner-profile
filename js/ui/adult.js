// Parent (Home) and Teacher (Classroom) experiences.
import { h, charImg, fmtDate, modal } from './dom.js';
import { DOMAINS, ATTRIBUTES, CHARACTERS, SOURCES, SUPPORT, domainById } from '../data/framework.js';
import { SITUATIONS, FOLLOW_UPS, TOPICS } from '../data/situations.js';
import { state, data, activeProfile, adultQueue, recordAdult, attributeSummary, appearedAttributes, supportLines,
         domainProgress, markSeen, isNewFor } from '../engine.js';
import { navigate } from '../router.js';

export const ROLE = {
  home: { id: 'home', label: 'Parent', place: 'Home', icon: '🏠', you: 'your child', title: 'Home' },
  classroom: { id: 'classroom', label: 'Teacher', place: 'Classroom', icon: '🏫', you: 'the child', title: 'Classroom' },
};

export const srcIcon = s => h('span', { class: `src-ic ${s}`, title: SOURCES[s].label, 'aria-label': SOURCES[s].label }, SOURCES[s].icon);
// Situation wording is the KG1 design content (no separate official sheet exists), so no wording badge is shown.
export const statusTag = () => null;

export function adultShell(app, role, tab, body) {
  document.body.classList.add('adult-mode');
  const R = ROLE[role];
  const name = activeProfile()?.name || 'Child';
  const tabs = [['situations', 'Situations'], ['card', 'Learner Profile'], ['reports', 'Domain reports'], ['about', 'About']];
  app.replaceChildren(h('div', { class: 'adult' },
    h('header', { class: 'adult-head' },
      h('div', { class: 'adult-head-in' },
        h('div', { class: 'brand' }, h('span', { class: 'brand-logo' }, 'KUN')),
        h('h1', {}, `${name}'s Learner Profile`),
        h('span', { class: `role ${role}` }, `${R.icon} ${R.label} view`),
        h('div', { class: 'spacer' }),
        h('button', { class: 'btn ghost small', onclick: () => navigate('#/') }, 'Switch user')),
      h('nav', { class: 'tabs', 'aria-label': 'Sections' }, tabs.map(([id, label]) =>
        h('button', { class: 'tab' + (tab === id ? ' active' : ''), 'aria-current': tab === id ? 'page' : null, onclick: () => navigate(`#/adult/${role}/${id}`) }, label)))),
    h('main', { class: 'adult-main' }, body)));
}

// ───────── Situations list ─────────
export function renderSituations(app, role) {
  const pid = state.active;
  const R = ROLE[role];
  const q = adultQueue(pid, role);
  const d = data(pid);
  const left = q.next.length;
  const answered = SITUATIONS.filter(s => s.source === role && d.adult[role][s.id] && d.adult[role][s.id].path !== 'no_observation');
  const summary = attributeSummary(pid);
  const needsSecond = new Set(summary.filter(a => (a.appeared || a.waiting) && a.sources.length === 1 && !a.sources.includes(role)).map(a => a.attr));

  const item = (s, extra) => {
    const dm = domainById(s.domain);
    const confirms = s.options.some(o => o.attr && needsSecond.has(o.attr));
    return h('button', { class: 'sit-item', onclick: () => navigate(`#/adult/${role}/situation/${s.id}`) },
      h('span', { class: 'si-ic' }, dm.num),
      h('span', { class: 'si-t' }, h('b', {}, s.title), h('span', {}, `${dm.name}`)),
      confirms ? h('span', { class: 'tag home', title: 'Your answer can add a second source to an attribute' }, '✓ Can confirm') : null,
      extra || null, h('span', { 'aria-hidden': 'true' }, '›'));
  };

  const msg = left === 0
    ? `All ${role === 'home' ? 'home' : 'classroom'} situations are answered. Thank you!`
    : `${left} situation${left === 1 ? '' : 's'} left. Your answers help us get to know ${R.you} better.`;
  const pct = Math.round(((q.total - q.unanswered.length) / q.total) * 100);

  adultShell(app, role, 'situations', [
    h('div', { class: 'progress-msg' }, h('span', {}, msg), h('div', { class: 'bar', role: 'progressbar', 'aria-valuenow': pct, 'aria-valuemin': 0, 'aria-valuemax': 100 }, h('i', { style: { width: pct + '%' } })), h('b', {}, pct + '%')),
    h('div', { class: 'panel' },
      h('h2', {}, role === 'home' ? 'Situations from home' : 'Situations from the classroom'),
      h('p', { class: 'muted' }, role === 'home'
        ? 'Each one asks what your child did in a real situation, or a similar one. If nothing like it has happened, open “More details” for a short, ordinary activity you can try together.'
        : 'Each one asks what you observed in class, or in a similar situation. If it has not come up, “More details” suggests a short, ordinary activity.'),
      q.unanswered.length ? h('div', { class: 'sit-list' }, q.unanswered.map(s => item(s))) : h('p', { class: 'muted' }, 'No new situations right now.')),
    q.later.length ? h('div', { class: 'panel' }, h('h2', {}, 'Ask again later'), h('p', { class: 'muted small' }, 'You had not noticed these yet — that is completely fine. Come back when a similar moment happens.'),
      h('div', { class: 'sit-list' }, q.later.map(s => item(s, h('span', { class: 'tag done' }, 'Not noticed yet'))))) : null,
    answered.length ? h('div', { class: 'panel' }, h('h2', {}, 'Answered'), h('div', { class: 'sit-list' }, answered.map(s => {
      const a = d.adult[role][s.id];
      const opt = s.options.find(o => o.id === a.optionId);
      return h('div', { class: 'sit-item' }, h('span', { class: 'si-ic' }, '✓'), h('span', { class: 'si-t' }, h('b', {}, s.title), h('span', {}, `${opt?.text || ''} · ${fmtDate(a.at)}`)));
    }))) : null,
  ]);
}

// ───────── Situation form ─────────
export function renderSituationForm(app, role, sitId) {
  const pid = state.active;
  const s = SITUATIONS.find(x => x.id === sitId && x.source === role);
  if (!s) return navigate(`#/adult/${role}/situations`);
  const R = ROLE[role];
  const dm = domainById(s.domain);
  let sel = null, fuSel = null, topic = null;
  const optsWrap = h('div', { role: 'radiogroup', 'aria-label': 'What happened' });
  const fuWrap = h('div');
  const topicWrap = h('div');
  const saveBtn = h('button', { class: 'btn', disabled: true, onclick: submit }, 'Save answer');
  const note = h('textarea', { class: 'field', rows: 2, placeholder: 'Optional: a few words about what happened', 'aria-label': 'Optional note', maxlength: 240 });

  const refresh = () => {
    [...optsWrap.children].forEach(b => { const on = b.dataset.id === sel; b.classList.toggle('sel', on); b.setAttribute('aria-checked', on); });
    const opt = s.options.find(o => o.id === sel);
    fuWrap.replaceChildren();
    topicWrap.replaceChildren();
    if (opt?.followUp) {
      const fu = FOLLOW_UPS[opt.followUp];
      fuWrap.append(h('div', { class: 'panel', style: { background: '#FCFAFF' } },
        h('h3', { style: { marginTop: 0 } }, fu.prompt), h('p', { class: 'muted small' }, 'A quick follow-up so we understand the answer correctly.'),
        fu.options.map(fo => h('button', { class: 'opt' + (fuSel === fo.id ? ' sel' : ''), role: 'radio', 'aria-checked': fuSel === fo.id, onclick: () => { fuSel = fo.id; refresh(); } }, h('span', { class: 'radio' }), fo.text))));
    }
    if (s.askTopic && opt?.path === 'evidence') {
      topicWrap.append(h('h3', {}, 'Which topic?'), h('div', { class: 'topic-chips' }, TOPICS.map(t => h('button', { class: topic === t.id ? 'sel' : '', onclick: () => { topic = t.id; refresh(); } }, `${t.icon} ${t.label}`))));
    }
    saveBtn.disabled = !sel || (opt?.followUp && !fuSel);
  };
  s.options.forEach(o => optsWrap.append(h('button', { class: 'opt', role: 'radio', 'data-id': o.id, onclick: () => { sel = o.id; fuSel = null; refresh(); } }, h('span', { class: 'radio' }), o.text)));

  function submit() {
    const res = recordAdult(pid, role, s.id, sel, { followUpOption: fuSel, topic, note: note.value.trim() });
    renderThanks(app, role, s, res);
  }

  adultShell(app, role, 'situations', h('div', { class: 'sit-form' },
    h('div', { style: { display: 'flex', gap: '8px', alignItems: 'center', flexWrap: 'wrap' } }, h('span', { class: 'tag' }, `${dm.num} · ${dm.name}`), statusTag(s.status)),
    h('h2', { class: 'sit-prompt' }, s.prompt),
    h('p', { class: 'sit-context' }, s.context || (role === 'home' ? 'Think of what happened the last time, or a similar situation.' : 'Think of what you observed, or a similar situation.')),
    optsWrap, topicWrap, fuWrap,
    h('details', { class: 'more' }, h('summary', {}, 'More details — nothing like this has happened yet?'),
      h('p', { class: 'small', style: { margin: '8px 0 0' } }, 'Try this short, ordinary activity with the child, then come back and answer:'),
      h('ol', {}, s.tryTogether.map(t => h('li', {}, t))),
      h('p', { class: 'small muted', style: { margin: 0 } }, 'It is just play — never create a difficult or embarrassing moment for the child.')),
    note,
    h('div', { class: 'form-actions' },
      h('button', { class: 'btn ghost', onclick: () => navigate(`#/adult/${role}/situations`) }, 'Continue later'),
      saveBtn)));
}

function renderThanks(app, role, s, res) {
  const pid = state.active;
  const q = adultQueue(pid, role);
  const nextSit = q.unanswered[0];
  const p = domainProgress(pid, s.domain);
  const dm = domainById(s.domain);
  const R = ROLE[role];
  const path = res.record.path;
  const msgs = {
    evidence: 'This was added as evidence on the Learner Profile.',
    support: 'This was added to “What helps them learn”.',
    not_counted: 'Thank you — this observation is saved. It helps us understand the full picture.',
    no_observation: 'No problem at all. We will ask again later with another situation.',
  };
  adultShell(app, role, 'situations', h('div', { class: 'panel thanks' },
    charImg(res.newlyAppeared.length ? ATTRIBUTES[res.newlyAppeared[0]].character : 'kuni'),
    h('h2', {}, 'Thank you!'),
    h('p', {}, msgs[path]),
    res.newlyAppeared.length ? h('p', { style: { fontWeight: 800, color: 'var(--purple)' } }, `✨ New on the card: ${res.newlyAppeared.map(a => ATTRIBUTES[a].name).join(', ')}`) : null,
    h('p', { class: 'muted' }, q.next.length ? `${q.next.length} situation${q.next.length === 1 ? '' : 's'} left. Your answers help us get to know ${R.you} better.` : 'You have answered every situation.'),
    h('div', { class: 'form-actions', style: { justifyContent: 'center' } },
      p[role].complete ? h('button', { class: 'btn yellow', onclick: () => navigate(`#/adult/${role}/report/${s.domain}`) }, `📊 ${dm.name} report`) : null,
      nextSit ? h('button', { class: 'btn', onclick: () => navigate(`#/adult/${role}/situation/${nextSit.id}`) }, 'Next situation') : null,
      h('button', { class: 'btn ghost', onclick: () => navigate(`#/adult/${role}/situations`) }, 'Continue later'))));
}

// ───────── Learner Profile card (two layers) ─────────
export function profileCard(role, { domain = null, limitOverride = null } = {}) {
  const pid = state.active;
  const name = activeProfile()?.name || 'Child';
  const list = appearedAttributes(pid, domain);
  const helps = supportLines(pid, domain);
  let showAll = false;
  const wrap = h('div', { class: 'pcard' });

  const rowFor = (a) => {
    const A = a.def, C = CHARACTERS[A.character];
    const isNew = isNewFor(pid, role, a.attr);
    const layer2 = h('div', { class: 'layer2' },
      a.evidence.slice(0, 6).map(e => h('div', { class: 'ev-line' }, srcIcon(e.source), h('span', {}, e.line))),
      h('div', { class: 'sugg' }, '💡 ', role === 'home' ? A.homeTip : A.classTip));
    const open = role === 'classroom';
    layer2.hidden = !open;
    const head = h('button', { class: 'attr-row-btn', 'aria-expanded': open, onclick: () => { layer2.hidden = !layer2.hidden; head.setAttribute('aria-expanded', !layer2.hidden); } },
      h('img', { class: 'av', src: C.img, alt: C.name }),
      h('span', { class: 'an' }, h('b', {}, A.name), ' ', h('span', {}, `(${A.def})`), isNew ? h('span', { class: 'new-spark', title: 'New' }, ' ✨') : null),
      h('span', { class: 'src-icons' }, a.sources.map(srcIcon)));
    return h('div', { class: 'attr-row' }, head, layer2);
  };

  const draw = () => {
    const limit = limitOverride ?? 4;
    const shown = showAll ? list : list.slice(0, limit);
    wrap.replaceChildren(...[
      h('div', { class: 'pcard-head' }, charImg('kuni'), h('div', {}, h('h2', {}, domain ? domainById(domain).name : `${name}'s strengths`), h('span', { class: 'muted small' }, 'Positive attributes, each backed by evidence. Source icons show who saw it.'))),
      list.length ? shown.map(rowFor) : h('div', { style: { padding: '18px 20px' }, class: 'muted' }, 'No attributes yet. They will appear here as soon as there is evidence from the child, home or classroom.'),
      list.length > shown.length ? h('button', { class: 'more-line', onclick: () => { showAll = true; draw(); } }, `+${list.length - shown.length} more attribute${list.length - shown.length === 1 ? '' : 's'}`) : null,
      helps.length ? h('div', { class: 'helps' }, h('b', {}, 'What helps them learn: '), helps.slice(0, 3).map(s => s.text).join(' · ')) : null,
      list.length ? h('div', { class: 'tipline' }, '💡 ', role === 'home' ? list[0].def.homeTip : list[0].def.classTip) : null,
    ].flat().filter(Boolean));
    wrap.querySelectorAll('.attr-row-btn').forEach(b => Object.assign(b.style, { display: 'flex', alignItems: 'center', gap: '14px', width: '100%', padding: '14px 20px', textAlign: 'left' }));
  };
  draw();
  return wrap;
}

export function renderCardTab(app, role) {
  const pid = state.active;
  const card = profileCard(role);
  adultShell(app, role, 'card', [
    h('div', { class: 'grid-2' },
      h('div', {}, card),
      h('div', {},
        h('div', { class: 'panel' }, h('h2', {}, role === 'home' ? 'How to read this card' : 'Reading the card'),
          h('ul', { class: 'clean' },
            h('li', {}, 'Every attribute rests on evidence from a real situation. One piece is enough; each further source adds its icon: 🧒 child · 🏠 home · 🏫 classroom.'),
            h('li', {}, role === 'home' ? 'Tap an attribute to see the evidence and a suggestion for home.' : 'Evidence and a classroom suggestion are shown for every attribute.'),
            h('li', {}, '✨ marks an attribute you are seeing for the first time.'),
            h('li', {}, 'A missing attribute is not a weakness — it simply has not been observed yet.'))),
        h('div', { class: 'panel' }, h('h2', {}, 'Domains'), domainTiles(role, true)))),
  ]);
  setTimeout(() => markSeen(pid, role), 1500);
}

export function domainTiles(role, compact = false) {
  const pid = state.active;
  return h('div', { class: 'domain-tiles' }, DOMAINS.map(dm => {
    if (dm.status !== 'active') {
      return h('div', { class: 'dtile hold' }, h('div', { class: 'dt-art', style: { backgroundPosition: dm.crop } }, h('span', { class: 'num' }, dm.num)),
        h('div', { class: 'dt-body' }, h('b', {}, dm.name), h('span', { class: 'tag proposed' }, 'On hold — pending safeguarding decision')));
    }
    const p = domainProgress(pid, dm.id);
    const n = appearedAttributes(pid, dm.id).length;
    return h('button', { class: 'dtile', onclick: () => navigate(`#/adult/${role}/report/${dm.id}`) },
      h('div', { class: 'dt-art', style: { backgroundPosition: dm.crop } }, h('span', { class: 'num' }, dm.num)),
      h('div', { class: 'dt-body' }, h('b', {}, dm.name),
        h('span', { class: 'small muted' }, n ? `${n} attribute${n > 1 ? 's' : ''} observed` : 'Nothing observed yet'),
        h('div', { class: 'dt-src' },
          h('span', { class: 'tag child' }, `🧒 ${p.child.done}/${p.child.total}`),
          h('span', { class: 'tag home' }, `🏠 ${p.home.done}/${p.home.total}`),
          h('span', { class: 'tag classroom' }, `🏫 ${p.classroom.done}/${p.classroom.total}`),
          p.reportReady ? h('span', { class: 'tag official' }, 'Report ready') : h('span', { class: 'tag done' }, p.anyActivity ? 'In progress' : 'Not started'))));
  }));
}

export function renderReportsTab(app, role) {
  adultShell(app, role, 'reports', [
    h('div', { class: 'panel' }, h('h2', {}, 'Full Domain Reports'),
      h('p', { class: 'muted' }, 'A report is generated when the child, home or classroom completes the situations in a domain. It brings together everything observed so far from all three sources.'),
      domainTiles(role)),
  ]);
}

export function renderAbout(app, role) {
  adultShell(app, role, 'about', [
    h('div', { class: 'panel' }, h('h2', {}, 'About the KUN Learner Profile'),
      h('p', {}, 'The Learner Profile is a living card that shows a child’s strengths as positive attributes. It describes; it does not diagnose: positive attributes only, with no scores, no levels and no labels. Every attribute has traceable evidence from a real situation with the child, at home or in the classroom, and comes with a practical next step.'),
      h('h3', {}, 'Seven domains · 12 active attributes'),
      h('div', { class: 'table-scroll' }, h('table', { class: 'ev' }, h('thead', {}, h('tr', {}, h('th', {}, 'Domain'), h('th', {}, 'Attribute'), h('th', {}, 'Character'), h('th', {}, 'What it does not mean'))),
        h('tbody', {}, Object.values(ATTRIBUTES).map(A => h('tr', {}, h('td', {}, domainById(A.domain).name), h('td', {}, h('b', {}, A.name), ` — ${A.def}`), h('td', {}, CHARACTERS[A.character].name), h('td', {}, A.boundary)))))),
      h('h3', {}, 'Limits to be clear about'),
      h('ul', { class: 'clean' },
        h('li', {}, 'Attributes describe what appeared in specific situations; they do not predict later performance.'),
        h('li', {}, 'The situations have not yet been tested scientifically; a pilot is planned.'),
        h('li', {}, '“Feelings about learning” and the Balanced attribute are on hold pending a child-safeguarding decision.'),
        h('li', {}, 'This build is a DRAFT for review: wording, images and narration still need the approvals listed in the design proposal before use with real children.'))),
  ]);
}
