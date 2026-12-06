import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { FONT } from "../ReviewHocVien/fonts";
import { SceneProps, Pop, Hl, Chip, shakeAt, breathe, clamp, DO, cardHl } from "./ui";
import { Pal } from "./theme";

// ===== Đợt 2 (02/2027): 10 loại cảnh mới cho Gen Z =====
const XANH = "#1FB86A";
const VANG = "#F5B700";
const PAD: React.CSSProperties = { padding: "250px 80px 360px", justifyContent: "center" };
const txt = (size: number, color: string, w = 700): React.CSSProperties => ({ fontFamily: FONT, fontWeight: w, fontSize: size, color, lineHeight: 1.3 });
const Card: React.FC<{ p: Pal; children: React.ReactNode; style?: React.CSSProperties }> = ({ p, children, style }) => (
  <div style={{ background: p.card, color: p.cardFg, borderRadius: 30, padding: "26px 32px", boxShadow: "0 12px 34px rgba(0,0,0,0.2)", fontFamily: FONT, ...style }}>{children}</div>
);
const Note: React.FC<{ p: Pal; children: React.ReactNode; size?: number }> = ({ p, children, size = 42 }) => (
  <div style={{ ...txt(size, p.fg, 600), background: "rgba(127,127,127,0.16)", borderLeft: `10px solid ${p.accent}`, borderRadius: 18, padding: "14px 24px" }}>{children}</div>
);
const Timer: React.FC<{ p: Pal; lb: number; from: number; to: number; bpm: number; size?: number }> = ({ p, lb, from, to, bpm, size = 130 }) => {
  if (lb < from || lb >= to + 1) return null;
  const left = Math.ceil(((to - lb) * 60) / bpm);
  const prog = interpolate(lb, [from, to], [0, 1], clamp);
  const r = size / 2 - 11, C = 2 * Math.PI * r;
  return (
    <div style={{ position: "relative", width: size, height: size, transform: `scale(${breathe(lb, 0.07)})` }}>
      <svg width={size} height={size} style={{ position: "absolute" }}>
        <circle cx={size / 2} cy={size / 2} r={r} stroke="rgba(127,127,127,0.25)" strokeWidth={13} fill="none" />
        <circle cx={size / 2} cy={size / 2} r={r} stroke={p.accent} strokeWidth={13} fill="none" strokeLinecap="round" strokeDasharray={C} strokeDashoffset={C * prog} transform={`rotate(-90 ${size / 2} ${size / 2})`} />
      </svg>
      <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", ...txt(size * 0.48, p.fg, 900) }}>{left > 0 ? left : "!"}</div>
    </div>
  );
};
const Think: React.FC<{ p: Pal; lb: number; s: any; bpm: number; label: string }> = ({ p, lb, s, bpm, label }) =>
  lb >= s.thinkAt && lb < s.revealAt ? (
    <div style={{ display: "flex", alignItems: "center", gap: 24, marginTop: 36, justifyContent: "center" }}>
      <Timer p={p} lb={lb} from={s.thinkAt} to={s.revealAt - 1} bpm={bpm} />
      <div style={txt(42, p.fg, 800)}>{label}</div>
    </div>
  ) : null;

