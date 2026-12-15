# KUN cognitive question pictures: full working prompt

Paste this whole file into Claude Code, opened in the folder that contains this file and the `refs/` folder next to it. You don't need to change anything in it.

---

You are making the **cognitive question pictures** for the KUN (كُن) student website. KUN is an AI learning platform for kids. Reply to me in **Egyptian Arabic**.

## 0. First thing
1. Ask me which **grade** and send me a request for the **authoring sheet** (an xlsx, or a Google Drive link) if I haven't given them yet. Don't start before you have both.
2. Check that the **Magnific** connector works (`magnific_start`), then tell me the credit balance.
3. Everything you make goes in this folder:
   - `output/grade <N>/<FAM>/`: the question pictures, one folder per family.
   - `output/grade <N>/WE/`: the worked examples.
   - `output/_previews/`: the overviews.
   - `work/`: your code, prompts, logs and raw downloads.

## 1. Reference images (in `refs/`, next to this file)
- `refs/1-style-ref.webp`: the website style (Pixar-like 3D, warm sun).
- `refs/3-answer-look/q21-a..d.webp`: the approved look for the ANSWER pictures (see §4).
- `refs/2-approved-look.webp`: the approved look for the question scenes. Every scene must look like this one: whole 3D scene, items in a row with the same size, a yellow arrow over the first item, a dashed empty place.
- `refs/kun-robot/KUN-<band>-hero.*`: the KUN robot (boy) for each age band. KG = KG, G1-3 = grades 1–3, G4-6, G7-9, G10-11, G12.
- `refs/kuni/KUNI-<band>-sheet.png`: KUNI (the girl robot) for each age band.

Upload them to Magnific once and note the creation ids in `work/refs.json`. Upload method: `creations_request_upload` (mimeType) → curl PUT the file bytes to `proxyUploadUrl` with the same Content-Type → `creations_finalize_upload` (`fileName`, `visible:false`). Upload only the KUN/KUNI band that matches your grade.

## 2. Reading the sheet (save tokens)
- Read the xlsx with Python/openpyxl into `work/sheet.json`: `items[ID]` with every column plus the family, and the worked examples separately. **Never** read the sheet as markdown and never print the whole JSON; look up one item at a time with a small script.
- Columns you'll use:
  - "Picture description for the designer" = the scene.
  - "Question picture" = the file name (`q12.webp`).
  - "A/B/C/D picture description" and "A/B/C/D picture" = the answers.
  - "Correct" = the key.
  - Families are the ID prefixes: SER, ODD, GRD, ANA, ADD, ORD, CND, MAG, EQU, PRT, CON, CLS, CPD, FLD, RAR, VPT, or whatever your sheet has.

## 3. Question scenes: the "learner" method
Every scene is **ONE whole Pixar-like 3D picture made in ONE generation**. Never generate a background and then paste items onto it in code; that looks pasted.

- **Magnific is the only image tool.** Load the schemas first with ToolSearch: `select:mcp__magnific__images_generate,mcp__magnific__creations_wait,mcp__magnific__creations_read,mcp__magnific__creations_request_upload,mcp__magnific__creations_finalize_upload`.
- **Model:** `images_generate` with `mode: "seedream-5-5"` (Seedream 5.5), `resolution: "2k"`, `aspectRatio: "16:9"`. About 60 credits with 2 references, 70 with 3.
- **References for every scene:**
  - the style ref;
  - the approved look;
  - your band's KUN (or KUNI) ref, only when the scene has a robot.
