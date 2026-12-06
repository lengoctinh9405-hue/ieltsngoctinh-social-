"""Mốc phách + nhạc cho các loại cảnh bổ sung. Mỗi hàm x_<type>(s, B, sec, fx).
B(giây) -> phách; sec(a, b, kind); fx(phách, tên_sfx, gain)."""


def _think(s, start, B, default=4.5):
    """Đoán 4–5 giây: trả về (thinkAt, revealAt)."""
    think = B(s.get("think", default))
    return start, start + think + 1


def x_pov(s, B, sec, fx):
    n = len(s.get("items", []))
    s["emojiAt"] = 1.5
    s["itemAt"] = [2.5 + 0.75 * i for i in range(n)]
    end = 2.5 + 0.75 * n + 0.5
    if s.get("punch"):
        s["punchAt"] = end + 0.5
        end += 2
    s.setdefault("beats", end + 2)
    s["flash"] = [0]
    sec(0, s["beats"], "drop")
    fx(0, "impact", 0.6)
    fx(0.5, "whoosh", 0.5)
    fx(1.5, "boing")
    for b in s["itemAt"]:
        fx(b, "buzz", 0.5)
        fx(b, "pop", 0.7)
    if s.get("punch"):
        fx(s["punchAt"], "stamp", 0.7)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_swap(s, B, sec, fx):
    n = len(s["rows"])
    s["rowAt"] = [1 + 3.5 * i for i in range(n)]
    s["goodAt"] = [2 + 3.5 * i for i in range(n)]
    end = 1 + 3.5 * n
    if s.get("ex"):
        s["exAt"] = end + 0.5
        end += 3
    s.setdefault("beats", end + 2)
    s["flash"] = s["goodAt"][:]
    sec(0, 1, "groove")
    for i in range(n):
        sec(1 + 3.5 * i, 1.75 + 3.5 * i, "groove")
        sec(1.75 + 3.5 * i, 2 + 3.5 * i, "build")
        sec(2 + 3.5 * i, 4.5 + 3.5 * i, "drop")
    sec(end - (3 if s.get("ex") else 0), s["beats"], "drop")
    fx(0, "whoosh", 0.6)
    for a, g in zip(s["rowAt"], s["goodAt"]):
        fx(a, "pop", 0.7)
        fx(g - 0.25, "buzz", 0.4)
        fx(g, "correct", 0.8)
    if s.get("ex"):
        fx(s["exAt"], "pop")
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_myth(s, B, sec, fx):
    s["btnAt"] = 2
    s["thinkAt"], s["revealAt"] = _think(s, 2.5, B, 4.5)
    r = s["revealAt"]
    ne = len(s["explain"])
    s["explainAt"] = [r + 1.5 + 1.5 * i for i in range(ne)]
    s["sourceAt"] = r + 1.5 + 1.5 * ne
    s.setdefault("beats", s["sourceAt"] + 3.5)
    s["flash"] = [r]
    sec(0, 2.5, "groove")
    sec(2.5, r - 1, "think")
    sec(r - 1, r, "build")
    sec(r, s["beats"], "drop")
    fx(0, "pop")
    fx(2, "pop", 0.7)
    fx(r, "stamp")
    fx(r, "impact", 0.6)
    fx(r + 0.1, "buzz" if s["answer"] == "MYTH" else "correct", 0.7)
    for b in s["explainAt"]:
        fx(b, "pop", 0.8)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_dissect(s, B, sec, fx):
    n = len(s["chunks"])
    s["chunkAt"] = [2.5 + 4 * i for i in range(n)]
    s["allAt"] = 2.5 + 4 * n
    s.setdefault("beats", s["allAt"] + 3.5)
    s["flash"] = [s["allAt"]]
    sec(0, 2.5, "groove")
    for a in s["chunkAt"]:
        sec(a, a + 3.5, "drop")
        sec(a + 3.5, a + 4, "build")
    sec(s["allAt"], s["beats"], "drop")
    fx(0, "pop")
    fx(0.3, "typing", 0.7)
    for a in s["chunkAt"]:
        fx(a, "ding", 0.7)
        fx(a, "whoosh", 0.4)
    fx(s["allAt"], "sparkle")
    fx(s["allAt"], "impact", 0.5)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_evidence(s, B, sec, fx):
    if s.get("mode") == "transcript":
        n = len(s["lines"])
        s["lineAt"] = [0.5 + 1.25 * i for i in range(n)]
        q0 = 0.5 + 1.25 * n + 0.5
    else:
        q0 = 3.5
    s["qAt"] = q0
    s["optAt"] = [q0 + 0.75 + 0.4 * i for i in range(len(s["options"]))]
    s["thinkAt"], s["revealAt"] = _think(s, q0 + 2, B, 4.5)
    r = s["revealAt"]
    s["explainAt"] = r + 1.5
    s.setdefault("beats", r + 7)
    s["flash"] = [r]
    sec(0, s["thinkAt"], "groove")
    sec(s["thinkAt"], r - 1, "think")
    sec(r - 1, r, "build")
    sec(r, s["beats"], "drop")
    fx(0, "pop")
    if s.get("mode") == "transcript":
        for b in s["lineAt"]:
            fx(b, "typing", 0.5)
            fx(b, "send", 0.5)
    else:
        fx(0.3, "typing", 0.6)
        fx(1.5, "typing", 0.6)
    fx(q0, "pop")
    for b in s["optAt"]:
        fx(b, "pop", 0.6)
    fx(r, "correct")
    fx(r, "impact", 0.6)
    if s.get("trap"):
        fx(r + 0.5, "buzz", 0.5)
    fx(r + 1.5, "pop")
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_family(s, B, sec, fx):
    n = len(s["forms"])
    s["formAt"] = [1.5 + 1.75 * i for i in range(n)]
    s.setdefault("beats", 1.5 + 1.75 * n + 3)
    sec(0, s["beats"], "drop")
    fx(0, "impact", 0.6)
    fx(0, "sparkle", 0.6)
    for b in s["formAt"]:
        fx(b, "whoosh", 0.4)
        fx(b + 0.1, "pop", 0.8)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_choice(s, B, sec, fx):
    s["optAt"] = [1.5 + 0.5 * i for i in range(len(s["options"]))]
    s["thinkAt"], s["revealAt"] = _think(s, s["optAt"][-1] + 1, B, 4.5)
    r = s["revealAt"]
    s["explainAt"] = r + 1.5
    end = r + 5
    if s.get("ex"):
        s["exAt"] = r + 3.5
        end = r + 7
    s.setdefault("beats", end)
    s["flash"] = [r]
    sec(0, s["thinkAt"], "groove")
    sec(s["thinkAt"], r - 1, "think")
    sec(r - 1, r, "build")
    sec(r, s["beats"], "drop")
    fx(0, "pop")
    for b in s["optAt"]:
        fx(b, "pop", 0.7)
    fx(r, "correct")
    fx(r, "impact", 0.6)
    fx(r + 0.3, "buzz", 0.35)
    fx(r + 1.5, "pop")
    if s.get("ex"):
        fx(s["exAt"], "pop", 0.7)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_scale(s, B, sec, fx):
    n = len(s["words"])
    s["wordAt"] = [1.5 + 1.75 * i for i in range(n)]
    end = 1.5 + 1.75 * n + 0.5
    if s.get("note"):
        s["noteAt"] = end
        end += 3.5
    s.setdefault("beats", end + 1.5)
    sec(0, 1.5, "groove")
    sec(1.5, s["beats"], "drop")
    fx(0, "pop")
    for i, b in enumerate(s["wordAt"]):
        fx(b, "pop", 0.6 + 0.1 * i)
        fx(b, "whoosh", 0.3)
    if s.get("note"):
        fx(s["noteAt"], "ding", 0.6)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_card(s, B, sec, fx):
    s.update(termAt=0.75, viAt=2, exAt=3.5)
    s.setdefault("beats", 10)
    s["flash"] = [0.75]
    sec(0, s["beats"], "drop")
    fx(0, "boing")
    fx(0.75, "impact", 0.5)
    fx(0.75, "sparkle", 0.6)
    fx(2, "pop")
    fx(3.5, "pop", 0.7)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_mission(s, B, sec, fx):
    s.update(taskAt=1.5, exAt=4.5)
    end = 4.5 + 3.5
    if s.get("tip"):
        s["tipAt"] = end
        end += 3
    s.setdefault("beats", end + 1)
    s["flash"] = [0]
    sec(0, 4, "drop")
    sec(4, s["beats"], "groove")
    fx(0, "stamp")
    fx(0, "impact", 0.6)
    fx(1.5, "pop")
    fx(4.5, "typing", 0.6)
    fx(5.5, "typing", 0.6)
    fx(7, "ding", 0.6)
    if s.get("tip"):
        fx(s["tipAt"], "pop")
    fx(s["beats"] - 0.5, "whoosh", 0.7)


