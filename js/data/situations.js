// Home (parent) and Classroom (teacher) situations.
// path: 'evidence' (needs attr + line ≤ 8 words) | 'support' (needs support key) | 'not_counted' | 'no_observation'
// status 'official' = wording from the Design Proposal; 'proposed' = written for this build.

const NOTICE_HOME = { id: 'none', text: "I haven't noticed yet", path: 'no_observation' };
const NOTICE_CLASS = { id: 'none', text: 'Not observed yet', path: 'no_observation' };

export const FOLLOW_UPS = {
  'FU-EXPLAINED-H': {
    status: 'proposed', prompt: 'Before they tried again, did someone show or explain how to fix it?',
    options: [
      { id: 'no', text: 'No — they worked it out themselves', effect: 'keep' },
      { id: 'yes', text: 'Yes — someone showed them', effect: 'not_counted' },
    ],
  },
  'FU-EXPLAINED-C': {
    status: 'proposed', prompt: 'Before they kept going, did an adult or friend explain the solution?',
    options: [
      { id: 'no', text: 'No — they kept working on it', effect: 'keep' },
      { id: 'yes', text: 'Yes — the solution was explained', effect: 'not_counted' },
    ],
  },
  'FU-WHO-H': {
    status: 'official', prompt: 'Who started the choice?',
    options: [
      { id: 'child', text: 'My child chose the topic', effect: 'keep' },
      { id: 'adult', text: 'An adult suggested the topic', effect: 'not_counted' },
    ],
  },
  'FU-WHO-C': {
    status: 'official', prompt: 'Who started the choice?',
    options: [
      { id: 'child', text: 'The child chose the topic', effect: 'keep' },
      { id: 'adult', text: 'An adult suggested the topic', effect: 'not_counted' },
    ],
  },
  'FU-WHO-IND': {
    status: 'official', prompt: 'Who started the choice?',
    options: [
      { id: 'child', text: 'My child chose and started', effect: 'keep' },
      { id: 'adult', text: 'I suggested what to do', effect: 'not_counted' },
    ],
  },
};

export const TOPICS = [
  { id: 'animals', label: 'Animals', icon: '🦁' }, { id: 'space', label: 'Space', icon: '🪐' },
  { id: 'vehicles', label: 'Cars & vehicles', icon: '🚗' }, { id: 'nature', label: 'Plants & nature', icon: '🌻' },
  { id: 'building', label: 'Building', icon: '🧱' }, { id: 'music', label: 'Music', icon: '🎵' },
  { id: 'art', label: 'Drawing & art', icon: '🎨' }, { id: 'stories', label: 'Stories', icon: '📚' },
];

