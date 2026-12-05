import React from "react";
import { AbsoluteFill } from "remotion";

// Bảng màu + kiểu nền cho Reels v2. Mỗi Reel chọn 2–3 bảng màu, nền đổi theo cảnh (wipe tròn khi chuyển).
export type Pal = {
  bg: string; // kiểu nền
  c1: string; c2: string; c3?: string; // màu nền
  fg: string; // chữ chính trên nền
  muted: string; // chữ phụ
  accent: string; // màu nhấn (tô cụm từ)
  onAccent: string; // chữ trên nền nhấn
  card: string; cardFg: string; // thẻ / bong bóng chat
  chip: string; chipFg: string; // nhãn viên thuốc
};

export const PALS: Record<string, Pal> = {
  navy:   { bg: "gradient", c1: "#003D82", c2: "#001E45", fg: "#FFFFFF", muted: "rgba(255,255,255,0.78)", accent: "#FB8F2C", onAccent: "#FFFFFF", card: "#FFFFFF", cardFg: "#0B2550", chip: "#FB8F2C", chipFg: "#0B2550" },
  cream:  { bg: "notebook", c1: "#FFF7EA", c2: "#F3E6CF", fg: "#10294F", muted: "#5B6B85", accent: "#FB6A2C", onAccent: "#FFFFFF", card: "#FFFFFF", cardFg: "#10294F", chip: "#10294F", chipFg: "#FFFFFF" },
  sunset: { bg: "sunburst", c1: "#FF7A59", c2: "#FF4E8A", c3: "#FFB86B", fg: "#FFFFFF", muted: "rgba(255,255,255,0.85)", accent: "#2B1464", onAccent: "#FFE45C", card: "#FFFFFF", cardFg: "#2B1464", chip: "#2B1464", chipFg: "#FFE45C" },
  mint:   { bg: "dots", c1: "#D7F8EC", c2: "#A6EBD2", fg: "#0A3B38", muted: "#2E6461", accent: "#FF7A30", onAccent: "#FFFFFF", card: "#FFFFFF", cardFg: "#0A3B38", chip: "#0A3B38", chipFg: "#D7F8EC" },
  grape:  { bg: "confetti", c1: "#3A1E7A", c2: "#150B3F", fg: "#FFFFFF", muted: "rgba(255,255,255,0.78)", accent: "#FFD23F", onAccent: "#2A1660", card: "#FFFFFF", cardFg: "#2A1660", chip: "#FFD23F", chipFg: "#2A1660" },
  ocean:  { bg: "waves", c1: "#00B4E6", c2: "#0047C2", fg: "#FFFFFF", muted: "rgba(255,255,255,0.85)", accent: "#FFE14D", onAccent: "#00306E", card: "#FFFFFF", cardFg: "#00306E", chip: "#FFE14D", chipFg: "#00306E" },
  chalk:  { bg: "chalk", c1: "#21463A", c2: "#183429", fg: "#F6F3E8", muted: "rgba(246,243,232,0.75)", accent: "#FFC857", onAccent: "#183429", card: "#FDF6E3", cardFg: "#183429", chip: "#FFC857", chipFg: "#183429" },
  lemon:  { bg: "band", c1: "#FFE066", c2: "#0B1F44", fg: "#0B1F44", muted: "#3D4F75", accent: "#E8590C", onAccent: "#FFFFFF", card: "#FFFFFF", cardFg: "#0B1F44", chip: "#0B1F44", chipFg: "#FFE066" },
  blush:  { bg: "stripes", c1: "#FFE1EC", c2: "#FFD0E0", fg: "#3A0B2E", muted: "#7A4666", accent: "#FF3D7F", onAccent: "#FFFFFF", card: "#FFFFFF", cardFg: "#3A0B2E", chip: "#3A0B2E", chipFg: "#FFE1EC" },
  neon:   { bg: "neongrid", c1: "#0B0F2A", c2: "#1A0F3D", fg: "#FFFFFF", muted: "rgba(255,255,255,0.75)", accent: "#00F0B5", onAccent: "#0B0F2A", card: "#161B45", cardFg: "#FFFFFF", chip: "#FF3DCB", chipFg: "#FFFFFF" },
  xmas:   { bg: "snow", c1: "#0F5A3A", c2: "#073322", fg: "#FFFFFF", muted: "rgba(255,255,255,0.8)", accent: "#FFD23F", onAccent: "#7A0016", card: "#FFFFFF", cardFg: "#7A0016", chip: "#D6203A", chipFg: "#FFFFFF" },
  tet:    { bg: "blossom", c1: "#D0102E", c2: "#8E0019", fg: "#FFF3C4", muted: "rgba(255,243,196,0.85)", accent: "#FFD23F", onAccent: "#8E0019", card: "#FFF8E1", cardFg: "#8E0019", chip: "#FFD23F", chipFg: "#8E0019" },
  sky:    { bg: "gradient", c1: "#E8F1FF", c2: "#BFD7FF", fg: "#0B2550", muted: "#4A5F85", accent: "#FB8F2C", onAccent: "#FFFFFF", card: "#FFFFFF", cardFg: "#0B2550", chip: "#0B2550", chipFg: "#FFFFFF" },
};

