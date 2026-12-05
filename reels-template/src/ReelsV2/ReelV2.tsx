import React from "react";
import {
  AbsoluteFill,
  Audio,
  Sequence,
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
  CalculateMetadataFunction,
} from "remotion";
import { FONT } from "../ReviewHocVien/fonts";

// ===== Reels v2 – IELTS Ngọc Tỉnh =====
// Một composition chung cho mọi series. Dữ liệu (cảnh + mốc phách) do v2/build.py sinh ra trong v2-data/<id>.json,
// nhạc + SFX đã trộn sẵn và khớp phách trong public/v2/<id>.mp3.

export const FPS_V2 = 30;
const NAVY = "#003D82";
const NAVY_D = "#001E45";
const CAM = "#FB8F2C";
const TRANG = "#FFFFFF";
const DO = "#FF4D5E";

type Scene = { type: string; start: number; beats: number; [k: string]: any };
export type ReelV2Props = {
  id: string;
  series: string;
  bpm: number;
  theme: string;
  audio?: string;
  totalBeats?: number;
  scenes: Scene[];
};

export const calcV2: CalculateMetadataFunction<ReelV2Props> = ({ props }) => {
  const total = props.totalBeats ?? props.scenes.reduce((a, s) => a + s.beats, 0);
  return { durationInFrames: Math.round((total * 60 * FPS_V2) / props.bpm) };
};

// ---------- tiện ích ----------
const useBeat = (bpm: number) => {
  const f = useCurrentFrame();
  const fpb = (FPS_V2 * 60) / bpm;
  return { f, fpb, beat: f / fpb };
};
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

const Pop: React.FC<{ at: number; fpb: number; children: React.ReactNode; from?: number; style?: React.CSSProperties; dy?: number }> = ({
  at, fpb, children, from = 0.4, style, dy = 0,
}) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = f - at * fpb;
  const s = spring({ frame: t, fps, config: { damping: 11, stiffness: 170, mass: 0.7 } });
  if (t < 0) return null;
  return (
    <div style={{ transform: `translateY(${(1 - s) * dy}px) scale(${from + (1 - from) * s})`, opacity: Math.min(1, t / 3), ...style }}>
      {children}
    </div>
  );
};

const shakeAt = (beat: number, events: number[], amp = 14) => {
  for (const e of events) {
    const d = beat - e;
    if (d >= 0 && d < 0.5) {
      const k = (1 - d / 0.5) * amp;
      return { x: Math.sin(beat * 97) * k, y: Math.cos(beat * 71) * k };
    }
  }
  return { x: 0, y: 0 };
};

// tô cam các cụm trong câu
const Hl: React.FC<{ text: string; hl?: string[]; on?: boolean; color?: string; bg?: string }> = ({ text, hl = [], on = true, color = CAM, bg }) => {
  if (!hl.length || !on) return <>{text}</>;
  const parts: { t: string; h: boolean }[] = [];
  let rest = text;
  while (rest.length) {
    let best = -1, ph = "";
    for (const p of hl) {
      const i = rest.toLowerCase().indexOf(p.toLowerCase());
      if (i >= 0 && (best < 0 || i < best)) { best = i; ph = p; }
    }
    if (best < 0) { parts.push({ t: rest, h: false }); break; }
    if (best > 0) parts.push({ t: rest.slice(0, best), h: false });
    parts.push({ t: rest.slice(best, best + ph.length), h: true });
    rest = rest.slice(best + ph.length);
  }
  return (
    <>
      {parts.map((p, i) =>
        p.h ? (
          <span key={i} style={{ color: bg ? TRANG : color, background: bg, borderRadius: 10, padding: bg ? "0 8px" : 0, fontWeight: 800 }}>{p.t}</span>
        ) : (
          <span key={i}>{p.t}</span>
        ),
      )}
    </>
  );
};

