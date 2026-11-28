// Child missions (child source). Each mission is an interactive situation whose
// implementation lives in js/missions/<module>.js and returns an outcome key.
// `reflect` = the child-friendly sentence on the Discovery Card that mirrors what the child did.
// `weak: true` = one of the two official "not enough on their own" choices → waits for confirmation.

export const MISSIONS = [
  { id: 'CM-INI', domain: 'motivation', module: 'sky-chime', focus: 'initiator', status: 'proposed',
    title: 'The Sky Chime', subtitle: 'Something new at the summit', icon: '🎐', scene: 'summit',
    outcomes: {
      tried_new:     { path: 'evidence', attr: 'initiator', line: 'Chose to try the new sky chime', reflect: 'You uncovered the brand-new sky chime and played it!' },
      familiar_only: { path: 'not_counted', reflect: 'You made music on the summit drum!' },
      idle:          { path: 'no_observation', reflect: 'You visited the sunny summit!' },
    } },

  { id: 'CM-BRG', domain: 'habits', module: 'bridge', focus: 'persistent', status: 'official',
    title: "KUNI's Bridge", subtitle: 'The bridge fell — what now?', icon: '🌉', scene: 'treehouse',
    outcomes: {
      rebuilt_alone:   { path: 'evidence', attr: 'persistent', line: "Rebuilt KUNI's bridge on their own", reflect: 'The bridge fell, and you built it again!' },
      tried_then_help: { path: 'evidence', attr: 'resourceful', line: 'Tried first, then asked for help', reflect: 'You tried first, then asked KUNI for help!' },
      help_first:      { path: 'not_counted', reflect: 'You and KUNI fixed the bridge together!' },
      stopped:         { path: 'not_counted', reflect: "You visited KUNI's bridge!" },
      idle:            { path: 'no_observation', reflect: "You visited KUNI's bridge!" },
    } },

  { id: 'CM-ORG', domain: 'habits', module: 'seed', focus: 'organised', status: 'proposed',
    title: "WIKI's Seed Plan", subtitle: 'Grow a sunflower', icon: '🌻', scene: 'garden',
    outcomes: {
      in_order:  { path: 'evidence', attr: 'organised', line: "Followed WIKI's picture steps in order", reflect: 'You followed the steps, one, two, three!' },
      own_order: { path: 'not_counted', reflect: 'You grew a sunflower your own way!' },
      idle:      { path: 'no_observation', reflect: "You visited WIKI's garden!" },
    } },

  { id: 'CM-CUR', domain: 'interests', module: 'telescope', focus: 'curious', status: 'official',
    title: 'The Big Telescope', subtitle: 'Look at what you love', icon: '🔭', scene: 'observatory',
    outcomes: {
      picked_topic: { path: 'evidence', attr: 'curious', weak: true, line: 'Picked a favourite topic to explore', reflect: 'You picked something you love and explored it!' },
      idle:         { path: 'no_observation', reflect: 'You peeked through the big telescope!' },
    } },

  { id: 'CM-THK', domain: 'capabilities', module: 'pattern', focus: 'thinker', status: 'proposed',
    title: 'The Gear Machine', subtitle: 'What comes next?', icon: '⚙️', scene: 'workshop',
    outcomes: {
      solved_own: { path: 'evidence', attr: 'thinker', line: 'Found what repeats to finish the pattern', reflect: 'You found what repeats and fixed the machine!' },
      with_hint:  { path: 'not_counted', reflect: 'You and WIKI got the machine going!' },
      idle:       { path: 'no_observation', reflect: 'You visited the gear machine!' },
    } },

  { id: 'CM-COM', domain: 'capabilities', module: 'radio', focus: 'communicator', status: 'proposed',
    title: "BETTI's Radio", subtitle: 'Tell BETTI your picture', icon: '📻', scene: 'radio',
    outcomes: {
      clear:      { path: 'evidence', attr: 'communicator', line: 'Told BETTI their picture clearly', reflect: 'You told BETTI your picture, and BETTI drew it!' },
      added_more: { path: 'evidence', attr: 'communicator', line: 'Explained more when BETTI asked', reflect: 'You told BETTI more, and BETTI drew it!' },
      stopped:    { path: 'not_counted', reflect: 'You chatted with BETTI on the radio!' },
      idle:       { path: 'no_observation', reflect: "You visited BETTI's radio!" },
    } },

  { id: 'CM-INN', domain: 'capabilities', module: 'invention', focus: 'innovator', status: 'proposed',
    title: "LUMI's Invention Bench", subtitle: 'Get the parcel across', icon: '🛠️', scene: 'bench',
    outcomes: {
      own_invention: { path: 'evidence', attr: 'innovator', line: 'Built their own new invention', reflect: 'You made your very own invention!' },
      copied:        { path: 'not_counted', reflect: "You built LUMI's machine!" },
      idle:          { path: 'no_observation', reflect: "You visited LUMI's bench!" },
    } },

  { id: 'CM-REF', domain: 'capabilities', module: 'marble', focus: 'reflective', status: 'proposed',
    title: 'The Marble Run', subtitle: 'Help the marble reach the cup', icon: '🔵', scene: 'marble',
    outcomes: {
      changed:  { path: 'evidence', attr: 'reflective', line: 'Saw the marble fall and changed ramps', reflect: 'You noticed the marble fall and tried a new way!' },
      repeated: { path: 'not_counted', reflect: 'You played with the marble run!' },
      with_hint:{ path: 'not_counted', reflect: 'You and WIKI made the marble roll!' },
      idle:     { path: 'no_observation', reflect: 'You visited the marble run!' },
    } },

  { id: 'CM-IND', domain: 'conditions', module: 'camp', focus: 'independent', status: 'proposed',
    title: 'Camp Free Time', subtitle: 'What will you do?', icon: '⛺', scene: 'camp',
    outcomes: {
      started_alone: { path: 'evidence', attr: 'independent', line: 'Chose and started a camp activity alone', reflect: 'You chose what to do and started all by yourself!' },
      example_first: { path: 'support', support: 'example', reflect: 'You watched first, then had fun at camp!' },
      idle:          { path: 'no_observation', reflect: 'You visited the campsite!' },
    } },

  { id: 'CM-STO', domain: 'conditions', module: 'campfire', focus: 'independent', status: 'proposed', supportOnly: true,
    title: 'Campfire Story', subtitle: 'How do you like your story?', icon: '🔥', scene: 'campfire',
    outcomes: {
      audio:    { path: 'support', support: 'audio', reflect: 'You listened to a campfire story!' },
      pictures: { path: 'support', support: 'pictures', reflect: 'You looked at a campfire story!' },
      idle:     { path: 'no_observation', reflect: 'You sat by the campfire!' },
    } },

  { id: 'CM-COO', domain: 'interaction', module: 'banner', focus: 'cooperative', status: 'proposed',
    title: 'The Party Banner', subtitle: 'Make it with BETTI', icon: '🎏', scene: 'clubhouse',
    outcomes: {
      shared_turns: { path: 'evidence', attr: 'cooperative', line: 'Took turns and shared paint with BETTI', reflect: 'You and BETTI made the banner together!' },
      solo:         { path: 'not_counted', reflect: 'You painted flags for the party!' },
      idle:         { path: 'no_observation', reflect: 'You visited the clubhouse!' },
    } },

  { id: 'CM-CAR', domain: 'interaction', module: 'stars', focus: 'caring', status: 'official',
    title: "KUNI's Friend", subtitle: 'On the way to the party', icon: '⭐', scene: 'path',
    outcomes: {
      helped:    { path: 'evidence', attr: 'caring', weak: true, line: "Chose to help KUNI's friend", reflect: "You stopped to help KUNI's friend NOVI!" },
      continued: { path: 'not_counted', reflect: 'You walked to the party!' },
      idle:      { path: 'no_observation', reflect: 'You walked by the bridge!' },
    } },
];

export const missionsFor = domain => MISSIONS.filter(m => m.domain === domain);
export const missionById = id => MISSIONS.find(m => m.id === id);
