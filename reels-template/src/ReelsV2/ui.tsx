import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { FONT } from "../ReviewHocVien/fonts";
import { Pal } from "./theme";

export const FPS_V2 = 30;
export const TRANG = "#FFFFFF";
export const DO = "#FF4D5E";
export const lerp = interpolate;

export type Scene = { type: string; start: number; beats: number; pal?: string; [k: string]: any };
export type ReelV2Props = {
  id: string;
  series: string;
  bpm: number;
  audio?: string;
  totalBeats?: number;
  scenes: Scene[];
  [k: string]: any;
};
export type SceneProps = { s: Scene; fpb: number; lb: number; p: Pal; bpm: number };

export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Pop: React.FC<{ at: number; fpb: number; children: React.ReactNode; from?: number; style?: React.CSSProperties; dy?: number; dx?: number }> = ({
  at, fpb, children, from = 0.4, style, dy = 0, dx = 0,
}) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = f - at * fpb;
  const s = spring({ frame: t, fps, config: { damping: 11, stiffness: 170, mass: 0.7 } });
  if (t < 0) return null;
  return (
    <div style={{ transform: `translate(${(1 - s) * dx}px, ${(1 - s) * dy}px) scale(${from + (1 - from) * s})`, opacity: Math.min(1, t / 3), ...style }}>
      {children}
    </div>
  );
};

export const shakeAt = (beat: number, events: number[], amp = 14) => {
  for (const e of events) {
    const d = beat - e;
    if (d >= 0 && d < 0.5) {
      const k = (1 - d / 0.5) * amp;
      return { x: Math.sin(beat * 97) * k, y: Math.cos(beat * 71) * k };
    }
  }
  return { x: 0, y: 0 };
};

// nhịp "thở" theo beat cho phần tử đang được đọc – giữ năng lượng khi dãn thời gian
export const breathe = (lb: number, amt = 0.025) => 1 + amt * Math.exp(-((lb % 1 + 1) % 1) * 6);

export const Hl: React.FC<{ text: string; hl?: string[]; on?: boolean; color?: string; bg?: string; fg?: string }> = ({ text, hl = [], on = true, color, bg, fg }) => {
  if (!hl.length || !on) return <>{text}</>;
  const parts: { t: string; h: boolean }[] = [];
  let rest = text;
  while (rest.length) {
    let best = -1, ph = "";
    for (const q of hl) {
      const i = rest.toLowerCase().indexOf(q.toLowerCase());
      if (i >= 0 && (best < 0 || i < best)) { best = i; ph = q; }
    }
    if (best < 0) { parts.push({ t: rest, h: false }); break; }
    if (best > 0) parts.push({ t: rest.slice(0, best), h: false });
    parts.push({ t: rest.slice(best, best + ph.length), h: true });
    rest = rest.slice(best + ph.length);
  }
  return (
    <>
      {parts.map((q, i) =>
        q.h ? (
          <span key={i} style={{ color: bg ? fg : color, background: bg, borderRadius: 10, padding: bg ? "0 8px" : 0, fontWeight: 800, boxDecorationBreak: "clone", WebkitBoxDecorationBreak: "clone" }}>{q.t}</span>
        ) : (
          <span key={i}>{q.t}</span>
        ),
      )}
    </>
  );
};

export const Chip: React.FC<{ p: Pal; children: React.ReactNode; size?: number }> = ({ p, children, size = 36 }) => (
  <div style={{ display: "inline-block", fontFamily: FONT, fontWeight: 800, fontSize: size, color: p.chipFg, background: p.chip, padding: "10px 28px", borderRadius: 40, letterSpacing: 1 }}>{children}</div>
);


// màu tô chữ trên thẻ trắng: tránh màu nhấn quá sáng (vàng, mint) trên nền trắng
export const cardHl = (p: { card: string; accent: string }) => (p.card.toLowerCase() === "#161b45" ? p.accent : "#E8590C");
