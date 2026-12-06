"""6 bài mẫu (+1 bài tặng PDF) – tuần 14–20/12/2026."""
from kit_anh import post, pdf_post

POSTS = [
# ---------------- T2 14/12 – Ngữ pháp nâng band ----------------
post("2026-12-14", "menh-de-quan-he-rut-gon", "grammar", "navy",
 "Mệnh đề quan hệ rút gọn: 4 cách viết gọn câu Writing",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="✂️",
       title="Câu dài lê thê?\n**Rút gọn mệnh đề quan hệ**\nnhư Band 7",
       sub="4 cách cắt “who / which / that” mà câu vẫn đúng và tự nhiên hơn.",
       tags=["Writing Task 1 & 2", "Ví dụ ❌ → ✅"]),
  dict(type="compare", pill="① CHỦ ĐỘNG → V-ING  •  ② BỊ ĐỘNG → V3/ED",
       heading="Bỏ **who/which + be**, giữ phần sau",
       rows=[
        dict(label="① Động từ chủ động → V-ing",
             bad="Students who live far from school often arrive late.",
             good="Students **living far from school** often arrive late.",
             note="Chỉ rút gọn được khi đại từ quan hệ là CHỦ NGỮ của mệnh đề."),
        dict(label="② Động từ bị động → V3/ed",
             bad="The money which is spent on advertising could fund schools.",
             good="The money **spent on advertising** could fund schools.",
             note="Bỏ “which is”, giữ nguyên V3: spent, built, produced…"),
       ]),
  dict(type="compare", pill="③ TO V  •  ④ CỤM DANH TỪ",
       heading="Hai cách ít người biết nhưng **rất “ăn điểm”**",
       rows=[
        dict(label="③ Sau the first / the only / the last → to V",
             bad="She was the first student who finished the test.",
             good="She was the first student **to finish** the test.",
             note="Hay dùng trong Task 1: the only country to record a decline."),
        dict(label="④ Đồng vị ngữ – bỏ “which is”, giữ cụm danh từ",
             bad="Hanoi, which is the capital of Vietnam, attracts millions of tourists.",
             good="Hanoi, **the capital of Vietnam**, attracts millions of tourists.",
             note="Giữ nguyên hai dấu phẩy hai bên."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Rút gọn mệnh đề in đậm",
       instr="Viết lại phần in đậm cho gọn hơn.",
       qs=["People **who work from home** save commuting time.",
           "Most of the goods **that are sold online** are delivered within two days.",
           "Japan was the only country **that recorded a fall** in 2020.",
           "Da Lat, **which is a city in the Central Highlands**, is famous for its flowers."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""✂️ VIẾT CÂU GỌN NHƯ BAND 7: RÚT GỌN MỆNH ĐỀ QUAN HỆ

Bài Writing của bạn có quá nhiều “who”, “which”, “that”? Câu đúng ngữ pháp nhưng đọc dài và nặng. Rút gọn mệnh đề quan hệ giúp câu gọn hơn, mạch lạc hơn – một điểm cộng cho tiêu chí Grammatical Range.

4 cách cần nhớ:
① Chủ động → V-ing: Students living far from school…
② Bị động → V3/ed: The money spent on advertising…
③ Sau the first / the only / the last → to V: the only country to record a decline
④ Đồng vị ngữ (bỏ “which is”): Hanoi, the capital of Vietnam, …

⚠️ Lưu ý: chỉ rút gọn khi who/which/that là CHỦ NGỮ của mệnh đề. Câu “The book which I bought…” KHÔNG rút gọn thành “The book buying…” được.

👉 Làm bài tập nhỏ ở ảnh cuối rồi comment đáp án nhé. Lưu bài lại để ôn khi luyện Writing!""",
 comment="""✅ ĐÁP ÁN
1. People working from home save commuting time.
2. Most of the goods sold online are delivered within two days.
3. Japan was the only country to record a fall in 2020.
4. Da Lat, a city in the Central Highlands, is famous for its flowers.""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 15/12 – Từ vựng theo chủ đề ----------------
post("2026-12-15", "tu-vung-technology-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Technology dùng được cả Speaking lẫn Writing",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="📱",
       title="Chủ đề **Technology**\n6 cụm từ Band 7\nkhông phải “very useful”",
       sub="Có nghĩa, collocation và câu ví dụ IELTS – dùng được ngay.",
       tags=["Speaking Part 3", "Writing Task 2"]),
  dict(type="vocab", heading="Lợi ích của công nghệ", items=[
       dict(w="streamline", pos="(v)", vi="đơn giản hoá, làm (quy trình) gọn hơn",
            col=["streamline the process", "streamline daily tasks"],
            ex="Online banking has **streamlined** many everyday tasks."),
       dict(w="at our fingertips", pos="(idiom)", vi="có sẵn, tra cứu ngay được",
            col=["information at our fingertips"],
            ex="Today, almost any information is **at our fingertips**."),
       dict(w="bridge the gap", pos="(phrase)", vi="thu hẹp khoảng cách",
            col=["bridge the gap between A and B"],
            ex="Online courses can **bridge the gap** between rural and urban students."),
  ]),
  dict(type="vocab", heading="Mặt trái của công nghệ", items=[
       dict(w="over-reliance on", pos="(n)", vi="sự phụ thuộc quá mức vào",
            col=["an over-reliance on smartphones"],
            ex="An **over-reliance on** calculators may weaken basic maths skills."),
       dict(w="erode", pos="(v)", vi="làm xói mòn, làm suy giảm dần",
            col=["erode privacy", "erode face-to-face communication"],
            ex="Social media may gradually **erode** face-to-face communication."),
       dict(w="digitally literate", pos="(adj)", vi="có kỹ năng sử dụng công nghệ",
            col=["become digitally literate"],
            ex="Older people need support to become **digitally literate**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="streamline • at our fingertips • erode • digitally literate",
       qs=["With smartphones, maps and translations are now ______.",
           "Constant online shopping could ______ the habit of saving money.",
           "Many companies use apps to ______ their hiring process.",
           "Schools should help every child become ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""📱 CHỦ ĐỀ TECHNOLOGY: 6 CỤM TỪ BAND 7 THAY CHO “VERY USEFUL”

Technology là chủ đề xuất hiện rất nhiều trong Speaking Part 3 và Writing Task 2. Nhưng nếu chỉ dùng “useful”, “convenient”, “bad for health” thì bài nói, bài viết rất khó vượt band 6.

Lợi ích:
• streamline the process – đơn giản hoá quy trình
• at our fingertips – có sẵn, tra cứu ngay
• bridge the gap between A and B – thu hẹp khoảng cách

Mặt trái:
• an over-reliance on … – phụ thuộc quá mức vào …
• erode privacy / face-to-face communication – làm xói mòn …
• become digitally literate – có kỹ năng dùng công nghệ

💡 Mẹo: học theo CỤM (collocation), đừng học từ đơn. “Erode” đi với privacy, trust, communication – không nói “erode health”.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. at our fingertips
2. erode
3. streamline
4. digitally literate""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 16/12 – Nâng band câu ----------------
post("2026-12-16", "nang-band-cau-moi-truong", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề Environment",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🌱",
       title="Cùng một ý\nBand 5 → Band 7.5\nkhác nhau ở đâu?",
       sub="Chủ đề Environment – Writing Task 2. Xem từng bậc để biết mình đang ở đâu.",
       tags=["Writing Task 2", "Environment"]),
  dict(type="ladder", heading="Ý 1: Xe máy gây **ô nhiễm không khí**",
       steps=[
        dict(band="5.0", text="Motorbikes make the air very dirty and it is bad for people.", why="từ chung chung: very dirty, bad"),
        dict(band="6.0", text="Motorbikes cause air pollution, which is harmful to people's health.", why="đúng collocation, nhưng chưa cụ thể"),
        dict(band="7.5", text="The sheer number of motorbikes in big cities **contributes significantly to air pollution**, **posing a serious threat to** public health.", why="cụ thể + cụm V-ing nêu hệ quả"),
       ]),
  dict(type="ladder", heading="Ý 2: Chính phủ nên **khuyến khích** đi xe buýt",
       steps=[
        dict(band="5.0", text="The government should make people use the bus more.", why="make people → nghe như ép buộc"),
        dict(band="6.0", text="The government should encourage people to use public transport.", why="đúng, rõ, nhưng còn đơn giản"),
        dict(band="7.5", text="**Governments would do well to** make public transport **cheaper and more reliable**, thereby **giving commuters a genuine alternative to** private vehicles.", why="giải pháp cụ thể + kết quả (thereby…)"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước tự nâng band một câu",
       items=[
        dict(t="Thay từ chung chung bằng collocation", d="bad → harmful to / pose a threat to; dirty air → air pollution"),
        dict(t="Thêm chi tiết cụ thể", d="motorbikes → the sheer number of motorbikes in big cities"),
        dict(t="Nối thêm hệ quả hoặc mục đích", d="…, posing… / …, thereby giving… / … so that …"),
        dict(t="Thử: nâng câu “Plastic bags are bad for the environment.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🌱 CÙNG MỘT Ý, VÌ SAO NGƯỜI NÀY 5.0, NGƯỜI KIA 7.5?

Nhiều bạn nghĩ muốn band cao phải dùng thật nhiều từ khó. Thật ra, khác biệt nằm ở 3 điểm:

1️⃣ Collocation chính xác thay cho từ chung chung
“bad for people” → “harmful to people's health” → “pose a serious threat to public health”

2️⃣ Chi tiết cụ thể
“motorbikes” → “the sheer number of motorbikes in big cities”

3️⃣ Nối thêm hệ quả, mục đích
“…, thereby giving commuters a genuine alternative to private vehicles.”

Câu Band 7.5 vẫn rất tự nhiên – không “đao to búa lớn”.

✍️ Thử thách: nâng câu “Plastic bags are bad for the environment.” lên Band 7 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 7+:
“Single-use plastic bags take hundreds of years to break down, causing long-term damage to marine ecosystems.”
→ Cụ thể (single-use, hundreds of years) + hệ quả (causing long-term damage to…).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 17/12 – Bài mẫu Speaking ----------------
post("2026-12-17", "speaking-part2-mon-qua", "speaking", "grape",
 "Bài mẫu Speaking Part 2: Describe a gift you gave someone",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🎁",
       title="Part 2:\nDescribe a **gift**\nyou gave someone",
       sub="Bài mẫu Band 8 tự nhiên, kèm 6 cụm từ để bạn “mượn” ngay.",
       tags=["Speaking Part 2", "Mùa quà cuối năm"]),
  dict(type="cue", heading="Đề bài & cách triển khai",
       topic="Describe a gift you gave someone that you put a lot of thought into.",
       bullets=["what the gift was", "who you gave it to", "how you chose it",
                "and explain why you put so much thought into it."],
       tip="1 phút chuẩn bị: ghi 4–5 từ khoá cho 4 ý, đừng viết cả câu."),
  dict(type="text", heading="Bài mẫu (rút gọn)", fs=26, label="🎙️ SAMPLE ANSWER",
       paras=["I'd like to talk about a handmade photo album I gave my grandmother last year. She'd just turned eighty, and I really wanted to give her something **with sentimental value** rather than something expensive.",
              "So I **dug out** old family photos, some of them **dating back to** the 1970s, and wrote a short note under each one. It took me nearly a month, and honestly I was **on the verge of giving up** a couple of times.",
              "When she opened it, she **got quite emotional** and spent the whole evening telling us stories behind each picture. I think it meant so much because it showed her that **her memories matter to us**."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho nhiều đề Part 2",
       items=[
        dict(t="with sentimental value", d="có giá trị tinh thần, kỷ niệm"),
        dict(t="dig out (old photos)", d="lục tìm lại (thứ cất lâu ngày)"),
        dict(t="date back to + năm", d="có từ (năm…)"),
        dict(t="be on the verge of + V-ing", d="suýt nữa thì …"),
        dict(t="get emotional", d="xúc động"),
       ]),
 ],
 caption="""🎁 BÀI MẪU SPEAKING PART 2: DESCRIBE A GIFT YOU GAVE SOMEONE

Cuối năm là mùa tặng quà – và đề “Describe a gift” cũng rất hay gặp trong Speaking Part 2.

Cách triển khai 4 ý trong 2 phút:
• Món quà là gì → nói ngắn gọn, có 1 chi tiết đặc biệt
• Tặng ai → gắn với một dịp cụ thể
• Chọn thế nào → kể quá trình (đây là phần giúp bạn nói đủ dài)
• Vì sao đầu tư nhiều suy nghĩ → cảm xúc, ý nghĩa

6 cụm từ bạn có thể “mượn” cho nhiều đề khác (đồ vật, người, sự kiện):
with sentimental value • dig out • date back to • be on the verge of + V-ing • get emotional • matter to someone

💡 Bài mẫu chỉ để tham khảo cách triển khai. Khi thi, hãy kể câu chuyện của chính bạn để nói tự nhiên nhất.

👉 Bạn từng tặng ai món quà ý nghĩa nhất? Thử kể 2–3 câu bằng tiếng Anh dưới phần bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng ít nhất 2 cụm trong bài để trả lời đề “Describe an old object that is important to you” (gợi ý: date back to, with sentimental value).""",
 tags="#IELTSSpeaking #SpeakingPart2"),

# ---------------- T6 18/12 – Tặng tài liệu PDF ----------------
pdf_post("2026-12-18", "COMPARE"),

# ---------------- T7 19/12 – Bài mẫu Writing Task 1 ----------------
post("2026-12-19", "task1-bar-chi-tieu-gia-dinh", "task1", "sky",
 "Bài mẫu Writing Task 1 Bar chart: chi tiêu của hộ gia đình",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="📊",
       title="Bar chart:\n**Chi tiêu gia đình**\nviết overview thế nào?",
       sub="Biểu đồ minh hoạ + bài mẫu + cụm từ so sánh dùng lại được.",
       tags=["Writing Task 1", "Bar chart"]),
  dict(type="chart", heading="Đề bài", kind="bar",
       title="Average monthly household spending in a city (% of income)",
       labels=["Housing", "Food", "Transport", "Education", "Leisure"],
       series=[dict(name="2005", vals=[22, 38, 10, 8, 6]), dict(name="2025", vals=[34, 26, 12, 15, 9])],
       unit="%", max=40, source="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo"),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, housing replaced food as the largest expense over the 20-year period, while spending on every other category except food increased.",
              "In 2005, food **accounted for the largest share** of household income, at 38%, followed by housing at 22%. By 2025, however, the proportion spent on housing **had risen to** 34%, **overtaking** food, which **fell by 12 percentage points** to 26%.",
              "Education saw the most notable relative growth, **almost doubling** from 8% to 15%."]),
  dict(type="list", pill="📌 CỤM TỪ SO SÁNH", heading="Dùng lại cho mọi bar chart",
       items=[
        dict(t="account for the largest share of …", d="chiếm tỉ trọng lớn nhất"),
        dict(t="overtake … (as the largest …)", d="vượt qua (để trở thành lớn nhất)"),
        dict(t="fall/rise by X percentage points", d="giảm/tăng X điểm phần trăm – KHÔNG nói “by 12%”"),
        dict(t="almost double from … to …", d="gần gấp đôi"),
       ]),
 ],
 caption="""📊 BÀI MẪU WRITING TASK 1 – BAR CHART: CHI TIÊU HỘ GIA ĐÌNH

Đề: Biểu đồ thể hiện tỉ lệ thu nhập hằng tháng mà các hộ gia đình ở một thành phố chi cho 5 hạng mục năm 2005 và 2025. (Số liệu minh hoạ)

Cách viết overview: tìm 1–2 điểm nổi bật nhất, KHÔNG nêu số liệu.
→ Housing thay food trở thành khoản chi lớn nhất; các hạng mục khác (trừ food) đều tăng.

Body: nhóm số liệu theo xu hướng, so sánh thay vì liệt kê từng cột.

⚠️ Lỗi hay gặp: 38% → 26% là giảm 12 PERCENTAGE POINTS, không phải “decreased by 12%”.

Cụm từ dùng lại được:
• account for the largest share of …
• overtake …
• fall/rise by X percentage points
• almost double from … to …

👉 Thử viết Body 2 (Transport và Leisure) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“Meanwhile, the figures for transport and leisure rose only slightly, from 10% to 12% and from 6% to 9% respectively, remaining the two smallest categories in both years.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 20/12 – Thử thách sửa lỗi ----------------
post("2026-12-20", "thu-thach-sua-loi-mao-tu", "quiz", "ink",
 "Thử thách 8 câu: sửa lỗi mạo từ a / an / the",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu – 8 lỗi\n**a / an / the**\nbạn sửa được mấy câu?",
       sub="Lỗi nhỏ nhưng xuất hiện ở hầu hết bài Writing band 5–6.",
       tags=["Writing", "Speaking"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Mỗi câu có **1 lỗi** mạo từ",
       qs=["Internet has changed the way we study.",
           "She wants to become a engineer after graduating.",
           "The education is the key to a better life.",
           "I usually go to the bed at around midnight."]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["Number of tourists rose sharply in 2020.",
           "He is an university student in Ho Chi Minh City.",
           "We should protect environment for future generations.",
           "Price of houses in big cities is too high for young people."],
       cta="Comment số câu bạn sửa đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="4 quy tắc gỡ phần lớn lỗi",
       cols=["Trường hợp", "Dùng"],
       rows=[["Danh từ trừu tượng chung chung (education, technology)", "KHÔNG mạo từ"],
             ["Thứ duy nhất, ai cũng biết (the Internet, the environment)", "the"],
             ["the number / the price / the proportion + of …", "the"],
             ["a / an theo ÂM đầu: a university, an hour", "a / an"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU – 8 LỖI MẠO TỪ

Mạo từ là lỗi “nhỏ mà dai” – gần như bài Writing band 5–6 nào cũng có. Giám khảo không trừ điểm vì 1 lỗi, nhưng lặp lại nhiều lần sẽ kéo tiêu chí Grammatical Range & Accuracy xuống rõ rệt.

Luật chơi: mỗi câu có đúng 1 lỗi a / an / the. Sửa xong rồi comment số câu bạn làm đúng nhé!

4 quy tắc gỡ phần lớn lỗi:
• Danh từ trừu tượng nói chung (education, technology) → không dùng mạo từ
• Thứ duy nhất ai cũng biết → the Internet, the environment
• the number of / the price of / the proportion of …
• a / an theo ÂM đầu, không theo chữ cái: a university, an hour

👉 Lưu bài để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. The Internet has changed…
2. …become an engineer…
3. Education is the key… (bỏ “The”)
4. …go to bed… (bỏ “the”)
5. The number of tourists…
6. He is a university student… (/juː/ → a)
7. …protect the environment…
8. The price of houses…""",
 tags="#NguPhapIELTS #IELTSWriting"),
]
