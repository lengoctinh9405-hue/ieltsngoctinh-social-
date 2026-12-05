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
  CalculateMetadataFunction,
} from "remotion";
import { FONT } from "../ReviewHocVien/fonts";
import { Bg, PALS } from "./theme";
import { EXTRA_SCENES } from "./scenes2";
import { FPS_V2, TRANG, DO, Scene, ReelV2Props, SceneProps, clamp, Pop, shakeAt, breathe, Hl, Chip, cardHl } from "./ui";
import { Pal } from "./theme";
export { FPS_V2 };
export type { ReelV2Props };

// ===== Reels v2 – IELTS Ngọc Tỉnh =====
// Một composition chung cho mọi series. Dữ liệu (cảnh + mốc phách + bảng màu) do v2/build.py sinh ra trong
// v2-data/<id>.json, nhạc + SFX đã trộn sẵn và khớp phách trong public/v2/<id>.mp3.

export const calcV2: CalculateMetadataFunction<ReelV2Props> = ({ props }) => {
  const total = props.totalBeats ?? props.scenes.reduce((a, s) => a + s.beats, 0);
  return { durationInFrames: Math.round((total * 60 * FPS_V2) / props.bpm) };
};

const Brand: React.FC<{ beat: number; total: number; tag?: string; p: Pal }> = ({ beat, total, tag, p }) => (
  <>
    <div style={{ position: "absolute", left: 0, top: 0, height: 12, width: `${(beat / total) * 100}%`, background: p.accent }} />
    <div style={{ position: "absolute", top: 104, left: 72, display: "flex", alignItems: "center", gap: 12, background: TRANG, borderRadius: 40, padding: "6px 24px 6px 6px", boxShadow: "0 6px 18px rgba(0,0,0,0.18)" }}>
      <Img src={staticFile("images/5_icon_T.png")} style={{ width: 58, height: 58 }} />
      <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 34, color: "#0B2550" }}>
        IELTS <span style={{ color: "#F07C12" }}>Ngọc Tỉnh</span>
      </div>
    </div>
    {tag && (
      <div style={{ position: "absolute", top: 116, right: 80 }}><Chip p={p} size={30}>{tag}</Chip></div>
    )}
  </>
);

// ---------- cảnh cơ bản ----------
const HookScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  const sh = shakeAt(lb, [0], 18);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", transform: `translate(${sh.x}px,${sh.y}px)` }}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6, marginTop: -100 }}>
        {s.emoji && (
          <Pop at={0} fpb={fpb} from={0.1}><div style={{ fontSize: 170, marginBottom: 20, transform: `rotate(${Math.sin(lb * 2.5) * 10}deg)` }}>{s.emoji}</div></Pop>
        )}
        {s.lines.map((l: string, i: number) => (
          <Pop key={i} at={s.lineAt[i]} fpb={fpb} from={2.2}>
            <div style={{
              fontFamily: FONT, fontWeight: 900, fontSize: (s.hl ?? []).includes(i) ? 116 : 92, lineHeight: 1.12,
              color: (s.hl ?? []).includes(i) ? p.accent : p.fg, textAlign: "center", padding: "0 70px", textWrap: "balance",
            }}>{l}</div>
          </Pop>
        ))}
        {s.sub && (
          <Pop at={s.subAt} fpb={fpb} dy={40} style={{ marginTop: 40 }}>
            <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 44, color: p.cardFg, background: p.card, padding: "16px 36px", borderRadius: 50, boxShadow: "0 10px 30px rgba(0,0,0,0.15)" }}>{s.sub}</div>
          </Pop>
        )}
      </div>
    </AbsoluteFill>
  );
};

