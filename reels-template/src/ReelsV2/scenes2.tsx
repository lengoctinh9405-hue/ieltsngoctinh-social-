import React from "react";
import { AbsoluteFill, interpolate } from "remotion";
import { FONT } from "../ReviewHocVien/fonts";
import { SceneProps, Pop, Hl, Chip, shakeAt, breathe, clamp, DO, cardHl } from "./ui";
import { Pal } from "./theme";
import { SCENES3 } from "./scenes3";

// ===== Các loại cảnh bổ sung cho Reels v2 =====
const XANH = "#1FB86A";
const PAD: React.CSSProperties = { padding: "250px 80px 360px", justifyContent: "center" };
const txt = (size: number, color: string, w = 700): React.CSSProperties => ({ fontFamily: FONT, fontWeight: w, fontSize: size, color, lineHeight: 1.32 });
const Card: React.FC<{ p: Pal; children: React.ReactNode; style?: React.CSSProperties }> = ({ p, children, style }) => (
  <div style={{ background: p.card, color: p.cardFg, borderRadius: 30, padding: "26px 32px", boxShadow: "0 12px 34px rgba(0,0,0,0.2)", fontFamily: FONT, ...style }}>{children}</div>
);

// Đồng hồ đếm ngược nhỏ (dùng chung cho myth / choice / evidence)
const Countdown: React.FC<{ p: Pal; lb: number; from: number; to: number; bpm: number; size?: number }> = ({ p, lb, from, to, bpm, size = 150 }) => {
  if (lb < from || lb >= to + 1) return null;
  const secLeft = Math.ceil(((to - lb) * 60) / bpm);
  const prog = interpolate(lb, [from, to], [0, 1], clamp);
  const r = size / 2 - 12, C = 2 * Math.PI * r;
  return (
    <div style={{ position: "relative", width: size, height: size, transform: `scale(${breathe(lb, 0.06)})` }}>
      <svg width={size} height={size} style={{ position: "absolute" }}>
        <circle cx={size / 2} cy={size / 2} r={r} stroke="rgba(127,127,127,0.25)" strokeWidth={14} fill="none" />
        <circle cx={size / 2} cy={size / 2} r={r} stroke={p.accent} strokeWidth={14} fill="none" strokeLinecap="round" strokeDasharray={C} strokeDashoffset={C * prog} transform={`rotate(-90 ${size / 2} ${size / 2})`} />
      </svg>
      <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", ...txt(size * 0.48, p.fg, 900) }}>{secLeft > 0 ? secLeft : "!"}</div>
    </div>
  );
};

// ---------- POV (meme) ----------
const PovScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  const sh = shakeAt(lb, s.itemAt ?? [], 12);
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center", transform: `translate(${sh.x}px,${sh.y}px)` }}>
      <Pop at={0} fpb={fpb} from={1.6}><Chip p={p} size={44}>POV</Chip></Pop>
      <Pop at={0.5} fpb={fpb} dy={40} style={{ marginTop: 26 }}>
        <div style={{ ...txt(66, p.fg, 900), textAlign: "center", textWrap: "balance" }}>{s.pov}</div>
      </Pop>
      <Pop at={s.emojiAt} fpb={fpb} from={0.1} style={{ marginTop: 24 }}>
        <div style={{ fontSize: 190, transform: `rotate(${Math.sin(lb * 4) * 10}deg) scale(${breathe(lb, 0.08)})` }}>{s.emoji}</div>
      </Pop>
      <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: "30px 26px", width: 940, marginTop: 10 }}>
        {(s.items ?? []).map((it: string, i: number) => {
          const ang = (((i * 37) % 14) - 7) * (it.length > 18 ? 0.3 : 1);
          return (
            <Pop key={i} at={s.itemAt[i]} fpb={fpb} from={2.5}>
              <div style={{ ...txt(44, "#FFFFFF", 800), background: i % 2 ? DO : "#FF7A30", padding: "12px 24px", borderRadius: 18, transform: `rotate(${ang}deg)`, boxShadow: "0 8px 20px rgba(0,0,0,0.25)", maxWidth: 900 }}>{it}</div>
            </Pop>
          );
        })}
      </div>
      {s.punch && (
        <Pop at={s.punchAt} fpb={fpb} dy={40}>
          <div style={{ ...txt(50, p.fg, 800), textAlign: "center", background: "rgba(127,127,127,0.18)", padding: "16px 30px", borderRadius: 24 }}>{s.punch}</div>
        </Pop>
      )}
    </AbsoluteFill>
  );
};

