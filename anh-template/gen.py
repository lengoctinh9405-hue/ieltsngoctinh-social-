"""Bài ảnh Fanpage (4 ảnh vuông 1080×1080) – IELTS Ngọc Tỉnh.

python3 gen.py <module_batch> [--only slug] [--out DIR]
Mỗi bài -> <out>/<YYYY-MM>/<YYYY-MM-DD>_<slug>/{1,2,3,4}.png + caption.txt
Cú pháp chữ: **x** = tô cam, __x__ = chữ màu nhấn đậm, ~~x~~ = gạch đỏ, \n = xuống dòng.
"""
import base64, html, importlib, os, re, sys, json, datetime
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

# ---------- font ----------
def _fonts():
    css = []
    for w in (500, 700, 800, 900):
        for sub, rng in (("latin", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"),
                         ("latin-ext", "U+0100-02AF,U+0304,U+0308,U+0329,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"),
                         ("vietnamese", "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB")):
            b = base64.b64encode(open(f"{HERE}/fonts/be-vietnam-pro-{sub}-{w}-normal.woff2", "rb").read()).decode()
            css.append(f"@font-face{{font-family:BVP;font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2');unicode-range:{rng}}}")
    return "\n".join(css)
FONTS = _fonts()

# ---------- palettes ----------
P = {
    "navy":   dict(bg="linear-gradient(160deg,#0A4A9A 0%,#003D82 45%,#002A5C 100%)", fg="#FFFFFF", mute="#C9D8EE", ac="#FB8F2C", ac2="#FFD166", card="#FFFFFF", cfg="#0B2A55", cmute="#4A5F80", tint="rgba(251,143,44,.22)", deco="rgba(255,255,255,.06)", pill="#FB8F2C", pillfg="#FFFFFF", dark=True),
    "cream":  dict(bg="#FFF6E8", fg="#0B2A55", mute="#5B6B85", ac="#F26B1D", ac2="#003D82", card="#FFFFFF", cfg="#0B2A55", cmute="#5B6B85", tint="rgba(251,143,44,.28)", deco="rgba(242,107,29,.08)", pill="#003D82", pillfg="#FFFFFF", dark=False, paper=True),
    "mint":   dict(bg="linear-gradient(160deg,#E9FBF4 0%,#D3F4E7 100%)", fg="#0B3B33", mute="#3F6B62", ac="#F26B1D", ac2="#0F9D74", card="#FFFFFF", cfg="#0B3B33", cmute="#4F6F68", tint="rgba(18,184,134,.25)", deco="rgba(15,157,116,.10)", pill="#0F9D74", pillfg="#FFFFFF", dark=False),
    "sunset": dict(bg="linear-gradient(150deg,#FFB347 0%,#FF7A45 50%,#FF4F6D 100%)", fg="#FFFFFF", mute="#FFF0E6", ac="#0B2A55", ac2="#FFF3B0", card="#FFFFFF", cfg="#2A1238", cmute="#6B4A5E", tint="rgba(255,122,69,.25)", deco="rgba(255,255,255,.14)", pill="#0B2A55", pillfg="#FFFFFF", dark=True),
    "grape":  dict(bg="linear-gradient(160deg,#F4EEFF 0%,#E7DCFF 100%)", fg="#2B1A5A", mute="#5E4F86", ac="#F26B1D", ac2="#6F4BFF", card="#FFFFFF", cfg="#2B1A5A", cmute="#5E4F86", tint="rgba(111,75,255,.20)", deco="rgba(111,75,255,.10)", pill="#6F4BFF", pillfg="#FFFFFF", dark=False),
    "sky":    dict(bg="linear-gradient(160deg,#EAF3FF 0%,#D6E8FF 100%)", fg="#0B2A55", mute="#4A5F80", ac="#F26B1D", ac2="#1E6BFF", card="#FFFFFF", cfg="#0B2A55", cmute="#4A5F80", tint="rgba(30,107,255,.18)", deco="rgba(30,107,255,.09)", pill="#1E6BFF", pillfg="#FFFFFF", dark=False, grid=True),
    "ink":    dict(bg="radial-gradient(circle at 80% 10%,#2A2F6E 0%,#121638 55%,#0B0E26 100%)", fg="#FFFFFF", mute="#B9BEE8", ac="#FB8F2C", ac2="#7CF2C8", card="#1C2150", cfg="#FFFFFF", cmute="#B9BEE8", tint="rgba(251,143,44,.30)", deco="rgba(124,242,200,.08)", pill="#FB8F2C", pillfg="#121638", dark=True),
    "lemon":  dict(bg="linear-gradient(160deg,#FFF8CC 0%,#FFE98A 100%)", fg="#0B2A55", mute="#5B5A3A", ac="#E8590C", ac2="#003D82", card="#FFFFFF", cfg="#0B2A55", cmute="#5B6B85", tint="rgba(232,89,12,.20)", deco="rgba(11,42,85,.07)", pill="#0B2A55", pillfg="#FFE98A", dark=False),
    "peach":  dict(bg="linear-gradient(160deg,#FFF1E8 0%,#FFDCC7 100%)", fg="#3A1F12", mute="#7A5444", ac="#E8590C", ac2="#C2410C", card="#FFFFFF", cfg="#3A1F12", cmute="#7A5444", tint="rgba(232,89,12,.20)", deco="rgba(232,89,12,.09)", pill="#C2410C", pillfg="#FFFFFF", dark=False),
    "coral":  dict(bg="linear-gradient(160deg,#FFEEF2 0%,#FFD3DE 100%)", fg="#4A1030", mute="#7E4660", ac="#E8590C", ac2="#E64980", card="#FFFFFF", cfg="#4A1030", cmute="#7E4660", tint="rgba(230,73,128,.20)", deco="rgba(230,73,128,.10)", pill="#E64980", pillfg="#FFFFFF", dark=False),
    "forest": dict(bg="linear-gradient(160deg,#145A43 0%,#0E4434 55%,#0A3127 100%)", fg="#FFFFFF", mute="#C6E6D8", ac="#FFB547", ac2="#7CF2C8", card="#FFFFFF", cfg="#0B3B2E", cmute="#4F6F64", tint="rgba(255,181,71,.30)", deco="rgba(255,255,255,.07)", pill="#FFB547", pillfg="#0B3B2E", dark=True),
    "berry":  dict(bg="linear-gradient(160deg,#5B2A86 0%,#45206A 55%,#2E1450 100%)", fg="#FFFFFF", mute="#DCCBF2", ac="#FFB547", ac2="#FF8FB1", card="#FFFFFF", cfg="#2B1A5A", cmute="#5E4F86", tint="rgba(255,181,71,.30)", deco="rgba(255,255,255,.07)", pill="#FFB547", pillfg="#2E1450", dark=True),
    "ocean":  dict(bg="radial-gradient(circle at 80% 10%,#0E7C86 0%,#0A5A66 50%,#06394A 100%)", fg="#FFFFFF", mute="#C3E8EC", ac="#FFD166", ac2="#7CF2C8", card="#0F4C5C", cfg="#FFFFFF", cmute="#C3E8EC", tint="rgba(255,209,102,.30)", deco="rgba(255,255,255,.07)", pill="#FFD166", pillfg="#06394A", dark=True),
}

# Mỗi series xoay vòng vài bảng màu theo tuần cho đỡ nhàm (anh Tỉnh duyệt 06/12/2026)
ROTATE = {"grammar": ["navy", "forest", "berry"], "vocab": ["mint", "peach", "sky"], "upgrade": ["cream", "coral"],
          "mistake": ["lemon", "coral"], "skill": ["sky", "mint", "peach"], "speaking": ["grape", "peach"],
          "phrase": ["coral", "lemon", "grape"], "writing": ["cream", "sky"], "task1": ["sky", "cream"],
          "quiz": ["ink", "ocean", "berry"]}

def pick_pal(post):
    opts = ROTATE.get(post["series"])
    if not opts:
        return post["pal"]
    import datetime as _d
    return opts[(_d.date.fromisoformat(post["date"]).toordinal() // 7) % len(opts)]

# ---------- text helpers ----------
def rt(s):
    s = html.escape(str(s), quote=False)
    s = re.sub(r"_{3,}", "\x00", s)
    s = re.sub(r"\*\*(.+?)\*\*", r'<mark>\1</mark>', s)
    s = re.sub(r"__(.+?)__", r'<b class="a">\1</b>', s)
    s = re.sub(r"~~(.+?)~~", r'<s>\1</s>', s)
    s = s.replace("\x00", '<span class="blank"></span>')
    s = s.replace("→", ARR)
    return s.replace("\n", "<br>")

ARR = '<svg class="arr" viewBox="0 0 24 16"><path d="M2 8h18M13 2l7 6-7 6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

LOGO = '<svg width="46" height="46" viewBox="0 0 40 40"><rect width="40" height="40" rx="10" fill="#003D82"/><rect x="7" y="8" width="26" height="7" rx="3.5" fill="#FB8F2C"/><rect x="16.5" y="15" width="7" height="18" rx="3.5" fill="#FB8F2C"/></svg>'

BASE = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1080px;overflow:hidden}
body{font-family:BVP,sans-serif;font-weight:500;background:var(--bg);color:var(--fg);position:relative;-webkit-font-smoothing:antialiased;--k:1.18}
.deco{position:absolute;inset:0;pointer-events:none;overflow:hidden}
.top{position:absolute;left:64px;right:64px;top:52px;height:56px;display:flex;align-items:center;justify-content:space-between;z-index:3}
.brand{display:flex;align-items:center;gap:12px;background:#fff;border-radius:40px;padding:5px 22px 5px 5px;font-weight:800;font-size:24px;color:#0B2A55;box-shadow:0 6px 18px rgba(0,0,0,.10)}
.brand span{color:#FB8F2C}
.pg{font-weight:800;font-size:22px;padding:8px 18px;border-radius:30px;background:var(--pill);color:var(--pillfg)}
.bot{position:absolute;left:64px;right:64px;bottom:44px;height:40px;display:flex;align-items:center;justify-content:space-between;font-size:22px;font-weight:700;color:var(--mute);z-index:3}
.swipe{font-weight:800;color:var(--fg);display:flex;align-items:center;gap:10px}
.swipe i{font-style:normal;display:inline-block;background:var(--ac);color:#fff;border-radius:30px;padding:6px 18px}
.main{position:absolute;left:56px;right:56px;top:128px;bottom:96px;display:flex;flex-direction:column;justify-content:center;z-index:2}
.arr{width:.95em;height:.62em;vertical-align:.02em;margin:0 .08em}
.blank{display:inline-block;width:3.6em;border-bottom:3px solid currentColor;margin:0 .15em;vertical-align:-.1em;opacity:.7}
h1,h2{text-wrap:balance}
p,.sub{text-wrap:pretty}
mark{background:linear-gradient(transparent 12%,var(--tint) 12%,var(--tint) 92%,transparent 92%);color:inherit;font-weight:800;padding:0 4px;border-radius:6px;-webkit-box-decoration-break:clone}
b.a{color:var(--ac);font-weight:800}
s{color:#E03131;text-decoration-thickness:4px}
.pill{display:inline-block;align-self:flex-start;background:var(--pill);color:var(--pillfg);font-weight:800;font-size:calc(var(--k)*24px);letter-spacing:.5px;padding:10px 24px;border-radius:40px}
h1{font-weight:900;font-size:calc(var(--k)*84px);line-height:1.1;letter-spacing:-1px;margin-top:26px}
h1 .x, h2 .x{color:var(--ac)}
h2{font-weight:900;font-size:calc(var(--k)*50px);line-height:1.15;letter-spacing:-.5px;margin-top:16px}
.sub{font-size:calc(var(--k)*31px);line-height:1.45;color:var(--mute);font-weight:600;margin-top:24px}
.card{background:var(--card);color:var(--cfg);border-radius:28px;padding:calc(var(--k)*26px) calc(var(--k)*32px);box-shadow:0 14px 36px rgba(10,20,60,.12)}
.cm{color:var(--cmute)}
.gap>*+*{margin-top:calc(var(--k)*18px)}
.ex{font-size:calc(var(--k)*27px);line-height:1.45;font-weight:600;font-style:italic}
.chip{display:inline-block;background:var(--tint);border-radius:14px;padding:4px 14px;margin:6px 8px 0 0;font-weight:700;font-size:calc(var(--k)*25px)}
.sticker{position:absolute;font-size:150px;line-height:1;filter:drop-shadow(0 10px 18px rgba(0,0,0,.18));z-index:1}
"""

def deco(p, kind):
    d = p["deco"]
    out = []
    if p.get("paper"):
        out.append('<div style="position:absolute;inset:0;background-image:repeating-linear-gradient(transparent 0 47px,rgba(11,42,85,.07) 47px 48px)"></div><div style="position:absolute;left:44px;top:0;bottom:0;width:3px;background:rgba(242,107,29,.25)"></div>')
    if p.get("grid"):
        out.append('<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(30,107,255,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(30,107,255,.07) 2px,transparent 2px);background-size:54px 54px"></div>')
    if kind == "cover":
        out.append(f'<div style="position:absolute;right:-180px;bottom:-180px;width:620px;height:620px;border-radius:50%;border:80px solid {d}"></div>')
        out.append(f'<div style="position:absolute;left:-140px;top:-160px;width:420px;height:420px;border-radius:50%;background:{d}"></div>')
    else:
        out.append(f'<div style="position:absolute;right:-120px;top:-120px;width:360px;height:360px;border-radius:50%;background:{d}"></div>')
        out.append(f'<div style="position:absolute;left:-90px;bottom:-90px;width:260px;height:260px;border-radius:50%;border:44px solid {d}"></div>')
    if p["dark"] and kind == "cover":
        out.append('<div style="position:absolute;left:0;right:0;top:0;height:14px;background:#FB8F2C"></div>')
    return '<div class="deco">' + "".join(out) + "</div>"

# ---------- slide types ----------
def s_cover(s, p):
    emo = f'<div style="font-size:calc(var(--k)*120px);line-height:1;filter:drop-shadow(0 10px 18px rgba(0,0,0,.18))">{s["emoji"]}</div>' if s.get("emoji") else ""
    sub = f'<div class="sub">{rt(s["sub"])}</div>' if s.get("sub") else ""
    tag = "".join(f'<span class="chip" style="background:{"rgba(255,255,255,.16)" if p["dark"] else "rgba(255,255,255,.75)"}">{rt(t)}</span>' for t in s.get("tags", []))
    tag = f'<div style="margin-top:22px">{tag}</div>' if tag else ""
    title = rt(s["title"]).replace("<mark>", '<span class="x">').replace("</mark>", "</span>")
    title = "".join(f'<span style="display:block;white-space:nowrap">{ln}</span>' for ln in title.split("<br>"))
    return f'<div style="display:flex;align-items:flex-end;justify-content:space-between"><div class="pill">{rt(s["pill"])}</div>{emo}</div><h1 style="margin-top:18px">{title}</h1>{sub}{tag}', "cover"

def head(s):
    h = rt(s.get("heading", "")).replace("<mark>", '<span class="x">').replace("</mark>", "</span>")
    pill = f'<div class="pill">{rt(s["pill"])}</div>' if s.get("pill") else ""
    return pill + (f"<h2>{h}</h2>" if h else "")

def s_vocab(s, p):
    items = []
    for it in s["items"]:
        col = "".join(f'<span class="chip">{rt(c)}</span>' for c in it.get("col", []))
        items.append(f'''<div class="card"><div style="display:flex;align-items:baseline;gap:14px;flex-wrap:wrap"><span style="font-weight:900;font-size:calc(var(--k)*40px);color:var(--ac)">{rt(it["w"])}</span>
        <span class="cm" style="font-weight:700;font-size:calc(var(--k)*24px)">{rt(it.get("pos",""))}</span></div>
        <div style="font-weight:800;font-size:calc(var(--k)*29px);margin-top:4px">= {rt(it["vi"])}</div>
        {f'<div style="margin-top:4px">{col}</div>' if col else ""}
        <div class="ex cm" style="margin-top:10px">“{rt(it["ex"])}”</div></div>''')
    return head(s) + f'<div class="gap" style="margin-top:26px">{"".join(items)}</div>', "inner"

def s_compare(s, p):
    rows = []
    for r in s["rows"]:
        lab = f'<div style="font-weight:800;font-size:calc(var(--k)*26px);color:var(--ac);margin-bottom:8px">{rt(r["label"])}</div>' if r.get("label") else ""
        note = f'<div class="cm" style="font-size:calc(var(--k)*25px);line-height:1.45;margin-top:12px;font-weight:600">💡 {rt(r["note"])}</div>' if r.get("note") else ""
        rows.append(f'''<div class="card">{lab}
        <div style="display:flex;gap:14px;font-size:calc(var(--k)*29px);line-height:1.42;font-weight:600"><span>❌</span><span style="color:#C92A2A">{rt(r["bad"])}</span></div>
        <div style="display:flex;gap:14px;font-size:calc(var(--k)*29px);line-height:1.42;font-weight:700;margin-top:10px"><span>✅</span><span>{rt(r["good"])}</span></div>{note}</div>''')
    return head(s) + f'<div class="gap" style="margin-top:26px">{"".join(rows)}</div>', "inner"

def s_ladder(s, p):
    cols = ["#94A3B8", "#FFB547", "#FB8F2C", "#12B886"]
    steps = []
    n = len(s["steps"])
    for i, st in enumerate(s["steps"]):
        c = cols[min(i + (4 - n), 3)]
        why = f'<div class="cm" style="font-size:calc(var(--k)*24px);margin-top:8px;font-weight:600">→ {rt(st["why"])}</div>' if st.get("why") else ""
        steps.append(f'''<div class="card" style="display:flex;gap:22px;align-items:flex-start;padding-left:24px">
        <div style="flex:none;min-width:118px;text-align:center;background:{c};color:#fff;font-weight:900;border-radius:18px;padding:10px 0;font-size:calc(var(--k)*25px);line-height:1.1">BAND<br><span style="font-size:calc(var(--k)*38px)">{st["band"]}</span></div>
        <div style="flex:1"><div style="font-size:calc(var(--k)*28px);line-height:1.42;font-weight:600">{rt(st["text"])}</div>{why}</div></div>''')
    ctx = f'<div class="sub" style="margin-top:12px">{rt(s["context"])}</div>' if s.get("context") else ""
    return head(s) + ctx + f'<div class="gap" style="margin-top:24px">{"".join(steps)}</div>', "inner"

def s_text(s, p):
    paras = "".join(f'<p style="margin-top:{0 if i==0 else 18}px">{rt(t)}</p>' for i, t in enumerate(s["paras"]))
    label = f'<div style="font-weight:800;font-size:calc(var(--k)*24px);color:var(--ac);letter-spacing:.5px;margin-bottom:12px">{rt(s["label"])}</div>' if s.get("label") else ""
    notes = ""
    if s.get("notes"):
        notes = '<div style="margin-top:20px">' + "".join(f'<span class="chip" style="background:{"rgba(255,255,255,.14)" if p["dark"] else "rgba(255,255,255,.8)"}">{rt(n)}</span>' for n in s["notes"]) + "</div>"
    return head(s) + f'<div class="card" style="margin-top:24px;font-size:calc(var(--k)*{s.get("fs",29)}px);line-height:1.55;font-weight:600">{label}{paras}</div>{notes}', "inner"

def s_list(s, p):
    items = []
    for i, it in enumerate(s["items"], 1):
        num = it.get("n", str(i))
        d = f'<div class="cm" style="font-size:calc(var(--k)*25px);line-height:1.45;margin-top:6px;font-weight:600">{rt(it["d"])}</div>' if it.get("d") else ""
        items.append(f'''<div class="card" style="display:flex;gap:20px;align-items:flex-start;padding:calc(var(--k)*20px) calc(var(--k)*28px)">
        <div style="flex:none;width:54px;height:54px;border-radius:16px;background:var(--ac);color:#fff;font-weight:900;font-size:28px;display:flex;align-items:center;justify-content:center">{rt(num)}</div>
        <div style="flex:1"><div style="font-size:calc(var(--k)*29px);line-height:1.4;font-weight:800">{rt(it["t"])}</div>{d}</div></div>''')
    return head(s) + f'<div class="gap" style="margin-top:24px">{"".join(items)}</div>', "inner"

def s_quiz(s, p):
    qs = []
    mm = re.search(r"CÂU\s*(\d+)", s.get("pill", ""))
    st = s.get("start") or (int(mm.group(1)) if mm else 1)
    for i, q in enumerate(s["qs"], st):
        if isinstance(q, str):
            q = {"q": q}
        opts = ""
        if q.get("opts"):
            opts = '<div style="margin-top:8px">' + "".join(f'<span class="chip">{"ABCD"[j]}. {rt(o)}</span>' for j, o in enumerate(q["opts"])) + "</div>"
        qs.append(f'<div style="font-size:calc(var(--k)*28px);line-height:1.45;font-weight:600;padding:calc(var(--k)*12px) 0;border-bottom:2px dashed rgba(120,130,160,.25)"><b style="color:var(--ac);font-weight:900">{i}.</b> {rt(q["q"])}{opts}</div>')
    ins = f'<div class="sub" style="margin-top:10px">{rt(s["instr"])}</div>' if s.get("instr") else ""
    cta = f'<div style="margin-top:22px;background:var(--ac);color:#fff;border-radius:22px;padding:18px 26px;font-weight:800;font-size:calc(var(--k)*27px)">👇 {rt(s["cta"])}</div>' if s.get("cta") else ""
    return head(s) + ins + f'<div class="card" style="margin-top:20px">{"".join(qs)}</div>{cta}', "inner"

def s_cue(s, p):
    bl = "".join(f'<li style="margin-top:8px">{rt(b)}</li>' for b in s["bullets"])
    tip = f'<div class="sub" style="margin-top:22px">💡 {rt(s["tip"])}</div>' if s.get("tip") else ""
    return head(s) + f'''<div class="card" style="margin-top:24px;border:4px dashed var(--ac);font-size:calc(var(--k)*30px);line-height:1.45">
    <div style="font-weight:900;font-size:calc(var(--k)*34px)">{rt(s["topic"])}</div><div class="cm" style="margin-top:12px;font-weight:700">You should say:</div>
    <ul style="padding-left:34px;font-weight:600">{bl}</ul></div>{tip}''', "inner"

def s_table(s, p):
    hdr = "".join(f'<th>{rt(h)}</th>' for h in s["cols"])
    rows = "".join("<tr>" + "".join(f"<td>{rt(c)}</td>" for c in r) + "</tr>" for r in s["rows"])
    css = f'<style>table{{width:100%;border-collapse:separate;border-spacing:0;font-size:calc(var(--k)*27px);line-height:1.38}}th{{background:{"#003D82" if not p["dark"] else "var(--ac)"};color:#fff;text-align:left;padding:14px 18px;font-weight:800}}th:first-child{{border-top-left-radius:18px}}th:last-child{{border-top-right-radius:18px}}td{{padding:14px 18px;border-bottom:2px solid rgba(120,130,160,.18);font-weight:600;vertical-align:top}}td:first-child{{font-weight:800}}</style>'
    return css + head(s) + f'<div class="card" style="margin-top:24px;padding:0;overflow:hidden"><table><tr>{hdr}</tr>{rows}</table></div>' + (f'<div class="sub" style="margin-top:20px">💡 {rt(s["tip"])}</div>' if s.get("tip") else ""), "inner"

def s_chart(s, p):
    """kind bar|line; labels; series:[{name,vals,color}]; unit"""
    W, H, L, B, T = 900, 430, 70, 50, 20
    allv = [v for se in s["series"] for v in se["vals"]]
    mx = s.get("max") or (max(allv) * 1.15)
    n = len(s["labels"])
    out = [f'<svg width="{W}" height="{H+B+T}" viewBox="0 0 {W} {H+B+T}" style="font-family:BVP;font-weight:700">']
    for i in range(5):
        y = T + H - H * i / 4
        out.append(f'<line x1="{L}" x2="{W}" y1="{y}" y2="{y}" stroke="rgba(120,130,160,.25)" stroke-width="2"/><text x="{L-12}" y="{y+8}" text-anchor="end" font-size="26" fill="#5B6B85">{round(mx*i/4)}{s.get("unit","")}</text>')
    cols = ["#003D82", "#FB8F2C", "#12B886", "#6F4BFF"]
    if s["kind"] == "bar":
        gw = (W - L) / n; ns = len(s["series"]); bw = gw * 0.7 / ns
        for i, lab in enumerate(s["labels"]):
            for j, se in enumerate(s["series"]):
                v = se["vals"][i]; h = H * v / mx; x = L + gw * i + gw * 0.15 + bw * j
                out.append(f'<rect x="{x}" y="{T+H-h}" width="{bw-6}" height="{h}" rx="8" fill="{se.get("color",cols[j])}"/>')
            out.append(f'<text x="{L+gw*i+gw/2}" y="{T+H+38}" text-anchor="middle" font-size="27" fill="#0B2A55">{html.escape(lab)}</text>')
    else:
        gw = (W - L - 90) / (n - 1)
        for i, lab in enumerate(s["labels"]):
            out.append(f'<text x="{L+45+gw*i}" y="{T+H+38}" text-anchor="middle" font-size="27" fill="#0B2A55">{html.escape(lab)}</text>')
        for j, se in enumerate(s["series"]):
            pts = " ".join(f"{L+45+gw*i},{T+H-H*v/mx}" for i, v in enumerate(se["vals"]))
            c = se.get("color", cols[j])
            out.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')
            for i, v in enumerate(se["vals"]):
                out.append(f'<circle cx="{L+45+gw*i}" cy="{T+H-H*v/mx}" r="9" fill="#fff" stroke="{c}" stroke-width="5"/>')
    out.append("</svg>")
    leg = "".join(f'<span style="display:inline-flex;align-items:center;gap:8px;margin-right:24px;font-weight:700;font-size:27px"><i style="width:22px;height:22px;border-radius:6px;background:{se.get("color",cols[j])}"></i>{html.escape(se["name"])}</span>' for j, se in enumerate(s["series"]))
    title = f'<div style="font-weight:800;font-size:calc(var(--k)*27px);margin-bottom:12px">{rt(s["title"])}</div>' if s.get("title") else ""
    note = f'<div class="cm" style="font-size:20px;margin-top:6px;font-weight:600">{rt(s.get("source","Số liệu minh hoạ"))}</div>'
    return head(s) + f'<div class="card" style="margin-top:22px">{title}<div>{leg}</div><div style="margin-top:10px">{"".join(out)}</div>{note}</div>', "inner"

def s_cta(s, p):
    st = f'<div style="font-size:120px;line-height:1">{s.get("emoji","📌")}</div>'
    box = f'<div class="card" style="margin-top:28px;font-size:calc(var(--k)*30px);line-height:1.5;font-weight:600">{rt(s["box"])}</div>' if s.get("box") else ""
    return st + head(s) + (f'<div class="sub">{rt(s["sub"])}</div>' if s.get("sub") else "") + box, "inner"

TYPES = dict(cover=s_cover, vocab=s_vocab, compare=s_compare, ladder=s_ladder, text=s_text, list=s_list,
             quiz=s_quiz, cue=s_cue, table=s_table, chart=s_chart, cta=s_cta)

def page(slide, pal, i, n):
    p = P[pal]
    body, kind = TYPES[slide["type"]](slide, p)
    var = ";".join(f"--{k}:{v}" for k, v in p.items() if isinstance(v, str))
    swipe = f'<span class="swipe">Lướt xem <i>{ARR}</i></span>' if i == 1 else '<span>Sincere • Simple • Smart</span>'
    save = '<span>🔖 Lưu lại để ôn</span>' if i == 1 else f'<span>{"Lướt tiếp " + ARR if i < n else "🔖 Lưu bài để ôn lại"}</span>'
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}{BASE}:root{{{var}}}</style></head>
<body>{deco(p, kind)}
<div class="top"><div class="brand">{LOGO}IELTS <span>Ngọc Tỉnh</span></div><div class="pg">{i}/{n}</div></div>
<div class="main" id="m">{body}</div>
<div class="bot">{save}{swipe}</div>
<script>
(function(){{var m=document.getElementById('m'),k=1.18;
function over(){{return m.scrollHeight>m.clientHeight+1||m.scrollWidth>m.clientWidth+1}}
while(over()&&k>0.66){{k-=0.02;document.body.style.setProperty('--k',k.toFixed(2));}}
document.body.dataset.k=k.toFixed(2);document.body.dataset.over=over()?'1':'0';}})();
</script></body></html>'''

def caption_txt(post):
    d = datetime.date.fromisoformat(post["date"])
    thu = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật"][d.weekday()]
    out = [f"NGÀY ĐĂNG: {thu} {d.strftime('%d/%m/%Y')} – 11:30 (bài ảnh, 4 ảnh theo thứ tự 1→4)", "",
           "===== CAPTION =====", post["caption"].strip(), "",
           "===== BÌNH LUẬN ĐẦU TIÊN (dán sau khi bài lên) =====", post["comment"].strip(), ""]
    return "\n".join(out)

def render(batch, only=None, outroot=None):
    m = importlib.import_module(batch)
    outroot = outroot or os.path.join(ROOT, "anh-mbs")
    tmp = "/tmp/anhgen"; os.makedirs(tmp, exist_ok=True)
    problems = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1080})
        for post in m.POSTS:
            if only and post["slug"] not in only:
                continue
            d = os.path.join(outroot, post["date"][:7], f'{post["date"]}_{post["slug"]}')
            os.makedirs(d, exist_ok=True)
            if post.get("media"):  # bài tặng PDF: dùng ảnh có sẵn
                import shutil
                for i, src in enumerate(post["media"], 1):
                    shutil.copy(os.path.join(ROOT, src), f"{d}/{i}.png")
            else:
                n = len(post["slides"])
                assert n in (2, 4), post["slug"]
                for i, s in enumerate(post["slides"], 1):
                    f = f"{tmp}/{post['slug']}-{i}.html"
                    open(f, "w").write(page(s, s.get("pal", pick_pal(post)), i, n))
                    pg.goto("file://" + f); pg.wait_for_timeout(150)
                    k = pg.evaluate("document.body.dataset.k"); ov = pg.evaluate("document.body.dataset.over")
                    if ov == "1":
                        problems.append(f"{post['date']} {post['slug']} ảnh {i}: k={k} over={ov}")
                    pg.screenshot(path=f"{d}/{i}.png")
            open(f"{d}/caption.txt", "w").write(caption_txt(post))
            print("OK", post["date"], post["slug"], flush=True)
        b.close()
    for x in problems:
        print("CHECK", x)
    return problems

if __name__ == "__main__":
    a = sys.argv[1:]
    only = None; out = None
    if "--only" in a:
        only = a[a.index("--only") + 1].split(",");
    if "--out" in a:
        out = a[a.index("--out") + 1]
    render(a[0], only, out)
