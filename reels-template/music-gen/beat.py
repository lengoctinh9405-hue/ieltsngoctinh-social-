"""Beat engine v2 cho Reels IELTS Ngọc Tỉnh – nhạc tự sáng tác bằng code (numpy), KHỚP TIMELINE từng Reel.

Mỗi Reel có một danh sách cảnh (scene) tính bằng PHÁCH (beat). Engine sinh 1 file WAV gồm nhạc + SFX
đã trộn sẵn, sao cho:
  - cảnh "hook" vào ngay bằng impact + full beat (không intro chậm),
  - cảnh "think" (khán giả đoán) hạ nhạc xuống lowpass + tiếng tick đồng hồ,
  - 1–2 phách trước "reveal" có riser + snare roll, đúng phách reveal là DROP (impact + full beat + lead),
  - đoạn cuối khớp với đầu để Reel loop mượt.
Không dùng sample/giai điệu của ai, nên không cần credit.

Dùng: python3 beat.py <timeline.json> <out.wav>
timeline.json: {"bpm":124,"style":"pop","key":"A","mode":"minor","seed":1,
                "sections":[{"start":0,"end":8,"kind":"hook"},...],   # đơn vị: phách
                "sfx":[{"beat":0,"name":"impact"},...]}
"""
import json, sys, math
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
NOTE = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7,
        "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
MAJOR = [0, 2, 4, 5, 7, 9, 11]
MINOR = [0, 2, 3, 5, 7, 8, 10]
PENTA_MAJ = [0, 2, 4, 7, 9]


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lp(x, fc, order=2):
    fc = min(max(fc, 20), SR / 2 - 100)
    return sosfilt(butter(order, fc, "low", fs=SR, output="sos"), x)


def hp(x, fc, order=2):
    return sosfilt(butter(order, fc, "high", fs=SR, output="sos"), x)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], "band", fs=SR, output="sos"), x)


def env_adsr(n, a=0.005, d=0.1, s=0.6, r=0.05):
    t = np.arange(n) / SR
    e = np.ones(n) * s
    na = max(1, int(a * SR))
    nd = max(1, int(d * SR))
    e[:na] = np.linspace(0, 1, na)
    if na + nd < n:
        e[na:na + nd] = np.linspace(1, s, nd)
    else:
        e[na:] = np.linspace(1, s, n - na)
    nr = min(n, max(1, int(r * SR)))
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


rng = np.random.default_rng(0)


def noise(n):
    return rng.uniform(-1, 1, n)


# ---------------- Instruments ----------------
def kick(punch=1.0):
    n = int(0.42 * SR)
    t = np.arange(n) / SR
    f = 48 + 120 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 7.5)
    click = noise(n) * np.exp(-t * 300) * 0.35
    return np.tanh((body + click) * 1.6 * punch) * 0.95


def clap():
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, off in enumerate([0, 0.011, 0.022]):
        i = int(off * SR)
        x[i:] += noise(n - i) * np.exp(-(t[: n - i]) * (60 if k < 2 else 18))
    return bp(x, 900, 5000) * 0.9


def snare():
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.5
    nz = hp(noise(n), 1500) * np.exp(-t * 22)
    return (tone + nz) * 0.8


def hat(open_=False):
    n = int((0.25 if open_ else 0.06) * SR)
    t = np.arange(n) / SR
    return hp(noise(n), 7000, 4) * np.exp(-t * (12 if open_ else 70)) * 0.55


def shaker():
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    e = np.minimum(t / 0.015, 1) * np.exp(-t * 45)
    return hp(noise(n), 5000) * e * 0.35


def rim():
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1700 * t) + 0.5 * np.sin(2 * np.pi * 820 * t)) * np.exp(-t * 90) * 0.5


def sleigh():
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) for f in [5200, 6100, 7300, 8800])
    return x * np.exp(-t * 25) * 0.12 + hp(noise(n), 6000) * np.exp(-t * 30) * 0.2


def saw(f, n, detune=0.0):
    t = np.arange(n) / SR
    ph = (f * (1 + detune) * t + rng.uniform(0, 1)) % 1.0
    return 2 * ph - 1


def supersaw(m, n, voices=7, spread=0.012):
    x = np.zeros(n)
    for v in range(voices):
        d = (v - (voices - 1) / 2) / ((voices - 1) / 2) * spread
        x += saw(hz(m), n, d)
    return x / voices


