// Evidence engine + persistence for the KUN Learner Profile.
// Implements the official rules: four paths, one option → one attribute, one piece of evidence
// is enough, weak child choices wait for confirmation, never "disappear", positive only.

import { ATTRIBUTES, ACTIVE_ATTRS, DOMAINS, SUPPORT, CHARACTERS } from './data/framework.js';
import { SITUATIONS, FOLLOW_UPS, situationsFor } from './data/situations.js';
import { MISSIONS, missionsFor, missionById } from './data/missions.js';

const KEY = 'kun-learner-profile-v1';
const listeners = new Set();

function blankProfileData() {
  return { evidence: [], missions: {}, adult: { home: {}, classroom: {} }, appeared: {}, shelf: {},
           seen: { home: {}, classroom: {} }, shelfAnnounced: {}, resume: null, childSessionCount: 0 };
}

function load() {
  try {
    const raw = localStorage.getItem(KEY);
    if (raw) return JSON.parse(raw);
  } catch (e) { /* storage unavailable */ }
  return { profiles: [], active: null, data: {}, settings: { muted: false, captions: true } };
}

export const state = load();

export function save() {
  try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* ignore */ }
  listeners.forEach(fn => fn());
}
export const onChange = fn => (listeners.add(fn), () => listeners.delete(fn));

// ───────── profiles ─────────
export function createProfile(name) {
  const id = 'p' + Date.now().toString(36);
  state.profiles.push({ id, name: name.trim() || 'Explorer', createdAt: new Date().toISOString() });
  state.data[id] = blankProfileData();
  state.active = id;
  save();
  return id;
}
export function setActive(id) { state.active = id; save(); }
export function activeProfile() { return state.profiles.find(p => p.id === state.active) || null; }
export function data(pid = state.active) {
  if (!state.data[pid]) state.data[pid] = blankProfileData();
  return state.data[pid];
}
export function deleteProfile(id) {
  state.profiles = state.profiles.filter(p => p.id !== id);
  delete state.data[id];
  if (state.active === id) state.active = state.profiles[0]?.id || null;
  save();
}

const now = () => new Date().toISOString();
const rid = () => 'e' + Math.random().toString(36).slice(2, 9) + Date.now().toString(36).slice(-4);

// ───────── attribute status ─────────
export function countedEvidence(pid, attr) {
  return data(pid).evidence.filter(e => e.path === 'evidence' && e.attr === attr);
}

/** Recompute which attributes appear. Appearance is permanent (never "disappears"). */
function refreshAppeared(pid) {
  const d = data(pid);
  const newly = [];
  for (const attr of ACTIVE_ATTRS) {
    if (d.appeared[attr]) continue;
    const ev = countedEvidence(pid, attr);
    if (!ev.length) continue;
    const strong = ev.filter(e => !e.weak);
    const sources = new Set(ev.map(e => e.source));
    // weak evidence needs a second, different source
    const ok = strong.length > 0 || sources.size >= 2;
    if (ok) {
      const at = ev.map(e => e.at).sort().pop();
      d.appeared[attr] = at;
      newly.push(attr);
    }
  }
  // the child's shelf keeps every appeared attribute for good
  for (const attr of Object.keys(d.appeared)) if (!d.shelf[attr]) d.shelf[attr] = d.appeared[attr];
  return newly;
}

export function attributeSummary(pid = state.active) {
  const d = data(pid);
  return ACTIVE_ATTRS.map(attr => {
    const ev = countedEvidence(pid, attr);
    const sources = [...new Set(ev.map(e => e.source))];
    const appearedAt = d.appeared[attr] || null;
    const lastAt = ev.length ? ev.map(e => e.at).sort().pop() : null;
    return { attr, def: ATTRIBUTES[attr], appeared: !!appearedAt, appearedAt, lastAt,
             sources, evidence: ev.slice().sort((a, b) => b.at.localeCompare(a.at)),
             waiting: !appearedAt && ev.length > 0 };
  });
}

export function appearedAttributes(pid = state.active, domain = null) {
  return attributeSummary(pid)
    .filter(a => a.appeared && (!domain || a.def.domain === domain))
    .sort((a, b) => (b.lastAt || '').localeCompare(a.lastAt || ''));
}

export function supportLines(pid = state.active, domain = null) {
  const map = new Map();
  for (const e of data(pid).evidence) {
    if (e.path !== 'support' || !e.support) continue;
    if (domain && e.domain !== domain) continue;
    const cur = map.get(e.support) || { key: e.support, text: SUPPORT[e.support]?.text || e.support, sources: new Set(), at: '' , records: [] };
    cur.sources.add(e.source); cur.records.push(e);
    if (e.at > cur.at) cur.at = e.at;
    map.set(e.support, cur);
  }
  return [...map.values()].map(s => ({ ...s, sources: [...s.sources] })).sort((a, b) => b.at.localeCompare(a.at));
}

// ───────── child missions ─────────
/**
 * Records a child mission outcome and returns the Discovery Card description.
 * Card modes: discovered | again | clue | explored
 */