// ---------- 1. Sai ở đâu? ----------
const SpotScene: React.FC<SceneProps> = ({ s, fpb, lb, p, bpm }) => {
  const rev = lb >= s.revealAt;
  const fixed = lb >= s.fixAt;
  const sh = shakeAt(lb, [s.revealAt], 16);
  const toks: string[] = s.sentence.split(" ");
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center", transform: `translate(${sh.x}px,${sh.y}px)` }}>
      <Pop at={0} fpb={fpb} from={1.6}><Chip p={p} size={38}>🔎 SAI Ở ĐÂU?</Chip></Pop>
      {s.context && <Pop at={0.3} fpb={fpb} dy={20}><div style={{ ...txt(36, p.muted, 700), marginTop: 18 }}>{s.context}</div></Pop>}
      <Card p={p} style={{ marginTop: 28, padding: "40px 36px", width: "100%" }}>
        <div style={{ display: "flex", flexWrap: "wrap", gap: "14px 16px", justifyContent: "center" }}>
          {toks.map((tk, i) => {
            const isBad = tk.startsWith("[");
            const [bad, good] = isBad ? tk.replace(/[[\]]/g, "").replace(/_/g, " ").split("|") : [tk, tk];
            const show = lb >= s.wordAt[i];
            if (!show) return null;
            const word = isBad && fixed ? good : bad;
            const style: React.CSSProperties = { ...txt(60, p.cardFg, 700), padding: "2px 10px", borderRadius: 14, position: "relative" };
            if (isBad && rev && !fixed) Object.assign(style, { color: DO, outline: `6px solid ${DO}`, outlineOffset: 4, borderRadius: 40 });
            if (isBad && fixed) Object.assign(style, { color: "#FFFFFF", background: XANH, transform: `scale(${breathe(lb - s.fixAt, 0.08)})` });
            return <span key={i} style={style}>{word}</span>;
          })}
        </div>
      </Card>
      <Think p={p} lb={lb} s={s} bpm={bpm} label="Tìm từ sai! Comment nhé 👇" />
      {rev && (
        <div style={{ marginTop: 40, width: "100%", display: "flex", flexDirection: "column", gap: 18 }}>
          <Pop at={s.revealAt} fpb={fpb} from={2}><div style={{ ...txt(52, DO, 900), textAlign: "center" }}>❌ {s.bad}  →  ✅ {s.good}</div></Pop>
          <Pop at={s.explainAt} fpb={fpb} dy={30}><Note p={p}>💡 {s.explain}</Note></Pop>
        </div>
      )}
    </AbsoluteFill>
  );
};

// ---------- 2. Ghép đôi ----------
const MatchScene: React.FC<SceneProps> = ({ s, fpb, lb, p, bpm }) => {
  const n = s.pairs.length;
  const rowH = 128, top0 = 120;
  const rev = lb >= s.revealAt;
  const colors = ["#FB8F2C", "#2BA8E0", "#FF4E8A", "#1FB86A", "#8B5CF6"];
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center" }}>
      <Pop at={0} fpb={fpb} from={1.6}><div style={{ ...txt(60, p.fg, 900), textAlign: "center", textWrap: "balance" }}>{s.title}</div></Pop>
      <div style={{ position: "relative", width: 940, height: top0 + n * rowH, marginTop: 10 }}>
        <svg width={940} height={top0 + n * rowH} style={{ position: "absolute" }}>
          {s.pairs.map((_: any, i: number) => {
            const j = s.order.indexOf(i);
            const a = s.lineAt[i];
            const prog = interpolate(lb, [a, a + 0.5], [0, 1], clamp);
            if (!rev || prog <= 0) return null;
            const x1 = 420, y1 = top0 + i * rowH + 50, x2 = 520, y2 = top0 + j * rowH + 50;
            return <line key={i} x1={x1} y1={y1} x2={x1 + (x2 - x1) * prog} y2={y1 + (y2 - y1) * prog} stroke={colors[i % 5]} strokeWidth={10} strokeLinecap="round" />;
          })}
        </svg>
        {s.pairs.map((pr: string[], i: number) => (
          <div key={"l" + i} style={{ position: "absolute", left: 0, top: top0 + i * rowH, width: 420 }}>
            <Pop at={s.leftAt[i]} fpb={fpb} dx={-60} from={0.9}>
              <div style={{ ...txt(40, p.cardFg, 800), background: p.card, borderRadius: 22, padding: "16px 18px", minHeight: 100, display: "flex", alignItems: "center", boxShadow: "0 8px 20px rgba(0,0,0,0.15)", borderRight: rev && lb >= s.lineAt[i] ? `10px solid ${colors[i % 5]}` : undefined }}>{pr[0]}</div>
            </Pop>
          </div>
        ))}
        {s.order.map((k: number, j: number) => (
          <div key={"r" + j} style={{ position: "absolute", left: 520, top: top0 + j * rowH, width: 420 }}>
            <Pop at={s.rightAt[j]} fpb={fpb} dx={60} from={0.9}>
              <div style={{ ...txt(36, p.cardFg, 700), background: p.card, borderRadius: 22, padding: "16px 18px", minHeight: 100, display: "flex", alignItems: "center", boxShadow: "0 8px 20px rgba(0,0,0,0.15)", borderLeft: rev && lb >= s.lineAt[k] ? `10px solid ${colors[k % 5]}` : undefined }}>{s.pairs[k][1]}</div>
            </Pop>
          </div>
        ))}
        <div style={{ position: "absolute", top: 20, left: 0, ...txt(32, p.muted, 800) }}>{s.leftLabel ?? "CỤM TỪ"}</div>
        <div style={{ position: "absolute", top: 20, left: 520, ...txt(32, p.muted, 800) }}>{s.rightLabel ?? "NGHĨA"}</div>
      </div>
      <Think p={p} lb={lb} s={s} bpm={bpm} label="Nối thử trong đầu nhé! 🧠" />
      {rev && s.note && <Pop at={s.noteAt} fpb={fpb} dy={30} style={{ width: "100%", marginTop: 20 }}><Note p={p}>💡 {s.note}</Note></Pop>}
    </AbsoluteFill>
  );
};