// ---------- Swap: cụm kém → cụm tốt ----------
const SwapScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => (
  <AbsoluteFill style={PAD}>
    <Pop at={0} fpb={fpb} from={1.6}><div style={{ ...txt(64, p.fg, 900), marginBottom: 34, textWrap: "balance" }}>{s.title}</div></Pop>
    <div style={{ display: "flex", flexDirection: "column", gap: 26 }}>
      {s.rows.map((r: any, i: number) => {
        const struck = lb >= s.goodAt[i];
        return (
          <div key={i} style={{ display: "flex", flexDirection: "column", gap: 8 }}>
            <div style={{ display: "flex", alignItems: "center", gap: 18, flexWrap: "wrap" }}>
              <Pop at={s.rowAt[i]} fpb={fpb} dx={-80} from={0.9}>
                <div style={{ ...txt(46, "#3A4660", 700), textDecoration: struck ? "line-through" : "none", textDecorationColor: DO, textDecorationThickness: 6, opacity: struck ? 0.75 : 1, background: "rgba(255,255,255,0.85)", padding: "10px 22px", borderRadius: 16 }}>{r.bad}</div>
              </Pop>
              <Pop at={s.goodAt[i]} fpb={fpb} from={2}>
                <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
                  <span style={{ ...txt(50, p.accent, 900) }}>→</span>
                  <div style={{ ...txt(50, p.onAccent, 800), background: p.accent, padding: "10px 24px", borderRadius: 16, transform: `scale(${lb >= s.goodAt[i] && lb < s.goodAt[i] + 1 ? breathe(lb - s.goodAt[i], 0.05) : 1})` }}>{r.good}</div>
                </div>
              </Pop>
            </div>
            {r.vi && (
              <Pop at={s.goodAt[i] + 0.5} fpb={fpb} dy={20}><div style={{ ...txt(36, p.fg, 600), paddingLeft: 8 }}>{r.vi}</div></Pop>
            )}
          </div>
        );
      })}
    </div>
    {s.ex && (
      <Pop at={s.exAt} fpb={fpb} dy={40} style={{ marginTop: 40 }}>
        <Card p={p}><div style={txt(44, p.cardFg, 600)}>🗣️ <Hl text={s.ex} hl={s.exHl ?? s.rows.map((r: any) => r.good)} color={cardHl(p)} /></div></Card>
      </Pop>
    )}
  </AbsoluteFill>
);