export function recordMission(pid, missionId, outcomeKey, details = {}) {
  const m = missionById(missionId);
  const o = m.outcomes[outcomeKey] || m.outcomes.idle;
  const d = data(pid);
  const at = now();
  const rec = { id: rid(), source: 'child', domain: m.domain, situation: m.id, situationTitle: m.title,
                option: outcomeKey, path: o.path, attr: o.attr || null, weak: !!o.weak, line: o.line || null,
                support: o.support || null, at, details };
  d.evidence.push(rec);
  // secondary support records captured during the mission (never attributes)
  for (const s of details.supports || []) {
    if (s === o.support) continue;
    d.evidence.push({ id: rid(), source: 'child', domain: m.domain, situation: m.id, situationTitle: m.title,
      option: 'support:' + s, path: 'support', attr: null, support: s, at, details: {} });
  }
  const wasOnShelf = o.attr ? !!d.shelf[o.attr] : false;
  const newly = refreshAppeared(pid);
  const prev = d.missions[m.id];
  d.missions[m.id] = { status: 'done', outcome: outcomeKey, at, plays: (prev?.plays || 0) + 1 };
  d.resume = null;
  d.childSessionCount = (d.childSessionCount || 0) + 1;
  save();

  let mode, attr;
  if (o.path === 'evidence') {
    attr = o.attr;
    if (newly.includes(attr)) mode = 'discovered';
    else if (wasOnShelf || d.appeared[attr]) mode = 'again';
    else mode = 'clue'; // weak choice waiting for confirmation
  } else {
    attr = m.focus; mode = 'explored';
  }
  const A = ATTRIBUTES[attr];
  return { mode, attr, attribute: A, character: CHARACTERS[A.character], reflect: o.reflect, mission: m,
           newlyAppeared: newly, record: rec };
}

export function saveResume(pid, missionId, snapshot) {
  data(pid).resume = { missionId, snapshot, at: now() }; save();
}

// ───────── adult situations ─────────
export function recordAdult(pid, source, situationId, optionId, { followUpOption = null, topic = null, note = '' } = {}) {
  const s = SITUATIONS.find(x => x.id === situationId);
  const opt = s.options.find(o => o.id === optionId);
  let path = opt.path, fuEffect = null, fuText = null;
  if (opt.followUp && followUpOption) {
    const fu = FOLLOW_UPS[opt.followUp];
    const fo = fu.options.find(o => o.id === followUpOption);
    fuEffect = fo?.effect; fuText = fo?.text;
    if (fo?.effect === 'not_counted') path = 'not_counted';
  }
  const d = data(pid);
  const at = now();
  const rec = { id: rid(), source, domain: s.domain, situation: s.id, situationTitle: s.title, option: opt.id,
                optionText: opt.text, path, attr: path === 'evidence' ? opt.attr : null, weak: false,
                line: path === 'evidence' ? opt.line : null, support: opt.support || null, at,
                details: { followUp: opt.followUp || null, followUpOption, followUpText: fuText, topic, note,
                           originalPath: opt.path, originalAttr: opt.attr || null } };
  d.evidence.push(rec);
  d.adult[source][s.id] = { optionId, path, at, followUpOption, topic };
  const newly = refreshAppeared(pid);
  save();
  return { record: rec, newlyAppeared: newly };
}

export function adultQueue(pid, source) {
  const d = data(pid);
  const all = situationsFor(source);
  const summary = attributeSummary(pid);
  const needsSecond = new Set(summary.filter(a => (a.appeared || a.waiting) && a.sources.length === 1 && !a.sources.includes(source)).map(a => a.attr));
  const score = s => s.options.some(o => o.attr && needsSecond.has(o.attr)) ? 0 : 1;
  const unanswered = all.filter(s => !d.adult[source][s.id]);
  const later = all.filter(s => d.adult[source][s.id]?.path === 'no_observation');
  unanswered.sort((a, b) => score(a) - score(b));
  return { next: [...unanswered, ...later], unanswered, later, total: all.length };
}

// ───────── progress & domains ─────────
export function domainProgress(pid, domainId) {
  const d = data(pid);
  const dom = DOMAINS.find(x => x.id === domainId);
  if (dom.status !== 'active') return { onHold: true };
  const ms = missionsFor(domainId);
  const hs = situationsFor('home', domainId);
  const cs = situationsFor('classroom', domainId);
  const answered = (src, list) => list.filter(s => d.adult[src][s.id] && d.adult[src][s.id].path !== 'no_observation').length;
  const touched = (src, list) => list.filter(s => d.adult[src][s.id]).length;
  const p = {
    child: { done: ms.filter(m => d.missions[m.id]).length, total: ms.length },
    home: { done: touched('home', hs), observed: answered('home', hs), total: hs.length },
    classroom: { done: touched('classroom', cs), observed: answered('classroom', cs), total: cs.length },
  };
  for (const k of ['child', 'home', 'classroom']) p[k].complete = p[k].total > 0 && p[k].done >= p[k].total;
  p.reportReady = p.child.complete || p.home.complete || p.classroom.complete;
  p.anyActivity = p.child.done + p.home.done + p.classroom.done > 0;
  return p;
}

export function overallChildProgress(pid = state.active) {
  const d = data(pid);
  const total = MISSIONS.length;
  const done = MISSIONS.filter(m => d.missions[m.id]).length;
  return { done, total };
}

export function domainEvidence(pid, domainId) {
  return data(pid).evidence.filter(e => e.domain === domainId).sort((a, b) => b.at.localeCompare(a.at));
}

export function markSeen(pid, audience) {
  const d = data(pid);
  for (const a of Object.keys(d.appeared)) if (!d.seen[audience][a]) d.seen[audience][a] = now();
  save();
}
export function isNewFor(pid, audience, attr) { return !data(pid).seen[audience]?.[attr]; }

export function unannouncedShelf(pid = state.active) {
  const d = data(pid);
  return Object.keys(d.shelf).filter(a => !d.shelfAnnounced[a]);
}
export function markShelfAnnounced(pid = state.active) {
  const d = data(pid);
  for (const a of Object.keys(d.shelf)) d.shelfAnnounced[a] = now();
  save();
}

export function setSetting(k, v) { state.settings[k] = v; save(); }
export function resetAll() { localStorage.removeItem(KEY); location.reload(); }