const Bubble: React.FC<{ side: "l" | "r"; label: string; children: React.ReactNode; bg: string; color: string; lc: string; style?: React.CSSProperties }> = ({ side, label, children, bg, color, lc, style }) => (
  <div style={{ display: "flex", flexDirection: "column", alignItems: side === "l" ? "flex-start" : "flex-end", ...style }}>
    <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 36, color: lc, margin: "0 18px 12px" }}>{label}</div>
    <div style={{
      fontFamily: FONT, fontWeight: 600, fontSize: 60, lineHeight: 1.3, color, background: bg, maxWidth: 800,
      padding: "28px 38px", borderRadius: 44, borderBottomLeftRadius: side === "l" ? 10 : 44, borderBottomRightRadius: side === "r" ? 10 : 44,
      boxShadow: "0 14px 40px rgba(0,0,0,0.22)",
    }}>{children}</div>
  </div>
);

const Typing: React.FC<{ lb: number; p: Pal }> = ({ lb, p }) => (
  <div style={{ display: "flex", gap: 12, background: p.card, padding: "26px 34px", borderRadius: 40, width: 150 }}>
    {[0, 1, 2].map((i) => (
      <div key={i} style={{ width: 20, height: 20, borderRadius: 10, background: "#8AA0C0", transform: `translateY(${Math.sin(lb * 12 - i) * 6}px)` }} />
    ))}
  </div>
);

const ChatScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  const sh = shakeAt(lb, [s.xAt], 22);
  const struck = lb >= s.xAt;
  const glow = lb >= s.pulseAt ? breathe(lb - s.pulseAt, 0.04) : 1;
  return (
    <AbsoluteFill style={{ padding: "250px 80px 360px", justifyContent: "center" }}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 44, color: p.accent, marginBottom: 26 }}>CÂU {s.n}</div>
      {lb < s.badAt ? (
        <Typing lb={lb} p={p} />
      ) : (
        <Pop at={s.badAt} fpb={fpb} dy={60} from={0.8}>
          <div style={{ position: "relative", transform: `translate(${sh.x}px,${sh.y}px)` }}>
            <Bubble side="l" label="Người Việt hay nói 🇻🇳" bg={p.card} color={p.cardFg} lc={p.muted}>
              <span style={{ textDecoration: struck ? "line-through" : "none", textDecorationColor: DO, textDecorationThickness: 7, opacity: struck ? 0.7 : 1 }}>{s.bad}</span>
            </Bubble>
            {struck && (
              <div style={{ position: "absolute", right: -20, top: -30 }}>
                <Pop at={s.xAt} fpb={fpb} from={3}><div style={{ fontSize: 100, transform: "rotate(-12deg)" }}>❌</div></Pop>
              </div>
            )}
          </div>
        </Pop>
      )}
      {lb >= s.goodAt - 0.6 && lb < s.goodAt && (
        <div style={{ display: "flex", justifyContent: "flex-end", marginTop: 50 }}><Typing lb={lb} p={p} /></div>
      )}
      <Pop at={s.goodAt} fpb={fpb} dy={60} from={0.6} style={{ marginTop: 50 }}>
        <div style={{ transform: `scale(${glow})`, transformOrigin: "right center" }}>
          <Bubble side="r" label="Người bản xứ nói ✅" bg={p.accent} color={p.onAccent} lc={p.muted}>
            <Hl text={s.good} hl={lb >= s.pulseAt ? s.hl : []} bg={p.card} fg={p.cardFg} />
          </Bubble>
        </div>
      </Pop>
      <Pop at={s.noteAt} fpb={fpb} dy={40} style={{ marginTop: 56 }}>
        <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 46, lineHeight: 1.4, color: p.fg, background: "rgba(127,127,127,0.14)", border: `4px solid ${p.accent}`, borderRadius: 28, padding: "22px 30px" }}>
          💡 {s.note}
        </div>
      </Pop>
      {s.ex && (
        <Pop at={s.exAt} fpb={fpb} dy={40} style={{ marginTop: 26 }}>
          <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 44, lineHeight: 1.4, color: p.fg }}>
            🗣️ <i><Hl text={s.ex} hl={s.exHl ?? s.hl} color={p.accent} /></i>
          </div>
        </Pop>
      )}
    </AbsoluteFill>
  );
};