// ---------- nền theo theme ----------
const Background: React.FC<{ theme: string; bpm: number; flashes: number[] }> = ({ theme, bpm, flashes }) => {
  const { f, beat } = useBeat(bpm);
  const pulse = 1 + 0.05 * Math.exp(-(beat % 1) * 5);
  const grad =
    theme === "emoji"
      ? `radial-gradient(circle at 50% 35%, #3A1E7A 0%, #1B1150 45%, ${NAVY_D} 100%)`
      : theme === "chart"
        ? `linear-gradient(180deg, #06244F 0%, ${NAVY_D} 100%)`
        : `linear-gradient(165deg, ${NAVY} 0%, ${NAVY_D} 100%)`;
  let flash = 0;
  for (const e of flashes) {
    const d = beat - e;
    if (d >= 0 && d < 0.6) flash = Math.max(flash, 0.55 * (1 - d / 0.6));
  }
  const dots = Array.from({ length: 14 }, (_, i) => i);
  return (
    <AbsoluteFill style={{ background: grad, overflow: "hidden" }}>
      {theme === "chart" && (
        <AbsoluteFill style={{
          backgroundImage: "linear-gradient(rgba(255,255,255,0.05) 2px, transparent 2px), linear-gradient(90deg, rgba(255,255,255,0.05) 2px, transparent 2px)",
          backgroundSize: "72px 72px", backgroundPosition: `0 ${f * 0.8}px`,
        }} />
      )}
      {theme === "chat" && dots.map((i) => (
        <div key={i} style={{
          position: "absolute", left: ((i * 263) % 1000) - 60, top: ((i * 389 + f * (1 + (i % 3))) % 2200) - 200,
          width: 140 + (i % 4) * 40, height: 80 + (i % 3) * 20, borderRadius: 40,
          background: i % 3 === 0 ? "rgba(251,143,44,0.10)" : "rgba(255,255,255,0.05)",
        }} />
      ))}
      {theme === "emoji" && dots.map((i) => (
        <div key={i} style={{
          position: "absolute", left: (i * 157) % 1080, top: ((i * 331 - f * (2 + (i % 3))) % 2100 + 2100) % 2100 - 100,
          width: 18 + (i % 3) * 10, height: 18 + (i % 3) * 10, borderRadius: i % 2 ? 50 : 4,
          transform: `rotate(${f * 3 + i * 40}deg)`,
          background: [CAM, "#FF5C8A", "#5AD1FF", "#FFD23F"][i % 4], opacity: 0.55,
        }} />
      ))}
      <div style={{
        position: "absolute", width: 900, height: 900, borderRadius: 450, left: 90, top: 520,
        background: `radial-gradient(circle, rgba(251,143,44,0.20), rgba(251,143,44,0) 65%)`,
        transform: `scale(${pulse})`,
      }} />
      <AbsoluteFill style={{ background: TRANG, opacity: flash }} />
    </AbsoluteFill>
  );
};

const Brand: React.FC<{ bpm: number; total: number; tag?: string }> = ({ bpm, total, tag }) => {
  const { beat } = useBeat(bpm);
  return (
    <>
      <div style={{ position: "absolute", left: 0, top: 0, height: 12, width: `${(beat / total) * 100}%`, background: CAM }} />
      <div style={{ position: "absolute", top: 110, left: 80, display: "flex", alignItems: "center", gap: 14 }}>
        <div style={{ width: 62, height: 62, borderRadius: 31, background: TRANG, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <Img src={staticFile("images/5_icon_T.png")} style={{ width: 54, height: 54 }} />
        </div>
        <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 36, color: TRANG }}>
          IELTS <span style={{ color: CAM }}>Ngọc Tỉnh</span>
        </div>
      </div>
      {tag && (
        <div style={{ position: "absolute", top: 118, right: 80, fontFamily: FONT, fontWeight: 800, fontSize: 28, color: NAVY_D, background: CAM, padding: "8px 22px", borderRadius: 30 }}>
          {tag}
        </div>
      )}
    </>
  );
};

// ---------- cảnh ----------
const HookScene: React.FC<{ s: Scene; fpb: number; lb: number }> = ({ s, fpb, lb }) => {
  const sh = shakeAt(lb, [0], 18);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", transform: `translate(${sh.x}px,${sh.y}px)` }}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6, marginTop: -120 }}>
        {s.lines.map((l: string, i: number) => (
          <Pop key={i} at={s.lineAt[i]} fpb={fpb} from={2.2}>
            <div style={{
              fontFamily: FONT, fontWeight: 900, fontSize: (s.hl ?? []).includes(i) ? 116 : 96, lineHeight: 1.12,
              color: (s.hl ?? []).includes(i) ? CAM : TRANG, textAlign: "center", padding: "0 70px", textWrap: "balance",
              textShadow: "0 8px 30px rgba(0,0,0,0.35)",
            }}>{l}</div>
          </Pop>
        ))}
        {s.sub && (
          <Pop at={s.subAt} fpb={fpb} dy={40} style={{ marginTop: 40 }}>
            <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 44, color: NAVY_D, background: TRANG, padding: "16px 36px", borderRadius: 50 }}>{s.sub}</div>
          </Pop>
        )}
      </div>
    </AbsoluteFill>
  );
};