// ---------- 3. Xếp hạng Band ----------
const RankScene: React.FC<SceneProps> = ({ s, fpb, lb, p, bpm }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const n = s.items.length;
  const rev = lb >= s.revealAt;
  const H = s.items.some((it: any) => it.t.length > 68) ? 292 : 230;
  const sp = rev ? spring({ frame: f - s.revealAt * fpb, fps, config: { damping: 14 } }) : 0;
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center" }}>
      <Pop at={0} fpb={fpb} from={1.6}><Chip p={p} size={34}>XẾP HẠNG BAND</Chip></Pop>
      <Pop at={0.3} fpb={fpb} dy={20}><div style={{ ...txt(50, p.fg, 900), marginTop: 18, textAlign: "center", textWrap: "balance" }}>{s.question}</div></Pop>
      <div style={{ position: "relative", width: 920, height: n * H, marginTop: 30 }}>
        {s.items.map((it: any, k: number) => {
          const shown = s.order.indexOf(k); // vị trí hiển thị ban đầu
          const target = n - 1 - k; // band cao nhất ở trên cùng
          const y = interpolate(sp, [0, 1], [shown * H, target * H]);
          const label = String.fromCharCode(65 + shown);
          return (
            <div key={k} style={{ position: "absolute", left: 0, top: y, width: 920 }}>
              <Pop at={s.itemAt[shown]} fpb={fpb} dx={-80} from={0.9}>
                <Card p={p} style={{ padding: "20px 24px", display: "flex", gap: 20, alignItems: "flex-start", minHeight: H - 30 }}>
                  <div style={{ ...txt(40, rev ? "#FFFFFF" : p.chipFg, 900), background: rev ? [DO, VANG, XANH][Math.min(k, 2)] : p.chip, borderRadius: 16, padding: "6px 14px", whiteSpace: "nowrap", flexShrink: 0 }}>
                    {rev ? `Band ${it.band}` : label}
                  </div>
                  <div>
                    <div style={txt(40, p.cardFg, 600)}><Hl text={it.t} hl={rev ? it.hl ?? [] : []} color={cardHl(p)} /></div>
                    {rev && lb >= s.whyAt && <div style={{ ...txt(32, "#7A8AA6", 600), marginTop: 6 }}>{it.why}</div>}
                  </div>
                </Card>
              </Pop>
            </div>
          );
        })}
      </div>
      <Think p={p} lb={lb} s={s} bpm={bpm} label="Comment thứ tự của bạn 👇" />
    </AbsoluteFill>
  );
};

