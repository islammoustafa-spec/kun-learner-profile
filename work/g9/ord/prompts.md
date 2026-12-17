# G9 ORD prompts
Scenes: work/g9/ord/gen.py (template; final prompts as sent: refs = master ship grid vQVo95Ia47 + style ref nVO36eTYQD; from 003-retry on: "ONE straight channel of two straight buoy lines ONLY in centre", "VERY BIG" ships). Ship orders in the row are deliberately NOT the solution order.
Master: 3x2 glossy toy cargo ships on white (refs answer_look_a + approved_look), bg removed (3 cr), cut in code (mkships.py) -> answer tiles (62% of tile, one common zoom, soft shadow, #F2F2F2) via build.py.
WE: empty AI harbour (795sLpQJAL) + clue cards/ships/gold glow in code (we.py).

v2 (wide channel): old scenes/WE in old_v1/. New method: empty AI harbour backgrounds (bggen.py, seedream-5-5 2k, ref nVO36eTYQD, 50 cr each, raw: work/raw/g9ordbg_*.png), buoy lines (red left / green right, drawn wide apart, hw 30+1.3*(y-250) px) and the tile-identical ship sprites (ships/*_cut.png, 195-270 px wide) composited in code: compose.py <id> <bg>. WE: we.py uses compose.lines on g9ordbg_WE2.png.
