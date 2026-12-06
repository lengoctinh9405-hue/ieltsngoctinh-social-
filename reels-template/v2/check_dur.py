"""Kiểm tra batch: python3 v2/check_dur.py <batch_module> – in thời lượng từng Reel (phải 30–42 giây) + kiểm tra cấu trúc."""
import sys, copy, importlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
bad = 0
for b in sys.argv[1:]:
    m = importlib.import_module(b)
    prev = None
    for r in m.REELS:
        rr = copy.deepcopy(r)
        build.expand(rr)
        sec = rr["totalBeats"] * 60 / rr["bpm"]
        flag = "" if 30 <= sec <= 42 else "  <<< NGOÀI 30–42s"
        if prev and prev == r["style"]:
            flag += "  <<< TRÙNG NHẠC NGÀY TRƯỚC"
        prev = r["style"]
        if flag:
            bad += 1
        print(f'{r["date"]} {r["series"]:11s} {r["level"]:11s} {r["style"]:9s} {sec:5.1f}s{flag}')
    print(len(m.REELS), "reels")
print("OK" if bad == 0 else f"{bad} LỖI")
