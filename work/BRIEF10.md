# KUN Grade 10 cognitive question pictures – shared brief

Repo root: /home/user/kun-learner-profile. Output: `output/grade 10/<FAM>/` (scenes `q<N>.webp` 1672x941, answers `q<N>-a.webp` 1024x1024) and the worked example `output/grade 10/WE/G10-<FAM>-WE.webp` (separate WE folder). The family folder for CON is named `CON_` (CON is a reserved name on Windows): `output/grade 10/CON_/`, logs in `work/g10/con_/`. Logs: `work/g10/<fam>/credits.log` (one line per generation: id, purpose, credits) and `work/<fam>/prompts.md`. Raw downloads: `work/raw/`.
Helper: `GRADE=10 python3 -I work/tools.py item G10-SER-003` (scene/answers/key of one item), `... we SER` (worked example text), `... scene raw.png out.webp`, `... cut grid.png "output/grade 10/SER" q3 abc` (cut a 2x2 grid into tiles, TL=a, TR=b, BL=c, BR=d; add `nodens` as 5th arg for thin/odd-shaped objects), `... overview SER`. NEVER print the whole sheet.json; look up one item at a time. Items are in work/sheet10.json (families -> ids).

## Rules that are never broken
- Pixar-like 3D, warm sunny light, Gulf/Saudi feeling. KUN brand colours indigo #3c326a, yellow #fed561.
- **No AI-drawn text, letters, digits** anywhere (no labels, signs, chalkboards, plaques, screens with writing). Quantities as objects/dots ("exactly N dots in the dice pattern").
- No real landmarks, no flags. **No people/children** unless the sheet asks. Robots: ONLY the props the sheet describes (robot cars, robot arm...): draw exactly what the sheet says; do NOT use the KUN/KUNI robot.
- Start marker: where the sheet says "small glowing star ... so the child knows where to start", draw a small glowing **yellow 3D ARROW pointing down** over the first item instead (never a star). No arrow if the sheet has no start star.
- Magnific is the only image tool. Load schemas first: ToolSearch `select:mcp__Magnific_MCP__images_generate,mcp__Magnific_MCP__creations_wait,mcp__Magnific_MCP__creations_read`.

## Scene method (one whole 3D picture in ONE generation, never paste items onto a background)
`images_generate` mode `seedream-5-5`, resolution `2k`, aspectRatio `16:9`, references: style ref `nVO36eTYQD` + approved look `6ALJwY4iJO` (both type `image`). ~60 credits. Prompt template (proven):
```
Use the reference images ONLY for rendering style, lighting and the look of items in a neat row; do NOT copy their camera angle, characters or layout. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT ELEVATION view at item height, facing a long low smooth wooden <bench/shelf/board> head-on; top edge perfectly horizontal, no perspective convergence.
SCENE: <setting from sheet, softly blurred behind>. On the clean flat <bench> (nothing else on it) exactly N <items> in ONE horizontal row, left to right: <exact order, sizes/colours>... then one empty place. Items of the same size class exactly the same size, same baseline, equal gaps.
EMPTY PLACE: <where>, same size as <one item>, bold clearly visible white dashed outline on the bench in front of a plain wall.
START: small glowing yellow 3D arrow just above the FIRST item, pointing down.
Row centred with margins, nothing cut off.
STRICT: no other copies of the items anywhere, no text/letters/numbers/labels, no people/children/hands, no landmarks/flags.
```
LESSONS already learned: put items on a clean bench/shelf/board (a bare floor or path gives clutter and extra copies); the empty place must sit on the same surface, not in front of a glass case/prop; forbid extra items in the foreground; say "big = about twice the size of small" for size differences. Sheet items that are not rows (frames, boards, 2x2 badges, race tracks...) still follow: ONE whole scene, clean, flat front view, items exactly as the sheet says.
Save: download the result URL with curl into work/raw/, then `tools.py scene`. Hosts allowed: ak-data.magnific.com, pikaso.cdnpk.net. Run up to 4 generations at a time, `creations_wait`, check at LOW res with `creations_read` (medium to count small things). Max 3 tries per scene; keep the best and report it as imperfect. Hard geometry (polyominoes, paper folds with holes, cut strips): try the AI scene twice, then fallback to an empty AI scene with a blank white card + exact shapes drawn in code (Pillow) with soft shadow; list those items in your report.