const Bubble: React.FC<{ side: "l" | "r"; label: string; children: React.ReactNode; bg: string; color: string; style?: React.CSSProperties }> = ({ side, label, children, bg, color, style }) => (
  <div style={{ display: "flex", flexDirection: "column", alignItems: side === "l" ? "flex-start" : "flex-end", ...style }}>
    <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 36, color: "rgba(255,255,255,0.85)", margin: "0 18px 12px" }}>{label}</div>
    <div style={{
      fontFamily: FONT, fontWeight: 600, fontSize: 60, lineHeight: 1.3, color, background: bg, maxWidth: 800,
      padding: "28px 38px", borderRadius: 44, borderBottomLeftRadius: side === "l" ? 10 : 44, borderBottomRightRadius: side === "r" ? 10 : 44,
      boxShadow: "0 14px 40px rgba(0,0,0,0.3)",
    }}>{children}</div>
  </div>
);

const Typing: React.FC<{ lb: number }> = ({ lb }) => (
  <div style={{ display: "flex", gap: 12, background: TRANG, padding: "26px 34px", borderRadius: 40, width: 150 }}>
    {[0, 1, 2].map((i) => (
      <div key={i} style={{ width: 20, height: 20, borderRadius: 10, background: "#8AA0C0", transform: `translateY(${Math.sin(lb * 12 - i) * 6}px)` }} />
    ))}
  </div>
);

const ChatScene: React.FC<{ s: Scene; fpb: number; lb: number }> = ({ s, fpb, lb }) => {
  const sh = shakeAt(lb, [s.xAt], 22);
  const strike = lb >= s.xAt ? 1 : 0;
  return (
    <AbsoluteFill style={{ padding: "260px 80px 380px", justifyContent: "center" }}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 44, color: CAM, marginBottom: 30 }}>CÂU {s.n}</div>
      {lb < s.badAt ? (
        <Typing lb={lb} />
      ) : (
        <Pop at={s.badAt} fpb={fpb} dy={60} from={0.8}>
          <div style={{ position: "relative", transform: `translate(${sh.x}px,${sh.y}px)` }}>
            <Bubble side="l" label="Người Việt hay nói 🇻🇳" bg={TRANG} color={NAVY_D}>
              <span style={{ textDecoration: strike > 0 ? "line-through" : "none", textDecorationColor: DO, textDecorationThickness: 7, opacity: strike > 0 ? 0.75 : 1 }}>
                {s.bad}
              </span>
            </Bubble>
            {lb >= s.xAt && (
              <div style={{ position: "absolute", right: -20, top: -30 }}>
                <Pop at={s.xAt} fpb={fpb} from={3}>
                  <div style={{ fontSize: 100, transform: "rotate(-12deg)" }}>❌</div>
                </Pop>
              </div>
            )}
          </div>
        </Pop>
      )}
      {lb >= s.goodAt - 0.6 && lb < s.goodAt && (
        <div style={{ display: "flex", justifyContent: "flex-end", marginTop: 60 }}><Typing lb={lb} /></div>
      )}
      <Pop at={s.goodAt} fpb={fpb} dy={60} from={0.6} style={{ marginTop: 60 }}>
        <Bubble side="r" label="Người bản xứ nói ✅" bg={CAM} color={TRANG}>
          <Hl text={s.good} hl={s.hl} color={NAVY_D} />
        </Bubble>
      </Pop>
      <Pop at={s.noteAt} fpb={fpb} dy={40} style={{ marginTop: 70 }}>
        <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 46, lineHeight: 1.4, color: TRANG, background: "rgba(255,255,255,0.12)", border: `3px solid ${CAM}`, borderRadius: 28, padding: "22px 30px" }}>
          💡 {s.note}
        </div>
      </Pop>
    </AbsoluteFill>
  );
};

