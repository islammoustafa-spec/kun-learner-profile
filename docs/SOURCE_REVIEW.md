# KUN KG1 Learner Profile — Source Review, Conflicts & Implementation Decisions

This file separates **official information** (taken from the supplied files) from
**implementation decisions** made to build a working experience.

## 1. Files reviewed

| File | What it contains |
|---|---|
| `KUN_Learner_Profile — Design Proposal` (26 Nov 2026, 13 pp.) | Principles, 7 domains, 14 attributes (12 active · Balanced on hold · Proficient proposed), definitions & interpretation limits, 3 sources, 4 option paths, 4 question kinds, card layers, child shelf, Initiator worked example, platform rules, Section 7 proposals |
| `KUN_Learner_Profile_Domains_Attributes_AR_EN` (2 pp.) | Domains & attributes at a glance (AR + EN), interpretation boundaries, general limits |
| `KUN Characters & Active Attributes Mapping` (1 p.) | Official character art (6) and Attribute ↔ Character mapping |
| Seven-World Map image | Approved main navigation map (used unmodified: `assets/world-map.webp`) |
| Output Cards image | Visual reference for Child / Parent / Teacher card views (`docs/reference-output-cards.webp`) |

The proposal refers to a *Tech Lead Sheet v0.1* (Situations, Option Map, Card Text). **The project
confirmed that no such sheet exists**: the situations were to be designed from the context of the
supplied files (see §4). No narrator audio, brand fonts or logo files were supplied.

## 2. Official framework (implemented exactly)

### Domains → Attributes → Characters

| # | Domain | Attribute (official definition) | Interpretation boundary | Character |
|---|---|---|---|---|
| 1 | Motivation and confidence | Initiator — tries new things | Does not mean starting without help | LEXI |
| 2 | Learning habits and self-organisation | Persistent — keeps going despite difficulty | Not counted if someone explained the solution | NOVI |
| 2 | | Resourceful — tries first, then asks for help | Asking for help straight away is not counted | KUNI |
| 2 | | Organised — follows steps in order | No specific boundary; general limits apply | WIKI |
| 3 | Feelings about learning | Balanced — **on hold** pending safeguarding | — | (KUNI, proposal only) |
| 4 | Interests and aspirations | Curious explorer — absorbed in topics they love | A topic suggested by an adult is not counted | LEXI |
| 5 | Transferable capabilities | Thinker — uses logic and what they learned | Not a description of the child's intelligence | WIKI |
| 5 | | Communicator — explains their ideas clearly | Explaining ideas to others, not working with them | BETTI |
| 5 | | Innovator — finds their own ways | Creating something new, not trying something that exists | LUMI |
| 5 | | Reflective — notices a mistake and changes approach | Changing approach, not simply repeating an attempt | WIKI |
| 6 | Learning conditions and access | Independent — starts and chooses on their own | Its absence does not imply dependence on others | LEXI |
| 7 | Interaction with others | Cooperative — shares work and play with others | Working with others, not merely explaining ideas | BETTI |
| 7 | | Caring — helps those in need | Observed behaviour, not a check of the child's feelings | KUNI |
| ext | Academic assessment result | Proficient · [domain] — **proposed extension**, not core | | (WIKI) |

### Evidence rules (implemented in `js/engine.js`)
- Every option goes down one of **four paths**: evidence for one attribute · support information
  ("What helps them learn") · valid observation not counted · no observation (asked again later).