def chord_pad(notes, n, bright=4000):
    x = sum(supersaw(m, n) for m in notes) / max(1, len(notes))
    return lp(x, bright) * env_adsr(n, 0.01, 0.2, 0.75, 0.08)


def pluck(m, n, bright=3500, decay=9):
    t = np.arange(n) / SR
    x = (saw(hz(m), n) + 0.5 * saw(hz(m), n, 0.006))
    # filter env: đóng nhanh
    x = lp(x, bright) * np.exp(-t * decay)
    return x * np.minimum(t / 0.003, 1)


def ks_pluck(m, n, damp=0.996):  # Karplus-Strong (guitar / đàn tranh)
    p = max(2, int(SR / hz(m)))
    buf = rng.uniform(-1, 1, p)
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = damp * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out


def bell(m, n):  # FM bell / glockenspiel
    t = np.arange(n) / SR
    f = hz(m)
    mod = np.sin(2 * np.pi * f * 3.5 * t) * 2.2 * np.exp(-t * 6)
    return np.sin(2 * np.pi * f * t + mod) * np.exp(-t * 4.5)


def sub(m, n, glide_from=None):
    t = np.arange(n) / SR
    f = np.full(n, hz(m))
    if glide_from is not None:
        g = int(0.06 * SR)
        f[:g] = np.linspace(hz(glide_from), hz(m), g)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.25 * np.sin(2 * ph)
    return np.tanh(x * 1.4) * env_adsr(n, 0.004, 0.15, 0.85, 0.03)


def epiano(m, n):  # Rhodes kiểu FM
    t = np.arange(n) / SR
    f = hz(m)
    mod = np.sin(2 * np.pi * f * t) * 1.1 * np.exp(-t * 5)
    x = np.sin(2 * np.pi * f * t + mod) * np.exp(-t * 2.2)
    return x * np.minimum(t / 0.004, 1)


def marimba(m, n):
    t = np.arange(n) / SR
    f = hz(m)
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 25)
    return x * np.exp(-t * 7) * np.minimum(t / 0.002, 1)


def square(m, n, duty=0.5):
    t = np.arange(n) / SR
    ph = (hz(m) * t) % 1.0
    return lp(np.where(ph < duty, 1.0, -1.0), 6000) * 0.5


def logdrum(m, n):
    t = np.arange(n) / SR
    f = hz(m) * (1 + 0.9 * np.exp(-t * 30))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return np.tanh(x * 2.5) * np.exp(-t * 6) * np.minimum(t / 0.002, 1)


def bass808(m, n):
    t = np.arange(n) / SR
    f = hz(m) * (1 + 0.6 * np.exp(-t * 40))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(np.sin(ph) * 2.2) * np.exp(-t * 1.6) * np.minimum(t / 0.003, 1)