const EmojiScene: React.FC<{ s: Scene; fpb: number; lb: number }> = ({ s, fpb, lb }) => {
  const revealed = lb >= s.revealAt;
  const sh = shakeAt(lb, [s.revealAt], 16);
  const left = Math.ceil(s.revealAt - 1 - lb);
  const ringP = interpolate(lb, [s.thinkAt, s.revealAt - 1], [0, 1], clamp);
  const emojiScale = revealed ? interpolate(lb, [s.revealAt, s.revealAt + 0.5], [1, 0.62], clamp) : 1;
  const emojiY = revealed ? interpolate(lb, [s.revealAt, s.revealAt + 0.5], [0, -50], clamp) : 0;
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 360, transform: `translate(${sh.x}px,${sh.y}px)` }}>
      <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 36, color: "#FFD23F", letterSpacing: 2 }}>CÂU {s.n}</div>
      <div style={{ display: "flex", gap: 30, marginTop: 40, transform: `translateY(${emojiY}px) scale(${emojiScale})` }}>
        {s.emojis.map((e: string, i: number) => (
          <Pop key={i} at={s.emojiAt[i]} fpb={fpb} from={0.1}>
            <div style={{ fontSize: 210, transform: `rotate(${Math.sin(lb * 3 + i) * 8}deg)` }}>{e}</div>
          </Pop>
        ))}
      </div>
      {!revealed && lb >= s.thinkAt && (
        <div style={{ marginTop: 80, display: "flex", flexDirection: "column", alignItems: "center", gap: 30 }}>
          <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 70, color: TRANG }}>Đoán đi! ⏳</div>
          <div style={{ position: "relative", width: 230, height: 230 }}>
            <svg width={230} height={230} style={{ position: "absolute" }}>
              <circle cx={115} cy={115} r={100} stroke="rgba(255,255,255,0.18)" strokeWidth={18} fill="none" />
              <circle cx={115} cy={115} r={100} stroke={CAM} strokeWidth={18} fill="none" strokeLinecap="round"
                strokeDasharray={628} strokeDashoffset={628 * ringP} transform="rotate(-90 115 115)" />
            </svg>
            <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: FONT, fontWeight: 900, fontSize: 110, color: TRANG }}>
              {left > 0 ? left : "!"}
            </div>
          </div>
          <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 36, color: "rgba(255,255,255,0.75)" }}>Dừng video nếu cần thêm thời gian 😉</div>
        </div>
      )}
      {revealed && (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 34, marginTop: -40, padding: "0 80px" }}>
          <Pop at={s.revealAt} fpb={fpb} from={2.4}>
            <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 96, color: CAM, textAlign: "center", lineHeight: 1.1, textShadow: "0 10px 30px rgba(0,0,0,0.4)" }}>{s.answer}</div>
          </Pop>
          <Pop at={s.meaningAt} fpb={fpb} dy={30}>
            <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 46, color: NAVY_D, background: TRANG, padding: "14px 34px", borderRadius: 40, textAlign: "center" }}>= {s.vi}</div>
          </Pop>
          <Pop at={s.exAt} fpb={fpb} dy={40}>
            <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 46, lineHeight: 1.4, color: TRANG, background: "rgba(255,255,255,0.1)", borderLeft: `10px solid ${CAM}`, borderRadius: 20, padding: "22px 30px" }}>
              🗣️ <Hl text={s.ex} hl={[s.exHl ?? s.answer]} />
            </div>
          </Pop>
        </div>
      )}
    </AbsoluteFill>
  );
};

