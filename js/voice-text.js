// Shared narration text rules, used by the browser (js/audio.js) and by
// tools/build-voice-script.mjs, so recorded clip keys always match what the app says.

/** Removes the child's name from a line so one recorded clip fits every child.
 *  "Hi Sara! Welcome" → "Hi! Welcome", "Good morning, Sara!" → "Good morning!" */
export function stripName(text, name) {
  if (!name) return text;
  const n = name.trim().replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  if (!n) return text;
  return text.replace(new RegExp(`,?\\s*\\b${n}\\b(?=[\\s!?.,']|$)`, 'g'), '').replace(/\s+([!?.,])/g, '$1').trim();
}

export function splitSentences(text) {
  return String(text).split(/(?<=[.!?])\s+/).map(s => s.trim()).filter(Boolean);
}

/** Lookup key: lowercase, straight apostrophes, no punctuation, single spaces. */
export function voiceKey(sentence) {
  return String(sentence).toLowerCase().replace(/[’‘]/g, "'").replace(/[^a-z0-9' ]+/g, ' ').replace(/\s+/g, ' ').trim();
}
