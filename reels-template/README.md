# Mẫu Reels Fanpage – IELTS Ngọc Tỉnh (Remotion 4.0.529)

Video dọc 1080×1920, khoảng 30 giây, theo nhận diện navy #003D82 + cam.
- `ReelTuVung`: hook → 5 cụm từ (nghĩa + ví dụ) → CTA.
- `ReelNangBand`: hook → 3 câu Band 5 → Band 7+ (tô cam cụm nâng điểm) → CTA. Dùng được cho Writing lẫn Speaking (đặt `cta` riêng).
- `ReelQuiz`: hook → 3 câu "Chọn đáp án đúng" (A/B/C, đếm ngược 3 giây, hiện đáp án + giải thích) → CTA. Hợp nhạc upbeat cho Reel Chủ nhật.
- `ReelSaiDung`: hook → 4 câu "Sai hay đúng?" (2,2 giây cho người xem đoán, rồi gạch câu sai, hiện câu đúng tô cam + giải thích 💡) → CTA. Hợp Reel Speaking lỗi hay gặp.
`ReelNangBand` nhận thêm `nhanTruoc` / `nhanSau` tuỳ chọn để đổi nhãn thẻ (mặc định "BAND 5" → "BAND 7+"), dùng khi làm Reel theo level: Mind Solid "BAND 4.5" → "BAND 6", Mind Boost "BAND 5.5" → "BAND 7", Mind Master "BAND 6.5" → "BAND 8".
Mọi loại đều nhận `cta?: [dòng1, dòng2]` tuỳ chọn (chỉ dùng lời kêu gọi lưu bài / theo dõi page / comment).
Dữ liệu từng Reel nằm cuối `src/ReelsFanpage/ReelsFanpage.tsx`; mỗi Reel là một Composition trong `src/Root.tsx`.

Render (trong container cloud):
    npm ci || npm install
    HS=$(find /opt/pw-browsers \( -name headless_shell -o -name chrome-headless-shell \) -type f | head -1)   # bản mới tên là chrome-headless-shell
    npx remotion render src/index.ts <CompositionId> out/x.mp4 --browser-executable=$HS --concurrency=2

Nhạc nền (trường `nhac`, đường dẫn tính từ `public/audio/`). ĐỔI BÀI MỖI REEL, không dùng cùng một bài 2 Reel liền nhau:
- `nhac-goc/nang-som.mp3`: marimba pop tươi sáng, 118 bpm (hợp Reel từ vựng)
- `nhac-goc/dao-pho.mp3`: guitar mộc + tambourine vui, 112 bpm (hợp Speaking, đời sống)
- `nhac-goc/groove.mp3`: funk nhẹ, bass slap + kèn, 104 bpm (hợp Reel nâng band Writing)
- `nhac-goc/quiz-time.mp3`: 8-bit vui nhộn, 128 bpm (hợp quiz Chủ nhật)
- `nhac-goc/ngay-hoi.mp3`: steel drum + pizzicato vui tươi, 116 bpm (hợp Reel từ vựng đời sống, Chủ nhật)
- `nhac-goc/tung-bung.mp3`: sáo + clavinet nảy + kèn đồng, 122 bpm, giọng D (hợp Paraphrase / Writing / Speaking vui)
- `nhac-goc/pho-hoi.mp3`: vibraphone + electric piano nảy + kèn nhẹ, 114 bpm, giọng G (hợp Speaking đời sống, Reel Chủ nhật, từ vựng)
- `nhac-goc/gio-mua.mp3`: guitar nylon quạt chả + huýt sáo + glockenspiel, 120 bpm, giọng A (hợp Reel Chủ nhật, từ vựng đời sống, Speaking vui)
- `ikoliks-upbeat-energetic-background-music-426530.mp3`: Pixabay, upbeat (quiz / Chủ nhật)
- `fassounds-lofi-...112191.mp3`: lofi chậm, CHỈ dùng khi thật cần không khí yên tĩnh.
Nhạc trong `nhac-goc/` do Claude tự sáng tác bằng code (`music-gen/gen.py`, render FluidSynth + soundfont FluidR3_GM giấy phép MIT), là nhạc gốc nên không cần credit.
Muốn thêm bài mới: thêm một SONG trong `music-gen/gen.py` (apt-get install fluidsynth fluid-soundfont-gm; pip install mido), render rồi chuẩn hoá về -12 LUFS như các bài đang có.
Hiệu ứng (sfx/): Pixabay 382717 (whoosh) + pop tự tạo. BẮT BUỘC: anh Tỉnh thích Reel có sound effect hơn chỉ có nhạc – mọi Reel giữ nhạc vui tươi + SFX khớp từng nhịp (whoosh chuyển cảnh, pop khi hiện đáp án/thẻ quan trọng). Loại Reel mới cũng phải gắn SFX như vậy; được thêm SFX mới (tick, ding, buzz…) tự tạo hoặc từ Pixabay.