// ---------- 4. Học qua tin nhắn ----------
const ConvoScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  const shown = s.msgs.filter((_: any, i: number) => lb >= s.msgAt[i]).length;
  const typingNext = shown < s.msgs.length && lb >= s.msgAt[shown] - 0.6;
  return (
    <AbsoluteFill style={{ padding: "230px 60px 330px", justifyContent: "center" }}>
      <div style={{ background: "rgba(255,255,255,0.96)", borderRadius: 44, overflow: "hidden", boxShadow: "0 20px 60px rgba(0,0,0,0.3)" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 18, padding: "20px 28px", background: "#F1F4F9", borderBottom: "2px solid #E2E8F0" }}>
          <div style={{ fontSize: 60 }}>{s.avatar}</div>
          <div>
            <div style={txt(38, "#0F172A", 800)}>{s.name}</div>
            <div style={txt(26, "#22A06B", 600)}>● đang hoạt động</div>
          </div>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 14, padding: "26px 24px", minHeight: 760, justifyContent: "flex-end" }}>
          {s.msgs.slice(0, shown).map((m: any, i: number) => (
            <Pop key={i} at={s.msgAt[i]} fpb={fpb} dy={30} from={0.85} style={{ alignSelf: m.side === "r" ? "flex-end" : "flex-start", maxWidth: "82%" }}>
              <div style={{
                ...txt(40, m.side === "r" ? "#FFFFFF" : "#0F172A", 600), background: m.side === "r" ? "#2F80ED" : "#EEF1F6",
                padding: "16px 24px", borderRadius: 30, borderBottomRightRadius: m.side === "r" ? 8 : 30, borderBottomLeftRadius: m.side === "r" ? 30 : 8,
              }}>
                <Hl text={m.text} hl={lb >= s.notesAt[0] ? m.hl ?? [] : []} bg={p.accent} fg={p.onAccent} />
              </div>
            </Pop>
          ))}
          {typingNext && (
            <div style={{ alignSelf: s.msgs[shown].side === "r" ? "flex-end" : "flex-start", display: "flex", gap: 10, background: "#EEF1F6", padding: "18px 24px", borderRadius: 30 }}>
              {[0, 1, 2].map((i) => <div key={i} style={{ width: 16, height: 16, borderRadius: 8, background: "#94A3B8", transform: `translateY(${Math.sin(lb * 12 - i) * 5}px)` }} />)}
            </div>
          )}
        </div>
      </div>
      <div style={{ display: "flex", flexDirection: "column", gap: 12, marginTop: 24 }}>
        {s.notes.map((nt: string, i: number) => (
          <Pop key={i} at={s.notesAt[i]} fpb={fpb} dx={-60} from={0.9}>
            <div style={{ ...txt(38, p.cardFg, 700), background: p.card, display: "inline-block", padding: "10px 22px", borderRadius: 20, boxShadow: "0 6px 16px rgba(0,0,0,0.15)" }}>💡 {nt}</div>
          </Pop>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// ---------- 5. Vòng quay ----------
const WheelScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  const n = s.segments.length;
  const seg = 360 / n;
  const final = 360 * 5 + (360 - (s.target * seg + seg / 2));
  const t = interpolate(lb, [s.spinFrom, s.spinTo], [0, 1], clamp);
  const ease = 1 - Math.pow(1 - t, 3);
  const rot = final * ease;
  const landed = lb >= s.spinTo;
  const cols = ["#FB8F2C", "#2BA8E0", "#FF4E8A", "#1FB86A", "#8B5CF6", "#F5B700", "#14B8A6", "#EF4444"];
  const R = 330;
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center" }}>
      <Pop at={0} fpb={fpb} from={1.6}><Chip p={p} size={36}>🎡 {s.label ?? "VÒNG QUAY TỪ VỰNG"}</Chip></Pop>
      {!landed || lb < s.cardAt ? (
        <div style={{ position: "relative", width: 2 * R, height: 2 * R + 40, marginTop: 30 }}>
          <div style={{ position: "absolute", left: R - 30, top: 0, width: 0, height: 0, borderLeft: "30px solid transparent", borderRight: "30px solid transparent", borderTop: `56px solid ${p.fg}`, zIndex: 2 }} />
          <svg width={2 * R} height={2 * R} style={{ position: "absolute", top: 40, transform: `rotate(${rot}deg)` }}>
            {s.segments.map((label: string, i: number) => {
              const a0 = ((i * seg - 90) * Math.PI) / 180, a1 = (((i + 1) * seg - 90) * Math.PI) / 180;
              const am = (((i + 0.5) * seg - 90) * Math.PI) / 180;
              const d = `M ${R} ${R} L ${R + R * Math.cos(a0)} ${R + R * Math.sin(a0)} A ${R} ${R} 0 0 1 ${R + R * Math.cos(a1)} ${R + R * Math.sin(a1)} Z`;
              return (
                <g key={i}>
                  <path d={d} fill={cols[i % cols.length]} stroke="#FFFFFF" strokeWidth={6} />
                  <text x={R + R * 0.62 * Math.cos(am)} y={R + R * 0.62 * Math.sin(am)} fill="#FFFFFF" fontFamily="Be Vietnam Pro" fontWeight={900} fontSize={34} textAnchor="middle" dominantBaseline="middle"
                    transform={`rotate(${(i + 0.5) * seg} ${R + R * 0.62 * Math.cos(am)} ${R + R * 0.62 * Math.sin(am)})`}>{label}</text>
                </g>
              );
            })}
            <circle cx={R} cy={R} r={50} fill="#FFFFFF" />
          </svg>
          {landed && (
            <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", top: 40 }}>
              <Pop at={s.spinTo} fpb={fpb} from={3}><div style={{ ...txt(70, "#FFFFFF", 900), background: cols[s.target % cols.length], padding: "10px 30px", borderRadius: 24, boxShadow: "0 10px 30px rgba(0,0,0,0.3)" }}>{s.segments[s.target]}</div></Pop>
            </div>
          )}
        </div>
      ) : (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 28, marginTop: 30, width: "100%" }}>
          <Pop at={s.cardAt} fpb={fpb} from={2.2}><div style={{ ...txt(88, p.accent, 900), textAlign: "center", textWrap: "balance" }}>{s.term}</div></Pop>
          <Pop at={s.cardAt + 1} fpb={fpb} dy={30}><div style={{ ...txt(46, p.cardFg, 700), background: p.card, padding: "14px 32px", borderRadius: 40 }}>= {s.vi}</div></Pop>
          <Pop at={s.exAt} fpb={fpb} dy={30} style={{ width: "100%" }}><Note p={p} size={46}>🗣️ <Hl text={s.ex} hl={[s.exHl ?? s.term]} color={p.accent} /></Note></Pop>
        </div>
      )}
    </AbsoluteFill>
  );
};