## Worked example
One per family from `tools.py we <FAM>`: same kind of scene with the correct answer already in place, soft gold glow/frame #FFBE1E around it. Save `output/grade 10/<FAM>/G10-<FAM>-WE.webp` 1672x941.

## Answer pictures
Per question: ONE 2x2 grid with Seedream 5.5 (1:1, 2k, ~50 credits), passing the finished scene creation id as the reference. Prompt: "A 2x2 grid of four equal square panels, flat plain light grey background (#F2F2F2) in each, no clouds/smoke/vignette, each panel ONE single object alone and centred, drawn exactly like <the items in the reference picture>, front view. Top-left: A ... Top-right: B ... Bottom-left: C ... Bottom-right: D (Grade 10 items have FOUR answers A-D; if a sheet item has only some picture answers, leave the rest plain). No text, letters, numbers, people." Use the sheet's A/B/C(/D) picture descriptions in order. Sizes that differ between answers must visibly differ. Then `tools.py cut` (check the result at low res; tiles must be centred, clean grey #F2F2F2, relative sizes kept). Answer pictures with a sentence: the sentence is text for the platform; the picture itself has no text.
Check each answer set: the correct key makes sense against the scene and no answer is a duplicate of another.

## Done means
All scenes, all answers and the WE exist, you looked at each, and you report: files made, credits per generation (sum), imperfect items, items drawn in code, doubts. Do not commit; the lead commits.