## Reels v2 (từ 07/12/2026) – nhạc khớp beat, nền đổi theo cảnh
- Một composition chung `ReelV2` (src/ReelsV2/). Nội dung mỗi Reel là dict Python trong `v2/batch_*.py` (danh sách cảnh).
- `python3 v2/publish.py <batch> [id…]`: sinh props `v2-data/<id>.json` + nhạc/SFX khớp phách `public/v2/<id>.mp3` (music-gen/beat.py, -14 LUFS), render `out/<id>.mp4`, chép sang `videos/YYYY-MM/<ngày>_reel-<slug>.mp4` + `.txt` (caption, bình luận đầu tiên) và ghi `posts-log.csv`.
- Loại cảnh: hook, chat (Vietlish), emoji (đoán, 4–5 giây), chart/sentence (Task 1 line/bar tự vẽ), recap, cta, pov, swap, myth, dissect, evidence (Reading passage / Listening transcript), family (word family), choice (This or That), scale (thang sắc thái), card (từ vựng theo mùa), mission (thử thách).
- Bảng màu/nền trong src/ReelsV2/theme.tsx (navy, cream, sunset, mint, grape, ocean, chalk, lemon, blush, neon, xmas, tet, sky); mỗi Reel 2–4 bảng màu, nền đổi theo cảnh bằng wipe tròn.
- Kiểu nhạc beat.py: pop, dance, latin, afro, funk, chip, house, future, trap, xmas, tet. Anh Tỉnh thích funk/afro/latin/pop vui tươi nhất; SFX khớp từng nhịp (bắt buộc).
- Anh Tỉnh duyệt (06/12/2026): đoán 4–5 giây, Reel 30–40 giây, có cảnh tóm tắt để người xem kịp tiêu hoá, đa dạng nền và nhạc.

### Reels v2 – đợt 2 (05/02 → 05/04/2027, làm 06/12/2026)
- Thêm 10 loại cảnh (src/ReelsV2/scenes3.tsx): spot (Sai ở đâu?), match (nối cặp), rank (xếp hạng Band), convo (học qua tin nhắn), wheel (vòng quay từ vựng), wordle (đoán từ ô màu), tier (tier list S/A/B/C), versus (Ai nói đúng?), stress (trọng âm), top5 (đếm ngược).
- Thêm 6 thể loại nhạc tự sáng tác trong beat.py (không tải nhạc ngoài được vì môi trường chỉ mở registry gói): jersey (jersey club, có tiếng “bed squeak”), amapiano (log drum), kpop (brass stab), disco (nu-disco, bass quãng tám), citypop (slap bass + e-piano), synthwave (arp 16 nốt). SFX mới: flip (lật ô Wordle), spin (vòng quay), whip, squeak.
- Thêm bảng màu: peach, lime, retro, candy, graph, valentine, forest; nền mới: blobs, zigzag, retro (mặt trời sọc + lưới neon), grid (giấy kẻ ô), hearts.
- Soạn nhanh bằng v2/kit.py (tự gán level theo chu kỳ S-B-B-B-M, id, bình luận đầu tiên). Nội dung: v2/batch_b6.py, batch_b7.py, batch_b8.py.

## Đợt 3 (240 Reel, 06/04 → 01/12/2027)
- Dữ liệu: `v2/batch_c1.py` … `v2/batch_c6.py` (40 Reel/file), lịch: `v2/LICH-240-REELS-DOT-3.md`.
- Kiểm tra trước khi render: `python3 v2/check_dur.py batch_cN` (30–42 giây, không trùng nhạc 2 ngày liền).
- Render: `SKIP_DONE=1 python3 v2/publish.py batch_cN` (bỏ qua Reel đã có mp4 trong `videos/`).

## Bài ảnh Fanpage (353 bài, 14/12/2026 → 01/12/2027)
Xem `../anh-template/` (gen.py, HUONG-DAN-SOAN.md) và `../anh-mbs/README.md`.
