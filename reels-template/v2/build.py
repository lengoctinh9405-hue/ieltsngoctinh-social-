"""Reels v2 – builder: nội dung (Python dict) -> props JSON cho Remotion + nhạc khớp beat.

Mỗi Reel = list cảnh; mỗi cảnh có số phách (beats) và các mốc phách bên trong (đều ghi rõ trong props
để Remotion và nhạc dùng CHUNG một timeline).
Dùng: python3 v2/build.py <module_noi_dung> [id ...]
  -> v2-data/<id>.json (props), public/v2/<id>.mp3 (nhạc + SFX, -14 LUFS)
"""
import importlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "music-gen"))
sys.path.insert(0, HERE)
import beat  # noqa: E402


def expand(reel):
    """Gắn start cho từng cảnh, sinh sections + sfx cho nhạc."""
    t = 0.0
    sections, sfx = [], []

    def sec(a, b, kind, **kw):
        if b > a:
            sections.append(dict(start=t + a, end=t + b, kind=kind, **kw))

    def fx(b, name, gain=1.0):
        sfx.append(dict(beat=t + b, name=name, gain=gain))

    for s in reel["scenes"]:
        s["start"] = t
        ty = s["type"]
        if ty == "hook":
            s.setdefault("beats", 4)
            n = len(s["lines"])
            s["lineAt"] = [i * 0.5 for i in range(n)]
            sec(0, s["beats"], "hook")
            fx(0, "impact")
            for i in range(1, n):
                fx(s["lineAt"][i], "pop")
            if s.get("sub"):
                s["subAt"] = s["lineAt"][-1] + 1
                fx(s["subAt"], "pop", 0.7)
            fx(s["beats"] - 0.5, "whoosh")
        elif ty == "chat":
            s.setdefault("beats", 9)
            s.update(typingAt=0, badAt=0.75, xAt=2.5, goodAt=4, noteAt=5.5)
            sec(0, 3, "groove")
            sec(3, 4, "build")
            sec(4, s["beats"], "drop")
            fx(0, "typing", 0.8)
            fx(0.75, "send")
            fx(2.5, "buzz")
            fx(4, "correct")
            fx(4, "impact", 0.6)
            fx(5.5, "pop")
            fx(s["beats"] - 0.5, "whoosh", 0.7)
        elif ty == "emoji":
            s.setdefault("beats", 12)
            k = len(s["emojis"])
            s["emojiAt"] = [i * 0.5 for i in range(k)]
            s.update(thinkAt=2, revealAt=6, meaningAt=7, exAt=8)
            sec(0, 2, "groove")
            sec(2, 5, "think")
            sec(5, 6, "build")
            sec(6, s["beats"], "drop")
            for b in s["emojiAt"]:
                fx(b, "boing" if b == 0 else "pop")
            fx(6, "impact", 0.7)
            fx(6, "correct")
            fx(7, "pop")
            fx(8, "pop", 0.7)
            fx(s["beats"] - 0.5, "whoosh", 0.7)
        elif ty == "chart":
            s.setdefault("beats", 8)
            s.update(axesAt=0, drawFrom=1, drawTo=6)
            sec(0, s["beats"], "groove")
            fx(0, "whoosh")
            fx(1, "draw")
            fx(3.5, "draw")
            fx(6.5, "pop")
        elif ty == "sentence":
            s.setdefault("beats", 9)
            s.update(focusAt=0, textAt=0.5, hlAt=3.5)
            kind = s.get("music", "drop")
            if kind == "drop":
                sec(0, 3, "groove")
                sec(3, 3.5, "build")
                sec(3.5, s["beats"], "drop")
            else:
                sec(0, s["beats"], kind)
            fx(0, "pop")
            fx(0.5, "typing", 0.7)
            fx(3.5, "ding")
            fx(3.5, "impact", 0.5)
            fx(s["beats"] - 0.5, "whoosh", 0.6)
        elif ty == "cta":
            s.setdefault("beats", 6)
            s["lineAt"] = [0, 0.75]
            sec(0, s["beats"], "outro")
            fx(0, "sparkle")
            fx(0.75, "pop")
            fx(s["beats"] - 0.75, "whoosh", 0.8)
        else:
            raise ValueError(ty)
        t += s["beats"]
    reel["totalBeats"] = t
    return sections, sfx


def build(reel, outdir_props, outdir_audio):
    sections, sfx = expand(reel)
    spec = dict(bpm=reel["bpm"], style=reel["style"], key=reel.get("key", "A"), seed=reel.get("seed", 1),
                sections=sections, sfx=sfx)
    if "mode" in reel:
        spec["mode"] = reel["mode"]
    wav = f"/tmp/{reel['id']}.wav"
    beat.save_wav(beat.render(spec), wav)
    os.makedirs(outdir_audio, exist_ok=True)
    mp3 = os.path.join(outdir_audio, f"{reel['id']}.mp3")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", wav, "-af",
                    "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "44100", "-b:a", "192k", mp3], check=True)
    reel["audio"] = f"v2/{reel['id']}.mp3"
    os.makedirs(outdir_props, exist_ok=True)
    json.dump(reel, open(os.path.join(outdir_props, f"{reel['id']}.json"), "w"), ensure_ascii=False, indent=1)
    sec = reel["totalBeats"] * 60 / reel["bpm"]
    print(f"{reel['id']}: {reel['totalBeats']} beats, {sec:.1f}s")


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    only = set(sys.argv[2:])
    for r in mod.REELS:
        if only and r["id"] not in only:
            continue
        build(r, os.path.join(ROOT, "v2-data"), os.path.join(ROOT, "public", "v2"))
