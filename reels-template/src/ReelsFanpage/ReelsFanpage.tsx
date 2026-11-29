import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { FONT } from "../ReviewHocVien/fonts";

// ===== Reels Fanpage – video chữ dọc 9:16 theo thương hiệu IELTS Ngọc Tỉnh =====
// Mỗi Reel chỉ cần sửa phần DỮ LIỆU (REEL_TU_VUNG_*, REEL_NANG_BAND_*) bên dưới.

export const FPS_REEL = 30;
const NAVY = "#003D82";
const NAVY_DARK = "#002A5C";
const CAM = "#FF9800";
const TRANG = "#FFFFFF";
const XAM = "#BFD0EA";
const DO = "#E5484D";

const HOOK = 3.5; // giây
const CTA = 4.5;
const VOCAB_S = 4.6;
const NANG_S = 7.8;

export type TuVung = { en: string; vi: string; vd: string };
export type NangBand = { b5: string; b7: string; hl: string[] };

export type ReelTuVungProps = {
  nhan: string;
  hook: string[];
  hookPhu: string;
  items: TuVung[];
  nhac: string;
  cta?: [string, string]; // tuỳ chọn: lời kêu gọi cảnh cuối (lưu bài / theo dõi / comment)
};
export type ReelNangBandProps = {
  nhan: string;
  hook: string[];
  hookPhu: string;
  items: NangBand[];
  nhac: string;
  cta?: [string, string];
  nhanTruoc?: string; // nhãn thẻ trên, mặc định "BAND 5" (ví dụ "BAND 4.5", "BAND 5.5", "BAND 6.5")
  nhanSau?: string; // nhãn thẻ dưới, mặc định "BAND 7+" (ví dụ "BAND 6", "BAND 7", "BAND 8")
};

export const tongKhungTuVung = (p: ReelTuVungProps) =>
  Math.round((HOOK + p.items.length * VOCAB_S + CTA) * FPS_REEL);
export const tongKhungNangBand = (p: ReelNangBandProps) =>
  Math.round((HOOK + p.items.length * NANG_S + CTA) * FPS_REEL);

// ---------- Nền và khung chung ----------
const Nen: React.FC = () => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const dich = (f * 0.6) % 90;
  const tienDo = f / durationInFrames;
  return (
    <AbsoluteFill
      style={{ background: `linear-gradient(170deg, ${NAVY} 0%, ${NAVY_DARK} 100%)` }}
    >
      <AbsoluteFill
        style={{
          backgroundImage:
            "linear-gradient(rgba(255,255,255,0.05) 2px, transparent 2px), linear-gradient(90deg, rgba(255,255,255,0.05) 2px, transparent 2px)",
          backgroundSize: "90px 90px",
          backgroundPosition: `${dich}px ${dich}px`,
        }}
      />
      <div
        style={{
          position: "absolute",
          width: 700,
          height: 700,
          borderRadius: 350,
          right: -260,
          top: 1180 + Math.sin(f / 40) * 30,
          background: "radial-gradient(circle, rgba(255,152,0,0.22), rgba(255,152,0,0) 70%)",
        }}
      />
      <div style={{ position: "absolute", left: 0, top: 0, height: 14, width: `${tienDo * 100}%`, background: CAM }} />
    </AbsoluteFill>
  );
};

const DauTrang: React.FC = () => (
  <div
    style={{
      position: "absolute",
      top: 90,
      left: 0,
      right: 0,
      display: "flex",
      justifyContent: "center",
      alignItems: "center",
      gap: 18,
    }}
  >
    <div
      style={{
        width: 76,
        height: 76,
        borderRadius: 38,
        background: TRANG,
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
      }}
    >
      <Img src={staticFile("images/5_icon_T.png")} style={{ width: 66, height: 66 }} />
    </div>
    <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 40, color: TRANG }}>
      IELTS <span style={{ color: CAM }}>Ngọc Tỉnh</span>
    </div>
  </div>
);

const ChanTrang: React.FC = () => (
  <div
    style={{
      position: "absolute",
      bottom: 230,
      left: 0,
      right: 0,
      textAlign: "center",
      fontFamily: FONT,
      fontWeight: 600,
      fontSize: 30,
      color: XAM,
      letterSpacing: 1,
    }}
  >
    Sincere • Simple • Smart
  </div>
);

const Nhan: React.FC<{ text: string; mau?: string }> = ({ text, mau = CAM }) => (
  <div
    style={{
      display: "inline-block",
      background: mau,
      color: TRANG,
      fontFamily: FONT,
      fontWeight: 800,
      fontSize: 34,
      padding: "12px 30px",
      borderRadius: 40,
      letterSpacing: 1,
    }}
  >
    {text}
  </div>
);

const vao = (f: number, fps: number, tre = 0) =>
  spring({ frame: f - tre, fps, config: { damping: 14, mass: 0.7 } });

// Tô cam các cụm cần nhấn mạnh trong câu
const ToSang: React.FC<{ text: string; hl: string[]; mau?: string }> = ({ text, hl, mau = CAM }) => {
  if (!hl.length) return <>{text}</>;
  const re = new RegExp(`(${hl.map((h) => h.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|")})`, "gi");
  return (
    <>
      {text.split(re).map((p, i) =>
        hl.some((h) => h.toLowerCase() === p.toLowerCase()) ? (
          <span key={i} style={{ color: mau, fontWeight: 800 }}>
            {p}
          </span>
        ) : (
          <span key={i}>{p}</span>
        ),
      )}
    </>
  );
};

// ---------- Cảnh mở đầu ----------
const CanhHook: React.FC<{ nhan: string; hook: string[]; phu: string }> = ({ nhan, hook, phu }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ padding: "0 80px", justifyContent: "center" }}>
      <div style={{ transform: `scale(${vao(f, fps)})`, transformOrigin: "left center" }}>
        <Nhan text={nhan} />
      </div>
      <div style={{ height: 40 }} />
      {hook.map((dong, i) => {
        const s = vao(f, fps, 6 + i * 6);
        return (
          <div
            key={i}
            style={{
              fontFamily: FONT,
              fontWeight: 900,
              fontSize: 92,
              lineHeight: 1.12,
              color: i === hook.length - 1 ? CAM : TRANG,
              opacity: s,
              transform: `translateY(${(1 - s) * 60}px)`,
            }}
          >
            {dong}
          </div>
        );
      })}
      <div
        style={{
          marginTop: 40,
          fontFamily: FONT,
          fontWeight: 600,
          fontSize: 42,
          lineHeight: 1.4,
          color: XAM,
          opacity: interpolate(f, [24, 36], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
        }}
      >
        {phu}
      </div>
    </AbsoluteFill>
  );
};

// ---------- Cảnh từ vựng ----------
const CanhTuVung: React.FC<{ item: TuVung; so: number; tong: number }> = ({ item, so, tong }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const a = vao(f, fps);
  const b = vao(f, fps, 10);
  const c = vao(f, fps, 22);
  return (
    <AbsoluteFill style={{ padding: "0 80px", justifyContent: "center" }}>
      <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 40, color: XAM, opacity: a }}>
        {String(so).padStart(2, "0")} / {String(tong).padStart(2, "0")}
      </div>
      <div
        style={{
          marginTop: 24,
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 96,
          lineHeight: 1.08,
          color: CAM,
          transform: `translateX(${(1 - a) * -80}px)`,
          opacity: a,
        }}
      >
        {item.en}
      </div>
      <div
        style={{
          marginTop: 26,
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: 50,
          color: TRANG,
          opacity: b,
          transform: `translateY(${(1 - b) * 30}px)`,
        }}
      >
        = {item.vi}
      </div>
      <div
        style={{
          marginTop: 60,
          background: TRANG,
          borderRadius: 36,
          padding: "40px 44px",
          opacity: c,
          transform: `translateY(${(1 - c) * 60}px)`,
          borderLeft: `16px solid ${CAM}`,
        }}
      >
        <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 30, color: CAM, marginBottom: 14 }}>
          VÍ DỤ
        </div>
        <div style={{ fontFamily: FONT, fontWeight: 500, fontSize: 44, lineHeight: 1.45, color: NAVY }}>
          <ToSang text={item.vd} hl={[item.en.replace(/^to /, "")]} mau={NAVY} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- Cảnh nâng band ----------
const TheCau: React.FC<{
  nhan: string;
  mauNhan: string;
  text: string;
  hl: string[];
  nen: string;
  chu: string;
  s: number;
  gach?: boolean;
}> = ({ nhan, mauNhan, text, hl, nen, chu, s, gach }) => (
  <div
    style={{
      background: nen,
      borderRadius: 36,
      padding: "36px 42px 42px",
      opacity: s,
      transform: `translateY(${(1 - s) * 70}px) scale(${0.94 + 0.06 * s})`,
    }}
  >
    <Nhan text={nhan} mau={mauNhan} />
    <div
      style={{
        marginTop: 24,
        fontFamily: FONT,
        fontWeight: 600,
        fontSize: 50,
        lineHeight: 1.4,
        color: chu,
        textDecoration: gach ? `line-through ${DO} 5px` : "none",
      }}
    >
      <ToSang text={text} hl={hl} />
    </div>
  </div>
);

