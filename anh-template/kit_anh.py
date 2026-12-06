"""Hàm dựng dữ liệu bài ảnh."""
import datetime, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "reels-template", "v2"))
import kit  # dùng chung chu kỳ level của Reels

SERIES = {
    "grammar": "Ngữ pháp nâng band", "vocab": "Từ vựng theo chủ đề", "upgrade": "Nâng band từng câu",
    "speaking": "Bài mẫu Speaking", "writing": "Bài mẫu Writing Task 2", "task1": "Bài mẫu Writing Task 1",
    "quiz": "Thử thách / quiz", "skill": "Cách làm dạng bài (Reading/Listening)", "mistake": "Lỗi sai hay gặp",
    "pdf": "Tặng tài liệu PDF", "phrase": "Cụm từ / idioms theo tình huống", "exam": "Hiểu đúng về bài thi",
}
FOOT = "\n\n—\nIELTS Ngọc Tỉnh | Sincere • Simple • Smart\n#IELTS #IELTSNgocTinh #HocIELTS"


def level(date):
    """Level bài ảnh = chu kỳ Reels lệch 2 ngày (để ảnh và Reel cùng ngày khác độ khó)."""
    d = datetime.date.fromisoformat(date) + datetime.timedelta(days=2)
    return kit.level(d.isoformat())


def post(date, slug, series, pal, title, slides, caption, comment, tags=""):
    assert series in SERIES, series
    cap = caption.strip() + FOOT + ((" " + tags.strip()) if tags else "")
    return dict(date=date, slug=slug, series=series, pal=pal, title=title, slides=slides,
                caption=cap, comment=comment.strip(), level=level(date))


def pdf_post(date, kw):
    q = json.load(open(os.path.join(ROOT, "images/2026-12/tai-lieu-chien-luoc/src/posts_dec.json")))
    e = [x for x in q if x["kw"] == kw][0]
    media = [m.split("/main/", 1)[1] for m in e["media"]]
    return dict(date=date, slug=f"tang-pdf-{kw.lower()}", series="pdf", pal="navy",
                title=f"Tặng tài liệu PDF {e['num']} {e['name']} (keyword {kw})", slides=[], media=media,
                caption=e["text"], comment=e["fc"], level="", kw=kw, drive=e["drive"])