# ---------------- SFX ----------------
def sfx(name):
    if name == "whoosh":
        n = int(0.45 * SR)
        t = np.arange(n) / SR
        x = noise(n)
        out = np.zeros(n)
        seg = 512
        for i in range(0, n, seg):
            c = 400 + 6000 * (i / n) ** 1.5
            out[i:i + seg] = bp(x[i:i + seg] if i else x[:seg], c * 0.6, min(c * 1.6, 18000), 1)
        e = np.sin(np.pi * t / t[-1]) ** 2
        return out * e * 1.4
    if name == "swoosh_down":
        return sfx("whoosh")[::-1]
    if name == "pop":
        n = int(0.12 * SR)
        t = np.arange(n) / SR
        f = 380 + 900 * np.exp(-t * 60)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 38) * 0.9
    if name == "tick":
        n = int(0.05 * SR)
        t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2400 * t) * 0.6 + hp(noise(n), 3000) * 0.5) * np.exp(-t * 160)
    if name == "tock":
        n = int(0.05 * SR)
        t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 1500 * t) * 0.6 + hp(noise(n), 2000) * 0.4) * np.exp(-t * 160)
    if name == "ding":
        n = int(1.2 * SR)
        return (bell(88, n) * 0.55 + bell(95, n) * 0.35) * 0.9
    if name == "correct":  # 2 nốt đi lên
        n = int(0.9 * SR)
        a = bell(84, n) * 0.5
        b = np.zeros(n)
        k = int(0.11 * SR)
        b[k:] = bell(91, n - k) * 0.6
        return a + b
    if name == "buzz":
        n = int(0.42 * SR)
        t = np.arange(n) / SR
        x = np.sign(np.sin(2 * np.pi * 110 * t)) + 0.6 * np.sign(np.sin(2 * np.pi * 116 * t))
        return lp(x, 1800) * env_adsr(n, 0.005, 0.05, 0.9, 0.08) * 0.38
    if name == "impact":
        n = int(1.4 * SR)
        t = np.arange(n) / SR
        f = 35 + 90 * np.exp(-t * 18)
        boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2)
        crash = hp(noise(n), 4000) * np.exp(-t * 3.5) * 0.35
        return np.tanh(boom * 1.8) * 0.9 + crash
    if name == "type":  # 1 phím gõ
        n = int(0.035 * SR)
        t = np.arange(n) / SR
        return bp(noise(n), 1800, 6000) * np.exp(-t * 180) * 0.6
    if name == "typing":  # chuỗi gõ phím ~0.6s
        n = int(0.7 * SR)
        out = np.zeros(n)
        k = sfx("type")
        pos = 0
        while pos < n - len(k):
            out[pos:pos + len(k)] += k * rng.uniform(0.5, 1)
            pos += int(rng.uniform(0.05, 0.1) * SR)
        return out
    if name == "send":  # tin nhắn gửi đi
        n = int(0.18 * SR)
        t = np.arange(n) / SR
        f = 600 + 900 * t / t[-1]
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18) * 0.6
    if name == "stamp":
        n = int(0.5 * SR)
        t = np.arange(n) / SR
        th = np.sin(2 * np.pi * (60 + 80 * np.exp(-t * 30)) * t) * np.exp(-t * 14)
        return np.tanh(th * 2) * 0.8 + lp(noise(n), 2500) * np.exp(-t * 25) * 0.5
    if name == "sparkle":
        n = int(1.0 * SR)
        out = np.zeros(n)
        for i, m in enumerate([96, 100, 103, 108]):
            k = int(i * 0.06 * SR)
            out[k:] += bell(m, n - k) * 0.25
        return out
    if name == "draw":  # bút vẽ biểu đồ
        n = int(1.2 * SR)
        t = np.arange(n) / SR
        return bp(noise(n), 2500, 7000) * (0.25 + 0.15 * np.sin(2 * np.pi * 9 * t)) * 0.5
    if name == "boing":
        n = int(0.35 * SR)
        t = np.arange(n) / SR
        f = 220 + 160 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 6)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 0.6
    if name == "squeak":  # tiếng "bed squeak" đặc trưng jersey club
        n = int(0.12 * SR)
        t = np.arange(n) / SR
        f = 1800 + 900 * np.sin(np.pi * t / t[-1])
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / t[-1]) * 0.5
    if name == "flip":  # lật ô chữ (Wordle)
        n = int(0.09 * SR)
        t = np.arange(n) / SR
        return (bp(noise(n), 1200, 4000) * np.exp(-t * 60) + np.sin(2 * np.pi * 900 * t) * np.exp(-t * 50) * 0.4) * 0.8
    if name == "spin":  # vòng quay
        n = int(2.0 * SR)
        out = np.zeros(n)
        k = sfx("tick")
        tt = 0.0
        gap = 0.05
        while int(tt * SR) < n - len(k):
            i = int(tt * SR)
            out[i:i + len(k)] += k * 0.8
            tt += gap
            gap *= 1.12
        return out
    if name == "whip":  # chuyển cảnh nhanh
        n = int(0.22 * SR)
        t = np.arange(n) / SR
        return bp(noise(n), 2000, 9000) * np.sin(np.pi * t / t[-1]) ** 3 * 1.2
    if name == "firework":
        n = int(1.5 * SR)
        t = np.arange(n) / SR
        boom = np.sin(2 * np.pi * (50 + 60 * np.exp(-t * 10)) * t) * np.exp(-t * 6)
        crackle = hp(noise(n), 3000) * (rng.random(n) > 0.985) * np.exp(-(t - 0.2).clip(0) * 3) * 2
        return boom * 0.7 + crackle * 0.5
    raise ValueError(name)