const CanhNangBand: React.FC<{ item: NangBand; so: number; tong: number; nhanTruoc?: string; nhanSau?: string }> = ({
  item,
  so,
  tong,
  nhanTruoc = "BAND 5",
  nhanSau = "BAND 7+",
}) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const lucHienB7 = Math.round(2.6 * fps);
  const a = vao(f, fps);
  const b = vao(f, fps, lucHienB7);
  const gach = f > lucHienB7 - 10;
  return (
    <AbsoluteFill style={{ padding: "0 70px", justifyContent: "center" }}>
      <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 40, color: XAM, marginBottom: 30, opacity: a }}>
        CÂU {so} / {tong}
      </div>
      <TheCau
        nhan={nhanTruoc}
        mauNhan={DO}
        text={item.b5}
        hl={[]}
        nen="rgba(255,255,255,0.10)"
        chu={TRANG}
        s={a}
        gach={gach}
      />
      <div
        style={{
          textAlign: "center",
          fontSize: 70,
          color: CAM,
          fontWeight: 900,
          fontFamily: FONT,
          margin: "14px 0",
          opacity: b,
        }}
      >
        ↓
      </div>
      <TheCau nhan={nhanSau} mauNhan={CAM} text={item.b7} hl={item.hl} nen={TRANG} chu={NAVY} s={b} />
    </AbsoluteFill>
  );
};

// ---------- Cảnh kêu gọi ----------
const CanhCTA: React.FC<{ dong1: string; dong2: string }> = ({ dong1, dong2 }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const a = vao(f, fps);
  const b = vao(f, fps, 12);
  return (
    <AbsoluteFill style={{ padding: "0 80px", justifyContent: "center", alignItems: "center" }}>
      <div
        style={{
          background: TRANG,
          borderRadius: 48,
          padding: "60px 70px",
          transform: `scale(${a})`,
        }}
      >
        <Img src={staticFile("images/3_logo_doc_day_du.png")} style={{ width: 400 }} />
      </div>
      <div
        style={{
          marginTop: 60,
          textAlign: "center",
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 60,
          lineHeight: 1.25,
          color: TRANG,
          opacity: b,
          transform: `translateY(${(1 - b) * 40}px)`,
        }}
      >
        {dong1}
      </div>
      <div
        style={{
          marginTop: 24,
          textAlign: "center",
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: 42,
          lineHeight: 1.4,
          color: CAM,
          opacity: b,
        }}
      >
        {dong2}
      </div>
    </AbsoluteFill>
  );
};

