# KUN Learner Profile · KG1

An interactive, evidence-based Learner Profile for KG1, built from the supplied KUN Design
Proposal, Domains & Attributes sheet, Character Mapping and the approved Seven-World Map.

**DRAFT for review.** Read `docs/SOURCE_REVIEW.md` first: it lists what is taken verbatim from the
sources, how the situations were designed from that context (no separate situations sheet exists),
and how source conflicts were resolved.

## Run it

No build step. Serve the folder over HTTP (ES modules don't load from `file://`):

```bash
cd kun-learner-profile
python3 -m http.server 8765
```

Then open http://localhost:8765. A tablet in landscape works best for children.

## What's inside

| Area | What it does |
|---|---|
| **Welcome** | Child profiles on this device; choose Child, Parent or Teacher (adults pass a grown-up check). |
| **World Map** | The approved seven-world map is the main navigation, with no characters on it. Progress stars per world, a glow on the suggested next world, *Continue* for an unfinished adventure. World 3 (Feelings / Balanced) is shown **on hold**, as in the source. |
| **6 active worlds · 12 child missions** | Each world has its own scene and story, and each mission has its own interaction (uncover and play, build and rebuild, sequence, choose and explore, patterns, describe to a friend, invent, adjust ramps, free choice, story mode, take turns, help a friend). |
| **Discovery Card after every mission** | Shows the official character for the attribute (`js/data/framework.js`). Its mode follows the evidence rules: *New discovery*, *Again*, *Clue* (weak choice waiting for confirmation) or *Adventure card* (meets the character without claiming the attribute). |
| **Badge shelf** | Badges in KUNI's voice. They stay for good, and KUNI announces new ones when the child is back on the map. A break is suggested after every two adventures. |
| **Parent (Home) & Teacher (Classroom)** | Each has their own situations (real, similar, or a short try-together activity under "More details"), follow-ups only when needed, a topic picker, and "Continue later". A progress message reads "N situations left…". Situations that could give an attribute a second source come first. |
| **Learner Profile card** | Layer 1 shows up to 4 attributes, newest first, with "+N more", source icons, ✨ on first view, "What helps them learn" and one 💡 suggestion. Layer 2 (tap; always open for teachers) shows evidence lines of 8 words or fewer and the attribute's suggestion. |
| **Full Domain Reports** | Child: stamps, badges and friends met, narrated. Parent and Teacher: an analytic summary, who took part, each attribute with its source-linked evidence table and confirmation, first clues, not-yet-observed (stated neutrally), each source's observations, what helps, home ideas or classroom opportunities, and next steps. Printable. |

## Evidence engine (`js/engine.js`)

- Every option follows one of four paths: evidence, support, not counted, or no observation.
- Each option counts toward one attribute only.
- One piece of evidence is enough. Each source that confirms it adds its icon.
- The two weak child choices (picking a topic from a menu, helping KUNI's friend) wait for a second source.
- Follow-ups can turn an answer into *not counted*, following the attribute boundaries ("someone explained the solution", "an adult suggested the topic").
- Attributes never disappear, and missing evidence never produces a negative sentence.

## Editing content

All wording is data, so no code changes are needed to update it:

- `js/data/framework.js` holds domains, attributes (definitions, boundaries, badges, suggestions, activities), characters and support lines.
- `js/data/situations.js` holds home and classroom situations, options, follow-ups and try-together steps.
- `js/data/missions.js` holds child missions and how each outcome maps to the four paths.
- `audio/vo/` holds the narrator clips. After changing any child-facing wording, run
  `node tools/build-voice-script.mjs` then `python3 tools/generate_voice.py` (see `audio/vo/README.md`).

## Not yet approved (from the proposal, §6)

There are four open approvals before use with real children: (1) wording and comprehension testing, (2) images, KUNI's audio and badges, (3) privacy and data, (4) technical and QA. Progress is stored only in the browser on this device.