const EmojiScene: React.FC<SceneProps> = ({ s, fpb, lb, p, bpm }) => {
  const revealed = lb >= s.revealAt;
  const sh = shakeAt(lb, [s.revealAt], 16);
  const secLeft = Math.ceil(((s.revealAt - 1 - lb) * 60) / bpm);
  const ringP = interpolate(lb, [s.thinkAt, s.revealAt - 1], [0, 1], clamp);
  const emojiScale = revealed ? interpolate(lb, [s.revealAt, s.revealAt + 0.5], [1, 0.7], clamp) : 1;
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 330, transform: `translate(${sh.x}px,${sh.y}px)` }}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 40, color: p.accent, letterSpacing: 2 }}>CÂU {s.n}</div>
      <div style={{ display: "flex", gap: 30, marginTop: 30, transform: `scale(${emojiScale})` }}>
        {s.emojis.map((e: string, i: number) => (
          <Pop key={i} at={s.emojiAt[i]} fpb={fpb} from={0.1}>
            <div style={{ fontSize: 210, transform: `rotate(${Math.sin(lb * 3 + i) * 8}deg) scale(${breathe(lb, 0.05)})` }}>{e}</div>
          </Pop>
        ))}
      </div>
      {!revealed && lb >= s.thinkAt && (
        <div style={{ marginTop: 70, display: "flex", flexDirection: "column", alignItems: "center", gap: 30 }}>
          <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 70, color: p.fg }}>Đoán đi! ⏳</div>
          <div style={{ position: "relative", width: 240, height: 240, transform: `scale(${breathe(lb, 0.06)})` }}>
            <svg width={240} height={240} style={{ position: "absolute" }}>
              <circle cx={120} cy={120} r={104} stroke="rgba(127,127,127,0.25)" strokeWidth={18} fill="none" />
              <circle cx={120} cy={120} r={104} stroke={p.accent} strokeWidth={18} fill="none" strokeLinecap="round"
                strokeDasharray={653} strokeDashoffset={653 * ringP} transform="rotate(-90 120 120)" />
            </svg>
            <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: FONT, fontWeight: 900, fontSize: 120, color: p.fg }}>
              {secLeft > 0 ? secLeft : "!"}
            </div>
          </div>
          {s.hint && <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 40, color: p.fg, background: "rgba(127,127,127,0.18)", padding: "12px 30px", borderRadius: 30 }}>Gợi ý: {s.hint}</div>}
          <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 36, color: p.muted }}>Comment đáp án trước khi xem nhé 😉</div>
        </div>
      )}
      {revealed && (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 34, marginTop: 10, padding: "0 80px" }}>
          <Pop at={s.revealAt} fpb={fpb} from={2.4}>
            <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 96, color: p.accent, textAlign: "center", lineHeight: 1.1, textWrap: "balance" }}>{s.answer}</div>
          </Pop>
          <Pop at={s.meaningAt} fpb={fpb} dy={30}>
            <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 48, color: p.cardFg, background: p.card, padding: "14px 34px", borderRadius: 40, textAlign: "center" }}>= {s.vi}</div>
          </Pop>
          <Pop at={s.exAt} fpb={fpb} dy={40}>
            <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 48, lineHeight: 1.4, color: p.fg, background: "rgba(127,127,127,0.16)", borderLeft: `10px solid ${p.accent}`, borderRadius: 20, padding: "22px 30px" }}>
              🗣️ <Hl text={s.ex} hl={[s.exHl ?? s.answer]} color={p.accent} />
            </div>
          </Pop>
        </div>
      )}
    </AbsoluteFill>
  );
};