// ---------- 6. Wordle ----------
const wordleColors = (guess: string, ans: string) => {
  const res = Array(guess.length).fill("gray");
  const left: Record<string, number> = {};
  for (let i = 0; i < ans.length; i++) if (guess[i] === ans[i]) res[i] = "green"; else left[ans[i]] = (left[ans[i]] ?? 0) + 1;
  for (let i = 0; i < guess.length; i++) if (res[i] !== "green" && left[guess[i]]) { res[i] = "yellow"; left[guess[i]]--; }
  return res;
};
const WordleScene: React.FC<SceneProps> = ({ s, fpb, lb, p, bpm }) => {
  const ans: string = s.answer.toUpperCase();
  const rows: string[] = [...s.guesses.map((g: string) => g.toUpperCase()), ans];
  const rev = lb >= s.revealAt;
  const C: Record<string, string> = { green: "#22A35A", yellow: "#E5B300", gray: "#7B8494" };
  const size = Math.min(150, Math.floor(820 / ans.length));
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center" }}>
      <Pop at={0} fpb={fpb} from={1.6}><Chip p={p} size={36}>🟩 ĐOÁN TỪ {ans.length} CHỮ</Chip></Pop>
      <div style={{ display: "flex", flexDirection: "column", gap: 14, marginTop: 30 }}>
        {rows.map((w, r) => {
          const last = r === rows.length - 1;
          const cols = wordleColors(w, ans);
          return (
            <div key={r} style={{ display: "flex", gap: 12 }}>
              {w.split("").map((ch, i) => {
                const flipAt = last ? s.revealAt + i * 0.25 : s.rowAt[r] + i * 0.25;
                const pr = interpolate(lb, [flipAt, flipAt + 0.25], [0, 1], clamp);
                const flipped = pr >= 0.5;
                const showLetter = !last || rev;
                return (
                  <div key={i} style={{
                    width: size, height: size, borderRadius: 14, display: "flex", alignItems: "center", justifyContent: "center",
                    background: flipped ? C[cols[i]] : "rgba(255,255,255,0.9)", border: flipped ? "none" : "5px solid #CBD5E1",
                    transform: `scaleY(${Math.abs(1 - 2 * pr) || 0.02})`, ...txt(size * 0.55, flipped ? "#FFFFFF" : "#0F172A", 900),
                  }}>{showLetter && (lb >= flipAt || last) ? (last && !flipped ? "" : ch) : ""}</div>
                );
              })}
            </div>
          );
        })}
      </div>
      {lb >= s.hintAt && !rev && <Pop at={s.hintAt} fpb={fpb} dy={30} style={{ marginTop: 30, width: "100%" }}><Note p={p}>🔑 Gợi ý: {s.hint}</Note></Pop>}
      <Think p={p} lb={lb} s={s} bpm={bpm} label="Comment đáp án! 👇" />
      {rev && (
        <div style={{ marginTop: 30, width: "100%", display: "flex", flexDirection: "column", gap: 16, alignItems: "center" }}>
          <Pop at={s.viAt} fpb={fpb} dy={30}><div style={{ ...txt(48, p.cardFg, 800), background: p.card, padding: "12px 30px", borderRadius: 40, textAlign: "center" }}>{ans.toLowerCase()} = {s.vi}</div></Pop>
          <Pop at={s.exAt} fpb={fpb} dy={30} style={{ width: "100%" }}><Note p={p} size={42}>🗣️ <Hl text={s.ex} hl={[s.exHl ?? s.answer.toLowerCase()]} color={p.accent} /></Note></Pop>
        </div>
      )}
    </AbsoluteFill>
  );
};