// ---- biểu đồ đường dùng chung cho cảnh chart + sentence ----
const ChartLayer: React.FC<{ c: Scene; bpm: number; scenes: Scene[] }> = ({ c, bpm, scenes }) => {
  const { beat } = useBeat(bpm);
  const lb = beat - c.start;
  const last = scenes.filter((s) => s.type === "sentence").pop();
  const endBeat = last ? last.start + last.beats : c.start + c.beats;
  if (beat < c.start || beat >= endBeat) return null;
  const cur = scenes.find((s) => beat >= s.start && beat < s.start + s.beats);
  const inSentence = cur?.type === "sentence";
  const firstSent = scenes.find((s) => s.type === "sentence");
  const shrink = firstSent ? interpolate(beat, [firstSent.start - 0.3, firstSent.start + 0.4], [0, 1], clamp) : 0;
  const W = 920, H = 640, pl = 90, pr = 70, pt = 140, pb = 80;
  const iw = W - pl - pr, ih = H - pt - pb;
  const xs = (i: number) => pl + (iw * i) / (c.x.length - 1);
  const ys = (v: number) => pt + ih - (ih * v) / c.yMax;
  const drawP = interpolate(lb, [c.drawFrom, c.drawTo], [0, 1], clamp);
  const appear = spring({ frame: (lb - c.axesAt) * ((FPS_V2 * 60) / bpm), fps: FPS_V2, config: { damping: 14 } });
  const focus = inSentence ? cur!.focus : "all";
  const pulse = 1 + 0.25 * Math.abs(Math.sin(beat * Math.PI));
  return (
    <div style={{
      position: "absolute", left: 80, top: interpolate(shrink, [0, 1], [330, 250]), width: W, height: H,
      transform: `scale(${interpolate(shrink, [0, 1], [1, 0.86]) * (0.8 + 0.2 * appear)})`, transformOrigin: "top center",
      background: TRANG, borderRadius: 36, opacity: appear, boxShadow: "0 20px 60px rgba(0,0,0,0.35)",
    }}>
      <svg width={W} height={H}>
        <text x={pl - 50} y={54} fontFamily="Be Vietnam Pro" fontWeight={800} fontSize={34} fill={NAVY_D}>{c.title}</text>
        {[0, 25, 50, 75, 100].filter((v) => v <= c.yMax).map((v) => (
          <g key={v}>
            <line x1={pl} x2={W - pr} y1={ys(v)} y2={ys(v)} stroke="#E3EAF5" strokeWidth={2} />
            <text x={pl - 16} y={ys(v) + 10} textAnchor="end" fontFamily="Be Vietnam Pro" fontSize={28} fill="#5A6E8C">{v}</text>
          </g>
        ))}
        {c.x.map((x: string, i: number) => (
          <text key={x} x={xs(i)} y={H - pb + 46} textAnchor="middle" fontFamily="Be Vietnam Pro" fontWeight={600} fontSize={30} fill="#5A6E8C">{x}</text>
        ))}
        {c.series.map((s: any, si: number) => {
          const pts = s.values.map((v: number, i: number) => `${xs(i)},${ys(v)}`).join(" ");
          let len = 0;
          for (let i = 1; i < s.values.length; i++) len += Math.hypot(xs(i) - xs(i - 1), ys(s.values[i]) - ys(s.values[i - 1]));
          const dim = focus !== "all" && focus !== si;
          const on = focus === si;
          return (
            <g key={si} opacity={dim ? 0.18 : 1}>
              <polyline points={pts} fill="none" stroke={s.color} strokeWidth={on ? 12 : 9} strokeLinecap="round" strokeLinejoin="round"
                strokeDasharray={len} strokeDashoffset={len * (1 - drawP)} />
              {s.values.map((v: number, i: number) =>
                drawP >= i / (s.values.length - 1) ? (
                  <circle key={i} cx={xs(i)} cy={ys(v)} r={on ? 12 * pulse : 10} fill={s.color} stroke={TRANG} strokeWidth={4} />
                ) : null,
              )}
              {on && <text x={xs(s.values.length - 1) - 10} y={ys(s.values[s.values.length - 1]) - 24} textAnchor="end" fontFamily="Be Vietnam Pro" fontWeight={800} fontSize={34} fill={s.color}>{s.values[s.values.length - 1]}{c.unit}</text>}
            </g>
          );
        })}
      </svg>
      <div style={{ position: "absolute", left: pl - 50, top: 76, display: "flex", gap: 26 }}>
        {c.series.map((s: any) => (
          <div key={s.name} style={{ display: "flex", alignItems: "center", gap: 10, fontFamily: FONT, fontWeight: 700, fontSize: 26, color: NAVY_D }}>
            <div style={{ width: 26, height: 10, borderRadius: 5, background: s.color }} />{s.name}
          </div>
        ))}
      </div>
      {c.note && <div style={{ position: "absolute", right: 30, top: 22, fontFamily: FONT, fontSize: 22, color: "#8A9BB5" }}>{c.note}</div>}
    </div>
  );
};

const SentenceScene: React.FC<{ s: Scene; fpb: number; lb: number }> = ({ s, fpb, lb }) => {
  const words = s.text.split(" ");
  const shown = Math.floor(interpolate(lb, [s.textAt, s.hlAt - 0.5], [0, words.length], clamp));
  const typed = words.slice(0, Math.max(shown, lb >= s.hlAt ? words.length : 0)).join(" ");
  const hlOn = lb >= s.hlAt;
  const sc = hlOn ? 1 + 0.04 * Math.exp(-(lb - s.hlAt) * 6) : 1;
  return (
    <AbsoluteFill style={{ padding: "0 80px", top: 870 }}>
      <Pop at={s.focusAt} fpb={fpb} from={0.6}>
        <div style={{ alignSelf: "flex-start", display: "inline-block", fontFamily: FONT, fontWeight: 800, fontSize: 32, color: NAVY_D, background: CAM, padding: "8px 24px", borderRadius: 30 }}>{s.label}</div>
      </Pop>
      <div style={{
        marginTop: 26, fontFamily: FONT, fontWeight: 600, fontSize: 58, lineHeight: 1.4, color: TRANG, transform: `scale(${sc})`, transformOrigin: "left top",
        minHeight: 300,
      }}>
        <Hl text={typed} hl={s.hl} on={hlOn} bg={CAM} />
        {!hlOn && <span style={{ opacity: Math.floor(lb * 4) % 2 ? 0 : 1, color: CAM }}>|</span>}
      </div>
    </AbsoluteFill>
  );
};

