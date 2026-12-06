"""Batch a2 – 35 bài (25/01/2027 – 28/02/2027): 30 bài ảnh + 5 bài tặng PDF."""
from kit_anh import post, pdf_post

POSTS = [
# ---------------- T2 25/01 – Ngữ pháp: so sánh hơn / nhất & so sánh kép ----------------
post("2027-01-25", "so-sanh-hon-nhat-so-sanh-kep", "grammar", "navy",
 "So sánh hơn, so sánh nhất và so sánh kép “the more…, the more…”",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🏙️",
       title="The more…,\n**the more…**\nviết sao cho đúng?",
       sub="So sánh hơn, so sánh nhất, so sánh kép – 4 lỗi band 6 hay gặp khi viết về thành phố.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="compare", pill="① SO SÁNH HƠN  •  ② SO SÁNH NHẤT",
       heading="Đừng **“nhân đôi”** so sánh",
       rows=[
        dict(label="① Tính từ ngắn + -er, tính từ dài + more (không dùng cả hai)",
             bad="Living in the city is more easier than living in the countryside.",
             good="Living in the city is **easier** than living in the countryside.",
             note="cheaper, easier, busier… nhưng more convenient, more expensive. Không bao giờ “more easier”."),
        dict(label="② So sánh nhất + nơi chốn → dùng “in”",
             bad="Ho Chi Minh City is the largest city of Vietnam.",
             good="Ho Chi Minh City is **the largest city in** Vietnam.",
             note="the + -est / the most … in + nơi chốn (in Vietnam, in my class); of + nhóm (of all, of the three)."),
       ]),
  dict(type="compare", pill="③ SO SÁNH KÉP  •  ④ NHẤN MẠNH",
       heading="Hai cấu trúc **ăn điểm** ở Task 2",
       rows=[
        dict(label="③ The + so sánh hơn + S + V, the + so sánh hơn + S + V",
             bad="The more cities grow, the more traffic becomes serious.",
             good="The more cities grow, **the more serious traffic becomes**.",
             note="Tính từ đi liền sau “the more / the -er”, không tách xuống cuối câu."),
        dict(label="④ Nhấn mạnh mức độ: much / far / considerably + so sánh hơn",
             bad="Renting a flat in Hanoi is very more expensive than in Hue.",
             good="Renting a flat in Hanoi is **far more expensive** than in Hue.",
             note="Không dùng “very” trước so sánh hơn; dùng much, far, considerably, slightly."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Viết dạng đúng của từ trong ngoặc",
       instr="Một số câu cần thêm the / more / most.",
       qs=["The metro is ______ (fast) than the bus during rush hour.",
           "This is ______ (modern) shopping centre in our city.",
           "The ______ (long) you live in a big city, the more you get used to the noise.",
           "Buses here are ______ (far / reliable) than they were ten years ago."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏙️ “THE MORE…, THE MORE…” – VIẾT SAO CHO ĐÚNG?

So sánh là cấu trúc dùng nhiều nhất khi bàn về thành phố – nông thôn, xưa – nay trong Task 2 và Speaking Part 3. Nhưng chỉ cần “nhân đôi” so sánh là câu mất điểm ngay.

4 quy tắc cần nhớ:
① Tính từ ngắn + -er, tính từ dài + more: easier, more convenient (không “more easier”)
② So sánh nhất + nơi chốn → in: the largest city in Vietnam
③ So sánh kép: The more cities grow, the more serious traffic becomes.
④ Nhấn mạnh bằng much / far / considerably: far more expensive (không “very more”)

⚠️ Lỗi hay gặp nhất với so sánh kép: tách tính từ xuống cuối câu – “the more traffic becomes serious”. Tính từ phải đi liền sau “the more”.

💡 So sánh kép rất hợp để nêu hệ quả trong Task 2: The more people rely on cars, the worse air quality becomes.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài lại để ôn!""",
 comment="""✅ ĐÁP ÁN
1. faster
2. the most modern
3. longer (The longer you live…, the more…)
4. far more reliable""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 26/01 – Từ vựng: Tourism & travel ----------------
post("2027-01-26", "tu-vung-tourism-band-8", "vocab", "mint",
 "6 cụm từ chủ đề Tourism Band 8 cho Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="✈️",
       title="Chủ đề **Tourism**\n6 cụm từ Band 8\nngoài “travel a lot”",
       sub="Bàn về mặt lợi – mặt hại của du lịch với từ vựng có sắc thái, đúng collocation.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Lợi ích của **du lịch**", items=[
       dict(w="an economic lifeline", pos="(n)", vi="nguồn sống kinh tế, “phao cứu sinh”",
            col=["an economic lifeline for …"],
            ex="Tourism has become **an economic lifeline for** many remote mountain villages."),
       dict(w="showcase", pos="(v)", vi="giới thiệu, phô diễn (nét đặc sắc)",
            col=["showcase local cuisine", "showcase traditional culture"],
            ex="Food tours allow cities to **showcase** their local cuisine to the world."),
       dict(w="revitalise", pos="(v)", vi="hồi sinh, làm sống lại",
            col=["revitalise traditional crafts", "revitalise a run-down area"],
            ex="Tourist demand has helped **revitalise** traditional crafts such as silk weaving."),
  ]),
  dict(type="vocab", heading="Mặt trái của **du lịch**", items=[
       dict(w="overtourism", pos="(n)", vi="tình trạng quá tải khách du lịch",
            col=["suffer from overtourism"],
            ex="Some historic towns now **suffer from overtourism**, especially at weekends."),
       dict(w="commodify", pos="(v)", vi="biến (văn hoá) thành hàng hoá để bán",
            col=["commodify local culture"],
            ex="Critics argue that mass tourism tends to **commodify local culture**, turning rituals into paid shows."),
       dict(w="put a strain on", pos="(phrase)", vi="gây sức ép, gây quá tải cho",
            col=["put a strain on local infrastructure"],
            ex="Too many visitors can **put a strain on** water supplies on small islands."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="an economic lifeline • overtourism • revitalise • put a strain on",
       qs=["Millions of extra visitors every summer ______ the island's roads and hospitals.",
           "For many fishing villages, tourism has become ______.",
           "A new night market helped ______ the old quarter, which had been almost empty.",
           "Beaches covered in litter and packed with selfie-takers are a clear sign of ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""✈️ CHỦ ĐỀ TOURISM: 6 CỤM TỪ BAND 8 NGOÀI “TRAVEL A LOT”

Đề Task 2 và Speaking Part 3 về du lịch thường hỏi: du lịch mang lại lợi ích gì, gây hại gì cho địa phương? Nếu chỉ có “bring money” và “cause pollution” thì rất khó vượt band 6.5.

Lợi ích:
• an economic lifeline for … – nguồn sống kinh tế của …
• showcase local cuisine / traditional culture – giới thiệu ẩm thực / văn hoá địa phương
• revitalise traditional crafts / a run-down area – hồi sinh nghề truyền thống / khu phố xuống cấp

Mặt trái:
• suffer from overtourism – quá tải khách du lịch
• commodify local culture – biến văn hoá địa phương thành hàng hoá
• put a strain on local infrastructure – gây quá tải cho hạ tầng địa phương

💡 Sắc thái: “commodify” mang nghĩa phê phán – văn hoá bị “đóng gói” để bán cho khách. Rất hợp khi viết về mặt trái của du lịch đại trà (mass tourism).

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. put a strain on
2. an economic lifeline
3. revitalise
4. overtourism""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 27/01 – Nâng band câu: Cities & housing ----------------
post("2027-01-27", "nang-band-cau-nha-o-thanh-pho", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề nhà ở thành phố (4.5 → 6)",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🏠",
       title="Cùng một ý\nBand 4.5 → **Band 6**\nsửa từ đâu?",
       sub="Chủ đề Cities & housing – Writing Task 2. Ba bậc rõ ràng, sửa được ngay hôm nay.",
       tags=["Writing Task 2", "Cities"]),
  dict(type="ladder", heading="Ý 1: Nhà ở thành phố **quá đắt**",
       steps=[
        dict(band="4.5", text="House in big city is very expensive, young people can't buy.", why="thiếu số nhiều + nối hai câu bằng dấu phẩy"),
        dict(band="5.0", text="Houses in big cities are very expensive, so young people cannot buy them.", why="đúng ngữ pháp nhưng từ còn đơn giản"),
        dict(band="6.0", text="Housing in big cities is **so expensive that** many young people **cannot afford to** buy their own home.", why="so … that + cannot afford to: rõ, đúng, tự nhiên"),
       ]),
  dict(type="ladder", heading="Ý 2: Thành phố **đông và ồn**",
       steps=[
        dict(band="4.5", text="The city have many people and very noise.", why="sai chia động từ + sai từ loại (noise → noisy)"),
        dict(band="5.0", text="The city has a lot of people and it is very noisy.", why="đúng nhưng ý còn chung chung"),
        dict(band="6.0", text="Big cities are **overcrowded** and noisy, **which can make** daily life **stressful** for residents.", why="từ chính xác + mệnh đề which nêu hệ quả"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước tự sửa lên Band 6",
       items=[
        dict(t="Soát số nhiều, mạo từ, chia động từ", d="House in big city → Houses in big cities; The city have → has"),
        dict(t="Không nối hai câu bằng dấu phẩy", d="dùng so, because, which… hoặc tách thành hai câu"),
        dict(t="Thêm một cấu trúc quen thuộc", d="so … that, cannot afford to, which can make…"),
        dict(t="Thử: nâng câu “Many people move to city to find job.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🏠 BAND 4.5 → BAND 6: CÂU VỀ NHÀ Ở THÀNH PHỐ SỬA TỪ ĐÂU?

Muốn lên band 6, bạn chưa cần từ vựng “khủng”. Trước hết, câu phải ĐÚNG và RÕ.

3 bước tự sửa:

1️⃣ Soát số nhiều, mạo từ, chia động từ
“House in big city” → “Houses in big cities”; “The city have” → “The city has”

2️⃣ Không nối hai câu bằng dấu phẩy
“…very expensive, young people can't buy.” → dùng “so”, “because”, “which”… hoặc tách thành hai câu

3️⃣ Thêm một cấu trúc quen thuộc
• so expensive that … – đắt đến mức …
• cannot afford to buy … – không đủ tiền mua …
• …, which can make daily life stressful – …, điều này khiến …

⚠️ Lỗi hay gặp: “very noise” → “very noisy”. Sau “very” là TÍNH TỪ, không phải danh từ.

✍️ Thử thách: nâng câu “Many people move to city to find job.” lên Band 6 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 6:
“Many young people move to big cities to find better jobs, because there are more opportunities there than in the countryside.”
→ Sửa số nhiều + mạo từ (big cities, better jobs) + thêm lý do (because…).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 28/01 – Bài mẫu Speaking Part 2: trận đấu thể thao ----------------
post("2027-01-28", "speaking-part2-tran-dau-the-thao", "speaking", "grape",
 "Bài mẫu Speaking Part 2: Describe an exciting sports match you watched",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="⚽",
       title="Part 2:\nDescribe a **match**\nyou watched",
       sub="Bài mẫu Band 7 tự nhiên + 5 cụm từ kể chuyện thể thao để bạn “mượn” ngay.",
       tags=["Speaking Part 2", "Sports"]),
  dict(type="cue", heading="Đề bài & cách triển khai",
       topic="Describe an exciting sports match you watched.",
       bullets=["what the match was", "when and where you watched it", "who you watched it with",
                "and explain why it was so exciting."],
       tip="Ý cuối là phần “ăn điểm”: kể diễn biến theo thứ tự, có cao trào."),
  dict(type="text", heading="Bài mẫu (rút gọn)", fs=26, label="🎙️ SAMPLE ANSWER",
       paras=["I'd like to talk about the final of our city's high school football tournament last spring. My school had **made it to the final** for the first time, so half the students **turned up** to support the team.",
              "I watched it from the stands with my classmates. For most of the game, we were **trailing 1–0**, and I'd almost **given up hope**.",
              "Then, in the last minute, our captain scored, and we went on to **win on penalties**. The whole crowd **went wild** – it's still the most exciting match I've ever seen."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho đề sự kiện, thi đấu",
       items=[
        dict(t="make it to the final", d="lọt vào trận chung kết"),
        dict(t="turn up (to support sb)", d="có mặt, kéo đến (cổ vũ ai)"),
        dict(t="be trailing 1–0", d="đang bị dẫn trước 1–0"),
        dict(t="win on penalties", d="thắng trên chấm phạt đền"),
        dict(t="go wild", d="phấn khích tột độ, “vỡ oà”"),
       ]),
 ],
 caption="""⚽ BÀI MẪU SPEAKING PART 2: DESCRIBE AN EXCITING SPORTS MATCH

Đề về sự kiện thể thao rất hay gặp trong Part 2 – kể cả khi bạn không phải “fan cứng”. Một trận đấu ở trường cũng là câu chuyện rất tốt!

Cách triển khai 4 ý:
• Trận gì → giải gì, giữa ai với ai
• Khi nào, ở đâu → xem trực tiếp hay trên TV
• Xem cùng ai → bạn bè, gia đình
• Vì sao hấp dẫn → kể diễn biến: bị dẫn trước → gỡ hoà → chiến thắng (đây là phần giúp bạn nói đủ 2 phút)

5 cụm từ có thể “mượn” cho nhiều đề khác (cuộc thi, sự kiện, khoảnh khắc đáng nhớ):
make it to the final • turn up • be trailing 1–0 • win on penalties • go wild

⚠️ Lỗi hay gặp: “I watched the match at the stadium with my friends and it was very exciting.” rồi… hết ý. Hãy kể DIỄN BIẾN – giám khảo muốn nghe câu chuyện, không chỉ nghe cảm xúc.

👉 Trận đấu đáng nhớ nhất bạn từng xem là trận nào? Kể 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng ít nhất 2 cụm trong bài để trả lời đề “Describe a competition you took part in” (gợi ý: make it to the final, go wild).""",
 tags="#IELTSSpeaking #SpeakingPart2"),

# ---------------- T6 29/01 – Tặng PDF ----------------
pdf_post("2027-01-29", "BODY"),

# ---------------- T7 30/01 – Bài mẫu Task 1 Table ----------------
post("2027-01-30", "task1-table-phuong-tien-di-lam", "task1", "sky",
 "Bài mẫu Writing Task 1 Table: phương tiện đi làm của người dân một thành phố 2005 và 2025",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🚇",
       title="Table:\n**Đi làm bằng gì?**\n2005 vs 2025",
       sub="Bảng số liệu minh hoạ + bài mẫu + cụm từ so sánh tỉ lệ dùng lại được.",
       tags=["Writing Task 1", "Table"]),
  dict(type="table", pill="ĐỀ BÀI – TABLE", heading="How commuters in a city travelled to work (%)",
       cols=["Means of transport", "2005", "2025"],
       rows=[["Motorbike", "64%", "48%"],
             ["Car", "6%", "15%"],
             ["Bus", "8%", "12%"],
             ["Metro", "0%", "10%"],
             ["Walking & cycling", "22%", "15%"]],
       tip="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, motorbikes **remained the most popular way of getting to work** throughout the period, although their share fell considerably. **Meanwhile**, cars, buses and the metro all became more widely used.",
              "In 2005, **almost two-thirds of** commuters (64%) travelled by motorbike, while 22% walked or cycled. Twenty years later, **the figure for** motorbikes **had fallen to just under half** (48%), and walking and cycling had also declined, to 15%."]),
  dict(type="list", pill="📌 CỤM TỪ DÙNG LẠI", heading="So sánh tỉ lệ cho mọi table",
       items=[
        dict(t="remain the most popular … throughout the period", d="vẫn phổ biến nhất trong suốt giai đoạn"),
        dict(t="almost two-thirds of …", d="gần 2/3 … (64%)"),
        dict(t="the figure for …", d="số liệu của … – tránh lặp lại tên hạng mục"),
        dict(t="fall to just under half", d="giảm xuống còn chưa đến một nửa (48%)"),
        dict(t="account for a tenth of …", d="chiếm 1/10 … (10%)"),
       ]),
 ],
 caption="""🚇 BÀI MẪU WRITING TASK 1 – TABLE: NGƯỜI DÂN ĐI LÀM BẰNG GÌ?

Đề: Bảng thể hiện tỉ lệ người dân một thành phố đi làm bằng 5 loại phương tiện năm 2005 và 2025. (Số liệu minh hoạ)

Với table, nhiều bạn chép lại từng con số → bài dài mà không có ý. Cách làm đúng:
• Overview: tìm điểm nổi bật nhất – xe máy vẫn dẫn đầu nhưng giảm mạnh; ô tô, xe buýt, metro đều tăng
• Body 1: nhóm hạng mục GIẢM (xe máy, đi bộ & xe đạp)
• Body 2: nhóm hạng mục TĂNG (ô tô, xe buýt, metro)

Cụm từ dùng lại được:
• remain the most popular … throughout the period
• almost two-thirds of …
• the figure for …
• fall to just under half
• account for a tenth of …

⚠️ Lỗi hay gặp: “Motorbike decreased from 64% to 48%.” – thứ giảm là TỈ LỆ người đi xe máy. Viết: “The proportion of commuters travelling by motorbike fell from 64% to 48%.”

👉 Thử viết Body 2 (Car, Bus, Metro) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“By contrast, the proportion of commuters travelling by car more than doubled, from 6% to 15%, while bus use rose from 8% to 12%. The metro, which was not used at all in 2005, accounted for a tenth of all journeys to work by 2025.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 31/01 – Thử thách sắc thái từ ----------------
post("2027-01-31", "thu-thach-sac-thai-tu-du-lich-do-thi", "quiz", "ink",
 "Thử thách 8 câu: chọn từ đúng sắc thái chủ đề Travel & Cities",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu “gần nghĩa”\n**chọn đúng sắc thái**\nBand 8 làm được?",
       sub="Cả 3 từ đều “có vẻ đúng” – chỉ một từ hợp ngữ cảnh. Chủ đề Travel & Cities.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **hợp ngữ cảnh** nhất",
       qs=[dict(q="Rapid urban ______ has swallowed up farmland around the capital.", opts=["spread", "sprawl", "stretch"]),
           dict(q="The hotel is ______ for its stunning sea views.", opts=["notorious", "infamous", "renowned"]),
           dict(q="The old town's lantern-lit streets have a ______ charm.", opts=["timeless", "timely", "temporary"]),
           dict(q="A sudden ______ of tourists can overwhelm a small town.", opts=["inflow", "entrance", "influx"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="Rents have risen so sharply that long-time residents are being ______ out.", opts=["charged", "priced", "costed"]),
           dict(q="Ha Long Bay is a UNESCO World ______ Site.", opts=["Legacy", "Heritage", "Inheritance"]),
           dict(q="Building more roads may only ______ the problem, as it encourages more driving.", opts=["exaggerate", "expand", "exacerbate"]),
           dict(q="Visitors are asked to ______ local customs, such as covering their shoulders in temples.", opts=["respect", "regard", "esteem"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 cặp dễ nhầm",
       cols=["Từ", "Sắc thái"],
       rows=[["renowned / notorious", "nổi tiếng (tốt) / khét tiếng (xấu)"],
             ["timeless / timely", "vượt thời gian / đúng lúc"],
             ["influx / inflow", "dòng người đổ về / dòng tiền chảy vào"],
             ["exacerbate / exaggerate", "làm trầm trọng thêm / phóng đại"],
             ["urban sprawl", "đô thị lan rộng thiếu kiểm soát"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU CHỌN TỪ ĐÚNG SẮC THÁI

Ở band 7.5–8, giám khảo chấm rất kỹ độ CHÍNH XÁC của từ. “Notorious” và “renowned” đều là “nổi tiếng”, nhưng dùng nhầm thì khen hoá chê!

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 cặp dễ nhầm cần nhớ:
• renowned (nổi tiếng – tốt) ≠ notorious (khét tiếng – xấu)
• timeless (vượt thời gian) ≠ timely (đúng lúc)
• an influx of tourists (dòng người đổ về) ≠ an inflow of capital (dòng tiền)
• exacerbate (làm trầm trọng thêm) ≠ exaggerate (phóng đại)
• urban sprawl – đô thị lan rộng thiếu kiểm soát

💡 Mẹo: khi học một từ “xịn”, hãy tra luôn từ trông giống nó (exacerbate – exaggerate). Rất nhiều lỗi band 7 đến từ những cặp “nhìn na ná” như vậy.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. B – urban sprawl
2. C – renowned for
3. A – timeless charm
4. C – an influx of tourists
5. B – be priced out
6. B – World Heritage Site
7. C – exacerbate the problem
8. A – respect local customs""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 01/02 – Ngữ pháp: danh từ đếm được / không đếm được ----------------
post("2027-02-01", "danh-tu-dem-duoc-khong-dem-duoc", "grammar", "navy",
 "Danh từ đếm được và không đếm được: 4 lỗi hay gặp khi nói về du lịch, đi lại",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🧳",
       title="a luggage?\n**many traffics?**\nĐếm được hay không?",
       sub="4 quy tắc danh từ đếm được / không đếm được – ví dụ chủ đề du lịch, đi lại.",
       tags=["Speaking Part 1", "Writing"]),
  dict(type="compare", pill="① KHÔNG THÊM -S  •  ② KHÔNG DÙNG A/AN",
       heading="Danh từ **không đếm được**",
       rows=[
        dict(label="① luggage, furniture, scenery… không có dạng số nhiều",
             bad="We took too many luggages on our trip to Da Lat.",
             good="We took **too much luggage** on our trip to Da Lat.",
             note="Không đếm được → much / a lot of, không thêm -s."),
        dict(label="② traffic, weather, accommodation… không đi với a / an",
             bad="There was a heavy traffic on the way to the airport.",
             good="There was **heavy traffic** on the way to the airport.",
             note="Không nói “a good weather”, “an accommodation” → good weather, accommodation."),
       ]),
  dict(type="compare", pill="③ ĐƠN VỊ ĐẾM  •  ④ ĐỔI NGHĨA",
       heading="Muốn **đếm** thì làm sao?",
       rows=[
        dict(label="③ Dùng đơn vị: a piece of …",
             bad="I only had one luggage, so I didn't have to pay extra.",
             good="I only had **one piece of luggage**, so I didn't have to pay extra.",
             note="a piece of luggage / furniture; hoặc đổi sang từ đếm được: one suitcase, two bags."),
        dict(label="④ room (chỗ trống) ≠ a room (căn phòng)",
             bad="There weren't enough rooms in the car for all our bags.",
             good="There wasn't enough **room** in the car for all our bags.",
             note="room = chỗ, không gian (không đếm được); a room / two rooms = căn phòng."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chọn đáp án đúng",
       instr="Danh từ đếm được hay không đếm được?",
       qs=[dict(q="The ______ from the top of the mountain was breathtaking.", opts=["scenery", "sceneries"]),
           dict(q="We stayed in ______ near the beach.", opts=["a cheap accommodation", "cheap accommodation"]),
           dict(q="I bought ______ for my family in Hoi An.", opts=["some souvenir", "some souvenirs"]),
           dict(q="There isn't much ______ for a sofa in our tiny flat.", opts=["room", "rooms"])],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧳 “A LUGGAGE”, “MANY TRAFFICS” – SAI TỪ ĐÂU?

Kể về chuyến đi trong Speaking hay viết về giao thông trong Writing, nhiều bạn mắc lỗi danh từ đếm được / không đếm được mà không hề biết. Nguyên nhân: trong tiếng Việt ta vẫn nói “một hành lý”, “nhiều xe cộ”.

4 quy tắc cần nhớ:
① luggage, furniture, scenery… không thêm -s → too much luggage
② traffic, weather, accommodation… không đi với a / an → heavy traffic, good weather
③ Muốn đếm → dùng đơn vị: one piece of luggage (hoặc one suitcase)
④ Một số từ đổi nghĩa: room (chỗ trống) ≠ a room (căn phòng)

⚠️ Lỗi hay gặp: “We had a good weather in Da Lat.” → “We had good weather in Da Lat.” hoặc “The weather was great.”

💡 Mẹo: không chắc một danh từ có đếm được không? Tra từ điển Oxford/Cambridge – từ không đếm được được ghi chú [U] (uncountable).

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. scenery (không đếm được)
2. cheap accommodation (không dùng a/an)
3. some souvenirs (souvenir đếm được → số nhiều)
4. room (= chỗ, không gian)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 02/02 – Từ vựng: Festivals & Tết ----------------
post("2027-02-02", "tu-vung-festivals-tet-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Festivals & Tết Band 7 cho Speaking Part 3 và Task 2",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🧧",
       title="Chủ đề **Festivals**\n6 cụm từ Band 7\ncho Part 3 & Task 2",
       sub="Không chỉ kể Tết làm gì – mà bàn được ý nghĩa và sự thay đổi của lễ hội.",
       tags=["Speaking Part 3", "Writing Task 2"]),
  dict(type="vocab", heading="Không khí **lễ hội**", items=[
       dict(w="the run-up to", pos="(n)", vi="khoảng thời gian cận kề (một dịp)",
            col=["in the run-up to Tết"],
            ex="**In the run-up to** Tết, markets are crowded with people buying flowers and food."),
       dict(w="festive atmosphere", pos="(n)", vi="không khí lễ hội, rộn ràng",
            col=["soak up the festive atmosphere"],
            ex="Walking through the flower market is the best way to **soak up the festive atmosphere**."),
       dict(w="mark the occasion", pos="(phrase)", vi="đánh dấu, kỷ niệm dịp đó",
            col=["mark the occasion with / by …"],
            ex="Many families **mark the occasion** by visiting a pagoda on the first day of the year."),
  ]),
  dict(type="vocab", heading="Ý nghĩa & **sự thay đổi**", items=[
       dict(w="time-honoured", pos="(adj)", vi="lâu đời, được gìn giữ qua nhiều thế hệ",
            col=["a time-honoured tradition / custom"],
            ex="Visiting relatives on the first days of the year is **a time-honoured tradition**."),
       dict(w="a sense of belonging", pos="(n)", vi="cảm giác gắn bó, thuộc về (một cộng đồng)",
            col=["give people a sense of belonging"],
            ex="Village festivals **give people a sense of belonging** to their community."),
       dict(w="commercialised", pos="(adj)", vi="bị thương mại hoá",
            col=["become increasingly commercialised"],
            ex="Some people feel festivals have **become increasingly commercialised**, focusing more on shopping than on family."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="run-up • time-honoured • commercialised • mark the occasion",
       qs=["Prices of flowers and fruit usually rise sharply in the ______ to Tết.",
           "Valentine's Day has become so ______ that some couples refuse to celebrate it.",
           "Making banh chung together is a ______ custom in many Vietnamese families.",
           "When my sister graduated, we had a big family dinner to ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧧 CHỦ ĐỀ FESTIVALS: 6 CỤM TỪ BAND 7 NÓI VỀ TẾT “CÓ CHIỀU SÂU”

Tết đang đến rất gần! Speaking Part 1 hỏi bạn đón Tết thế nào, nhưng Part 3 và Task 2 sẽ hỏi sâu hơn: Lễ hội truyền thống có còn quan trọng? Lễ hội thay đổi ra sao?

Không khí lễ hội:
• in the run-up to Tết – những ngày cận Tết
• soak up the festive atmosphere – tận hưởng không khí lễ hội
• mark the occasion – đánh dấu, kỷ niệm dịp đó

Ý nghĩa & sự thay đổi:
• a time-honoured tradition – truyền thống lâu đời
• give people a sense of belonging – mang lại cảm giác gắn bó với cộng đồng
• become increasingly commercialised – ngày càng bị thương mại hoá

💡 Mẹo Part 3: kết hợp hai mặt trong một câu trả lời – “Tết is still full of time-honoured customs, but in big cities it has become increasingly commercialised.”

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. run-up
2. commercialised
3. time-honoured
4. mark the occasion""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 03/02 – Lỗi sai: từ vựng du lịch ----------------
post("2027-02-03", "loi-dung-tu-trip-travel-journey", "mistake", "lemon",
 "4 lỗi dùng từ khi kể về du lịch: go on holiday, journey, go abroad, arrive in",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="🧭",
       title="go to holiday?\n**go to abroad?**\nlỗi du lịch kinh điển",
       sub="4 lỗi dùng từ khiến câu chuyện du lịch trong Speaking nghe “rất Việt”.",
       tags=["Speaking Part 1 & 2", "Travel"]),
  dict(type="compare", heading="**holiday** & **journey**: dùng sao cho đúng?",
       rows=[
        dict(label="① go on holiday – không nói “go to holiday”",
             bad="Last summer, my family went to holiday in Nha Trang.",
             good="Last summer, my family **went on holiday** to Nha Trang.",
             note="go on holiday = đi nghỉ; be on holiday = đang đi nghỉ. holiday (Anh – Anh) = vacation (Anh – Mỹ)."),
        dict(label="② journey = quãng đường di chuyển từ A đến B",
             bad="My travel to school takes 45 minutes every day.",
             good="My **journey** to school takes 45 minutes every day.",
             note="journey dùng cho quãng đường đi học, đi làm, đi xe khách đường dài…"),
       ]),
  dict(type="compare", heading="**abroad** & **arrive**: thừa hoặc sai giới từ",
       rows=[
        dict(label="③ abroad, home, overseas là trạng từ – không cần “to”",
             bad="I hope I can go to abroad to study after high school.",
             good="I hope I can **go abroad** to study after high school.",
             note="go abroad, go home, travel overseas – không thêm “to”."),
        dict(label="④ arrive in (thành phố, quốc gia) / arrive at (địa điểm cụ thể)",
             bad="We arrived to Da Nang late at night and went straight to the hotel.",
             good="We **arrived in** Da Nang late at night and went straight to the hotel.",
             note="arrive in Da Nang / in Vietnam; arrive at the airport / at the hotel. Không có “arrive to”."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Đừng nói ❌ – hãy nói ✅",
       cols=["❌ Đừng nói", "✅ Hãy nói"],
       rows=[["go to holiday", "go on holiday"],
             ["my travel to school", "my journey to school"],
             ["go to abroad", "go abroad"],
             ["arrive to Hue", "arrive in Hue"],
             ["arrive to the station", "arrive at the station"]],
       tip="“reach” không cần giới từ: We reached Hue at 6 p.m."),
 ],
 caption="""🧭 “GO TO HOLIDAY”, “GO TO ABROAD” – 4 LỖI KỂ CHUYỆN DU LỊCH KINH ĐIỂN

Speaking Part 1–2 rất hay hỏi về du lịch, kỳ nghỉ, chuyến đi xa. Đây là 4 lỗi người Việt hay mắc nhất vì dịch từng chữ:

① “go to holiday” ❌ → “go on holiday” ✅
Last summer, my family went on holiday to Nha Trang.
② Quãng đường từ A đến B → journey
My journey to school takes 45 minutes.
③ abroad là trạng từ → go abroad (không “to”)
④ arrive in + thành phố/quốc gia, arrive at + địa điểm cụ thể (không có “arrive to”)

⚠️ Phân biệt nhanh:
• trip – cả chuyến đi (đi rồi về): a school trip, a business trip
• journey – quãng đường di chuyển từ A đến B: a long journey by coach, my journey to school

💡 Mẹo: “reach” không cần giới từ – We reached Hue at 6 p.m.

👉 Lưu bài lại trước khi luyện Speaking chủ đề Travel nhé!""",
 comment="""💡 Thử sức nhanh: câu nào ĐÚNG?
a) How was your journey from Hanoi?
b) We arrived to the airport at 5 a.m.
c) She has never gone to abroad.
→ Chỉ câu a đúng. Sửa: b) arrived AT the airport. c) has never gone abroad / been abroad.""",
 tags="#LoiSaiIELTS #IELTSSpeaking"),

# ---------------- T5 04/02 – Cụm từ: miêu tả nơi chốn ----------------
post("2027-02-04", "cum-tu-mieu-ta-noi-chon", "phrase", "grape",
 "6 cụm từ tự nhiên để miêu tả một nơi chốn trong Speaking",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="📍",
       title="Miêu tả **nơi chốn**\nkhông chỉ “beautiful”\nvà “crowded”",
       sub="6 cụm từ tự nhiên để tả quê nhà, khu phố, điểm du lịch trong Speaking Part 1–2.",
       tags=["Speaking Part 1 & 2", "Places"]),
  dict(type="vocab", heading="Nơi **yên bình**, xa trung tâm", items=[
       dict(w="off the beaten track", pos="(idiom)", vi="hẻo lánh, ít người biết đến",
            col=["a village off the beaten track"],
            ex="We found a lovely café **off the beaten track**, away from the tourist crowds."),
       dict(w="in the middle of nowhere", pos="(idiom)", vi="ở nơi hẻo lánh, xa mọi thứ",
            col=["live in the middle of nowhere"],
            ex="My grandparents' house is **in the middle of nowhere** – the nearest shop is 5 km away."),
       dict(w="a stone's throw from", pos="(idiom)", vi="rất gần, cách … chỉ một đoạn ngắn",
            col=["a stone's throw from the beach"],
            ex="Our homestay was just **a stone's throw from** the beach."),
  ]),
  dict(type="vocab", heading="Nơi **sôi động**, nhộn nhịp", items=[
       dict(w="be buzzing with", pos="(phrase)", vi="rộn ràng, nhộn nhịp (với)",
            col=["buzzing with life", "buzzing with tourists"],
            ex="At night, the old quarter **is buzzing with** street vendors and live music."),
       dict(w="a concrete jungle", pos="(idiom)", vi="“rừng bê tông” – toàn nhà cao tầng, ít cây xanh",
            col=["turn into a concrete jungle"],
            ex="Some people feel the city has **turned into a concrete jungle** with hardly any parks."),
       dict(w="packed to the rafters", pos="(idiom)", vi="đông nghẹt người",
            col=["be packed to the rafters"],
            ex="The night market **was packed to the rafters** on Saturday evening."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="off the beaten track • a stone's throw from • buzzing with • a concrete jungle",
       qs=["I love staying in small villages ______ where few tourists go.",
           "My school is just ______ my house, so I usually walk there.",
           "Without more green spaces, the city will become ______.",
           "The square is always ______ energy on New Year's Eve."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""📍 MIÊU TẢ NƠI CHỐN: ĐỪNG CHỈ “BEAUTIFUL” VÀ “CROWDED”

“Describe your hometown”, “Describe a place you like to visit”, “Describe a quiet place”… – đề Speaking về nơi chốn xuất hiện liên tục. 6 cụm tự nhiên này giúp bạn tả sinh động hơn hẳn:

Nơi yên bình, xa trung tâm:
• off the beaten track – hẻo lánh, ít người biết đến
• in the middle of nowhere – ở nơi hẻo lánh, xa mọi thứ
• a stone's throw from … – rất gần …

Nơi sôi động, nhộn nhịp:
• be buzzing with life / tourists – rộn ràng, nhộn nhịp
• a concrete jungle – “rừng bê tông”
• packed to the rafters – đông nghẹt người

⚠️ Đây là cụm khẩu ngữ – dùng cho Speaking, không dùng trong Writing Task 2. Mỗi câu trả lời chỉ cần 1 cụm đúng ngữ cảnh là đủ tự nhiên.

👉 Nhà bạn có “a stone's throw from” nơi nào thú vị không? Trả lời bằng 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. off the beaten track
2. a stone's throw from
3. a concrete jungle
4. buzzing with""",
 tags="#IELTSSpeaking #Idioms"),

# ---------------- T6 05/02 – Tặng PDF ----------------
pdf_post("2027-02-05", "INFO"),

# ---------------- T7 06/02 – Bài mẫu Writing Task 2: làm thêm đường hay đầu tư giao thông công cộng ----------------
post("2027-02-06", "bai-mau-task2-lam-duong-hay-xe-buyt", "writing", "cream",
 "Bài mẫu Writing Task 2 Discuss both views: làm thêm đường hay đầu tư giao thông công cộng",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🚌",
       title="Làm thêm đường\nhay **đầu tư xe buýt?**\nbài mẫu Task 2",
       sub="Dạng Discuss both views – đề tự soạn, dàn ý và đoạn thân bài mẫu dễ hiểu, dễ áp dụng.",
       tags=["Writing Task 2", "Transport"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Traffic jams are becoming more serious in many cities. Some people think the best solution is to build more roads, while others believe the government should invest in public transport. Discuss both views and give your opinion.__",
              "**Body 1 – Làm thêm đường:** giảm ùn tắc trước mắt; thuận tiện cho xe máy, xe tải.",
              "**Body 2 – Giao thông công cộng (quan điểm của tôi):** chở được nhiều người hơn; giảm khói bụi."]),
  dict(type="text", heading="Thân bài 2 – **Quan điểm của tôi**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**However, I believe that** investing in public transport is **a better long-term solution**. **Firstly**, one bus can carry around fifty passengers, **while** the same number of people would need dozens of motorbikes or cars.",
              "**Secondly**, if buses and trains are cheap and reliable, more people will **leave their vehicles at home**. **As a result**, there will be fewer traffic jams and **less air pollution** in city centres."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Discuss both views",
       items=[
        dict(t="However, I believe that …", d="chuyển sang quan điểm của mình ở Body 2"),
        dict(t="a better long-term solution", d="giải pháp lâu dài tốt hơn"),
        dict(t="…, while …", d="so sánh hai vế trong một câu"),
        dict(t="leave their vehicles at home", d="không đi xe riêng"),
        dict(t="As a result, …", d="kết quả là … – nối nguyên nhân với hệ quả"),
       ]),
 ],
 caption="""🚌 BÀI MẪU WRITING TASK 2: LÀM THÊM ĐƯỜNG HAY ĐẦU TƯ GIAO THÔNG CÔNG CỘNG?

Chúc mừng năm mới! 🧧 Mùng 1 Tết, cùng “khai bút” bằng một đề Task 2 thật quen thuộc nhé.

Đề (tự soạn): Traffic jams are becoming more serious in many cities. Some people think the best solution is to build more roads, while others believe the government should invest in public transport. Discuss both views and give your opinion.

Cách xử lý dạng Discuss both views:
• Mở bài: giới thiệu 2 quan điểm + nêu ý kiến của bạn
• Body 1: quan điểm 1 (làm thêm đường) – trình bày công bằng
• Body 2: quan điểm 2 – cũng là quan điểm của bạn
• Kết bài: nhắc lại ý kiến

Điểm hay của đoạn mẫu:
• Câu chủ đề nêu rõ quan điểm: “However, I believe that…”
• Mỗi ý có ví dụ / giải thích cụ thể (one bus can carry around fifty passengers)
• Từ nối rõ ràng: Firstly, Secondly, As a result

⚠️ Lỗi hay gặp: chỉ bàn hai quan điểm mà QUÊN nêu ý kiến riêng → không trả lời đủ đề, Task Response bị giới hạn.

👉 Thử viết câu chủ đề cho Body 1 (làm thêm đường) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“On the one hand, some people argue that building more roads is the quickest way to reduce traffic jams, because wider roads can carry more vehicles at the same time.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 07/02 – Thử thách sửa lỗi kể về Tết ----------------
post("2027-02-07", "thu-thach-sua-loi-ke-ve-tet", "quiz", "ink",
 "Thử thách 8 câu: sửa lỗi khi kể về Tết bằng tiếng Anh",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu kể về Tết\n**mỗi câu 1 lỗi**\nbạn sửa được mấy?",
       sub="Vẫn còn Tết – thử sức với 8 lỗi người Việt hay mắc khi kể về Tết bằng tiếng Anh.",
       tags=["Speaking Part 1 & 2", "Tết"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Mỗi câu có **1 lỗi** ngữ pháp",
       qs=["Tết is the time when families get together and enjoy.",
           "We usually decorate our house by kumquat trees and red lanterns.",
           "I have visited my uncle's family on the second day of Tết.",
           "Most of shops in my town are closed for the first three days."]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["Children always look forward to receive new clothes at Tết.",
           "Last year was the first time I make banh chung by myself.",
           "Every family in my village cook a big meal on New Year's Eve.",
           "The streets are much more quieter than usual during Tết."],
       cta="Comment số câu bạn sửa đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="5 lỗi cần nhớ",
       cols=["❌ Lỗi", "✅ Sửa"],
       rows=[["enjoy (đứng một mình)", "enjoy themselves / enjoy the holiday"],
             ["decorate … by …", "decorate … with …"],
             ["Most of + N", "Most + N / Most of the + N"],
             ["look forward to + V", "look forward to + V-ing"],
             ["much more quieter", "much quieter"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU KỂ VỀ TẾT – MỖI CÂU 1 LỖI

Vẫn đang Tết – cùng ôn lại cách kể về Tết bằng tiếng Anh cho đúng nhé! Đây là những lỗi rất hay gặp khi học sinh trả lời Speaking Part 1–2 về lễ hội.

Luật chơi: mỗi câu có đúng 1 lỗi. Sửa xong, comment số câu bạn làm đúng nhé!

5 lỗi cần nhớ:
• enjoy phải có tân ngữ → enjoy themselves / enjoy the holiday
• decorate … WITH … (không “by”)
• Most + N hoặc Most of THE + N (không “Most of shops”)
• look forward to + V-ing (“to” là giới từ)
• much quieter (không “much more quieter”)

💡 Mẹo: khi kể chuyện Tết năm ngoái, dùng QUÁ KHỨ ĐƠN cho cả đoạn. Có mốc thời gian (last year, on the second day) thì không dùng “have visited”.

👉 Lưu bài lại để ôn trước khi luyện Speaking!""",
 comment="""✅ ĐÁP ÁN
1. …get together and enjoy themselves. (hoặc enjoy the holiday)
2. …decorate our house with kumquat trees…
3. I visited my uncle's family on the second day of Tết.
4. Most shops (hoặc Most of the shops) in my town…
5. …look forward to receiving new clothes…
6. …the first time I made (hoặc had made) banh chung…
7. Every family in my village cooks…
8. The streets are much quieter than usual…""",
 tags="#IELTSSpeaking #NguPhapIELTS"),

# ---------------- T2 08/02 – Ngữ pháp: hoà hợp chủ ngữ – động từ ----------------
post("2027-02-08", "hoa-hop-chu-ngu-dong-tu-band-6", "grammar", "navy",
 "Hoà hợp chủ ngữ – động từ: 4 trường hợp dễ chia sai ở band 6",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔗",
       title="One of the cities\n**is** hay **are**?\n4 bẫy band 6",
       sub="4 trường hợp hoà hợp chủ ngữ – động từ mà người band 6 vẫn chia sai.",
       tags=["Writing Task 1 & 2", "Speaking"]),
  dict(type="compare", pill="① ONE OF  •  ② AS WELL AS",
       heading="Tìm **chủ ngữ thật**",
       rows=[
        dict(label="① One of the + N số nhiều → động từ số ít",
             bad="One of the biggest problems in my city are the noise from building sites.",
             good="One of the biggest problems in my city **is** the noise from building sites.",
             note="Chủ ngữ là “One” → is / has. Danh từ sau “of the” vẫn ở số nhiều."),
        dict(label="② A as well as / along with B → chia theo A",
             bad="The mayor, as well as his advisers, are planning a new metro line.",
             good="The mayor, as well as his advisers, **is** planning a new metro line.",
             note="“as well as …” chỉ là thông tin thêm; khác với “A and B” → số nhiều."),
       ]),
  dict(type="compare", pill="③ NEITHER…NOR  •  ④ THE + ADJ",
       heading="Hai trường hợp **ít người để ý**",
       rows=[
        dict(label="③ Either … or / Neither … nor → chia theo chủ ngữ GẦN động từ",
             bad="Neither the buses nor the metro run after midnight.",
             good="Neither the buses nor the metro **runs** after midnight.",
             note="Danh từ đứng gần động từ nhất là “the metro” (số ít) → runs."),
        dict(label="④ The + tính từ (the elderly, the poor, the young) → số nhiều",
             bad="In many countries, the elderly is offered free public transport.",
             good="In many countries, the elderly **are** offered free public transport.",
             note="the elderly = elderly people → are / have."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chọn động từ đúng",
       instr="Tìm chủ ngữ thật trước khi chọn.",
       qs=[dict(q="One of my friends ______ in a flat near the river.", opts=["live", "lives"]),
           dict(q="The coach driver, along with ten passengers, ______ injured in the accident.", opts=["was", "were"]),
           dict(q="Either my parents or my brother ______ going to pick me up from the station.", opts=["is", "are"]),
           dict(q="The unemployed ______ more support to find new jobs.", opts=["needs", "need"])],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔗 “ONE OF THE CITIES IS” HAY “ARE”? 4 BẪY CHIA ĐỘNG TỪ BAND 6

Đã nắm chắc “the number of + is” hay “everyone + V-s” rồi? Vẫn còn 4 trường hợp hoà hợp chủ ngữ – động từ khiến cả người band 6 chia sai:

① One of the + N số nhiều → động từ SỐ ÍT
→ One of the biggest problems in my city IS…
② A as well as / along with B → chia theo A
→ The mayor, as well as his advisers, IS planning…
③ Neither … nor / Either … or → chia theo chủ ngữ GẦN động từ
→ Neither the buses nor the metro RUNS after midnight.
④ The + tính từ (the elderly, the poor) → SỐ NHIỀU
→ The elderly ARE offered free public transport.

⚠️ Bẫy ngược: “A and B” → số nhiều (The mayor and his advisers ARE…), nhưng “A as well as B” → theo A.

💡 Mẹo tự kiểm tra: che phần nằm giữa hai dấu phẩy hoặc sau “of the”, đọc lại chủ ngữ + động từ.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. lives (chủ ngữ là “One”)
2. was (chia theo “The coach driver”)
3. is (chia theo “my brother” – gần động từ)
4. need (the unemployed = unemployed people)""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 09/02 – Từ vựng: Cities & housing ----------------
post("2027-02-09", "tu-vung-cities-housing-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Cities & housing Band 7: nhà ở, hạ tầng, chất lượng sống",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🏘️",
       title="Chủ đề **Cities**\n6 cụm từ Band 7\nnói về nhà ở đô thị",
       sub="Nhà ở, hạ tầng, chất lượng sống – collocation và câu ví dụ dùng ngay cho Task 2.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="**Nhà ở** đô thị", items=[
       dict(w="affordable housing", pos="(n)", vi="nhà ở giá phải chăng",
            col=["a shortage of affordable housing"],
            ex="Many big cities face **a shortage of affordable housing** for young workers."),
       dict(w="get on the property ladder", pos="(idiom)", vi="mua được căn nhà đầu tiên",
            col=["struggle to get on the property ladder"],
            ex="Rising prices make it harder for graduates to **get on the property ladder**."),
       dict(w="cramped", pos="(adj)", vi="chật chội, tù túng",
            col=["cramped living conditions", "a cramped flat"],
            ex="Many migrant workers put up with **cramped living conditions** to save money."),
  ]),
  dict(type="vocab", heading="Hạ tầng & **chất lượng sống**", items=[
       dict(w="infrastructure", pos="(n)", vi="cơ sở hạ tầng",
            col=["invest in infrastructure"],
            ex="The city needs to **invest in infrastructure** such as drainage and public transport."),
       dict(w="green spaces", pos="(n)", vi="không gian xanh (công viên, vườn hoa…)",
            col=["a lack of green spaces"],
            ex="**A lack of green spaces** means children have few safe places to play."),
       dict(w="liveable", pos="(adj)", vi="đáng sống",
            col=["a liveable city", "make a city more liveable"],
            ex="Clean air and safe streets are what make a city truly **liveable**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="affordable housing • get on the property ladder • infrastructure • liveable",
       qs=["With house prices rising every year, many young couples cannot ______.",
           "Building more parks and bike lanes would make our city more ______.",
           "Floods after heavy rain show that the city's ______ is out of date.",
           "The government should build more ______ for low-income families."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏘️ CHỦ ĐỀ CITIES & HOUSING: 6 CỤM TỪ BAND 7

Nhà ở đắt đỏ, hạ tầng quá tải, thiếu công viên… là những vấn đề đô thị rất hay xuất hiện trong Task 2 và Speaking Part 3. Đây là 6 cụm giúp bạn nói “trúng” vấn đề:

Nhà ở đô thị:
• a shortage of affordable housing – thiếu nhà ở giá phải chăng
• get on the property ladder – mua được căn nhà đầu tiên
• cramped living conditions – điều kiện sống chật chội

Hạ tầng & chất lượng sống:
• invest in infrastructure – đầu tư vào cơ sở hạ tầng
• a lack of green spaces – thiếu không gian xanh
• a liveable city – một thành phố đáng sống

⚠️ Lỗi hay gặp: “infrastructures” ❌ – trong văn viết IELTS, hãy dùng “infrastructure” như danh từ không đếm được: The city's infrastructure IS outdated.

💡 “affordable” (giá phải chăng) hay hơn “cheap” (rẻ – đôi khi mang nghĩa kém chất lượng).

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. get on the property ladder
2. liveable
3. infrastructure
4. affordable housing""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 10/02 – Cách làm Reading Multiple Choice ----------------
post("2027-02-10", "reading-multiple-choice-phuong-an-nhieu", "skill", "sky",
 "Reading Multiple Choice: 4 bước loại phương án nhiễu + bài luyện chủ đề du lịch",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🗂️",
       title="Reading:\n**Multiple Choice**\nloại bẫy thế nào?",
       sub="4 bước loại phương án nhiễu + bài luyện ngắn chủ đề Tourism.",
       tags=["Reading", "Tourism"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc câu hỏi trước, CHƯA vội đọc phương án", d="gạch từ khoá trong câu hỏi: tên người, số liệu, mốc thời gian"),
        dict(t="Định vị đoạn văn, đọc kỹ 2–3 câu liên quan", d="đừng chọn theo trí nhớ khi lướt bài"),
        dict(t="Cảnh giác phương án “trùng chữ”", d="lặp đúng từ trong bài nhưng sai ý – bẫy rất hay gặp"),
        dict(t="Loại phương án “đúng một nửa”", d="đúng sự thật trong bài nhưng không trả lời đúng câu hỏi"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn văn ngắn", fs=26, label="📖 READING (tự viết)",
       paras=["**Dr Lan Pham** argues that the real cost of mass tourism is borne by residents, who see rents climb as homes are turned into holiday lets.",
              "**Professor Mark Ellis** accepts that crowds cause problems but insists that banning visitors would hurt small businesses far more. Instead, he favours a daily cap on numbers at the busiest sites.",
              "**Sara Kim**, a travel writer, believes the solution lies with tourists themselves: those who stay longer and avoid peak season, she says, leave a lighter footprint."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Chọn đáp án đúng **A, B hoặc C**",
       qs=[dict(q="According to Dr Pham, who pays the real cost of mass tourism?", opts=["local residents", "peak-season tourists", "small businesses"]),
           dict(q="What does Professor Ellis recommend?", opts=["banning visitors", "a daily limit on visitors", "higher hotel taxes"]),
           dict(q="Sara Kim says tourists can reduce their impact by…", opts=["staying fewer nights", "avoiding famous sites", "travelling off-peak"]),
           dict(q="What is true about Professor Ellis?", opts=["He denies crowds cause problems.", "He thinks a ban would hurt small firms.", "He agrees with Dr Pham."])],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🗂️ READING MULTIPLE CHOICE: LOẠI PHƯƠNG ÁN NHIỄU THẾ NÀO?

Multiple Choice trông dễ vì “đáp án nằm sẵn trên đề”, nhưng các phương án nhiễu được viết rất khéo: phương án nào cũng có vẻ liên quan đến bài.

4 bước làm bài:
1️⃣ Đọc câu hỏi trước, gạch từ khoá (tên người, số liệu, mốc thời gian)
2️⃣ Định vị đoạn văn, đọc kỹ 2–3 câu liên quan – đừng chọn theo trí nhớ
3️⃣ Cảnh giác phương án “trùng chữ”: lặp đúng từ trong bài nhưng sai ý
4️⃣ Loại phương án “đúng một nửa”: đúng sự thật nhưng không trả lời câu hỏi

⚠️ Ví dụ trong bài luyện: câu 2, phương án “banning visitors” lặp đúng chữ trong bài – nhưng Professor Ellis lại PHẢN ĐỐI việc cấm khách. Đó là bẫy “trùng chữ” điển hình.

💡 Paraphrase cần nhận ra: “a daily cap on numbers” = “a daily limit on visitors”; “avoid peak season” = “travelling off-peak”.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. A (the real cost … is borne by residents)
2. B (he favours a daily cap on numbers – A là bẫy “trùng chữ”)
3. C (those who … avoid peak season leave a lighter footprint; A sai vì bài nói “stay longer”)
4. B (banning visitors would hurt small businesses far more)""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T5 11/02 – Bài mẫu Speaking Part 2: chuyến đi xa ----------------
post("2027-02-11", "speaking-part2-chuyen-di-xa", "speaking", "grape",
 "Bài mẫu Speaking Part 2: Describe a long journey you made",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🛣️",
       title="Part 2:\nDescribe a **long**\n**journey** you made",
       sub="Bài mẫu Band 6 dễ học – chuyến xe về quê ăn Tết – kèm 5 cụm từ đơn giản.",
       tags=["Speaking Part 2", "Transport"]),
  dict(type="cue", heading="Đề bài & cách triển khai",
       topic="Describe a long journey you made.",
       bullets=["where you went", "how you travelled", "who you went with",
                "and explain how you felt about the journey."],
       tip="Kể bằng quá khứ đơn – soát kỹ động từ bất quy tắc: took, left, slept, felt…"),
  dict(type="text", heading="Bài mẫu (rút gọn)", fs=26, label="🎙️ SAMPLE ANSWER",
       paras=["I'd like to talk about my journey to my grandparents' village last Tết. It's about 300 kilometres from Ho Chi Minh City, and we travelled **by coach**.",
              "We **set off** at 10 p.m. – me, my parents and my little brother. The roads were very busy because everyone was going home for Tết, so the journey **took ages**: almost nine hours.",
              "I was tired, but I enjoyed **looking out of the window** at the rice fields in the morning. When I saw my grandparents waiting at the gate, I felt the long trip **was worth it**."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho đề chuyến đi, kỳ nghỉ",
       items=[
        dict(t="by coach / by train / by plane", d="bằng xe khách / tàu / máy bay – không có “the”"),
        dict(t="set off", d="khởi hành, lên đường"),
        dict(t="take ages", d="mất rất nhiều thời gian"),
        dict(t="look out of the window", d="nhìn ra ngoài cửa sổ"),
        dict(t="be worth it", d="đáng công, xứng đáng"),
       ]),
 ],
 caption="""🛣️ BÀI MẪU SPEAKING PART 2: DESCRIBE A LONG JOURNEY YOU MADE

Vừa xong chuyến về quê ăn Tết? Đó chính là “nguyên liệu” tuyệt vời cho đề Part 2 này!

Cách triển khai 4 ý:
• Đi đâu → quê ở đâu, cách bao xa
• Đi bằng gì → by coach / by train / by plane
• Đi cùng ai → gia đình, bạn bè
• Cảm thấy thế nào → mệt nhưng đáng (đây là phần giúp bài nói có cảm xúc)

5 cụm từ đơn giản mà “ăn điểm”:
by coach • set off • take ages • look out of the window • be worth it

⚠️ Lỗi hay gặp: “I go to my hometown by the coach.” → kể chuyện đã qua phải dùng quá khứ đơn, và “by + phương tiện” không có “the”: I went to my hometown by coach.

💡 Không cần từ khó để đạt band 6: câu đúng ngữ pháp + chi tiết cụ thể (300 km, 10 p.m., nine hours) là bài nói đã rõ ràng, dễ nghe.

👉 Chuyến đi xa nhất của bạn là đi đâu? Kể 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng ít nhất 2 cụm trong bài để trả lời đề “Describe a trip you enjoyed” (gợi ý: set off, be worth it).""",
 tags="#IELTSSpeaking #SpeakingPart2"),

# ---------------- T6 12/02 – Tặng PDF ----------------
pdf_post("2027-02-12", "CONCLUSION"),

# ---------------- T7 13/02 – Bài mẫu Task 1 Process: bánh chưng ----------------
post("2027-02-13", "task1-process-banh-chung", "task1", "sky",
 "Bài mẫu Writing Task 1 Process: quy trình gói và luộc bánh chưng",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🍃",
       title="Process:\n**Gói bánh chưng**\nviết thế nào?",
       sub="Quy trình 5 bước + bài mẫu overview & body + từ nối trình tự dùng lại cho mọi process.",
       tags=["Writing Task 1", "Process"]),
  dict(type="list", pill="ĐỀ BÀI – PROCESS (minh hoạ)", heading="How banh chung is made",
       items=[
        dict(t="Soak sticky rice and mung beans overnight", d="ngâm gạo nếp và đỗ xanh qua đêm (song song: rửa, lau khô lá dong)"),
        dict(t="Line a square mould with dong leaves", d="lót lá dong vào khuôn vuông"),
        dict(t="Layer rice, beans and pork inside", d="xếp lần lượt gạo, đỗ, thịt vào khuôn"),
        dict(t="Tie the cake tightly with bamboo strings", d="buộc chặt bằng lạt tre"),
        dict(t="Boil for around ten hours, then press", d="luộc khoảng 10 tiếng, rồi ép cho ráo nước"),
       ]),
  dict(type="text", heading="Bài mẫu – Overview & Body", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, there are five main stages in the process, **beginning with** soaking the ingredients **and ending with** boiling and pressing the finished cakes.",
              "**First**, sticky rice and mung beans **are soaked** overnight, **while** dong leaves **are washed and dried**. **Next**, a square mould **is lined with** the leaves, and rice, beans and pork **are layered** inside. **Once** the mould is full, the cake **is tied tightly** with bamboo strings. **Finally**, it **is boiled for around ten hours** and then pressed to remove excess water."]),
  dict(type="list", pill="📌 TỪ NỐI & CẤU TRÚC", heading="Dùng lại cho mọi process",
       items=[
        dict(t="beginning with … and ending with …", d="câu overview: bước đầu – bước cuối"),
        dict(t="First, … / Next, … / Finally, …", d="từ nối trình tự cơ bản"),
        dict(t="…, while …", d="hai bước diễn ra song song"),
        dict(t="Once …, …", d="khi bước trước xong thì …"),
        dict(t="be lined with / be layered", d="được lót bằng / được xếp thành lớp"),
       ]),
 ],
 caption="""🍃 BÀI MẪU WRITING TASK 1 – PROCESS: GÓI BÁNH CHƯNG

Tết vừa qua, chắc nhiều bạn đã cùng gia đình gói bánh chưng. Thử mô tả quy trình đó theo kiểu Task 1 nhé! (Quy trình minh hoạ do IELTS Ngọc Tỉnh tự soạn)

Cách viết process:
• Overview: số bước + bước đầu tiên + bước cuối cùng – KHÔNG đi vào chi tiết
→ “There are five main stages, beginning with soaking the ingredients and ending with boiling and pressing the cakes.”
• Body: đi lần lượt từng bước, dùng bị động + từ nối trình tự

Từ nối & cấu trúc dùng lại được:
• beginning with … and ending with …
• First, … / Next, … / Finally, …
• …, while … (hai bước song song)
• Once …, … (khi bước trước xong)

⚠️ Lỗi hay gặp: chép nguyên các bước dạng mệnh lệnh “Soak the rice. Wash the leaves.” → phải chuyển sang câu bị động: “The rice is soaked…”, “The leaves are washed…”.

👉 Thử viết lại bước 4–5 bằng một câu có “after which” và comment bên dưới nhé!""",
 comment="""💡 Gợi ý:
“The cake is then tied tightly with bamboo strings, after which it is boiled for around ten hours and pressed to remove excess water.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 14/02 – Thử thách paraphrase số liệu Task 1 ----------------
post("2027-02-14", "thu-thach-paraphrase-so-lieu-task1", "quiz", "ink",
 "Thử thách 8 câu: diễn đạt lại số liệu Task 1 bằng phân số, “gấp … lần”",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu số liệu\n**Task 1**\nparaphrase đúng mấy?",
       sub="52% = half? 24% = a quarter? Chọn cách diễn đạt số liệu chính xác như Band 7.",
       tags=["Writing Task 1", "Paraphrase"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn cách viết **đúng nghĩa**",
       qs=[dict(q="52% of visitors came from Asia. → ______ came from Asia.", opts=["Exactly half of visitors", "Just over half of visitors", "Nearly half of visitors"]),
           dict(q="Bus fares rose from 10,000 to 30,000 dong. → Bus fares ______.", opts=["doubled", "rose by 300%", "tripled"]),
           dict(q="24% of residents cycled to work. → ______ cycled to work.", opts=["Nearly a quarter of residents", "Over a quarter of residents", "A third of residents"]),
           dict(q="Hotel bookings fell from 800 to 400. → Hotel bookings ______.", opts=["dropped to a quarter", "halved", "fell by 50 percentage points"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="Car ownership went from 5% to 15%. → It ______.", opts=["rose by 10%", "tripled by 10%", "rose by 10 percentage points"]),
           dict(q="68% of tourists were domestic. → ______ were domestic.", opts=["Around three-quarters of tourists", "Roughly two-thirds of tourists", "Just under two-fifths of tourists"]),
           dict(q="Visitors: 2.1m in 2015, 2.1m in 2025. → The number ______.", opts=["remained unchanged", "stayed the same level", "fluctuated"]),
           dict(q="Only 3% of trips were made by taxi. → Taxis accounted for ______.", opts=["a minority part of trips", "a small amount of trips", "a tiny fraction of trips"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="Số liệu → cách nói",
       cols=["Số liệu", "Cách nói"],
       rows=[["51–55%", "just over half / a little over half"],
             ["23–24%", "nearly a quarter"],
             ["65–68%", "roughly two-thirds"],
             ["× 3", "triple / rise threefold"],
             ["1–3%", "a tiny fraction / a very small minority"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU DIỄN ĐẠT LẠI SỐ LIỆU TASK 1

Task 1 mà câu nào cũng “… is 52%”, “… is 24%” thì rất đơn điệu. Diễn đạt lại số liệu bằng phân số, “gấp … lần” giúp bài viết đa dạng hơn – nhưng phải CHÍNH XÁC, nếu không sẽ sai thông tin.

Luật chơi: chọn cách diễn đạt đúng nghĩa (A / B / C), rồi comment số câu bạn làm đúng nhé!

Ghi nhớ nhanh:
• 51–55% → just over half
• 23–24% → nearly a quarter
• 65–68% → roughly two-thirds
• × 3 → triple / rise threefold
• 1–3% → a tiny fraction

⚠️ Bẫy kinh điển: 10,000 → 30,000 là TĂNG GẤP BA (tăng thêm 200%), không phải “rose by 300%”. Và 5% → 15% là tăng 10 PERCENTAGE POINTS, không phải “rose by 10%”.

👉 Lưu bài lại để dùng khi viết overview và body Task 1!""",
 comment="""✅ ĐÁP ÁN
1. B – just over half
2. C – tripled (tăng thêm 200%)
3. A – nearly a quarter
4. B – halved
5. C – rose by 10 percentage points
6. B – roughly two-thirds
7. A – remained unchanged
8. C – a tiny fraction of trips""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- T2 15/02 – Ngữ pháp: đảo ngữ ----------------
post("2027-02-15", "dao-ngu-not-only-rarely-only-when", "grammar", "navy",
 "Đảo ngữ Not only / Rarely / Only when / Little: dùng đúng, không gượng",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔄",
       title="Not only… but also\n**đảo ngữ** sao cho\nkhông “gượng”?",
       sub="Not only, Rarely, Only when, Little – 4 kiểu đảo ngữ Band 8 và cách dùng đúng chỗ.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="compare", pill="① NOT ONLY  •  ② RARELY / SELDOM",
       heading="Từ phủ định đầu câu → **đảo trợ động từ**",
       rows=[
        dict(label="① Not only + trợ động từ + S + V, but … also …",
             bad="Not only cycling reduces pollution, but it also keeps people fit.",
             good="Not only **does cycling reduce** pollution, but it also keeps people fit.",
             note="Mượn do / does / did như câu hỏi; động từ chính về nguyên mẫu."),
        dict(label="② Rarely / Seldom / Never + trợ động từ + S + V",
             bad="Rarely tourists visit the northern villages in winter.",
             good="Rarely **do tourists visit** the northern villages in winter.",
             note="Có sẵn have / be / can thì đảo luôn: Rarely have I seen… / Seldom is it…"),
       ]),
  dict(type="compare", pill="③ ONLY WHEN / ONLY IF  •  ④ LITTLE",
       heading="Hai kiểu **Band 8** dễ đảo sai chỗ",
       rows=[
        dict(label="③ Only when / Only if … → đảo ở mệnh đề CHÍNH phía sau",
             bad="Only when public transport is reliable people will give up their cars.",
             good="Only when public transport is reliable **will people give up** their cars.",
             note="Mệnh đề “Only when …” giữ nguyên trật tự; đảo ở vế sau."),
        dict(label="④ Little + trợ động từ + S + V = hoàn toàn không (ngờ, biết…)",
             bad="Little the planners realised how quickly the city would grow.",
             good="Little **did the planners realise** how quickly the city would grow.",
             note="Hay đi với realise, know, expect – sắc thái “không hề ngờ tới”."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Viết lại câu bằng đảo ngữ",
       instr="Bắt đầu bằng từ trong ngoặc.",
       qs=["Tourists rarely stay longer than two nights in this town. (Rarely)",
           "The new bridge cut travel time and also reduced congestion. (Not only)",
           "Residents will accept higher taxes only if services improve. (Only if)",
           "We didn't know that the trip would change our lives. (Little)"],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔄 ĐẢO NGỮ SAO CHO KHÔNG “GƯỢNG”?

Đảo ngữ là cấu trúc nhấn mạnh rất được ưa chuộng ở band 7.5–8. Nhưng đảo sai trật tự thì câu “toang” ngay, mất luôn điểm cộng.

4 kiểu cần nắm:
① Not only + trợ động từ + S + V, but … also …
→ Not only does cycling reduce pollution, but it also keeps people fit.
② Rarely / Seldom / Never + trợ động từ + S + V
→ Rarely do tourists visit the northern villages in winter.
③ Only when / Only if … → đảo ở mệnh đề CHÍNH phía sau
→ Only when public transport is reliable will people give up their cars.
④ Little + trợ động từ + S + V (không hề …)
→ Little did the planners realise how quickly the city would grow.

⚠️ Lỗi tinh tế: với “Only when …”, nhiều bạn đảo ngay trong mệnh đề when (“Only when is public transport reliable…”) – sai! Phải đảo ở vế sau.

💡 Đảo ngữ mang sắc thái trang trọng, nhấn mạnh. Trong Speaking, chỉ nên dùng những kiểu quen tai như “Not only…” hay “Little did I know…”.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. Rarely do tourists stay longer than two nights in this town.
2. Not only did the new bridge cut travel time, but it also reduced congestion.
3. Only if services improve will residents accept higher taxes.
4. Little did we know that the trip would change our lives.""",
 tags="#NguPhapIELTS #WritingTask2"),

# ---------------- T3 16/02 – Từ vựng: Sports ----------------
post("2027-02-16", "tu-vung-sports-co-ban", "vocab", "mint",
 "6 cụm từ chủ đề Sports cơ bản dùng đúng ngay",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🏸",
       title="Chủ đề **Sports**\n6 cụm từ cơ bản\nhay bị dùng sai",
       sub="Từ quen mà dễ sai: take up, beat, a draw, cheer on… – nắm chắc để nói trôi chảy.",
       tags=["Speaking Part 1", "Sports"]),
  dict(type="vocab", heading="Chơi & **thi đấu**", items=[
       dict(w="take up", pos="(phr v)", vi="bắt đầu chơi (một môn thể thao, sở thích)",
            col=["take up swimming", "take up tennis"],
            ex="I **took up** swimming last summer to get fitter."),
       dict(w="beat", pos="(v)", vi="thắng, đánh bại (đối thủ)",
            col=["beat the other team", "beat sb 3–1"],
            ex="Our class **beat** Class 11A 3–1 in the school tournament."),
       dict(w="a draw", pos="(n)", vi="trận hoà",
            col=["end in a draw"],
            ex="The match **ended in a 2–2 draw**."),
  ]),
  dict(type="vocab", heading="Tập luyện & **cổ vũ**", items=[
       dict(w="train", pos="(v)", vi="tập luyện (để thi đấu)",
            col=["train hard", "train for a competition"],
            ex="The team **trains** three evenings a week before the competition."),
       dict(w="cheer on", pos="(phr v)", vi="cổ vũ (ai)",
            col=["cheer on the team"],
            ex="Hundreds of students came to **cheer on** our school team."),
       dict(w="team sports", pos="(n)", vi="môn thể thao đồng đội",
            col=["team sports", "individual sports"],
            ex="I prefer **team sports** like football to **individual sports** like swimming."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="took up • beat • a draw • cheer on",
       qs=["Our team ______ the visitors 2–0 last night.",
           "My mum ______ yoga after she retired.",
           "Neither team scored, so the game ended in ______.",
           "Thousands of fans travelled to the stadium to ______ their team."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏸 CHỦ ĐỀ SPORTS: 6 CỤM TỪ CƠ BẢN – DÙNG ĐÚNG NGAY

“Do you like sports?”, “What sports are popular in your country?” – câu hỏi Part 1 quen thuộc, nhưng nhiều bạn vẫn nói “We won Class 11A” hay “I start playing swimming”. Cùng sửa nhé!

Chơi & thi đấu:
• take up (a sport) – bắt đầu chơi môn gì
• beat sb (3–1) – thắng đối thủ
• end in a draw – (trận đấu) hoà

Tập luyện & cổ vũ:
• train hard / train for a competition – tập luyện (để thi đấu)
• cheer on the team – cổ vũ đội nhà
• team sports / individual sports – môn đồng đội / môn cá nhân

⚠️ Lỗi hay gặp: WIN + trận đấu / giải đấu, BEAT + đối thủ.
• We won the match. ✅
• We beat Class 11A. ✅
• We won Class 11A. ❌

💡 Mẹo: “play” đi với môn có bóng (play football), “go” đi với môn đuôi -ing (go swimming), “do” đi với võ, yoga (do karate, do yoga).

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. beat
2. took up
3. a draw
4. cheer on""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 17/02 – Nâng band câu: Festivals ----------------
post("2027-02-17", "nang-band-cau-le-hoi-truyen-thong", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề lễ hội truyền thống (5.5 → 7)",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🏮",
       title="Cùng một ý\nBand 5.5 → **Band 7**\nlễ hội truyền thống",
       sub="Chủ đề Festivals – Writing Task 2. Viết về giá trị và sự thay đổi của lễ hội cho sắc hơn.",
       tags=["Writing Task 2", "Festivals"]),
  dict(type="ladder", heading="Ý 1: Lễ hội giúp **giữ gìn văn hoá**",
       steps=[
        dict(band="5.5", text="Traditional festivals are important because they help people remember their culture.", why="đúng nhưng chung chung: important, remember"),
        dict(band="6.0", text="Traditional festivals play an important role in preserving a country's culture.", why="collocation đúng: play a role in, preserve"),
        dict(band="7.0", text="Traditional festivals **keep cultural heritage alive**, as customs such as wrapping banh chung together **are passed down from one generation to the next**.", why="ví dụ cụ thể + bị động tự nhiên"),
       ]),
  dict(type="ladder", heading="Ý 2: Lễ hội ngày càng **tốn kém**",
       steps=[
        dict(band="5.5", text="Now festivals cost a lot of money and people feel tired.", why="chưa rõ ai tốn tiền, vì sao mệt"),
        dict(band="6.0", text="Nowadays, many families spend too much money on festivals, which causes stress.", why="rõ chủ thể + mệnh đề which"),
        dict(band="7.0", text="Many families now **feel under pressure to spend beyond their means** during festivals, **turning what should be a time of rest into a source of financial stress**.", why="cụm chính xác + V-ing nêu hệ quả"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước từ 5.5 lên 7",
       items=[
        dict(t="Thay “important” bằng VAI TRÒ cụ thể", d="important → keep cultural heritage alive / play a role in preserving…"),
        dict(t="Thêm ví dụ quen thuộc của Việt Nam", d="customs such as wrapping banh chung together"),
        dict(t="Nêu hệ quả bằng cụm V-ing", d="…, turning what should be A into B"),
        dict(t="Thử: nâng câu “Young people don't like traditional festivals.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🏮 BAND 5.5 → BAND 7: VIẾT VỀ LỄ HỘI TRUYỀN THỐNG CHO SẮC HƠN

Sau Tết, đề Task 2 về lễ hội truyền thống là chủ đề rất “đúng lúc” để luyện. Cùng xem một ý được nâng từ 5.5 lên 7 như thế nào:

1️⃣ Thay từ chung chung bằng VAI TRÒ cụ thể
“important … help people remember their culture” → “keep cultural heritage alive”

2️⃣ Thêm ví dụ quen thuộc
“customs such as wrapping banh chung together are passed down from one generation to the next”

3️⃣ Nêu hệ quả bằng cụm V-ing
“…, turning what should be a time of rest into a source of financial stress.”

Cụm từ đáng lưu:
• keep cultural heritage alive – giữ cho di sản văn hoá sống mãi
• be passed down from one generation to the next – được truyền từ đời này sang đời khác
• spend beyond their means – chi tiêu quá khả năng

⚠️ Lỗi hay gặp: “Festivals help people remember their culture” – nghe như văn hoá đã bị quên. Hãy dùng “preserve” hoặc “keep … alive”.

✍️ Thử thách: nâng câu “Young people don't like traditional festivals.” lên Band 7 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý một câu Band 7:
“Many young people find traditional festivals less appealing than modern forms of entertainment, partly because they see the rituals as outdated rather than meaningful.”
→ Cụ thể hơn “don't like” (less appealing than…) + lý do có chừng mực (partly because…).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 18/02 – Cụm từ: kể chuyện du lịch ----------------
post("2027-02-18", "cum-tu-ke-chuyen-du-lich", "phrase", "grape",
 "6 cụm từ tự nhiên kể về chuyến du lịch trong Speaking",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🎒",
       title="Kể chuyện **du lịch**\nnhư người bản xứ\n6 cụm từ Band 7",
       sub="Từ lúc lên đường đến khi đánh giá chuyến đi – 6 cụm tự nhiên cho đề Travel.",
       tags=["Speaking Part 1 & 2", "Travel"]),
  dict(type="vocab", heading="Trước & trong **chuyến đi**", items=[
       dict(w="hit the road", pos="(idiom)", vi="lên đường",
            col=["hit the road early"],
            ex="We **hit the road** at 5 a.m. to avoid the traffic."),
       dict(w="travel light", pos="(phrase)", vi="đi gọn nhẹ, mang ít đồ",
            col=["prefer to travel light"],
            ex="I always **travel light** – just a backpack for a week."),
       dict(w="get away from it all", pos="(idiom)", vi="thoát khỏi bộn bề thường ngày",
            col=["a chance to get away from it all"],
            ex="A weekend in Da Lat is the perfect chance to **get away from it all**."),
  ]),
  dict(type="vocab", heading="Đánh giá **chuyến đi**", items=[
       dict(w="a tourist trap", pos="(n)", vi="nơi “chặt chém”, chỉ nhắm vào túi tiền du khách",
            col=["turn into a tourist trap"],
            ex="The restaurant near the pier was **a tourist trap** – tiny portions at double the price."),
       dict(w="catch the travel bug", pos="(idiom)", vi="bắt đầu “mê” đi du lịch",
            col=["catch the travel bug"],
            ex="I **caught the travel bug** after my first trip abroad."),
       dict(w="a once-in-a-lifetime experience", pos="(n)", vi="trải nghiệm có một không hai",
            col=["a once-in-a-lifetime trip / experience"],
            ex="Watching the sunrise from the mountain top was **a once-in-a-lifetime experience**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="hit the road • travel light • a tourist trap • caught the travel bug",
       qs=["I ______ after my trip to Laos, and now I travel every summer.",
           "We should ______ before sunrise if we want to reach Mui Ne by lunchtime.",
           "That café on the main square is ______ – avoid it.",
           "If you ______, you won't have to pay for extra baggage."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎒 KỂ CHUYỆN DU LỊCH NHƯ NGƯỜI BẢN XỨ: 6 CỤM TỪ BAND 7

“Describe a trip you enjoyed”, “Do you like travelling?” – đề Speaking về du lịch gần như kỳ thi nào cũng có. Thay vì “I went to Da Lat, it was very beautiful”, thử những cụm tự nhiên này:

Trước & trong chuyến đi:
• hit the road – lên đường
• travel light – đi gọn nhẹ
• get away from it all – thoát khỏi bộn bề thường ngày

Đánh giá chuyến đi:
• a tourist trap – nơi “chặt chém” du khách
• catch the travel bug – bắt đầu mê đi du lịch
• a once-in-a-lifetime experience – trải nghiệm có một không hai

⚠️ Đây là cụm khẩu ngữ, idioms – dùng cho Speaking, KHÔNG dùng trong Writing Task 2. Và đừng nhồi cả 6 cụm vào một câu trả lời: 1–2 cụm đúng ngữ cảnh là đủ tự nhiên.

👉 Bạn đã “catch the travel bug” chưa? Kể về chuyến đi gần nhất bằng 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. caught the travel bug
2. hit the road
3. a tourist trap
4. travel light""",
 tags="#IELTSSpeaking #Idioms"),

# ---------------- T6 19/02 – Tặng PDF ----------------
pdf_post("2027-02-19", "ENDINGS"),

# ---------------- T7 20/02 – Bài mẫu Writing Task 2: đầu tư thể thao ----------------
post("2027-02-20", "bai-mau-task2-dau-tu-the-thao", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree/Disagree: đầu tư sân bãi cộng đồng hay vận động viên đỉnh cao",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🏅",
       title="Đầu tư VĐV\nhay **sân cộng đồng?**\nbài mẫu Band 8",
       sub="Dạng To what extent do you agree – đề tự soạn, mở bài và đoạn thân bài mẫu Band 8.",
       tags=["Writing Task 2", "Sports"]),
  dict(type="text", heading="Đề bài & mở bài", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Governments should spend money on sports facilities for ordinary people rather than on training elite athletes for international competitions. To what extent do you agree or disagree?__",
              "**Mở bài mẫu:** Public money for sport is limited, so its allocation **inevitably involves trade-offs**. **While** elite programmes **have their merits**, I largely agree that **grassroots facilities** deserve priority."]),
  dict(type="text", heading="Thân bài – **lý do đồng ý**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**The strongest argument for** prioritising community sport **lies in its reach**. A network of affordable pitches and pools benefits millions of residents, whereas an elite programme pours vast sums into a few dozen athletes.",
              "**Moreover**, widespread participation **yields long-term public health gains**, easing pressure on hospitals. **Ironically**, it may also strengthen elite sport, since a broader base of young players **widens the talent pool** from which future champions emerge."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Agree / Disagree",
       items=[
        dict(t="inevitably involve trade-offs", d="chắc chắn phải có sự đánh đổi"),
        dict(t="grassroots sport / facilities", d="thể thao phong trào / sân bãi cơ sở"),
        dict(t="The strongest argument for … lies in …", d="lập luận mạnh nhất cho … nằm ở …"),
        dict(t="yield long-term gains", d="mang lại lợi ích lâu dài"),
        dict(t="widen the talent pool", d="mở rộng nguồn tài năng"),
       ]),
 ],
 caption="""🏅 BÀI MẪU WRITING TASK 2: ĐẦU TƯ SÂN BÃI CỘNG ĐỒNG HAY VẬN ĐỘNG VIÊN ĐỈNH CAO?

Đề (tự soạn): Governments should spend money on sports facilities for ordinary people rather than on training elite athletes for international competitions. To what extent do you agree or disagree?

Cách xử lý dạng To what extent do you agree:
• Mở bài: nêu RÕ mức độ đồng ý (I largely agree…)
• Body 1: thừa nhận giá trị của phía bên kia (thành tích quốc tế truyền cảm hứng)
• Body 2: lý do chính bạn đồng ý – lập luận mạnh nhất
• Kết bài: khẳng định lại quan điểm

Điểm Band 8 của đoạn mẫu:
• So sánh quy mô tác động: millions of residents ↔ a few dozen athletes
• Lập luận “bất ngờ” (Ironically…): đầu tư phong trào còn giúp cả thể thao đỉnh cao
• Cụm từ đắt: inevitably involve trade-offs, grassroots facilities, widen the talent pool

⚠️ Lỗi hay gặp: viết “I agree” ở mở bài nhưng thân bài lại nghiêng về phía ngược lại → quan điểm không nhất quán, Task Response bị trừ điểm.

👉 Thử viết câu chủ đề cho Body 1 (thừa nhận lợi ích của đầu tư cho vận động viên đỉnh cao) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“Granted, success at international events can inspire young people to take up sport and boost a country's global profile, so funding for elite athletes is not without justification.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 21/02 – Thử thách giới từ đi lại & du lịch ----------------
post("2027-02-21", "thu-thach-gioi-tu-di-lai-du-lich", "quiz", "ink",
 "Thử thách 8 câu: chọn giới từ khi nói về đi lại và du lịch",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="by bus? **on** bus?\n8 câu giới từ\nđi lại & du lịch",
       sub="Giới từ chỉ phương tiện, nơi chốn, thời gian – lỗi band 5 rất hay gặp khi kể chuyến đi.",
       tags=["Speaking Part 1", "Travel"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn **giới từ** đúng",
       qs=[dict(q="I usually go to school ______ bike.", opts=["by", "on", "with"]),
           dict(q="We got ______ the bus at the last stop.", opts=["out of", "off", "down"]),
           dict(q="She got ______ the taxi and waved goodbye.", opts=["into", "on", "onto"]),
           dict(q="We travelled ______ the coast from Hue to Hoi An.", opts=["over", "across", "along"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Thêm chút thử thách 🔥",
       qs=[dict(q="We stayed ______ a small hotel near the beach.", opts=["at", "to", "on"]),
           dict(q="We went to Hue ______ the summer holiday.", opts=["during", "while", "for"]),
           dict(q="Is it far ______ here to the airport?", opts=["to", "from", "of"]),
           dict(q="We were stuck ______ traffic for two hours.", opts=["on", "at", "in"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 quy tắc giới từ đi lại",
       cols=["Dùng", "Ví dụ"],
       rows=[["by + phương tiện (không mạo từ)", "by bus, by train, by motorbike"],
             ["get on / get off", "bus, train, plane, motorbike"],
             ["get into / get out of", "car, taxi"],
             ["along + đường, bờ biển, sông", "along the coast / along the river"],
             ["during + danh từ, while + mệnh đề", "during the holiday / while I was there"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU GIỚI TỪ ĐI LẠI & DU LỊCH

Kể về chuyến đi mà nhầm “on bus”, “get out the bus”, “stuck on traffic” thì giám khảo nhận ra ngay. Giới từ nhỏ nhưng lặp lại nhiều lần sẽ kéo điểm Grammatical Accuracy xuống.

Luật chơi: chọn 1 giới từ đúng cho mỗi câu (A / B / C), rồi comment số câu bạn làm đúng nhé!

5 quy tắc cần nhớ:
• by + phương tiện, không mạo từ: by bus, by train
• get on / off: xe buýt, tàu, máy bay, xe máy (phương tiện “bước lên”)
• get into / out of: ô tô, taxi (phương tiện “chui vào”)
• along the coast / the river – dọc theo bờ biển, dòng sông
• during + danh từ (during the holiday), while + mệnh đề (while I was there)

⚠️ Lỗi hay gặp: “by my motorbike” ❌ → khi có từ sở hữu, dùng “on my motorbike” ✅. “by” chỉ đi với phương tiện không có mạo từ / sở hữu.

👉 Lưu bài lại để ôn trước khi luyện Speaking chủ đề Travel!""",
 comment="""✅ ĐÁP ÁN
1. A – by bike
2. B – got off the bus
3. A – got into the taxi
4. C – along the coast
5. A – stayed at a hotel
6. A – during the summer holiday
7. B – far from here
8. C – stuck in traffic""",
 tags="#IELTSSpeaking #NguPhapIELTS"),

# ---------------- T2 22/02 – Ngữ pháp: câu chẻ ----------------
post("2027-02-22", "cau-che-it-is-that-what-is", "grammar", "navy",
 "Câu chẻ It is… that / What… is: nhấn mạnh ý chính trong Speaking & Writing",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔦",
       title="It is… that…\n**What I love is…**\nnhấn mạnh như Band 7",
       sub="Câu chẻ giúp làm nổi bật đúng ý bạn muốn nhấn mạnh – 4 quy tắc kèm ví dụ ❌ → ✅.",
       tags=["Speaking Part 2 & 3", "Writing Task 2"]),
  dict(type="compare", pill="① IT IS … THAT  •  ② IT WAS NOT UNTIL",
       heading="Câu chẻ với **It**",
       rows=[
        dict(label="① It is / was + phần nhấn mạnh + that + phần còn lại",
             bad="It is the lack of parking spaces makes driving in the city so stressful.",
             good="It is the lack of parking spaces **that makes** driving in the city so stressful.",
             note="Không được bỏ “that” khi phần nhấn mạnh là chủ ngữ của câu."),
        dict(label="② It was not until … that … = mãi đến … mới …",
             bad="It was not until I moved to Hanoi that I didn't realise how bad traffic could be.",
             good="It was not until I moved to Hanoi **that I realised** how bad traffic could be.",
             note="Vế sau “that” ở dạng KHẲNG ĐỊNH – “not” đã nằm ở vế đầu."),
       ]),
  dict(type="compare", pill="③ WHAT … IS  •  ④ WHAT … DO IS",
       heading="Câu chẻ **What** – rất tự nhiên khi **nói**",
       rows=[
        dict(label="③ What + S + V + is / was + phần nhấn mạnh",
             bad="What I like most about my hometown it is the food.",
             good="**What I like most about my hometown is** the food.",
             note="Không thêm “it” trước “is” – cả cụm “What I like most…” đã là chủ ngữ."),
        dict(label="④ What + S + do + is + V – nhấn mạnh hành động",
             bad="What the city should do is building more parks.",
             good="What the city should do **is build** more parks.",
             note="Sau “What … do is” dùng V nguyên mẫu (có hoặc không “to”), không dùng V-ing."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Viết lại câu bằng câu chẻ",
       instr="Bắt đầu bằng phần cho sẵn.",
       qs=["The noise bothers me most about living in the city. → What …",
           "I only started enjoying football when I joined the school team. → It was not until …",
           "Rising rents push young people out of the city centre. → It is …",
           "We need better public transport. → What …"],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔦 CÂU CHẺ: NHẤN MẠNH ĐÚNG Ý BẠN MUỐN NÓI

Câu chẻ (cleft sentences) giúp bạn làm nổi bật MỘT thông tin quan trọng nhất trong câu – vừa tự nhiên trong Speaking, vừa thể hiện sự đa dạng ngữ pháp trong Writing.

4 quy tắc cần nhớ:
① It is / was + phần nhấn mạnh + THAT + phần còn lại
→ It is the lack of parking spaces that makes driving so stressful.
② It was not until … that … (mãi đến … mới …) – vế sau ở dạng khẳng định
→ It was not until I moved to Hanoi that I realised how bad traffic could be.
③ What + S + V + is … – không thêm “it”
→ What I like most about my hometown is the food.
④ What + S + do + is + V nguyên mẫu
→ What the city should do is build more parks.

⚠️ Lỗi hay gặp nhất: “What I like most it is…” – thừa “it” do dịch từ “Điều tôi thích nhất, đó là…”.

💡 Speaking Part 2 – mở đầu phần “explain why” bằng “What I love most about it is…” vừa tự nhiên vừa ghi điểm.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. What bothers me most about living in the city is the noise.
2. It was not until I joined the school team that I started enjoying football.
3. It is rising rents that push young people out of the city centre.
4. What we need is better public transport.""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 23/02 – Từ vựng: Transport ----------------
post("2027-02-23", "tu-vung-transport-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Transport Band 7 cho Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🚦",
       title="Chủ đề **Transport**\n6 cụm từ Band 7\nngoài “traffic jam”",
       sub="Bàn về ùn tắc, đi lại hằng ngày và giải pháp – collocation + câu ví dụ Task 2.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Vấn đề **giao thông**", items=[
       dict(w="gridlock", pos="(n)", vi="tình trạng kẹt cứng, tê liệt giao thông",
            col=["cause gridlock", "rush-hour gridlock"],
            ex="Heavy rain often **causes gridlock** in the city centre during rush hour."),
       dict(w="a long commute", pos="(n)", vi="quãng đường đi làm / đi học dài",
            col=["face a long commute"],
            ex="Many office workers **face a long commute** because they cannot afford to live near the centre."),
       dict(w="car-dependent", pos="(adj)", vi="phụ thuộc vào ô tô",
            col=["a car-dependent city / lifestyle"],
            ex="Suburbs without bus routes tend to be highly **car-dependent**."),
  ]),
  dict(type="vocab", heading="**Giải pháp**", items=[
       dict(w="ease congestion", pos="(phrase)", vi="giảm ùn tắc",
            col=["ease traffic congestion"],
            ex="Staggered working hours could help **ease congestion** at peak times."),
       dict(w="a park-and-ride scheme", pos="(n)", vi="mô hình gửi xe ở ngoại ô rồi đi xe buýt vào trung tâm",
            col=["introduce a park-and-ride scheme"],
            ex="**A park-and-ride scheme** lets drivers leave their cars on the outskirts and take a shuttle bus."),
       dict(w="pedestrianise", pos="(v)", vi="biến thành phố đi bộ (cấm xe)",
            col=["pedestrianise a street / the old quarter"],
            ex="Several cities have **pedestrianised** their historic streets at weekends."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="gridlock • car-dependent • ease congestion • pedestrianise",
       qs=["Without good public transport, people in the suburbs become ______.",
           "A single accident on the bridge can cause ______ for hours.",
           "The council plans to ______ the main shopping street, so cars will be banned.",
           "Flexible working hours could ______ during the morning rush."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🚦 CHỦ ĐỀ TRANSPORT: 6 CỤM TỪ BAND 7 NGOÀI “TRAFFIC JAM”

Giao thông là chủ đề rất “sát sườn” với người Việt – và cũng rất hay gặp trong Task 2, Speaking Part 3. Nhưng cả bài chỉ có “traffic jam” thì từ vựng sẽ bị lặp.

Vấn đề giao thông:
• cause gridlock – gây kẹt cứng, tê liệt giao thông
• face a long commute – phải đi làm / đi học quãng đường dài
• a car-dependent city – thành phố phụ thuộc vào ô tô

Giải pháp:
• ease (traffic) congestion – giảm ùn tắc
• introduce a park-and-ride scheme – áp dụng mô hình gửi xe ngoại ô, đi xe buýt vào trung tâm
• pedestrianise the old quarter – biến khu phố cổ thành phố đi bộ

⚠️ Lỗi hay gặp: lặp “traffic jam” cả bài. “A traffic jam” là một vụ tắc đường cụ thể (đếm được), còn “congestion” là tình trạng ùn tắc nói chung (không đếm được) – rất hợp cho Task 2: ease / reduce traffic congestion.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. car-dependent
2. gridlock
3. pedestrianise
4. ease congestion""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 24/02 – Lỗi sai: nói về nơi mình sống ----------------
post("2027-02-24", "loi-noi-ve-noi-song-live-stay-nearby", "mistake", "lemon",
 "4 lỗi khi nói về nơi mình sống: live/stay, near/nearby, the countryside, convenient for",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="🔍",
       title="I stay in Hanoi?\n**nearby my house?**\nlỗi nói về nơi sống",
       sub="4 lỗi quen thuộc khi trả lời “Where do you live?” – sửa một lần là nhớ.",
       tags=["Speaking Part 1", "Cities"]),
  dict(type="compare", heading="**live** hay **stay**? **near** hay **nearby**?",
       rows=[
        dict(label="① live = sống lâu dài  •  stay = ở tạm thời",
             bad="I stay in Hanoi with my parents – I was born here.",
             good="I **live** in Hanoi with my parents – I was born here.",
             note="stay dùng cho thời gian ngắn: stay at a hotel, stay with my aunt for a week."),
        dict(label="② near + danh từ  •  nearby đứng trước danh từ hoặc cuối câu",
             bad="There is a big park nearby my house.",
             good="There is a big park **near** my house.",
             note="near my house; a nearby park; There's a big park nearby."),
       ]),
  dict(type="compare", heading="**the countryside** & **convenient for**",
       rows=[
        dict(label="③ the countryside – luôn có “the”",
             bad="My grandparents live in countryside, about 50 km from the city.",
             good="My grandparents live **in the countryside**, about 50 km from the city.",
             note="in the countryside / in the city / in the suburbs; nhưng: in rural areas (không “the”)."),
        dict(label="④ convenient for / close to – không “convenient with”",
             bad="My flat is very convenient with the metro station.",
             good="My flat is very **convenient for** the metro station.",
             note="convenient for = tiện đi lại đến (đâu); hoặc nói đơn giản: close to the metro station."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Đừng nói ❌ – hãy nói ✅",
       cols=["❌ Đừng nói", "✅ Hãy nói"],
       rows=[["I stay in Hanoi (sống lâu dài)", "I live in Hanoi"],
             ["nearby my house", "near my house / a nearby park"],
             ["live in countryside", "live in the countryside"],
             ["convenient with the station", "convenient for / close to the station"]],
       tip="Part 1 “Where do you live?”: trả lời thẳng + 1–2 chi tiết (gần đâu, tiện gì)."),
 ],
 caption="""🔍 “I STAY IN HANOI”, “NEARBY MY HOUSE” – 4 LỖI KHI NÓI VỀ NƠI MÌNH SỐNG

“Where do you live?”, “Do you like the area where you live?” – câu hỏi mở màn của rất nhiều bài thi Speaking. Câu đầu tiên mà sai thì thật đáng tiếc!

4 lỗi cần sửa:
① live (sống lâu dài) ≠ stay (ở tạm thời)
→ I live in Hanoi with my parents. / I'm staying at a hotel this week.
② near + danh từ; nearby đứng trước danh từ hoặc cuối câu
→ near my house / a nearby park / There's a park nearby.
③ the countryside – luôn có “the”
→ My grandparents live in the countryside.
④ convenient FOR (không “with”)
→ My flat is convenient for the metro station.

⚠️ Vì sao hay sai? Do dịch từ tiếng Việt: “ở” → stay, “gần nhà” → nearby my house, “tiện với” → convenient with.

💡 Mẹo trả lời Part 1: trả lời thẳng + 1–2 chi tiết cụ thể. “I live in a small flat in Cau Giay. It's quite convenient for my university, and there's a lovely park nearby.”

👉 Bạn sống ở đâu? Trả lời bằng 2 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Thử sức nhanh: câu nào ĐÚNG?
a) There's a nearby supermarket, so shopping is easy.
b) I stay in Da Nang since I was born.
c) Life in countryside is peaceful.
→ Chỉ câu a đúng. Sửa: b) I have lived in Da Nang since I was born. c) Life in the countryside is peaceful.""",
 tags="#LoiSaiIELTS #IELTSSpeaking"),

# ---------------- T5 25/02 – Bài mẫu Speaking Part 3: Cities & housing ----------------
post("2027-02-25", "speaking-part3-cities-housing", "speaking", "grape",
 "Bài mẫu Speaking Part 3: Cities & housing – trả lời sâu như Band 8",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🌆",
       title="Part 3:\n**Cities & housing**\ntrả lời như Band 8",
       sub="4 câu hỏi Part 3 về đô thị và nhà ở + câu trả lời mẫu, tô sẵn cụm từ Band 8.",
       tags=["Speaking Part 3", "Cities"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Why do so many young people move to big cities?__",
              "Mainly for opportunities, I'd say. Big cities offer far more career prospects, and for many graduates, staying in their hometown would mean **settling for** a job well below their qualifications.",
              "__Q: Is it better to rent or to buy a home?__",
              "**It depends on your stage of life.** Renting gives young people the flexibility to move for work, whereas buying makes more sense once you've **put down roots** somewhere."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: How could housing be made more affordable?__",
              "**One option would be to** release more land for construction. But arguably, what matters more is **tackling speculation** – for instance, by taxing flats that are bought purely as investments and left empty.",
              "__Q: Will cities be better places to live in the future?__",
              "**I'm cautiously optimistic.** Many cities are investing in metro lines and parks. **That said**, unless housing becomes cheaper, ordinary people may be **pushed out to the suburbs**."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho nhiều chủ đề Part 3",
       items=[
        dict(t="settle for (sth less)", d="đành chấp nhận (cái kém hơn mong muốn)"),
        dict(t="put down roots", d="định cư, “an cư” lâu dài ở một nơi"),
        dict(t="One option would be to …", d="một cách có thể làm là … – đưa giải pháp lịch sự"),
        dict(t="I'm cautiously optimistic.", d="tôi lạc quan, nhưng có chừng mực"),
        dict(t="That said, …", d="dù vậy, … – chuyển sang mặt còn lại"),
       ]),
 ],
 caption="""🌆 BÀI MẪU SPEAKING PART 3: CITIES & HOUSING

Part 3 là phần “phân loại” band 7 và band 8: câu hỏi trừu tượng hơn, cần lý do, ví dụ và cả hai mặt của vấn đề.

4 câu hỏi mẫu:
• Why do so many young people move to big cities?
• Is it better to rent or to buy a home?
• How could housing be made more affordable?
• Will cities be better places to live in the future?

Điểm Band 8 trong câu trả lời mẫu:
• Trả lời thẳng ngay câu đầu: “Mainly for opportunities, I'd say.” / “It depends on your stage of life.”
• Nêu cả hai mặt: “I'm cautiously optimistic… That said, …”
• Đưa giải pháp lịch sự, có chừng mực: “One option would be to…”, “arguably…”

Cụm từ đáng “mượn”: settle for • put down roots • One option would be to… • I'm cautiously optimistic • That said, …

⚠️ Lỗi hay gặp: trả lời Part 3 bằng kinh nghiệm cá nhân quá dài. Part 3 cần ý KHÁI QUÁT; ví dụ cá nhân chỉ 1 câu là đủ.

👉 Thử trả lời câu “Should governments limit the number of people moving to big cities?” và comment bên dưới nhé!""",
 comment="""💡 Gợi ý trả lời: “Not directly, I'd say. Restricting where people live seems unfair and hard to enforce. One option would be to create more jobs in smaller cities, so that young people don't feel they have to move. That said, this would take years to make a real difference.”""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T6 26/02 – Tặng PDF ----------------
pdf_post("2027-02-26", "DIAGRAM"),

# ---------------- T7 27/02 – Bài mẫu Task 1 Map ----------------
post("2027-02-27", "task1-map-thi-tran-ven-bien", "task1", "sky",
 "Bài mẫu Writing Task 1 Map: thay đổi của một thị trấn ven biển 2005 – 2025",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🗺️",
       title="Map:\n**Thị trấn ven biển**\n2005 vs 2025",
       sub="Bảng Before/After minh hoạ + bài mẫu + cụm từ mô tả thay đổi trên bản đồ.",
       tags=["Writing Task 1", "Map"]),
  dict(type="table", pill="ĐỀ BÀI – 2 MAPS (tóm tắt)", heading="Changes to a coastal town, 2005–2025",
       cols=["Area", "2005", "2025"],
       rows=[["North (seafront)", "fishing village", "hotels & restaurants"],
             ["Beach", "undeveloped", "a pier & water sports"],
             ["Centre", "farmland", "shopping street & car park"],
             ["Main road", "narrow road", "widened road"],
             ["West", "forest", "smaller forest & golf course"]],
       tip="Bản đồ minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, the town **was transformed from** a quiet fishing village **into** a tourist resort, with farmland and part of the forest **giving way to** leisure facilities.",
              "In 2005, the northern seafront **was occupied by** a fishing village, and the beach was completely undeveloped. By 2025, the village **had been replaced by** hotels and restaurants, while a pier **had been built** out into the sea for water sports."]),
  dict(type="list", pill="📌 CỤM TỪ CHO MAP", heading="Dùng lại cho mọi bài map",
       items=[
        dict(t="be transformed from A into B", d="biến đổi từ A thành B – rất hợp cho overview"),
        dict(t="give way to …", d="nhường chỗ cho … (cái cũ biến mất, cái mới xuất hiện)"),
        dict(t="be occupied by …", d="(khu vực) là nơi có …"),
        dict(t="be replaced by …", d="được thay thế bằng …"),
        dict(t="had been built / widened", d="bị động quá khứ hoàn thành với “By 2025, …”"),
       ]),
 ],
 caption="""🗺️ BÀI MẪU WRITING TASK 1 – MAP: THỊ TRẤN VEN BIỂN 2005 VS 2025

Đề: Hai bản đồ thể hiện một thị trấn ven biển năm 2005 và năm 2025. (Bản đồ minh hoạ – tóm tắt dưới dạng bảng Before/After)

Cách viết overview cho dạng Map: nêu SỰ THAY ĐỔI LỚN NHẤT, không liệt kê chi tiết.
→ Thị trấn biến đổi từ làng chài yên tĩnh thành khu du lịch; đất nông nghiệp và một phần rừng nhường chỗ cho các tiện ích giải trí.

Body: chia theo KHU VỰC (phía bắc & bãi biển → trung tâm & phía tây), mỗi khu vực so sánh trước – sau.

Cụm từ dùng lại được:
• be transformed from A into B
• give way to …
• be occupied by …
• be replaced by …
• had been built / widened

⚠️ Lỗi hay gặp: dùng chủ động cho công trình – “The town built a pier.” Trong bài map, hãy dùng bị động: “A pier was built / had been built.”

👉 Thử viết Body 2 (Centre, Main road, West) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“In the centre, the farmland gave way to a shopping street and a car park, and the narrow main road was widened. To the west, part of the forest was cleared to make room for a golf course, although a smaller area of woodland remained.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 28/02 – Thử thách collocation Sports & Festivals ----------------
post("2027-02-28", "thu-thach-collocation-the-thao-le-hoi", "quiz", "ink",
 "Thử thách 8 câu: chọn collocation chủ đề Sports & Festivals",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu collocation\n**Sports & Festivals**\nchọn đúng mấy câu?",
       sub="Từ nào cũng “nghe hợp lý” – nhưng chỉ một từ đi tự nhiên với cả cụm.",
       tags=["Speaking Part 3", "Writing Task 2"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chủ đề **Sports**",
       qs=[dict(q="She ______ a new national record in the 100 metres.", opts=["made", "set", "put"]),
           dict(q="The referee ______ a penalty in the final minute.", opts=["made", "did", "awarded"]),
           dict(q="The final ______ a record crowd of 40,000.", opts=["drew", "brought", "made"]),
           dict(q="Our team ______ a heavy defeat in the semi-final.", opts=["got", "suffered", "received"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Chủ đề **Festivals** 🏮",
       qs=[dict(q="The village festival ______ place every spring.", opts=["holds", "makes", "takes"]),
           dict(q="Thousands of people ______ part in the parade.", opts=["took", "joined", "made"]),
           dict(q="We ______ the new year with a big family dinner.", opts=["congratulated", "celebrated", "praised"]),
           dict(q="Fireworks are ______ off at midnight.", opts=["let", "put", "set"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 collocation đáng lưu",
       cols=["Từ", "Đi với"],
       rows=[["set", "a record / off fireworks"],
             ["draw", "a crowd / attention"],
             ["suffer", "a defeat / an injury"],
             ["take", "place / part in"],
             ["award", "a penalty / a prize"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU COLLOCATION SPORTS & FESTIVALS

“Make a record”, “get a defeat”, “congratulate the new year”… nghe có vẻ hợp lý vì dịch từ tiếng Việt, nhưng người bản xứ không nói vậy.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 collocation đáng lưu:
• set a record / set off fireworks – lập kỷ lục / bắn pháo hoa
• draw a crowd / attention – thu hút đám đông / sự chú ý
• suffer a defeat / an injury – chịu thất bại / bị chấn thương
• take place / take part in – diễn ra / tham gia
• award a penalty / a prize – (trọng tài) cho hưởng phạt đền / trao giải

⚠️ Lỗi hay gặp: “congratulate” dùng cho NGƯỜI (congratulate sb on sth), còn dịp lễ thì dùng “celebrate”: We celebrate Tết. / I congratulated her on winning.

💡 Mẹo: học động từ đi kèm danh từ thành một cụm (set + a record), đừng học riêng từng từ.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. B – set a record
2. C – awarded a penalty
3. A – drew a record crowd
4. B – suffered a heavy defeat
5. C – takes place
6. A – took part in
7. B – celebrated the new year
8. C – set off fireworks""",
 tags="#TuVungIELTS #IELTSSpeaking"),
]