export const SITUATIONS = [
  // ───────────── 1 · Motivation and confidence ─────────────
  { id: 'H-INI', source: 'home', domain: 'motivation', status: 'proposed', title: 'Something new',
    prompt: 'Think of the last time your child met a new game, toy or activity. What did they do?',
    tryTogether: ['Put a toy or game they have not used before next to a favourite one.', 'Say: "You can play with any of these."', 'Watch which one they start with — no need to encourage either.'],
    options: [
      { id: 'suggested', text: 'Suggested trying it on their own', path: 'evidence', attr: 'initiator', line: 'Suggested trying a new activity on their own', status: 'official' },
      { id: 'after_me', text: 'Tried it after seeing me do it first', path: 'support', support: 'example' },
      { id: 'familiar', text: 'Preferred to keep playing something familiar', path: 'not_counted' },
      NOTICE_HOME,
    ] },
  { id: 'C-INI', source: 'classroom', domain: 'motivation', status: 'proposed', title: 'A new activity',
    prompt: 'A new activity or material was introduced in class. What did the child do?',
    tryTogether: ['Introduce a new material at a centre (e.g., a new stamp set).', 'Invite: "Who would like to try it?"', 'Notice who volunteers, without choosing anyone.'],
    options: [
      { id: 'volunteered', text: 'Volunteered to try it first', path: 'evidence', attr: 'initiator', line: 'Volunteered to try the new activity first', status: 'official' },
      { id: 'modelled', text: 'Started after I modelled it', path: 'support', support: 'example' },
      { id: 'joined', text: 'Joined in once others had started', path: 'not_counted' },
      NOTICE_CLASS,
    ] },

  // ───────────── 2 · Learning habits and self-organisation ─────────────
  { id: 'H-TWR', source: 'home', domain: 'habits', status: 'official', title: 'The tower fell',
    prompt: 'The tower fell: what did your child do?',
    context: 'Think of a time something they were building or making fell down or did not work — or a similar moment.',
    tryTogether: ['Build a tall block tower together for fun.', 'If it falls by itself, simply watch what your child does next.', 'Never knock it down on purpose.'],
    options: [
      { id: 'again', text: 'Tried again on their own', path: 'evidence', attr: 'persistent', line: 'Tried again on their own after it fell', status: 'official', followUp: 'FU-EXPLAINED-H' },
      { id: 'tried_help', text: 'Tried, then asked for help', path: 'evidence', attr: 'resourceful', line: 'Tried first, then asked for help', status: 'official' },
      { id: 'help_now', text: 'Asked for help straight away', path: 'not_counted' },
      { id: 'moved_on', text: 'Moved on to something else', path: 'not_counted' },
      NOTICE_HOME,
    ] },
  { id: 'C-MST', source: 'classroom', domain: 'habits', status: 'official', title: 'A mistake in their work',
    prompt: 'A mistake in their work: what did the child do?',
    context: 'A drawing, puzzle, worksheet or building that did not go as planned.',
    tryTogether: ['Offer a puzzle or building task at a comfortable challenge level.', 'Observe quietly when a piece does not fit.', 'Do not create or point out a mistake.'],
    options: [
      { id: 'kept', text: 'Kept working until it was right', path: 'evidence', attr: 'persistent', line: 'Kept working on a challenging task', followUp: 'FU-EXPLAINED-C' },
      { id: 'tried_help', text: 'Tried first, then asked me for help', path: 'evidence', attr: 'resourceful', line: 'Tried first, then asked the teacher' },
      { id: 'changed', text: 'Noticed it and tried a different way', path: 'evidence', attr: 'reflective', line: 'Noticed a mistake and tried another way' },
      { id: 'help_now', text: 'Asked for help straight away', path: 'not_counted' },
      NOTICE_CLASS,
    ] },
  { id: 'H-ORG', source: 'home', domain: 'habits', status: 'proposed', title: 'Getting ready',
    prompt: 'When your child does something with a few steps (getting dressed, brushing teeth, packing a bag), what do they usually do?',
    tryTogether: ['Make a simple snack with three steps (e.g., bread, spread, fruit on top).', 'Show the three steps as pictures.', 'Let your child do it and watch the order.'],
    options: [
      { id: 'in_order', text: 'Follows the steps in order', path: 'evidence', attr: 'organised', line: 'Followed the steps in order at home' },
      { id: 'one_step', text: 'Follows them when I say one step at a time', path: 'support', support: 'steps' },
      { id: 'own_order', text: 'Does the steps in their own order', path: 'not_counted' },
      NOTICE_HOME,
    ] },
  { id: 'C-ORG', source: 'classroom', domain: 'habits', status: 'proposed', title: 'A task with steps',
    prompt: 'During a routine or task with several steps (tidy-up, an art activity), what did the child do?',
    tryTogether: ['Set up a three-step art task (glue, stick, decorate).', 'Show the steps once on a picture card.', 'Observe the order the child follows.'],
    options: [
      { id: 'in_order', text: 'Followed the steps in order', path: 'evidence', attr: 'organised', line: 'Followed a multi-step task in order' },
      { id: 'prepared', text: 'Prepared their materials before starting', path: 'evidence', attr: 'organised', line: 'Prepared their materials before starting' },
      { id: 'checklist', text: 'Followed well with a picture checklist', path: 'support', support: 'visual' },
      { id: 'own_order', text: 'Did the steps in their own order', path: 'not_counted' },
      NOTICE_CLASS,
    ] },

  // ───────────── 4 · Interests and aspirations ─────────────
  { id: 'H-CUR', source: 'home', domain: 'interests', status: 'proposed', title: 'A topic they love', askTopic: true,
    prompt: 'Is there a topic your child gets absorbed in (animals, space, cars…)? What happened the last time?',
    tryTogether: ['Leave out a few books or toys on different topics.', 'Do not suggest one.', 'Notice which one they return to and how long they stay.'],
    options: [
      { id: 'absorbed', text: 'Asked questions or explored it for a long time', path: 'evidence', attr: 'curious', line: 'Explored a favourite topic for a long time', followUp: 'FU-WHO-H' },
      { id: 'some', text: 'Shows some interest when it comes up', path: 'not_counted' },
      NOTICE_HOME,
    ] },
  { id: 'C-CUR', source: 'classroom', domain: 'interests', status: 'proposed', title: 'Absorbed in a topic', askTopic: true,
    prompt: 'During free choice or a lesson, did the child become absorbed in a topic they love?',
    tryTogether: ['During free choice, offer materials on several topics.', 'Avoid suggesting one.', 'Note what the child chooses and how long they stay with it.'],
    options: [
      { id: 'absorbed', text: 'Stayed with it, asked questions, wanted more', path: 'evidence', attr: 'curious', line: 'Absorbed in a chosen topic at school', followUp: 'FU-WHO-C' },
      { id: 'brief', text: 'Showed brief interest', path: 'not_counted' },
      NOTICE_CLASS,
    ] },

  // ───────────── 5 · Transferable capabilities ─────────────
  { id: 'H-THK', source: 'home', domain: 'capabilities', status: 'proposed', title: 'A small problem',
    prompt: 'Your child met a small problem (a toy that does not fit, sharing snacks fairly, a puzzle). What did they do?',
    tryTogether: ['Make a simple pattern with spoons and forks: spoon, fork, spoon, fork…', 'Ask: "What comes next?"', 'Enjoy their answer — there is no rush.'],
    options: [
      { id: 'used_learned', text: 'Used something they had learned to solve it', path: 'evidence', attr: 'thinker', line: 'Used what they learned to solve a problem' },
      { id: 'logic', text: 'Worked it out step by step', path: 'evidence', attr: 'thinker', line: 'Worked out a problem step by step' },
      { id: 'after_show', text: 'Solved it after I showed them', path: 'support', support: 'example' },
      NOTICE_HOME,
    ] },
  { id: 'C-THK', source: 'classroom', domain: 'capabilities', status: 'proposed', title: 'Pattern or sorting',
    prompt: 'In a sorting, pattern or counting activity, what did the child do?',
    tryTogether: ['Offer a pattern strip with the last item missing.', 'Ask: "What comes next? How do you know?"'],
    options: [
      { id: 'rule', text: 'Spotted the rule and used it', path: 'evidence', attr: 'thinker', line: 'Spotted the rule and used it' },
      { id: 'transfer', text: 'Used something learned earlier in a new task', path: 'evidence', attr: 'thinker', line: 'Used earlier learning in a new task' },
      { id: 'modelled', text: 'Completed it after I modelled it', path: 'support', support: 'example' },
      NOTICE_CLASS,
    ] },
  { id: 'H-COM', source: 'home', domain: 'capabilities', status: 'proposed', title: 'Telling you something',
    prompt: 'Your child wanted to tell you about something (their day, a drawing, a game). What happened?',
    tryTogether: ['Ask your child to tell you how to play their favourite game.', 'Listen without guessing for them.'],
    options: [
      { id: 'clear', text: 'Explained their idea so I understood', path: 'evidence', attr: 'communicator', line: 'Explained their idea clearly at home' },
      { id: 'pictures', text: 'Used gestures or a drawing to show me clearly', path: 'evidence', attr: 'communicator', line: 'Showed their idea with gestures or drawing' },
      { id: 'questions', text: 'Shared a little when I asked questions', path: 'not_counted' },
      NOTICE_HOME,
    ] },
  { id: 'C-COM', source: 'classroom', domain: 'capabilities', status: 'proposed', title: 'Sharing an idea',
    prompt: 'During circle time or show-and-tell, what did the child do?',
    tryTogether: ['Invite the child to tell a partner about their drawing.', 'Listen for whether the partner understands the idea.'],
    options: [
      { id: 'group', text: 'Explained their idea so others understood', path: 'evidence', attr: 'communicator', line: 'Explained an idea clearly to the group' },
      { id: 'partner', text: 'Explained their idea to one partner', path: 'evidence', attr: 'communicator', line: 'Explained their idea to a partner' },
      { id: 'familiar', text: 'Spoke more with a familiar adult nearby', path: 'support', support: 'familiar' },
      { id: 'listen', text: 'Preferred to listen this time', path: 'not_counted' },
      NOTICE_CLASS,
    ] },
  { id: 'H-INN', source: 'home', domain: 'capabilities', status: 'proposed', title: 'Making things',
    prompt: 'When your child plays or makes things (drawing, building, pretend play), what have you noticed?',
    tryTogether: ['Put out boxes, tape and paper with no example.', 'Say: "Make anything you like."'],
    options: [
      { id: 'new', text: 'Made something new of their own', path: 'evidence', attr: 'innovator', line: 'Made something new of their own' },
      { id: 'new_use', text: 'Found a new use for an everyday object', path: 'evidence', attr: 'innovator', line: 'Found a new use for an object' },
      { id: 'copy', text: 'Likes to copy an example or follow instructions', path: 'not_counted' },
      NOTICE_HOME,
    ] },
  { id: 'C-INN', source: 'classroom', domain: 'capabilities', status: 'proposed', title: 'An open task',
    prompt: 'In an open-ended task (art, building, role play), what did the child do?',
    tryTogether: ['Give a challenge with many answers: "Build something that can carry a toy."', 'Do not show a model first.'],
    options: [
      { id: 'own', text: 'Created their own new idea', path: 'evidence', attr: 'innovator', line: 'Created their own idea in an open task' },
      { id: 'examples', text: 'Got started after seeing a few examples', path: 'support', support: 'example' },
      { id: 'recreate', text: 'Recreated the example shown', path: 'not_counted' },
      NOTICE_CLASS,
    ] },
  { id: 'H-REF', source: 'home', domain: 'capabilities', status: 'proposed', title: 'Not working',
    prompt: 'Your child noticed something was not working (a drawing, a game, a puzzle piece). What did they do?',
    tryTogether: ['Make paper planes together.', 'After a flight, ask: "What could we change?"', 'Let them decide.'],
    options: [
      { id: 'changed', text: 'Changed the way they were doing it', path: 'evidence', attr: 'reflective', line: 'Noticed it was not working and changed approach' },
      { id: 'same', text: 'Tried the same way again', path: 'not_counted' },
      { id: 'asked', text: 'Asked me what to do', path: 'not_counted' },
      NOTICE_HOME,
    ] },

  // ───────────── 6 · Learning conditions and access ─────────────
  { id: 'H-IND', source: 'home', domain: 'conditions', status: 'proposed', title: 'Free time',
    prompt: 'During free time at home, how does your child usually choose what to do?',
    tryTogether: ['Put three activities within reach (crayons, blocks, a book).', 'Say: "It\'s free time."', 'Watch how they choose and start.'],
    options: [
      { id: 'alone', text: 'Chooses an activity and starts on their own', path: 'evidence', attr: 'independent', line: 'Chose and started an activity alone', followUp: 'FU-WHO-IND' },
      { id: 'choices', text: 'Chooses when I offer two or three ideas', path: 'support', support: 'choices' },
      { id: 'together', text: 'Likes to wait and play together with me', path: 'not_counted' },
      NOTICE_HOME,
    ] },
  { id: 'C-IND', source: 'classroom', domain: 'conditions', status: 'proposed', title: 'Centre time',
    prompt: 'At free-choice or centre time, what did the child do?',
    tryTogether: ['Open centre time with a picture choice board.', 'Observe how the child chooses and begins.'],
    options: [
      { id: 'alone', text: 'Chose a centre and got started on their own', path: 'evidence', attr: 'independent', line: 'Chose a centre and started alone' },
      { id: 'read_aloud', text: 'Started after hearing the choices read aloud', path: 'support', support: 'audio' },
      { id: 'friend', text: "Joined a friend's choice", path: 'not_counted' },
      NOTICE_CLASS,
    ] },

  // ───────────── 7 · Interaction with others ─────────────
  { id: 'H-COO', source: 'home', domain: 'interaction', status: 'proposed', title: 'Playing together',
    prompt: 'Your child was playing with a sibling, cousin or friend. What did they do?',
    tryTogether: ['Play a simple turn-taking game together (e.g., building a tower one block each).'],
    options: [
      { id: 'shared', text: 'Shared toys and played together', path: 'evidence', attr: 'cooperative', line: 'Shared toys and played together' },
      { id: 'turns', text: 'Took turns in a game', path: 'evidence', attr: 'cooperative', line: 'Took turns in a game at home' },
      { id: 'alongside', text: 'Preferred to play alongside them', path: 'not_counted' },
      NOTICE_HOME,
    ] },
  { id: 'C-COO', source: 'classroom', domain: 'interaction', status: 'proposed', title: 'Group work',
    prompt: 'During group work or play, what did the child do?',
    tryTogether: ['Give a pair one set of materials for a shared picture.', 'Observe sharing and turn-taking.'],
    options: [
      { id: 'together', text: 'Worked with others on a shared task', path: 'evidence', attr: 'cooperative', line: 'Worked with others on a shared task' },
      { id: 'turns', text: 'Shared materials and took turns', path: 'evidence', attr: 'cooperative', line: 'Shared materials and took turns' },
      { id: 'small', text: 'Joined in well in a group of two or three', path: 'support', support: 'small' },
      { id: 'alone', text: 'Preferred to work alone this time', path: 'not_counted' },
      NOTICE_CLASS,
    ] },
  { id: 'H-CAR', source: 'home', domain: 'interaction', status: 'proposed', title: 'Someone needed help',
    prompt: 'Someone at home needed help (a sibling was upset, someone dropped things). What did your child do?',
    tryTogether: ['While tidying, "need a hand" with something light, like carrying cushions.', 'Notice if your child offers to help.'],
    options: [
      { id: 'unasked', text: 'Helped without being asked', path: 'evidence', attr: 'caring', line: 'Helped someone in need without being asked' },
      { id: 'asked', text: 'Helped when I asked them to', path: 'evidence', attr: 'caring', line: 'Helped someone when asked' },
      { id: 'told', text: 'Noticed and came to tell an adult', path: 'evidence', attr: 'caring', line: 'Told an adult someone needed help' },
      NOTICE_HOME,
    ] },
  { id: 'C-CAR', source: 'classroom', domain: 'interaction', status: 'proposed', title: 'A friend in need',
    prompt: 'A classmate needed help (dropped materials, was upset, could not reach something). What did the child do?',
    tryTogether: ['No set-up needed — note a natural moment during the day.'],
    options: [
      { id: 'helped', text: 'Went to help them', path: 'evidence', attr: 'caring', line: 'Helped a classmate who needed it' },
      { id: 'comforted', text: 'Comforted them with words or a gesture', path: 'evidence', attr: 'caring', line: 'Comforted a classmate who was upset' },
      { id: 'busy', text: 'Was busy with their own task', path: 'not_counted' },
      NOTICE_CLASS,
    ] },
];

export const situationsFor = (source, domain) =>
  SITUATIONS.filter(s => s.source === source && (!domain || s.domain === domain));
