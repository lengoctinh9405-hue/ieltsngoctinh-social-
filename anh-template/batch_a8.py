"""Batch a8 – 35 bài ảnh 23/08 → 26/09/2027.
Chủ đề từ vựng: Business & startups • Hobbies & free time • Architecture & buildings • History & heritage • Volunteering & charity.
Ngữ pháp: although/even though/even if • rút gọn mệnh đề trạng ngữ • nhấn mạnh do/does/did • trật tự tính từ • should/ought to/had better.
"""
from kit_anh import post, pdf_post

POSTS = [
# ---------------- T2 23/08 – Ngữ pháp: rút gọn mệnh đề trạng ngữ ----------------
post("2027-08-23", "rut-gon-menh-de-trang-ngu", "grammar", "navy",
 "Rút gọn mệnh đề trạng ngữ: When/While/Before/After + V-ing",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="⏱️",
       title="While I was…\n→ **While walking…**\ngọn mà vẫn đúng",
       sub="Rút gọn mệnh đề trạng ngữ: 4 quy tắc + 1 lỗi “treo chủ ngữ” rất hay gặp.",
       tags=["Writing Task 2", "Speaking Part 2"]),
  dict(type="compare", pill="① WHEN / WHILE  •  ② BEFORE / AFTER",
       heading="Cùng chủ ngữ → bỏ chủ ngữ, dùng **V-ing**",
       rows=[
        dict(label="① When / While + V-ing",
             bad="While I was travelling in Hoi An, I tried making lanterns.",
             good="**While travelling** in Hoi An, I tried making lanterns.",
             note="Chỉ rút gọn khi hai mệnh đề CÙNG chủ ngữ (I … I)."),
        dict(label="② Before / After + V-ing",
             bad="Before you start a business, you should study the market.",
             good="**Before starting** a business, you should study the market.",
             note="before, after là giới từ → động từ theo sau ở dạng V-ing."),
       ]),
  dict(type="compare", pill="③ BỊ ĐỘNG  •  ④ LỖI TREO CHỦ NGỮ",
       heading="Hai điểm khiến câu **“lệch”** nếu không để ý",
       rows=[
        dict(label="③ Bị động → Once / When / If + V3",
             bad="Once it is completed, the library will hold 50,000 books.",
             good="**Once completed**, the library will hold 50,000 books.",
             note="Bỏ “it is”, giữ nguyên V3: completed, built, restored…"),
        dict(label="④ Khác chủ ngữ → KHÔNG rút gọn",
             bad="While walking around the old town, the rain started.",
             good="While walking around the old town, **we got caught in the rain**.",
             note="Chủ ngữ của mệnh đề chính phải là người đang “walking”."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Rút gọn mệnh đề in đậm",
       instr="Viết lại phần in đậm cho gọn hơn.",
       qs=["**While she was waiting for the bus**, she finished a short novel.",
           "**After they had finished the tour**, the visitors bought souvenirs.",
           "**Once it is restored**, the old theatre will reopen to the public.",
           "**Before you choose a hobby**, think about how much free time you have."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⏱️ “WHILE I WAS…” → “WHILE WALKING…”: RÚT GỌN MỆNH ĐỀ TRẠNG NGỮ

Câu có “When I was…”, “After they had…” hoàn toàn đúng, nhưng viết mãi một kiểu sẽ khiến bài nặng và lặp. Rút gọn mệnh đề trạng ngữ giúp câu gọn hơn và đa dạng cấu trúc hơn.

4 điểm cần nhớ:
① When / While + V-ing: While travelling in Hoi An, I…
② Before / After + V-ing: Before starting a business, you…
③ Bị động → Once / When / If + V3: Once completed, the library…
④ Chỉ rút gọn khi hai vế CÙNG chủ ngữ

⚠️ Lỗi hay gặp: “While walking around the old town, the rain started.” → nghe như cơn mưa đang đi dạo! Sửa: “…, we got caught in the rain.”

💡 Mẹo kiểm tra: đọc vế rút gọn rồi hỏi “AI đang làm việc này?”. Người đó phải là chủ ngữ ngay sau dấu phẩy.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài lại để ôn!""",
 comment="""✅ ĐÁP ÁN
1. While waiting for the bus, she finished a short novel.
2. After finishing the tour, the visitors bought souvenirs.
3. Once restored, the old theatre will reopen to the public.
4. Before choosing a hobby, think about how much free time you have.""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 24/08 – Từ vựng: History & heritage ----------------
post("2027-08-24", "tu-vung-history-heritage-c1", "vocab", "mint",
 "6 cụm từ C1 chủ đề History & Heritage cho Writing và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🏛️",
       title="Chủ đề **Heritage**\n6 cụm từ C1\nngoài “very old”",
       sub="Nói về giá trị di sản và chuyện bảo tồn – collocation và câu ví dụ dùng được ngay.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Giá trị của **di sản**", items=[
       dict(w="steeped in history", pos="(adj phrase)", vi="đậm dấu ấn lịch sử",
            col=["a city steeped in history"],
            ex="Hue is a city **steeped in history**, with royal tombs along the Perfume River."),
       dict(w="bear witness to", pos="(v phrase)", vi="là minh chứng cho",
            col=["bear witness to the past"],
            ex="These ancient walls **bear witness to** centuries of conflict."),
       dict(w="intangible heritage", pos="(n)", vi="di sản phi vật thể",
            col=["intangible cultural heritage"],
            ex="Folk songs and festivals are part of a nation's **intangible heritage**."),
  ]),
  dict(type="vocab", heading="Bảo tồn & **mối đe doạ**", items=[
       dict(w="fall into disrepair", pos="(v phrase)", vi="xuống cấp, hư hỏng dần",
            col=["be left to fall into disrepair"],
            ex="Many colonial villas have **fallen into disrepair** due to a lack of funding."),
       dict(w="painstakingly restore", pos="(adv + v)", vi="phục dựng tỉ mỉ, công phu",
            col=["be painstakingly restored"],
            ex="The pagoda was **painstakingly restored** using traditional techniques."),
       dict(w="commercialisation", pos="(n)", vi="sự thương mại hoá",
            col=["the commercialisation of heritage sites"],
            ex="Excessive **commercialisation** can rob heritage sites of their authenticity."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="steeped in history • fallen into disrepair • intangible heritage • bear witness to",
       qs=["The abandoned factory has ______ since it closed in 1990.",
           "Water puppetry is an important part of Vietnam's ______.",
           "These old letters ______ the hardships faced by soldiers' families.",
           "With its narrow streets and ancient temples, the town is ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏛️ CHỦ ĐỀ HISTORY & HERITAGE: 6 CỤM TỪ C1 THAY CHO “VERY OLD”

Đề Task 2 và Speaking Part 3 về bảo tồn di sản, công trình cổ xuất hiện khá thường xuyên. Nếu chỉ có “old”, “important”, “beautiful” thì rất khó lên band 7+.

Giá trị của di sản:
• steeped in history – đậm dấu ấn lịch sử
• bear witness to … – là minh chứng cho …
• intangible (cultural) heritage – di sản phi vật thể

Bảo tồn & mối đe doạ:
• fall into disrepair – xuống cấp, hư hỏng dần
• be painstakingly restored – được phục dựng tỉ mỉ
• the commercialisation of heritage sites – thương mại hoá di tích

💡 Mẹo: “intangible heritage” (lễ hội, ca trù, nghề thủ công…) khác “historic buildings”. Dùng đúng loại di sản giúp lập luận chính xác hơn hẳn.

👉 Lưu bài lại và làm 4 câu ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. fallen into disrepair
2. intangible heritage
3. bear witness to
4. steeped in history""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 25/08 – Nâng band câu: Hobbies ----------------
post("2027-08-25", "nang-band-cau-so-thich", "upgrade", "cream",
 "Một ý – ba band: nâng câu nói và viết về sở thích, thời gian rảnh",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🎨",
       title="Nói về sở thích\nBand 4.5 → Band 6\nsửa ở đâu?",
       sub="Hai câu quen thuộc về thời gian rảnh – xem từng bậc để biết mình đang ở đâu.",
       tags=["Speaking Part 1", "Writing Task 2"]),
  dict(type="ladder", heading="Câu 1: “Bạn làm gì **lúc rảnh**?”",
       steps=[
        dict(band="4.5", text="I like play game and watch film.", why="sai dạng động từ: like play → like playing"),
        dict(band="5.0", text="I like playing games and watching films in my free time.", why="đúng ngữ pháp, nhưng còn chung chung"),
        dict(band="6.0", text="In my free time, I'm **really into** strategy games, and at weekends I usually **watch a film with my family**.", why="cụ thể: loại game, khi nào, với ai"),
       ]),
  dict(type="ladder", heading="Câu 2: Giới trẻ dùng **điện thoại** quá nhiều",
       steps=[
        dict(band="4.5", text="Young people use phone too much in free time, it is not good.", why="thiếu “their”, nối hai câu bằng dấu phẩy"),
        dict(band="5.0", text="Young people use their phones too much in their free time, and this is not good.", why="đúng, nhưng “not good” quá chung"),
        dict(band="6.0", text="Many teenagers **spend most of their free time on** their phones, so they **have less time for** outdoor activities.", why="collocation đúng + nêu hậu quả rõ ràng"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước tự nâng band một câu",
       items=[
        dict(t="Sửa lỗi nền tảng trước", d="like + V-ing; thêm my / their; không nối câu bằng dấu phẩy"),
        dict(t="Thay từ chung chung bằng chi tiết", d="games → strategy games; not good → have less time for…"),
        dict(t="Dùng cụm “spend time on …”", d="spend most of their free time on their phones"),
        dict(t="Thử: nâng câu “Reading books is good.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🎨 NÓI VỀ SỞ THÍCH: TỪ BAND 4.5 LÊN BAND 6 CẦN SỬA GÌ?

“What do you do in your free time?” là câu hỏi Part 1 quen thuộc nhất, vậy mà rất nhiều bạn trả lời “I like play game and watch film.”

Từ Band 4.5 lên Band 6 không cần từ khó, chỉ cần 3 bước:

1️⃣ Sửa lỗi nền tảng
like play → like playing; use phone → use their phones

2️⃣ Thay từ chung chung bằng chi tiết
games → strategy games; not good → have less time for outdoor activities

3️⃣ Dùng đúng cụm “spend time on …”
Many teenagers spend most of their free time on their phones.

⚠️ Lỗi hay gặp: nối hai câu bằng dấu phẩy (“…in free time, it is not good”). Dùng “and”, “so” hoặc tách thành hai câu.

✍️ Thử thách: nâng câu “Reading books is good.” lên Band 6 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 6:
“Reading books helps me relax and also improves my vocabulary.”
→ Nêu rõ “good” ở chỗ nào (relax, improve vocabulary) thay vì chỉ nói “good”.""",
 tags="#IELTSSpeaking #IELTSWriting"),

# ---------------- T5 26/08 – Bài mẫu Speaking Part 2: historical building ----------------
post("2027-08-26", "speaking-part2-cong-trinh-lich-su", "speaking", "grape",
 "Bài mẫu Speaking Part 2: Describe a historical building you have visited",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🏯",
       title="Part 2: Describe\na **historical building**\nyou have visited",
       sub="Bài mẫu về Văn Miếu – Quốc Tử Giám, kèm 6 cụm từ để “mượn” cho đề địa điểm.",
       tags=["Speaking Part 2", "History & Heritage"]),
  dict(type="cue", heading="Đề bài & cách triển khai",
       topic="Describe a historical building you have visited.",
       bullets=["where it is", "when you visited it", "what you saw there",
                "and explain how you felt about it."],
       tip="Ý 3 (what you saw) là chỗ dễ nói dài nhất: chọn 1–2 chi tiết cụ thể."),
  dict(type="text", heading="Bài mẫu (rút gọn)", fs=26, label="🎙️ SAMPLE ANSWER",
       paras=["I'd like to talk about the Temple of Literature in Hanoi, which I visited with my class last spring. It was built nearly a thousand years ago and was once **home to** Vietnam's first national university.",
              "**What struck me most** were the stone tablets **resting on the backs of** stone turtles, carved with the names of scholars who passed the royal exams.",
              "I was honestly **in awe of** how **well preserved** everything was, and the visit **gave me a real sense of** how much our ancestors valued learning."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho đề địa điểm, công trình",
       items=[
        dict(t="be home to …", d="là nơi có / từng là nơi đặt …"),
        dict(t="What struck me most was/were …", d="điều làm tôi ấn tượng nhất là …"),
        dict(t="rest on the back(s) of …", d="đặt trên lưng (con gì)"),
        dict(t="be in awe of … / well preserved", d="choáng ngợp, thán phục … / được bảo tồn tốt"),
        dict(t="give sb a real sense of …", d="giúp ai cảm nhận rõ …"),
       ]),
 ],
 caption="""🏯 BÀI MẪU SPEAKING PART 2: DESCRIBE A HISTORICAL BUILDING YOU HAVE VISITED

Đề về địa điểm, công trình lịch sử rất hay gặp trong Part 2. Bài mẫu chọn Văn Miếu – Quốc Tử Giám, nơi nhiều bạn đã từng đến.

Cách triển khai 4 ý:
• Ở đâu → 1 câu ngắn, kèm dịp đến thăm
• Khi nào → gắn với một trải nghiệm (đi cùng lớp, gia đình…)
• Thấy gì → chọn 1–2 chi tiết thật cụ thể (bia tiến sĩ đặt trên lưng rùa đá)
• Cảm nhận → nói vì sao nơi đó có ý nghĩa với bạn

Cụm từ đáng “mượn”:
be home to • What struck me most was… • be in awe of • well preserved • give sb a real sense of…

💡 Đừng cố nhồi ngày tháng, số liệu chính xác. Giám khảo chấm cách bạn diễn đạt, không chấm kiến thức lịch sử.

👉 Bạn đã đến công trình lịch sử nào? Kể 2–3 câu bằng tiếng Anh dưới phần bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng ít nhất 2 cụm trong bài cho đề “Describe a place in your city that tourists like to visit” (gợi ý: What struck me most was…, give sb a real sense of…).""",
 tags="#IELTSSpeaking #SpeakingPart2"),

# ---------------- T6 27/08 – Cách làm Reading Matching Sentence Endings ----------------
post("2027-08-27", "reading-matching-sentence-endings", "skill", "sky",
 "Reading Matching Sentence Endings: 4 bước + bài luyện chủ đề du lịch tình nguyện",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🧩",
       title="Reading:\n**Sentence Endings**\nghép sao cho đúng?",
       sub="4 bước làm dạng nối đầu câu – cuối câu + bài luyện ngắn về du lịch tình nguyện.",
       tags=["Reading", "Volunteering"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Gạch chân từ khoá ở PHẦN ĐẦU câu", d="dùng chúng để tìm vị trí thông tin trong bài"),
        dict(t="Đoán trước loại đuôi câu cần ghép", d="đầu câu kết thúc bằng “to” → cần động từ nguyên mẫu…"),
        dict(t="Đọc kỹ đoạn đó, tìm ý được paraphrase", d="đuôi câu đúng hiếm khi lặp nguyên văn từ trong bài"),
        dict(t="Loại đuôi câu “khớp ngữ pháp” nhưng sai ý", d="số đuôi câu luôn nhiều hơn số câu hỏi"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn văn ngắn", fs=26, label="📖 READING (tự viết)",
       paras=["Volunteer tourism, or “voluntourism”, combines travel with unpaid work such as teaching or building schools. Supporters say it allows travellers to get to know local communities in a way that ordinary sightseeing cannot.",
              "Critics, however, point out that short-term volunteers often lack the necessary training, and some projects may even take work away from local people. Experts therefore recommend choosing longer programmes managed by organisations based in the area."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Chọn đuôi câu A–E",
       instr="A. lack proper training • B. connect with local people\nC. are run by local groups • D. cost less than other trips\nE. take jobs from residents",
       qs=["Supporters say voluntourism allows travellers to ______",
           "Critics claim that many short-term volunteers ______",
           "Some voluntourism projects may ______",
           "Experts recommend longer programmes that ______"],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧩 READING MATCHING SENTENCE ENDINGS: GHÉP SAO CHO ĐÚNG?

Dạng nối đầu câu với đuôi câu (Complete each sentence with the correct ending) trông dễ, nhưng rất nhiều bạn chọn đuôi câu chỉ vì nó “ghép vào nghe xuôi”. Thử 4 bước:

1️⃣ Gạch chân từ khoá ở PHẦN ĐẦU câu để tìm vị trí trong bài
2️⃣ Đoán trước loại đuôi câu cần ghép (động từ, mệnh đề…)
3️⃣ Đọc kỹ đoạn đó, tìm ý được PARAPHRASE
4️⃣ Loại các đuôi câu đúng ngữ pháp nhưng sai ý

💡 Trong bài luyện: “get to know local communities” = “connect with local people”; “lack the necessary training” = “lack proper training”.

⚠️ Bẫy: số đuôi câu luôn nhiều hơn số câu hỏi. Đuôi D (“cost less than other trips”) ghép vào câu 3 hay câu 4 đều xuôi ngữ pháp – nhưng bài đọc không hề nhắc đến chi phí!

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. B – connect with local people (get to know local communities)
2. A – lack proper training (lack the necessary training)
3. E – take jobs from residents (take work away from local people)
4. C – are run by local groups (managed by organisations based in the area)
→ D không được nhắc đến trong bài.""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T7 28/08 – Bài mẫu Task 1 Line graph ----------------
post("2027-08-28", "task1-line-khach-tham-quan-bao-tang", "task1", "sky",
 "Bài mẫu Writing Task 1 Line graph: lượng khách đến bảo tàng, di tích và công viên giải trí",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="📈",
       title="Line graph:\n**Bảo tàng, di tích**\nvà công viên giải trí",
       sub="Biểu đồ 3 đường cắt nhau – cách viết overview và mô tả điểm “vượt mặt”.",
       tags=["Writing Task 1", "Line graph"]),
  dict(type="chart", heading="Đề bài", kind="line",
       title="Visitors to three types of attractions in a country, 2000–2025 (millions)",
       labels=["2000", "2005", "2010", "2015", "2020", "2025"],
       series=[dict(name="Museums", vals=[4, 5, 6.5, 8, 9, 11]),
               dict(name="Historic sites", vals=[6, 6.5, 7, 7, 6, 5.5]),
               dict(name="Theme parks", vals=[2, 3, 5, 7, 9, 10])],
       unit="m", max=12, source="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo"),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, museums and theme parks **grew considerably in popularity**, whereas historic sites, initially the most visited attraction, **ended the period as the least popular**.",
              "In 2000, historic sites **attracted** 6 million visitors, **compared with** 4 million for museums and just 2 million for theme parks. Museum visits then **climbed steadily**, **overtaking** those to historic sites in 2015 and reaching 11 million in 2025. Theme parks saw **an even sharper rise**, from 2 million to 10 million."]),
  dict(type="list", pill="📌 CỤM TỪ HAY", heading="Dùng lại cho line graph nhiều đường",
       items=[
        dict(t="grow considerably in popularity", d="ngày càng được ưa chuộng hơn hẳn"),
        dict(t="end the period as the least popular", d="cuối giai đoạn trở thành … ít được ưa chuộng nhất"),
        dict(t="attract X visitors, compared with Y for …", d="thu hút X lượt khách, so với Y của …"),
        dict(t="overtake … in + năm", d="vượt qua … vào năm …"),
        dict(t="see an even sharper rise", d="tăng còn mạnh hơn nữa"),
       ]),
 ],
 caption="""📈 BÀI MẪU WRITING TASK 1 – LINE GRAPH: BẢO TÀNG, DI TÍCH & CÔNG VIÊN GIẢI TRÍ

Đề: Biểu đồ đường thể hiện số lượt khách (triệu) đến 3 loại điểm tham quan ở một quốc gia từ 2000 đến 2025. (Số liệu minh hoạ)

Cách viết overview cho biểu đồ nhiều đường: so sánh XU HƯỚNG và THỨ HẠNG đầu – cuối.
→ Bảo tàng và công viên giải trí tăng mạnh; di tích từ chỗ đông khách nhất trở thành ít khách nhất.

Body 1: mô tả điểm xuất phát, rồi chỉ ra thời điểm một đường “vượt mặt” đường khác (overtaking … in 2015).

⚠️ Lỗi hay gặp: viết “Museums increased.” Thứ tăng là SỐ LƯỢT KHÁCH: “Museum visits / The number of visitors to museums increased.”

Cụm từ dùng lại được:
• grow considerably in popularity
• end the period as the least popular
• attract X visitors, compared with Y for …
• overtake … in + năm
• see an even sharper rise

👉 Thử viết Body 2 (Historic sites) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“Visitor numbers at historic sites, by contrast, changed relatively little. After rising slightly to 7 million in 2010 and remaining stable until 2015, the figure declined to 5.5 million by the end of the period.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 29/08 – Thử thách collocation Business ----------------
post("2027-08-29", "thu-thach-collocation-kinh-doanh", "quiz", "ink",
 "Thử thách 8 câu: chọn collocation chủ đề Business & startups",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="💼",
       title="8 câu collocation\nchủ đề **Business**\nbạn đúng mấy câu?",
       sub="Từ nào cũng “có vẻ đúng” – nhưng chỉ một từ đi tự nhiên với cả cụm.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **tự nhiên nhất**",
       qs=[dict(q="The company aims to ______ a larger share of the market.", opts=["capture", "grab up", "hold on"]),
           dict(q="Young founders often have to ______ long hours at first.", opts=["put in", "set in", "give in"]),
           dict(q="The café owner had to ______ a loan to buy new equipment.", opts=["take up", "take out", "take over"]),
           dict(q="Investors were reluctant to ______ money into such a risky venture.", opts=["fill", "flow", "pour"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="A solid business plan helps founders ______ potential risks.", opts=["await", "anticipate", "hope"]),
           dict(q="The tech firm ______ record profits last quarter.", opts=["posted", "wrote", "sent"]),
           dict(q="The founders plan to ______ the business into overseas markets.", opts=["enlarge", "widen", "expand"]),
           dict(q="Small firms must ______ quickly to changing customer demands.", opts=["adapt", "adopt", "accustom"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 collocation đáng lưu",
       cols=["Cụm từ", "Nghĩa"],
       rows=[["capture a share of the market", "giành thị phần"],
             ["put in long hours", "làm việc nhiều giờ liền"],
             ["take out a loan", "vay tiền (ngân hàng)"],
             ["pour money into …", "rót (nhiều) tiền vào …"],
             ["post record profits", "công bố lợi nhuận kỷ lục"]]),
 ],
 caption="""💼 THỬ THÁCH CUỐI TUẦN: 8 CÂU COLLOCATION CHỦ ĐỀ BUSINESS

Business & startups là chủ đề rất “dễ ăn điểm” ở Speaking Part 3 và Writing Task 2 nếu bạn dùng đúng collocation. “Borrow a loan”, “make long hours” nghe có vẻ ổn nhưng chưa phải cách nói tự nhiên nhất.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 collocation đáng lưu:
• capture a share of the market – giành thị phần
• put in long hours – làm việc nhiều giờ liền
• take out a loan – vay tiền
• pour money into … – rót nhiều tiền vào …
• post record profits – công bố lợi nhuận kỷ lục

⚠️ Bẫy quen thuộc: adapt (thích nghi) ≠ adopt (áp dụng, nhận nuôi). “Adapt to changing demands”, nhưng “adopt a new strategy”.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. A – capture a larger share of the market
2. A – put in long hours
3. B – take out a loan
4. C – pour money into
5. B – anticipate potential risks
6. A – posted record profits
7. C – expand the business into overseas markets
8. A – adapt to changing customer demands""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 30/08 – Ngữ pháp: trật tự tính từ ----------------
post("2027-08-30", "trat-tu-tinh-tu", "grammar", "navy",
 "Trật tự tính từ: a big red bag hay a red big bag?",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🧱",
       title="a red big bag?\nhay **a big red bag**?\nNhớ 1 lần là xong",
       sub="Trật tự tính từ trước danh từ – lỗi nhỏ nhưng người nghe nhận ra ngay.",
       tags=["Speaking Part 2", "Miêu tả đồ vật"]),
  dict(type="compare", pill="① Ý KIẾN TRƯỚC  •  ② KÍCH THƯỚC → TUỔI → MÀU",
       heading="Cảm nhận trước, **sự thật** sau",
       rows=[
        dict(label="① Tính từ ý kiến đứng đầu",
             bad="We stayed in an old beautiful house near the river.",
             good="We stayed in a **beautiful old** house near the river.",
             note="beautiful, lovely, nice (ý kiến) → old, new (tuổi)."),
        dict(label="② Kích thước → tuổi → màu sắc",
             bad="She carries a red big bag to school.",
             good="She carries a **big red** bag to school.",
             note="big / small → old / new → red / white…"),
       ]),
  dict(type="compare", pill="③ NGUỒN GỐC → CHẤT LIỆU  •  ④ KHÔNG DÙNG “AND”",
       heading="Gần danh từ nhất là **nguồn gốc, chất liệu**",
       rows=[
        dict(label="③ Nguồn gốc → chất liệu → danh từ",
             bad="My grandma gave me a wooden Japanese box.",
             good="My grandma gave me a **Japanese wooden** box.",
             note="Japanese (nguồn gốc) → wooden (chất liệu) → box."),
        dict(label="④ Trước danh từ: không nối bằng “and”",
             bad="It is a lovely and old temple.",
             good="It is a **lovely old** temple. / The temple is **old and lovely**.",
             note="Chỉ dùng “and” khi tính từ đứng SAU động từ be."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Sắp xếp lại cho đúng thứ tự",
       instr="Gợi ý: Ý kiến → Kích thước → Tuổi → Màu → Nguồn gốc → Chất liệu",
       qs=["a (stone / huge / old) bridge",
           "a (cotton / comfortable / white) T-shirt",
           "(Vietnamese / delicious / traditional) dishes",
           "a (leather / new / brown) wallet"],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧱 “A RED BIG BAG” HAY “A BIG RED BAG”? TRẬT TỰ TÍNH TỪ

Khi miêu tả đồ vật, nơi chốn trong Speaking Part 2, nhiều bạn xếp tính từ theo thứ tự tiếng Việt (“cái túi đỏ to”) nên nói thành “a red big bag”. Người nghe hiểu, nhưng nghe rất “lạ tai”.

Thứ tự cần nhớ:
Ý kiến → Kích thước → Tuổi → Màu sắc → Nguồn gốc → Chất liệu → DANH TỪ
• a beautiful old house
• a big red bag
• a small Japanese wooden box

⚠️ Lỗi hay gặp: “a lovely and old temple”. Trước danh từ, các tính từ khác loại KHÔNG nối bằng “and”. Chỉ dùng “and” sau động từ be: “The temple is old and lovely.”

💡 Mẹo: thực tế hiếm khi cần quá 2–3 tính từ trước một danh từ. Dùng nhiều quá câu sẽ nặng nề.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài để ôn lại!""",
 comment="""✅ ĐÁP ÁN
1. a huge old stone bridge
2. a comfortable white cotton T-shirt
3. delicious traditional Vietnamese dishes
4. a new brown leather wallet""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 31/08 – Từ vựng: Business & startups ----------------
post("2027-08-31", "tu-vung-business-startups", "vocab", "mint",
 "6 cụm từ chủ đề Business & Startups cho Writing Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🚀",
       title="Chủ đề **Startups**\n6 cụm từ Band 7\nngoài “open a company”",
       sub="Từ lúc khởi nghiệp đến khi có lãi – collocation và câu ví dụ IELTS.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Bắt đầu **khởi nghiệp**", items=[
       dict(w="launch a start-up", pos="(v phrase)", vi="thành lập một công ty khởi nghiệp",
            col=["launch a start-up", "launch a product"],
            ex="More graduates are choosing to **launch their own start-ups**."),
       dict(w="start-up capital", pos="(n)", vi="vốn khởi nghiệp",
            col=["raise start-up capital"],
            ex="Raising **start-up capital** is often the biggest hurdle for young founders."),
       dict(w="entrepreneurial spirit", pos="(n)", vi="tinh thần khởi nghiệp, dám nghĩ dám làm",
            col=["foster an entrepreneurial spirit"],
            ex="Student business projects can **foster an entrepreneurial spirit**."),
  ]),
  dict(type="vocab", heading="Thành công & **cạnh tranh**", items=[
       dict(w="turn a profit", pos="(v phrase)", vi="bắt đầu có lãi",
            col=["take years to turn a profit"],
            ex="Most small firms take several years to **turn a profit**."),
       dict(w="cut-throat competition", pos="(n)", vi="cạnh tranh khốc liệt",
            col=["face cut-throat competition"],
            ex="**Cut-throat competition** forces many cafés to close within a year."),
       dict(w="scale up", pos="(phr v)", vi="mở rộng quy mô",
            col=["scale up production", "scale up the business"],
            ex="Once the app took off, the founders needed investors to **scale up**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="start-up capital • turn a profit • cut-throat competition • scale up",
       qs=["Banks are often unwilling to provide ______ to people with no experience.",
           "It took the bakery three years to ______.",
           "Because of ______, delivery apps keep cutting their prices.",
           "The company plans to ______ production to meet rising demand."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🚀 CHỦ ĐỀ BUSINESS & STARTUPS: 6 CỤM TỪ BAND 7 THAY CHO “OPEN A COMPANY”

Đề Task 2 về khởi nghiệp, giới trẻ tự kinh doanh ngày càng phổ biến. Đây là 6 cụm giúp bạn nói đủ cả hành trình: bắt đầu → cạnh tranh → có lãi → mở rộng.

Bắt đầu khởi nghiệp:
• launch a start-up – thành lập công ty khởi nghiệp
• raise start-up capital – huy động vốn khởi nghiệp
• foster an entrepreneurial spirit – nuôi dưỡng tinh thần khởi nghiệp

Thành công & cạnh tranh:
• turn a profit – bắt đầu có lãi
• cut-throat competition – cạnh tranh khốc liệt
• scale up (production / the business) – mở rộng quy mô

⚠️ Lỗi hay gặp: “make a start-up”, “start to have profit”. Nói “launch a start-up” và “turn a profit” mới đúng và tự nhiên.

👉 Lưu bài lại và làm 4 câu ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. start-up capital
2. turn a profit
3. cut-throat competition
4. scale up""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 01/09 – Lỗi sai: nói về sở thích ----------------
post("2027-09-01", "loi-sai-noi-ve-so-thich", "mistake", "lemon",
 "4 lỗi hay gặp khi nói về sở thích trong Speaking Part 1",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="🎯",
       title="“I play yoga”?\n4 lỗi khi nói\nvề **sở thích**",
       sub="Lỗi nhỏ nhưng lặp lại ngay ở Part 1 – giám khảo nghe là nhận ra.",
       tags=["Speaking Part 1", "Hobbies"]),
  dict(type="compare", heading="**play / do / go** & spend time",
       rows=[
        dict(label="① play / do / go + hoạt động",
             bad="I play yoga every morning before school.",
             good="I **do** yoga every morning before school.",
             note="play chess, badminton • do yoga, karate • go swimming, camping."),
        dict(label="② spend time + V-ing",
             bad="I spend a lot of time to practise the guitar.",
             good="I spend a lot of time **practising** the guitar.",
             note="spend time + V-ing, hoặc spend time on + danh từ."),
       ]),
  dict(type="compare", heading="Sau giới từ & sau **help**",
       rows=[
        dict(label="③ keen on / fond of + V-ing",
             bad="I'm keen on collect old coins.",
             good="I'm keen on **collecting** old coins.",
             note="Sau giới từ (on, of, in) → động từ thêm -ing."),
        dict(label="④ help sb + V (nguyên mẫu)",
             bad="Painting helps me relaxing after exams.",
             good="Painting helps me **relax** after exams.",
             note="help sb do sth hoặc help sb to do sth – không dùng V-ing."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Nói về sở thích cho đúng",
       cols=["Cấu trúc", "Ví dụ"],
       rows=[["play + trò chơi, môn có bóng", "play chess / badminton"],
             ["do + yoga, võ thuật…", "do yoga / karate"],
             ["go + V-ing", "go swimming / camping"],
             ["spend time + V-ing", "spend time reading"],
             ["help sb + V", "help me relax"]]),
 ],
 caption="""🎯 “I PLAY YOGA”? 4 LỖI HAY GẶP KHI NÓI VỀ SỞ THÍCH

Đầu năm học mới, nhiều bạn bắt đầu luyện Speaking – và Part 1 về hobbies, free time gần như chắc chắn sẽ gặp. Đây là 4 lỗi mình nghe nhiều nhất:

① play / do / go
❌ play yoga → ✅ do yoga
(play chess, badminton • do yoga, karate • go swimming, camping)

② spend time + V-ing
❌ spend time to practise → ✅ spend time practising

③ keen on / fond of + V-ing
❌ keen on collect → ✅ keen on collecting

④ help sb + V
❌ helps me relaxing → ✅ helps me relax

💡 Mẹo: học hoạt động theo CỤM (do yoga, go camping…) thay vì học từ đơn “yoga”, “camping”.

👉 Bạn đang có sở thích gì? Viết 1 câu tiếng Anh dùng đúng play / do / go dưới phần bình luận nhé!""",
 comment="""💡 Thử sức nhanh: câu nào ĐÚNG?
a) I go fishing with my dad on Sundays.
b) I play karate twice a week.
c) Music helps me focusing.
→ Chỉ câu a đúng. Sửa: b) I DO karate twice a week. c) Music helps me FOCUS.""",
 tags="#LoiSaiIELTS #IELTSSpeaking"),

# ---------------- T5 02/09 – Cụm từ: tình nguyện & giúp đỡ ----------------
post("2027-09-02", "cum-tu-tinh-nguyen-giup-do", "phrase", "grape",
 "6 cụm từ tự nhiên khi nói về giúp đỡ và hoạt động tình nguyện",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🤝",
       title="Nói về **giúp đỡ**\nvà tình nguyện\nthật tự nhiên",
       sub="6 cụm từ người bản xứ hay dùng – hợp cho Speaking Part 1–3.",
       tags=["Speaking", "Volunteering"]),
  dict(type="vocab", heading="Khi muốn **góp sức**", items=[
       dict(w="pitch in", pos="(phr v)", vi="chung tay, cùng góp sức",
            col=["everyone pitched in"],
            ex="Everyone **pitched in** to clean up the beach after the storm."),
       dict(w="do my bit", pos="(phrase)", vi="góp một phần nhỏ của mình",
            col=["do your bit for the environment"],
            ex="I try to **do my bit** by donating clothes I no longer wear."),
       dict(w="give back to the community", pos="(phrase)", vi="đóng góp lại cho cộng đồng",
            col=["want to give back"],
            ex="After she succeeded, she wanted to **give back to the community**."),
  ]),
  dict(type="vocab", heading="Khi nói về **tác động**", items=[
       dict(w="make a difference", pos="(phrase)", vi="tạo ra thay đổi tích cực",
            col=["make a difference to sb's life"],
            ex="Even a small donation can **make a difference** to a sick child's life."),
       dict(w="go the extra mile", pos="(idiom)", vi="nỗ lực hơn mức cần thiết",
            col=["go the extra mile for sb"],
            ex="The volunteers **went the extra mile** to visit every family."),
       dict(w="for a good cause", pos="(phrase)", vi="vì một mục đích tốt đẹp",
            col=["raise money for a good cause"],
            ex="Hundreds of students ran 5 km **for a good cause** last Sunday."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="pitch in • do my bit • make a difference • a good cause",
       qs=["If we all ______, we can finish wrapping the gifts in an hour.",
           "I can't change the world, but I want to ______.",
           "The tickets were expensive, but all the money went to ______.",
           "Teachers who truly care about their students can ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🤝 NÓI VỀ GIÚP ĐỠ & TÌNH NGUYỆN – ĐỪNG CHỈ “I HELP PEOPLE”

Kỳ nghỉ lễ 2/9 cũng là dịp nhiều bạn tham gia hoạt động tình nguyện, dọn dẹp, quyên góp. Đây cũng là chủ đề hay gặp trong Speaking (volunteering, helping others, a time you helped someone…).

Khi muốn góp sức:
• pitch in – chung tay, cùng góp sức
• do my bit – góp một phần nhỏ của mình
• give back to the community – đóng góp lại cho cộng đồng

Khi nói về tác động:
• make a difference (to …) – tạo ra thay đổi tích cực
• go the extra mile – nỗ lực hơn mức cần thiết
• for a good cause – vì một mục đích tốt đẹp

⚠️ Lưu ý: nói “make a big / real difference”, không nói “make a good difference” – bản thân cụm đã mang nghĩa tích cực.

💡 Đây là cụm khẩu ngữ, rất hợp cho Speaking. Trong Writing Task 2, nên dùng cách nói trang trọng hơn.

👉 Lần gần nhất bạn “pitch in” cho một việc chung là khi nào? Kể 1 câu bằng tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. pitch in
2. do my bit
3. a good cause
4. make a difference""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 03/09 – Bài mẫu Writing Task 2: khởi nghiệp trẻ ----------------
post("2027-09-03", "bai-mau-task2-khoi-nghiep-tre", "writing", "cream",
 "Bài mẫu Writing Task 2 Advantages/Disadvantages: sinh viên mới ra trường tự khởi nghiệp",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="💡",
       title="Ra trường là\n**tự khởi nghiệp?**\nlợi hay hại?",
       sub="Đề tự soạn dạng “Do the advantages outweigh…?” + đoạn thân bài Band 8.",
       tags=["Writing Task 2", "Business"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=26, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__In many countries, a growing number of young graduates are starting their own businesses rather than working for established companies. Do the advantages of this trend outweigh the disadvantages?__",
              "**Mở bài:** rủi ro là có thật, nhưng lợi ích lớn hơn.",
              "**Body 1 – Bất lợi:** rủi ro tài chính, thiếu kinh nghiệm quản lý.",
              "**Body 2 – Lợi ích (lớn hơn):** thúc đẩy đổi mới; kể cả thất bại cũng là bài học quý."]),
  dict(type="text", heading="Thân bài 2 – **Lợi ích**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**The most compelling argument in favour of** this trend is that it **fuels innovation**. **Unconstrained by** corporate hierarchies, young founders are often quicker to spot emerging needs and **bring fresh solutions to market**.",
              "Even when their ventures fail, the experience **equips them with** resilience and practical skills that **no classroom can replicate**, making them more valuable employees or better-prepared founders the second time around."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Advantages / Disadvantages",
       items=[
        dict(t="The most compelling argument in favour of … is that …", d="mở đoạn lợi ích mạnh mẽ, thuyết phục"),
        dict(t="fuel innovation", d="thúc đẩy sự đổi mới"),
        dict(t="unconstrained by …", d="không bị bó buộc bởi …"),
        dict(t="bring fresh solutions to market", d="đưa giải pháp mới ra thị trường"),
        dict(t="equip sb with skills that no classroom can replicate", d="trang bị kỹ năng mà lớp học không thể mang lại"),
       ]),
 ],
 caption="""💡 BÀI MẪU WRITING TASK 2: SINH VIÊN RA TRƯỜNG TỰ KHỞI NGHIỆP – LỢI HAY HẠI?

Đề (tự soạn): In many countries, a growing number of young graduates are starting their own businesses rather than working for established companies. Do the advantages of this trend outweigh the disadvantages?

Dàn ý:
• Body 1 – Bất lợi: rủi ro tài chính, thiếu kinh nghiệm quản lý
• Body 2 – Lợi ích (lớn hơn): thúc đẩy đổi mới; thất bại vẫn là bài học quý

Điểm “Band 8” của đoạn thân bài mẫu:
• Câu chủ đề nêu thẳng lập trường: The most compelling argument in favour of this trend is…
• Lập luận có chiều sâu: không chỉ nói “thành công thì tốt” mà còn xử lý trường hợp THẤT BẠI
• Cụm đắt: fuel innovation, unconstrained by corporate hierarchies, no classroom can replicate

⚠️ Lỗi hay gặp với dạng “Do the advantages outweigh…?”: liệt kê ưu – nhược mà không nói rõ bên nào lớn hơn → Task Response khó vượt band 6.

👉 Thử viết câu chủ đề cho Body 1 (bất lợi) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 1:
“Admittedly, starting a business straight after graduation carries considerable risks. Without a steady income or management experience, many young founders struggle to cope with unexpected costs, and a failed venture can leave them in debt.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 04/09 – Bài mẫu Writing Task 2: mục đích của sở thích ----------------
post("2027-09-04", "bai-mau-task2-muc-dich-so-thich", "writing", "cream",
 "Bài mẫu Writing Task 2 Discuss both views: sở thích để học kỹ năng hay để thư giãn",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🎸",
       title="Sở thích để\n**học kỹ năng**\nhay để thư giãn?",
       sub="Đề tự soạn dạng Discuss both views + mở bài, thân bài dễ hiểu, dễ áp dụng.",
       tags=["Writing Task 2", "Hobbies"]),
  dict(type="text", heading="Đề bài & mở bài", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people think hobbies should help us learn useful skills, while others believe hobbies are mainly for relaxation. Discuss both views and give your opinion.__",
              "**Mở bài mẫu:** People have different opinions about the purpose of hobbies. Some believe hobbies should help us **develop useful skills**, while others think their main purpose is relaxation. **In my opinion**, a good hobby can **do both**."]),
  dict(type="text", heading="Thân bài 1 – **Quan điểm 1**", fs=27, label="✍️ SAMPLE (Body 1)",
       paras=["**On the one hand**, some people believe hobbies should be useful. **For example**, learning to cook or code in your free time can **lead to new job opportunities**.",
              "**In addition**, hobbies such as playing a musical instrument **require patience**, and this quality can **help students in other areas of life**. **For these reasons**, they think free time should be spent on something practical."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Khung dễ dùng cho Discuss both views",
       items=[
        dict(t="Some believe …, while others think …", d="giới thiệu hai quan điểm trong mở bài"),
        dict(t="On the one hand, … / On the other hand, …", d="mở đầu thân bài 1 / thân bài 2"),
        dict(t="For example, … / In addition, …", d="đưa ví dụ / thêm ý"),
        dict(t="lead to new job opportunities", d="mở ra cơ hội việc làm mới"),
        dict(t="For these reasons, …", d="chốt lại đoạn văn"),
       ]),
 ],
 caption="""🎸 BÀI MẪU WRITING TASK 2: SỞ THÍCH ĐỂ HỌC KỸ NĂNG HAY ĐỂ THƯ GIÃN?

Đề (tự soạn): Some people think hobbies should help us learn useful skills, while others believe hobbies are mainly for relaxation. Discuss both views and give your opinion.

Dạng Discuss both views cần 3 việc:
• Mở bài: giới thiệu 2 quan điểm + nêu ý kiến của bạn
• Thân bài 1 & 2: mỗi đoạn trình bày một quan điểm, có lý do và ví dụ
• Kết bài: nhắc lại ý kiến cá nhân

Khung câu đơn giản mà rõ ràng:
• Some believe …, while others think …
• On the one hand, … / On the other hand, …
• For example, … / In addition, …
• For these reasons, …

⚠️ Lỗi hay gặp: quên nêu ý kiến cá nhân (“give your opinion”) → mất điểm Task Response dù viết đủ hai quan điểm.

💡 Bài viết không cần từ khó. Câu rõ ràng, đúng ngữ pháp, có ví dụ cụ thể là đã đi đúng hướng.

👉 Thử viết câu đầu tiên cho Thân bài 2 (sở thích để thư giãn) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Thân bài 2:
“On the other hand, many people believe that the main purpose of a hobby is to relax. After a long day at school or work, activities such as gardening or reading help them reduce stress and feel refreshed.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 05/09 – Thử thách paraphrase Architecture ----------------
post("2027-09-05", "thu-thach-paraphrase-kien-truc", "quiz", "ink",
 "Thử thách 8 câu: chọn paraphrase đúng chủ đề Architecture & buildings",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🏙️",
       title="8 câu paraphrase\nchủ đề **Buildings**\nbạn đúng mấy câu?",
       sub="Chọn cách diễn đạt GIỮ NGUYÊN NGHĨA – kỹ năng cần cho cả Reading lẫn Writing.",
       tags=["Reading", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn cách nói **cùng nghĩa**",
       qs=[dict(q="very tall buildings", opts=["skyscrapers", "monuments", "warehouses"]),
           dict(q="knock down an old building", opts=["renovate", "demolish", "restore"]),
           dict(q="repair and improve an old house", opts=["abandon", "construct", "renovate"]),
           dict(q="built a very long time ago", opts=["state-of-the-art", "centuries-old", "newly built"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="the style and design of buildings", opts=["architecture", "construction", "engineering"]),
           dict(q="use an old building for a new purpose", opts=["relocate", "rebuild", "repurpose"]),
           dict(q="areas on the edge of a city", opts=["the outskirts", "downtown", "the inner city"]),
           dict(q="a place with great historical value", opts=["a building site", "a heritage site", "a construction site"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 PARAPHRASE NHANH", heading="5 cặp hay gặp trong đề",
       cols=["Cách nói thường", "Paraphrase"],
       rows=[["knock down", "demolish"],
             ["repair and improve", "renovate"],
             ["very old", "centuries-old"],
             ["use for a new purpose", "repurpose / convert into"],
             ["the edge of a city", "the outskirts"]]),
 ],
 caption="""🏙️ THỬ THÁCH CUỐI TUẦN: 8 CÂU PARAPHRASE CHỦ ĐỀ ARCHITECTURE

Trong Reading, đáp án hầu như luôn được PARAPHRASE: đề viết “knock down”, bài viết “demolish”. Trong Writing, paraphrase đề bài giúp bạn không chép lại nguyên văn.

Luật chơi: mỗi cụm chọn 1 đáp án A / B / C có nghĩa gần nhất. Làm xong comment số câu bạn đúng nhé!

5 cặp hay gặp:
• knock down = demolish
• repair and improve = renovate
• very old = centuries-old
• use for a new purpose = repurpose / convert into
• the edge of a city = the outskirts

⚠️ Bẫy: renovate (cải tạo, sửa sang) ≠ restore (phục hồi về nguyên trạng cũ) ≠ rebuild (xây lại). Ba từ này hay bị dùng lẫn lộn.

👉 Lưu bài lại để ôn trước khi luyện Reading!""",
 comment="""✅ ĐÁP ÁN
1. A – skyscrapers
2. B – demolish
3. C – renovate
4. B – centuries-old
5. A – architecture
6. C – repurpose
7. A – the outskirts
8. B – a heritage site""",
 tags="#TuVungIELTS #IELTSReading"),

# ---------------- T2 06/09 – Ngữ pháp: although / even though / even if ----------------
post("2027-09-06", "although-even-though-even-if", "grammar", "navy",
 "Although, even though, even if, though: dùng sao cho đúng sắc thái",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="⚖️",
       title="even though\nhay **even if**?\nkhác nhau ở đâu?",
       sub="4 điểm về câu phức nhượng bộ – từ lỗi “although… but” đến “though” cuối câu.",
       tags=["Writing Task 2", "Speaking"]),
  dict(type="compare", pill="① ALTHOUGH  •  ② EVEN THOUGH",
       heading="Mặc dù… **(sự thật)**",
       rows=[
        dict(label="① Although … , KHÔNG thêm “but”",
             bad="Although the museum is small, but it is worth visiting.",
             good="Although the museum is small, **it is** well worth visiting.",
             note="Câu chỉ cần MỘT từ nối: although hoặc but, không dùng cả hai."),
        dict(label="② Even though = although, nhưng nhấn mạnh hơn",
             bad="Even it rained all day, thousands of people came to the festival.",
             good="**Even though** it rained all day, thousands of people came.",
             note="“Even” đứng một mình không nối được hai mệnh đề."),
       ]),
  dict(type="compare", pill="③ EVEN IF  •  ④ THOUGH CUỐI CÂU",
       heading="Cho dù… **(giả định)** & cách nói tự nhiên",
       rows=[
        dict(label="③ Even if = cho dù (chưa chắc xảy ra)",
             bad="I'll finish this model ship tonight even though it takes me until 2 a.m.",
             good="I'll finish this model ship tonight **even if** it takes me until 2 a.m.",
             note="Chưa biết có mất đến 2 giờ sáng không → giả định → even if."),
        dict(label="④ “though” cuối câu (văn nói)",
             bad="The tour was expensive. It was worth it, although.",
             good="The tour was expensive. It was worth it, **though**.",
             note="Chỉ “though” đứng được cuối câu; although thì không."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chọn đáp án đúng",
       qs=[dict(q="______ the old cinema was renovated, few people go there.", opts=["Although", "Even if", "Despite"]),
           dict(q="The volunteers worked all weekend ______ nobody paid them.", opts=["even if", "even though", "despite"]),
           dict(q="I'm going to finish this puzzle ______ I have to stay up late.", opts=["even if", "although", "even"]),
           dict(q="The exhibition was quite short. I enjoyed it, ______.", opts=["although", "even though", "though"])],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⚖️ EVEN THOUGH HAY EVEN IF? 4 ĐIỂM VỀ CÂU PHỨC NHƯỢNG BỘ

Câu nhượng bộ (Mặc dù… / Cho dù…) giúp bài Writing và Speaking có lập luận cân bằng hơn – nhưng cũng là chỗ rất dễ sai.

① Although … → KHÔNG thêm “but”
❌ Although the museum is small, but…
✅ Although the museum is small, it is well worth visiting.

② Even though = although nhưng nhấn mạnh hơn. “Even” đứng một mình KHÔNG nối câu được.

③ Even if = cho dù (giả định, chưa chắc xảy ra)
→ even though: điều đó là SỰ THẬT
→ even if: điều đó CÓ THỂ xảy ra hoặc không

④ “though” đứng được ở cuối câu trong văn nói: It was worth it, though.

💡 Mẹo phân biệt nhanh: thay bằng “mặc dù (thực tế là)” → even though; thay bằng “cho dù (có)” → even if.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài để ôn lại!""",
 comment="""✅ ĐÁP ÁN
1. A – Although (Despite + danh từ/V-ing, không + mệnh đề)
2. B – even though (sự thật: thực tế không ai trả tiền)
3. A – even if (giả định: có thể phải thức khuya)
4. C – though (đứng cuối câu)""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 07/09 – Từ vựng: Volunteering & charity ----------------
post("2027-09-07", "tu-vung-volunteering-charity", "vocab", "mint",
 "6 cụm từ chủ đề Volunteering & Charity cho Writing Task 2 và Speaking",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="💛",
       title="Chủ đề **Charity**\n6 cụm từ Band 7\nngoài “help people”",
       sub="Nói về tình nguyện và từ thiện bằng collocation chuẩn, kèm câu ví dụ IELTS.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Làm **tình nguyện**", items=[
       dict(w="volunteer one's time", pos="(v phrase)", vi="dành thời gian làm tình nguyện",
            col=["volunteer their time at …"],
            ex="Many students **volunteer their time** at animal shelters in summer."),
       dict(w="community service", pos="(n)", vi="hoạt động phục vụ cộng đồng",
            col=["do community service"],
            ex="Some schools make **community service** part of the curriculum."),
       dict(w="rewarding", pos="(adj)", vi="đáng làm, mang lại cảm giác ý nghĩa",
            col=["a rewarding experience"],
            ex="Teaching at a village school was **the most rewarding experience** of my summer."),
  ]),
  dict(type="vocab", heading="Làm **từ thiện**", items=[
       dict(w="charitable donations", pos="(n)", vi="khoản quyên góp từ thiện",
            col=["make charitable donations"],
            ex="Tax benefits may encourage people to **make charitable donations**."),
       dict(w="raise funds for", pos="(v phrase)", vi="gây quỹ cho",
            col=["raise funds for flood victims"],
            ex="The students held a concert to **raise funds for** flood victims."),
       dict(w="those in need", pos="(n)", vi="những người gặp khó khăn",
            col=["support those in need"],
            ex="Food banks provide vital support to **those in need**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="volunteer their time • raise funds for • rewarding • those in need",
       qs=["The club sold handmade cards to ______ a local hospital.",
           "Some retired teachers ______ to tutor children from poor families.",
           "Charities must ensure that donations actually reach ______.",
           "Many volunteers say that helping others is incredibly ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💛 CHỦ ĐỀ VOLUNTEERING & CHARITY: 6 CỤM TỪ BAND 7 NGOÀI “HELP PEOPLE”

Tình nguyện, từ thiện là chủ đề quen thuộc của Writing Task 2 (có nên bắt buộc học sinh làm tình nguyện?) và Speaking Part 3.

Làm tình nguyện:
• volunteer one's time (at …) – dành thời gian làm tình nguyện
• do community service – tham gia hoạt động phục vụ cộng đồng
• a rewarding experience – trải nghiệm đáng giá, ý nghĩa

Làm từ thiện:
• make charitable donations – quyên góp từ thiện
• raise funds for … – gây quỹ cho …
• support those in need – hỗ trợ những người khó khăn

⚠️ Lỗi hay gặp: “poor people” lặp đi lặp lại. Thay bằng “those in need”, “disadvantaged families”, “low-income households” tuỳ ngữ cảnh.

👉 Lưu bài lại và làm 4 câu ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. raise funds for
2. volunteer their time
3. those in need
4. rewarding""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 08/09 – Cách làm: đọc đề Task 2, bắt từ khoá giới hạn ----------------
post("2027-09-08", "task2-tu-khoa-gioi-han-de-bai", "skill", "sky",
 "Writing Task 2: đọc đề và bắt đúng từ khoá giới hạn để không lạc đề",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🔍",
       title="Task 2: viết hay\nmà vẫn **lạc đề**?\nvì bỏ sót 1 từ",
       sub="4 bước đọc đề như Band 8: bắt đúng từ khoá giới hạn trước khi viết thesis.",
       tags=["Writing Task 2", "Task Response"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Đọc đề theo thứ tự này",
       items=[
        dict(t="Gạch chân chủ đề chung", d="historic buildings, start-ups, volunteering…"),
        dict(t="Khoanh từ khoá GIỚI HẠN", d="đối tượng, nơi chốn, mức độ, so sánh: only, rather than, at a young age…"),
        dict(t="Xác định đề hỏi gì", d="To what extent…? / Do the advantages outweigh…? / hai câu hỏi riêng"),
        dict(t="Viết thesis trả lời ĐÚNG phạm vi đó", d="đọc lại thesis: đã nhắc đến các từ khoá giới hạn chưa?"),
       ]),
  dict(type="compare", heading="Thesis **lạc đề** vs **đúng đề**",
       rows=[
        dict(label="Đề: The government, rather than private businesses, should fund the restoration of old buildings.",
             bad="Old buildings are important, so they should be restored.",
             good="Although businesses can help, **the main responsibility should lie with the government**.",
             note="Đề hỏi AI chi tiền, không hỏi có nên phục dựng hay không."),
        dict(label="Đề: Advantages and disadvantages of starting a business at a young age.",
             bad="Starting a business has many advantages and disadvantages.",
             good="Starting a business **in your early twenties** brings energy but also **inexperience**.",
             note="Thiếu “at a young age” → bài dễ thành bàn về khởi nghiệp nói chung."),
       ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Tìm từ khoá giới hạn",
       instr="Mỗi đề có 2 từ / cụm giới hạn – bạn tìm ra không?",
       qs=["Volunteering should be compulsory for all university students.",
           "Physical hobbies are more beneficial than creative ones.",
           "Developing countries should spend money on new housing rather than old buildings.",
           "Young people today know less about history than previous generations."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔍 WRITING TASK 2: VIẾT HAY MÀ VẪN LẠC ĐỀ VÌ BỎ SÓT 1 TỪ

Rất nhiều bài Task 2 có từ vựng tốt, ngữ pháp ổn nhưng Task Response vẫn thấp – vì người viết trả lời một câu hỏi RỘNG hơn đề bài.

4 bước đọc đề:
1️⃣ Gạch chân chủ đề chung
2️⃣ Khoanh từ khoá GIỚI HẠN: đối tượng (university students), nơi chốn (developing countries), so sánh (rather than, more … than), mức độ (only, all)
3️⃣ Xác định đề hỏi gì: To what extent…? Advantages outweigh…? Hai câu hỏi?
4️⃣ Viết thesis trả lời đúng phạm vi đó

Ví dụ: đề “The government, rather than private businesses, should fund…” → đề hỏi AI nên chi tiền. Viết “Old buildings should be restored” là trả lời chưa đúng trọng tâm.

⚠️ Bẫy lớn nhất: cụm “rather than” và “more … than”. Đề yêu cầu SO SÁNH thì cả bài phải so sánh.

👉 Tìm 2 từ khoá giới hạn trong mỗi đề ở ảnh cuối rồi comment nhé!""",
 comment="""✅ ĐÁP ÁN (gợi ý)
1. compulsory • all university students
2. physical hobbies • more beneficial than creative ones (đề yêu cầu so sánh)
3. developing countries • new housing rather than old buildings
4. young people today • less … than previous generations""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 09/09 – Bài mẫu Speaking Part 1: Free time ----------------
post("2027-09-09", "speaking-part1-free-time", "speaking", "grape",
 "Bài mẫu Speaking Part 1: Free time",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🛋️",
       title="Part 1:\n**Free time**\ntrả lời tự nhiên",
       sub="4 câu hỏi Part 1 hay gặp + câu trả lời mẫu dễ học, tô sẵn cụm từ đáng nhớ.",
       tags=["Speaking Part 1", "Hobbies"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: What do you usually do in your free time?__",
              "To be honest, I usually just **chill out** at home – I watch cooking videos or read comics. At weekends, though, I often **catch up with** my friends at a café near my school.",
              "__Q: Do you prefer spending free time alone or with others?__",
              "**It depends on my mood**, really. After a long day at school, I **need some time to myself**. But on Saturdays, I'd rather go out with friends because it's more fun."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Did you have any hobbies when you were a child?__",
              "Yes, I was **crazy about** drawing. I used to **fill whole notebooks with** cartoon characters, and my mum still keeps some of them.",
              "__Q: Is there a new hobby you'd like to try?__",
              "I'd love to **have a go at** pottery. It looks really relaxing, and it would be nice to make something **with my own hands**."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho chủ đề Hobbies & Free time",
       items=[
        dict(t="chill out", d="thư giãn, nghỉ ngơi (văn nói)"),
        dict(t="catch up with sb", d="gặp lại, trò chuyện cập nhật tin tức với ai"),
        dict(t="It depends on my mood / need some time to myself", d="tuỳ tâm trạng / cần thời gian cho riêng mình"),
        dict(t="be crazy about sth", d="rất mê cái gì"),
        dict(t="have a go at sth", d="thử làm việc gì (lần đầu)"),
       ]),
 ],
 caption="""🛋️ BÀI MẪU SPEAKING PART 1: FREE TIME

“What do you do in your free time?” – câu hỏi tưởng dễ nhưng nhiều bạn chỉ trả lời “I watch TV and play games” rồi dừng.

4 câu hỏi mẫu:
• What do you usually do in your free time?
• Do you prefer spending free time alone or with others?
• Did you have any hobbies when you were a child?
• Is there a new hobby you'd like to try?

Công thức trả lời Part 1: trả lời thẳng → thêm 1 chi tiết cụ thể → thêm 1 lý do hoặc ví dụ. 2–3 câu là vừa.

Cụm từ đáng “mượn”: chill out • catch up with friends • It depends on my mood • need some time to myself • be crazy about • have a go at

⚠️ Lỗi hay gặp: “I'd rather to go out” → sau “would rather” dùng động từ nguyên mẫu: I'd rather go out.

👉 Bạn muốn thử sở thích mới nào? Trả lời câu 4 bằng 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Gợi ý luyện tập: trả lời câu “Do you think people have enough free time nowadays?” và dùng ít nhất 2 cụm trong bài (ví dụ: chill out, need some time to myself).""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T6 10/09 – Cách làm Speaking Part 3: câu hỏi Why ----------------
post("2027-09-10", "speaking-part3-cau-hoi-why", "skill", "sky",
 "Speaking Part 3: trả lời câu hỏi “Why…?” đủ ý mà không lan man (chủ đề từ thiện)",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🗣️",
       title="Part 3: “Why…?”\ntrả lời **đủ ý**\nmà không lan man",
       sub="Khung 4 bước cho câu hỏi “Why do people…?” + câu trả lời mẫu chủ đề từ thiện.",
       tags=["Speaking Part 3", "Charity"]),
  dict(type="list", pill="🧭 KHUNG 4 BƯỚC", heading="Trả lời câu hỏi “Why…?”",
       items=[
        dict(t="Mở đầu: báo trước số ý", d="I think there are a couple of reasons."),
        dict(t="Lý do 1 + giải thích", d="The most obvious one is … – when people …, they …"),
        dict(t="Lý do 2 + ví dụ cụ thể", d="Another reason is … For instance, …"),
        dict(t="Chốt lại một câu", d="So overall, it's a mix of … and …"),
       ]),
  dict(type="text", heading="Câu trả lời mẫu", fs=26, label="🎙️ Q: Why do some people donate money to charity?",
       paras=["I think there are a couple of reasons. **The most obvious one is** empathy – when people see news about floods or sick children, they **feel compelled to help**, even if they can only give a little.",
              "**Another reason is** that giving **makes people feel good about themselves**. For instance, my aunt donates to an animal shelter every month, and she says it **gives her a sense of purpose**.",
              "**So overall**, it's a mix of compassion and personal satisfaction."]),
  dict(type="list", pill="⚠️ BẪY HAY GẶP", heading="4 lỗi khiến Part 3 bị “hụt”",
       items=[
        dict(t="Trả lời 1 câu rồi dừng", d="“Because they are kind.” → chưa có giải thích, ví dụ"),
        dict(t="Kể chuyện cá nhân quá dài", d="Part 3 hỏi về MỌI NGƯỜI; ví dụ cá nhân chỉ 1–2 câu"),
        dict(t="Lặp “because” liên tục", d="thay bằng: The most obvious one is… / Another reason is…"),
        dict(t="Học thuộc câu mở bài dài", d="giám khảo nhận ra ngay – nói ngắn, tự nhiên là đủ"),
       ]),
 ],
 caption="""🗣️ SPEAKING PART 3: TRẢ LỜI CÂU HỎI “WHY…?” ĐỦ Ý MÀ KHÔNG LAN MAN

Part 3 thường hỏi “Why do people…?”. Nhiều bạn chỉ trả lời 1 câu, hoặc ngược lại, kể chuyện mãi không dừng. Thử khung 4 bước:

1️⃣ Mở đầu: I think there are a couple of reasons.
2️⃣ Lý do 1 + giải thích: The most obvious one is…
3️⃣ Lý do 2 + ví dụ: Another reason is… For instance, …
4️⃣ Chốt: So overall, it's a mix of … and …

Ví dụ với câu hỏi “Why do some people donate money to charity?”:
→ empathy (thấy tin lũ lụt, trẻ em bị bệnh) + cảm giác có ích (ví dụ người dì quyên góp hằng tháng)

Cụm từ hay trong câu trả lời mẫu: feel compelled to help • make people feel good about themselves • give sb a sense of purpose

⚠️ Bẫy: Part 3 hỏi về con người, xã hội nói chung. Ví dụ cá nhân chỉ nên 1–2 câu để minh hoạ.

👉 Áp dụng khung 4 bước cho câu “Why do young people volunteer?” và comment câu trả lời của bạn nhé!""",
 comment="""💡 Gợi ý trả lời “Why do young people volunteer?”:
“I'd say there are two main reasons. The most obvious one is that volunteering lets them meet new people and make friends outside school. Another reason is practical – many universities and employers value volunteer experience, so it can strengthen a CV. So overall, it's partly social and partly about their future.”""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T7 11/09 – Bài mẫu Task 1 Bar chart ----------------
post("2027-09-11", "task1-bar-hoat-dong-giai-tri", "task1", "sky",
 "Bài mẫu Writing Task 1 Bar chart: tỉ lệ người trưởng thành tham gia 5 hoạt động giải trí",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="📊",
       title="Bar chart:\n**Hoạt động giải trí**\n2005 vs 2025",
       sub="Overview cho bar chart 2 năm: tìm hạng mục đứng đầu và thay đổi lớn nhất.",
       tags=["Writing Task 1", "Bar chart"]),
  dict(type="chart", heading="Đề bài", kind="bar",
       title="Adults taking part in five leisure activities, 2005 and 2025 (%)",
       labels=["Reading", "Gardening", "Gaming", "Hiking", "Crafts"],
       series=[dict(name="2005", vals=[52, 30, 12, 18, 15]), dict(name="2025", vals=[38, 34, 35, 27, 16])],
       unit="%", max=60, source="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo"),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, reading remained the most popular activity **despite being the only one to decline**, while gaming saw **by far the biggest increase**.",
              "In 2005, just over half of adults (52%) read for pleasure, **far ahead of** any other activity. By 2025, this figure had dropped to 38%. **In contrast**, the proportion of adults who played video games **almost tripled**, climbing from 12% to 35% and **narrowing the gap with** reading to just three percentage points."]),
  dict(type="list", pill="📌 CỤM TỪ HAY", heading="Dùng lại cho bar chart so sánh 2 năm",
       items=[
        dict(t="despite being the only one to decline", d="dù là hạng mục duy nhất giảm"),
        dict(t="by far the biggest increase", d="mức tăng lớn nhất, bỏ xa phần còn lại"),
        dict(t="far ahead of …", d="bỏ xa …"),
        dict(t="almost triple", d="tăng gần gấp ba"),
        dict(t="narrow the gap with …", d="thu hẹp khoảng cách với …"),
       ]),
 ],
 caption="""📊 BÀI MẪU WRITING TASK 1 – BAR CHART: HOẠT ĐỘNG GIẢI TRÍ 2005 VS 2025

Đề: Biểu đồ cột thể hiện tỉ lệ người trưởng thành tham gia 5 hoạt động giải trí năm 2005 và 2025. (Số liệu minh hoạ)

Cách viết overview: tìm 2 điểm nổi bật nhất.
→ Reading vẫn phổ biến nhất dù là hạng mục DUY NHẤT giảm; Gaming tăng mạnh nhất.

Body 1: so sánh hai hạng mục “đối lập” – Reading (giảm từ 52% xuống 38%) và Gaming (tăng gần gấp ba, từ 12% lên 35%).

⚠️ Lỗi hay gặp: viết “Reading decreased 14%”. Từ 52% xuống 38% là giảm 14 PERCENTAGE POINTS, và thứ giảm là TỈ LỆ người đọc sách: “The proportion of adults who read for pleasure fell…”

Cụm từ dùng lại được:
• despite being the only one to decline
• by far the biggest increase
• far ahead of …
• almost triple
• narrow the gap with …

👉 Thử viết Body 2 (Gardening, Hiking, Crafts) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“The remaining activities all became slightly more popular. The figure for hiking rose from 18% to 27%, while gardening saw a smaller increase, from 30% to 34%. Crafts remained almost unchanged, at 15% in 2005 and 16% in 2025.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 12/09 – Thử thách word form History & Architecture ----------------
post("2027-09-12", "thu-thach-word-form-lich-su-kien-truc", "quiz", "ink",
 "Thử thách 8 câu: word form chủ đề History & Architecture",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="📜",
       title="8 câu word form\n**History & Buildings**\nbạn đúng mấy câu?",
       sub="Biết từ gốc nhưng chia sai dạng – lỗi rất hay gặp ở bài Writing band 5.5–6.",
       tags=["Writing", "Word form"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chia **dạng đúng** của từ trong ngoặc",
       qs=["Hoi An is famous for its well-preserved ______. (architect)",
           "The city is investing in the ______ of old temples. (preserve)",
           "Our teacher told us many interesting ______ facts. (history)",
           "The ______ of the new stadium took four years. (construct)"]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["She is a ______ who studies ancient Vietnam. (history)",
           "The bridge is an ______ example of French engineering. (impress)",
           "Local people are very ______ of their cultural heritage. (pride)",
           "The ______ of the old market upset many residents. (destroy)"],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 HỌ TỪ CẦN NHỚ", heading="Học cả “gia đình” của từ",
       cols=["Động từ / danh từ", "Các dạng khác"],
       rows=[["architect (kiến trúc sư)", "architecture • architectural"],
             ["preserve", "preservation • well-preserved"],
             ["history", "historian • historical • historic"],
             ["construct", "construction • constructive"],
             ["destroy", "destruction • destructive"]]),
 ],
 caption="""📜 THỬ THÁCH CUỐI TUẦN: 8 CÂU WORD FORM CHỦ ĐỀ HISTORY & ARCHITECTURE

Bạn biết từ “preserve”, nhưng khi cần danh từ lại viết “the preserve of old temples”? Đây là lỗi word form – rất phổ biến ở band 5.5–6 và kéo điểm Lexical Resource xuống.

Luật chơi: chia dạng đúng của từ trong ngoặc. Làm xong comment số câu bạn đúng nhé!

Họ từ cần nhớ:
• architect → architecture (n) → architectural (adj)
• preserve → preservation (n) → well-preserved (adj)
• history → historian (người) → historical / historic (adj)
• construct → construction (n)
• destroy → destruction (n) → destructive (adj)

💡 Mẹo: nhìn từ ĐỨNG TRƯỚC chỗ trống. Sau “the” / “its” → danh từ; sau “a / an” + trước danh từ → tính từ; sau “are very” → tính từ.

⚠️ Bẫy: architect là NGƯỜI (kiến trúc sư); ngành / phong cách kiến trúc là architecture.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. architecture
2. preservation
3. historical
4. construction
5. historian
6. impressive
7. proud
8. destruction""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 13/09 – Ngữ pháp: nhấn mạnh với do/does/did ----------------
post("2027-09-13", "nhan-manh-do-does-did", "grammar", "navy",
 "Nhấn mạnh với do/does/did: dùng đúng dạng, đúng chỗ như Band 8",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="💥",
       title="I **do** love it!\nNhấn mạnh với\ndo / does / did",
       sub="Cách người bản xứ nhấn mạnh trong Speaking & Writing – và 4 lỗi band 6.5 vẫn mắc.",
       tags=["Speaking Part 3", "Writing Task 2"]),
  dict(type="compare", pill="① DẠNG ĐỘNG TỪ  •  ② KHÔNG DÙNG VỚI BE / MODAL",
       heading="Dùng **đúng dạng**",
       rows=[
        dict(label="① do / does / did + V nguyên mẫu",
             bad="The authorities did recognised the value of the old quarter.",
             good="The authorities **did recognise** the value of the old quarter.",
             note="Thì / ngôi đã nằm ở do/does/did → động từ chính giữ nguyên mẫu."),
        dict(label="② Với be / modal: KHÔNG thêm do",
             bad="Virtual tours do can attract younger visitors.",
             good="Virtual tours **can indeed** attract younger visitors.",
             note="Với be / can / will… → nhấn mạnh bằng indeed, certainly hoặc ngữ điệu."),
       ]),
  dict(type="compare", pill="③ ĐÚNG CHỖ  •  ④ “WHAT I DO KNOW…”",
       heading="Dùng **đúng chỗ**",
       rows=[
        dict(label="③ Chỉ nhấn khi có TƯƠNG PHẢN, không lạm dụng",
             bad="Museums do educate children, and they do attract tourists, and they do create jobs.",
             good="Museums may seem old-fashioned, but they **do** attract a surprising number of teenagers.",
             note="“do” nổi bật nhất khi đi ngược với điều người nghe nghĩ."),
        dict(label="④ Khi không chắc chắn (Part 3)",
             bad="I don't know about that. I know old buildings attract tourists.",
             good="I'm not sure about the figures, but **what I do know is that** old buildings attract tourists.",
             note="Câu ❌ không sai ngữ pháp nhưng cụt và kém tự nhiên."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Viết lại có **do / does / did** nhấn mạnh",
       instr="Thêm do/does/did vào chỗ cần nhấn mạnh.",
       qs=["I don't play chess often, but I enjoy it when I play.",
           "People say teenagers ignore the past, but many of them care about their heritage.",
           "She said she would come to the exhibition, and she came – an hour late!",
           "Old buildings are expensive to maintain, but they attract a lot of tourists."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💥 “I DO LOVE IT!” – NHẤN MẠNH VỚI DO / DOES / DID

Người bản xứ rất hay dùng do/does/did trong câu khẳng định để nhấn mạnh, đặc biệt khi muốn phản bác hoặc đính chính: “People think I never read, but I DO read – mostly history books.”

Dùng đúng dạng:
① do / does / did + V NGUYÊN MẪU: did recognise (không phải “did recognised”)
② Với be / modal → không thêm do: “can indeed attract”, không viết “do can attract”

Dùng đúng chỗ:
③ Nhấn khi có TƯƠNG PHẢN: “Museums may seem old-fashioned, but they do attract…”
④ Khi chưa chắc trong Part 3: “I'm not sure about the figures, but what I do know is that…”

⚠️ Lỗi tinh tế: dùng “do” ở mọi câu cho “mạnh”. Nhấn mạnh tràn lan = không còn gì được nhấn mạnh.

💡 Trong Speaking, nhớ NHẤN GIỌNG vào “do / does / did” thì câu mới có tác dụng.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. I don't play chess often, but I do enjoy it when I play.
2. …, but many of them do care about their heritage.
3. …, and she did come – an hour late!
4. …, but they do attract a lot of tourists.""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 14/09 – Từ vựng: Hobbies & free time ----------------
post("2027-09-14", "tu-vung-hobbies-free-time", "vocab", "mint",
 "6 cụm từ chủ đề Hobbies & Free time dùng ngay cho Speaking Part 1–2",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🧶",
       title="Chủ đề **Hobbies**\n6 cụm từ dễ dùng\nngoài “I like…”",
       sub="Bắt đầu, duy trì và lợi ích của sở thích – kèm câu ví dụ cho Speaking.",
       tags=["Speaking Part 1", "Speaking Part 2"]),
  dict(type="vocab", heading="Bắt đầu & **duy trì** sở thích", items=[
       dict(w="take up", pos="(phr v)", vi="bắt đầu (một sở thích, môn mới)",
            col=["take up painting", "take up a new hobby"],
            ex="I **took up** painting last year to relax after school."),
       dict(w="dabble in", pos="(phr v)", vi="làm thử cho vui, không chuyên",
            col=["dabble in photography"],
            ex="I **dabble in** photography, but I'm far from an expert."),
       dict(w="stick with", pos="(phr v)", vi="kiên trì theo đuổi",
            col=["stick with a hobby"],
            ex="It's hard to **stick with** a hobby when you're busy with exams."),
  ]),
  dict(type="vocab", heading="Lợi ích của **sở thích**", items=[
       dict(w="take my mind off", pos="(phrase)", vi="giúp tôi tạm quên (điều lo lắng)",
            col=["take my mind off exams"],
            ex="Gardening helps my mum **take her mind off** work."),
       dict(w="let off steam", pos="(idiom)", vi="xả hơi, giải toả căng thẳng",
            col=["a good way to let off steam"],
            ex="Playing football is a good way to **let off steam** after exams."),
       dict(w="recharge my batteries", pos="(idiom)", vi="nạp lại năng lượng",
            col=["need to recharge my batteries"],
            ex="A weekend hike helps me **recharge my batteries**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="took up • stick with • take my mind off • let off steam",
       qs=["Before a big test, I play the piano to ______ my exams.",
           "My cousin ______ photography when she got her first phone.",
           "Playing the drums helps me ______ after a long week.",
           "If you really want to play the piano well, you have to ______ it."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧶 CHỦ ĐỀ HOBBIES: 6 CỤM TỪ DỄ DÙNG NGOÀI “I LIKE…”

Hobbies & Free time là chủ đề gần như chắc chắn gặp ở Speaking Part 1. Thay vì lặp “I like… I like…”, thử 6 cụm này:

Bắt đầu & duy trì:
• take up (painting / a new hobby) – bắt đầu một sở thích
• dabble in … – làm thử cho vui, không chuyên
• stick with … – kiên trì theo đuổi

Lợi ích:
• take my mind off … – giúp tạm quên điều lo lắng
• let off steam – xả hơi, giải toả căng thẳng
• recharge my batteries – nạp lại năng lượng

🏮 Trung thu sắp đến – cùng em nhỏ làm đèn lồng cũng là một cách “take your mind off” bài vở đấy!

⚠️ Lỗi hay gặp: “I take up painting every day.” → “take up” là BẮT ĐẦU một sở thích, thường dùng ở quá khứ: I took up painting last year.

👉 Lưu bài lại và làm 4 câu ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. take my mind off
2. took up
3. let off steam
4. stick with""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 15/09 – Nâng band câu: học lịch sử ----------------
post("2027-09-15", "nang-band-cau-hoc-lich-su", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 về việc học môn Lịch sử",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="📚",
       title="Môn Lịch sử\nBand 5.5 → Band 7.5\nkhác nhau ở đâu?",
       sub="Hai ý quen thuộc về việc học lịch sử – xem câu được nâng cấp qua từng bậc.",
       tags=["Writing Task 2", "History"]),
  dict(type="ladder", heading="Ý 1: Học sinh thấy Lịch sử **nhàm chán**",
       steps=[
        dict(band="5.5", text="Many students think history is boring because they must learn many dates.", why="đúng, nhưng “learn many dates” đơn giản"),
        dict(band="6.5", text="Many students find history boring because lessons often focus on memorising dates.", why="find sth + adj; focus on memorising"),
        dict(band="7.5", text="History is often seen as a dull subject, largely because lessons **place too much emphasis on** memorising dates **rather than** exploring why events happened.", why="collocation + so sánh rõ hai cách dạy"),
       ]),
  dict(type="ladder", heading="Ý 2: Nên học qua **tham quan thực tế**",
       steps=[
        dict(band="5.5", text="Schools should take students to museums so they can learn history better.", why="ý đúng, từ còn chung"),
        dict(band="6.5", text="Schools should organise trips to museums and historical sites so that students learn more effectively.", why="organise trips; historical sites"),
        dict(band="7.5", text="Field trips to museums and historical sites can **bring history to life**, **making lessons far more memorable** than reading a textbook.", why="cụm hình ảnh + V-ing nêu kết quả"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước tự nâng band một câu",
       items=[
        dict(t="Thay động từ đơn giản bằng collocation", d="focus on → place too much emphasis on"),
        dict(t="Thêm phép so sánh để ý sắc hơn", d="… rather than exploring why events happened"),
        dict(t="Nối kết quả bằng V-ing", d="…, making lessons far more memorable than…"),
        dict(t="Thử: nâng câu “Learning history is useful for young people.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""📚 MÔN LỊCH SỬ: CÙNG MỘT Ý, VÌ SAO NGƯỜI NÀY 5.5, NGƯỜI KIA 7.5?

Đề Task 2 về việc dạy và học lịch sử ở trường không hiếm. Câu Band 5.5 và Band 7.5 dưới đây cùng một ý – khác nhau ở 3 điểm:

1️⃣ Collocation chính xác hơn
“focus on” → “place too much emphasis on”

2️⃣ So sánh để ý sắc hơn
“… memorising dates rather than exploring why events happened”

3️⃣ Nối thêm kết quả bằng V-ing
“…, making lessons far more memorable than reading a textbook.”

💡 Cụm “bring history to life” (làm lịch sử trở nên sống động) dùng được cho cả Speaking Part 3 lẫn Writing.

⚠️ Lỗi hay gặp: “Students feel history boring.” → phải là “find history boring” (find + sth + adj).

✍️ Thử thách: nâng câu “Learning history is useful for young people.” lên Band 7 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 7+:
“Studying history helps young people understand how past decisions shaped the society they live in today, enabling them to think more critically about current issues.”
→ Cụ thể “useful” ở chỗ nào (understand how past decisions shaped…) + kết quả (enabling them to…).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 16/09 – Cụm từ: khởi nghiệp ----------------
post("2027-09-16", "cum-tu-khoi-nghiep-kinh-doanh", "phrase", "grape",
 "6 cụm từ tự nhiên khi nói về khởi nghiệp và kinh doanh",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🏪",
       title="Nói về **khởi nghiệp**\nnhư người bản xứ\nkhông chỉ “open shop”",
       sub="6 cụm từ khẩu ngữ hay gặp khi kể về ước mơ kinh doanh, một quán nhỏ, một dự án.",
       tags=["Speaking Part 2 & 3", "Business"]),
  dict(type="vocab", heading="Khi **bắt đầu**", items=[
       dict(w="take the plunge", pos="(idiom)", vi="liều quyết định làm (sau thời gian đắn đo)",
            col=["finally take the plunge"],
            ex="After years of planning, my cousin **took the plunge** and opened a bakery."),
       dict(w="be my own boss", pos="(phrase)", vi="tự làm chủ",
            col=["dream of being your own boss"],
            ex="Many young people dream of **being their own boss**."),
       dict(w="get sth off the ground", pos="(idiom)", vi="khởi động, đưa (dự án) vào hoạt động",
            col=["get the project off the ground"],
            ex="It took us six months to **get the project off the ground**."),
  ]),
  dict(type="vocab", heading="Khi nói về **thành – bại**", items=[
       dict(w="a gap in the market", pos="(n)", vi="khoảng trống thị trường (nhu cầu chưa ai đáp ứng)",
            col=["spot a gap in the market"],
            ex="She **spotted a gap in the market** for healthy school snacks."),
       dict(w="break even", pos="(phr v)", vi="hoà vốn",
            col=["finally break even"],
            ex="The shop finally **broke even** after its first year."),
       dict(w="go bust", pos="(phrase)", vi="phá sản (văn nói)",
            col=["go bust within a year"],
            ex="Several restaurants on my street **went bust** last year."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="took the plunge • a gap in the market • break even • go bust",
       qs=["If sales don't improve soon, the company could ______.",
           "There's ______ for affordable English tutoring in rural areas.",
           "He ______ and quit his office job to start a café.",
           "We need to sell 500 T-shirts just to ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏪 NÓI VỀ KHỞI NGHIỆP NHƯ NGƯỜI BẢN XỨ – KHÔNG CHỈ “OPEN SHOP”

Đề Speaking như “Describe a business you would like to start” hay “Describe a person who runs a small business” sẽ dễ hơn nhiều với 6 cụm này.

Khi bắt đầu:
• take the plunge – liều quyết định làm
• be my own boss – tự làm chủ
• get sth off the ground – khởi động, đưa vào hoạt động

Khi nói về thành – bại:
• spot a gap in the market – nhìn ra khoảng trống thị trường
• break even – hoà vốn
• go bust – phá sản

⚠️ Lỗi hay gặp: “I want to make a business.” → nói “start a business” hoặc “set up a business”. Với cửa hàng, quán cụ thể thì dùng “open”: open a café / a shop.

💡 go bust, take the plunge là cụm khẩu ngữ – hợp Speaking. Trong Writing, dùng “go bankrupt”, “start a business”.

👉 Nếu được tự kinh doanh, bạn sẽ làm gì? Trả lời 1–2 câu có “a gap in the market” dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. go bust
2. a gap in the market
3. took the plunge
4. break even""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 17/09 – Bài mẫu Writing Task 2: tình nguyện bắt buộc ----------------
post("2027-09-17", "bai-mau-task2-tinh-nguyen-bat-buoc", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree/Disagree: có nên bắt buộc học sinh làm công việc cộng đồng",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🙌",
       title="Có nên bắt buộc\nhọc sinh làm\n**việc cộng đồng?**",
       sub="Đề tự soạn dạng Agree/Disagree + dàn ý + đoạn thân bài mẫu tô sẵn cụm từ.",
       tags=["Writing Task 2", "Volunteering"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people believe that secondary school students should be required to do unpaid community work as part of their studies. To what extent do you agree or disagree?__",
              "**Quan điểm:** đồng ý phần lớn, nhưng thời lượng cần hợp lý.",
              "**Body 1:** lợi ích – hiểu thực tế xã hội, rèn sự đồng cảm, kỹ năng mềm.",
              "**Body 2:** lưu ý – không lấn át thời gian học; cho học sinh chọn hoạt động."]),
  dict(type="text", heading="Thân bài 1 – **Lợi ích**", fs=27, label="✍️ SAMPLE (Body 1)",
       paras=["**The main benefit of** compulsory community work **is that** it **exposes teenagers to** realities they rarely see in the classroom. Helping at a care home or cleaning up a local beach, for instance, can **teach them empathy** and **a sense of responsibility towards** their community.",
              "**What is more**, such experience builds practical skills like teamwork and communication, **which employers increasingly value**."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Agree / Disagree",
       items=[
        dict(t="The main benefit of … is that …", d="mở đoạn lợi ích rõ ràng"),
        dict(t="expose sb to realities they rarely see", d="cho ai tiếp xúc với thực tế ít khi thấy"),
        dict(t="teach sb empathy", d="dạy ai biết đồng cảm"),
        dict(t="a sense of responsibility towards …", d="tinh thần trách nhiệm với …"),
        dict(t="…, which employers increasingly value", d="điều mà nhà tuyển dụng ngày càng coi trọng"),
       ]),
 ],
 caption="""🙌 BÀI MẪU WRITING TASK 2: CÓ NÊN BẮT BUỘC HỌC SINH LÀM CÔNG VIỆC CỘNG ĐỒNG?

Đề (tự soạn): Some people believe that secondary school students should be required to do unpaid community work as part of their studies. To what extent do you agree or disagree?

Dàn ý:
• Quan điểm: đồng ý phần lớn, nhưng thời lượng cần hợp lý
• Body 1 – Lợi ích: hiểu thực tế xã hội, rèn sự đồng cảm, kỹ năng mềm
• Body 2 – Lưu ý: không lấn át giờ học; cho học sinh tự chọn hoạt động

Điểm hay của đoạn thân bài mẫu:
• Câu chủ đề rõ: The main benefit of … is that …
• Ví dụ cụ thể: helping at a care home, cleaning up a local beach
• Cụm đắt: expose teenagers to realities, teach them empathy, a sense of responsibility towards…

⚠️ Lỗi hay gặp với dạng “To what extent…”: lập trường thay đổi giữa bài (mở bài đồng ý, kết bài lại phản đối). Giữ một quan điểm nhất quán từ đầu đến cuối.

👉 Thử viết câu chủ đề cho Body 2 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 2:
“That said, such schemes should be designed carefully. If community work takes up too many hours, it may put extra pressure on students who are already preparing for important exams, so schools should keep the commitment reasonable and let students choose activities that genuinely interest them.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 18/09 – Bài mẫu Writing Task 2: phá dỡ công trình cũ ----------------
post("2027-09-18", "bai-mau-task2-pha-do-cong-trinh-cu", "writing", "cream",
 "Bài mẫu Writing Task 2 Discuss both views: phá dỡ công trình cũ để xây mới hay bảo tồn",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🏗️",
       title="Phá công trình cũ\nđể xây mới hay\n**bảo tồn?**",
       sub="Đề tự soạn dạng Discuss both views + đoạn thân bài Band 8 chủ đề Architecture.",
       tags=["Writing Task 2", "Architecture"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=26, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__In many cities, old buildings are being demolished to make way for modern developments. Some people think this is a necessary part of progress, while others believe these buildings should be preserved. Discuss both views and give your opinion.__",
              "**Body 1:** phá dỡ – cần đất cho nhà ở, hạ tầng; công trình cũ tốn kém, kém an toàn.",
              "**Body 2 (quan điểm của người viết):** bảo tồn – giữ bản sắc thành phố; có thể cải tạo, tái sử dụng."]),
  dict(type="text", heading="Thân bài 2 – **Bảo tồn**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["Those who **advocate preservation** argue that historic buildings **give a city its character**. A street of colonial villas or traditional shophouses tells a story that no glass tower can, and once demolished, such heritage **is lost for good**.",
              "Moreover, these buildings are often **an economic asset in their own right**: carefully restored, they can **be repurposed as** cafés, galleries or boutique hotels, attracting tourists who might otherwise **pass the city by**."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Architecture & Heritage",
       items=[
        dict(t="advocate preservation", d="ủng hộ việc bảo tồn"),
        dict(t="give a city its character", d="tạo nên bản sắc, nét riêng của thành phố"),
        dict(t="be lost for good", d="mất đi vĩnh viễn"),
        dict(t="an asset in its own right", d="bản thân nó đã là một tài sản"),
        dict(t="be repurposed as … / pass sth by", d="được chuyển đổi thành … / bỏ qua, không ghé"),
       ]),
 ],
 caption="""🏗️ BÀI MẪU WRITING TASK 2: PHÁ CÔNG TRÌNH CŨ ĐỂ XÂY MỚI HAY BẢO TỒN?

Đề (tự soạn): In many cities, old buildings are being demolished to make way for modern developments. Some people think this is a necessary part of progress, while others believe these buildings should be preserved. Discuss both views and give your opinion.

Dàn ý:
• Body 1 – Phá dỡ: cần đất cho nhà ở, hạ tầng; công trình cũ tốn kém, kém an toàn
• Body 2 – Bảo tồn (quan điểm người viết): giữ bản sắc; cải tạo và tái sử dụng được

Điểm “Band 8” của đoạn thân bài mẫu:
• Lập luận không chỉ dừng ở cảm xúc (“old buildings are beautiful”) mà còn có góc nhìn KINH TẾ: an economic asset in their own right
• Ví dụ gần gũi: biệt thự Pháp cổ, nhà phố truyền thống, chuyển đổi thành quán cà phê, phòng tranh
• Cụm đắt: give a city its character, be lost for good, be repurposed as…

⚠️ Lỗi hay gặp với dạng Discuss both views: chỉ viết kỹ quan điểm mình ủng hộ, quan điểm kia lướt qua 1–2 câu. Cả hai đoạn cần được phát triển đầy đủ.

👉 Thử viết câu chủ đề cho Body 1 (quan điểm phá dỡ) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 1:
“On the one hand, supporters of redevelopment point out that rapidly growing cities need land for housing, schools and transport. Many older buildings are also costly to maintain and may fail to meet modern safety standards, so replacing them can seem the more practical option.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 19/09 – Thử thách giới từ Volunteering ----------------
post("2027-09-19", "thu-thach-gioi-tu-tinh-nguyen", "quiz", "ink",
 "Thử thách 8 câu: điền giới từ chủ đề Volunteering & Charity",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu giới từ\nchủ đề **tình nguyện**\nbạn đúng mấy câu?",
       sub="at, for, to, in, on… – điền đúng giới từ là đã tránh được lỗi rất cơ bản.",
       tags=["Speaking", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Điền **giới từ** đúng",
       qs=["Many students volunteer ______ local hospitals.",
           "We raised money ______ children with heart disease.",
           "She donated her old books ______ a village school.",
           "Would you like to take part ______ our charity run?"]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["Thank you ______ your generous donation!",
           "The project depends ______ volunteers to keep going.",
           "I'm interested ______ joining a beach clean-up.",
           "Our class collected 200 kilos ______ rubbish from the beach."],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="Cụm giới từ hay dùng",
       cols=["Cụm từ", "Ví dụ"],
       rows=[["volunteer at + nơi chốn", "volunteer at a shelter"],
             ["raise money for + ai / việc gì", "raise money for flood victims"],
             ["donate sth to sb", "donate books to a school"],
             ["take part in", "take part in a charity run"],
             ["depend on", "depend on volunteers"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU GIỚI TỪ CHỦ ĐỀ TÌNH NGUYỆN

Giới từ là lỗi nhỏ nhưng rất dễ mắc khi nói và viết về tình nguyện, từ thiện: “donate for a school”, “take part on an event”, “depend in volunteers”…

Luật chơi: điền 1 giới từ vào mỗi chỗ trống. Làm xong comment số câu bạn đúng nhé!

Cụm giới từ cần nhớ:
• volunteer at + nơi chốn (a hospital, a shelter)
• raise money for + ai / việc gì
• donate sth to sb
• take part in …
• depend on …
• be interested in + V-ing

⚠️ Lỗi hay gặp: “donate the school some books”. Với “donate”, KHÔNG đặt người nhận ngay sau động từ. Phải nói: donate some books TO the school.

👉 Lưu bài lại để ôn nhé!""",
 comment="""✅ ĐÁP ÁN
1. at
2. for
3. to
4. in
5. for
6. on
7. in
8. of""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T2 20/09 – Ngữ pháp: should / ought to / had better ----------------
post("2027-09-20", "should-ought-to-had-better", "grammar", "navy",
 "Should, ought to, had better: đúng dạng và đúng văn phong",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🧭",
       title="should to?\nhad better to?\n**Khuyên sao cho đúng**",
       sub="4 lỗi hay gặp với động từ khuyết thiếu khuyên bảo – cả Speaking lẫn Writing.",
       tags=["Speaking", "Writing Task 2"]),
  dict(type="compare", pill="① SHOULD  •  ② OUGHT TO",
       heading="Sau should **không có “to”**, sau ought **phải có “to”**",
       rows=[
        dict(label="① should + V nguyên mẫu",
             bad="Beginners should to start with simple projects.",
             good="Beginners **should start** with simple projects.",
             note="should, must, can, will… + V nguyên mẫu, không “to”."),
        dict(label="② ought to + V (phủ định: ought not to)",
             bad="Tourists ought respect local customs.",
             good="Tourists **ought to respect** local customs.",
             note="ought to ≈ should, hơi trang trọng hơn một chút."),
       ]),
  dict(type="compare", pill="③ HAD BETTER  •  ④ VĂN PHONG TASK 2",
       heading="had better = **cảnh báo**, không phải lời khuyên chung",
       rows=[
        dict(label="③ had better + V (phủ định: had better not)",
             bad="You'd better not to leave your bag here.",
             good="You**'d better not leave** your bag here, or someone might take it.",
             note="Dùng khi có hậu quả xấu nếu không làm theo."),
        dict(label="④ Task 2: tránh “had better”",
             bad="Governments had better provide more support for charities.",
             good="Governments **should** provide more support for charities.",
             note="had better mang sắc thái ra lệnh, doạ → không hợp văn học thuật."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Mỗi câu có **1 lỗi** – sửa lại",
       instr="Câu 4: lỗi văn phong trong Writing Task 2.",
       qs=["Students should to volunteer at least once a year.",
           "You'd better not to forget your passport.",
           "We ought leave now if we want to catch the train.",
           "Schools had better teach students how to manage money."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧭 “SHOULD TO”? “HAD BETTER TO”? KHUYÊN SAO CHO ĐÚNG

Should, ought to, had better đều dùng để khuyên – nhưng mỗi từ có dạng và sắc thái riêng.

① should + V nguyên mẫu (KHÔNG “to”)
❌ should to start → ✅ should start

② ought to + V (BẮT BUỘC có “to”)
❌ ought respect → ✅ ought to respect

③ had better + V = cảnh báo, kèm hậu quả
✅ You'd better not leave your bag here, or someone might take it.
(phủ định: had better NOT + V)

④ Writing Task 2 → dùng should / ought to, tránh had better
❌ Governments had better provide…
✅ Governments should provide…

⚠️ Lỗi hay gặp: viết “You had better” để nói về quá khứ. Thực ra “had better” nói về hiện tại hoặc tương lai, dù có chữ “had”.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài để ôn lại!""",
 comment="""✅ ĐÁP ÁN
1. Students should volunteer at least once a year. (bỏ “to”)
2. You'd better not forget your passport. (bỏ “to”)
3. We ought to leave now… (thêm “to”)
4. Schools should teach students how to manage money. (Task 2 → should / ought to)""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 21/09 – Từ vựng: Architecture & buildings ----------------
post("2027-09-21", "tu-vung-architecture-buildings", "vocab", "mint",
 "6 cụm từ chủ đề Architecture & Buildings cho Speaking và Writing",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🏙️",
       title="Chủ đề **Buildings**\n6 cụm từ Band 7\nngoài “tall” và “nice”",
       sub="Miêu tả công trình và xu hướng kiến trúc – collocation kèm câu ví dụ IELTS.",
       tags=["Speaking Part 2 & 3", "Writing Task 2"]),
  dict(type="vocab", heading="Miêu tả **công trình**", items=[
       dict(w="an iconic landmark", pos="(n)", vi="công trình biểu tượng",
            col=["become an iconic landmark"],
            ex="The new bridge has quickly become **an iconic landmark** of the city."),
       dict(w="dominate the skyline", pos="(v phrase)", vi="nổi bật, áp đảo đường chân trời",
            col=["glass towers dominate the skyline"],
            ex="Glass skyscrapers now **dominate the skyline** of many Asian cities."),
       dict(w="an eyesore", pos="(n)", vi="thứ chướng mắt",
            col=["be considered an eyesore"],
            ex="Many residents consider the half-finished tower **an eyesore**."),
  ]),
  dict(type="vocab", heading="Xu hướng **kiến trúc**", items=[
       dict(w="sustainable design", pos="(n)", vi="thiết kế bền vững",
            col=["promote sustainable design"],
            ex="**Sustainable design**, such as green roofs, can cut energy bills."),
       dict(w="high-rise", pos="(adj)", vi="cao tầng",
            col=["high-rise apartments"],
            ex="**High-rise** apartments allow cities to house more people on less land."),
       dict(w="blend in with", pos="(phr v)", vi="hài hoà với (xung quanh)",
            col=["blend in with the surroundings"],
            ex="New buildings in the old quarter should **blend in with** their surroundings."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="landmark • eyesore • blend in with • high-rise",
       qs=["Ben Thanh Market is a well-known ______ in Ho Chi Minh City.",
           "The abandoned car park has become an ______ in the town centre.",
           "The hotel was painted green to ______ the forest around it.",
           "More and more families are moving into ______ apartments."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏙️ CHỦ ĐỀ ARCHITECTURE & BUILDINGS: 6 CỤM TỪ BAND 7 NGOÀI “TALL” VÀ “NICE”

Speaking Part 2 (“Describe a building you like”) và Task 2 về quy hoạch đô thị đều cần từ vựng miêu tả công trình. Đây là 6 cụm dùng được ngay:

Miêu tả công trình:
• an iconic landmark – công trình biểu tượng
• dominate the skyline – nổi bật trên đường chân trời
• an eyesore – thứ chướng mắt

Xu hướng kiến trúc:
• sustainable design – thiết kế bền vững
• high-rise apartments – chung cư cao tầng
• blend in with the surroundings – hài hoà với cảnh quan xung quanh

⚠️ Lỗi hay gặp: “highly buildings”. Nói “tall buildings”, “high-rise buildings” hoặc “skyscrapers”.

💡 “Skyline” là đường nét các toà nhà in trên nền trời. “The city's skyline has changed dramatically” là câu rất hợp cho Part 3.

👉 Lưu bài lại và làm 4 câu ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. landmark
2. eyesore
3. blend in with
4. high-rise""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 22/09 – Lỗi sai: cặp từ dễ nhầm History & Architecture ----------------
post("2027-09-22", "loi-historic-historical-classic-classical", "mistake", "lemon",
 "4 lỗi dùng từ khi nói về lịch sử, công trình: historic/historical, classic/classical…",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="🏺",
       title="historic hay\n**historical**?\n4 lỗi dễ nhầm",
       sub="Khi nói về lịch sử và công trình cổ, band 6 vẫn hay nhầm 4 điểm này.",
       tags=["Writing", "Speaking"]),
  dict(type="compare", heading="Cặp tính từ **dễ nhầm**",
       rows=[
        dict(label="① historic ≠ historical",
             bad="The first moon landing was a historical event.",
             good="The first moon landing was a **historic** event.",
             note="historic = có ý nghĩa lịch sử lớn; historical = thuộc về lịch sử (historical novels)."),
        dict(label="② classic ≠ classical",
             bad="The town hall is a fine example of classic architecture.",
             good="The town hall is a fine example of **classical** architecture.",
             note="classical music / architecture; classic = kinh điển (a classic film)."),
       ]),
  dict(type="compare", heading="Tuổi & thời điểm **xây dựng**",
       rows=[
        dict(label="③ Số + năm tuổi làm tính từ",
             bad="We stayed in a 100-years-old house.",
             good="We stayed in a **100-year-old** house.",
             note="Đứng trước danh từ: có gạch nối, “year” KHÔNG thêm s."),
        dict(label="④ built in ≠ has stood since",
             bad="The temple was built since 1070.",
             good="The temple was **built in** 1070. / It **has stood since** 1070.",
             note="built + in (mốc quá khứ); since đi với hiện tại hoàn thành."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Ghi nhớ trong 10 giây",
       cols=["Dùng", "Ví dụ"],
       rows=[["historic = quan trọng, đi vào lịch sử", "a historic moment"],
             ["historical = liên quan đến quá khứ", "historical records"],
             ["classical = cổ điển (âm nhạc, kiến trúc)", "classical architecture"],
             ["N-year-old + danh từ", "a 300-year-old pagoda"],
             ["has stood since + mốc thời gian", "has stood since 1070"]]),
 ],
 caption="""🏺 HISTORIC HAY HISTORICAL? 4 LỖI DỄ NHẦM KHI NÓI VỀ LỊCH SỬ & CÔNG TRÌNH

Những lỗi này không làm người nghe hiểu sai hoàn toàn, nhưng lặp lại nhiều lần sẽ khiến Lexical Resource khó vượt band 6.

① historic ≠ historical
• historic = có ý nghĩa lịch sử lớn: a historic event / moment
• historical = thuộc về lịch sử, quá khứ: historical novels / records

② classic ≠ classical
• classical architecture / music – cổ điển
• a classic film – kinh điển, tiêu biểu

③ a 100-year-old house (KHÔNG phải “100-years-old”)

④ The temple was built IN 1070. / It has stood SINCE 1070.

💡 Mẹo nhớ: historIC – “Important Ceremony”, những khoảnh khắc quan trọng đi vào lịch sử 😄

👉 Lưu bài lại và tự soát lại bài Writing gần nhất của bạn nhé!""",
 comment="""💡 Thử sức nhanh: câu nào ĐÚNG?
a) Historians study historical records.
b) This is a 50-years-old bridge.
c) The museum was opened since 2010.
→ Chỉ câu a đúng (historical records = tư liệu lịch sử). Sửa: b) a 50-YEAR-OLD bridge. c) The museum opened IN 2010 / has been open SINCE 2010.""",
 tags="#LoiSaiIELTS #IELTSWriting"),

# ---------------- T5 23/09 – Bài mẫu Speaking Part 3: quá khứ & gia đình ----------------
post("2027-09-23", "speaking-part3-lich-su-gia-dinh", "speaking", "grape",
 "Bài mẫu Speaking Part 3: History & the past – lịch sử gia đình, ký ức, truyền thống",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="⏳",
       title="Part 3:\n**The past & family**\ntrả lời như Band 8",
       sub="4 câu hỏi Part 3 về lịch sử gia đình, ký ức, truyền thống – có quan điểm và sắc thái.",
       tags=["Speaking Part 3", "History"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Why do some people want to learn about their family history?__",
              "I think it gives them **a sense of where they come from**. Knowing that your great-grandparents survived real hardship can be quite grounding, and it often **puts your own problems into perspective**.",
              "__Q: Are young people less interested in the past than older generations?__",
              "**I'd hesitate to say that.** They may not read history books, but many **are drawn to** the past through films, games and podcasts. **If anything**, they just engage with it differently."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: How has technology changed the way we preserve memories?__",
              "It's **a mixed blessing**. We take thousands of photos, but they're scattered across phones and cloud accounts, so ironically, many may **be lost to time** more easily than a printed album.",
              "__Q: Should old family traditions be kept even if they seem outdated?__",
              "**Up to a point.** Traditions that bring families together are well worth keeping, but those that **place an unfair burden on** certain members should **evolve with the times**."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho Part 3 nhiều chủ đề",
       items=[
        dict(t="a sense of where they come from", d="hiểu được cội nguồn của mình"),
        dict(t="put sth into perspective", d="giúp nhìn nhận (vấn đề) đúng mức hơn"),
        dict(t="I'd hesitate to say that. / If anything, …", d="tôi không chắc là vậy / thậm chí ngược lại, …"),
        dict(t="a mixed blessing / be lost to time", d="vừa có lợi vừa có hại / bị thời gian xoá nhoà"),
        dict(t="Up to a point. / evolve with the times", d="đúng ở một mức độ nào đó / thay đổi theo thời đại"),
       ]),
 ],
 caption="""⏳ BÀI MẪU SPEAKING PART 3: THE PAST & FAMILY HISTORY

Part 3 là phần phân biệt rõ band 6 và band 7–8: giám khảo muốn nghe bạn đưa quan điểm CÓ SẮC THÁI, không chỉ “Yes, I think so”.

4 câu hỏi mẫu:
• Why do some people want to learn about their family history?
• Are young people less interested in the past than older generations?
• How has technology changed the way we preserve memories?
• Should old family traditions be kept even if they seem outdated?

Điểm “Band 8” trong câu trả lời:
• Không đồng ý hoàn toàn mà có giới hạn: I'd hesitate to say that. / Up to a point.
• Đảo chiều lập luận tinh tế: If anything, they just engage with it differently.
• Cụm đắt: put sth into perspective, a mixed blessing, be lost to time, evolve with the times

⚠️ Lỗi hay gặp: trả lời Part 3 bằng chuyện cá nhân dài dòng. Part 3 hỏi về XU HƯỚNG, XÃ HỘI – ví dụ cá nhân chỉ để minh hoạ.

👉 Chọn 1 câu hỏi và trả lời bằng 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""📝 Thử tập nói: trả lời câu “Is it important for children to learn about their grandparents' lives?” và dùng ít nhất 2 cụm trong bài (gợi ý: a sense of where they come from, put sth into perspective).""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T6 24/09 – Cách làm Listening: nghe số & đánh vần ----------------
post("2027-09-24", "listening-nghe-so-va-danh-van", "skill", "sky",
 "Listening Part 1: nghe số và đánh vần không sai – bài luyện đăng ký câu lạc bộ",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🔢",
       title="Listening Part 1:\n**Số & đánh vần**\nnghe sao cho chuẩn?",
       sub="13 hay 30? G hay J? 4 mẹo nghe số và chữ cái + bài luyện đăng ký câu lạc bộ.",
       tags=["Listening", "Hobbies"]),
  dict(type="list", pill="🧭 4 MẸO", heading="Nghe số & chữ cái **không nhầm**",
       items=[
        dict(t="13 hay 30? Nghe TRỌNG ÂM", d="thirTEEN nhấn âm cuối • THIRty nhấn âm đầu"),
        dict(t="“double” và “oh” trong số điện thoại", d="double four = 44 • “oh” = số 0"),
        dict(t="Chữ cái dễ nhầm khi đánh vần", d="A – E – I • G – J • B – V: ghi ngay khi nghe"),
        dict(t="Cẩn thận thông tin bị sửa lại", d="“Sorry, I mean…” → đáp án là thông tin SAU"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn hội thoại", fs=26, label="🎧 TRANSCRIPT (tự viết)",
       paras=["__Woman:__ Welcome to the chess club! Can I take your surname?",
              "__Man:__ Sure. It's Giang – G-I-A-N-G.",
              "__Woman:__ And your phone number?",
              "__Man:__ Oh-nine-one-three, double four, seven, five-oh-six.",
              "__Woman:__ Great. Our first session is on the 13th – sorry, I mean the 30th of September."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Hoàn thành form",
       instr="Write ONE WORD AND/OR A NUMBER for each answer.",
       qs=["Surname: ______",
           "Phone number: 0913 ______",
           "First session: ______ September",
           "Club: ______ club"],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔢 LISTENING PART 1: NGHE SỐ & ĐÁNH VẦN KHÔNG SAI

Tên riêng, số điện thoại, ngày tháng… thường xuất hiện ở Listening Part 1. Đây là phần “dễ ăn điểm”, nhưng chỉ cần nhầm một chữ cái hay một con số là mất điểm.

4 mẹo cần nhớ:
1️⃣ 13 hay 30? Nghe TRỌNG ÂM: thirTEEN (nhấn cuối) – THIRty (nhấn đầu). Tương tự 14/40, 15/50…
2️⃣ Số điện thoại: “double four” = 44, “oh” = số 0
3️⃣ Chữ cái dễ nhầm: A – E – I, G – J, B – V → nghe đến đâu ghi đến đó
4️⃣ Thông tin bị sửa lại: “Sorry, I mean…” → lấy thông tin SAU

⚠️ Bẫy: viết sai chính tả tên riêng thì câu đó bị tính sai, dù bạn nghe đúng.

💡 Luyện mỗi ngày 5 phút: nhờ bạn đọc ngẫu nhiên số điện thoại, tên, ngày tháng rồi chép lại.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. Giang (G, không phải J)
2. 447506 (double four = 44, “oh” = 0)
3. 30 / 30th (13th đã được sửa lại: “sorry, I mean the 30th”)
4. chess""",
 tags="#IELTSListening #MeoIELTS"),

# ---------------- T7 25/09 – Bài mẫu Task 1 Pie charts ----------------
post("2027-09-25", "task1-pie-chi-tieu-to-chuc-tu-thien", "task1", "sky",
 "Bài mẫu Writing Task 1 Pie charts: cách một tổ chức từ thiện phân bổ chi tiêu 2015 và 2025",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🥧",
       title="Pie charts:\n**Chi tiêu từ thiện**\n2015 vs 2025",
       sub="Viết overview cho 2 biểu đồ tròn + cách dùng phân số “ba phần tư”, “một phần ba”.",
       tags=["Writing Task 1", "Pie chart"]),
  dict(type="table", pill="ĐỀ BÀI – 2 PIE CHARTS", heading="How a charity spent its donations",
       cols=["Category", "2015", "2025"],
       rows=[["Direct aid to families", "65%", "74%"],
             ["Fundraising", "15%", "12%"],
             ["Administration", "12%", "8%"],
             ["Awareness campaigns", "8%", "6%"]],
       tip="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, direct aid **remained by far the largest category** of spending in both years and grew even further, while the proportions for all other categories **declined**.",
              "In 2015, direct aid to families **accounted for the lion's share of** total spending, at 65%. A decade later, this share **had risen to nearly three-quarters** (74%). **Meanwhile**, administration costs **fell by a third**, from 12% to 8%."]),
  dict(type="list", pill="📌 CỤM TỪ HAY", heading="Mô tả tỉ lệ cho pie chart",
       items=[
        dict(t="remain by far the largest category", d="vẫn là hạng mục lớn nhất, bỏ xa phần còn lại"),
        dict(t="account for the lion's share of …", d="chiếm phần lớn nhất"),
        dict(t="rise to nearly three-quarters", d="tăng lên gần 3/4"),
        dict(t="fall by a third", d="giảm một phần ba (12% → 8%)"),
        dict(t="a decade later", d="mười năm sau"),
       ]),
 ],
 caption="""🥧 BÀI MẪU WRITING TASK 1 – PIE CHARTS: CHI TIÊU CỦA MỘT TỔ CHỨC TỪ THIỆN

Đề: Hai biểu đồ tròn thể hiện cách một tổ chức từ thiện phân bổ tiền quyên góp năm 2015 và 2025. (Số liệu minh hoạ)

Cách viết overview cho 2 pie charts: tìm hạng mục LỚN NHẤT và XU HƯỚNG CHUNG.
→ Hỗ trợ trực tiếp cho gia đình chiếm phần lớn nhất ở cả hai năm và còn tăng; các hạng mục khác đều giảm.

Body 1: hạng mục lớn nhất (65% → 74%) + hạng mục giảm đáng chú ý (administration 12% → 8%).

Dùng phân số cho tự nhiên:
• 74% ≈ nearly three-quarters
• 12% → 8% = fall by a third
• phần lớn nhất = the lion's share

⚠️ Lỗi hay gặp: “Administration fell by 4%.” Từ 12% xuống 8% là giảm 4 PERCENTAGE POINTS (tức giảm một phần ba so với ban đầu), không phải giảm 4%.

👉 Thử viết Body 2 (Fundraising và Awareness campaigns) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“The share of spending on fundraising also decreased, from 15% to 12%, while awareness campaigns, the smallest category in both years, fell slightly from 8% to 6%.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 26/09 – Thử thách tổng ôn ngữ pháp ----------------
post("2027-09-26", "thu-thach-tong-on-ngu-phap-thang-9", "quiz", "ink",
 "Thử thách 8 câu: tổng ôn 5 điểm ngữ pháp (rút gọn trạng ngữ, trật tự tính từ, although, do nhấn mạnh, should)",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🧠",
       title="8 câu tổng ôn\n**ngữ pháp**\nbạn nhớ mấy câu?",
       sub="Ôn nhanh 5 điểm ngữ pháp vừa học: rút gọn, trật tự tính từ, although, do, should.",
       tags=["Writing", "Speaking"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn đáp án **đúng**",
       qs=[dict(q="______ walking around the old town, we found a tiny bookshop.", opts=["During", "While", "Meanwhile"]),
           dict(q="She bought a ______ bag for her trip.", opts=["leather small brown", "brown small leather", "small brown leather"]),
           dict(q="______ it was raining heavily, the festival went ahead.", opts=["Although", "Even if", "Despite"]),
           dict(q="You ______ book early, or there won't be any seats left.", opts=["'d better", "'d better to", "ought"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Mỗi câu có **1 lỗi** – sửa lại 🔥",
       qs=["I don't sing well, but I do enjoys karaoke.",
           "Although the café is small, but it is always busy.",
           "After finish the course, I received a certificate.",
           "Students ought study history in more creative ways."],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 điểm ngữ pháp vừa ôn",
       cols=["Điểm", "Nhớ nhanh"],
       rows=[["Rút gọn trạng ngữ", "While / After + V-ing (cùng chủ ngữ)"],
             ["Trật tự tính từ", "kích thước → màu → chất liệu"],
             ["Although", "không đi cùng “but”"],
             ["do / does / did", "+ V nguyên mẫu"],
             ["Khuyên bảo", "should V • ought to V • had better V"]]),
 ],
 caption="""🧠 THỬ THÁCH CUỐI TUẦN: 8 CÂU TỔNG ÔN NGỮ PHÁP

Mấy tuần qua mình đã cùng ôn 5 điểm ngữ pháp. Cùng kiểm tra xem bạn nhớ được bao nhiêu nhé!

Luật chơi:
• Câu 1–4: chọn đáp án đúng A / B / C
• Câu 5–8: mỗi câu có 1 lỗi – tìm và sửa

5 điểm cần nhớ:
• Rút gọn mệnh đề trạng ngữ: While / After + V-ing (khi hai vế cùng chủ ngữ)
• Trật tự tính từ: kích thước → màu sắc → chất liệu (a small brown leather bag)
• Although + mệnh đề, KHÔNG thêm “but”
• Nhấn mạnh: do / does / did + V nguyên mẫu
• should + V • ought TO + V • had better + V

⚠️ Lỗi hay gặp nhất trong thử thách này: “After finish…”. After là giới từ → After finishing.

👉 Comment số câu bạn làm đúng – và điểm ngữ pháp nào bạn muốn ôn tiếp nhé!""",
 comment="""✅ ĐÁP ÁN
1. B – While walking around the old town…
2. C – a small brown leather bag
3. A – Although it was raining heavily…
4. A – You'd better book early…
5. …but I do enjoy karaoke. (do + V nguyên mẫu)
6. Although the café is small, it is always busy. (bỏ “but”)
7. After finishing the course, I received a certificate.
8. Students ought to study history… (thêm “to”)""",
 tags="#NguPhapIELTS #IELTSWriting"),
]