- **One option = one attribute.** Two attributes never rest on one observation.
- **One piece of evidence is enough**; each further confirming source adds its icon.
- **Two choices are not enough alone** (child picks a topic from a menu; child chooses to help
  KUNI's friend) → they *wait for confirmation* from another source.
- **Only a positive action counts.** "Did not ask for help" ≠ Independent.
- **Follow-ups appear only when needed** (e.g. "Who started the choice?").
- Positive only; missing attribute ≠ weakness; never show an attribute "disappearing";
  child badges stay on the shelf for good; the support line is not an attribute;
  Feelings excludes social interaction.
- Situations queue: unanswered first, prioritising those that can give a **second source** to an
  attribute; "Continue later" on each situation; progress message
  ("3 situations left. Your answers help us get to know your child better.");
  KUNI suggests a break after every two child situations.
- Card layers: Home = layer 1, layer 2 on tap; Teacher = both layers open + classroom
  suggestion; Child = badges in KUNI's voice, no evidence, no suggestions. Layer 1 shows up
  to 4 attributes newest first + "+N more"; ✨ on first appearance; "What helps them learn" line;
  one 💡 suggestion line. Layer 2 evidence lines ≤ 8 words with source icon.
- Home/teacher situations ask about a situation that happened or a similar one; if none, offer a
  short ordinary **try-together activity** under "More details". Never a difficult or
  embarrassing moment.

### Official worked examples used verbatim
- Child: *KUNI's bridge fell — did the child rebuild it on their own?*
- Home: *The tower fell — what did your child do?* → "tried again on their own" = Persistent;
  "tried, then asked for help" = Resourceful.
- Classroom: *A mistake in their work — what did the child do?*
- Initiator card: Home "suggested trying a new activity on their own"; Classroom
  "volunteered to try the new activity first"; Home suggestion "Offer them an activity they
  haven't tried, and let them start"; Classroom suggestion "Give them the chance to try the new
  activity first"; Badge "🧭 You love trying new things!".
- Support example: "An example before starting helps"; "Prefers an audio story".

## 3. Conflicts found and how they were resolved

| # | Conflict | Resolution |
|---|---|---|
| C1 | Implementation brief: build all 7 domains as worlds. Proposal + map: Feelings domain / Balanced is **on hold** pending a safeguarding decision. | World 3 is present on the map, visibly marked "Balanced – On Hold" (as in the approved map). It has **no situations for any source** and produces no evidence or report. A gentle "still getting ready" scene is shown to children; adults see the reason. Opening it later = adding data in `missions.js` / `situations.js`. |
| C2 | Brief: a card after **every** completed mission. Proposal: "KUNI announces [badges] at the end of the session, never tied to any result" and weak choices must wait for confirmation. | Every mission ends with a **Discovery Card** (brief wins on the card). The card's wording follows the evidence rules: *Discovered* (counted evidence → badge to shelf), *Again* (already on shelf), *Clue* (weak choice, waits for confirmation — no badge yet), *Explored* (support / not counted / no observation → the card introduces the mission's character and what *that character* loves doing, without claiming it about the child). Shelf badges are additionally announced by KUNI when the child returns to the map (end of session). |
| C3 | Proposal: child, parent and teacher see **Saudi Arabic**. Brief: American-English female narrator. | Built in English with the requested narrator voice; all wording lives in data files so an Arabic layer can be added after Approval 1. |
| C4 | Output-cards reference image uses a generic boy character and a different badge ("You like to start new things!") and definition for Resourceful ("tries different ways and uses what's available"). | Official characters and the proposal's definitions are used. The proposal's badge for Initiator ("You love trying new things!") is used. The reference image was used for layout and for tone of support suggestions only. |
| C5 | Proposal mentions "21 core situations and five follow-ups" in a Tech Lead sheet that does not exist. | Situations were designed from the source context (§4): 12 child missions, 11 home, 11 classroom, 5 follow-ups. |

## 4. Situations designed from the source context (approved approach)

No official situations sheet exists, so — as instructed by the project — the situations were
designed from the supplied files, following every rule in §2 and using the official examples
verbatim (KUNI's bridge, the tower fell, a mistake in their work, the Initiator card, "Who started
the choice?", the topic menu and helping KUNI's friend as the two weak choices).

- 12 child missions (11 attribute missions + 1 support-only "Campfire Story"), 11 home
  situations, 11 classroom situations, 5 follow-ups. Every active attribute has at least one
  home and one classroom situation, as the proposal requires.
- Badges, home/classroom suggestions and activities for the 11 attributes other than Initiator.
- Short evidence lines (≤ 8 words) for every counted option.

The `status` field in the data still records which lines are verbatim from the proposal
(`'official'`) and which were designed (`'proposed'`), for traceability; the app no longer shows a
badge for it. All wording lives in `js/data/situations.js`, `js/data/missions.js` and
`js/data/framework.js`.

## 5. Other implementation decisions
- **Narrator**: one consistent American-English voice, warm kindergarten-teacher style. Every
  sentence the narrator can say is listed in `audio/vo/script.json` (built from the code and data
  by `tools/build-voice-script.mjs`) and generated as a clip by `tools/generate_voice.py`
  (neural voice *en-US-AvaNeural*, slightly slower than normal). The child's name appears in
  captions but is not spoken by clips, so one recording fits every child. Until the clips exist,
  or for any unexpected line, the device's US-English female voice reads the whole line.
  Captions are always shown. Final audio still requires Approval 2 (KUNI's audio).
- **Storage**: progress is saved on the device (localStorage) per child profile. Privacy,
  retention and sharing require Approval 3 before real data is collected.
- **Grown-up gate**: Parent and Teacher areas sit behind a simple adult check.
- **Proposal Section 7** (assessment links, Proficient) is out of the core design and not built.
