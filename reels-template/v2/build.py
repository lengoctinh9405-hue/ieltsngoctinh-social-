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
    """Gắn start + mốc phách cho từng cảnh, gán bảng màu, sinh sections + sfx cho nhạc."""
    bpm = reel["bpm"]
    B = lambda sec: round(sec * bpm / 60 * 2) / 2  # giây -> phách (làm tròn 1/2 phách)
    t = 0.0
    sections, sfx = [], []
    pals = reel.get("palettes", ["navy"])
    k_item = 0

    def sec(a, b, kind, **kw):
        if b > a:
            sections.append(dict(start=t + a, end=t + b, kind=kind, **kw))

    def fx(b, name, gain=1.0):
        sfx.append(dict(beat=t + b, name=name, gain=gain))

    import scenes_ext  # cảnh bổ sung
    for s in reel["scenes"]:
        s["start"] = t
        ty = s["type"]
        if "pal" not in s:
            if ty in ("hook", "cta"):
                s["pal"] = pals[0]
            elif ty == "recap":
                s["pal"] = pals[-1]
            else:
                s["pal"] = pals[1 + k_item % max(1, len(pals) - 1)] if len(pals) > 1 else pals[0]
                k_item += 1
        if ty == "hook":
            n = len(s["lines"])
            s["lineAt"] = [i * 0.5 for i in range(n)]
            base = s["lineAt"][-1] + 1
            if s.get("sub"):
                s["subAt"] = base
                base += 1
            s.setdefault("beats", max(5, base + 2.5))
            sec(0, s["beats"], "hook")
            fx(0, "impact")
            for i in range(1, n):
                fx(s["lineAt"][i], "pop")
            if s.get("sub"):
                fx(s["subAt"], "pop", 0.7)
            fx(s["beats"] - 0.5, "whoosh")
        elif ty == "chat":
            s.update(typingAt=0, badAt=0.75, xAt=2.5, goodAt=4, pulseAt=5, noteAt=6.5)
            end = 9.5
            if s.get("ex"):
                s["exAt"] = 8.5
                end = 12
            s.setdefault("beats", end)
            s["flash"] = [s["goodAt"]]
            sec(0, 3, "groove")
            sec(3, 4, "build")
            sec(4, s["beats"], "drop")
            fx(0, "typing", 0.8)
            fx(0.75, "send")
            fx(2.5, "buzz")
            fx(4, "correct")
            fx(4, "impact", 0.6)
            fx(5, "ding", 0.6)
            fx(6.5, "pop")
            if s.get("ex"):
                fx(8.5, "pop", 0.7)
            fx(s["beats"] - 0.5, "whoosh", 0.7)
        elif ty == "emoji":
            k = len(s["emojis"])
            s["emojiAt"] = [i * 0.5 for i in range(k)]
            think = B(s.get("think", 4.5))
            s["thinkAt"] = 2
            s["revealAt"] = 2 + think + 1
            r = s["revealAt"]
            s.update(meaningAt=r + 1.5, exAt=r + 3)
            s.setdefault("beats", r + 9)
            s["flash"] = [r]
            sec(0, 2, "groove")
            sec(2, r - 1, "think")
            sec(r - 1, r, "build")
            sec(r, s["beats"], "drop")
            for b in s["emojiAt"]:
                fx(b, "boing" if b == 0 else "pop")
            fx(r, "impact", 0.7)
            fx(r, "correct")
            fx(r + 1.5, "pop")
            fx(r + 3, "pop", 0.7)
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
            nexp = len(s.get("explain", []))
            s.update(focusAt=0, textAt=0.5, hlAt=4.5)
            s["explainAt"] = [6 + 1.5 * i for i in range(nexp)]
            s.setdefault("beats", 6 + 1.5 * nexp + 2.5)
            s["flash"] = [s["hlAt"]]
            sec(0, 3.5, "groove")
            sec(3.5, 4.5, "build")
            sec(4.5, s["beats"], "drop")
            fx(0, "pop")
            fx(0.5, "typing", 0.7)
            fx(2.2, "typing", 0.6)
            fx(4.5, "ding")
            fx(4.5, "impact", 0.5)
            for b in s["explainAt"]:
                fx(b, "pop", 0.8)
            fx(s["beats"] - 0.5, "whoosh", 0.6)
        elif ty == "recap":
            n = len(s["items"])
            s["itemAt"] = [1.5 + i for i in range(n)]
            s.setdefault("beats", 1.5 + n + 3.5)
            sec(0, s["beats"], "drop")
            fx(0, "impact", 0.5)
            fx(0, "whoosh", 0.6)
            for b in s["itemAt"]:
                fx(b, "tick", 1.2)
                fx(b, "pop", 0.6)
            fx(s["beats"] - 0.5, "whoosh", 0.7)
        elif ty == "cta":
            s.setdefault("beats", 6)
            s["lineAt"] = [0.5, 1.25]
            sec(0, s["beats"], "outro")
            fx(0, "sparkle")
            fx(1.25, "pop")
            fx(s["beats"] - 0.75, "whoosh", 0.8)
        elif hasattr(scenes_ext, "x_" + ty):
            getattr(scenes_ext, "x_" + ty)(s, B, sec, fx)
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