// ---------- 7. Tier list ----------
const TierScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  const tiers = ["S", "A", "B", "C"];
  const tc: Record<string, string> = { S: "#FF5C5C", A: "#FF9F43", B: "#FECA57", C: "#7ED6A5" };
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center" }}>
      <Pop at={0} fpb={fpb} from={1.6}><div style={{ ...txt(58, p.fg, 900), textAlign: "center", textWrap: "balance" }}>{s.title}</div></Pop>
      <div style={{ width: "100%", marginTop: 26, borderRadius: 24, overflow: "hidden", boxShadow: "0 14px 40px rgba(0,0,0,0.25)" }}>
        {tiers.map((t) => (
          <div key={t} style={{ display: "flex", minHeight: 150, background: "rgba(20,24,40,0.88)", borderBottom: "3px solid rgba(255,255,255,0.12)" }}>
            <div style={{ width: 130, flexShrink: 0, display: "flex", alignItems: "center", justifyContent: "center", background: tc[t], ...txt(70, "#1A1A1A", 900) }}>{t}</div>
            <div style={{ display: "flex", flexWrap: "wrap", gap: 12, padding: 14, alignItems: "center", alignContent: "center" }}>
              {s.items.map((it: any, i: number) =>
                it.tier === t && lb >= s.itemAt[i] ? (
                  <Pop key={i} at={s.itemAt[i]} fpb={fpb} dy={-120} from={1.3}>
                    <div style={{ ...txt(38, "#0F172A", 800), background: "#FFFFFF", padding: "10px 18px", borderRadius: 14 }}>{it.t}</div>
                  </Pop>
                ) : null,
              )}
            </div>
          </div>
        ))}
      </div>
      {s.items.map((it: any, i: number) =>
        it.vi && lb >= s.itemAt[i] && (i === s.items.length - 1 || lb < s.itemAt[i + 1]) && lb < s.noteAt ? (
          <Pop key={"v" + i} at={s.itemAt[i] + 0.4} fpb={fpb} dy={20} style={{ marginTop: 22, width: "100%" }}>
            <div style={{ ...txt(40, p.fg, 700), textAlign: "center" }}>{it.t}: <span style={{ color: p.accent }}>{it.vi}</span></div>
          </Pop>
        ) : null,
      )}
      {s.note && lb >= s.noteAt && <Pop at={s.noteAt} fpb={fpb} dy={30} style={{ marginTop: 22, width: "100%" }}><Note p={p}>💡 {s.note}</Note></Pop>}
    </AbsoluteFill>
  );
};