// ---------- Myth vs Fact ----------
const MythScene: React.FC<SceneProps> = ({ s, fpb, lb, p, bpm }) => {
  const rev = lb >= s.revealAt;
  const isMyth = s.answer === "MYTH";
  const sh = shakeAt(lb, [s.revealAt], 18);
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center", transform: `translate(${sh.x}px,${sh.y}px)` }}>
      <Pop at={0} fpb={fpb} dy={50} from={0.8}>
        <Card p={p} style={{ position: "relative", padding: "36px 40px" }}>
          <div style={{ ...txt(32, p.accent, 900), marginBottom: 10 }}>BẠN TỪNG NGHE…</div>
          <div style={{ ...txt(58, p.cardFg, 800), textWrap: "balance" }}>“{s.claim}”</div>
          {rev && (
            <div style={{ position: "absolute", right: -16, bottom: -86 }}>
              <Pop at={s.revealAt} fpb={fpb} from={3}>
                <div style={{ ...txt(76, isMyth ? DO : XANH, 900), border: `8px solid ${isMyth ? DO : XANH}`, borderRadius: 18, padding: "4px 26px", transform: "rotate(-10deg)", background: "rgba(255,255,255,0.92)" }}>
                  {isMyth ? "MYTH ❌" : "FACT ✅"}
                </div>
              </Pop>
            </div>
          )}
        </Card>
      </Pop>
      {!rev && (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 30, marginTop: 60 }}>
          <Pop at={s.btnAt} fpb={fpb} dy={30}>
            <div style={{ display: "flex", gap: 30 }}>
              <div style={{ ...txt(54, "#FFFFFF", 900), background: DO, padding: "18px 40px", borderRadius: 26 }}>MYTH ❌</div>
              <div style={{ ...txt(54, "#FFFFFF", 900), background: XANH, padding: "18px 40px", borderRadius: 26 }}>FACT ✅</div>
            </div>
          </Pop>
          <Countdown p={p} lb={lb} from={s.thinkAt} to={s.revealAt - 1} bpm={bpm} />
          {lb >= s.thinkAt && <div style={txt(38, p.muted, 600)}>Comment “MYTH” hay “FACT” trước nhé!</div>}
        </div>
      )}
      {rev && (
        <div style={{ display: "flex", flexDirection: "column", gap: 20, marginTop: 120, width: "100%" }}>
          {s.explain.map((e: string, i: number) => (
            <Pop key={i} at={s.explainAt[i]} fpb={fpb} dx={-80} from={0.9}>
              <div style={{ ...txt(46, p.fg, 600), background: "rgba(127,127,127,0.16)", borderLeft: `10px solid ${p.accent}`, borderRadius: 18, padding: "16px 26px" }}>{e}</div>
            </Pop>
          ))}
          {s.source && <Pop at={s.sourceAt} fpb={fpb} dy={20}><div style={txt(32, p.muted, 600)}>Nguồn: {s.source}</div></Pop>}
        </div>
      )}
    </AbsoluteFill>
  );
};

// ---------- Mổ xẻ 1 câu ----------
const DissectScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  let active = -1;
  s.chunkAt.forEach((a: number, i: number) => { if (lb >= a) active = i; });
  const all = lb >= s.allAt;
  const hl = all ? s.chunks.map((c: any) => c.t) : active >= 0 ? [s.chunks[active].t] : [];
  const c = active >= 0 && !all ? s.chunks[active] : null;
  return (
    <AbsoluteFill style={PAD}>
      <Pop at={0} fpb={fpb} from={0.6}><Chip p={p} size={34}>{s.label ?? "CÂU BAND 8"}</Chip></Pop>
      <Pop at={0.3} fpb={fpb} dy={40} style={{ marginTop: 24 }}>
        <Card p={p} style={{ padding: "32px 36px" }}>
          <div style={txt(54, p.cardFg, 600)}><Hl text={s.sentence} hl={hl} bg={p.accent} fg={p.onAccent} /></div>
        </Card>
      </Pop>
      <div style={{ minHeight: 360, marginTop: 40 }}>
        {c && (
          <Pop key={active} at={s.chunkAt[active]} fpb={fpb} dy={50} from={0.8}>
            <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
              <div style={{ ...txt(64, p.accent, 900) }}>{c.t}</div>
              <div style={{ ...txt(34, p.chipFg, 800), background: p.chip, alignSelf: "flex-start", padding: "6px 20px", borderRadius: 20 }}>{c.label}</div>
              <div style={{ ...txt(48, p.fg, 600) }}>{c.vi}</div>
            </div>
          </Pop>
        )}
        {all && (
          <Pop at={s.allAt} fpb={fpb} from={1.5}>
            <div style={{ ...txt(58, p.fg, 900), textAlign: "center", marginTop: 20 }}>{s.final ?? "Ghép lại = câu Band 8 ✨"}</div>
          </Pop>
        )}
      </div>
    </AbsoluteFill>
  );
};

