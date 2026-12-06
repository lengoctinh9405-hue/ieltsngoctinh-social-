"""Bộ công cụ soạn nhanh Reels v2 đợt 2: tự gán id, level (chu kỳ S-B-B-B-M theo ngày), seed, bình luận đầu tiên."""
import datetime, zlib

LV = ["Mind Solid", "Mind Boost", "Mind Boost", "Mind Boost", "Mind Master"]
BASE = datetime.date(2026, 12, 10)  # Reel Mind Solid làm mốc chu kỳ


def level(date):
    return LV[(datetime.date.fromisoformat(date) - BASE).days % 5]


def hook(lines, hl=1, emoji=None, sub=None):
    h = {"type": "hook", "lines": lines, "hl": [hl] if isinstance(hl, int) else hl}
    if emoji:
        h["emoji"] = emoji
    if sub:
        h["sub"] = sub
    return h


def cta(a, b):
    return {"type": "cta", "lines": [a, b]}


def recap(items, hl, title=None, sub=None):
    r = {"type": "recap", "items": items, "hl": hl}
    if title:
        r["title"] = title
    if sub:
        r["sub"] = sub
    return r


def numbered(scenes):
    body = [s for s in scenes if s["type"] not in ("hook", "cta", "recap", "chart")]
    k = 0
    for s in scenes:
        if s in body and "n" not in s:
            k += 1
            s["n"] = f"{k}/{len(body)}"
    return scenes


def auto_comment(scenes):
    out = []
    for s in scenes:
        t = s["type"]
        if t == "chat":
            out.append(f"• {s['bad']} ❌ → {s['good']} ✅")
        elif t == "emoji":
            out.append(f"{''.join(s['emojis'])} {s['answer']} – {s['vi']}")
        elif t == "spot":
            out.append(f"• {s['bad']} ❌ → {s['good']} ✅ ({s['explain']})")
        elif t == "wordle":
            out.append(f"🟩 {s['answer'].upper()} – {s['vi']}")
        elif t == "tier":
            tiers = {}
            for it in s["items"]:
                tiers.setdefault(it["tier"], []).append(it["t"])
            out.append(" | ".join(f"{k}: {', '.join(v)}" for k, v in sorted(tiers.items(), key=lambda x: "SABC".index(x[0]))))
        elif t == "versus":
            w = s[s["answer"]]
            out.append(f"• Đúng: {w['name']} – “{w['text']}” ({s['explain']})")
        elif t == "stress":
            sy = "-".join(x.upper() if i == s["stress"] else x for i, x in enumerate(s["syll"]))
            out.append(f"• {s['word']}: {sy}")
        elif t == "match":
            out.append(" • ".join(f"{a} = {b}" for a, b in s["pairs"]))
        elif t == "rank":
            out.append(" → ".join(f"Band {it['band']}: {it['t']}" for it in s["items"]))
        elif t == "top5":
            out.append(" • ".join(f"{it['t']} {it.get('sub', '')}".strip() for it in s["items"]))
        elif t == "wheel":
            out.append(f"🎡 {s['term']} – {s['vi']}")
        elif t == "choice":
            out.append(f"• {s['q'].replace('___', s['options'][s['answer']])}")
        elif t == "convo":
            out.append(" • ".join(s["notes"]))
        elif t == "card":
            out.append(f"• {s['term']} – {s['vi']}")
        elif t == "myth":
            out.append(f"• “{s['claim']}” → {s['answer']}")
        elif t == "sentence":
            out.append(f"• {s['text']}")
        elif t == "evidence":
            out.append(f"• {s['question']} → {s['options'][s['answer']]} ({s['explain']})")
        elif t == "dissect":
            out.append(f"• {s['sentence']}")
        elif t == "swap":
            out.append(" • ".join(f"{r['bad']} → {r['good']}" for r in s["rows"]))
        elif t == "scale":
            out.append(" → ".join(w["w"] for w in s["words"]))
        elif t == "family":
            out.append(" • ".join(f"{f['word']} ({f['pos']})" for f in s["forms"]))
    return out


def reel(date, slug, series, title, style, bpm, key, pals, scenes, cap, challenge, tags, comment_head="✅ Đáp án / tóm tắt:"):
    scenes = numbered(scenes)
    lines = auto_comment(scenes)
    comment = comment_head + "\n" + "\n".join(lines) + ("\n🔥 " + challenge if challenge else "")
    return dict(id=f"v2-{date}-{slug}", date=date, slug=slug, series=series, level=level(date), title=title,
                bpm=bpm, style=style, key=key, seed=zlib.crc32(slug.encode()) % 1000, palettes=pals, scenes=scenes,
                caption=cap, comment=comment, tags=tags)
