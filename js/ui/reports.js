// Full Domain Report — Parent (Home) and Teacher (Classroom) versions.
// Consolidates every source's evidence for the domain. Never invents, never ranks, never
// turns missing evidence into a weakness.
import { h, fmtDate, charImg } from './dom.js';
import { ATTRIBUTES, CHARACTERS, SOURCES, SUPPORT, domainById } from '../data/framework.js';
import { SITUATIONS } from '../data/situations.js';
import { missionsFor } from '../data/missions.js';
import { TOPICS } from '../data/situations.js';
import { state, data, activeProfile, attributeSummary, supportLines, domainProgress, domainEvidence } from '../engine.js';
import { navigate } from '../router.js';
import { adultShell, srcIcon, ROLE, profileCard } from './adult.js';

const SRC_NAME = { child: 'the child’s adventures', home: 'home', classroom: 'the classroom' };
const listJoin = arr => arr.length <= 1 ? arr.join('') : arr.slice(0, -1).join(', ') + ' and ' + arr[arr.length - 1];

export function renderAdultReport(app, role, domainId) {
  const dm = domainById(domainId);
  if (!dm) return navigate(`#/adult/${role}/reports`);
  const pid = state.active;
  const name = activeProfile()?.name || 'the child';
  const R = ROLE[role];
  if (dm.status !== 'active') {
    return adultShell(app, role, 'reports', h('div', { class: 'panel' }, h('h2', {}, dm.name),
      h('p', {}, 'This domain and its attribute (Balanced) are on hold until a clear child-safeguarding and response pathway is approved. No situations are asked and no report is produced for this domain.'),
      h('button', { class: 'btn ghost', onclick: () => navigate(`#/adult/${role}/reports`) }, '← All domains')));
  }

  const p = domainProgress(pid, domainId);
  const summary = attributeSummary(pid).filter(a => a.def.domain === domainId);
  const appeared = summary.filter(a => a.appeared).sort((a, b) => (b.lastAt || '').localeCompare(a.lastAt || ''));
  const waiting = summary.filter(a => a.waiting);
  const notYet = summary.filter(a => !a.appeared && !a.waiting);
  const ev = domainEvidence(pid, domainId);
  const notCounted = ev.filter(e => e.path === 'not_counted');
  const noObs = ev.filter(e => e.path === 'no_observation');
  const helps = supportLines(pid, domainId);
  const topics = [...new Set(ev.map(e => e.details?.topic).filter(Boolean))];
  const participated = ['child', 'home', 'classroom'].filter(s => p[s].done > 0);

  // ── analytical summary (only from what exists) ──
  const sentences = [];
  if (!participated.length) {
    sentences.push(`No situations have been completed in this domain yet, so there is nothing to describe. That is not a gap in ${name} — it simply has not been observed.`);
  } else {
    sentences.push(`Information in this domain comes from ${listJoin(participated.map(s => SRC_NAME[s]))}.`);
    if (appeared.length) {
      sentences.push(`${appeared.length === 1 ? 'One attribute was' : `${appeared.length} attributes were`} observed: ${listJoin(appeared.map(a => `${a.def.name} (${a.def.def})`))}.`);
      const multi = appeared.filter(a => a.sources.length > 1);
      if (multi.length) sentences.push(`${listJoin(multi.map(a => a.def.name))} ${multi.length === 1 ? 'was' : 'were'} seen in more than one setting (${listJoin([...new Set(multi.flatMap(a => a.sources))].map(s => SOURCES[s].label.toLowerCase()))}), which makes ${multi.length === 1 ? 'it' : 'them'} a consistent pattern across places.`);
      const single = appeared.filter(a => a.sources.length === 1);
      if (single.length) sentences.push(`${listJoin(single.map(a => `${a.def.name} (${SOURCES[a.sources[0]].label.toLowerCase()})`))} rest${single.length === 1 ? 's' : ''} on one source so far; one piece of evidence is enough for an attribute to appear, and another source can add its confirmation.`);
      const repeated = appeared.filter(a => a.evidence.length > 1 && new Set(a.evidence.map(e => e.situation)).size > 1);
      if (repeated.length) sentences.push(`${listJoin(repeated.map(a => a.def.name))} appeared in more than one situation.`);
    } else {
      sentences.push(`No attribute in this domain has appeared yet from the situations completed. This describes only these situations; it is not a weakness.`);
    }
    if (waiting.length) sentences.push(`A first clue was noticed for ${listJoin(waiting.map(a => a.def.name))}; it will appear once another source confirms it.`);
    if (helps.length) sentences.push(`What seems to help: ${listJoin(helps.map(s => s.text.toLowerCase()))}.`);
    if (topics.length) sentences.push(`Topics mentioned: ${listJoin(topics.map(t => TOPICS.find(x => x.id === t)?.label || t))}.`);
  }

  // ── source participation ──
  const srcBox = (s, label) => {
    const st = p[s];
    let txt;
    if (s === 'child') txt = st.done ? `${st.done} of ${st.total} adventures completed` : 'Adventures not started yet';
    else txt = st.done ? `${st.done} of ${st.total} situations answered${st.observed < st.done ? ` (${st.done - st.observed} not noticed yet)` : ''}` : (s === role ? 'You have not answered these yet' : 'Not taken part yet');
    return h('div', { class: `src-box ${s}` }, h('b', {}, `${SOURCES[s].icon} ${label}`), h('span', { class: 'small' }, txt), st.complete ? h('div', {}, h('span', { class: 'tag official' }, 'Complete')) : null);
  };

  // ── per-attribute analysis ──
  const attrBlock = a => {
    const A = a.def, C = CHARACTERS[A.character];
    const conf = a.sources.length > 1 ? h('span', { class: 'confirm multi' }, `Confirmed by ${a.sources.length} sources`) : h('span', { class: 'confirm' }, `Seen by 1 source`);
    const situations = [...new Set(a.evidence.map(e => e.situationTitle))];
    return h('div', { class: 'attr-analysis' },
      h('div', { class: 'aa-head' }, h('img', { src: C.img, alt: C.name }),
        h('div', { style: { flex: 1 } }, h('h3', {}, `${A.icon} ${A.name}`), h('div', { class: 'muted' }, A.def, ` · ${C.name}`)),
        h('div', { class: 'src-icons' }, a.sources.map(srcIcon)), conf),
      h('div', { class: 'table-scroll' }, h('table', { class: 'ev' },
        h('thead', {}, h('tr', {}, h('th', {}, 'Source'), h('th', {}, 'Situation'), h('th', {}, 'What was observed'), h('th', {}, 'Date'))),
        h('tbody', {}, a.evidence.map(e => h('tr', {}, h('td', {}, srcIcon(e.source)), h('td', {}, e.situationTitle), h('td', {}, e.line, e.weak ? h('span', { class: 'small muted' }, ' (a choice — counted together with another source)') : null), h('td', { class: 'small muted' }, fmtDate(e.at))))))),
      role === 'classroom'
        ? h('p', { class: 'small' }, h('b', {}, 'Why this counts: '), `Each line is a positive action matching “${A.def}”, recorded as evidence for this attribute only. Boundary applied: ${A.boundary} Contributing situations: ${listJoin(situations)}.`)
        : h('p', { class: 'small' }, h('b', {}, 'What this means: '), `${name} ${A.def} — seen in ${listJoin(situations)}. This describes what happened in these situations, not a fixed trait.`),
      h('div', { class: 'sugg' }, '💡 ', role === 'home' ? A.homeTip : A.classTip));
  };

  const childLines = ev.filter(e => e.source === 'child');
  const homeLines = ev.filter(e => e.source === 'home');
  const classLines = ev.filter(e => e.source === 'classroom');
  const describe = e => {
    if (e.path === 'evidence') return e.line;
    if (e.path === 'support') return `${SUPPORT[e.support]?.text || 'Support information'} (support information)`;
    if (e.path === 'not_counted') return e.optionText ? `${e.optionText} (noted)` : childNoted(e);
    return e.optionText ? `${e.optionText}` : 'Visited, no specific action observed';
  };
  const obsList = (lines, s) => lines.length
    ? h('ul', { class: 'clean' }, lines.map(e => h('li', {}, h('b', {}, e.situationTitle), ' — ', describe(e), h('span', { class: 'small muted' }, ` · ${fmtDate(e.at)}`))))
    : h('p', { class: 'small muted' }, s === 'child' ? 'The child has not done the adventures in this world yet.' : s === role ? 'You have not answered situations in this domain yet.' : `${SOURCES[s].label} has not taken part in this domain yet.`);

  // practical ideas
  const ideaAttrs = appeared.length ? appeared.map(a => a.def) : summary.map(a => a.def);
  const ideas = role === 'home'
    ? ideaAttrs.flatMap(A => A.homeActivities.map(t => ({ A, t })))
    : ideaAttrs.flatMap(A => A.classActivities.map(t => ({ A, t })));

  // next steps (neutral)
  const next = [];
  for (const s of ['child', 'home', 'classroom']) {
    if (!p[s].complete) {
      if (s === 'child') next.push(`${name} can visit ${dm.world} to finish the adventures there (${p.child.total - p.child.done} left).`);
      else if (s === role) next.push(`Answer the remaining ${p[s].total - p[s].done} ${s} situation(s) in this domain.`);
      else next.push(`${SOURCES[s].label} observations, when available, can add a second source.`);
    }
  }
  for (const a of appeared.filter(x => x.sources.length === 1)) next.push(`${a.def.name}: a ${['child', 'home', 'classroom'].filter(s => !a.sources.includes(s)).map(s => SOURCES[s].label.toLowerCase()).join(' or ')} observation could confirm it.`);
  if (noObs.length) next.push(`${noObs.length} situation(s) were “not noticed yet” — they will be asked again later.`);

  const generated = new Date().toISOString();
  adultShell(app, role, 'reports', [
    h('div', { class: 'no-print', style: { display: 'flex', gap: '8px', marginBottom: '12px', flexWrap: 'wrap' } },
      h('button', { class: 'btn ghost small', onclick: () => navigate(`#/adult/${role}/reports`) }, '← All domains'),
      window.self === window.top ? h('button', { class: 'btn ghost small', onclick: () => window.print() }, '🖨️ Print / save PDF') : null),
    h('div', { class: 'report-hero', style: { backgroundPosition: dm.crop } },
      h('div', { class: 'rh-in' }, h('span', { class: 'tag' }, `Domain ${dm.num} · Full Domain Report · ${R.label} version`),
        h('h1', {}, dm.name), h('p', {}, `${name} · generated ${fmtDate(generated)}${p.reportReady ? '' : ' · in progress'}`))),
    h('div', { class: 'panel' }, h('h2', {}, 'Summary'), sentences.map(s => h('p', { style: { margin: '6px 0' } }, s))),
    h('div', { class: 'panel' }, h('h2', {}, 'Who took part'), h('div', { class: 'src-status' }, srcBox('child', 'Child'), srcBox('home', 'Home'), srcBox('classroom', 'Classroom'))),
    h('div', { class: 'panel' }, h('h2', {}, 'Attributes observed'),
      appeared.length ? appeared.map(attrBlock) : h('p', { class: 'muted' }, 'None yet in this domain.'),
      waiting.length ? h('div', {}, h('h3', {}, 'First clues — waiting for another source'),
        waiting.map(a => h('p', {}, srcIcon(a.sources[0]), ' ', h('b', {}, a.def.name), ` — ${a.evidence[0].line}. `, h('span', { class: 'muted small' }, 'This kind of choice is made by most children, so it appears once home or the classroom also sees it.')))) : null,
      notYet.length ? h('div', { class: 'note-box', style: { marginTop: '12px' } }, h('b', {}, 'Not observed yet: '), notYet.map(a => a.def.name).join(', '), '. ', 'This only means no situation has shown it so far — it is not a weakness. We will keep asking with other situations.') : null),
    h('div', { class: 'grid-3' },
      h('div', { class: 'panel' }, h('h2', {}, '🧒 Child’s adventures'), obsList(childLines, 'child')),
      h('div', { class: 'panel' }, h('h2', {}, role === 'home' ? '🏠 Your observations' : '🏠 Home observations'), obsList(homeLines, 'home')),
      h('div', { class: 'panel' }, h('h2', {}, role === 'classroom' ? '🏫 Your observations' : '🏫 Classroom observations'), obsList(classLines, 'classroom'))),
    h('div', { class: 'grid-2' },
      h('div', { class: 'panel' }, h('h2', {}, role === 'home' ? 'What helps them learn' : 'Learning conditions & support'),
        helps.length ? h('ul', { class: 'clean' }, helps.map(s => h('li', {}, s.text, ' ', h('span', { class: 'src-icons', style: { display: 'inline-flex', verticalAlign: 'middle' } }, s.sources.map(srcIcon))))) : h('p', { class: 'muted' }, 'No support information in this domain yet.'),
        role === 'classroom' && notCounted.length ? h('div', {}, h('h3', {}, 'Other valid observations (not counted as an attribute)'),
          h('ul', { class: 'clean small' }, notCounted.map(e => h('li', {}, srcIcon(e.source), ' ', e.situationTitle, ' — ', e.optionText || childNoted(e), e.details?.followUpText ? ` · follow-up: ${e.details.followUpText}` : '')))) : null),
      h('div', { class: 'panel' }, h('h2', {}, role === 'home' ? 'Ideas to try at home' : 'Classroom opportunities'),
        !appeared.length ? h('p', { class: 'small muted' }, 'Everyday ideas for this area:') : null,
        h('ul', { class: 'clean' }, ideas.map(i => h('li', {}, i.t, h('span', { class: 'small muted' }, ` (${i.A.name})`)))))),
    h('div', { class: 'panel' }, h('h2', {}, 'Next steps'), next.length ? h('ul', { class: 'clean' }, next.map(n => h('li', {}, n))) : h('p', {}, 'All sources have taken part in this domain. The profile keeps growing with every new situation.')),
    h('div', { class: 'note-box' }, 'This report describes what was observed in specific situations. It is not a test, a diagnosis or a prediction, and it does not compare the child with other children. A missing attribute is not a weakness. “What helps them learn” is support information, not an attribute.'),
  ]);
}

function childNoted(e) {
  const ms = missionsFor(e.domain).find(m => m.id === e.situation);
  const r = ms?.outcomes?.[e.option]?.reflect;
  return r ? r.replace(/^You\b/, 'The child').replace(/\byou\b/g, 'they').replace(/\byour\b/g, 'their').replace(/!$/, '.') : 'Took part in the adventure';
}