# ---------------- Styles ----------------
STYLES = {
    # tên: drums pattern, nhạc cụ chính, tiến trình (bậc trong thang âm), bass kiểu
    "pop":    dict(drums="four", lead="pluck", chords="saw", prog=[5, 3, 0, 4], mode="minor", bass="sub"),
    "dance":  dict(drums="four", lead="pluck", chords="saw", prog=[0, 4, 5, 3], mode="major", bass="sub"),
    "latin":  dict(drums="dembow", lead="ks", chords="ks", prog=[0, 5, 3, 4], mode="minor", bass="808"),
    "trap":   dict(drums="trap", lead="bell", chords="saw", prog=[0, 5, 2, 6], mode="minor", bass="808"),
    "funk":   dict(drums="funk", lead="pluck", chords="stab", prog=[1, 4, 0, 0], mode="major", bass="sub"),
    "xmas":   dict(drums="four", lead="bell", chords="saw", prog=[0, 3, 4, 0], mode="major", bass="sub", sleigh=True),
    "tet":    dict(drums="dembow", lead="ks_penta", chords="ks", prog=[0, 5, 3, 4], mode="major", bass="808"),
    "future": dict(drums="half", lead="bell", chords="wobble", prog=[3, 4, 2, 5], mode="major", bass="sub"),
    "house":  dict(drums="house", lead="pluck", chords="epiano", prog=[1, 4, 0, 5], mode="minor", bass="offsub"),
    "afro":   dict(drums="afro", lead="marimba", chords="marimba", prog=[0, 3, 4, 3], mode="major", bass="log"),
    "chip":   dict(drums="chip", lead="square", chords="square", prog=[0, 5, 3, 4], mode="major", bass="sub"),
    # --- đợt 2 (02/2027): thể loại đang hot với Gen Z ---
    "jersey":    dict(drums="jersey", lead="pluck", chords="saw", prog=[5, 3, 0, 4], mode="minor", bass="808", squeak=True),
    "amapiano":  dict(drums="amapiano", lead="marimba", chords="epiano", prog=[1, 4, 0, 5], mode="minor", bass="log"),
    "kpop":      dict(drums="four", lead="pluck", chords="brass", prog=[0, 4, 5, 3], mode="major", bass="octave"),
    "disco":     dict(drums="disco", lead="bell", chords="strings", prog=[1, 4, 0, 5], mode="minor", bass="octave"),
    "citypop":   dict(drums="funk", lead="marimba", chords="epiano", prog=[3, 4, 2, 5], mode="major", bass="slap"),
    "synthwave": dict(drums="synthwave", lead="square", chords="arp16", prog=[5, 3, 0, 4], mode="minor", bass="octave"),
}