const R = (i: number, k: number) => ((Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1 + 1) % 1;

export const Bg: React.FC<{ p: Pal; f: number; beat: number }> = ({ p, f, beat }) => {
  const pulse = 1 + 0.06 * Math.exp(-(beat % 1) * 5);
  const base: React.CSSProperties = { background: `linear-gradient(165deg, ${p.c1} 0%, ${p.c2} 100%)`, overflow: "hidden" };
  const items = Array.from({ length: 18 }, (_, i) => i);
  let layer: React.ReactNode = null;
  switch (p.bg) {
    case "gradient":
      layer = [0, 1, 2].map((i) => (
        <div key={i} style={{
          position: "absolute", width: 760, height: 760, borderRadius: 380, filter: "blur(60px)",
          left: 540 - 380 + Math.sin(f / (60 + i * 20) + i * 2) * 360, top: 300 + i * 520 + Math.cos(f / (70 + i * 15)) * 160,
          background: i === 1 ? "rgba(251,143,44,0.28)" : "rgba(255,255,255,0.10)", transform: `scale(${pulse})`,
        }} />
      ));
      break;
    case "notebook":
      layer = (
        <>
          <AbsoluteFill style={{ backgroundImage: `repeating-linear-gradient(0deg, transparent 0 78px, rgba(16,41,79,0.10) 78px 81px)`, backgroundPosition: `0 ${f * 0.6}px` }} />
          <div style={{ position: "absolute", left: 70, top: 0, bottom: 0, width: 4, background: "rgba(251,106,44,0.45)" }} />
          {items.slice(0, 6).map((i) => (
            <div key={i} style={{ position: "absolute", left: 120 + R(i, 1) * 860, top: ((R(i, 2) * 2000 - f * (0.8 + R(i, 3))) % 2100 + 2100) % 2100 - 100, fontSize: 60, opacity: 0.16, transform: `rotate(${R(i, 4) * 60 - 30}deg)` }}>
              {["✏️", "📌", "⭐", "💡", "📚", "✨"][i]}
            </div>
          ))}
        </>
      );
      break;
    case "sunburst":
      layer = (
        <>
          <AbsoluteFill style={{ background: `linear-gradient(170deg, ${p.c3} 0%, ${p.c1} 45%, ${p.c2} 100%)` }} />
          <div style={{
            position: "absolute", left: -900, top: -600, width: 2880, height: 2880, transform: `rotate(${f * 0.25}deg) scale(${pulse})`,
            background: `repeating-conic-gradient(from 0deg at 50% 50%, rgba(255,255,255,0.10) 0deg 9deg, rgba(255,255,255,0) 9deg 18deg)`,
          }} />
        </>
      );
      break;
    case "dots":
      layer = <AbsoluteFill style={{ backgroundImage: `radial-gradient(${p.c2} 9px, transparent 10px)`, backgroundSize: "56px 56px", backgroundPosition: `${f * 0.7}px ${f * 0.7}px`, opacity: 0.8 }} />;
      break;
    case "confetti":
      layer = (
        <>
          <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 35%, ${p.c1} 0%, ${p.c2} 80%)` }} />
          {items.map((i) => (
            <div key={i} style={{
              position: "absolute", left: R(i, 1) * 1080, top: ((R(i, 2) * 2100 + f * (2 + R(i, 3) * 3)) % 2100) - 100,
              width: 18 + R(i, 4) * 22, height: 18 + R(i, 4) * 22, borderRadius: i % 2 ? 50 : 4, transform: `rotate(${f * 3 + i * 40}deg)`,
              background: ["#FB8F2C", "#FF5C8A", "#5AD1FF", "#FFD23F"][i % 4], opacity: 0.6,
            }} />
          ))}
        </>
      );
      break;
    case "waves":
      layer = [0, 1, 2].map((i) => {
        const y = 1450 + i * 120;
        const off = (f * (2 + i)) % 1080;
        const d = `M ${-off} ${y} q 270 -90 540 0 t 540 0 t 540 0 t 540 0 V 1920 H ${-off} Z`;
        return (
          <svg key={i} width={1080} height={1920} style={{ position: "absolute" }}>
            <path d={d} fill={`rgba(255,255,255,${0.10 + i * 0.05})`} />
          </svg>
        );
      });
      break;
    case "chalk":
      layer = (
        <>
          {Array.from({ length: 70 }, (_, i) => (
            <div key={i} style={{ position: "absolute", left: R(i, 1) * 1080, top: R(i, 2) * 1920, width: 3 + R(i, 3) * 4, height: 3 + R(i, 3) * 4, borderRadius: 4, background: "rgba(255,255,255,0.12)" }} />
          ))}
          {["A+", "✓", "→", "?", "☆"].map((t, i) => (
            <div key={t} style={{ position: "absolute", left: 80 + R(i, 5) * 850, top: 300 + R(i, 6) * 1300 + Math.sin(f / 30 + i) * 12, fontSize: 90, color: "rgba(255,255,255,0.10)", fontWeight: 900, transform: `rotate(${R(i, 7) * 40 - 20}deg)` }}>{t}</div>
          ))}
        </>
      );
      break;
    case "band":
      layer = (
        <>
          <AbsoluteFill style={{ background: p.c1 }} />
          <div style={{ position: "absolute", left: -400, top: 1350 + Math.sin(f / 40) * 40, width: 2000, height: 260, background: p.c2, transform: "rotate(-12deg)" }} />
          <div style={{ position: "absolute", left: -400, top: 1650 + Math.sin(f / 40) * 40, width: 2000, height: 60, background: "#E8590C", transform: "rotate(-12deg)" }} />
          <div style={{ position: "absolute", right: -160, top: 240, width: 420, height: 420, borderRadius: 210, border: `40px solid rgba(11,31,68,0.08)`, transform: `scale(${pulse})` }} />
        </>
      );
      break;
    case "stripes":
      layer = <AbsoluteFill style={{ backgroundImage: `repeating-linear-gradient(-45deg, ${p.c1} 0 40px, ${p.c2} 40px 80px)`, backgroundSize: "113px 113px", backgroundPosition: `${f * 1.2}px 0` }} />;
      break;
    case "neongrid":
      layer = (
        <>
          <div style={{
            position: "absolute", left: -540, right: -540, top: 1000, height: 1400, transform: "perspective(500px) rotateX(62deg)",
            backgroundImage: "linear-gradient(rgba(0,240,181,0.45) 3px, transparent 3px), linear-gradient(90deg, rgba(255,61,203,0.45) 3px, transparent 3px)",
            backgroundSize: "120px 120px", backgroundPosition: `0 ${f * 4}px`,
          }} />
          <div style={{ position: "absolute", left: 240, top: 640, width: 600, height: 600, borderRadius: 300, background: "radial-gradient(circle, rgba(255,61,203,0.35), rgba(255,61,203,0) 70%)", transform: `scale(${pulse})` }} />
        </>
      );
      break;
    case "snow":
      layer = Array.from({ length: 40 }, (_, i) => (
        <div key={i} style={{
          position: "absolute", left: R(i, 1) * 1080 + Math.sin(f / 25 + i) * 20, top: ((R(i, 2) * 2000 + f * (1.5 + R(i, 3) * 2.5)) % 2000) - 60,
          width: 8 + R(i, 4) * 14, height: 8 + R(i, 4) * 14, borderRadius: 20, background: "rgba(255,255,255,0.8)",
        }} />
      ));
      break;
    case "blossom":
      layer = (
        <>
          <AbsoluteFill style={{ backgroundImage: "radial-gradient(rgba(255,210,63,0.16) 3px, transparent 4px)", backgroundSize: "48px 48px" }} />
          {Array.from({ length: 16 }, (_, i) => (
            <div key={i} style={{
              position: "absolute", left: R(i, 1) * 1080 + Math.sin(f / 20 + i) * 40, top: ((R(i, 2) * 2000 + f * (1.6 + R(i, 3) * 2)) % 2000) - 80,
              fontSize: 40 + R(i, 4) * 30, transform: `rotate(${f * 2 + i * 30}deg)`, opacity: 0.85,
            }}>🌼</div>
          ))}
        </>
      );
      break;
  }
  return <AbsoluteFill style={base}>{layer}</AbsoluteFill>;
};