const CtaScene: React.FC<{ s: Scene; fpb: number; lb: number }> = ({ s, fpb, lb }) => {
  const out = interpolate(lb, [s.beats - 0.6, s.beats], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity: out }}>
      <Pop at={0} fpb={fpb} from={0.3}>
        <div style={{ width: 200, height: 200, borderRadius: 100, background: TRANG, display: "flex", alignItems: "center", justifyContent: "center", marginBottom: 50 }}>
          <Img src={staticFile("images/5_icon_T.png")} style={{ width: 170, height: 170 }} />
        </div>
      </Pop>
      {s.lines.map((l: string, i: number) => (
        <Pop key={i} at={s.lineAt[i]} fpb={fpb} dy={40}>
          <div style={{
            fontFamily: FONT, fontWeight: i === 0 ? 900 : 700, fontSize: i === 0 ? 72 : 44, color: i === 0 ? TRANG : CAM,
            textAlign: "center", padding: "0 80px", marginBottom: 26, lineHeight: 1.25, textWrap: "balance",
          }}>{l}</div>
        </Pop>
      ))}
      <div style={{ marginTop: 40, fontFamily: FONT, fontWeight: 600, fontSize: 34, color: "rgba(255,255,255,0.75)" }}>Sincere • Simple • Smart</div>
    </AbsoluteFill>
  );
};

// ---------- composition ----------
export const ReelV2: React.FC<ReelV2Props> = (p) => {
  const { beat, fpb } = useBeat(p.bpm);
  const total = p.totalBeats ?? p.scenes.reduce((a, s) => a + s.beats, 0);
  const cur = p.scenes.find((s) => beat >= s.start && beat < s.start + s.beats) ?? p.scenes[p.scenes.length - 1];
  const lb = beat - cur.start;
  const flashes: number[] = [];
  for (const s of p.scenes) {
    if (s.type === "chat") flashes.push(s.start + s.goodAt);
    if (s.type === "emoji") flashes.push(s.start + s.revealAt);
    if (s.type === "sentence") flashes.push(s.start + s.hlAt);
    if (s.type === "hook") flashes.push(s.start);
  }
  const chart = p.scenes.find((s) => s.type === "chart");
  // chuyển cảnh: trượt + mờ trong 0.3 phách đầu
  const enter = interpolate(lb, [0, 0.3], [0, 1], clamp);
  const sceneStyle: React.CSSProperties = { opacity: enter, transform: `translateX(${(1 - enter) * 80}px)` };
  const tag = cur.type === "hook" || cur.type === "cta" ? undefined : cur.n;
  return (
    <AbsoluteFill style={{ fontFamily: FONT }}>
      <Background theme={p.theme} bpm={p.bpm} flashes={flashes} />
      {chart && <ChartLayer c={chart} bpm={p.bpm} scenes={p.scenes} />}
      <Sequence key={cur.start} from={Math.round(cur.start * fpb)} layout="none">
        <AbsoluteFill style={sceneStyle}>
          {cur.type === "hook" && <HookScene s={cur} fpb={fpb} lb={lb} />}
          {cur.type === "chat" && <ChatScene s={cur} fpb={fpb} lb={lb} />}
          {cur.type === "emoji" && <EmojiScene s={cur} fpb={fpb} lb={lb} />}
          {cur.type === "sentence" && <SentenceScene s={cur} fpb={fpb} lb={lb} />}
          {cur.type === "cta" && <CtaScene s={cur} fpb={fpb} lb={lb} />}
        </AbsoluteFill>
      </Sequence>
      <Brand bpm={p.bpm} total={total} tag={tag} />
      {p.audio && <Audio src={staticFile(p.audio)} />}
    </AbsoluteFill>
  );
};