// ---------- Reading passage / Listening transcript ----------
const EvidenceScene: React.FC<SceneProps> = ({ s, fpb, lb, p, bpm }) => {
  const rev = lb >= s.revealAt;
  const sh = shakeAt(lb, [s.revealAt], 12);
  const mark = (t: string) => {
    const hl = rev && s.evidence ? [s.evidence] : [];
    if (rev && s.trap && t.includes(s.trap)) {
      const [a, b] = t.split(s.trap);
      return (
        <>
          <Hl text={a} hl={hl} bg={XANH} fg="#FFFFFF" />
          <span style={{ textDecoration: "line-through", textDecorationColor: DO, textDecorationThickness: 5, color: DO }}>{s.trap}</span>
          <Hl text={b} hl={hl} bg={XANH} fg="#FFFFFF" />
        </>
      );
    }
    return <Hl text={t} hl={hl} bg={XANH} fg="#FFFFFF" />;
  };
  return (
    <AbsoluteFill style={{ padding: "230px 70px 340px", justifyContent: "center", transform: `translate(${sh.x}px,${sh.y}px)` }}>
      <Pop at={0} fpb={fpb} from={0.6}><Chip p={p} size={32}>{s.label}</Chip></Pop>
      <Card p={p} style={{ marginTop: 20, padding: "26px 30px" }}>
        {s.mode === "transcript" ? (
          <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
            {s.lines.map((l: any, i: number) => (
              <Pop key={i} at={s.lineAt[i]} fpb={fpb} dy={20} from={0.95}>
                <div style={txt(40, p.cardFg, 600)}>
                  <span style={{ fontWeight: 900, color: l.who === "A" ? "#E8590C" : "#2B7FE0" }}>{l.name ?? l.who}: </span>{mark(l.text)}
                </div>
              </Pop>
            ))}
          </div>
        ) : (
          <Pop at={0.3} fpb={fpb} dy={20} from={0.95}>
            <div style={txt(40, p.cardFg, 500)}>{mark(s.passage)}</div>
          </Pop>
        )}
      </Card>
      <Pop at={s.qAt} fpb={fpb} dy={30} style={{ marginTop: 28 }}>
        <div style={txt(46, p.fg, 800)}>❓ {s.question}</div>
      </Pop>
      <div style={{ display: "flex", gap: 18, marginTop: 22, flexWrap: "wrap", alignItems: "center" }}>
        {s.options.map((o: string, i: number) => {
          const ok = rev && i === s.answer;
          const bad = rev && i !== s.answer;
          return (
            <Pop key={i} at={s.optAt[i]} fpb={fpb} from={1.6}>
              <div style={{ ...txt(42, ok ? "#FFFFFF" : p.cardFg, 800), background: ok ? XANH : p.card, opacity: bad ? 0.45 : 1, padding: "14px 26px", borderRadius: 20, boxShadow: "0 6px 18px rgba(0,0,0,0.15)", transform: `scale(${ok ? breathe(lb - s.revealAt, 0.08) : 1})` }}>{o}</div>
            </Pop>
          );
        })}
        {!rev && <div style={{ marginLeft: 10 }}><Countdown p={p} lb={lb} from={s.thinkAt} to={s.revealAt - 1} bpm={bpm} size={120} /></div>}
      </div>
      {rev && (
        <Pop at={s.explainAt} fpb={fpb} dy={30} style={{ marginTop: 26 }}>
          <div style={{ ...txt(42, p.fg, 600), background: "rgba(127,127,127,0.16)", borderLeft: `10px solid ${p.accent}`, borderRadius: 18, padding: "14px 24px" }}>💡 {s.explain}</div>
        </Pop>
      )}
    </AbsoluteFill>
  );
};

