# VPT prompts (all seedream-5-5, 2k)
Scenes 16:9, refs: style nVO36eTYQD (+ approved look 6ALJwY4iJO only for 001-004 try1; it leaked shelf/robot in 004, so later scenes use style ref only).
Template: "Pixar-like 3D film still, warm sunny light. CAMERA: high-angle view looking DOWN at a rectangular table from the bottom edge. SCENE: <setting>, softly blurred. On the table: <objects with explicit orientation>. At the BOTTOM edge: one empty round indigo cushion on a stool with a small yellow star pattern, nobody on it. At the TOP/LEFT/RIGHT edge: cute grey toy rabbit on a stool facing the table. STRICT: only these items, no text, no people, no robots."
Answers 1:1 2x2 grid, ref = finished scene creation id: "A 2x2 grid ... flat #F2F2F2 ... each panel ONE object alone ... eye level ... TL/TR/BL per sheet A/B/C, BR plain empty."
Cut: work/vpt/cut2.py (edge-based background removal, keeps multi-object tiles; env INS/THR/CLOSE).
WE: scene with mug star facing viewer, handle right, rabbit on stool across; inset = mug back (handle left, no star) generated separately, gold frame/glow composited in Pillow.
Creation ids: see credits.log.
