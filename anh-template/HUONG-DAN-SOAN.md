# Hướng dẫn soạn bài ảnh Fanpage (4 ảnh vuông) – IELTS Ngọc Tỉnh

Mỗi bài = 4 ảnh vuông 1080×1080 (Facebook xếp lưới 2×2) + caption + bình luận đầu tiên. Anh Tỉnh tự đăng trên Meta Business Suite lúc 11:30 mỗi ngày. Đối tượng: học sinh cấp 3, sinh viên, người đi làm luyện IELTS band 4.5 → 7.5+.

## Cách chạy
```
cd anh-template
python3 gen.py batch_aN --out /tmp/anh_aN          # dựng toàn bộ
python3 gen.py batch_aN --only slug1,slug2 --out /tmp/anh_aN
```
Kết quả: `<out>/YYYY-MM/YYYY-MM-DD_slug/{1,2,3,4}.png` + `caption.txt`. Dòng `CHECK …` nghĩa là chữ phải thu nhỏ nhiều (k < 0.8) hoặc vẫn tràn → PHẢI rút gọn nội dung slide đó rồi dựng lại cho tới khi không còn CHECK nào.

## Mẫu tham chiếu
`batch_a0.py` (6 bài mẫu tuần 14–20/12/2026) – xem kỹ trước khi soạn: độ dài chữ mỗi slide, giọng caption, cách đặt đáp án ở bình luận đầu tiên.

## Cấu trúc dữ liệu
```python
from kit_anh import post, pdf_post
POSTS = [
  post(date, slug, series, pal, title, slides=[4 dict], caption="""…""", comment="""…""", tags="#… #…"),
  pdf_post(date, "KW"),   # bài tặng PDF: chỉ cần ngày + từ khoá
]
```
- `slug`: không dấu, gạch nối, duy nhất. `title`: tiêu đề nội bộ tiếng Việt (ghi vào lịch).
- `pal` (màu nền) theo series – GIỮ CỐ ĐỊNH để người xem nhận ra series:
  grammar→navy · vocab→mint · upgrade→cream (ảnh bìa `pal="sunset"`) · mistake→lemon · skill→sky · speaking→grape · phrase→grape · writing→cream · task1→sky · quiz→ink
- Cú pháp chữ: `**x**` tô nổi (trong tiêu đề h1/h2 thành chữ màu cam), `__x__` chữ màu nhấn đậm, `~~x~~` gạch đỏ, `\n` xuống dòng, `______` (≥3 gạch dưới) = ô trống điền từ, `→` tự thành mũi tên.
- Mỗi slide có thể đặt `pal=` riêng (ví dụ ảnh bìa upgrade dùng sunset).

### Các loại slide (`type`)
| type | trường | gợi ý độ dài |
|---|---|---|
| cover | pill, title (3 dòng, mỗi dòng ≤ 22 ký tự), sub (≤ 90 ký tự), emoji, tags (≤ 2 chip) | ảnh 1 luôn là cover |
| vocab | heading, items: [w, pos, vi, col[≤2], ex] | tối đa 3 mục |
| compare | pill?, heading, rows: [label?, bad, good, note?] | tối đa 2 dòng (row), câu ≤ 110 ký tự |
| ladder | heading, context?, steps: [band, text, why?] | 3 bậc, câu bậc cao ≤ 160 ký tự |
| text | heading, label?, paras[], fs (26–29), notes? | tổng ≤ 650 ký tự (fs 26) |
| list | pill?, heading, items: [t, d?] | 4–5 mục |
| quiz | pill?, heading, instr?, qs: [str hoặc {q, opts[]}], cta? | 4 câu (có cta) hoặc 5 câu (không cta) |
| cue | heading, topic, bullets[4], tip? | đề Speaking Part 2 |
| table | pill?, heading, cols[2–3], rows[≤5], tip? | ô ngắn |
| chart | heading, kind bar/line, title, labels, series[{name, vals}], unit, max, source | ≤ 6 nhãn, ≤ 3 đường/cột |
| cta | emoji, heading, sub?, box? | ít dùng |