// ---------- Word family ----------
const FamilyScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => (
  <AbsoluteFill style={{ ...PAD, alignItems: "center" }}>
    <Pop at={0} fpb={fpb} from={2}>
      <div style={{ ...txt(96, p.onAccent, 900), background: p.accent, padding: "14px 50px", borderRadius: 30, transform: `scale(${breathe(lb, 0.04)})` }}>{s.root}</div>
    </Pop>
    <div style={{ ...txt(38, p.muted, 600), marginTop: 14 }}>{s.rootVi}</div>
    <div style={{ display: "flex", flexDirection: "column", gap: 22, marginTop: 40, width: "100%" }}>
      {s.forms.map((f: any, i: number) => (
        <Pop key={i} at={s.formAt[i]} fpb={fpb} dx={i % 2 ? 100 : -100} from={0.8}>
          <Card p={p} style={{ display: "flex", alignItems: "center", gap: 22, padding: "18px 26px" }}>
            <div style={{ ...txt(28, p.chipFg, 900), background: p.chip, borderRadius: 14, padding: "6px 14px", minWidth: 150, textAlign: "center", whiteSpace: "nowrap", flexShrink: 0 }}>{f.pos}</div>
            <div>
              <div style={txt(50, p.cardFg, 900)}>{f.word} <span style={{ ...txt(34, "#7A8AA6", 600) }}>{f.vi}</span></div>
              {f.ex && <div style={{ ...txt(36, p.cardFg, 500), marginTop: 4 }}><Hl text={f.ex} hl={[f.word]} color="#E8590C" /></div>}
            </div>
          </Card>
        </Pop>
      ))}
    </div>
  </AbsoluteFill>
);

// ---------- This or That / chọn đáp án ----------
const ChoiceScene: React.FC<SceneProps> = ({ s, fpb, lb, p, bpm }) => {
  const rev = lb >= s.revealAt;
  const sh = shakeAt(lb, [s.revealAt], 14);
  const filled = rev ? s.q.replace("___", s.options[s.answer]) : s.q;
  const longOpt = s.options.some((o: string) => o.length > 12) || s.options.reduce((a: number, o: string) => a + o.length, 0) > 16;
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center", transform: `translate(${sh.x}px,${sh.y}px)` }}>
      <Pop at={0} fpb={fpb} from={1.6}><Chip p={p} size={36}>{s.label ?? "CHỌN NHANH"}</Chip></Pop>
      <Pop at={0.3} fpb={fpb} dy={40} style={{ marginTop: 26, width: "100%" }}>
        <Card p={p} style={{ padding: "34px 36px" }}>
          <div style={{ ...txt(56, p.cardFg, 700), textAlign: "center", textWrap: "balance" }}>
            {rev ? <Hl text={filled} hl={[s.options[s.answer]]} bg={XANH} fg="#FFFFFF" /> : s.q.split("___").map((part: string, i: number, arr: string[]) => (
              <React.Fragment key={i}>{part}{i < arr.length - 1 && <span style={{ color: p.accent, fontWeight: 900 }}> ____ </span>}</React.Fragment>
            ))}
          </div>
        </Card>
      </Pop>
      <div style={{ display: "flex", flexDirection: s.options.length > 2 || longOpt ? "column" : "row", gap: 24, marginTop: 44, alignItems: "center", width: longOpt ? "100%" : undefined }}>
        {s.options.map((o: string, i: number) => {
          const ok = rev && i === s.answer;
          const bad = rev && i !== s.answer;
          return (
            <Pop key={i} at={s.optAt[i]} fpb={fpb} from={1.8}>
              <div style={{
                ...txt(longOpt ? 44 : 58, ok ? "#FFFFFF" : bad ? "#FFFFFF" : p.onAccent, longOpt ? 800 : 900), background: ok ? XANH : bad ? DO : p.accent, opacity: bad ? 0.55 : 1,
                padding: longOpt ? "18px 30px" : "18px 44px", borderRadius: 28, minWidth: 300, whiteSpace: longOpt ? "normal" : "nowrap", textAlign: longOpt ? "left" : "center", boxShadow: "0 10px 24px rgba(0,0,0,0.2)",
                transform: `scale(${ok ? breathe(lb - s.revealAt, 0.08) : 1}) rotate(${bad ? -4 : 0}deg)`,
              }}>{String.fromCharCode(65 + i)}. {o}</div>
            </Pop>
          );
        })}
      </div>
      {!rev && lb >= s.thinkAt && (
        <div style={{ display: "flex", alignItems: "center", gap: 26, marginTop: 44 }}>
          <Countdown p={p} lb={lb} from={s.thinkAt} to={s.revealAt - 1} bpm={bpm} size={140} />
          <div style={txt(40, p.fg, 700)}>Comment A hay B? 👇</div>
        </div>
      )}
      {rev && (
        <Pop at={s.explainAt} fpb={fpb} dy={30} style={{ marginTop: 40, width: "100%" }}>
          <div style={{ ...txt(44, p.fg, 600), background: "rgba(127,127,127,0.16)", borderLeft: `10px solid ${p.accent}`, borderRadius: 18, padding: "16px 26px" }}>💡 {s.explain}</div>
        </Pop>
      )}
      {rev && s.ex && (
        <Pop at={s.exAt} fpb={fpb} dy={30} style={{ marginTop: 20, width: "100%" }}>
          <div style={{ ...txt(40, p.fg, 600), fontStyle: "italic" }}>🗣️ <Hl text={s.ex} hl={s.exHl ?? []} color={p.accent} /></div>
        </Pop>
      )}
    </AbsoluteFill>
  );
};

