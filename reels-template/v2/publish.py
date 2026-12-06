"""Build + render + kiểm tra + xuất gói đăng tay cho một batch Reels v2.
Dùng: python3 v2/publish.py <module> [id ...]
Mỗi reel cần thêm: date (YYYY-MM-DD), slug, title, level, caption, comment, tags (hashtag thêm).
"""
import datetime, glob, importlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.dirname(ROOT)
sys.path.insert(0, HERE)
import build  # noqa: E402

THU = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật"]
KHUNG = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
HS = (glob.glob("/opt/pw-browsers/**/chrome-headless-shell", recursive=True) + glob.glob("/opt/pw-browsers/**/headless_shell", recursive=True))[0]
SHEETS = os.environ.get("SHEETS", "/tmp/sheets")


def render(r):
    out = os.path.join(ROOT, "out", r["id"] + ".mp4")
    subprocess.run(["npx", "remotion", "render", "src/index.ts", "ReelV2", out, f"--props=v2-data/{r['id']}.json",
                    f"--browser-executable={HS}", "--concurrency=2", "--log=error"], cwd=ROOT, check=True)
    return out


def sheet(r, mp4):
    os.makedirs(SHEETS, exist_ok=True)
    data = json.load(open(os.path.join(ROOT, "v2-data", r["id"] + ".json")))
    spb = 60 / data["bpm"]
    ts = []
    for s in data["scenes"]:
        ts.append((s["start"] + s["beats"] * 0.85) * spb)
    files = []
    for i, t in enumerate(ts):
        f = f"/tmp/sh_{i}.png"
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", mp4, "-frames:v", "1", "-vf", "scale=300:-1", f], check=True)
        files.append(f)
    args = []
    for f in files:
        args += ["-i", f]
    o = os.path.join(SHEETS, r["id"] + ".png")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args, "-filter_complex", f"hstack=inputs={len(files)}", o], check=True)
    return o


def export(r, mp4):
    d = datetime.date.fromisoformat(r["date"])
    vdir = os.path.join(REPO, "videos", d.strftime("%Y-%m"))
    os.makedirs(vdir, exist_ok=True)
    base = f"{r['date']}_reel-{r['slug']}"
    subprocess.run(["cp", mp4, os.path.join(vdir, base + ".mp4")], check=True)
    tags = "#IELTS #IELTSNgocTinh " + r.get("tags", "")
    txt = (f"NGÀY GIỜ ĐĂNG: {THU[d.weekday()]}, {d.strftime('%d/%m/%Y')} 19:00\nTIÊU ĐỀ: {r['title']}\n\nCAPTION:\n{r['caption']}\n\n—\n"
           f"IELTS Ngọc Tỉnh | Sincere • Simple • Smart\n{tags.strip()}\n\nBÌNH LUẬN ĐẦU TIÊN (dán sau khi Reel lên):\n{r['comment']}\n")
    open(os.path.join(vdir, base + ".txt"), "w").write(txt)
    log = os.path.join(REPO, "posts-log.csv")
    rel = f"videos/{d.strftime('%Y-%m')}/{base}.mp4"
    cur = open(log).read()
    if rel not in cur:
        title = r["title"].replace('"', "'")
        line = f'{r["date"]},{KHUNG[d.weekday()]} 19:00 REEL,reel-v2-{r["series"]},"Reel v2: {title} [đăng tay MBS] ({r["level"]})",{rel}\n'
        with open(log, "a") as f:
            if not cur.endswith("\n"):
                f.write("\n")
            f.write(line)


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    only = set(sys.argv[2:])
    for r in mod.REELS:
        if only and r["id"] not in only:
            continue
        done = os.path.join(REPO, "videos", r["date"][:7], f"{r['date']}_reel-{r['slug']}.mp4")
        if os.environ.get("SKIP_DONE") and os.path.exists(done):
            continue
        build.build(r, os.path.join(ROOT, "v2-data"), os.path.join(ROOT, "public", "v2"))
        mp4 = render(r)
        print("sheet:", sheet(r, mp4))
        export(r, mp4)