// ---------- 8. Ai nói đúng? ----------
const VersusScene: React.FC<SceneProps> = ({ s, fpb, lb, p, bpm }) => {
  const rev = lb >= s.revealAt;
  const sh = shakeAt(lb, [s.revealAt], 14);
  const side = (k: "a" | "b", i: number) => {
    const c = s[k];
    const win = rev && s.answer === k;
    const lose = rev && s.answer !== k;
    return (
      <Pop at={s.sayAt[i]} fpb={fpb} dx={k === "a" ? -100 : 100} from={0.9}>
        <div style={{ display: "flex", flexDirection: k === "a" ? "row" : "row-reverse", alignItems: "flex-start", gap: 18, opacity: lose ? 0.55 : 1, transform: lose ? `translate(${sh.x}px,0)` : `scale(${win ? breathe(lb - s.revealAt, 0.05) : 1})` }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", flexShrink: 0, width: 150 }}>
            <div style={{ fontSize: 54, height: 66 }}>{win ? "👑" : lose ? "❌" : ""}</div>
            <div style={{ fontSize: 110, lineHeight: 1 }}>{c.emoji}</div>
            <div style={{ ...txt(32, p.fg, 800), marginTop: 6 }}>{c.name}</div>
          </div>
          <div style={{ ...txt(46, win ? "#FFFFFF" : p.cardFg, 700), background: win ? XANH : p.card, padding: "22px 28px", borderRadius: 30, marginTop: 50, boxShadow: "0 10px 26px rgba(0,0,0,0.18)", textDecoration: lose ? "line-through" : "none", textDecorationColor: DO }}>{c.text}</div>
        </div>
      </Pop>
    );
  };
  return (
    <AbsoluteFill style={PAD}>
      <Pop at={0} fpb={fpb} from={1.6} style={{ alignSelf: "center" }}><Chip p={p} size={38}>⚔️ AI NÓI ĐÚNG?</Chip></Pop>
      {s.q && <Pop at={0.3} fpb={fpb} dy={20}><div style={{ ...txt(44, p.fg, 800), textAlign: "center", marginTop: 18 }}>{s.q}</div></Pop>}
      <div style={{ display: "flex", flexDirection: "column", gap: 30, marginTop: 30 }}>
        {side("a", 0)}
        {side("b", 1)}
      </div>
      <Think p={p} lb={lb} s={s} bpm={bpm} label="Comment A hay B? 👇" />
      {rev && <Pop at={s.explainAt} fpb={fpb} dy={30} style={{ marginTop: 34 }}><Note p={p} size={44}>💡 {s.explain}</Note></Pop>}
      {rev && s.ex && <Pop at={s.exAt} fpb={fpb} dy={30} style={{ marginTop: 18 }}><div style={{ ...txt(40, p.fg, 600), fontStyle: "italic" }}>🗣️ <Hl text={s.ex} hl={s.exHl ?? []} color={p.accent} /></div></Pop>}
    </AbsoluteFill>
  );
};

// ---------- 9. Trọng âm ----------
const StressScene: React.FC<SceneProps> = ({ s, fpb, lb, p, bpm }) => {
  const rev = lb >= s.revealAt;
  const n = s.syll.length;
  const bounce = rev && lb >= s.readAt ? Math.floor((lb - s.readAt) * 2) % (n + 1) : -1;
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center" }}>
      <Pop at={0} fpb={fpb} from={1.6}><Chip p={p} size={36}>🎵 TRỌNG ÂM Ở ĐÂU?</Chip></Pop>
      <Pop at={0.3} fpb={fpb} from={2}><div style={{ ...txt(96, p.fg, 900), marginTop: 26 }}>{s.word}</div></Pop>
      {s.vi && <div style={{ ...txt(40, p.muted, 600), marginTop: 6 }}>{s.vi}</div>}
      <div style={{ display: "flex", gap: 16, marginTop: 44, alignItems: "flex-end" }}>
        {s.syll.map((sy: string, i: number) => {
          const st = rev && i === s.stress;
          const b = bounce === i ? -30 : 0;
          return (
            <Pop key={i} at={s.syllAt[i]} fpb={fpb} from={0.3}>
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10, transform: `translateY(${b}px)` }}>
                <div style={{
                  ...txt(st ? 92 : 64, st ? p.onAccent : p.cardFg, 900), background: st ? p.accent : p.card, borderRadius: 24, padding: st ? "16px 28px" : "14px 22px",
                  boxShadow: "0 10px 24px rgba(0,0,0,0.2)", transform: `scale(${st ? breathe(lb - s.revealAt, 0.08) : 1})`,
                }}>{st ? sy.toUpperCase() : sy}</div>
                <div style={txt(34, p.muted, 800)}>{i + 1}</div>
              </div>
            </Pop>
          );
        })}
      </div>
      <Think p={p} lb={lb} s={s} bpm={bpm} label="Âm tiết số mấy? 👇" />
      {rev && s.tip && <Pop at={s.tipAt} fpb={fpb} dy={30} style={{ marginTop: 44, width: "100%" }}><Note p={p} size={44}>💡 <Hl text={s.tip} hl={s.tipHl ?? []} color={p.accent} /></Note></Pop>}
    </AbsoluteFill>
  );
};