// ---------- Thang sắc thái ----------
const ScaleScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  const n = s.words.length;
  const fill = interpolate(lb, [s.wordAt[0], s.wordAt[n - 1] + 0.5], [0, 1], clamp);
  return (
    <AbsoluteFill style={PAD}>
      <Pop at={0} fpb={fpb} from={1.6}><div style={{ ...txt(62, p.fg, 900), textWrap: "balance" }}>{s.title}</div></Pop>
      <div style={{ display: "flex", justifyContent: "space-between", marginTop: 30, ...txt(34, p.muted, 700) }}>
        <span>{s.low}</span><span>{s.high}</span>
      </div>
      <div style={{ height: 26, borderRadius: 13, background: "rgba(127,127,127,0.25)", marginTop: 10, overflow: "hidden" }}>
        <div style={{ height: "100%", width: `${fill * 100}%`, background: `linear-gradient(90deg, #5AD1FF, ${p.accent}, ${DO})` }} />
      </div>
      <div style={{ display: "flex", flexDirection: "column", gap: 20, marginTop: 36 }}>
        {s.words.map((w: any, i: number) => (
          <Pop key={i} at={s.wordAt[i]} fpb={fpb} dx={-60} from={0.85}>
            <div style={{ display: "flex", alignItems: "center", gap: 20, marginLeft: (i * 520) / Math.max(1, n - 1) * 0.35 }}>
              <div style={{ width: 22 + i * 8, height: 22 + i * 8, borderRadius: 30, background: p.accent, opacity: 0.4 + (0.6 * (i + 1)) / n }} />
              <div>
                <div style={txt(56, p.fg, 900)}>{w.w}</div>
                {w.vi && <div style={txt(36, p.muted, 600)}>{w.vi}</div>}
              </div>
            </div>
          </Pop>
        ))}
      </div>
      {s.note && (
        <Pop at={s.noteAt} fpb={fpb} dy={30} style={{ marginTop: 34 }}>
          <Card p={p}><div style={txt(42, p.cardFg, 600)}>💡 <Hl text={s.note} hl={s.noteHl ?? []} color={cardHl(p)} /></div></Card>
        </Pop>
      )}
    </AbsoluteFill>
  );
};