## Khung 4 ảnh theo series
- **grammar** (Ngữ pháp nâng band): cover → compare (2 quy tắc) → compare (2 quy tắc) → quiz.
- **vocab** (Từ vựng theo chủ đề): cover → vocab (3) → vocab (3) → quiz điền từ.
- **upgrade** (Nâng band từng câu): cover(sunset) → ladder → ladder → list "rút ra" + thử thách.
- **mistake** (Lỗi sai hay gặp – một nhóm lỗi): cover → compare → compare → table quy tắc nhanh hoặc quiz.
- **skill** (Cách làm một dạng bài Reading/Listening, hoặc chiến lược Speaking/Writing): cover → list các bước → text/compare ví dụ minh hoạ (đoạn văn/transcript TỰ VIẾT ngắn) → quiz/list lỗi bẫy.
- **speaking** (Bài mẫu Speaking): Part 2: cover → cue → text (bài mẫu ≤ 650 ký tự, tô cụm hay) → list cụm từ. Part 1/3: cover → text (2 câu hỏi + trả lời) → text (2 câu) → list cụm.
- **phrase** (Cụm từ / idioms theo tình huống – ví dụ "khen ai đó", "nói về áp lực thi", "đồng ý/không đồng ý lịch sự"): cover → vocab → vocab → quiz.
- **writing** (Bài mẫu Writing Task 2): cover → text (đề + dàn ý ngắn, hoặc Mở bài) → text (một đoạn thân bài mẫu, tô cụm hay) → list cụm từ/cấu trúc. Đề TỰ SOẠN, không chép đề Cambridge.
- **task1** (Bài mẫu Writing Task 1): cover → chart (hoặc table/process dạng list) "Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo" → text (overview + 1 body) → list cụm từ.
- **quiz** (Thử thách cuối tuần – sửa lỗi, chọn từ, collocation, paraphrase…): cover → quiz → quiz → table/list quy tắc. Đáp án đầy đủ ở bình luận đầu tiên.

## Độ khó theo level (cột level trong plan.json – KHÔNG ghi tên level lên ảnh/caption)
- **Mind Solid** (4.5 → 5.5): lỗi band 5 (mạo từ, chia động từ, word form, nối câu bằng dấu phẩy), từ vựng chủ đề phổ biến dùng chính xác, so sánh Band 4.5 → 6.
- **Mind Boost** (5.5 → 6.5) – chủ lực: collocation ít gặp hơn, paraphrase, mệnh đề rút gọn, điều kiện hỗn hợp, danh từ hoá, phát triển ý Task 2, Speaking Part 3 tự nhiên. So sánh Band 5.5 → 7.
- **Mind Master** (6.5 → 7.5+): sắc thái từ gần nghĩa, hedging, đảo ngữ, câu chẻ, từ C1–C2 đúng ngữ cảnh, lỗi tinh tế band 6.5 vẫn mắc. So sánh Band 6.5 → 8.
- Bài tập cùng độ khó với level; chỉ một đáp án đúng.
- Được ghi band của câu ví dụ ("Band 5 → 7.5"); không cam kết điểm, không chê trung tâm khác.

## Chất lượng (bắt buộc)
- Mọi câu tiếng Anh đúng 100% ngữ pháp, collocation tự nhiên (tự kiểm tra 2 lần). Nghĩa tiếng Việt chính xác, dễ hiểu.
- Thông tin về bài thi (thời gian, số câu, tiêu chí chấm) chỉ dùng điều chắc chắn khớp ielts.org; không chắc thì không viết.
- Số liệu biểu đồ: ghi "Số liệu minh hoạ"; overview phải khớp đúng số liệu.
- Ảnh và caption khớp nhau 100%; đáp án ở `comment` khớp đúng thứ tự câu hỏi.
- Không trùng chủ đề với Reel cùng ngày (`reels_by_date.json`) và không lặp nội dung đã có trong `posts-log.csv`, `batch_a*.py` khác (grep trước khi dùng một cụm/ví dụ).
- Emoji: chỉ dùng emoji phổ biến (Unicode ≤ 13).

## Caption
- Dòng 1: tiêu đề VIẾT HOA gây chú ý + 1 emoji. Đoạn ngắn, 120–250 chữ, có gạch đầu dòng tóm nội dung chính (người xem lướt caption cũng học được), 1 câu ⚠️ lỗi hay gặp hoặc 💡 mẹo, kết thúc bằng lời mời comment/lưu bài.
- KHÔNG tự thêm chữ ký/hashtag chung – hàm `post()` tự gắn; chỉ truyền `tags` 1–2 hashtag chủ đề.
- `comment` (bình luận đầu tiên): "✅ ĐÁP ÁN" + đáp án, hoặc "💡 Gợi ý…" cho bài không có bài tập.
- Mùa/lễ: có thể lồng nhẹ (Giáng sinh, Tết 06/02/2027, 8/3, 30/4–1/5, mùa thi THPT tháng 6, khai giảng 5/9, 20/10, 20/11…) nếu tự nhiên.