// ---------- 10. Top 5 ----------
const Top5Scene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  let cur = -1;
  s.itemAt.forEach((a: number, i: number) => { if (lb >= a) cur = i; });
  const n = s.items.length;
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center" }}>
      <Pop at={0} fpb={fpb} from={1.6}><div style={{ ...txt(58, p.fg, 900), textAlign: "center", textWrap: "balance" }}>{s.title}</div></Pop>
      <div style={{ display: "flex", flexDirection: "column", gap: 14, marginTop: 30, width: "100%" }}>
        {s.items.map((it: any, i: number) =>
          lb >= s.itemAt[i] ? (
            <Pop key={i} at={s.itemAt[i]} fpb={fpb} dx={-120} from={i === cur ? 1.4 : 1}>
              <div style={{ display: "flex", alignItems: "center", gap: 20, background: i === cur ? p.card : "rgba(127,127,127,0.18)", borderRadius: 24, padding: i === cur ? "20px 24px" : "10px 20px", boxShadow: i === cur ? "0 12px 30px rgba(0,0,0,0.25)" : "none" }}>
                <div style={{ ...txt(i === cur ? 76 : 44, i === cur ? cardHl(p) : p.fg, 900), width: i === cur ? 110 : 70, textAlign: "center", flexShrink: 0 }}>#{n - i}</div>
                <div>
                  <div style={txt(i === cur ? 50 : 38, i === cur ? p.cardFg : p.fg, 800)}>{it.t}</div>
                  {i === cur && it.sub && lb >= s.itemAt[i] + 0.75 && <div style={{ ...txt(36, "#5B6B85", 600), marginTop: 4 }}>{it.sub}</div>}
                </div>
              </div>
            </Pop>
          ) : null,
        )}
      </div>
    </AbsoluteFill>
  );
};

export const SCENES3: Record<string, React.FC<SceneProps>> = {
  spot: SpotScene, match: MatchScene, rank: RankScene, convo: ConvoScene, wheel: WheelScene,
  wordle: WordleScene, tier: TierScene, versus: VersusScene, stress: StressScene, top5: Top5Scene,
};