// ---------- Âm thanh ----------
const NhacNen: React.FC<{ file: string }> = ({ file }) => {
  const { durationInFrames } = useVideoConfig();
  return (
    <Audio
      src={staticFile(`audio/${file}`)}
      volume={(f) =>
        interpolate(f, [0, 15, durationInFrames - 30, durationInFrames], [0, 0.32, 0.32, 0], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      }
    />
  );
};
const Pop: React.FC = () => <Audio src={staticFile("audio/sfx/claude-pop.mp3")} volume={0.7} />;
const Whoosh: React.FC = () => (
  <Audio src={staticFile("audio/sfx/dragon-studio-whoosh-effect-382717.mp3")} volume={0.5} />
);

// ---------- Composition: Reel từ vựng ----------
export const ReelTuVung: React.FC<ReelTuVungProps> = (p) => {
  const hook = Math.round(HOOK * FPS_REEL);
  const moi = Math.round(VOCAB_S * FPS_REEL);
  const batDauCTA = hook + p.items.length * moi;
  return (
    <AbsoluteFill>
      <Nen />
      <DauTrang />
      <ChanTrang />
      <NhacNen file={p.nhac} />
      <Sequence durationInFrames={hook}>
        <CanhHook nhan={p.nhan} hook={p.hook} phu={p.hookPhu} />
        <Pop />
      </Sequence>
      {p.items.map((it, i) => (
        <Sequence key={i} from={hook + i * moi} durationInFrames={moi}>
          <CanhTuVung item={it} so={i + 1} tong={p.items.length} />
          <Whoosh />
        </Sequence>
      ))}
      <Sequence from={batDauCTA}>
        <CanhCTA
          dong1={p.cta?.[0] ?? "Lưu lại để ôn trước ngày thi!"}
          dong2={p.cta?.[1] ?? "Theo dõi page để nhận từ vựng & bài mẫu mỗi tuần"}
        />
        <Pop />
      </Sequence>
    </AbsoluteFill>
  );
};

// ---------- Composition: Reel nâng band ----------
export const ReelNangBand: React.FC<ReelNangBandProps> = (p) => {
  const hook = Math.round(HOOK * FPS_REEL);
  const moi = Math.round(NANG_S * FPS_REEL);
  const batDauCTA = hook + p.items.length * moi;
  return (
    <AbsoluteFill>
      <Nen />
      <DauTrang />
      <ChanTrang />
      <NhacNen file={p.nhac} />
      <Sequence durationInFrames={hook}>
        <CanhHook nhan={p.nhan} hook={p.hook} phu={p.hookPhu} />
        <Pop />
      </Sequence>
      {p.items.map((it, i) => (
        <Sequence key={i} from={hook + i * moi} durationInFrames={moi}>
          <CanhNangBand item={it} so={i + 1} tong={p.items.length} nhanTruoc={p.nhanTruoc} nhanSau={p.nhanSau} />
          <Whoosh />
          <Sequence from={Math.round(2.6 * FPS_REEL)}>
            <Pop />
          </Sequence>
        </Sequence>
      ))}
      <Sequence from={batDauCTA}>
        <CanhCTA
          dong1={p.cta?.[0] ?? "Lưu lại & thử viết lại câu của bạn!"}
          dong2={p.cta?.[1] ?? "Theo dõi page để nhận bài mẫu Writing mỗi tuần"}
        />
        <Pop />
      </Sequence>
    </AbsoluteFill>
  );
};

// ---------- Composition: Reel "Chọn đáp án đúng" (quiz, đếm ngược 3 giây) ----------
const QUIZ_HIEN = 1.5; // giây đọc câu hỏi trước khi đếm ngược
const QUIZ_DEM = 3; // đếm ngược
const QUIZ_GIAI = 2.8; // hiện đáp án + giải thích
const QUIZ_S = QUIZ_HIEN + QUIZ_DEM + QUIZ_GIAI;

export type CauQuiz = { cau: string; dapAn: string[]; dung: number; giaiThich: string };
export type ReelQuizProps = {
  nhan: string;
  hook: string[];
  hookPhu: string;
  items: CauQuiz[];
  nhac: string;
  cta?: [string, string];
};
export const tongKhungQuiz = (p: ReelQuizProps) =>
  Math.round((HOOK + p.items.length * QUIZ_S + CTA) * FPS_REEL);

const CanhQuiz: React.FC<{ item: CauQuiz; so: number; tong: number }> = ({ item, so, tong }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const batDauDem = Math.round(QUIZ_HIEN * fps);
  const lucGiai = Math.round((QUIZ_HIEN + QUIZ_DEM) * fps);
  const a = vao(f, fps);
  const daGiai = f >= lucGiai;
  const g = vao(f, fps, lucGiai);
  const conLai = Math.max(1, QUIZ_DEM - Math.floor((f - batDauDem) / fps));
  const dangDem = f >= batDauDem && !daGiai;
  const tienDoDem = interpolate(f, [batDauDem, lucGiai], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const chu = ["A", "B", "C", "D"];
  return (
    <AbsoluteFill style={{ padding: "0 70px", justifyContent: "center" }}>
      <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 40, color: XAM, marginBottom: 30, opacity: a }}>
        CÂU {so} / {tong}
      </div>
      <div
        style={{
          fontFamily: FONT,
          fontWeight: 800,
          fontSize: 62,
          lineHeight: 1.3,
          color: TRANG,
          opacity: a,
          transform: `translateY(${(1 - a) * 40}px)`,
        }}
      >
        {item.cau.split("___").map((p, i, arr) => (
          <React.Fragment key={i}>
            {p}
            {i < arr.length - 1 ? (
              <span style={{ color: CAM }}>{daGiai ? item.dapAn[item.dung] : "_____"}</span>
            ) : null}
          </React.Fragment>
        ))}
      </div>
      <div style={{ marginTop: 50, display: "flex", flexDirection: "column", gap: 26 }}>
        {item.dapAn.map((d, i) => {
          const s = vao(f, fps, 8 + i * 5);
          const laDung = i === item.dung;
          const nen = daGiai ? (laDung ? CAM : "rgba(255,255,255,0.08)") : TRANG;
          const mauChu = daGiai ? (laDung ? TRANG : "rgba(255,255,255,0.45)") : NAVY;
          return (
            <div
              key={i}
              style={{
                display: "flex",
                alignItems: "center",
                gap: 30,
                background: nen,
                borderRadius: 30,
                padding: "26px 36px",
                opacity: s,
                transform: `translateX(${(1 - s) * -60}px) scale(${daGiai && laDung ? 1 + 0.04 * g : 1})`,
              }}
            >
              <div
                style={{
                  width: 74,
                  height: 74,
                  borderRadius: 37,
                  flexShrink: 0,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  background: daGiai ? (laDung ? TRANG : "rgba(255,255,255,0.15)") : NAVY,
                  color: daGiai ? (laDung ? CAM : "rgba(255,255,255,0.5)") : TRANG,
                  fontFamily: FONT,
                  fontWeight: 900,
                  fontSize: 40,
                }}
              >
                {daGiai && laDung ? "✓" : chu[i]}
              </div>
              <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 52, color: mauChu }}>{d}</div>
            </div>
          );
        })}
      </div>
      <div style={{ height: 190, marginTop: 44, position: "relative" }}>
        {dangDem ? (
          <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: 30 }}>
            <div
              style={{
                width: 150,
                height: 150,
                borderRadius: 75,
                background: `conic-gradient(${CAM} ${tienDoDem * 360}deg, rgba(255,255,255,0.15) 0deg)`,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
              }}
            >
              <div
                style={{
                  width: 120,
                  height: 120,
                  borderRadius: 60,
                  background: NAVY_DARK,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  fontFamily: FONT,
                  fontWeight: 900,
                  fontSize: 70,
                  color: TRANG,
                }}
              >
                {conLai}
              </div>
            </div>
            <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 40, color: XAM }}>Chọn nhanh nào!</div>
          </div>
        ) : null}
        {daGiai ? (
          <div
            style={{
              background: TRANG,
              borderRadius: 30,
              borderLeft: `16px solid ${CAM}`,
              padding: "28px 36px",
              opacity: g,
              transform: `translateY(${(1 - g) * 40}px)`,
              fontFamily: FONT,
              fontWeight: 600,
              fontSize: 40,
              lineHeight: 1.4,
              color: NAVY,
            }}
          >
            💡 {item.giaiThich}
          </div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

export const ReelQuiz: React.FC<ReelQuizProps> = (p) => {
  const hook = Math.round(HOOK * FPS_REEL);
  const moi = Math.round(QUIZ_S * FPS_REEL);
  const batDauCTA = hook + p.items.length * moi;
  return (
    <AbsoluteFill>
      <Nen />
      <DauTrang />
      <ChanTrang />
      <NhacNen file={p.nhac} />
      <Sequence durationInFrames={hook}>
        <CanhHook nhan={p.nhan} hook={p.hook} phu={p.hookPhu} />
        <Pop />
      </Sequence>
      {p.items.map((it, i) => (
        <Sequence key={i} from={hook + i * moi} durationInFrames={moi}>
          <CanhQuiz item={it} so={i + 1} tong={p.items.length} />
          <Whoosh />
          <Sequence from={Math.round((QUIZ_HIEN + QUIZ_DEM) * FPS_REEL)}>
            <Pop />
          </Sequence>
        </Sequence>
      ))}
      <Sequence from={batDauCTA}>
        <CanhCTA
          dong1={p.cta?.[0] ?? "Bạn đúng mấy câu? Comment ngay!"}
          dong2={p.cta?.[1] ?? "Theo dõi page để chơi quiz IELTS mỗi tuần"}
        />
        <Pop />
      </Sequence>
    </AbsoluteFill>
  );
};

// ---------- Composition: Reel "Sai hay đúng?" (câu sai → câu đúng + giải thích) ----------
const SD_DOAN = 2.2; // giây để người xem tự đoán
const SD_S = 6.2; // tổng thời lượng mỗi câu
export type CauSaiDung = { sai: string; dung: string; hl: string[]; giaiThich: string };
export type ReelSaiDungProps = {
  nhan: string;
  hook: string[];
  hookPhu: string;
  items: CauSaiDung[];
  nhac: string;
  cta?: [string, string];
};
export const tongKhungSaiDung = (p: ReelSaiDungProps) =>
  Math.round((HOOK + p.items.length * SD_S + CTA) * FPS_REEL);

const CanhSaiDung: React.FC<{ item: CauSaiDung; so: number; tong: number }> = ({ item, so, tong }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const lucGiai = Math.round(SD_DOAN * fps);
  const a = vao(f, fps);
  const daGiai = f >= lucGiai - 6;
  const b = vao(f, fps, lucGiai);
  const c = vao(f, fps, lucGiai + 12);
  return (
    <AbsoluteFill style={{ padding: "0 70px", justifyContent: "center" }}>
      <div style={{ fontFamily: FONT, fontWeight: 800, fontSize: 40, color: XAM, marginBottom: 30, opacity: a }}>
        CÂU {so} / {tong}
      </div>
      <TheCau
        nhan={daGiai ? "✗ SAI" : "SAI HAY ĐÚNG?"}
        mauNhan={daGiai ? DO : CAM}
        text={item.sai}
        hl={[]}
        nen="rgba(255,255,255,0.10)"
        chu={TRANG}
        s={a}
        gach={daGiai}
      />
      <div
        style={{
          textAlign: "center",
          fontSize: 70,
          color: CAM,
          fontWeight: 900,
          fontFamily: FONT,
          margin: "14px 0",
          opacity: b,
        }}
      >
        ↓
      </div>
      <TheCau nhan="✓ ĐÚNG" mauNhan={CAM} text={item.dung} hl={item.hl} nen={TRANG} chu={NAVY} s={b} />
      <div
        style={{
          marginTop: 30,
          fontFamily: FONT,
          fontWeight: 600,
          fontSize: 40,
          lineHeight: 1.4,
          color: XAM,
          opacity: c,
          transform: `translateY(${(1 - c) * 30}px)`,
        }}
      >
        💡 {item.giaiThich}
      </div>
    </AbsoluteFill>
  );
};

export const ReelSaiDung: React.FC<ReelSaiDungProps> = (p) => {
  const hook = Math.round(HOOK * FPS_REEL);
  const moi = Math.round(SD_S * FPS_REEL);
  const batDauCTA = hook + p.items.length * moi;
  return (
    <AbsoluteFill>
      <Nen />
      <DauTrang />
      <ChanTrang />
      <NhacNen file={p.nhac} />
      <Sequence durationInFrames={hook}>
        <CanhHook nhan={p.nhan} hook={p.hook} phu={p.hookPhu} />
        <Pop />
      </Sequence>
      {p.items.map((it, i) => (
        <Sequence key={i} from={hook + i * moi} durationInFrames={moi}>
          <CanhSaiDung item={it} so={i + 1} tong={p.items.length} />
          <Whoosh />
          <Sequence from={Math.round(SD_DOAN * FPS_REEL)}>
            <Pop />
          </Sequence>
        </Sequence>
      ))}
      <Sequence from={batDauCTA}>
        <CanhCTA
          dong1={p.cta?.[0] ?? "Bạn từng nói sai câu nào?"}
          dong2={p.cta?.[1] ?? "Comment số câu & theo dõi page để nhận mẹo Speaking mỗi tuần"}
        />
        <Pop />
      </Sequence>
    </AbsoluteFill>
  );
};

// ===================== DỮ LIỆU =====================
export const REEL_TU_VUNG_ENVIRONMENT: ReelTuVungProps = {
  nhan: "TỪ VỰNG IELTS · ENVIRONMENT",
  hook: ["Viết về môi trường", "mà chỉ biết", "\"pollution\"?"],
  hookPhu: "5 cụm từ ăn điểm cho Writing & Speaking",
  nhac: "fassounds-lofi-study-calm-peaceful-chill-hop-112191.mp3",
  items: [
    {
      en: "carbon emissions",
      vi: "khí thải carbon",
      vd: "Governments should tax carbon emissions from heavy industry.",
    },
    {
      en: "renewable energy sources",
      vi: "nguồn năng lượng tái tạo",
      vd: "Investing in renewable energy sources can cut long-term costs.",
    },
    {
      en: "a throwaway culture",
      vi: "lối sống \"dùng xong vứt\"",
      vd: "Plastic waste is a direct result of a throwaway culture.",
    },
    {
      en: "to deplete natural resources",
      vi: "làm cạn kiệt tài nguyên thiên nhiên",
      vd: "Rapid industrial growth continues to deplete natural resources.",
    },
    {
      en: "to raise public awareness",
      vi: "nâng cao nhận thức cộng đồng",
      vd: "School campaigns can raise public awareness of recycling.",
    },
  ],
};

export const REEL_NANG_BAND_WRITING: ReelNangBandProps = {
  nhan: "WRITING TASK 2",
  hook: ["Câu này chỉ", "Band 5.", "Sửa sao lên 7+?"],
  hookPhu: "3 câu viết lại – xem thật kỹ phần tô cam",
  nhac: "fassounds-lofi-study-calm-peaceful-chill-hop-112191.mp3",
  items: [
    {
      b5: "Many people use cars, so the air is very dirty.",
      b7: "The heavy reliance on private cars has led to a serious decline in air quality.",
      hl: ["heavy reliance on", "a serious decline in air quality"],
    },
    {
      b5: "Children use phones too much and it is bad.",
      b7: "Excessive screen time can have a detrimental effect on children's concentration.",
      hl: ["Excessive screen time", "a detrimental effect on"],
    },
    {
      b5: "The government should do something about this problem.",
      b7: "Governments should introduce stricter regulations to tackle this issue.",
      hl: ["introduce stricter regulations", "tackle this issue"],
    },
  ],
};

// ----- Tuần 19–25/10/2026 -----
export const REEL_NANG_BAND_EDUCATION: ReelNangBandProps = {
  nhan: "WRITING TASK 2 · EDUCATION",
  hook: ["Viết về giáo dục", "mà chỉ biết", "\"important\"?"],
  hookPhu: "3 câu viết lại – chú ý phần tô cam",
  nhac: "fassounds-lofi-study-calm-peaceful-chill-hop-112191.mp3",
  items: [
    {
      b5: "Teachers are very important for children.",
      b7: "Teachers play a pivotal role in shaping children's attitudes to learning.",
      hl: ["play a pivotal role in", "shaping"],
    },
    {
      b5: "Students can learn many things on the internet now.",
      b7: "Online platforms have made education far more accessible to students.",
      hl: ["Online platforms", "far more accessible"],
    },
    {
      b5: "Many students study only to pass exams.",
      b7: "Many students focus on rote learning rather than genuine understanding.",
      hl: ["rote learning", "rather than genuine understanding"],
    },
  ],
};

export const REEL_TU_VUNG_HEALTH: ReelTuVungProps = {
  nhan: "TỪ VỰNG IELTS · HEALTH",
  hook: ["Nói về sức khỏe", "mà chỉ biết", "\"healthy\"?"],
  hookPhu: "5 cụm từ ăn điểm cho Writing & Speaking",
  nhac: "fassounds-lofi-study-calm-peaceful-chill-hop-112191.mp3",
  items: [
    {
      en: "a sedentary lifestyle",
      vi: "lối sống ít vận động",
      vd: "A sedentary lifestyle increases the risk of heart disease.",
    },
    {
      en: "to boost the immune system",
      vi: "tăng cường hệ miễn dịch",
      vd: "Regular exercise can boost the immune system.",
    },
    {
      en: "preventive healthcare",
      vi: "chăm sóc sức khỏe dự phòng",
      vd: "Preventive healthcare can reduce pressure on hospitals.",
    },
    {
      en: "to cut down on sugary drinks",
      vi: "uống ít đồ uống có đường hơn",
      vd: "Teenagers should cut down on sugary drinks.",
    },
    {
      en: "mental well-being",
      vi: "sức khỏe tinh thần",
      vd: "Spending time in nature can improve mental well-being.",
    },
  ],
};

export const REEL_NANG_BAND_SPEAKING_LIKE: ReelNangBandProps = {
  nhan: "SPEAKING PART 1",
  hook: ["Speaking Part 1", "chỉ biết nói", "\"I like...\"?"],
  hookPhu: "3 câu tự nhiên hơn – chú ý phần tô cam",
  nhac: "nhac-goc/dao-pho.mp3",
  cta: ["Lưu lại & tập nói theo ngay!", "Theo dõi page để nhận mẹo Speaking mỗi tuần"],
  items: [
    {
      b5: "Yes, I like reading. Reading is good.",
      b7: "Yes, I'm really into reading. It helps me unwind after a long day.",
      hl: ["I'm really into", "unwind"],
    },
    {
      b5: "I like music very much because it makes me happy.",
      b7: "I'm a huge fan of music. It instantly puts me in a good mood.",
      hl: ["a huge fan of", "puts me in a good mood"],
    },
    {
      b5: "I don't like sports. I think sports is boring.",
      b7: "To be honest, I'm not much of a sports person. I find most games quite dull.",
      hl: ["not much of a sports person", "quite dull"],
    },
  ],
};

export const REEL_QUIZ_COLLOCATION_1: ReelQuizProps = {
  nhan: "QUIZ CHỦ NHẬT",
  hook: ["3 câu \"dễ\"", "mà rất nhiều", "bạn chọn sai!"],
  hookPhu: "Bạn có 3 giây cho mỗi câu – thử ngay nhé",
  nhac: "nhac-goc/quiz-time.mp3",
  cta: ["Bạn đúng mấy câu?", "Comment số câu đúng & theo dõi page để chơi quiz mỗi tuần"],
  items: [
    {
      cau: "I ___ a lot of mistakes in my first IELTS test.",
      dapAn: ["did", "made", "took"],
      dung: 1,
      giaiThich: "make a mistake – không nói \"do a mistake\"",
    },
    {
      cau: "Can you ___ me how to get to the station?",
      dapAn: ["say", "speak", "tell"],
      dung: 2,
      giaiThich: "tell + người + điều gì; \"say\" không đi thẳng với người",
    },
    {
      cau: "I'm really looking forward to ___ you.",
      dapAn: ["see", "seeing", "saw"],
      dung: 1,
      giaiThich: "look forward to + V-ing (\"to\" là giới từ)",
    },
  ],
};

// ----- Tuần 26/10–01/11/2026 -----
export const REEL_NANG_BAND_TECHNOLOGY: ReelNangBandProps = {
  nhan: "WRITING TASK 2 · TECHNOLOGY",
  hook: ["Viết về công nghệ", "mà chỉ biết", "\"makes life easier\"?"],
  hookPhu: "3 câu viết lại – chú ý phần tô cam",
  nhac: "nhac-goc/groove.mp3",
  items: [
    {
      b5: "Technology makes our life easier.",
      b7: "Technological advances have greatly simplified everyday tasks.",
      hl: ["Technological advances", "greatly simplified"],
    },
    {
      b5: "People use social media too much, so they don't talk face to face.",
      b7: "Overuse of social media may reduce meaningful face-to-face interaction.",
      hl: ["Overuse of social media", "meaningful face-to-face interaction"],
    },
    {
      b5: "Robots will take many people's jobs in the future.",
      b7: "Automation is likely to displace many workers in the coming decades.",
      hl: ["Automation", "displace many workers"],
    },
  ],
};

export const REEL_TU_VUNG_TRAVEL: ReelTuVungProps = {
  nhan: "TỪ VỰNG IELTS · TRAVEL",
  hook: ["Nói về du lịch", "mà chỉ biết", "\"travel is fun\"?"],
  hookPhu: "5 cụm từ ăn điểm cho Writing & Speaking",
  nhac: "nhac-goc/nang-som.mp3",
  items: [
    {
      en: "to broaden your horizons",
      vi: "mở mang tầm mắt, hiểu biết",
      vd: "Travelling alone can really broaden your horizons.",
    },
    {
      en: "a once-in-a-lifetime experience",
      vi: "trải nghiệm có một không hai",
      vd: "Seeing the Northern Lights was a once-in-a-lifetime experience.",
    },
    {
      en: "mass tourism",
      vi: "du lịch đại trà",
      vd: "Mass tourism can damage fragile ecosystems.",
    },
    {
      en: "a tourist trap",
      vi: "nơi \"chặt chém\" du khách",
      vd: "That famous street has become a tourist trap.",
    },
    {
      en: "to sample the local cuisine",
      vi: "thưởng thức món ăn địa phương",
      vd: "I always sample the local cuisine when I travel.",
    },
  ],
};

export const REEL_SAI_DUNG_SPEAKING_1: ReelSaiDungProps = {
  nhan: "SPEAKING · SAI HAY ĐÚNG?",
  hook: ["4 câu Speaking", "nghe rất quen", "nhưng đều SAI!"],
  hookPhu: "Tự đoán trước khi xem đáp án nhé",
  nhac: "nhac-goc/dao-pho.mp3",
  items: [
    {
      sai: "I very like playing badminton.",
      dung: "I really like playing badminton.",
      hl: ["really like"],
      giaiThich: "\"very\" không đứng trước động từ – dùng really",
    },
    {
      sai: "I am agree with that idea.",
      dung: "I agree with that idea.",
      hl: ["I agree"],
      giaiThich: "\"agree\" là động từ – không cần \"am\"",
    },
    {
      sai: "Listening to music makes me feel relax.",
      dung: "Listening to music makes me feel relaxed.",
      hl: ["relaxed"],
      giaiThich: "feel + tính từ → relaxed (không phải relax)",
    },
    {
      sai: "I have been to Da Lat last year.",
      dung: "I went to Da Lat last year.",
      hl: ["went"],
      giaiThich: "Có \"last year\" → dùng quá khứ đơn",
    },
  ],
};

export const REEL_TU_VUNG_IDIOMS_1: ReelTuVungProps = {
  nhan: "IDIOMS CHO SPEAKING",
  hook: ["Speaking nghe", "như đọc sách?", "Thử 5 idioms này!"],
  hookPhu: "Chỉ dùng cho Speaking – KHÔNG dùng trong Writing Task 2",
  nhac: "ikoliks-upbeat-energetic-background-music-426530.mp3",
  cta: ["Lưu lại & thử dùng 1 idiom hôm nay!", "Comment câu của bạn & theo dõi page nhé"],
  items: [
    {
      en: "a night owl",
      vi: "cú đêm – người hay thức khuya",
      vd: "I'm a night owl, so I study best at night.",
    },
    {
      en: "under the weather",
      vi: "hơi mệt, không được khỏe",
      vd: "I was feeling a bit under the weather yesterday.",
    },
    {
      en: "to hit the books",
      vi: "vùi đầu vào học",
      vd: "I need to hit the books before my exam.",
    },
    {
      en: "once in a blue moon",
      vi: "rất hiếm khi",
      vd: "I only eat fast food once in a blue moon.",
    },
    {
      en: "to call it a day",
      vi: "nghỉ, dừng việc cho hôm nay",
      vd: "I was exhausted, so I decided to call it a day.",
    },
  ],
};

// ----- Tuần 02–08/11/2026 (bắt đầu áp dụng độ khó theo level) -----
export const REEL_NANG_BAND_WORK: ReelNangBandProps = {
  nhan: "WRITING TASK 2 · WORK",
  hook: ["Viết về công việc", "mà vẫn sai", "ngữ pháp cơ bản?"],
  hookPhu: "3 câu viết lại – chú ý phần tô cam",
  nhac: "nhac-goc/groove.mp3",
  nhanTruoc: "BAND 4.5",
  nhanSau: "BAND 6",
  items: [
    {
      b5: "Many people work from home, it is more convenient.",
      b7: "Many people now work from home, as it allows them to avoid long commutes.",
      hl: ["as it allows them to avoid long commutes"],
    },
    {
      b5: "If people have a good salary, they will work more hard.",
      b7: "Employees tend to work harder when they are paid a fair salary.",
      hl: ["tend to work harder", "a fair salary"],
    },
    {
      b5: "Young people change job very much.",
      b7: "Young people today change jobs more frequently than their parents did.",
      hl: ["change jobs more frequently", "than their parents did"],
    },
  ],
};

export const REEL_TU_VUNG_CRIME: ReelTuVungProps = {
  nhan: "TỪ VỰNG IELTS · CRIME",
  hook: ["Viết về tội phạm", "mà chỉ biết", "\"punish them\"?"],
  hookPhu: "5 cụm từ chính xác cho Writing & Speaking",
  nhac: "nhac-goc/nang-som.mp3",
  items: [
    {
      en: "to deter crime",
      vi: "răn đe, ngăn chặn tội phạm",
      vd: "Harsher sentences do not always deter crime.",
    },
    {
      en: "to serve a prison sentence",
      vi: "thụ án tù",
      vd: "He served a five-year prison sentence for fraud.",
    },
    {
      en: "to reintegrate into society",
      vi: "tái hòa nhập xã hội",
      vd: "Ex-prisoners often struggle to reintegrate into society.",
    },
    {
      en: "to be disproportionately affected by",
      vi: "bị ảnh hưởng nặng nề hơn hẳn",
      vd: "Low-income areas are disproportionately affected by crime.",
    },
    {
      en: "to exacerbate the problem",
      vi: "làm vấn đề trầm trọng thêm",
      vd: "Overcrowded prisons may exacerbate the problem of reoffending.",
    },
  ],
};

export const REEL_NANG_BAND_SPEAKING_PART3_1: ReelNangBandProps = {
  nhan: "SPEAKING PART 3",
  hook: ["Part 3 trả lời", "ngắn cụt lủn", "và lặp từ?"],
  hookPhu: "3 câu tự nhiên hơn – chú ý phần tô cam",
  nhac: "nhac-goc/dao-pho.mp3",
  nhanTruoc: "BAND 5.5",
  nhanSau: "BAND 7",
  cta: ["Lưu lại & tập nói theo ngay!", "Theo dõi page để nhận mẹo Speaking mỗi tuần"],
  items: [
    {
      b5: "Yes, people read less because they use phone.",
      b7: "I'd say so, largely because short videos have shortened our attention spans.",
      hl: ["I'd say so", "shortened our attention spans"],
    },
    {
      b5: "I think living in the city is good and bad.",
      b7: "City life is a double-edged sword: more jobs, but far more stress.",
      hl: ["a double-edged sword"],
    },
    {
      b5: "Old people don't use smartphones well because they are old.",
      b7: "If they had grown up with smartphones, they would find them easier now.",
      hl: ["If they had grown up with", "would find them easier now"],
    },
  ],
};

export const REEL_QUIZ_BOOST_1: ReelQuizProps = {
  nhan: "QUIZ CHỦ NHẬT",
  hook: ["Band 6", "vẫn hay chọn sai", "3 câu này!"],
  hookPhu: "Bạn có 3 giây cho mỗi câu – thử ngay nhé",
  nhac: "nhac-goc/quiz-time.mp3",
  cta: ["Bạn đúng mấy câu?", "Comment số câu đúng & theo dõi page để chơi quiz mỗi tuần"],
  items: [
    {
      cau: "Students ___ in big cities often pay very high rents.",
      dapAn: ["live", "living", "are living"],
      dung: 1,
      giaiThich: "Rút gọn mệnh đề quan hệ: who live → living",
    },
    {
      cau: "The government should ___ measures to reduce traffic.",
      dapAn: ["make", "do", "take"],
      dung: 2,
      giaiThich: "take measures – không nói \"make/do measures\"",
    },
    {
      cau: "___ the heavy rain, the festival went ahead.",
      dapAn: ["Although", "Despite of", "Despite"],
      dung: 2,
      giaiThich: "Despite + danh từ, không có \"of\"; Although + mệnh đề",
    },
  ],
};

// ----- Tuần 09–15/11/2026 (làm sớm 5 Reel T2–T6) -----
export const REEL_NANG_BAND_GLOBALISATION: ReelNangBandProps = {
  nhan: "WRITING TASK 2 · GLOBALISATION",
  hook: ["Viết Globalisation", "mà kẹt ở 6.5?", "Thử 3 cấu trúc này"],
  hookPhu: "3 câu viết lại – chú ý phần tô cam",
  nhac: "nhac-goc/groove.mp3",
  nhanTruoc: "BAND 6.5",
  nhanSau: "BAND 8",
  items: [
    {
      b5: "Globalisation has made many local cultures disappear.",
      b7: "Arguably, globalisation has accelerated the erosion of local cultural identities.",
      hl: ["Arguably", "accelerated the erosion of"],
    },
    {
      b5: "International trade benefits both rich and poor countries, but not equally.",
      b7: "While international trade benefits all nations, its gains are by no means evenly distributed.",
      hl: ["by no means evenly distributed"],
    },
    {
      b5: "Multinational companies are the main reason why local businesses close.",
      b7: "It is multinational corporations that are largely driving small local firms out of business.",
      hl: ["It is multinational corporations that", "driving small local firms out of business"],
    },
  ],
};

export const REEL_SAI_DUNG_WRITING_1: ReelSaiDungProps = {
  nhan: "WRITING · SAI HAY ĐÚNG?",
  hook: ["4 lỗi Writing", "rất quen", "bạn vẫn mắc!"],
  hookPhu: "Tự đoán trước khi xem đáp án nhé",
  nhac: "nhac-goc/nang-som.mp3",
  cta: ["Bạn mắc mấy lỗi?", "Comment số lỗi & lưu lại để soát bài Writing"],
  items: [
    {
      sai: "The number of students are increasing.",
      dung: "The number of students is increasing.",
      hl: ["is increasing"],
      giaiThich: "\"The number of\" + danh từ số nhiều → động từ số ít",
    },
    {
      sai: "Although cars are convenient, but they cause pollution.",
      dung: "Although cars are convenient, they cause pollution.",
      hl: ["they cause pollution"],
      giaiThich: "Although và but không dùng chung trong một câu",
    },
    {
      sai: "This problem can be solved by many ways.",
      dung: "This problem can be solved in many ways.",
      hl: ["in many ways"],
      giaiThich: "Dùng \"in many ways\", không dùng \"by many ways\"",
    },
    {
      sai: "In conclusion, I totally agree this opinion.",
      dung: "In conclusion, I totally agree with this opinion.",
      hl: ["agree with"],
      giaiThich: "agree with + ý kiến / người",
    },
  ],
};

export const REEL_TU_VUNG_MEDIA: ReelTuVungProps = {
  nhan: "TỪ VỰNG IELTS · MEDIA",
  hook: ["Viết về Media", "mà chỉ biết", "\"fake news\"?"],
  hookPhu: "5 cụm từ chính xác cho Writing & Speaking",
  nhac: "nhac-goc/dao-pho.mp3",
  items: [
    {
      en: "to sensationalise the news",
      vi: "giật gân hoá tin tức",
      vd: "Some tabloids sensationalise the news to attract readers.",
    },
    {
      en: "misleading information",
      vi: "thông tin sai lệch, gây hiểu lầm",
      vd: "Misleading information spreads quickly on social media.",
    },
    {
      en: "to shape public opinion",
      vi: "định hướng dư luận",
      vd: "Newspapers can shape public opinion on political issues.",
    },
    {
      en: "an invasion of privacy",
      vi: "sự xâm phạm quyền riêng tư",
      vd: "Photographing celebrities at home is an invasion of privacy.",
    },
    {
      en: "to verify sources",
      vi: "kiểm chứng nguồn tin",
      vd: "Reporters should always verify sources before publishing.",
    },
  ],
};

export const REEL_PARAPHRASE_DE_BAI_1: ReelNangBandProps = {
  nhan: "WRITING TASK 2 · PARAPHRASE",
  hook: ["Mở bài", "chép nguyên đề?", "Xem cách đổi!"],
  hookPhu: "3 câu đề viết lại – chú ý phần tô cam",
  nhac: "nhac-goc/groove.mp3",
  nhanTruoc: "ĐỀ BÀI",
  nhanSau: "MỞ BÀI",
  cta: ["Lưu lại & thử paraphrase 1 đề!", "Comment câu của bạn & theo dõi page nhé"],
  items: [
    {
      b5: "Many people believe that university education should be free.",
      b7: "It is widely argued that tertiary education ought to be provided free of charge.",
      hl: ["It is widely argued that", "tertiary education", "free of charge"],
    },
    {
      b5: "The number of cars on the road is increasing.",
      b7: "There has been an increase in the number of vehicles on the roads.",
      hl: ["There has been an increase in", "vehicles"],
    },
    {
      b5: "Some people think children should learn a foreign language at primary school.",
      b7: "Some argue that foreign languages should be taught to children at primary level.",
      hl: ["Some argue that", "should be taught to children", "at primary level"],
    },
  ],
};

export const REEL_SAI_DUNG_SPEAKING_2: ReelSaiDungProps = {
  nhan: "SPEAKING · SAI HAY ĐÚNG?",
  hook: ["4 câu Speaking", "khiến bạn kẹt ở 6.0", "mà không hề biết!"],
  hookPhu: "Tự đoán trước khi xem đáp án nhé",
  nhac: "ikoliks-upbeat-energetic-background-music-426530.mp3",
  items: [
    {
      sai: "I'm used to get up early.",
      dung: "I'm used to getting up early.",
      hl: ["getting up"],
      giaiThich: "be used to + V-ing = đã quen với việc gì",
    },
    {
      sai: "Nowadays, people are more and more busier.",
      dung: "Nowadays, people are busier and busier.",
      hl: ["busier and busier"],
      giaiThich: "So sánh kép: adj-er and adj-er, không thêm \"more\"",
    },
    {
      sai: "I wish I can travel more.",
      dung: "I wish I could travel more.",
      hl: ["could"],
      giaiThich: "wish + quá khứ → mong ước trái với hiện tại",
    },
    {
      sai: "It's worth to visit Hoi An.",
      dung: "It's worth visiting Hoi An.",
      hl: ["worth visiting"],
      giaiThich: "be worth + V-ing, không dùng \"to V\"",
    },
  ],
};

// ----- Tuần 09–15/11/2026 (T7–CN, đăng tay MBS) -----
export const REEL_QUIZ_MASTER_1: ReelQuizProps = {
  nhan: "QUIZ CUỐI TUẦN",
  hook: ["Quiz band 7+", "người band 6.5", "vẫn chọn sai!"],
  hookPhu: "Bạn có 3 giây cho mỗi câu – thử ngay nhé",
  nhac: "nhac-goc/quiz-time.mp3",
  cta: ["Bạn đúng mấy câu?", "Comment số câu đúng & lưu lại để ôn nhé"],
  items: [
    {
      cau: "These results are ___ with earlier studies.",
      dapAn: ["coherent", "consistent", "constant"],
      dung: 1,
      giaiThich: "be consistent with = khớp với; coherent = mạch lạc",
    },
    {
      cau: "Not only ___ money, but cycling also improves fitness.",
      dapAn: ["cycling saves", "does cycling save", "cycling does save"],
      dung: 1,
      giaiThich: "Not only đứng đầu câu → đảo ngữ: does + S + V",
    },
    {
      cau: "___, social media has made people lonelier.",
      dapAn: ["In a certain extent", "To a certain extent", "At a certain extent"],
      dung: 1,
      giaiThich: "Hedging chuẩn: to a certain extent / to some extent",
    },
  ],
};

export const REEL_TU_VUNG_FOOD: ReelTuVungProps = {
  nhan: "TỪ VỰNG IELTS · FOOD",
  hook: ["Nói về Food", "mà chỉ biết", "\"delicious\"?"],
  hookPhu: "5 cụm từ tự nhiên cho Speaking & Writing",
  nhac: "nhac-goc/ngay-hoi.mp3",
  cta: ["Lưu lại để nói Food tự nhiên!", "Comment món bạn mê nhất nhé!"],
  items: [
    {
      en: "a balanced diet",
      vi: "chế độ ăn cân bằng",
      vd: "I try to have a balanced diet.",
    },
    {
      en: "home-cooked meals",
      vi: "bữa ăn nấu tại nhà",
      vd: "Nothing beats home-cooked meals.",
    },
    {
      en: "to eat out",
      vi: "đi ăn ở ngoài",
      vd: "We often eat out on Saturday nights.",
    },
    {
      en: "street food",
      vi: "đồ ăn đường phố",
      vd: "Saigon is famous for street food.",
    },
    {
      en: "to skip breakfast",
      vi: "bỏ bữa sáng",
      vd: "I often skip breakfast on weekdays.",
    },
  ],
};

// ----- Tuần 16–22/11/2026 (đăng tay MBS) -----
export const REEL_NANG_BAND_URBANISATION: ReelNangBandProps = {
  nhan: "WRITING TASK 2 · URBANISATION",
  hook: ["Viết về đô thị", "mà câu nào", "cũng \"crowded\"?"],
  hookPhu: "3 câu viết lại – chú ý phần tô cam",
  nhac: "nhac-goc/groove.mp3",
  nhanTruoc: "BAND 5.5",
  nhanSau: "BAND 7",
  cta: ["Lưu lại & viết thử 1 câu!", "Theo dõi page để nhận bài mẫu Writing"],
  items: [
    {
      b5: "Many people move to cities because they want to find jobs.",
      b7: "Rural residents are migrating to cities in search of better employment prospects.",
      hl: ["in search of", "employment prospects"],
    },
    {
      b5: "Cities are growing fast, so house prices are very high.",
      b7: "Rapid urban growth has put decent housing beyond the reach of many families.",
      hl: ["Rapid urban growth", "beyond the reach of"],
    },
    {
      b5: "People who live in big cities often feel stressed and lonely.",
      b7: "Those living in large cities often experience high levels of stress and isolation.",
      hl: ["Those living in", "high levels of stress and isolation"],
    },
  ],
};

export const REEL_SAI_DUNG_WRITING_2: ReelSaiDungProps = {
  nhan: "WRITING · SAI HAY ĐÚNG?",
  hook: ["4 lỗi Writing", "giữ bạn ở 6.0", "mà ít ai để ý!"],
  hookPhu: "Tự đoán trước khi xem đáp án nhé",
  nhac: "nhac-goc/nang-som.mp3",
  cta: ["Bạn mắc mấy lỗi?", "Comment số lỗi & lưu lại để soát bài Writing"],
  items: [
    {
      sai: "The amount of people using buses has risen.",
      dung: "The number of people using buses has risen.",
      hl: ["The number of"],
      giaiThich: "people đếm được → the number of; amount of + danh từ không đếm được",
    },
    {
      sai: "Since 2010, the figure rose steadily.",
      dung: "Since 2010, the figure has risen steadily.",
      hl: ["has risen"],
      giaiThich: "Since + mốc thời gian → thì hiện tại hoàn thành",
    },
    {
      sai: "Many cities are overcrowded, this leads to traffic jams.",
      dung: "Many cities are overcrowded, which leads to traffic jams.",
      hl: ["which leads to"],
      giaiThich: "Nối 2 mệnh đề bằng dấu phẩy là lỗi comma splice → dùng which",
    },
    {
      sai: "Studying abroad has benefits, such as students become independent.",
      dung: "Studying abroad has benefits, such as greater independence.",
      hl: ["such as greater independence"],
      giaiThich: "such as + danh từ / cụm danh từ, không + mệnh đề",
    },
  ],
};

export const REEL_TU_VUNG_EDUCATION: ReelTuVungProps = {
  nhan: "TỪ VỰNG IELTS · EDUCATION",
  hook: ["Viết Education", "mà chỉ biết", "\"study hard\"?"],
  hookPhu: "5 cụm từ chính xác cho Writing & Speaking",
  nhac: "nhac-goc/dao-pho.mp3",
  cta: ["Lưu lại để ôn trước ngày thi!", "Theo dõi page để nhận từ vựng mỗi tuần"],
  items: [
    {
      en: "to drop out of school",
      vi: "bỏ học giữa chừng",
      vd: "Poverty forces many teenagers to drop out of school.",
    },
    {
      en: "to acquire practical skills",
      vi: "tiếp thu kỹ năng thực tế",
      vd: "Internships help students acquire practical skills.",
    },
    {
      en: "a well-rounded education",
      vi: "nền giáo dục toàn diện",
      vd: "Arts subjects contribute to a well-rounded education.",
    },
    {
      en: "to keep up with the curriculum",
      vi: "theo kịp chương trình học",
      vd: "Some students struggle to keep up with the curriculum.",
    },
    {
      en: "academic performance",
      vi: "kết quả học tập",
      vd: "Lack of sleep can harm academic performance.",
    },
  ],
};

export const REEL_PARAPHRASE_ENVIRONMENT: ReelNangBandProps = {
  nhan: "WRITING · PARAPHRASE",
  hook: ["Paraphrase", "chỉ biết đổi", "từ đồng nghĩa?"],
  hookPhu: "Giữ nguyên nghĩa – chú ý phần tô cam",
  nhac: "nhac-goc/tung-bung.mp3",
  nhanTruoc: "CÂU GỐC",
  nhanSau: "PARAPHRASE",
  cta: ["Lưu lại & thử viết 1 câu!", "Comment câu của bạn & theo dõi page nhé"],
  items: [
    {
      b5: "People are buying more and more things, and this harms the environment.",
      b7: "Rising consumerism is arguably taking a heavy toll on the environment.",
      hl: ["Rising consumerism", "arguably", "taking a heavy toll on"],
    },
    {
      b5: "Governments rarely punish companies that pollute rivers.",
      b7: "Seldom are companies held accountable for polluting rivers.",
      hl: ["Seldom are companies held accountable"],
    },
    {
      b5: "Climate change happens mainly because we burn fossil fuels.",
      b7: "Climate change is largely attributable to the burning of fossil fuels.",
      hl: ["largely attributable to", "the burning of"],
    },
  ],
};

export const REEL_NANG_BAND_SPEAKING_TEACHERS: ReelNangBandProps = {
  nhan: "SPEAKING PART 1 · TEACHERS",
  hook: ["20/11 rồi!", "Nói về thầy cô", "bằng tiếng Anh?"],
  hookPhu: "3 câu tự nhiên hơn – chú ý phần tô cam",
  nhac: "ikoliks-upbeat-energetic-background-music-426530.mp3",
  nhanTruoc: "BAND 4.5",
  nhanSau: "BAND 6",
  cta: ["Lưu lại & tập nói theo ngay!", "Comment tên thầy cô bạn nhớ nhất nhé!"],
  items: [
    {
      b5: "Yes. My teacher is very kind.",
      b7: "Yes, I do. My primary teacher was very kind and patient with us.",
      hl: ["Yes, I do.", "was very kind and patient with us"],
    },
    {
      b5: "I like teacher who funny.",
      b7: "I prefer teachers who make lessons fun and easy to follow.",
      hl: ["teachers who make lessons fun"],
    },
    {
      b5: "In Vietnam, we have Teacher Day, we give flowers.",
      b7: "On Teachers' Day, students usually give their teachers flowers to say thank you.",
      hl: ["On Teachers' Day", "to say thank you"],
    },
  ],
};

export const REEL_QUIZ_TU_DE_NHAM: ReelQuizProps = {
  nhan: "QUIZ CUỐI TUẦN",
  hook: ["3 cặp từ", "band 6 vẫn", "chọn nhầm!"],
  hookPhu: "Bạn có 3 giây cho mỗi câu – thử ngay nhé",
  nhac: "nhac-goc/quiz-time.mp3",
  cta: ["Bạn đúng mấy câu?", "Comment số câu đúng & lưu lại để ôn nhé"],
  items: [
    {
      cau: "The ban had little ___ on air quality.",
      dapAn: ["affect", "effect", "affection"],
      dung: 1,
      giaiThich: "have an effect on (danh từ); affect là động từ",
    },
    {
      cau: "Prices ___ sharply after the tax increase.",
      dapAn: ["rose", "raised", "arose"],
      dung: 0,
      giaiThich: "rise không cần tân ngữ; raise + tân ngữ (raise prices)",
    },
    {
      cau: "A used car is more ___ than a new one.",
      dapAn: ["economic", "economical", "economy"],
      dung: 1,
      giaiThich: "economical = tiết kiệm; economic = thuộc về kinh tế",
    },
  ],
};

export const REEL_TU_VUNG_IDIOMS_WEEKEND: ReelTuVungProps = {
  nhan: "SPEAKING · IDIOMS CUỐI TUẦN",
  hook: ["Kể về cuối tuần", "mà chỉ biết", "\"I relax\"?"],
  hookPhu: "5 cụm tự nhiên cho Speaking – KHÔNG dùng trong Writing Task 2",
  nhac: "nhac-goc/ngay-hoi.mp3",
  cta: ["Lưu lại để nói tự nhiên hơn!", "Comment cuối tuần của bạn nhé!"],
  items: [
    {
      en: "to recharge your batteries",
      vi: "nạp lại năng lượng",
      vd: "Weekends are a chance to recharge your batteries.",
    },
    {
      en: "a couch potato",
      vi: "người lười, chỉ nằm xem TV",
      vd: "On rainy weekends, I turn into a couch potato.",
    },
    {
      en: "to let your hair down",
      vi: "xả hơi, thả lỏng hết mình",
      vd: "Karaoke is a great way to let your hair down.",
    },
    {
      en: "to catch up with friends",
      vi: "gặp lại, hàn huyên với bạn bè",
      vd: "I usually catch up with friends over coffee.",
    },
    {
      en: "to sleep in",
      vi: "ngủ nướng",
      vd: "I always sleep in on Sunday mornings.",
    },
  ],
};

// ===== Tuần 23–29/11/2026 =====
export const REEL_NANG_BAND_TASK1_ENERGY: ReelNangBandProps = {
  nhan: "WRITING TASK 1 · ENERGY",
  hook: ["Task 1 chỉ biết", "\"went up\" với", "\"didn't change\"?"],
  hookPhu: "3 câu mô tả số liệu – chú ý phần tô cam",
  nhac: "nhac-goc/groove.mp3",
  nhanTruoc: "BAND 5.5",
  nhanSau: "BAND 7",
  cta: ["Lưu lại cho bài Task 1!", "Comment 1 câu mô tả số liệu của bạn nhé"],
  items: [
    {
      b5: "The use of solar energy went up a lot after 2000.",
      b7: "Solar power use rose dramatically after 2000, peaking at 40% in 2020.",
      hl: ["rose dramatically", "peaking at 40%"],
    },
    {
      b5: "Coal was 50% and gas was 25%.",
      b7: "Coal accounted for half of all energy use, twice the figure for gas.",
      hl: ["accounted for", "twice the figure for gas"],
    },
    {
      b5: "After 2015, nuclear power did not change much.",
      b7: "From 2015 onwards, nuclear power remained relatively stable at around 10%.",
      hl: ["From 2015 onwards", "remained relatively stable"],
    },
  ],
};

export const REEL_SAI_DUNG_WRITING_3: ReelSaiDungProps = {
  nhan: "WRITING · SAI HAY ĐÚNG?",
  hook: ["Band 6.5", "vẫn mắc 4 lỗi", "rất tinh tế này!"],
  hookPhu: "Tự đoán trước khi xem đáp án nhé",
  nhac: "nhac-goc/nang-som.mp3",
  cta: ["Bạn bắt được mấy lỗi?", "Comment số lỗi & lưu lại để soát bài Writing"],
  items: [
    {
      sai: "Not until the 1990s the internet became popular.",
      dung: "Not until the 1990s did the internet become popular.",
      hl: ["did the internet become"],
      giaiThich: "Not until… đứng đầu câu → đảo trợ động từ lên trước chủ ngữ",
    },
    {
      sai: "It is the lack of funding that cause most of these problems.",
      dung: "It is the lack of funding that causes most of these problems.",
      hl: ["that causes"],
      giaiThich: "Câu chẻ: động từ chia theo \"the lack\" (số ít)",
    },
    {
      sai: "Having analysed the data, the conclusion is clear.",
      dung: "Having analysed the data, researchers reached a clear conclusion.",
      hl: ["researchers reached"],
      giaiThich: "Chủ ngữ sau dấu phẩy phải là người \"analysed the data\"",
    },
    {
      sai: "The main reason for this is because jobs are scarce.",
      dung: "The main reason for this is that jobs are scarce.",
      hl: ["is that"],
      giaiThich: "The reason… is that – không dùng because (lặp nghĩa)",
    },
  ],
};

export const REEL_TU_VUNG_FAMILY: ReelTuVungProps = {
  nhan: "TỪ VỰNG IELTS · FAMILY",
  hook: ["Viết về Family", "mà chỉ biết", "\"love family\"?"],
  hookPhu: "5 cụm từ chính xác cho Writing & Speaking",
  nhac: "nhac-goc/dao-pho.mp3",
  cta: ["Lưu lại để ôn trước ngày thi!", "Theo dõi page để nhận từ vựng mỗi tuần"],
  items: [
    {
      en: "to raise children",
      vi: "nuôi dạy con cái",
      vd: "Many parents find it hard to raise children in cities.",
    },
    {
      en: "an extended family",
      vi: "đại gia đình nhiều thế hệ",
      vd: "I grew up in an extended family with my grandparents.",
    },
    {
      en: "to spend quality time",
      vi: "dành thời gian thật sự bên nhau",
      vd: "Parents should spend quality time with their children.",
    },
    {
      en: "the generation gap",
      vi: "khoảng cách thế hệ",
      vd: "Social media has widened the generation gap.",
    },
    {
      en: "to share household chores",
      vi: "chia sẻ việc nhà",
      vd: "Couples today often share household chores.",
    },
  ],
};

export const REEL_PARAPHRASE_HEALTH: ReelNangBandProps = {
  nhan: "WRITING TASK 2 · PARAPHRASE",
  hook: ["Mở bài Health", "chép y đề bài?", "Đổi cấu trúc đi!"],
  hookPhu: "3 cách viết lại đề – giữ nguyên nghĩa",
  nhac: "nhac-goc/tung-bung.mp3",
  nhanTruoc: "ĐỀ BÀI",
  nhanSau: "MỞ BÀI",
  cta: ["Lưu lại & thử paraphrase 1 đề!", "Comment câu mở bài của bạn nhé"],
  items: [
    {
      b5: "Some people think governments should spend more money on public health.",
      b7: "Some contend that governments should allocate more funding to public health.",
      hl: ["Some contend that", "allocate more funding to"],
    },
    {
      b5: "Fast food is becoming more and more popular among teenagers.",
      b7: "Fast food has been gaining popularity among adolescents.",
      hl: ["has been gaining popularity", "adolescents"],
    },
    {
      b5: "Many people do not do enough exercise, and this causes health problems.",
      b7: "Insufficient physical activity leads to health problems for many people.",
      hl: ["Insufficient physical activity", "leads to"],
    },
  ],
};

export const REEL_SAI_DUNG_SPEAKING_3: ReelSaiDungProps = {
  nhan: "SPEAKING · SAI HAY ĐÚNG?",
  hook: ["4 câu Speaking", "band 6 vẫn nói", "sai mỗi ngày!"],
  hookPhu: "Tự đoán trước khi xem đáp án nhé",
  nhac: "ikoliks-upbeat-energetic-background-music-426530.mp3",
  cta: ["Bạn nói sai mấy câu?", "Comment số câu & lưu lại nhé"],
  items: [
    {
      sai: "I prefer reading than watching TV.",
      dung: "I prefer reading to watching TV.",
      hl: ["to watching"],
      giaiThich: "prefer A to B – không dùng \"than\"",
    },
    {
      sai: "It's the first time I visit Hanoi.",
      dung: "It's the first time I've visited Hanoi.",
      hl: ["I've visited"],
      giaiThich: "It's the first time + thì hiện tại hoàn thành",
    },
    {
      sai: "I'd rather to stay at home tonight.",
      dung: "I'd rather stay at home tonight.",
      hl: ["I'd rather stay"],
      giaiThich: "would rather + V nguyên mẫu, không \"to\"",
    },
    {
      sai: "People spend a lot of time to use smartphones.",
      dung: "People spend a lot of time using smartphones.",
      hl: ["using"],
      giaiThich: "spend time + V-ing",
    },
  ],
};

export const REEL_QUIZ_GIOI_TU: ReelQuizProps = {
  nhan: "QUIZ CUỐI TUẦN",
  hook: ["Giới từ đi kèm", "band 6 vẫn", "chọn sai!"],
  hookPhu: "Bạn có 3 giây cho mỗi câu – thử ngay nhé",
  nhac: "nhac-goc/quiz-time.mp3",
  cta: ["Bạn đúng mấy câu?", "Comment số câu đúng & lưu lại để ôn nhé"],
  items: [
    {
      cau: "There is a growing demand ___ skilled workers.",
      dapAn: ["of", "for", "on"],
      dung: 1,
      giaiThich: "demand for (không dùng demand of)",
    },
    {
      cau: "The sharp increase ___ house prices worries young people.",
      dapAn: ["of", "in", "on"],
      dung: 1,
      giaiThich: "increase in + thứ tăng; of + con số",
    },
    {
      cau: "Tourism can ___ a significant contribution to the economy.",
      dapAn: ["do", "give", "make"],
      dung: 2,
      giaiThich: "make a contribution to (cụm cố định)",
    },
  ],
};

export const REEL_TU_VUNG_HOMETOWN: ReelTuVungProps = {
  nhan: "SPEAKING · NÓI VỀ QUÊ NHÀ",
  hook: ["Nói về quê nhà", "mà chỉ biết", "\"beautiful\"?"],
  hookPhu: "5 cụm tự nhiên cho Speaking – không dùng idioms trong Writing Task 2",
  nhac: "nhac-goc/pho-hoi.mp3",
  cta: ["Lưu lại để nói tự nhiên hơn!", "Comment: quê bạn ở đâu?"],
  items: [
    {
      en: "off the beaten track",
      vi: "hẻo lánh, ít khách du lịch biết",
      vd: "My hometown is a little off the beaten track.",
    },
    {
      en: "a close-knit community",
      vi: "cộng đồng gắn bó khăng khít",
      vd: "My village is a close-knit community.",
    },
    {
      en: "a stone's throw from",
      vi: "rất gần, chỉ cách vài bước",
      vd: "My house is a stone's throw from the beach.",
    },
    {
      en: "changed beyond recognition",
      vi: "thay đổi đến mức không nhận ra",
      vd: "My neighbourhood has changed beyond recognition.",
    },
    {
      en: "the hustle and bustle",
      vi: "sự ồn ào, tấp nập",
      vd: "I sometimes miss the hustle and bustle of Saigon.",
    },
  ],
};

// ===== Tuần 30/11–06/12/2026 =====
export const REEL_NANG_BAND_TRANSPORT: ReelNangBandProps = {
  nhan: "WRITING TASK 2 · TRANSPORT",
  hook: ["Viết Transport", "mà vẫn sai", "ngữ pháp cơ bản?"],
  hookPhu: "3 câu viết lại – chú ý phần tô cam",
  nhac: "nhac-goc/groove.mp3",
  nhanTruoc: "BAND 4.5",
  nhanSau: "BAND 6",
  cta: ["Lưu lại & viết thử 1 câu!", "Theo dõi page để nhận bài mẫu Writing"],
  items: [
    {
      b5: "Public transport is cheap, people should use it.",
      b7: "Public transport is cheap, so more people should use it.",
      hl: ["so more people should use it"],
    },
    {
      b5: "Traffic jam is a big problem in my city.",
      b7: "Traffic congestion has become a serious problem in many large cities.",
      hl: ["Traffic congestion", "has become a serious problem"],
    },
    {
      b5: "If the government build more bus, people will not drive car.",
      b7: "If the government builds more bus routes, fewer people will drive.",
      hl: ["builds more bus routes", "fewer people will drive"],
    },
  ],
};

export const REEL_SAI_DUNG_WRITING_4: ReelSaiDungProps = {
  nhan: "WRITING · SAI HAY ĐÚNG?",
  hook: ["4 lỗi Writing", "band 6 vẫn mắc", "mà không biết!"],
  hookPhu: "Tự đoán trước khi xem đáp án nhé",
  nhac: "nhac-goc/nang-som.mp3",
  cta: ["Bạn bắt được mấy lỗi?", "Comment số lỗi & lưu lại để soát bài Writing"],
  items: [
    {
      sai: "People are more concerned about environment now.",
      dung: "People are more concerned about the environment now.",
      hl: ["the environment"],
      giaiThich: "Môi trường tự nhiên: the environment",
    },
    {
      sai: "Technology has many benefits, however it also has drawbacks.",
      dung: "Technology has many benefits; however, it also has drawbacks.",
      hl: ["; however,"],
      giaiThich: "Trước however dùng ; hoặc dấu chấm, không dùng phẩy",
    },
    {
      sai: "Children who exposed to violent games may become aggressive.",
      dung: "Children exposed to violent games may become aggressive.",
      hl: ["Children exposed to"],
      giaiThich: "who are exposed → exposed (rút gọn)",
    },
    {
      sai: "This policy will have a huge impact to the economy.",
      dung: "This policy will have a huge impact on the economy.",
      hl: ["impact on"],
      giaiThich: "have an impact on – không dùng \"to\"",
    },
  ],
};

export const REEL_TU_VUNG_WORK: ReelTuVungProps = {
  nhan: "TỪ VỰNG IELTS · WORK",
  hook: ["Nói về Work", "mà chỉ biết", "\"good job\"?"],
  hookPhu: "5 cụm từ chính xác cho Writing & Speaking",
  nhac: "nhac-goc/dao-pho.mp3",
  cta: ["Lưu lại để ôn trước ngày thi!", "Theo dõi page để nhận từ vựng mỗi tuần"],
  items: [
    {
      en: "overqualified for",
      vi: "có trình độ vượt yêu cầu công việc",
      vd: "Many graduates are overqualified for their first jobs.",
    },
    {
      en: "to strike a work-life balance",
      vi: "cân bằng công việc – cuộc sống",
      vd: "It is hard to strike a work-life balance in big cities.",
    },
    {
      en: "to climb the career ladder",
      vi: "thăng tiến trong sự nghiệp",
      vd: "Ambitious employees often work overtime to climb the career ladder.",
    },
    {
      en: "to lay off staff",
      vi: "cắt giảm nhân sự",
      vd: "Many firms had to lay off staff during the pandemic.",
    },
    {
      en: "job satisfaction",
      vi: "sự hài lòng với công việc",
      vd: "Flexible hours can greatly improve job satisfaction.",
    },
  ],
};

export const REEL_PARAPHRASE_SCIENCE: ReelNangBandProps = {
  nhan: "WRITING TASK 2 · PARAPHRASE",
  hook: ["Mở bài Science", "chép y đề bài?", "Xem cách đổi!"],
  hookPhu: "3 cách viết lại đề – giữ nguyên nghĩa",
  nhac: "nhac-goc/tung-bung.mp3",
  nhanTruoc: "ĐỀ BÀI",
  nhanSau: "MỞ BÀI",
  cta: ["Lưu lại & thử paraphrase 1 đề!", "Comment câu mở bài của bạn nhé"],
  items: [
    {
      b5: "Some people think that artificial intelligence will replace teachers in the future.",
      b7: "There is a view that AI will one day take over from teachers.",
      hl: ["There is a view that", "take over from"],
    },
    {
      b5: "Governments spend a lot of money on space exploration.",
      b7: "Considerable public funds are devoted to space exploration.",
      hl: ["Considerable public funds", "are devoted to"],
    },
    {
      b5: "Scientific research should be paid for by governments, not private companies.",
      b7: "Scientific research should be state-funded rather than financed by private firms.",
      hl: ["state-funded", "rather than financed by"],
    },
  ],
};

export const REEL_NANG_BAND_SPEAKING_SHOPPING: ReelNangBandProps = {
  nhan: "SPEAKING PART 3 · SHOPPING",
  hook: ["Part 3 band 6.5", "nghe vẫn", "\"sách vở\"?"],
  hookPhu: "3 câu tự nhiên hơn – chú ý phần tô cam",
  nhac: "nhac-goc/pho-hoi.mp3",
  nhanTruoc: "BAND 6.5",
  nhanSau: "BAND 8",
  cta: ["Lưu lại & tập nói theo ngay!", "Theo dõi page để nhận mẹo Speaking"],
  items: [
    {
      b5: "I think advertising makes people buy things they don't need.",
      b7: "I'd argue that advertising often creates needs people never had.",
      hl: ["I'd argue that", "creates needs people never had"],
    },
    {
      b5: "Online shopping is good but sometimes people buy too much.",
      b7: "It's convenient, but it does make impulse buying easier.",
      hl: ["it does make", "impulse buying"],
    },
    {
      b5: "Maybe in the future, people will not go to shops anymore.",
      b7: "I doubt shops will vanish entirely; if anything, they'll adapt.",
      hl: ["I doubt", "vanish entirely", "if anything"],
    },
  ],
};

export const REEL_QUIZ_TREND: ReelQuizProps = {
  nhan: "QUIZ CUỐI TUẦN · TASK 1",
  hook: ["Mô tả xu hướng", "3 câu dễ", "mà hay chọn sai!"],
  hookPhu: "Bạn có 3 giây cho mỗi câu – thử ngay nhé",
  nhac: "nhac-goc/quiz-time.mp3",
  cta: ["Bạn đúng mấy câu?", "Comment số câu đúng & lưu lại để ôn nhé"],
  items: [
    {
      cau: "Sales rose ___ 20% to 35%.",
      dapAn: ["since", "from", "between"],
      dung: 1,
      giaiThich: "rise from X to Y = tăng từ X lên Y",
    },
    {
      cau: "There was a ___ increase in sales.",
      dapAn: ["dramatic", "dramatically", "drama"],
      dung: 0,
      giaiThich: "Trước danh từ dùng tính từ: dramatic",
    },
    {
      cau: "The price rose ___ $5, from $10 to $15.",
      dapAn: ["with", "at", "by"],
      dung: 2,
      giaiThich: "by + phần tăng thêm (thêm $5)",
    },
  ],
};

export const REEL_TU_VUNG_WEATHER: ReelTuVungProps = {
  nhan: "SPEAKING · NÓI VỀ THỜI TIẾT",
  hook: ["Nói về thời tiết", "mà chỉ biết", "\"very hot\"?"],
  hookPhu: "5 cụm tự nhiên cho Speaking – không dùng idioms trong Writing Task 2",
  nhac: "nhac-goc/gio-mua.mp3",
  cta: ["Lưu lại để nói tự nhiên hơn!", "Comment: thời tiết chỗ bạn hôm nay?"],
  items: [
    {
      en: "boiling hot",
      vi: "nóng như đổ lửa",
      vd: "Saigon is boiling hot in April.",
    },
    {
      en: "pouring with rain",
      vi: "mưa như trút nước",
      vd: "It was pouring with rain all day.",
    },
    {
      en: "soaked to the skin",
      vi: "ướt sũng, ướt như chuột lột",
      vd: "I got soaked to the skin yesterday.",
    },
    {
      en: "a cold snap",
      vi: "đợt rét đột ngột",
      vd: "Hanoi gets a cold snap every winter.",
    },
    {
      en: "to brighten up",
      vi: "trời hửng nắng, sáng sủa lên",
      vd: "It should brighten up soon.",
    },
  ],
};