## Added lessons (read!)
- Each family's LAST id is `G10-<FAM>-APP1` (a real reserve item, scene file q10/q11... as in its "Question picture" column). It must be made too; ids come from `work/sheet10.json` families[FAM].
- The reference images may leak a robot/character into your scene. Add to every scene prompt: "NEVER copy any robot or character from the references; no robots, no characters" (unless the sheet's own scene describes robot props).
- Style the answer objects as in the scene; make sure white/silver objects survive the cut (use a mid-grey or coloured variant if the cut fails); keep sizes distinct.


## GRADE 10 specifics (older notes say grade 3/6/9: read as grade 10) (read first!)
- Sheet: work/sheet10.json (same schema as sheet.json; families -> ids; 10 items per family, the last id is G10-<FAM>-APP1). ALWAYS prefix tools with `GRADE=10`: `GRADE=10 python3 -I work/tools.py item G10-SER-003`, `... we SER`, `... overview SER`, `... cut grid.png "output/grade 10/SER" q3 abcd`. Output: `output/grade 10/<FAM>/` with the q-file names from the sheet's 'Question picture' column (they restart at q1 for SER, q21 ODD... that is fine; they are in the grade 10 folder). Worked example: `output/grade 10/<FAM>/G10-<FAM>-WE.webp`. Logs: work/g10/<fam>/credits.log and prompts.md (NOT the grade 2 work/<fam> folders; grade 2 code in work/<fam>/ may be read and copied for reuse, never overwritten).
- Every item has FOUR answers A-D, so each answer grid is a full 2x2 (TL=a, TR=b, BL=c, BR=d). Families with TEXT answers (ADD, EQU, PRT, MUL, INF: 'no picture') need ONLY scenes + WE, no answer tiles.
- Grade 2 solved most hard cases: reuse its approach. Tools/code to copy from: work/cnd/cut2.py,cut4.py,flat.py, work/ord/cut2.py, work/grd/cut2.py, work/mag/post.py, work/cls/cutc.py, work/vpt/cut2.py + work/fixB/cut3.py (equalised tiles, removes shadow streaks), work/fixA/ordcut.py, work/ana/boards.py (grid boards in code), work/cpd/build.py (polyomino pieces in code, bevelled/shadowed), work/fld/draw.py (folded paper in code), work/rar/make.py (cut strips on a table).
- Decisions from the user on Grade 2 that apply here: (1) NO robot arm anywhere (CON items describe one: do NOT draw it; just show the objects moved/rearranged; where a pour is needed draw a clear glass pitcher). Other sheet robot props (e.g. toy robot cars in ORD) are fine but faceless. (2) Follow the sheet text EXACTLY; if the sheet contradicts itself, follow the text and list the contradiction in your report; never change the question's substance. (3) Items drawn in code must still look 3D (bevel, shadow) and sit on an AI empty scene. (4) No grey/off-colour tint on tiles; objects centred; consistent object sizes inside a tile set; no leftover shadow streaks.
- Verify counts at medium resolution for every scene (ask yourself: does the picture show exactly what the sheet counts?). Check that the key answer is correct against the scene and the other three are distinct and wrong for the reason in the sheet's 'reason' column.
- Credits: log every generation. Final report: files, credits, imperfect items, items drawn in code, doubts / sheet contradictions.

## NEW RULES (user's updated prompt, 2026-12-15; saved in work/PROMPT_v2.md; these OVERRIDE anything above that disagrees)
- Worked example goes to `output/grade 10/WE/G10-<FAM>-WE.webp` (a separate WE folder, NOT the family folder).
- ANSWER pictures: ONE glossy 3D object per answer, whole, large, centred BY ITS OWN BOUNDING BOX, wide empty margin (object ~55% of the square), flat #F2F2F2 background, very soft shadow. NO card, plate, tray, frame, tile or scene prop behind/around it, nothing cropped. Same zoom for all tiles of a question so big stays big and small stays small. Answers that are rows/sets of many items: build in code from single icons. Text-only answer families: no answer pictures.
- Grid method for answers: 2x2 Seedream 5.5 (1:1, 2k) with references = refs/3-answer-look/q21-a.webp (already uploaded to Magnific, id in work/refs3.json) + the approved look; DO NOT pass the question scene as a reference (it leaks cards/plates/colours). Describe each object in words from the scene (exact colour, shape, count, direction). Prompt: "A 2x2 grid of four separate squares on a flat plain light grey background (#F2F2F2). Each square has ONE object alone and centred, with a wide empty margin all around; the object fills only about 55% of its square and nothing touches the middle lines. NO cards, plates, tiles, panels or frames behind the objects, no clouds, smoke or vignette, no text. Top-left: <A>. Top-right: <B>. Bottom-left: <C>. Bottom-right: <D>."
- ALWAYS write "NO people, NO children, NO characters, NO toys" in scene prompts. Counts: the model miscounts stacks/nested things/big dot grids: use separate items in rows, and fix the last miss in code. Exact geometry (cut patterns, folds, rotations, strips) in code on empty AI backgrounds. Items on a same-colour surface lose contrast; white icons on white cards vanish; the dashed slot is ONE bold upright outline.
- Check each answer set against its scene at >=400px (colour, object, count, direction); never only thumbnails.


## GRADE 10 specifics (2) (read first, they override older text)
- Sheet: work/sheet10.json (21 families: SER ODD ANA GRD ORD CND ADD MAG EQU PRT MUL PRP CMB INF CON TRN CLS CPD FLD RAR VPT; 10 items each, last = G10-<FAM>-APP1). Look up ONE item at a time: `GRADE=10 python3 -I work/tools.py item G10-SER-003`, `we SER`, `overview SER`.
- Text-only-answer families (NO answer pictures, only scenes + WE): ADD, EQU, PRT, MUL, PRP, CMB, INF.
- File names are EXACTLY the sheet's 'Question picture' / 'A picture'... columns (q1.webp, q1-a.webp ... ). The user wants each question's file next to its four answers in the SAME family folder: `output/grade 10/<FAM>/q<N>.webp` + `q<N>-a..d.webp`. Worked example: `output/grade 10/WE/G10-<FAM>-WE.webp` (separate WE folder). No zip/rar anywhere.
- Logs: work/g10/<fam>/credits.log and prompts.md. Code from earlier grades (work/g3/<fam>/, work/<fam>/) may be read/copied; never overwrite grade 2/3 files or output/grade 3, output/grade 2.
- Refs: work/refs3.json (style_ref, approved_look, answer_look_a, answer_look_b) are valid Magnific creation ids; reuse them.
- Grade 10 children are older: the sheet's numbers and logic are harder; the picture still shows only objects/dots as the sheet says. The questions mention an explorer team journey; NO people/characters/robots appear in pictures unless the sheet scene describes a prop.
- LESSON from Grade 3 (use it): for answer grids, after the 2x2 generation run Magnific `images_remove_background` (3 credits) on the whole grid, then cut the four objects in code (bbox-centre, one common zoom per set, largest ~55% of 1024), flatten to exactly #F2F2F2 and add a very soft grey contact shadow. This avoids tan/card shadow leftovers. Never cut from a grid that has a floor/cast shadow with colour-threshold masks. Row/set answers (many small items): build in code from single icons but keep icons large (~55% of tile) - prefer 2 rows or a compact grid when the sheet allows; keep counts exact.
- Another LESSON: images with a white/near-white object lose contrast on #F2F2F2: give such objects a mid-colour variant or a subtle edge. Verify every scene count at >=400px. Keys must match the sheet; list sheet contradictions in the report.
- Max 2 Magnific generations in flight. Do not commit; the lead commits. If a Magnific call is denied/needs permission, stop and report.

## GRADE 10 - lessons learned in Grade 9 (read first; they override everything above)
- ALL elements must be clearly LARGE and readable in the frame: the table/board/scale fills most of the width (~75-90%), objects are big (>=150 px in the 1672x941 scene where the sheet allows). But NOTHING may be cropped by the frame edge (keep ~5% margin). Objects of a stack/group must rest physically inside pans/trays/boards (no overhang), ships sit between buoy lines, trees look natural and friendly (no spidery roots, no roots over bridges).
- Answer tiles: ONE glossy 3D object (or one compact set) per answer, 1024x1024 WebP, ~85-90% fill for single objects (55-85% where several items), flat #F2F2F2, very soft shadow, no card/frame, ONE common zoom per answer set; white objects get an outline or mid-colour variant. Text-only answers (no picture description) are NOT drawn by AI: the delivery builder makes the text tiles.
- Scenes 1672x941 WebP. No text/digits in AI pictures; no people/children/characters/robots unless the sheet's props say so; start marker = glowing yellow 3D down ARROW (never a star); "cannot tell" = gold glossy "?" tile; no calculator-like keypads; groups >5 in neat rows of five; follow the sheet text literally and report contradictions.
- Pattern that works: AI-generated empty backgrounds (or whole scenes) + exact counts/geometry drawn in code (Pillow/numpy) with bevel+shadow. Use code for anything with exact counts (cups, drums, crates, dots).
- Windows reserved name: the CON family folder is `CON_`.
- Reuse: work/g9/<fam>/ holds grade 9 code/prompts for the same 21 families (copy and adapt; never overwrite grade 9 files). Look at output/_previews/G9-<FAM>-overview.jpg to see the approved look first.
- Each family's last id is G10-<FAM>-APP1 (a real item, must be made). Keys come from the sheet 'Correct' column; never change them. Max 2 Magnific generations in flight. Log credits per generation in work/g10/<fam>/credits.log. Do not commit; the lead commits.
- Final report: files made, credits (sum), imperfect items, items drawn in code, doubts / sheet contradictions. View every scene/answer set at >=400px before reporting.