// ---------- Thẻ từ vựng (theo mùa / chủ đề) ----------
const CardScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => (
  <AbsoluteFill style={{ ...PAD, alignItems: "center" }}>
    {s.label && <Pop at={0} fpb={fpb} from={1.6}><Chip p={p} size={34}>{s.label}</Chip></Pop>}
    <Pop at={0} fpb={fpb} from={0.1} style={{ marginTop: 20 }}>
      <div style={{ fontSize: 180, transform: `rotate(${Math.sin(lb * 2.5) * 8}deg) scale(${breathe(lb, 0.05)})` }}>{s.emoji}</div>
    </Pop>
    <Pop at={s.termAt} fpb={fpb} from={2.2}>
      <div style={{ ...txt(90, p.accent, 900), textAlign: "center", lineHeight: 1.1, textWrap: "balance" }}>{s.term}</div>
    </Pop>
    <Pop at={s.viAt} fpb={fpb} dy={30} style={{ marginTop: 26 }}>
      <div style={{ ...txt(48, p.cardFg, 700), background: p.card, padding: "14px 34px", borderRadius: 40, textAlign: "center" }}>= {s.vi}</div>
    </Pop>
    <Pop at={s.exAt} fpb={fpb} dy={40} style={{ marginTop: 34, width: "100%" }}>
      <div style={{ ...txt(48, p.fg, 600), background: "rgba(127,127,127,0.16)", borderLeft: `10px solid ${p.accent}`, borderRadius: 20, padding: "22px 30px" }}>
        🗣️ <Hl text={s.ex} hl={[s.exHl ?? s.term]} color={p.accent} />
      </div>
    </Pop>
  </AbsoluteFill>
);

// ---------- Thử thách mỗi ngày ----------
const MissionScene: React.FC<SceneProps> = ({ s, fpb, lb, p }) => {
  const words = (s.example as string).split(" ");
  const shown = Math.floor(interpolate(lb, [s.exAt, s.exAt + 2.5], [0, words.length], clamp));
  return (
    <AbsoluteFill style={{ ...PAD, alignItems: "center" }}>
      <Pop at={0} fpb={fpb} from={3}>
        <div style={{ ...txt(86, p.onAccent, 900), background: p.accent, padding: "12px 46px", borderRadius: 26, transform: "rotate(-4deg)" }}>{s.day}</div>
      </Pop>
      <Pop at={s.taskAt} fpb={fpb} dy={40} style={{ marginTop: 40, width: "100%" }}>
        <Card p={p} style={{ padding: "32px 36px" }}>
          <div style={{ ...txt(32, "#E8590C", 900), marginBottom: 8 }}>🎯 NHIỆM VỤ HÔM NAY</div>
          <div style={txt(54, p.cardFg, 800)}><Hl text={s.task} hl={s.taskHl ?? []} color="#E8590C" /></div>
        </Card>
      </Pop>
      {lb >= s.exAt && (
        <div style={{ marginTop: 40, width: "100%" }}>
          <div style={{ ...txt(34, p.muted, 800), marginBottom: 10 }}>VÍ DỤ CỦA THẦY ✍️</div>
          <div style={txt(50, p.fg, 600)}>
            <Hl text={words.slice(0, shown).join(" ")} hl={lb >= s.exAt + 2.5 ? s.exHl ?? [] : []} bg={p.accent} fg={p.onAccent} />
          </div>
        </div>
      )}
      {s.tip && (
        <Pop at={s.tipAt} fpb={fpb} dy={30} style={{ marginTop: 34, width: "100%" }}>
          <div style={{ ...txt(42, p.fg, 600), background: "rgba(127,127,127,0.16)", borderRadius: 20, padding: "16px 26px" }}>💡 {s.tip}</div>
        </Pop>
      )}
    </AbsoluteFill>
  );
};

export const EXTRA_SCENES: Record<string, React.FC<SceneProps>> = {
  pov: PovScene, swap: SwapScene, myth: MythScene, dissect: DissectScene, evidence: EvidenceScene,
  family: FamilyScene, choice: ChoiceScene, scale: ScaleScene, card: CardScene, mission: MissionScene,
  ...SCENES3,
};