# ===== Đợt 2 (02/2027) =====
def _guess(s, think_from, B, sec, fx, end_after, default=4.5):
    s["thinkAt"], s["revealAt"] = _think(s, think_from, B, default)
    r = s["revealAt"]
    s.setdefault("beats", r + end_after)
    s.setdefault("flash", [r])
    sec(0, s["thinkAt"], "groove")
    sec(s["thinkAt"], r - 1, "think")
    sec(r - 1, r, "build")
    sec(r, s["beats"], "drop")
    return r


def x_spot(s, B, sec, fx):
    n = len(s["sentence"].split(" "))
    s["wordAt"] = [0.5 + 0.2 * i for i in range(n)]
    t0 = s["wordAt"][-1] + 0.75
    r = _guess(s, t0, B, sec, fx, 7)
    s.update(fixAt=r + 1, explainAt=r + 2.5)
    fx(0, "pop")
    fx(0.5, "typing", 0.7)
    fx(r, "buzz", 0.8)
    fx(r, "impact", 0.5)
    fx(r + 1, "correct")
    fx(r + 2.5, "pop")
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_match(s, B, sec, fx):
    n = len(s["pairs"])
    s["leftAt"] = [0.75 + 0.4 * i for i in range(n)]
    s["rightAt"] = [0.95 + 0.4 * i + 0.4 * n for i in range(n)]
    t0 = s["rightAt"][-1] + 0.75
    end = 0.75 * n + 3 + (3 if s.get("note") else 0)
    r = _guess(s, t0, B, sec, fx, end)
    s["lineAt"] = [r + 0.75 * i for i in range(n)]
    s["noteAt"] = r + 0.75 * n + 0.75
    fx(0, "pop")
    for b in s["leftAt"] + s["rightAt"]:
        fx(b, "pop", 0.5)
    for b in s["lineAt"]:
        fx(b, "whip", 0.6)
        fx(b + 0.4, "ding", 0.45)
    if s.get("note"):
        fx(s["noteAt"], "pop")
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_rank(s, B, sec, fx):
    n = len(s["items"])
    s["itemAt"] = [1.25 + 0.75 * i for i in range(n)]
    t0 = s["itemAt"][-1] + 1
    r = _guess(s, t0, B, sec, fx, 8.5, 5)
    s["whyAt"] = r + 1.5
    fx(0, "pop")
    for b in s["itemAt"]:
        fx(b, "whoosh", 0.4)
        fx(b, "pop", 0.6)
    fx(r, "whip", 0.8)
    fx(r + 0.4, "correct")
    fx(r + 1.5, "sparkle", 0.6)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_convo(s, B, sec, fx):
    n = len(s["msgs"])
    s["msgAt"] = [1 + 2 * i for i in range(n)]
    t = s["msgAt"][-1] + 1.25
    s["notesAt"] = [t + 1.75 * i for i in range(len(s["notes"]))]
    s.setdefault("beats", t + 1.75 * len(s["notes"]) + 2.5)
    s["flash"] = [t]
    sec(0, t, "groove")
    sec(t, s["beats"], "drop")
    for i, b in enumerate(s["msgAt"]):
        fx(b - 0.6, "typing", 0.5)
        fx(b, "send" if s["msgs"][i]["side"] == "r" else "pop", 0.7)
    fx(t, "ding", 0.7)
    for b in s["notesAt"]:
        fx(b, "pop", 0.8)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_wheel(s, B, sec, fx):
    s.update(spinFrom=1, spinTo=1 + B(2.0))
    s["cardAt"] = s["spinTo"] + 1.5
    s["exAt"] = s["cardAt"] + 2.5
    s.setdefault("beats", s["exAt"] + 4.5)
    s["flash"] = [s["spinTo"], s["cardAt"]]
    sec(0, s["spinTo"] - 1, "groove")
    sec(s["spinTo"] - 1, s["spinTo"], "build")
    sec(s["spinTo"], s["beats"], "drop")
    fx(0, "pop")
    fx(1, "spin", 0.9)
    fx(s["spinTo"], "impact", 0.6)
    fx(s["spinTo"], "ding")
    fx(s["cardAt"], "sparkle", 0.6)
    fx(s["cardAt"] + 1, "pop")
    fx(s["exAt"], "pop", 0.7)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_wordle(s, B, sec, fx):
    k = len(s["answer"])
    g = len(s["guesses"])
    s["rowAt"] = [0.75 + (k * 0.25 + 0.75) * i for i in range(g)]
    s["hintAt"] = s["rowAt"][-1] + k * 0.25 + 0.75
    r = _guess(s, s["hintAt"] + 0.75, B, sec, fx, 0.25 * k + 7)
    s["viAt"] = r + 0.25 * k + 1
    s["exAt"] = s["viAt"] + 1.75
    fx(0, "pop")
    for a in s["rowAt"]:
        for i in range(k):
            fx(a + 0.25 * i, "flip", 0.7)
    fx(s["hintAt"], "pop")
    for i in range(k):
        fx(r + 0.25 * i, "flip", 0.9)
    fx(r + 0.25 * k, "correct")
    fx(r + 0.25 * k, "impact", 0.5)
    fx(s["viAt"], "pop")
    fx(s["exAt"], "pop", 0.7)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_tier(s, B, sec, fx):
    n = len(s["items"])
    s["itemAt"] = [1.5 + 1.75 * i for i in range(n)]
    s["noteAt"] = 1.5 + 1.75 * n + 0.5
    s.setdefault("beats", s["noteAt"] + (4.5 if s.get("note") else 1.5))
    sec(0, 1.5, "groove")
    sec(1.5, s["beats"], "drop")
    fx(0, "whoosh", 0.6)
    for i, b in enumerate(s["itemAt"]):
        tier = s["items"][i]["tier"]
        fx(b, "stamp" if tier == "S" else "pop", 0.6 if tier == "S" else 0.8)
        if tier == "C":
            fx(b + 0.1, "buzz", 0.35)
    if s.get("note"):
        fx(s["noteAt"], "ding", 0.6)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_versus(s, B, sec, fx):
    s["sayAt"] = [0.75, 2.25]
    end = 6 if s.get("ex") else 4.5
    r = _guess(s, 3.5, B, sec, fx, end)
    s["explainAt"] = r + 1.5
    s["exAt"] = r + 3.5
    fx(0, "pop")
    fx(0.75, "whoosh", 0.5)
    fx(0.8, "pop", 0.7)
    fx(2.25, "whoosh", 0.5)
    fx(2.3, "pop", 0.7)
    fx(r, "correct")
    fx(r + 0.2, "buzz", 0.4)
    fx(r, "impact", 0.5)
    fx(r + 1.5, "pop")
    if s.get("ex"):
        fx(r + 3.5, "pop", 0.7)
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_stress(s, B, sec, fx):
    n = len(s["syll"])
    s["syllAt"] = [0.75 + 0.5 * i for i in range(n)]
    t0 = s["syllAt"][-1] + 0.75
    r = _guess(s, t0, B, sec, fx, 0.5 * n + 5.5, 4)
    s["readAt"] = r + 1
    s["tipAt"] = r + 1 + 0.5 * (n + 1)
    fx(0, "pop")
    for b in s["syllAt"]:
        fx(b, "pop", 0.6)
    fx(r, "ding")
    fx(r, "impact", 0.5)
    for i in range(n):
        fx(r + 1 + 0.5 * i, "tick" if i != s["stress"] else "boing", 0.9)
    fx(s["tipAt"], "pop")
    fx(s["beats"] - 0.5, "whoosh", 0.7)


def x_top5(s, B, sec, fx):
    n = len(s["items"])
    s["itemAt"] = [1.5 + 2.5 * i for i in range(n)]
    s.setdefault("beats", 1.5 + 2.5 * n + 1.5)
    s["flash"] = [s["itemAt"][-1]]
    sec(0, 1.5, "groove")
    for i, a in enumerate(s["itemAt"]):
        if i == n - 1:
            sec(a - 1, a, "build")
            sec(a, s["beats"], "drop")
        else:
            sec(a, a + 2.5 - (1 if i == n - 2 else 0), "drop")
    fx(0, "pop")
    for i, a in enumerate(s["itemAt"]):
        fx(a, "stamp" if i == n - 1 else "whip", 0.7)
        fx(a + 0.75, "pop", 0.6)
    fx(s["itemAt"][-1], "impact", 0.6)
    fx(s["beats"] - 0.5, "whoosh", 0.7)
