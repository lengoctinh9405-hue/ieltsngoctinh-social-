"""Hậu xử lý: thêm cảnh tóm tắt (recap) cho Reel có cảnh swap mà chưa có recap – giúp người xem tiêu hoá và kéo Reel lên 30–40 giây."""


def add_recaps(reels, series=("challenge", "pov")):
    for r in reels:
        if r["series"] not in series:
            continue
        if any(s["type"] == "recap" for s in r["scenes"]):
            continue
        rows = [row for s in r["scenes"] if s["type"] == "swap" for row in s["rows"]]
        if not rows:
            continue
        rec = {"type": "recap", "title": "Tóm tắt nhanh", "items": [f"{x['bad']} → {x['good']}" for x in rows][:5], "hl": [x["good"] for x in rows][:5]}
        i = next(k for k, s in enumerate(r["scenes"]) if s["type"] == "cta")
        r["scenes"].insert(i, rec)
    return reels