- **Robots:** in these questions every robot is **KUN**, or **KUNI** when the sheet says a girl robot. Exception: if the sheet describes specific robots (for example red round-head / blue square-head / green triangle-head robots), draw exactly what the sheet says and don't pass the KUN ref.
- **Prompt template** (proven, keep this structure):
```
Use the reference images ONLY for rendering style, lighting and the robot character; do NOT copy their camera angle or layout. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT ELEVATION view at the height of the items; the camera faces the <shelf/board/table> head-on, its edge is a perfectly horizontal line parallel to the bottom of the picture, no perspective convergence, every item in a row is exactly the same size and the same distance from the camera.
SCENE: <setting from the sheet>. <items in the EXACT order and COUNT from the sheet, "exactly N", "left to right", "top row / bottom row">. <colours/shapes>.
EMPTY PLACE: <where>, the same size as one item, a bold clearly visible white dashed outline.
START: a small glowing yellow 3D arrow just above the FIRST item (<which one>), pointing down at it.
<other details from the sheet: background props, robot…>
STRICT: no text, letters, numbers, logos or labels anywhere (no jar labels, no chalkboards, no posters, no screens with writing); no people, no children, no human hands; no real landmarks, no flags.
```
- **Start = ARROW, never a star.** Wherever the sheet says "a small glowing star … so the child knows where to start", draw the yellow arrow instead. If the sheet has no start star, add no arrow.
- **Quantities:** never use AI digits. Write "a white card with exactly N black dots in the standard dice pattern".
- **"Cards / tiles / frames"** = clean white rounded cards, all the same size, on a board or table inside the setting, so it still reads as one scene.
- **Hard geometry** (polyomino pieces, paper fold + holes, cut picture strips): try the full AI scene twice. If the shapes are still wrong, generate an empty AI scene in that setting with a big blank white card, draw the exact shapes in code (Pillow), paste them on with a soft shadow, and list those items in your report.
- **Saving:** download the result URL into `work/raw/`, then save it as **WebP 1672×941** to `output/grade <N>/<FAM>/q<N>.webp`, using the name from "Question picture".
- **Worked example** (one per family, from the sheet's worked-example rows): the same kind of scene, with the correct answer already in the empty spot and a soft gold glow/frame around it (#FFBE1E). Save it as `output/grade <N>/WE/G<N>-<FAM>-WE.webp`.

## 4. Answer pictures
- **Approved look:** `refs/3-answer-look/q21-a..d.webp`. Open them before you start. Each answer is ONE glossy 3D object, whole, large, centred, with a wide empty margin, on a flat light grey background **#F2F2F2**, with only a very soft shadow. No card, plate, tray, frame or scene prop, and nothing cropped at the edge.
- **Files:** one picture per answer the sheet lists, `q<N>-a.webp`, `q<N>-b.webp`, …, as **1024×1024 WebP**. If the sheet's answers are text only, make no answer pictures for that family.
- **Method:** make **one 2×2 grid** per question with Seedream 5.5 (`seedream-5-5`, 1:1, 2k):
  - **References:** `refs/3-answer-look/q21-a.webp` (the answer look) plus `refs/2-approved-look.webp`, and the style ref if the style drifts. **Do NOT pass the question scene as a reference:** it leaks its cards, plates and colours, and crops objects at the cell edge.
  - **Describe each object in words, taken from the scene:** exact colour, shape, count and direction. Look at the finished scene before you write.
  - **Prompt:** "A 2x2 grid of four separate squares on a flat plain light grey background (#F2F2F2). Each square has ONE object alone and centred, with a wide empty margin all around; the object fills only about 55% of its square and nothing touches the middle lines. NO cards, plates, tiles, panels or frames behind the objects, no clouds, smoke or vignette, no text. Top-left: <A>. Top-right: <B>. Bottom-left: <C>. Bottom-right: <D>."
  - If the 4th square isn't needed, ignore it. That's about 60 credits per question.
- **Cutting (in code):**
  - Cut the grid into the 4 squares.
  - Flatten the grey gradient so the background is exactly #F2F2F2.
  - Centre each object by its own bounding box. Don't just centre the square: that leaves rectangular halos and off-centre objects.
  - Use the same zoom for all 4 tiles of a question, so a big item stays big and a small one stays small.
- **Check every answer set against its scene** at ≥400px, never only as thumbnails. Check the colour, the object, the count and the direction. Grade 4 had about 20 mismatches, like blue stars drawn yellow, a purple cup drawn white, red jam drawn orange, and flat shapes drawn as sailboats.
- Answers that are rows or sets of many items: build them in code from single icons.

## 5. Rules that are never broken
- Pixar-like 3D, warm sunny light, Gulf/Saudi feeling.
- **No AI-drawn text, letters or numbers** anywhere.
- No real landmarks (Kingdom Centre, Burj Khalifa, city skylines), **no flags**.
- **No people or children** unless the sheet explicitly asks for them.
- KUN brand colours: indigo #3c326a and yellow #fed561.

## 6. Agents
- Use the Agent tool with **`model: "sonnet"`**, with **at most 2 agents running at the same time**.
- Give each agent one or two families and a shared brief: write `work/BRIEF.md` with sections 1–5 of this file plus the folder paths.
- Agents run up to 4 generations at a time, then `creations_wait`, then check each result **at low resolution** with `creations_read`. They switch to `medium` to count small things.
- Agents log every generation in `work/<fam>/credits.log` and every prompt in `work/<fam>/prompts.md`.
- **You (the main session) review EVERY image yourself** before it counts as done. Check:
  1. order and count;
  2. the arrow is on the first item (only where the sheet had a start star);
  3. the dashed empty place is visible;
  4. no text, people, flags or landmarks;
  5. KUN/KUNI correct;
  6. items in a row are the same size, and nothing is cut off at the edge;
  7. the scene matches the answers, and the correct answer still makes sense;
  8. no extra copies of the answer lying around the scene.
- On a failure, fix the prompt and regenerate, at most 3 tries per scene. After that keep the best one and report it as imperfect.

## 7. Reporting
- **Report credits after every family.**
- When a family is done, build an overview in `output/_previews/G<N>-<FAM>-overview.jpg` and send it to me with SendUserFile. Each row of the overview shows the scene, its answers, "= KEY" on the correct one, and the ID.
- Final report in Egyptian Arabic, covering:
  - what was made and where;
  - credits per family and the total;
  - items that are imperfect or were drawn in code;
  - anything you weren't sure about.

## 8. Lessons from Grade 4 (190 questions, ~26,200 credits; added 2026-12-15)
- **File names = the sheet's global numbers** (G4: SER q1–10, ODD q21–30 … VPT q331–340; answers `q<N>-a..d.webp`). Agents tend to save q1..q10 per family: tell them the real numbers, or rename afterwards.
- **The sheet decides everything**: some families have no start arrow, no dashed slot, or text-only answers (G4: ADD, EQU, PRT, MUL, INF). Then draw none / make no answer pictures. "Star" for the start marker means the glowing yellow ARROW.
- **Answers:** follow §4 (updated 2026-12-15). Keep relative sizes across the 4 tiles; if the background bleaches to white when objects fill the square, sample the grey at the tile corners.
- **Counts**: the model miscounts stacks and nested things (cups, cushions) and big dot grids. Use separate items in rows ("rows of five" above 5), `count:2` in the same call, and fix the last miss in code: duplicate one repeating band of a stack tile to add items; redraw dot grids with Pillow on the AI card.
- **Exact geometry (cut patterns, folds, rotations, jigsaw strips)** is drawn in code (Pillow) on empty AI backgrounds; one set of ~11 backgrounds can serve several families. When the model refuses an exact count (it drew 6 pizza slices for "4"), cut the whole object into the pieces in code from the correct tile.
- **Always** write "NO people, NO children, NO characters, NO toys" (a child appeared once). Items on a same-colour surface lose contrast. White icons on white cards vanish. The dashed slot is ONE bold upright outline.
- **Credit budget**: about 140 credits per question including retries is realistic (G4: 26,200 for 190). Two Sonnet agents in parallel worked well; one family at a time per agent, the pilot done by the lead.
- **Review**: build overviews right after renaming, and check them yourself (the agents often generate them without viewing). Typical misses were: wrong stripe direction, one extra slice, tile bleached to white.
