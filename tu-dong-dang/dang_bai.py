"""Tự động lên lịch bài Fanpage IELTS Ngọc Tỉnh qua Facebook Graph API (miễn phí).

Chạy bởi GitHub Actions (.github/workflows/dang-fanpage.yml):
  python3 tu-dong-dang/dang_bai.py len-lich      # sáng sớm: hẹn giờ bài ảnh 11:30 + Reel 19:00 của hôm nay
  python3 tu-dong-dang/dang_bai.py binh-luan     # sau giờ đăng: thêm bình luận đầu tiên cho bài đã lên
  python3 tu-dong-dang/dang_bai.py kiem-tra      # chỉ kiểm tra token & quyền, không đăng gì

Biến môi trường (GitHub → Settings → Secrets and variables → Actions):
  FB_PAGE_ID, FB_PAGE_TOKEN      (bắt buộc, secret)
  BAT_DAU  (variable, tuỳ chọn)  ngày bắt đầu tự đăng, mặc định 2026-12-14
  CHI_ANH  (variable, tuỳ chọn)  "1" = chỉ tự đăng bài ảnh, anh tự đăng Reel
  NGAY     (tuỳ chọn)            ép chạy cho một ngày YYYY-MM-DD (thử nghiệm)
  DRY_RUN  (tuỳ chọn)            "1" = chỉ in ra, không gọi API ghi
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.parse
import urllib.request

API = "https://graph.facebook.com/v23.0"
RAW = "https://raw.githubusercontent.com/lengoctinh9405-hue/ieltsngoctinh-social-/main/"
HERE = os.path.dirname(os.path.abspath(__file__))
VN = dt.timezone(dt.timedelta(hours=7))
STATE = os.path.join(HERE, "da-dang.json")

PAGE = os.environ.get("FB_PAGE_ID", "").strip()
TOKEN = os.environ.get("FB_PAGE_TOKEN", "").strip()
DRY = os.environ.get("DRY_RUN") == "1"
CHI_ANH = os.environ.get("CHI_ANH") == "1"
BAT_DAU = os.environ.get("BAT_DAU") or "2026-12-14"


def call(path, params=None, method="POST", url=None, headers=None):
    params = dict(params or {})
    target = url or f"{API}/{path}"
    if url is None:
        params["access_token"] = TOKEN
    data = urllib.parse.urlencode(params).encode()
    if method == "GET":
        target += "?" + data.decode()
        data = None
    req = urllib.request.Request(target, data=data, method=method, headers=headers or {})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read().decode() or "{}")
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace")
            if e.code >= 500 and attempt < 2:
                time.sleep(10)
                continue
            raise SystemExit(f"LỖI Facebook API {e.code} tại {path or target}: {body}")
        except urllib.error.URLError:
            if attempt < 2:
                time.sleep(10)
                continue
            raise


def load(p, default):
    try:
        return json.load(open(p))
    except FileNotFoundError:
        return default


def save_state(s):
    json.dump(s, open(STATE, "w"), ensure_ascii=False, indent=1)


def ts(day, hh, mm):
    return int(dt.datetime(day.year, day.month, day.day, hh, mm, tzinfo=VN).timestamp())


def len_lich_anh(day, item, st):
    """4 ảnh -> 1 bài nhiều ảnh, hẹn 11:30."""
    ids = []
    for p in item["anh"]:
        if DRY:
            ids.append("dry")
            continue
        r = call(f"{PAGE}/photos", {"url": RAW + p, "published": "false", "temporary": "true"})
        ids.append(r["id"])
    params = {"message": item["caption"], "published": "false", "scheduled_publish_time": ts(day, 11, 30)}
    for i, fid in enumerate(ids):
        params[f"attached_media[{i}]"] = json.dumps({"media_fbid": fid})
    if DRY:
        print("  [thử] bài ảnh:", item["tieu_de"])
        return
    r = call(f"{PAGE}/feed", params)
    st["anh"] = {"post_id": r["id"], "luc": ts(day, 11, 30), "da_binh_luan": False}
    print("  ✓ đã hẹn bài ảnh 11:30:", item["tieu_de"], r["id"])


def len_lich_reel(day, item, st):
    """Reel: start -> upload bằng link -> finish (SCHEDULED 19:00)."""
    if DRY:
        print("  [thử] Reel:", item["tieu_de"])
        return
    r = call(f"{PAGE}/video_reels", {"upload_phase": "start"})
    vid = r["video_id"]
    call(None, url=f"https://rupload.facebook.com/video-upload/v23.0/{vid}",
         headers={"Authorization": f"OAuth {TOKEN}", "file_url": RAW + item["video"]})
    call(f"{PAGE}/video_reels", {"upload_phase": "finish", "video_id": vid, "video_state": "SCHEDULED",
                                 "scheduled_publish_time": ts(day, 19, 0), "description": item["caption"]})
    st["reel"] = {"video_id": vid, "luc": ts(day, 19, 0), "da_binh_luan": False}
    print("  ✓ đã hẹn Reel 19:00:", item["tieu_de"], vid)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "tu-dong"
    if not PAGE or not TOKEN:
        raise SystemExit("Thiếu FB_PAGE_ID hoặc FB_PAGE_TOKEN trong GitHub Secrets.")
    if cmd == "kiem-tra":
        me = call("me", {"fields": "name,id"}, method="GET")
        if str(me.get("id")) == PAGE:
            print("✓ Mã đúng loại Trang (Page) của Fanpage:", me.get("name"), me.get("id"))
        else:
            raise SystemExit(f"✗ Mã đang là mã NGƯỜI DÙNG ({me.get('name')}), không phải mã Trang. "
                             "Cần dán access_token lấy từ truy vấn <ID Fanpage>?fields=access_token vào secret FB_PAGE_TOKEN.")
        return
    me = call("me", {"fields": "id"}, method="GET")
    if str(me.get("id")) != PAGE:
        raise SystemExit("✗ FB_PAGE_TOKEN đang là mã NGƯỜI DÙNG, không phải mã Trang – xem HUONG-DAN-CAI-DAT.md bước 2.")
    lich = load(os.path.join(HERE, "lich.json"), {})
    state = load(STATE, {})
    now = int(time.time())
    today = dt.datetime.now(VN).date()
    loi = []

    # 1) Hẹn giờ trước các bài của hôm nay và 2 ngày tới (GitHub có thể chạy trễ vài giờ,
    #    nên hẹn sớm để không bao giờ lỡ giờ đăng). Bài đã quá giờ thì bỏ qua, không đăng muộn.
    days = [dt.date.fromisoformat(os.environ["NGAY"])] if os.environ.get("NGAY") else [today + dt.timedelta(d) for d in range(3)]
    for day in days:
        key = day.isoformat()
        if key < BAT_DAU or key not in lich:
            continue
        st = state.setdefault(key, {})
        item = lich[key]
        for kind, hh, mm, fn in (("anh", 11, 30, len_lich_anh), ("reel", 19, 0, len_lich_reel)):
            if kind not in item or kind in st or (kind == "reel" and CHI_ANH):
                continue
            if ts(day, hh, mm) < now + 15 * 60:
                print(f"  - bỏ qua {kind} {key}: đã quá giờ hẹn")
                st[kind] = {"bo_qua": True, "luc": ts(day, hh, mm), "da_binh_luan": True}
                save_state(state)
                continue
            try:
                print("Ngày", key)
                fn(day, item[kind], st)
            except SystemExit as e:
                loi.append(f"{key} {kind}: {e}")
            save_state(state)

    # 2) Bình luận đầu tiên cho các bài đã lên.
    for k, st in sorted(state.items()):
        for kind in ("anh", "reel"):
            s = st.get(kind)
            if not s or s.get("da_binh_luan") or now < s["luc"] + 120:
                continue
            target = s.get("post_id") or s.get("video_id")
            msg = lich.get(k, {}).get(kind, {}).get("binh_luan")
            try:
                if msg and not DRY:
                    call(f"{target}/comments", {"message": msg})
                s["da_binh_luan"] = True
                print("  ✓ bình luận đầu tiên:", k, kind)
            except SystemExit as e:
                loi.append(f"{k} {kind} bình luận: {e}")
    save_state(state)
    if loi:
        raise SystemExit("\n".join(loi))


if __name__ == "__main__":
    main()
