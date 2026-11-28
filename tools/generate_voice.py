#!/usr/bin/env python3
"""Generate the narrator's recorded clips for every sentence in audio/vo/script.json.

Voice: a natural American-English neural voice that sounds like a warm kindergarten teacher.
Default: en-US-AvaNeural (alternatives: en-US-JennyNeural, en-US-EmmaNeural, en-US-AriaNeural).

    pip install edge-tts
    node tools/build-voice-script.mjs        # refresh the script after changing any wording
    python3 tools/generate_voice.py          # writes audio/vo/clips/*.mp3 + audio/vo/manifest.json

Needs network access to speech.platform.bing.com. Already generated clips are reused,
so re-running only creates clips for new or changed sentences.
"""
import argparse, asyncio, hashlib, json, os, re, shutil, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VO = ROOT / "audio" / "vo"
CLIPS = VO / "clips"


TRIM = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse")


def trim(path: Path) -> None:
    """Remove the TTS engine's leading/trailing silence so sentences flow naturally."""
    if not shutil.which("ffmpeg"):
        return
    tmp = path.with_suffix(".tmp.mp3")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-af", TRIM, "-ac", "1", "-b:a", "64k", str(tmp)])
    if r.returncode == 0 and tmp.exists() and tmp.stat().st_size > 0:
        tmp.replace(path)
    elif tmp.exists():
        tmp.unlink()


def filename(key: str, voice: str, rate: str, pitch: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", key)[:40].strip("-") or "line"
    h = hashlib.sha1(f"{voice}|{rate}|{pitch}|{key}".encode()).hexdigest()[:8]
    return f"{slug}-{h}.mp3"


async def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="en-US-AvaNeural")
    ap.add_argument("--rate", default="-6%", help="slightly slower than default for KG1")
    ap.add_argument("--pitch", default="+2Hz")
    ap.add_argument("--jobs", type=int, default=6)
    args = ap.parse_args()
    try:
        import edge_tts
    except ImportError:
        print("Install first:  pip install edge-tts", file=sys.stderr)
        return 1

    script = json.loads((VO / "script.json").read_text())
    CLIPS.mkdir(parents=True, exist_ok=True)
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    sem = asyncio.Semaphore(args.jobs)
    clips, failed = {}, []

    async def one(item):
        name = filename(item["key"], args.voice, args.rate, args.pitch)
        path = CLIPS / name
        if not (path.exists() and path.stat().st_size > 0):
            async with sem:
                for attempt in range(4):
                    try:
                        tts = edge_tts.Communicate(item["text"], args.voice, rate=args.rate, pitch=args.pitch, proxy=proxy)
                        await tts.save(str(path))
                        await asyncio.to_thread(trim, path)
                        break
                    except Exception as e:  # network hiccup → retry with backoff
                        if attempt == 3:
                            failed.append((item["text"], str(e)))
                            return
                        await asyncio.sleep(2 ** attempt)
        clips[item["key"]] = f"clips/{name}"

    await asyncio.gather(*(one(i) for i in script))
    manifest = {"voice": args.voice, "rate": args.rate, "pitch": args.pitch,
                "generatedAt": datetime.now(timezone.utc).isoformat(), "clips": dict(sorted(clips.items()))}
    (VO / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print(f"{len(clips)}/{len(script)} clips ready → audio/vo/manifest.json")
    for text, err in failed[:10]:
        print("FAILED:", text, "—", err, file=sys.stderr)
    return 0 if not failed else 2


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
