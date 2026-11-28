# Narrator voice

One consistent narrator: natural American English, warm kindergarten-teacher style,
slightly slower than normal speech for KG1.

- `script.json` / `script.csv` list **every sentence** the narrator can say to a child (387 now).
  They are built from the code and data, so never edit them by hand:
  `node tools/build-voice-script.mjs`
- `python3 tools/generate_voice.py` (needs `pip install edge-tts` and network access to
  `speech.platform.bing.com`) creates `clips/*.mp3` with the neural voice `en-US-AvaNeural` and
  writes `manifest.json`. Use `--voice en-US-JennyNeural` (or Emma / Aria) to try another voice.
  Re-running only creates clips for new or changed sentences.
- **Using a human voice actor instead:** record one file per row of `script.csv`, then put the files
  in `clips/` and list them in `manifest.json` as `"clips": { "<key>": "clips/<file>.mp3" }`.

The app plays a line from clips when every sentence of it has a clip; otherwise the device's
US-English female voice reads the whole line, so a line never mixes two voices. The child's name
is shown in captions but not spoken by the clips, so one recording fits every child.