// ---- biểu đồ đường dùng chung cho cảnh chart + sentence ----
const ChartLayer: React.FC<{ c: Scene; bpm: number; scenes: Scene[]; beat: number }> = ({ c, bpm, scenes, beat }) => {
  const lb = beat - c.start;
  const sents = scenes.filter((s) => s.type === "sentence");
  const last = sents[sents.length - 1];
  const endBeat = last ? last.start + last.beats : c.start + c.beats;
  if (beat < c.start || beat >= endBeat) return null;
  const cur = scenes.find((s) => beat >= s.start && beat < s.start + s.beats);
  const inSentence = cur?.type === "sentence";
  const firstSent = sents[0];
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
      position: "absolute", left: 80, top: interpolate(shrink, [0, 1], [380, 250]), width: W, height: H,
      transform: `scale(${interpolate(shrink, [0, 1], [1, 0.86]) * (0.8 + 0.2 * appear)})`, transformOrigin: "top center",
      background: TRANG, borderRadius: 36, opacity: appear, boxShadow: "0 20px 60px rgba(0,0,0,0.3)",
    }}>
      <svg width={W} height={H}>
        <text x={pl - 50} y={54} fontFamily="Be Vietnam Pro" fontWeight={800} fontSize={34} fill="#0B2550">{c.title}</text>
        {(c.ticks ?? [0, 25, 50, 75, 100]).filter((v: number) => v <= c.yMax).map((v: number) => (
          <g key={v}>
            <line x1={pl} x2={W - pr} y1={ys(v)} y2={ys(v)} stroke="#E3EAF5" strokeWidth={2} />
            <text x={pl - 16} y={ys(v) + 10} textAnchor="end" fontFamily="Be Vietnam Pro" fontSize={28} fill="#5A6E8C">{v}</text>
          </g>
        ))}
        {c.x.map((x: string, i: number) => (
          <text key={x} x={c.kind === "bar" ? pl + (iw / c.x.length) * (i + 0.5) : xs(i)} y={H - pb + 46} textAnchor="middle" fontFamily="Be Vietnam Pro" fontWeight={600} fontSize={30} fill="#5A6E8C">{x}</text>
        ))}
        {c.kind === "bar" && c.series.map((s: any, si: number) => {
          const foc: number[] = focus === "all" ? [] : Array.isArray(focus) ? focus : [focus];
          const ns = c.series.length;
          const gw = iw / c.x.length;
          const bw = (gw * 0.7) / ns;
          const dim = foc.length > 0 && !foc.includes(si);
          return (
            <g key={si} opacity={dim ? 0.2 : 1}>
              {s.values.map((v: number, i: number) => {
                const grow = interpolate(drawP, [i / (c.x.length + 1), (i + 2) / (c.x.length + 1)], [0, 1], clamp);
                const h = (ih * v * grow) / c.yMax;
                const x = pl + gw * i + gw * 0.15 + bw * si;
                return (
                  <g key={i}>
                    <rect x={x} y={pt + ih - h} width={bw - 6} height={h} rx={8} fill={s.color} />
                    {foc.includes(si) && grow > 0.99 && <text x={x + (bw - 6) / 2} y={pt + ih - h - 12} textAnchor="middle" fontFamily="Be Vietnam Pro" fontWeight={800} fontSize={26} fill={s.color}>{v}</text>}
                  </g>
                );
              })}
            </g>
          );
        })}
        {c.kind !== "bar" && c.series.map((s: any, si: number) => {
          const pts = s.values.map((v: number, i: number) => `${xs(i)},${ys(v)}`).join(" ");
          let len = 0;
          for (let i = 1; i < s.values.length; i++) len += Math.hypot(xs(i) - xs(i - 1), ys(s.values[i]) - ys(s.values[i - 1]));
          const foc: number[] = focus === "all" ? [] : Array.isArray(focus) ? focus : [focus];
          const dim = foc.length > 0 && !foc.includes(si);
          const on = foc.includes(si);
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
          <div key={s.name} style={{ display: "flex", alignItems: "center", gap: 10, fontFamily: FONT, fontWeight: 700, fontSize: 26, color: "#0B2550" }}>
            <div style={{ width: 26, height: 10, borderRadius: 5, background: s.color }} />{s.name}
          </div>
        ))}
      </div>
      {c.note && <div style={{ position: "absolute", right: 30, top: 22, fontFamily: FONT, fontSize: 22, color: "#8A9BB5" }}>{c.note}</div>}
    </div>
  );
};

const SentenceScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  const words = s.text.split(" ");
  const shown = Math.floor(interpolate(lb, [s.textAt, s.hlAt - 0.5], [0, words.length], clamp));
  const typed = words.slice(0, Math.max(shown, lb >= s.hlAt ? words.length : 0)).join(" ");
  const hlOn = lb >= s.hlAt;
  const sc = hlOn ? 1 + 0.04 * Math.exp(-(lb - s.hlAt) * 6) : 1;
  return (
    <AbsoluteFill style={{ padding: "0 80px", top: 860 }}>
      <Pop at={s.focusAt} fpb={fpb} from={0.6}><Chip p={p} size={32}>{s.label}</Chip></Pop>
      <div style={{ marginTop: 22, fontFamily: FONT, fontWeight: 600, fontSize: 56, lineHeight: 1.38, color: p.fg, transform: `scale(${sc})`, transformOrigin: "left top" }}>
        <Hl text={typed} hl={s.hl} on={hlOn} bg={p.accent} fg={p.onAccent} />
        {!hlOn && <span style={{ opacity: Math.floor(lb * 4) % 2 ? 0 : 1, color: p.accent }}>|</span>}
      </div>
      <div style={{ display: "flex", flexDirection: "column", gap: 14, marginTop: 26 }}>
        {(s.explain ?? []).map((e: string, i: number) => (
          <Pop key={i} at={s.explainAt[i]} fpb={fpb} dx={-80} from={0.9}>
            <div style={{ display: "inline-block", fontFamily: FONT, fontWeight: 600, fontSize: 40, lineHeight: 1.35, color: p.cardFg, background: p.card, padding: "12px 26px", borderRadius: 22, boxShadow: "0 8px 24px rgba(0,0,0,0.18)" }}>
              💡 {e}
            </div>
          </Pop>
        ))}
      </div>
    </AbsoluteFill>
  );
};

const RecapScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => (
  <AbsoluteFill style={{ padding: "260px 80px 360px", justifyContent: "center" }}>
    <Pop at={0} fpb={fpb} from={1.8}>
      <div style={{ fontFamily: FONT, fontWeight: 900, fontSize: 84, color: p.fg, marginBottom: 14 }}>{s.title ?? "Tóm tắt nhanh"} 📌</div>
    </Pop>
    <Pop at={0.4} fpb={fpb} dy={20}>
      <div style={{ fontFamily: FONT, fontWeight: 600, fontSize: 38, color: p.muted, marginBottom: 34 }}>{s.sub ?? "Chụp màn hình lại để ôn nhé!"}</div>
    </Pop>
    <div style={{ display: "flex", flexDirection: "column", gap: 22 }}>
      {s.items.map((it: string, i: number) => (
        <Pop key={i} at={s.itemAt[i]} fpb={fpb} dx={-120} from={0.9}>
          <div style={{
            display: "flex", gap: 22, alignItems: "flex-start", fontFamily: FONT, fontWeight: 700, fontSize: 46, lineHeight: 1.32,
            color: p.cardFg, background: p.card, padding: "22px 28px", borderRadius: 26, boxShadow: "0 10px 28px rgba(0,0,0,0.18)",
            transform: `scale(${lb >= s.itemAt[i] && lb < s.itemAt[i] + 1 ? breathe(lb - s.itemAt[i], 0.03) : 1})`,
          }}>
            <span style={{ color: cardHl(p) }}>✔</span><span><Hl text={it} hl={s.hl?.[i] ? [s.hl[i]] : []} color={cardHl(p)} /></span>
          </div>
        </Pop>
      ))}
    </div>
  </AbsoluteFill>
);

const CtaScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  const out = interpolate(lb, [s.beats - 0.6, s.beats], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity: out }}>
      <Pop at={0} fpb={fpb} from={0.3}>
        <div style={{ width: 200, height: 200, borderRadius: 100, background: TRANG, display: "flex", alignItems: "center", justifyContent: "center", marginBottom: 50, boxShadow: "0 10px 30px rgba(0,0,0,0.2)", transform: `scale(${breathe(lb, 0.05)})` }}>
          <Img src={staticFile("images/5_icon_T.png")} style={{ width: 170, height: 170 }} />
        </div>
      </Pop>
      {s.lines.map((l: string, i: number) => (
        <Pop key={i} at={s.lineAt[i]} fpb={fpb} dy={40}>
          <div style={{
            fontFamily: FONT, fontWeight: i === 0 ? 900 : 700, fontSize: i === 0 ? 72 : 46, color: i === 0 ? p.fg : p.accent,
            textAlign: "center", padding: "0 80px", marginBottom: 26, lineHeight: 1.25, textWrap: "balance",
          }}>{l}</div>
        </Pop>
      ))}
      <div style={{ marginTop: 40, fontFamily: FONT, fontWeight: 600, fontSize: 34, color: p.muted }}>Sincere • Simple • Smart</div>
    </AbsoluteFill>
  );
};

const SCENES: Record<string, React.FC<SceneProps>> = {
  hook: HookScene, chat: ChatScene, emoji: EmojiScene, sentence: SentenceScene, recap: RecapScene, cta: CtaScene,
  chart: () => null,
  ...EXTRA_SCENES,
};

// ---------- composition ----------
export const ReelV2: React.FC<ReelV2Props> = (props) => {
  const f = useCurrentFrame();
  const fpb = (FPS_V2 * 60) / props.bpm;
  const beat = f / fpb;
  const sc = props.scenes;
  const total = props.totalBeats ?? sc.reduce((a, s) => a + s.beats, 0);
  const idx = Math.max(0, sc.findIndex((s) => beat >= s.start && beat < s.start + s.beats));
  const cur = sc.findIndex((s) => beat >= s.start && beat < s.start + s.beats) < 0 ? sc[sc.length - 1] : sc[idx];
  const prev = idx > 0 ? sc[idx - 1] : cur;
  const lb = beat - cur.start;
  const p = PALS[cur.pal ?? "navy"] ?? PALS.navy;
  const pp = PALS[prev.pal ?? "navy"] ?? PALS.navy;
  const wipe = interpolate(lb, [0, 0.45], [0, 150], clamp);
  const flashes: number[] = (cur.flash ?? []).map((x: number) => cur.start + x);
  let flash = 0;
  for (const e of [cur.start, ...flashes]) {
    const d = beat - e;
    if (d >= 0 && d < 0.5) flash = Math.max(flash, 0.35 * (1 - d / 0.5));
  }
  const chart = sc.find((s) => s.type === "chart");
  const enter = interpolate(lb, [0.1, 0.45], [0, 1], clamp);
  const S = SCENES[cur.type];
  const tag = cur.type === "hook" || cur.type === "cta" || cur.type === "recap" ? undefined : cur.n;
  return (
    <AbsoluteFill style={{ fontFamily: FONT }}>
      <Bg p={pp} f={f} beat={beat} />
      <AbsoluteFill style={{ clipPath: `circle(${pp === p ? 150 : wipe}% at 50% 50%)` }}>
        <Bg p={p} f={f} beat={beat} />
      </AbsoluteFill>
      {chart && <ChartLayer c={chart} bpm={props.bpm} scenes={sc} beat={beat} />}
      <Sequence key={cur.start} from={Math.round(cur.start * fpb)} layout="none">
        <AbsoluteFill style={{ opacity: enter, transform: `translateY(${(1 - enter) * 50}px)` }}>
          {S && <S s={cur} fpb={fpb} lb={lb} p={p} bpm={props.bpm} />}
        </AbsoluteFill>
      </Sequence>
      <AbsoluteFill style={{ background: TRANG, opacity: flash, pointerEvents: "none" }} />
      <Brand beat={beat} total={total} tag={tag} p={p} />
      {props.audio && <Audio src={staticFile(props.audio)} />}
    </AbsoluteFill>
  );
};