def build_chord(root, mode, degree):
    sc = MAJOR if mode == "major" else MINOR
    tones = [sc[(degree + k) % 7] + 12 * ((degree + k) // 7) for k in (0, 2, 4, 6)]
    return [root + t for t in tones]


def render(spec):
    bpm = spec["bpm"]
    st = STYLES[spec.get("style", "pop")]
    mode = spec.get("mode", st["mode"])
    root = 57 + NOTE[spec.get("key", "A")] - 9  # quanh A3
    if root > 59:
        root -= 12
    spb = 60.0 / bpm
    sections = spec["sections"]
    total_beats = max(s["end"] for s in sections)
    N = int((total_beats * spb + 2.0) * SR)
    seed = spec.get("seed", 1)
    global rng
    rng = np.random.default_rng(seed)

    bus = {k: np.zeros(N) for k in ["drum", "bass", "chord", "lead", "fx"]}
    kick_times = []

    def at(beat):
        return int(beat * spb * SR)

    def put(name, x, beat, g=1.0):
        i = at(beat)
        if i >= N:
            return
        j = min(N, i + len(x))
        bus[name][i:j] += x[: j - i] * g

    def kind_at(beat):
        for s in sections:
            if s["start"] <= beat < s["end"]:
                return s["kind"]
        return "outro"

    def sec_at(beat):
        for s in sections:
            if s["start"] <= beat < s["end"]:
                return s
        return sections[-1]

    K, CL, SN, HC, HO, SH, RM = kick(), clap(), snare(), hat(), hat(True), shaker(), rim()
    SL = sleigh()

    # ---- drums (theo từng 1/4 phách) ----
    steps = int(total_beats * 4)
    for s16 in range(steps):
        b = s16 / 4
        kd = kind_at(b)
        pos = s16 % 16  # trong 1 ô nhịp 4/4
        if kd in ("think",):
            # chỉ tick nhẹ khi khán giả đoán – để SFX tick nghe rõ
            continue
        light = kd in ("groove", "calm")
        build = kd == "build"
        dp = st["drums"]
        if build:
            sec = sec_at(b)
            prog = (b - sec["start"]) / max(0.25, sec["end"] - sec["start"])
            # snare roll tăng dần mật độ
            div = 4 if prog < 0.5 else (8 if prog < 0.8 else 16)
            if s16 % (16 // div if div < 16 else 1) == 0:
                put("drum", SN, b, 0.35 + 0.55 * prog)
            if pos % 4 == 0 and prog < 0.75:
                put("drum", K, b, 0.8)
                kick_times.append(b)
            continue
        if dp == "four":
            if pos % 4 == 0:
                put("drum", K, b, 1.0); kick_times.append(b)
            if pos in (4, 12):
                put("drum", CL, b, 0.75 if not light else 0.5)
            if pos % 4 == 2:
                put("drum", HO if not light else HC, b, 0.5)
            if not light and pos % 2 == 1:
                put("drum", SH, b, 0.6)
        elif dp == "dembow":
            if pos in (0, 8):
                put("drum", K, b, 1.0); kick_times.append(b)
            if pos in (3, 6, 11, 14):
                put("drum", SN if not light else RM, b, 0.55)
            if pos % 2 == 0:
                put("drum", HC, b, 0.35 if pos % 4 else 0.5)
            if not light and pos in (4, 12):
                put("drum", CL, b, 0.35)
        elif dp == "trap":
            if pos in (0, 7, 10):
                put("drum", K, b, 1.0); kick_times.append(b)
            if pos in (8,):
                put("drum", CL, b, 0.85); put("drum", SN, b, 0.4)
            # hats 1/8 + cuộn 1/32 ở cuối ô nhịp
            if pos % 2 == 0:
                put("drum", HC, b, 0.5)
            if not light and pos == 14:
                for r in range(4):
                    put("drum", HC, b + r / 8, 0.25 + r * 0.08)
        elif dp == "funk":
            if pos in (0, 7, 10):
                put("drum", K, b, 1.0); kick_times.append(b)
            if pos in (4, 12):
                put("drum", SN, b, 0.8)
            if pos == 15:
                put("drum", SN, b, 0.25)
            put("drum", HO if pos == 14 else HC, b, 0.42 if pos % 2 == 0 else 0.25)
        elif dp == "house":
            if pos % 4 == 0:
                put("drum", K, b, 1.0); kick_times.append(b)
            if pos in (4, 12):
                put("drum", CL, b, 0.7)
            if pos % 4 == 2:
                put("drum", HO, b, 0.55 if not light else 0.3)
            if not light and pos % 2 == 1:
                put("drum", HC, b, 0.3)
        elif dp == "afro":
            if pos in (0, 6, 8):
                put("drum", K, b, 0.95); kick_times.append(b)
            if pos in (0, 3, 6, 10, 12):  # clave 3-2
                put("drum", RM, b, 0.45)
            put("drum", SH, b, 0.5 if pos % 4 == 2 else 0.3)
            if not light and pos in (4, 12):
                put("drum", CL, b, 0.4)
        elif dp == "jersey":
            if pos in (0, 3, 6, 8, 10, 13):
                put("drum", K, b, 0.95); kick_times.append(b)
            if pos in (4, 12):
                put("drum", CL, b, 0.8)
            if pos % 2 == 0:
                put("drum", HC, b, 0.35)
            if not light and st.get("squeak") and pos in (6, 14):
                put("drum", sfx("squeak"), b, 0.35)
        elif dp == "amapiano":
            if pos % 4 == 0:
                put("drum", K, b, 0.7); kick_times.append(b)
            put("drum", SH, b, 0.45 if pos % 2 else 0.25)
            if pos in (2, 6, 10, 14):
                put("drum", RM, b, 0.4)
            if not light and pos == 12:
                put("drum", CL, b, 0.5)
        elif dp == "disco":
            if pos % 4 == 0:
                put("drum", K, b, 1.0); kick_times.append(b)
            if pos in (4, 12):
                put("drum", CL, b, 0.7); put("drum", SN, b, 0.3)
            if pos % 4 == 2:
                put("drum", HO, b, 0.6)
            elif not light:
                put("drum", HC, b, 0.3)
        elif dp == "synthwave":
            if pos in (0, 8, 10):
                put("drum", K, b, 1.0); kick_times.append(b)
            if pos in (4, 12):
                put("drum", SN, b, 0.95); put("drum", CL, b, 0.5)
            if pos % 2 == 0:
                put("drum", HC, b, 0.3)
        elif dp == "chip":
            if pos in (0, 8, 10):
                put("drum", K, b, 0.9); kick_times.append(b)
            if pos in (4, 12):
                put("drum", SN, b, 0.7)
            if pos % 2 == 0:
                put("drum", HC, b, 0.35)
        elif dp == "half":
            if pos in (0, 10):
                put("drum", K, b, 1.0); kick_times.append(b)
            if pos == 8:
                put("drum", CL, b, 0.85); put("drum", SN, b, 0.45)
            if pos % 2 == 0:
                put("drum", HC, b, 0.4)
            if not light and pos % 4 == 3:
                put("drum", SH, b, 0.5)
        if st.get("sleigh") and pos % 2 == 0 and not light:
            put("drum", SL, b, 0.8 if pos % 4 == 0 else 0.5)

    # ---- harmony / bass / lead theo từng ô nhịp ----
    prog = st["prog"]
    bars = int(math.ceil(total_beats / 4))
    motif_rng = np.random.default_rng(seed + 7)
    sc = MAJOR if mode == "major" else MINOR
    # motif 2 ô nhịp: nhịp điệu + bậc âm (dựa trên hợp âm)
    rhythm_bank = [
        [0, 0.75, 1.5, 2, 2.75, 3.5], [0, 0.5, 1, 1.75, 2.5, 3], [0, 1, 1.5, 2.5, 3, 3.5],
        [0.5, 1, 1.75, 2.5, 3.25], [0, 0.75, 1.5, 2.25, 3, 3.5],
    ]
    motif = []
    for half in range(2):
        rh = rhythm_bank[motif_rng.integers(len(rhythm_bank))]
        for r in rh:
            motif.append((half * 4 + r, int(motif_rng.choice([0, 2, 4, 4, 2, 7, 5, 9]))))
    for bar in range(bars):
        b0 = bar * 4
        kd = kind_at(b0)
        deg = prog[bar % len(prog)]
        ch = build_chord(root, mode, deg)
        bass_root = ch[0] - 24
        while bass_root < 31:
            bass_root += 12
        bar_len = 4 * spb
        n_bar = int(bar_len * SR)
        think = kd == "think"
        light = kd in ("groove", "calm")
        bright = 900 if think else (2200 if light else 5200)
        if kd == "build":
            sec = sec_at(b0)
            p = (b0 - sec["start"]) / max(1, sec["end"] - sec["start"])
            bright = 1200 + 5000 * p
        # chords
        cs = st["chords"]
        if cs in ("saw", "wobble"):
            x = chord_pad([m + 12 for m in ch[:3]], n_bar, bright)
            if cs == "wobble" and not think:
                t = np.arange(n_bar) / SR
                x *= 0.6 + 0.4 * np.abs(np.sin(np.pi * t / (spb / 2)))
            put("chord", x, b0, 0.55 if not think else 0.4)
        elif cs == "stab":
            for off in ([0.5, 1.5, 2.75, 3.5] if not think else [0]):
                y = chord_pad([m + 12 for m in ch[:3]], int(0.18 * SR), bright) * env_adsr(int(0.18 * SR), 0.003, 0.05, 0.6, 0.05)
                put("chord", y, b0 + off, 0.75)
        elif cs == "epiano":
            offs = [0.5, 1.5, 2.5, 3.5] if not think else [0]
            for off in offs:
                for m in ch:
                    put("chord", lp(epiano(m + 12, int(0.9 * SR)), bright + 1500), b0 + off, 0.22)
        elif cs == "marimba":
            arp = [0, 1, 2, 1, 2, 0, 1, 2] if not think else [0, 2]
            for i, k in enumerate(arp):
                put("chord", marimba(ch[k] + 12, int(0.5 * SR)), b0 + i * (4 / len(arp)), 0.35)
        elif cs == "brass":
            offs = [0, 0.75, 1.5, 3, 3.5] if not think else [0]
            for off in offs:
                y = chord_pad([m + 12 for m in ch[:3]], int(0.2 * SR), bright + 2500) * env_adsr(int(0.2 * SR), 0.004, 0.06, 0.5, 0.05)
                put("chord", y, b0 + off, 0.8)
        elif cs == "strings":
            n2 = n_bar
            y = chord_pad([m + 12 for m in ch[:3]], n2, bright) * np.minimum(np.arange(n2) / (0.35 * SR), 1)
            put("chord", y, b0, 0.5)
        elif cs == "arp16":
            seq = [0, 1, 2, 1, 2, 3, 2, 1] if not think else [0]
            step = 0.25 if not think else 4
            for i in range(int(4 / step)):
                m = ch[seq[i % len(seq)] % len(ch)] + 12
                y = lp(saw(hz(m), int(0.18 * SR)), bright) * env_adsr(int(0.18 * SR), 0.002, 0.08, 0.3, 0.04)
                put("chord", y, b0 + i * step, 0.3)
        elif cs == "square":
            arp = [0, 1, 2, 3, 2, 1, 0, 1] if not think else [0]
            for i, k in enumerate(arp):
                y = square(ch[k % len(ch)] + 12, int(0.22 * SR), 0.25) * env_adsr(int(0.22 * SR), 0.002, 0.05, 0.5, 0.05)
                put("chord", lp(y, bright), b0 + i * 0.5, 0.35)
        elif cs == "ks":
            offs = [0, 0.75, 1.5, 2, 2.75, 3.5] if not think else [0, 2]
            for i, off in enumerate(offs):
                for k, m in enumerate(ch[:3]):
                    y = ks_pluck(m + 12, int(0.6 * SR), 0.994)
                    put("chord", lp(y, bright), b0 + off + k * 0.02, 0.32)
        if think:  # pad trầm giữ không khí hồi hộp
            pad = chord_pad([m + 12 for m in ch[:3]], n_bar, 700) * 0.9
            put("chord", pad, b0, 0.5)
        # bass
        if not think or kd == "think":
            if st["bass"] == "octave" and not think:
                for i in range(8):
                    put("bass", sub(bass_root + (12 if i % 2 else 0), int(0.42 * spb * SR)), b0 + i * 0.5, 0.7)
            elif st["bass"] == "slap" and not think:
                for off, oc in ((0, 0), (0.75, 12), (1.5, 0), (2.5, 0), (2.75, 12), (3.5, 7)):
                    put("bass", sub(bass_root + oc, int(0.3 * spb * SR)), b0 + off, 0.75)
            elif st["bass"] in ("octave", "slap"):
                put("bass", sub(bass_root, int(3.8 * spb * SR)) * np.linspace(0.6, 0.15, int(3.8 * spb * SR)), b0, 0.3)
            elif st["bass"] == "log":
                for off in ([0, 1.5, 2.5, 3.25] if not think else [0]):
                    put("bass", logdrum(bass_root + 12, int(0.5 * SR)), b0 + off, 0.75)
            elif st["bass"] == "offsub":
                for off in ([0.5, 1.5, 2.5, 3.5] if not think else [0]):
                    put("bass", sub(bass_root, int((0.4 if not think else 3.8) * spb * SR)), b0 + off, 0.8)
            elif st["bass"] == "808":
                for off in ([0, 1.75, 2.5] if not think else [0]):
                    put("bass", bass808(bass_root, int(min(1.5, 1.6 * spb) * SR)), b0 + off, 0.8)
            else:
                pattern = [0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5] if (kd in ("drop", "hook", "outro") and st["drums"] == "four") else [0, 1.5, 2, 3]
                if think:
                    pattern = [0]
                for off in pattern:
                    dur = 0.45 * spb if len(pattern) > 4 else 0.9 * spb
                    if think:
                        dur = 3.8 * spb
                    put("bass", sub(bass_root + (12 if (off % 1 == 0.5 and len(pattern) > 4) else 0), int(dur * SR)), b0 + off, 0.7)
        # lead: chỉ ở hook/drop/outro
        if kd in ("hook", "drop", "outro"):
            for (r, d) in motif:
                if not (bar % 2 * 4 <= r < bar % 2 * 4 + 4):
                    continue
                beat = b0 + r - (bar % 2) * 4
                if st["lead"] == "ks_penta":
                    m = root + 24 + PENTA_MAJ[d % 5] + 12 * (d // 5) - 12
                    y = ks_pluck(m, int(0.7 * SR), 0.997) * 0.9
                else:
                    m = root + 24 + sc[d % 7] + 12 * (d // 7) - 12
                    if st["lead"] == "bell":
                        y = bell(m + 12, int(0.6 * SR)) * 0.55
                    elif st["lead"] == "marimba":
                        y = marimba(m + 12, int(0.5 * SR)) * 0.8
                    elif st["lead"] == "square":
                        y = square(m + 12, int(0.25 * SR)) * env_adsr(int(0.25 * SR), 0.002, 0.05, 0.6, 0.05)
                    elif st["lead"] == "ks":
                        y = ks_pluck(m, int(0.6 * SR), 0.996)
                    else:
                        y = pluck(m, int(0.35 * SR))
                put("lead", y, beat, 0.42)

    # ---- riser trước mỗi section "drop" (nằm trong build) ----
    for s in sections:
        if s["kind"] == "build":
            n = at(s["end"]) - at(s["start"])
            t = np.arange(n) / SR
            p = t / t[-1]
            x = noise(n)
            out = np.zeros(n)
            seg = 1024
            for i in range(0, n, seg):
                c = 300 + 9000 * p[i] ** 2
                out[i:i + seg] = bp(x[i:i + seg], c * 0.7, min(c * 1.4, 19000), 1)
            f = 200 + 800 * p ** 2
            tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
            put("fx", (out * 1.2 + tone) * p ** 1.5, s["start"], 0.55)

    # ---- SFX theo cue ----
    sfx_gain = {"impact": 0.75, "whoosh": 0.55, "swoosh_down": 0.5, "pop": 0.6, "tick": 0.55, "tock": 0.5,
                "ding": 0.55, "correct": 0.6, "buzz": 0.6, "type": 0.5, "typing": 0.5, "send": 0.55,
                "stamp": 0.8, "sparkle": 0.5, "draw": 0.6, "boing": 0.55, "firework": 0.7}
    cues = list(spec.get("sfx", []))
    for s in sections:  # đồng hồ tích tắc tự động khi khán giả đoán
        if s["kind"] == "think" and s.get("tick", True):
            k = 0
            b = s["start"]
            while b < s["end"] - 0.01:
                cues.append({"beat": b, "name": "tick" if k % 2 == 0 else "tock"})
                b += 1
                k += 1
    for c in cues:
        put("fx", sfx(c["name"]), c["beat"], sfx_gain.get(c["name"], 0.5) * c.get("gain", 1.0))

    # ---- sidechain từ kick ----
    sc_env = np.ones(N)
    for kt in kick_times:
        i = at(kt)
        L = int(0.22 * SR)
        j = min(N, i + L)
        t = np.arange(j - i) / SR
        sc_env[i:j] = np.minimum(sc_env[i:j], 1 - 0.65 * np.exp(-t / 0.07))
    mix = (bus["drum"] * 0.9 + (bus["bass"] * 0.8 + bus["chord"] * 0.7 + bus["lead"] * 0.8) * sc_env + bus["fx"])
    mix = hp(mix, 28)
    # stereo: chord/lead rộng hơn nhờ delay nhỏ
    d = int(0.012 * SR)
    wide = (bus["chord"] * 0.7 + bus["lead"] * 0.8) * sc_env
    L = mix.copy()
    R = mix.copy()
    R[d:] += wide[:-d] * 0.25
    L += wide * 0.05
    st_mix = np.stack([L, R])
    st_mix = np.tanh(st_mix * 1.1) / np.tanh(1.1)
    st_mix /= max(1e-9, np.abs(st_mix).max()) / 0.9
    # fade out 2 giây đuôi
    end = at(total_beats)
    tail = N - end
    st_mix[:, end:] *= np.linspace(1, 0, tail) ** 2
    return st_mix


def save_wav(x, path):
    import wave
    y = (np.clip(x, -1, 1) * 32767).astype("<i2").T.copy()
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(y.tobytes())


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    save_wav(render(spec), sys.argv[2])
