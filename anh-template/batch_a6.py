"""Batch a6 – 35 bài ảnh Fanpage 14/06 – 18/07/2027."""
from kit_anh import post, pdf_post

POSTS = [
# ---------------- T2 14/06 – Ngữ pháp: suggest / recommend / insist ----------------
post("2027-06-14", "suggest-recommend-insist", "grammar", "navy",
 "suggest / recommend / insist: theo sau là V-ing hay mệnh đề that?",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="💬",
       title="suggest to go?\n**suggest going**\nhay suggest that…?",
       sub="suggest, recommend, insist – 4 quy tắc với V-ing và mệnh đề that, dùng ngay cho Writing.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="compare", pill="① + V-ING  •  ② + THAT + V NGUYÊN THỂ",
       heading="suggest / recommend: **không dùng “to V”**",
       rows=[
        dict(label="① suggest / recommend + V-ing",
             bad="Teachers recommend to take short breaks during revision.",
             good="Teachers recommend **taking** short breaks during revision.",
             note="Không nói “suggest to V” hay “recommend to V”."),
        dict(label="② suggest + that + S + V nguyên thể",
             bad="My tutor suggested me to practise speaking every day.",
             good="My tutor suggested **that I practise** speaking every day.",
             note="suggest KHÔNG đi với “sb to V”. Sau that: V nguyên thể hoặc should + V."),
       ]),
  dict(type="compare", pill="③ INSIST ON  •  ④ INSIST THAT",
       heading="insist: **on + V-ing** hoặc **that + mệnh đề**",
       rows=[
        dict(label="③ insist on + V-ing: nhất quyết làm gì",
             bad="My dad insisted to drive me to the exam centre.",
             good="My dad insisted **on driving** me to the exam centre.",
             note="insist + giới từ on → động từ theo sau ở dạng V-ing."),
        dict(label="④ insist that + S + (should) V",
             bad="The school insists students to switch off their phones.",
             good="The school insists **that students switch off** their phones.",
             note="Không có cấu trúc “insist sb to V”."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Sửa lỗi sai trong mỗi câu",
       instr="Mỗi câu có 1 lỗi với suggest / recommend / insist.",
       qs=["I suggest to revise with a friend before the exam.",
           "Doctors recommend to drink plenty of water in hot weather.",
           "She insisted to pay for everyone's lunch.",
           "The examiner suggested us to read the questions carefully."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💬 “SUGGEST TO GO” – LỖI NHỎ MÀ RẤT DỄ MẤT ĐIỂM

Mùa thi đến, thầy cô và bố mẹ “suggest” đủ điều 😄 Nhưng khi tự viết câu với suggest, recommend, insist, rất nhiều bạn lại dùng “to V” – và đó là lỗi.

4 quy tắc cần nhớ:
① suggest / recommend + V-ing
→ Teachers recommend taking short breaks during revision.
② suggest + that + S + V nguyên thể (hoặc should + V)
→ My tutor suggested that I practise speaking every day.
③ insist on + V-ing
→ My dad insisted on driving me to the exam centre.
④ insist that + S + (should) V
→ The school insists that students switch off their phones.

⚠️ Lỗi hay gặp nhất: “suggest sb to V” và “insist sb to V” – hai cấu trúc này KHÔNG tồn tại.

💡 Trong Writing Task 2, “It is often suggested that…” là cách mở ý rất tự nhiên khi nêu giải pháp.

👉 Sửa 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài để ôn!""",
 comment="""✅ ĐÁP ÁN
1. I suggest revising with a friend… (hoặc: I suggest that you revise with a friend…)
2. Doctors recommend drinking plenty of water…
3. She insisted on paying for everyone's lunch.
4. The examiner suggested that we (should) read the questions carefully.""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 15/06 – Từ vựng: Books & Reading ----------------
post("2027-06-15", "tu-vung-books-reading-band-8", "vocab", "mint",
 "6 cụm từ chủ đề Books & Reading Band 8",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="📚",
       title="Chủ đề **Reading**\n6 cụm từ Band 8\nngoài “read books”",
       sub="Sắc thái, collocation và câu ví dụ – dùng cho Speaking Part 3 và Writing Task 2.",
       tags=["Speaking Part 3", "Writing Task 2"]),
  dict(type="vocab", heading="Thói quen & **trải nghiệm đọc**", items=[
       dict(w="a voracious reader", pos="(n phr)", vi="người đọc “ngấu nghiến”, đọc rất nhiều",
            col=["a voracious reader of fiction"],
            ex="As a child, I was **a voracious reader**, often finishing a novel in a single weekend."),
       dict(w="immerse yourself in", pos="(v)", vi="đắm chìm vào",
            col=["immerse yourself in a story", "be immersed in a book"],
            ex="Fiction allows us to **immerse ourselves in** lives very different from our own."),
       dict(w="dip into", pos="(phr v)", vi="đọc lướt vài phần (không đọc hết)",
            col=["dip into a book"],
            ex="I rarely read non-fiction cover to cover; I tend to **dip into** it when I need something."),
  ]),
  dict(type="vocab", heading="Đọc sách trong **thời đại số**", items=[
       dict(w="dwindling", pos="(adj)", vi="ngày càng giảm, teo dần",
            col=["dwindling attention spans", "dwindling readership"],
            ex="**Dwindling attention spans** make long novels a hard sell for many teenagers."),
       dict(w="deep reading", pos="(n)", vi="đọc sâu – đọc chậm, suy ngẫm",
            col=["foster deep reading"],
            ex="Schools could **foster deep reading** by setting aside quiet reading time every day."),
       dict(w="cultivate a love of reading", pos="(phrase)", vi="nuôi dưỡng niềm yêu thích đọc sách",
            col=["cultivate a love of reading in children"],
            ex="Parents who read aloud at bedtime help **cultivate a love of reading** early on."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="voracious • dip into • dwindling • cultivate",
       qs=["Short videos are often blamed for ______ attention spans among young people.",
           "My brother is a ______ reader; he gets through three books a month.",
           "Libraries can help ______ a love of reading in children from poorer families.",
           "I don't read travel guides from start to finish; I just ______ them before a trip."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""📚 CHỦ ĐỀ READING: 6 CỤM TỪ BAND 8 NGOÀI “READ BOOKS”

Books & Reading là chủ đề rất quen trong Speaking (Part 1–3) và cả Writing Task 2. Nhưng nếu chỉ có “I like reading books” hay “reading is useful” thì rất khó lên band cao.

Thói quen & trải nghiệm đọc:
• a voracious reader – người đọc rất nhiều, “ngấu nghiến”
• immerse yourself in a story – đắm chìm vào câu chuyện
• dip into a book – đọc lướt vài phần, không đọc hết

Đọc sách trong thời đại số:
• dwindling attention spans – khả năng tập trung ngày càng giảm
• foster deep reading – khuyến khích đọc sâu
• cultivate a love of reading – nuôi dưỡng niềm yêu thích đọc

💡 Phân biệt: read sth cover to cover (đọc từ đầu đến cuối) ≠ dip into sth (chỉ đọc vài phần).

👉 Bạn là “voracious reader” hay chỉ thỉnh thoảng “dip into” sách? Trả lời 1 câu tiếng Anh dưới bình luận và lưu bài lại nhé!""",
 comment="""✅ ĐÁP ÁN
1. dwindling
2. voracious
3. cultivate
4. dip into""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 16/06 – Cách làm Listening Multiple choice chọn 2 đáp án ----------------
post("2027-06-16", "listening-chon-hai-dap-an", "skill", "sky",
 "Listening Multiple choice chọn HAI đáp án: 4 bước + bài luyện câu lạc bộ âm nhạc",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🎧",
       title="Listening:\n**Choose TWO**\nchọn 2 đáp án thế nào?",
       sub="Dạng chọn HAI đáp án trong 5 phương án – 4 bước + bài luyện câu lạc bộ âm nhạc.",
       tags=["Listening", "Music"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc kỹ yêu cầu: chọn MẤY đáp án?", d="Choose TWO letters → phải chọn đủ 2, không hơn"),
        dict(t="Gạch chân từ khoá ở câu hỏi & 5 phương án", d="đoán trước người nói có thể diễn đạt lại thế nào"),
        dict(t="Nghe hết đoạn, đừng chọn ngay khi nghe thấy từ trùng", d="người nói thường nhắc cả những phương án SAI"),
        dict(t="Gạch bỏ phương án bị loại", d="chú ý “used to”, “not … this year”, “sadly” → thường là loại"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn độc thoại", fs=26, label="🎧 TRANSCRIPT (tự viết)",
       paras=["**Teacher:** This year, the music club will meet on Friday afternoons. We used to put on a concert every month, but that took up too much time, so now there'll be just one at the end of each term.",
              "Members can borrow instruments from the school – we've just bought five new keyboards. We won't be offering singing lessons this year, sadly, but a local guitarist has kindly agreed to run a free workshop in March."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Which TWO things will the club offer this year?",
       instr="Chọn HAI phương án (1–5).",
       qs=["monthly concerts",
           "instruments to borrow",
           "singing lessons",
           "a guitar workshop",
           "trips to professional concerts"]),
 ],
 caption="""🎧 LISTENING: DẠNG “CHOOSE TWO” – CHỌN 2 ĐÁP ÁN THẾ NÀO?

Ở dạng này, đề cho 5 phương án và yêu cầu chọn HAI. Khó ở chỗ: người nói thường nhắc đến gần như TẤT CẢ các phương án – nhưng chỉ hai cái là đúng.

4 bước:
1️⃣ Đọc kỹ yêu cầu: Choose TWO letters → chọn đủ 2
2️⃣ Gạch chân từ khoá ở câu hỏi và cả 5 phương án
3️⃣ Nghe hết đoạn – đừng chọn ngay khi nghe thấy một từ trùng
4️⃣ Gạch bỏ phương án bị loại trong lúc nghe

⚠️ Bẫy trong bài luyện:
• “monthly concerts” – người nói có nhắc, nhưng là việc ĐÃ TỪNG làm (used to)
• “singing lessons” – có nhắc, nhưng năm nay KHÔNG có (won't be offering… sadly)

💡 Từ nhận diện bẫy: used to, no longer, not … any more, unfortunately, sadly.

👉 Chọn 2 phương án đúng rồi comment nhé!""",
 comment="""✅ ĐÁP ÁN
2 và 4 (instruments to borrow + a guitar workshop)
→ 1 sai: concert hằng tháng là việc trước đây (used to), nay chỉ còn cuối mỗi kỳ.
→ 3 sai: năm nay không có lớp hát (won't be offering… sadly).
→ 5 sai: không được nhắc đến.""",
 tags="#IELTSListening #MeoIELTS"),

# ---------------- T5 17/06 – Bài mẫu Speaking Part 2: bài hát ý nghĩa ----------------
post("2027-06-17", "speaking-part2-bai-hat-y-nghia", "speaking", "grape",
 "Bài mẫu Speaking Part 2: Describe a song that has special meaning for you",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🎵",
       title="Part 2:\nDescribe a **song**\nthat means a lot",
       sub="Bài mẫu Band 7.5 tự nhiên + 5 cụm từ nói về âm nhạc và kỷ niệm.",
       tags=["Speaking Part 2", "Music"]),
  dict(type="cue", heading="Đề bài & cách triển khai",
       topic="Describe a song that has special meaning for you.",
       bullets=["what the song is", "when you first heard it", "how often you listen to it",
                "and explain why it has special meaning for you."],
       tip="Ý 2 dễ kéo dài nhất: kể lại khoảnh khắc đó – ở đâu, với ai, cảm giác thế nào."),
  dict(type="text", heading="Bài mẫu (rút gọn)", fs=26, label="🎙️ SAMPLE ANSWER",
       paras=["I'd like to talk about an old folk song that my dad used to play on his guitar when I was little. I don't even know who wrote it, but the melody **has stayed with me** ever since.",
              "It first **struck a chord with me** when I'd just moved to a new city for school and felt quite homesick. I heard it by chance in a café, and it instantly **brought back memories of** evenings at home.",
              "These days I **put it on** whenever I'm stressed, and it always **puts me in a good mood**. I think it's special because it's **a link to** my childhood – and to my dad."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho nhiều đề Part 2",
       items=[
        dict(t="stay with sb", d="(giai điệu, kỷ niệm) ở mãi trong tâm trí ai"),
        dict(t="strike a chord with sb", d="chạm đến cảm xúc của ai"),
        dict(t="bring back memories of …", d="gợi lại ký ức về …"),
        dict(t="put (a song) on", d="bật (bài hát, nhạc)"),
        dict(t="put sb in a good mood", d="khiến ai vui vẻ, phấn chấn"),
       ]),
 ],
 caption="""🎵 BÀI MẪU SPEAKING PART 2: DESCRIBE A SONG THAT HAS SPECIAL MEANING FOR YOU

Đề về âm nhạc (a song, a piece of music, a singer…) rất hay gặp trong Part 2. Bí quyết không nằm ở bài hát nổi tiếng – mà ở CÂU CHUYỆN gắn với nó.

Cách triển khai 4 ý:
• Bài hát gì → không cần nhớ tên tác giả, chỉ cần 1 chi tiết đặc biệt
• Nghe lần đầu khi nào → kể một khoảnh khắc cụ thể (phần giúp bạn nói đủ dài)
• Nghe thường xuyên không → gắn với thói quen hằng ngày
• Vì sao ý nghĩa → kỷ niệm, con người

5 cụm từ có thể “mượn”:
stay with sb • strike a chord with sb • bring back memories of… • put a song on • put sb in a good mood

💡 Tuần này có Ngày của Bố (20/6) – một bài hát gắn với bố là câu chuyện rất dễ kể và rất thật.

👉 Bài hát nào “strikes a chord” với bạn? Kể 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng ít nhất 2 cụm trong bài để trả lời đề “Describe a photo that brings back happy memories” (gợi ý: bring back memories of, stay with sb).""",
 tags="#IELTSSpeaking #SpeakingPart2"),

# ---------------- T6 18/06 – Reading: đoán nghĩa từ mới qua ngữ cảnh ----------------
post("2027-06-18", "reading-doan-nghia-tu-qua-ngu-canh", "skill", "sky",
 "Reading: đoán nghĩa từ mới qua ngữ cảnh – 4 manh mối + bài luyện chủ đề Ageing",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🔎",
       title="Reading gặp từ lạ?\n**Đoán nghĩa**\nqua ngữ cảnh",
       sub="Không cần tra từ điển: 4 manh mối ngay trong câu + bài luyện chủ đề dân số già.",
       tags=["Reading", "Ageing population"]),
  dict(type="list", pill="🧭 4 MANH MỐI", heading="Gặp từ lạ, làm theo thứ tự này",
       items=[
        dict(t="Xác định TỪ LOẠI của từ lạ", d="sau a / the → danh từ; sau be, seem → tính từ"),
        dict(t="Tìm lời giải thích ngay bên cạnh", d="dấu gạch ngang, dấu phẩy, “or”, “that is” thường đi kèm định nghĩa"),
        dict(t="Tìm từ đối lập hoặc ví dụ", d="unlike, but, however → nghĩa ngược; such as, for example → ví dụ"),
        dict(t="Thử thay bằng một từ đơn giản", d="câu vẫn hợp lý → bạn đã đoán đúng hướng"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn văn ngắn", fs=26, label="📖 READING (tự viết)",
       paras=["Many older people today are far from __frail__; unlike previous generations, they remain strong and active well into their seventies. Some even start a new job, a trend researchers call __unretirement__ – returning to work after officially retiring.",
              "Others, however, face __isolation__, such as living alone with few visitors. This may speed up __cognitive decline__, or a gradual loss of memory and thinking skills."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Từ in màu gần nghĩa nhất với…",
       qs=[dict(q="frail", opts=["weak and easily hurt", "rich and successful", "friendly and kind"]),
           dict(q="unretirement", opts=["retiring early", "going back to work after retiring", "losing a job"]),
           dict(q="isolation", opts=["being very busy", "moving house", "being cut off from other people"]),
           dict(q="cognitive decline", opts=["a loss of memory and thinking skills", "a fall in income", "a drop in fitness"])],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔎 READING GẶP TỪ LẠ? ĐOÁN NGHĨA QUA NGỮ CẢNH

Trong phòng thi không có từ điển – và gần như bài Reading nào cũng có vài từ bạn chưa gặp. Tin vui: người viết thường để lại “manh mối” ngay trong câu.

4 manh mối cần tìm:
1️⃣ Từ loại: đứng sau a / the → danh từ; sau be → tính từ
2️⃣ Lời giải thích ngay bên cạnh: dấu gạch ngang, “or”, “that is”
3️⃣ Từ đối lập hoặc ví dụ: unlike, however → nghĩa ngược; such as → ví dụ
4️⃣ Thử thay bằng một từ đơn giản xem câu có hợp lý không

Trong bài luyện:
• frail ↔ “unlike… strong and active” (manh mối đối lập)
• unretirement = “returning to work after officially retiring” (giải thích sau dấu gạch ngang)
• isolation → “such as living alone with few visitors” (ví dụ)

⚠️ Đừng dừng lại quá lâu ở một từ lạ: nếu từ đó không nằm trong câu hỏi, đọc tiếp – bạn vẫn hiểu được ý chính.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. A – weak and easily hurt (đối lập với “strong and active”)
2. B – going back to work after retiring (giải thích sau dấu gạch ngang)
3. C – being cut off from other people (ví dụ: living alone with few visitors)
4. A – a loss of memory and thinking skills (giải thích sau “or”)""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T7 19/06 – Task 1 Bar chart: TV & streaming ----------------
post("2027-06-19", "task1-bar-tv-streaming-theo-tuoi", "task1", "sky",
 "Bài mẫu Writing Task 1 Bar chart: giờ xem TV và streaming theo độ tuổi",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="📊",
       title="Bar chart:\n**TV hay streaming?**\ntheo từng độ tuổi",
       sub="Biểu đồ minh hoạ + bài mẫu + cụm từ so sánh hai nhóm số liệu ngược chiều.",
       tags=["Writing Task 1", "Bar chart"]),
  dict(type="chart", heading="Đề bài", kind="bar",
       title="Average hours per week spent watching live TV and streaming, by age group (2025)",
       labels=["16–24", "25–39", "40–59", "60+"],
       series=[dict(name="Live TV", vals=[4, 7, 13, 21]), dict(name="Streaming", vals=[16, 13, 8, 3])],
       unit="h", max=24, source="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo"),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, time spent on live TV **rose steadily with age**, while streaming **followed the opposite pattern**. Streaming was more popular among the two younger groups, **whereas** live TV **dominated** among people aged 40 and over.",
              "People aged 16–24 spent 16 hours a week streaming, **compared with just** 4 hours of live TV. **The gap was narrower** for 25–39-year-olds, who streamed for 13 hours and watched live TV for 7."]),
  dict(type="list", pill="📌 CỤM TỪ SO SÁNH", heading="Dùng lại cho bar chart nhiều nhóm",
       items=[
        dict(t="rise steadily with age", d="tăng dần theo độ tuổi"),
        dict(t="follow the opposite pattern", d="có xu hướng ngược lại"),
        dict(t="dominate among …", d="chiếm ưu thế trong nhóm …"),
        dict(t="compared with just …", d="so với chỉ … (nhấn mạnh con số nhỏ)"),
        dict(t="The gap was narrower for …", d="khoảng cách hẹp hơn ở nhóm …"),
       ]),
 ],
 caption="""📊 BÀI MẪU WRITING TASK 1 – BAR CHART: XEM TV HAY STREAMING?

Đề: Biểu đồ cột thể hiện số giờ trung bình mỗi tuần mà 4 nhóm tuổi dành để xem truyền hình trực tiếp và xem qua các nền tảng streaming năm 2025. (Số liệu minh hoạ)

Cách viết overview: hai nhóm số liệu đi NGƯỢC CHIỀU nhau – hãy nói đúng điều đó.
→ Tuổi càng cao, xem TV càng nhiều; streaming thì ngược lại.

Body 1: hai nhóm trẻ (streaming nhiều hơn). Body 2: hai nhóm lớn tuổi (TV nhiều hơn).

⚠️ Lỗi hay gặp: mô tả từng cột riêng lẻ (“Live TV of 16–24 was 4 hours. Streaming of 16–24 was 16 hours…”). Hãy ghép hai số liệu thành MỘT câu so sánh.

Cụm từ dùng lại được:
• rise steadily with age
• follow the opposite pattern
• dominate among …
• compared with just …
• The gap was narrower for …

👉 Thử viết Body 2 (nhóm 40–59 và 60+) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“By contrast, live TV was the main choice for older viewers. Those aged 40–59 watched 13 hours of live TV a week, compared with 8 hours of streaming, while the over-60s spent 21 hours in front of live TV but only 3 hours streaming.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 20/06 – Thử thách: idioms sách, nhạc, sân khấu ----------------
post("2027-06-20", "thu-thach-idioms-sach-nhac", "quiz", "ink",
 "Thử thách 8 câu: đoán nghĩa idioms về âm nhạc, sách và sân khấu",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="music to my ears?\n**8 idioms**\nđoán đúng mấy câu?",
       sub="Idioms về âm nhạc, sách, sân khấu – nghĩa đen và nghĩa bóng khác hẳn nhau.",
       tags=["Speaking", "Idioms"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn nghĩa đúng của **phần in đậm**",
       qs=[dict(q="He didn't revise, so he had to **face the music** when the results came out.", opts=["accept the consequences", "listen to sad songs", "give a performance"]),
           dict(q="Hearing that the test had been postponed was **music to my ears**.", opts=["very annoying news", "very welcome news", "a loud noise"]),
           dict(q="She's brilliant, but she never **blows her own trumpet**.", opts=["plays an instrument", "complains about others", "boasts about herself"]),
           dict(q="His speech **struck the right note** with the audience.", opts=["was just right", "was too emotional", "was badly timed"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="My grandfather is **an open book** – you always know what he's thinking.", opts=["very well-read", "easy to understand", "hard to talk to"]),
           dict(q="Her message seemed friendly, but if you **read between the lines**, she was upset.", opts=["understand the hidden meaning", "read it slowly", "read it twice"]),
           dict(q="Our new class monitor does everything **by the book**.", opts=["quickly and carelessly", "with help from others", "strictly following the rules"]),
           dict(q="The last head teacher was so popular that she is **a hard act to follow**.", opts=["hard to understand", "rarely seen", "difficult to match"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 idioms đáng lưu",
       cols=["Idiom", "Nghĩa"],
       rows=[["face the music", "chấp nhận hậu quả việc mình làm"],
             ["music to my ears", "tin rất đáng mừng"],
             ["blow your own trumpet", "tự khen mình"],
             ["read between the lines", "hiểu ý ẩn sau lời nói"],
             ["a hard act to follow", "người / việc khó ai sánh kịp"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 IDIOMS VỀ ÂM NHẠC, SÁCH & SÂN KHẤU

“Face the music” không phải là… đối mặt với âm nhạc 😄 Idioms có nghĩa bóng khác hẳn nghĩa đen – đoán theo từng chữ là rất dễ sai.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 idioms đáng lưu:
• face the music – chấp nhận hậu quả việc mình làm
• music to my ears – tin rất đáng mừng
• blow your own trumpet – tự khen mình
• read between the lines – hiểu ý ẩn sau lời nói
• a hard act to follow – khó ai sánh kịp

⚠️ Lưu ý: idioms hợp với Speaking (Part 1–3) khi dùng đúng ngữ cảnh và tự nhiên. Trong Writing Task 2, hạn chế idioms mang tính khẩu ngữ.

💡 Mẹo: học idiom kèm một câu ví dụ về chính cuộc sống của bạn – nhớ lâu hơn hẳn so với học nghĩa trơn.

👉 Lưu bài lại và đặt 1 câu với idiom bạn thích nhất nhé!""",
 comment="""✅ ĐÁP ÁN
1. A – accept the consequences
2. B – very welcome news
3. C – boasts about herself
4. A – was just right
5. B – easy to understand
6. A – understand the hidden meaning
7. C – strictly following the rules
8. C – difficult to match""",
 tags="#Idioms #IELTSSpeaking"),

# ---------------- T2 21/06 – Ngữ pháp: thể sai khiến ----------------
post("2027-06-21", "the-sai-khien-have-get-done", "grammar", "navy",
 "Thể sai khiến have / get something done: nói đúng khi người khác làm giúp",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="💇",
       title="I cut my hair?\n**I had my hair cut!**\nThể sai khiến",
       sub="Have / get something done – nói đúng khi người khác làm việc đó cho bạn.",
       tags=["Speaking Part 1", "Writing"]),
  dict(type="compare", pill="① HAVE + O + V3  •  ② GET + O + V3",
       heading="Việc **người khác làm** cho mình",
       rows=[
        dict(label="① have + vật + V3/ed: thuê, nhờ người làm",
             bad="I cut my hair at a salon near my school yesterday.",
             good="I **had my hair cut** at a salon near my school yesterday.",
             note="“I cut my hair” = tự tay cắt. Ra tiệm cắt → had my hair cut."),
        dict(label="② get + vật + V3/ed: thân mật hơn, hay dùng khi nói",
             bad="I need to get my phone repair before the exam.",
             good="I need to **get my phone repaired** before the exam.",
             note="Sau tân ngữ luôn là V3/ed: repaired, fixed, done."),
       ]),
  dict(type="compare", pill="③ CHIA THÌ  •  ④ CHUYỆN KHÔNG MAY",
       heading="Chia **have**, giữ nguyên V3",
       rows=[
        dict(label="③ Thì nằm ở have / get, không ở V3",
             bad="We are having our house painting next week.",
             good="We are **having our house painted** next week.",
             note="had / are having / will have / have had + vật + V3."),
        dict(label="④ have sth stolen: điều không may xảy ra với mình",
             bad="I was stolen my bike outside the library.",
             good="I **had my bike stolen** outside the library.",
             note="Không nói “I was stolen” – thứ bị lấy là chiếc xe, không phải bạn."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Viết lại câu với have + O + V3",
       instr="Bắt đầu bằng gợi ý trong ngoặc.",
       qs=["A mechanic checked my dad's car last week. (My dad had…)",
           "Someone is fixing my laptop at the moment. (I am having…)",
           "A photographer will take our class photo tomorrow. (We will have…)",
           "Someone stole my wallet on the bus. (I had…)"],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💇 “I CUT MY HAIR” HAY “I HAD MY HAIR CUT”?

Nếu bạn ra tiệm cắt tóc mà nói “I cut my hair”, người nghe sẽ hiểu là… bạn tự cầm kéo cắt 😄 Đây là lúc cần thể sai khiến – cấu trúc rất hay dùng trong Speaking Part 1 (daily routine, shopping, your home…).

Công thức: have / get + vật + V3/ed

4 điểm cần nhớ:
① have sth done: thuê, nhờ người khác làm → I had my hair cut.
② get sth done: thân mật hơn → I need to get my phone repaired.
③ Chia thì ở “have”, giữ nguyên V3 → We are having our house painted.
④ Chuyện không may → I had my bike stolen. (KHÔNG nói “I was stolen my bike”)

⚠️ Lỗi hay gặp: dùng V nguyên thể sau tân ngữ – “get my phone repair”. Phải là repaired.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài để ôn!""",
 comment="""✅ ĐÁP ÁN
1. My dad had his car checked (by a mechanic) last week.
2. I am having my laptop fixed at the moment.
3. We will have our class photo taken tomorrow.
4. I had my wallet stolen on the bus.""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 22/06 – Từ vựng: Music ----------------
post("2027-06-22", "tu-vung-music-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Music Band 7 cho Speaking và Writing",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🎧",
       title="Chủ đề **Music**\n6 cụm từ Band 7\nngoài “I like music”",
       sub="Nói về gu âm nhạc lẫn vai trò của âm nhạc trong xã hội – có collocation và ví dụ.",
       tags=["Speaking Part 1–3", "Writing Task 2"]),
  dict(type="vocab", heading="**Gu âm nhạc** & thói quen nghe", items=[
       dict(w="an eclectic taste in music", pos="(n phr)", vi="gu âm nhạc đa dạng, nghe đủ thể loại",
            col=["have an eclectic taste in music"],
            ex="I have quite **an eclectic taste in music** – anything from K-pop to jazz."),
       dict(w="an earworm", pos="(n)", vi="đoạn nhạc cứ “dính” trong đầu",
            col=["a real earworm"],
            ex="That chorus is **a real earworm** – I can't get it out of my head."),
       dict(w="tone-deaf", pos="(adj)", vi="không cảm được cao độ, hát lệch tông",
            col=["be completely tone-deaf"],
            ex="I love karaoke, even though I'm completely **tone-deaf**."),
  ]),
  dict(type="vocab", heading="Âm nhạc trong **xã hội**", items=[
       dict(w="a thriving music scene", pos="(n phr)", vi="đời sống âm nhạc sôi động",
            col=["a thriving live music scene"],
            ex="Many big cities now have **a thriving live music scene**, especially at weekends."),
       dict(w="royalties", pos="(n)", vi="tiền bản quyền (trả cho tác giả, nghệ sĩ)",
            col=["earn royalties", "pay royalties to artists"],
            ex="Many musicians argue that streaming services pay **royalties** that are far too low."),
       dict(w="therapeutic", pos="(adj)", vi="có tác dụng chữa lành, giúp thư giãn tinh thần",
            col=["have a therapeutic effect on"],
            ex="Playing an instrument can **have a therapeutic effect on** people with anxiety."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="earworm • eclectic • royalties • therapeutic",
       qs=["My playlist is pretty ______: it has rock, folk and even classical pieces.",
           "Some artists earn very little in ______ from streaming.",
           "Gardening and singing both have a ______ effect on many older people.",
           "That advert's jingle is such an ______ – I've been humming it all day."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎧 CHỦ ĐỀ MUSIC: 6 CỤM TỪ BAND 7 NGOÀI “I LIKE MUSIC”

Music xuất hiện ở cả Speaking Part 1 (Do you like music?), Part 2 (a song, a concert…) lẫn Part 3 và Writing (vai trò của âm nhạc, nghệ sĩ và bản quyền…).

Gu âm nhạc & thói quen nghe:
• an eclectic taste in music – gu âm nhạc đa dạng
• an earworm – đoạn nhạc cứ “dính” trong đầu
• tone-deaf – hát lệch tông, không cảm được cao độ

Âm nhạc trong xã hội:
• a thriving music scene – đời sống âm nhạc sôi động
• royalties – tiền bản quyền
• have a therapeutic effect on … – có tác dụng chữa lành, thư giãn

💡 Mẹo Part 1: thay vì “I like all kinds of music”, thử “I have quite an eclectic taste in music – anything from … to …”. Câu trả lời lập tức cụ thể và tự nhiên hơn.

👉 Gu âm nhạc của bạn thế nào? Trả lời 1 câu tiếng Anh dưới bình luận và lưu bài lại nhé!""",
 comment="""✅ ĐÁP ÁN
1. eclectic
2. royalties
3. therapeutic
4. earworm""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 23/06 – Nâng band câu: Ageing population ----------------
post("2027-06-23", "nang-band-cau-dan-so-gia", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề dân số già từ 5.5 lên 7",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="👵",
       title="Cùng một ý\nBand 5.5 → **Band 7**\nkhác nhau ở đâu?",
       sub="Chủ đề Ageing population – Writing Task 2. Ba bậc cho cùng một ý tưởng.",
       tags=["Writing Task 2", "Ageing population"]),
  dict(type="ladder", heading="Ý 1: Dân số già gây **áp lực lên y tế**",
       steps=[
        dict(band="5.5", text="There are more and more old people, so hospitals have a lot of pressure.", why="“have pressure” sai collocation; “old people” kém tế nhị"),
        dict(band="6.5", text="The growing number of elderly people puts pressure on hospitals.", why="đúng collocation, nhưng còn chung chung"),
        dict(band="7.0", text="**As life expectancy rises**, the growing number of elderly people **places considerable strain on** healthcare systems, **resulting in** longer waiting times.", why="nguyên nhân + collocation chính xác + hệ quả"),
       ]),
  dict(type="ladder", heading="Ý 2: Người lớn tuổi **vẫn có thể làm việc**",
       steps=[
        dict(band="5.5", text="Old people can still work and they have many experience.", why="lỗi: many experience → much experience"),
        dict(band="6.5", text="Older people can continue working and share their experience with younger colleagues.", why="đúng, rõ ý – nhưng chưa có lập luận"),
        dict(band="7.0", text="**Allowing older employees to work flexible hours** would enable companies to **retain valuable expertise** while **easing the burden on** pension funds.", why="giải pháp cụ thể + hai lợi ích trong một câu"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước từ 5.5 lên 7",
       items=[
        dict(t="Dùng cách gọi tế nhị", d="old people → older people / the elderly / senior citizens"),
        dict(t="Thay cụm chung chung bằng collocation", d="have pressure → place considerable strain on"),
        dict(t="Thêm nguyên nhân hoặc hệ quả", d="As life expectancy rises, … / …, resulting in …"),
        dict(t="Thử: nâng câu “Young people don't want to look after their old parents.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""👵 DÂN SỐ GIÀ HOÁ: CÙNG MỘT Ý, VÌ SAO 5.5 VÀ 7.0?

Ageing population là chủ đề Task 2 ngày càng hay gặp. Nhiều bài viết có ý đúng nhưng vẫn kẹt ở 5.5 vì cách diễn đạt.

3 điểm khác biệt:

1️⃣ Cách gọi tế nhị
“old people” → “older people”, “the elderly”, “senior citizens”

2️⃣ Collocation chính xác
“hospitals have a lot of pressure” → “places considerable strain on healthcare systems”

3️⃣ Nguyên nhân – hệ quả trong cùng một câu
“As life expectancy rises, …, resulting in longer waiting times.”

⚠️ Lỗi band 5 rất hay gặp: “many experience”. Experience (kinh nghiệm) là danh từ không đếm được → much experience / a lot of experience.

✍️ Thử thách: nâng câu “Young people don't want to look after their old parents.” lên Band 7 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 7:
“As more young adults move to cities for work, many find it increasingly difficult to care for their elderly parents, who are often left to live on their own.”
→ Nguyên nhân (move to cities for work) + collocation (care for elderly parents) + hệ quả (left to live on their own).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 24/06 – Cụm từ: review phim, sách ----------------
post("2027-06-24", "cum-tu-review-phim-sach", "phrase", "grape",
 "6 cụm từ khen, chê, gợi ý phim và sách như người bản xứ",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🍿",
       title="Review phim, sách\n**như người bản xứ**\nkhông chỉ “It's good”",
       sub="6 cụm từ để khen, chê và giới thiệu phim/sách – hợp Speaking Part 1–2 mùa hè.",
       tags=["Speaking Part 1 & 2", "Films & Books"]),
  dict(type="vocab", heading="Khi bạn **rất thích**", items=[
       dict(w="a hidden gem", pos="(n)", vi="“viên ngọc ẩn” – phim/sách hay mà ít người biết",
            col=["a real hidden gem"],
            ex="It's not a big-budget film, but it's **a real hidden gem**."),
       dict(w="keep sb on the edge of their seat", pos="(idiom)", vi="khiến ai hồi hộp đến phút cuối",
            col=["kept me on the edge of my seat"],
            ex="The last twenty minutes **kept me on the edge of my seat**."),
       dict(w="I couldn't put it down", pos="(phrase)", vi="(sách) hay đến mức không rời tay được",
            col=["couldn't put the book down"],
            ex="The novel was so gripping that **I couldn't put it down**."),
  ]),
  dict(type="vocab", heading="Khi bạn **chưa ưng lắm**", items=[
       dict(w="not live up to the hype", pos="(phrase)", vi="không hay như lời đồn",
            col=["didn't live up to the hype"],
            ex="Everyone raved about it, but honestly, it **didn't live up to the hype**."),
       dict(w="drag on", pos="(phr v)", vi="(phim, truyện) lê thê, kéo dài",
            col=["the middle part drags on"],
            ex="The plot is clever, but the middle part **drags on** a bit."),
       dict(w="see it coming a mile off", pos="(idiom)", vi="đoán trước được từ rất sớm",
            col=["saw the ending coming a mile off"],
            ex="The ending was so predictable that I **saw it coming a mile off**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="hidden gem • live up to the hype • drags on • on the edge of my seat",
       qs=["The match was so close that I was ______ until the final whistle.",
           "Few people know this little bookshop, but it's a ______.",
           "I'd heard so much about that café, but it didn't ______.",
           "The series starts well, but it ______ in the last few episodes."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🍿 REVIEW PHIM, SÁCH NHƯ NGƯỜI BẢN XỨ – KHÔNG CHỈ “IT'S GOOD”

Nghỉ hè là mùa “cày” phim, đọc truyện. Và “Describe a film / a book you enjoyed” cũng là đề Speaking rất quen thuộc. Thay vì “It's very good / It's boring”, thử 6 cụm sau:

Khi rất thích:
• a hidden gem – phim/sách hay mà ít người biết
• keep sb on the edge of their seat – hồi hộp đến phút cuối
• I couldn't put it down – (sách) không rời tay được

Khi chưa ưng lắm:
• not live up to the hype – không hay như lời đồn
• drag on – lê thê, kéo dài
• see it coming a mile off – đoán trước từ rất sớm

⚠️ Lưu ý: “I couldn't put it down” dùng cho SÁCH (thứ cầm trên tay). Với phim, nói “I couldn't take my eyes off the screen”.

💡 Các cụm này rất hợp cho Speaking. Trong Writing Task 2, hãy dùng cách diễn đạt trang trọng hơn.

👉 Bộ phim / cuốn sách gần nhất bạn xem là gì? Review 1 câu bằng 1 cụm trong bài nhé!""",
 comment="""✅ ĐÁP ÁN
1. on the edge of my seat
2. hidden gem
3. live up to the hype
4. drags on""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T5 25/06 – Bài mẫu Task 2: dân số già hoá ----------------
post("2027-06-25", "bai-mau-task2-dan-so-gia-hoa", "writing", "cream",
 "Bài mẫu Writing Task 2 Positive or negative: dân số già hoá",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🧓",
       title="Dân số già hoá:\n**tích cực hay tiêu cực?**\nbài mẫu Band 8",
       sub="Đề tự soạn dạng Positive or negative development – dàn ý, thân bài mẫu, cụm từ C1.",
       tags=["Writing Task 2", "Ageing population"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__In many countries, people are living longer and the proportion of older people in the population is rising. Do you think this is a positive or negative development?__",
              "**Quan điểm:** tích cực nhiều hơn – nếu xã hội kịp thích ứng.",
              "**Body 1 – Thách thức:** áp lực lương hưu, y tế; lực lượng lao động thu hẹp.",
              "**Body 2 – Vì sao vẫn tích cực:** tuổi thọ là thành tựu; người lớn tuổi chăm cháu, làm tình nguyện, truyền kinh nghiệm."]),
  dict(type="text", heading="Thân bài 2 – **Mặt tích cực**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**That said, increased longevity is, above all, a testament to** better healthcare and living standards. Many people in their sixties and seventies remain healthy and active, and they **continue to contribute to society in ways that rarely appear in economic statistics**.",
              "Grandparents, for instance, often **take on childcare responsibilities**, allowing their adult children to stay in work, while retired professionals frequently **pass on their expertise** through volunteering or mentoring."]),
  dict(type="list", pill="📌 CỤM TỪ C1", heading="Dùng lại cho đề Positive / Negative",
       items=[
        dict(t="That said, …", d="Dù vậy, … – chuyển sang ý ngược lại một cách mượt mà"),
        dict(t="be a testament to …", d="là minh chứng cho …"),
        dict(t="increased longevity", d="tuổi thọ tăng"),
        dict(t="take on childcare responsibilities", d="đảm nhận việc chăm sóc trẻ"),
        dict(t="pass on one's expertise", d="truyền lại chuyên môn, kinh nghiệm"),
       ]),
 ],
 caption="""🧓 BÀI MẪU WRITING TASK 2: DÂN SỐ GIÀ HOÁ – TÍCH CỰC HAY TIÊU CỰC?

Đề (tự soạn): In many countries, people are living longer and the proportion of older people in the population is rising. Do you think this is a positive or negative development?

Dàn ý gọn:
• Body 1 – Thách thức: áp lực lương hưu, y tế, lực lượng lao động thu hẹp
• Body 2 – Vì sao vẫn tích cực: tuổi thọ tăng là thành tựu; người lớn tuổi vẫn đóng góp (chăm cháu, tình nguyện, truyền kinh nghiệm)

Điểm “ăn tiền” của đoạn thân bài mẫu:
• Mở đoạn bằng “That said, …” – thừa nhận mặt trái rồi mới chuyển ý
• Ví dụ cụ thể, không bịa số liệu: grandparents take on childcare responsibilities
• Cụm C1 tự nhiên: a testament to, increased longevity, pass on their expertise

⚠️ Lỗi hay gặp: viết dạng Positive or negative như thể đề Advantages / Disadvantages. Bạn được nêu cả hai mặt, nhưng toàn bài phải dẫn tới MỘT câu trả lời rõ ràng.

👉 Thử viết câu chủ đề cho Body 1 (thách thức) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 1:
“Admittedly, an ageing population creates serious economic challenges. As the number of retirees grows and the workforce shrinks, governments must fund pensions and healthcare with a smaller tax base, which may force them to raise taxes or cut other public services.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 26/06 – Bài mẫu Task 2: chi tiêu cho thời trang ----------------
post("2027-06-26", "bai-mau-task2-gioi-tre-chi-tieu-thoi-trang", "writing", "cream",
 "Bài mẫu Writing Task 2 dạng hai câu hỏi: giới trẻ chi nhiều tiền cho thời trang",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🛍️",
       title="Giới trẻ chi đậm\n**cho thời trang**\nvì sao? hệ quả?",
       sub="Đề tự soạn dạng hai câu hỏi – dàn ý dễ theo, thân bài mẫu rõ ràng, cụm từ dễ dùng.",
       tags=["Writing Task 2", "Fashion"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Nowadays, many young people spend a large amount of money on fashionable clothes. What are the reasons for this, and what problems can it cause?__",
              "**Body 1 – Lý do:** mạng xã hội và người nổi tiếng; muốn hoà nhập với bạn bè.",
              "**Body 2 – Vấn đề:** tốn tiền, khó tiết kiệm; quần áo nhanh bị bỏ đi → nhiều rác thải."]),
  dict(type="text", heading="Thân bài 1 – **Lý do**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**There are two main reasons for this trend.** Firstly, social media **plays a major role**. Young people see photos of celebrities wearing **the latest styles** every day, so they feel they need to **follow the latest trends**.",
              "Secondly, many teenagers want to **fit in with** their friends. **For example**, if everyone in a class owns a particular brand of trainers, a student without them may **feel left out**."]),
  dict(type="list", pill="📌 CỤM TỪ DỄ DÙNG", heading="Dùng lại cho đề hai câu hỏi",
       items=[
        dict(t="There are two main reasons for this trend.", d="câu mở đoạn rõ ràng, nói trước có mấy ý"),
        dict(t="play a major role (in …)", d="đóng vai trò lớn (trong …)"),
        dict(t="follow the latest trends", d="chạy theo xu hướng mới nhất"),
        dict(t="fit in with (friends)", d="hoà nhập, giống với (bạn bè)"),
        dict(t="feel left out", d="cảm thấy bị bỏ rơi, lạc lõng"),
       ]),
 ],
 caption="""🛍️ BÀI MẪU WRITING TASK 2: VÌ SAO GIỚI TRẺ CHI NHIỀU TIỀN CHO THỜI TRANG?

Đề (tự soạn): Nowadays, many young people spend a large amount of money on fashionable clothes. What are the reasons for this, and what problems can it cause?

Đây là dạng đề hai câu hỏi (two-part question): phải trả lời ĐỦ cả hai – lý do và vấn đề.

Dàn ý gọn:
• Body 1 – Lý do: mạng xã hội, người nổi tiếng; muốn hoà nhập với bạn bè
• Body 2 – Vấn đề: tốn tiền, khó tiết kiệm; quần áo nhanh bị bỏ đi → nhiều rác thải

Điểm hay của đoạn mẫu:
• Câu mở đoạn nói trước có 2 lý do → người đọc dễ theo dõi
• Firstly / Secondly / For example – đơn giản nhưng mạch lạc
• Mỗi lý do đều có giải thích hoặc ví dụ cụ thể

⚠️ Lỗi hay gặp: dành cả bài cho câu hỏi 1, câu hỏi 2 chỉ viết 1–2 câu → Task Response bị ảnh hưởng.

👉 Thử viết câu chủ đề cho Body 2 (vấn đề) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 2:
“However, this habit can cause several problems. The most obvious one is financial: young people who spend most of their money on clothes often find it difficult to save. In addition, cheap fashionable items are usually thrown away after a few months, which creates a huge amount of waste.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 27/06 – Thử thách: phrasal verbs âm nhạc, phim, sách ----------------
post("2027-06-27", "thu-thach-phrasal-verbs-giai-tri", "quiz", "ink",
 "Thử thách 8 câu: chọn phrasal verb đúng chủ đề âm nhạc, phim và sách",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="Phrasal verbs:\n**nhạc, phim & sách**\nchọn đúng mấy câu?",
       sub="Cùng một động từ, đổi giới từ là đổi nghĩa – 8 câu luyện cho Speaking mùa hè.",
       tags=["Speaking", "Films & Music"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn phrasal verb **đúng**",
       qs=[dict(q="The band's new album ______ next Friday.", opts=["gives out", "comes out", "takes out"]),
           dict(q="Millions of viewers ______ to watch the final episode.", opts=["tuned in", "logged on", "signed up"]),
           dict(q="Please ______ your phones before the film starts.", opts=["switch over", "switch round", "switch off"]),
           dict(q="I ______ my grandad's old guitar while I was tidying the attic.", opts=["came across", "came over", "came round"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="The noise from the crowd ______ the singer's voice.", opts=["wiped out", "drowned out", "left out"]),
           dict(q="I still haven't ______ reading the novel you lent me.", opts=["got on with", "got away with", "got round to"]),
           dict(q="The singer had to ______ of the festival because she was ill.", opts=["pull out", "take out", "put out"]),
           dict(q="The plot was hard to ______ at first, but it soon made sense.", opts=["look over", "figure out", "find in"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 phrasal verbs đáng lưu",
       cols=["Phrasal verb", "Nghĩa"],
       rows=[["come out", "(album, phim, sách) ra mắt"],
             ["tune in (to)", "bật kênh để xem / nghe"],
             ["drown out", "át đi (âm thanh)"],
             ["get round to + V-ing", "rốt cuộc cũng có thời gian làm"],
             ["pull out (of)", "rút lui, không tham gia nữa"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 PHRASAL VERBS VỀ NHẠC, PHIM & SÁCH

Nói về giải trí trong Speaking mà dùng được phrasal verbs đúng chỗ thì câu trả lời tự nhiên hơn hẳn. Nhưng chỉ cần đổi giới từ là nghĩa thay đổi: come out ≠ come across ≠ come round.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 phrasal verbs đáng lưu:
• come out – (album, phim, sách) ra mắt
• tune in (to) – bật kênh để xem / nghe
• drown out – át đi (âm thanh)
• get round to + V-ing – rốt cuộc cũng có thời gian làm
• pull out (of) – rút lui, không tham gia nữa

⚠️ Bẫy: “get round to” có “to” là giới từ → theo sau là V-ing: I haven't got round to reading it.

👉 Lưu bài lại để dùng khi nói về sở thích trong Speaking Part 1!""",
 comment="""✅ ĐÁP ÁN
1. B – comes out
2. A – tuned in
3. C – switch off
4. A – came across
5. B – drowned out
6. C – got round to
7. A – pull out
8. B – figure out""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T2 28/06 – Ngữ pháp: which nối cả mệnh đề ----------------
post("2027-06-28", "which-noi-ca-menh-de", "grammar", "navy",
 "which nối cả mệnh đề (…, which means…): nêu hệ quả gọn như Band 7",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔗",
       title="…, **which means…**\nnối cả một ý\nnhư Band 7",
       sub="Dùng “which” thay cho cả mệnh đề phía trước để nêu hệ quả – gọn và mạch lạc hơn.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="compare", pill="① DẤU PHẨY  •  ② KHÔNG DÙNG THAT",
       heading="which = **cả ý phía trước**",
       rows=[
        dict(label="① Luôn có dấu phẩy trước which",
             bad="Many films are released online which means fewer people go to cinemas.",
             good="Many films are released online, **which means** fewer people go to cinemas.",
             note="Thiếu dấu phẩy, câu dễ bị đọc như which chỉ bổ nghĩa cho từ ngay trước."),
        dict(label="② Không dùng that thay cho which",
             bad="People are living longer, that puts pressure on pension systems.",
             good="People are living longer, **which puts** pressure on pension systems.",
             note="Sau dấu phẩy không dùng that. Động từ sau which chia số ít: puts."),
       ]),
  dict(type="compare", pill="③ KHÔNG ĐỨNG MỘT MÌNH  •  ④ IN WHICH CASE",
       heading="Hai lỗi **rất hay gặp**",
       rows=[
        dict(label="③ “Which…” không tách thành câu riêng",
             bad="Streaming services are cheap. Which is why they are so popular.",
             good="Streaming services are cheap, **which is why** they are so popular.",
             note="Câu bắt đầu bằng “Which…” như trên là câu thiếu thành phần."),
        dict(label="④ in which case = nếu điều đó xảy ra thì …",
             bad="Tickets may sell out, in this case the concert will be streamed online.",
             good="Tickets may sell out, **in which case** the concert will be streamed online.",
             note="“in this case” sau dấu phẩy tạo lỗi nối câu bằng dấu phẩy."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Nối hai câu bằng “, which …”",
       instr="Viết lại thành MỘT câu.",
       qs=["The population is ageing. This means more care homes will be needed.",
           "Many young people buy cheap clothes online. This creates a lot of waste.",
           "Audiobooks can be played while commuting. This makes them popular with busy workers.",
           "The concert might be cancelled. In that case, tickets will be refunded."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔗 “…, WHICH MEANS…” – NỐI CẢ MỘT Ý NHƯ BAND 7

Bạn hay viết: “People are living longer. This puts pressure on pension systems.” Không sai, nhưng hai câu ngắn đứng cạnh nhau làm bài viết rời rạc. Dùng “which” để thay cho CẢ mệnh đề phía trước:
→ People are living longer, which puts pressure on pension systems.

4 điểm cần nhớ:
① Luôn có dấu phẩy trước which
② Không dùng “that” thay cho which trong trường hợp này
③ “Which is why…” không đứng một mình thành câu riêng – nối vào câu trước
④ “in which case” = nếu điều đó xảy ra thì…

⚠️ Đừng lạm dụng: cả bài chỉ cần 2–3 câu “, which…” là đủ tạo điểm nhấn cho Grammatical Range.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài để ôn!""",
 comment="""✅ ĐÁP ÁN
1. The population is ageing, which means more care homes will be needed.
2. Many young people buy cheap clothes online, which creates a lot of waste.
3. Audiobooks can be played while commuting, which makes them popular with busy workers.
4. The concert might be cancelled, in which case tickets will be refunded.""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 29/06 – Từ vựng: Films & TV ----------------
post("2027-06-29", "tu-vung-films-tv-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Films & TV Band 7",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🎬",
       title="Chủ đề **Films & TV**\n6 cụm từ Band 7\nngoài “interesting”",
       sub="Nói về một bộ phim cụ thể lẫn thói quen xem phim – có collocation và câu ví dụ.",
       tags=["Speaking Part 1–3", "Films & TV"]),
  dict(type="vocab", heading="Nói về **một bộ phim**", items=[
       dict(w="a plot twist", pos="(n)", vi="tình tiết bất ngờ, “cú lừa”",
            col=["an unexpected plot twist"],
            ex="There's **an unexpected plot twist** in the final scene that changes everything."),
       dict(w="be inspired by true events", pos="(phrase)", vi="lấy cảm hứng từ sự kiện có thật",
            col=["inspired by true events"],
            ex="The series **is inspired by true events** in a small fishing village."),
       dict(w="boast a stellar cast", pos="(phrase)", vi="có dàn diễn viên “khủng”",
            col=["a stellar cast"],
            ex="The film **boasts a stellar cast**, but the script is rather weak."),
  ]),
  dict(type="vocab", heading="**Thói quen** xem phim", items=[
       dict(w="binge-watch", pos="(v)", vi="xem liền một mạch nhiều tập",
            col=["binge-watch a series"],
            ex="Many students **binge-watch** entire series during the summer holidays."),
       dict(w="on-demand", pos="(adj)", vi="theo yêu cầu – muốn xem lúc nào cũng được",
            col=["on-demand streaming services"],
            ex="**On-demand** services let viewers watch whatever they want, whenever they want."),
       dict(w="escapism", pos="(n)", vi="sự giải trí để tạm quên thực tại",
            col=["a welcome form of escapism"],
            ex="For many people, fantasy films offer **a welcome form of escapism** after a long week."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="binge-watch • inspired by • escapism • plot twist",
       qs=["The film is ______ the true story of a village football team.",
           "I stayed up until 3 a.m. to ______ the whole second season.",
           "Nobody expected the ______ at the end of episode five.",
           "Cartoons can be a harmless form of ______ for children and adults alike."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎬 CHỦ ĐỀ FILMS & TV: 6 CỤM TỪ BAND 7 NGOÀI “INTERESTING”

Films & TV là chủ đề Speaking cực quen: Part 1 (Do you often watch films?), Part 2 (Describe a film you enjoyed), Part 3 (streaming, cinema, TV…). Đây là 6 cụm giúp câu trả lời cụ thể và tự nhiên hơn.

Nói về một bộ phim:
• an unexpected plot twist – tình tiết bất ngờ
• be inspired by true events – lấy cảm hứng từ sự kiện có thật
• boast a stellar cast – có dàn diễn viên “khủng”

Thói quen xem phim:
• binge-watch a series – xem liền một mạch
• on-demand streaming services – dịch vụ xem theo yêu cầu
• a welcome form of escapism – cách giải trí để tạm quên thực tại

⚠️ Lỗi hay gặp: “I watched a good cinema last night.” – cinema là RẠP chiếu phim. Bộ phim là a film (Anh) / a movie (Mỹ).

👉 Hè này bạn định “binge-watch” series nào? Trả lời 1 câu tiếng Anh dưới bình luận và lưu bài lại nhé!""",
 comment="""✅ ĐÁP ÁN
1. inspired by
2. binge-watch
3. plot twist
4. escapism""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 30/06 – Lỗi sai: so sánh sai đối tượng ----------------
post("2027-06-30", "loi-so-sanh-sai-doi-tuong", "mistake", "lemon",
 "4 lỗi so sánh tinh tế trong Writing: that of, those of, prefer A to B, the figure for",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="⚖️",
       title="So sánh sai đối tượng\n**lỗi Band 6.5**\nvẫn mắc",
       sub="4 lỗi so sánh tinh tế trong Task 1 & Task 2 – câu nghe “ổn” nhưng sai logic.",
       tags=["Writing Task 1", "Writing Task 2"]),
  dict(type="compare", heading="So sánh **cùng loại**: that of / those of",
       rows=[
        dict(label="① Danh từ số ít → that of / that in",
             bad="Life expectancy in Japan is higher than Vietnam.",
             good="Life expectancy in Japan is higher than **that in** Vietnam.",
             note="So sánh tuổi thọ với tuổi thọ, không phải với cả một quốc gia. (Cũng được: than in Vietnam.)"),
        dict(label="② Danh từ số nhiều → those of",
             bad="The salaries of nurses are lower than doctors.",
             good="The salaries of nurses are lower than **those of** doctors.",
             note="those = the salaries. Cách khác: Nurses' salaries are lower than doctors'."),
       ]),
  dict(type="compare", heading="**prefer A to B** & “the figure for”",
       rows=[
        dict(label="③ prefer A TO B (không dùng than)",
             bad="Older viewers prefer live TV than streaming.",
             good="Older viewers prefer live TV **to** streaming.",
             note="prefer A to B; còn “would rather A than B” mới đi với than."),
        dict(label="④ the figure FOR + nhóm / quốc gia / năm",
             bad="The figure of Japan was the highest of the five countries.",
             good="The figure **for** Japan was the highest of the five countries.",
             note="“a figure of” chỉ dùng khi theo sau là con số: a figure of 29%."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Muốn nói – viết thế nào?",
       cols=["Muốn nói", "Viết"],
       rows=[["so với tuổi thọ ở Việt Nam", "than that in Vietnam"],
             ["so với lương của bác sĩ", "than those of doctors"],
             ["thích A hơn B", "prefer A to B"],
             ["thà làm A còn hơn B", "would rather do A than B"],
             ["số liệu của Nhật Bản", "the figure for Japan"]],
       tip="Mẹo: đọc lại vế sau “than” và hỏi: so với CÁI GÌ của …?"),
 ],
 caption="""⚖️ SO SÁNH SAI ĐỐI TƯỢNG – LỖI BAND 6.5 VẪN MẮC

“Life expectancy in Japan is higher than Vietnam.” Nghe ổn đúng không? Nhưng câu này đang so sánh TUỔI THỌ với cả một QUỐC GIA. Đây là lỗi logic mà giám khảo rất dễ nhận ra ở bài Task 1 và Task 2.

4 lỗi cần sửa:
① Danh từ số ít → than that in / that of
→ higher than that in Vietnam
② Danh từ số nhiều → than those of
→ lower than those of doctors
③ prefer A TO B, không phải “than”
→ Older viewers prefer live TV to streaming.
④ Số liệu của một nhóm → the figure for
→ The figure for Japan was the highest.

💡 Mẹo tự soát: mỗi khi viết “than”, hãy hỏi “so với CÁI GÌ của …?” – nếu hai vế không cùng loại, thêm that / those.

👉 Lưu bài lại và soát phần so sánh trong bài Task 1 gần nhất của bạn nhé!""",
 comment="""💡 Thử sức nhanh: câu nào ĐÚNG?
a) The price of tickets in 2025 was double that in 2015.
b) The number of male readers was higher than female readers.
c) Teenagers prefer e-books than printed books.
→ Chỉ câu a đúng. Sửa b: …higher than that of female readers. c) …prefer e-books TO printed books.""",
 tags="#LoiSaiIELTS #IELTSWriting"),

# ---------------- T5 01/07 – Bài mẫu Speaking Part 1: Clothes ----------------
post("2027-07-01", "speaking-part1-clothes", "speaking", "grape",
 "Bài mẫu Speaking Part 1: Clothes & Fashion",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="👕",
       title="Part 1:\n**Clothes & Fashion**\ntrả lời tự nhiên",
       sub="4 câu hỏi Part 1 hay gặp + câu trả lời mẫu Band 6.5, tô sẵn cụm từ dễ dùng.",
       tags=["Speaking Part 1", "Fashion"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: What kind of clothes do you usually wear?__",
              "Mostly **casual clothes**, like jeans and T-shirts. I have to wear a uniform at school, so at weekends I just want something **comfortable**.",
              "__Q: Do you like shopping for clothes?__",
              "Not really, to be honest. I find it quite tiring, so I usually **buy clothes online**. The only problem is that sometimes they **don't fit**, and I have to **send them back**."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Have your clothes changed since you were a child?__",
              "Yes, a lot. When I was little, my mum **chose everything for me**, including some really bright colours! Now I pick my own clothes, and I **tend to** wear darker colours.",
              "__Q: Do you think clothes say something about a person?__",
              "I think so. The way people dress can **reflect their personality**. My best friend, for example, loves vintage clothes, and they really **suit** her creative personality."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho chủ đề Clothes & Shopping",
       items=[
        dict(t="casual clothes", d="quần áo thường ngày (≠ formal clothes)"),
        dict(t="(not) fit / send sth back", d="(không) vừa cỡ / gửi trả lại hàng"),
        dict(t="tend to + V", d="thường có xu hướng …"),
        dict(t="reflect sb's personality", d="phản ánh tính cách của ai"),
        dict(t="suit sb", d="hợp với ai (về kiểu dáng, màu sắc)"),
       ]),
 ],
 caption="""👕 BÀI MẪU SPEAKING PART 1: CLOTHES & FASHION

Clothes là chủ đề Part 1 rất hay gặp – nghe thì dễ, nhưng nhiều bạn chỉ trả lời “I like T-shirts because they are comfortable” rồi… hết ý.

4 câu hỏi mẫu:
• What kind of clothes do you usually wear?
• Do you like shopping for clothes?
• Have your clothes changed since you were a child?
• Do you think clothes say something about a person?

Công thức trả lời Part 1: trả lời thẳng → 1 chi tiết cụ thể → 1 lý do hoặc ví dụ. 2–3 câu là đủ.

Cụm từ đáng “mượn”: casual clothes • don't fit • send them back • tend to • reflect their personality • suit sb

⚠️ Phân biệt: fit = vừa cỡ (The jeans don't fit me – too small), suit = hợp phong cách, màu sắc (That colour suits you).

👉 Bạn thường mặc gì vào cuối tuần? Trả lời câu 1 bằng 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Gợi ý luyện tập: trả lời câu “Do you prefer comfortable clothes or fashionable clothes?” và dùng ít nhất 2 cụm trong bài (ví dụ: casual clothes, tend to, suit sb).""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T6 02/07 – Speaking Part 3: câu hỏi ưu & nhược điểm ----------------
post("2027-07-02", "speaking-part3-uu-nhuoc-diem", "skill", "sky",
 "Speaking Part 3: khung 4 bước trả lời câu hỏi “advantages and disadvantages”",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🗣️",
       title="Part 3: câu hỏi\n**ưu & nhược điểm**\ntrả lời cân bằng",
       sub="Dạng “What are the advantages and disadvantages of…?” – 4 bước + ví dụ Books & Films.",
       tags=["Speaking Part 3", "Books & Films"]),
  dict(type="list", pill="🧭 KHUNG 4 BƯỚC", heading="Đủ hai mặt, không lan man",
       items=[
        dict(t="Báo trước bố cục câu trả lời", d="There are a couple of upsides, but also one big drawback."),
        dict(t="Ưu điểm chính + giải thích", d="The main advantage is that … because …"),
        dict(t="Nhược điểm + giải thích", d="On the downside, … / The drawback is that …"),
        dict(t="Kết bằng nhận định cân nhắc", d="On balance, I'd say … / Overall, …"),
       ]),
  dict(type="text", heading="Ví dụ trả lời", fs=26, label="🎙️ Pros and cons of turning novels into films?",
       paras=["**There are a couple of upsides, but also one big drawback.** **The main advantage is that** a film can introduce a story to people who would never pick up the book, and some of them may then go on to read the original.",
              "**On the downside**, a two-hour film usually has to cut whole characters and subplots, **so a lot of the depth gets lost**.",
              "**On balance, I'd say** adaptations do more good than harm, as long as people don't see the film as a substitute for the book."]),
  dict(type="list", pill="⚠️ BẪY CẦN TRÁNH", heading="3 lỗi hay gặp + thử thách",
       items=[
        dict(t="Chỉ nói ưu điểm, quên nhược điểm", d="câu hỏi có hai vế → phải nhắc cả hai"),
        dict(t="Liệt kê 4–5 ý không giải thích", d="2 ý có giải thích tốt hơn 5 ý trơ trọi"),
        dict(t="Lặp “advantage” liên tục", d="đổi cách nói: upside, benefit, drawback, downside"),
        dict(t="Thử: “What are the pros and cons of listening to music while studying?”", d="Comment câu trả lời theo khung 4 bước!"),
       ]),
 ],
 caption="""🗣️ SPEAKING PART 3: CÂU HỎI “ƯU & NHƯỢC ĐIỂM” – TRẢ LỜI SAO CHO CÂN BẰNG?

“What are the advantages and disadvantages of…?” là dạng câu hỏi rất quen trong Part 3. Nhiều bạn chỉ nói được một mặt, hoặc liệt kê một loạt ý mà không giải thích ý nào.

Khung 4 bước:
1️⃣ Báo trước bố cục: There are a couple of upsides, but also one big drawback.
2️⃣ Ưu điểm chính + giải thích: The main advantage is that…
3️⃣ Nhược điểm + giải thích: On the downside, …
4️⃣ Kết bằng nhận định: On balance, I'd say…

Mỗi bước 1–2 câu → câu trả lời khoảng 30–45 giây, đủ hai mặt mà không lan man.

⚠️ Lỗi hay gặp: “It has many advantages and disadvantages.” – câu này không nói được gì. Hãy đi thẳng vào ý cụ thể.

👉 Thử trả lời câu “What are the pros and cons of listening to music while studying?” theo khung 4 bước và comment bên dưới nhé!""",
 comment="""💡 Gợi ý trả lời: “There are a couple of upsides, but also a clear drawback. The main advantage is that calm music can block out background noise and help some people stay focused for longer. On the downside, songs with lyrics can be distracting, especially when you're reading. On balance, I'd say it depends on the task – instrumental music is fine for maths, but silence is better for reading.”""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T7 03/07 – Task 1 Pie charts: cách nghe nhạc ----------------
post("2027-07-03", "task1-pie-cach-nghe-nhac", "task1", "sky",
 "Bài mẫu Writing Task 1 Pie charts: cách mọi người nghe nhạc 2010 và 2025",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🥧",
       title="Pie charts:\n**Cách nghe nhạc**\n2010 vs 2025",
       sub="Viết overview cho hai pie chart & mô tả tỉ lệ như Band 7+ – kèm cụm từ dùng lại được.",
       tags=["Writing Task 1", "Pie chart"]),
  dict(type="table", pill="ĐỀ BÀI – 2 PIE CHARTS", heading="How people in one country listened to music",
       cols=["Method", "2010", "2025"],
       rows=[["Streaming", "8%", "61%"],
             ["CDs", "34%", "4%"],
             ["Downloads", "27%", "6%"],
             ["Radio", "23%", "21%"],
             ["Other", "8%", "8%"]],
       tip="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, streaming **went from being a minor format to the dominant one**, while CDs and downloads became almost negligible. Radio, **by contrast**, remained relatively stable.",
              "In 2010, CDs were the most common way of listening to music, **making up roughly a third of** the total (34%). Streaming, at just 8%, **was on a par with** the “other” category. By 2025, **however**, it **accounted for well over half of** all listening (61%), **almost eight times** its 2010 share."]),
  dict(type="list", pill="📌 CỤM TỪ BAND 7+", heading="Mô tả tỉ lệ cho pie chart",
       items=[
        dict(t="go from being a minor … to the dominant one", d="từ chỗ nhỏ bé trở thành chiếm ưu thế"),
        dict(t="make up roughly a third of …", d="chiếm khoảng một phần ba …"),
        dict(t="be on a par with …", d="ngang bằng với …"),
        dict(t="account for well over half of …", d="chiếm hơn hẳn một nửa …"),
        dict(t="become almost negligible", d="trở nên gần như không đáng kể"),
       ]),
 ],
 caption="""🥧 BÀI MẪU WRITING TASK 1 – PIE CHARTS: CÁCH NGHE NHẠC 2010 VS 2025

Đề: Hai biểu đồ tròn thể hiện tỉ lệ các cách nghe nhạc ở một quốc gia năm 2010 và 2025. (Số liệu minh hoạ)

Cách viết overview: tìm THAY ĐỔI LỚN NHẤT và điểm ỔN ĐỊNH.
→ Streaming từ nhỏ bé trở thành chiếm ưu thế; CD và tải nhạc gần như biến mất; radio gần như giữ nguyên.

Body 1: so sánh “vua cũ” (CDs) và “vua mới” (streaming). Body 2: downloads, radio và other.

⚠️ Hai pie chart chỉ cho số liệu của 2 năm – bạn không biết diễn biến ở giữa, nên tránh viết “increased steadily” hay “fluctuated”.

Cụm từ dùng lại được:
• go from being a minor format to the dominant one
• make up roughly a third of …
• be on a par with …
• account for well over half of …
• become almost negligible

👉 Thử viết Body 2 (Downloads, Radio, Other) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“CDs and downloads saw the sharpest declines, falling to just 4% and 6% respectively. Radio, meanwhile, lost only two percentage points, ending the period at 21%, while the share of other methods remained unchanged at 8%.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 04/07 – Thử thách paraphrase: Ageing population ----------------
post("2027-07-04", "thu-thach-paraphrase-dan-so-gia", "quiz", "ink",
 "Thử thách 8 câu: chọn paraphrase đúng chủ đề dân số già hoá",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="Dân số già hoá:\n**8 câu paraphrase**\nchọn đúng mấy?",
       sub="Chọn cách diễn đạt GIỮ NGUYÊN NGHĨA – kỹ năng cần cho cả Reading lẫn Writing.",
       tags=["Reading", "Writing Task 2"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn cách nói **cùng nghĩa**",
       qs=[dict(q="people are living longer", opts=["the birth rate is rising", "life expectancy is rising", "the population is shrinking"]),
           dict(q="people aged over 65", opts=["the 65-year-olds", "the elderly people of 65", "the over-65s"]),
           dict(q="stop working at the age of 60", opts=["retire at 60", "resign at 60", "be dismissed at 60"]),
           dict(q="care homes for older people", opts=["nurseries", "nursing homes", "hospitals"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="older people who live alone", opts=["lonely old people", "single elderly people", "elderly people living on their own"]),
           dict(q="the number of people of working age is falling", opts=["the workforce is shrinking", "the workforce is ageing", "unemployment is rising"]),
           dict(q="the cost of looking after older people", opts=["the cost of living for the elderly", "the cost of caring for the elderly", "the price of old houses"]),
           dict(q="a growing share of the population is old", opts=["the population is getting smaller", "the population is old-fashioned", "the population is ageing"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 PARAPHRASE NHANH", heading="5 cặp hay gặp trong đề",
       cols=["Cách nói thường", "Paraphrase"],
       rows=[["people are living longer", "life expectancy is rising"],
             ["people aged over 65", "the over-65s"],
             ["care homes", "nursing homes"],
             ["fewer people of working age", "a shrinking workforce"],
             ["looking after older people", "caring for the elderly"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU PARAPHRASE CHỦ ĐỀ DÂN SỐ GIÀ HOÁ

Ageing population xuất hiện nhiều trong cả Reading lẫn Writing Task 2 – và ở cả hai, bạn đều cần nhận ra (hoặc tự viết) cách diễn đạt khác cùng nghĩa.

Luật chơi: chọn cách nói GIỮ NGUYÊN NGHĨA (A / B / C), rồi comment số câu bạn làm đúng nhé!

5 cặp paraphrase hay gặp:
• people are living longer → life expectancy is rising
• people aged over 65 → the over-65s
• care homes → nursing homes
• fewer people of working age → a shrinking workforce
• looking after older people → caring for the elderly

⚠️ Bẫy: lonely (cô đơn – cảm xúc) ≠ alone / on their own (ở một mình – hoàn cảnh); “nursery” là nhà trẻ, không phải viện dưỡng lão!

👉 Lưu bài lại để ôn khi luyện Reading và Task 2!""",
 comment="""✅ ĐÁP ÁN
1. B – life expectancy is rising
2. C – the over-65s
3. A – retire at 60
4. B – nursing homes
5. C – elderly people living on their own
6. A – the workforce is shrinking
7. B – the cost of caring for the elderly
8. C – the population is ageing""",
 tags="#IELTSReading #TuVungIELTS"),

# ---------------- T2 05/07 – Ngữ pháp: It is + adj + to V / that ----------------
post("2027-07-05", "it-is-adj-to-v-that", "grammar", "navy",
 "It is + adj + to V / It is + adj + that: 4 điểm tinh tế cho Writing Band 7+",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🧭",
       title="It is essential…\n**for, of hay that?**\nchọn đúng như Band 8",
       sub="It is + adj + to V / that – 4 điểm tinh tế mà người band 6.5 vẫn hay nhầm.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="compare", pill="① FOR SB TO V  •  ② OF SB TO V",
       heading="for hay of? **Tính từ quyết định**",
       rows=[
        dict(label="① Đánh giá một việc: It is + adj + for sb + to V",
             bad="It is essential for children reading every day.",
             good="It is essential **for children to read** every day.",
             note="Sau “for + người” là to V, không dùng V-ing."),
        dict(label="② Nhận xét phẩm chất người: It is + adj + of sb + to V",
             bad="It was generous for my grandfather to lend me his old books.",
             good="It was generous **of** my grandfather to lend me his old books.",
             note="kind, generous, thoughtful, careless, silly… nói về NGƯỜI → of."),
       ]),
  dict(type="compare", pill="③ THAT + S + V  •  ④ IT IS WORTH + V-ING",
       heading="Hai cấu trúc **hay bị trộn**",
       rows=[
        dict(label="③ It is vital / crucial that + S + (should) V",
             bad="It is vital that every child to have access to books.",
             good="It is vital that every child **(should) have** access to books.",
             note="Sau that là một mệnh đề đầy đủ – không chen “to V”. Viết “has” cũng được chấp nhận."),
        dict(label="④ It is worth + V-ing",
             bad="It is worth to read the original novel before watching the film.",
             good="It is worth **reading** the original novel before watching the film.",
             note="worth + V-ing. Muốn dùng to V → It is worthwhile to read …"),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Sửa lỗi trong mỗi câu",
       instr="Mỗi câu có 1 lỗi.",
       qs=["It was very thoughtful for you to remember my birthday.",
           "It is crucial that every older person to receive proper care.",
           "It is worth to visit the old bookshops in this city.",
           "It is necessary young people learning about their own culture."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧭 “IT IS ESSENTIAL…” – FOR, OF HAY THAT?

Cấu trúc “It is + tính từ…” xuất hiện trong hầu hết bài Writing Task 2. Câu thì quen, nhưng chính những chi tiết nhỏ lại tách band 6.5 khỏi band 8.

4 điểm tinh tế:
① Đánh giá một việc → It is + adj + for sb + to V
→ It is essential for children to read every day.
② Nhận xét phẩm chất người → It is + adj + of sb + to V
→ It was generous of my grandfather to lend me his books.
③ It is vital / crucial that + S + (should) V
→ It is vital that every child (should) have access to books.
④ It is worth + V-ing
→ It is worth reading the original novel first.

⚠️ Lỗi hay gặp: trộn hai cấu trúc – “It is vital that every child to have…”. Đã dùng “that” thì phía sau phải là mệnh đề đầy đủ.

💡 Tuần này có thể khen ai đó bằng: “It was so thoughtful of you to…” – vừa đúng ngữ pháp, vừa tự nhiên.

👉 Sửa 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. It was very thoughtful of you to remember my birthday.
2. It is crucial that every older person (should) receive proper care.
3. It is worth visiting the old bookshops in this city.
4. It is necessary for young people to learn about their own culture.""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 06/07 – Từ vựng: Fashion & appearance ----------------
post("2027-07-06", "tu-vung-fashion-appearance", "vocab", "mint",
 "6 từ và cụm từ chủ đề Fashion & Appearance dùng chính xác",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="👗",
       title="Chủ đề **Fashion**\n6 cụm từ dễ dùng\ncho Speaking",
       sub="Từ vựng thời trang & ngoại hình dùng chính xác – kèm collocation và câu ví dụ.",
       tags=["Speaking Part 1–2", "Fashion"]),
  dict(type="vocab", heading="**Phong cách** ăn mặc", items=[
       dict(w="dress up", pos="(phr v)", vi="ăn diện, mặc đẹp (cho dịp đặc biệt)",
            col=["dress up for a party"],
            ex="I only **dress up** for weddings and other special occasions."),
       dict(w="well-dressed", pos="(adj)", vi="ăn mặc đẹp, chỉn chu",
            col=["always well-dressed"],
            ex="My English teacher is always **well-dressed**, even on Saturdays."),
       dict(w="go out of fashion", pos="(phrase)", vi="lỗi mốt",
            col=["go out of fashion", "come back into fashion"],
            ex="Baggy jeans **went out of fashion** for years, but now they're back."),
  ]),
  dict(type="vocab", heading="Nói về **ngoại hình**", items=[
       dict(w="look young for one's age", pos="(phrase)", vi="trông trẻ hơn tuổi",
            col=["look young for her age"],
            ex="My grandma is seventy, but she **looks young for her age**."),
       dict(w="appearance", pos="(n)", vi="ngoại hình, vẻ bề ngoài",
            col=["judge people by their appearance", "care about your appearance"],
            ex="We shouldn't **judge people by their appearance**."),
       dict(w="trendy", pos="(adj)", vi="hợp mốt, “sành điệu”",
            col=["trendy clothes", "a trendy café"],
            ex="My sister buys **trendy** clothes, but they rarely last more than a season."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="dress up • went out of fashion • appearance • trendy",
       qs=["My mum wants me to ______ for my cousin's wedding.",
           "Some people spend hours on their ______ before going out.",
           "Flip phones ______ when smartphones became popular.",
           "This café is very ______ – it's always full of students taking photos."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""👗 CHỦ ĐỀ FASHION: 6 CỤM TỪ DỄ DÙNG CHO SPEAKING

Clothes, fashion, appearance là nhóm chủ đề rất hay gặp trong Speaking Part 1–2. Không cần từ quá khó – chỉ cần dùng ĐÚNG và tự nhiên.

Phong cách ăn mặc:
• dress up – ăn diện, mặc đẹp (cho dịp đặc biệt)
• well-dressed – ăn mặc đẹp, chỉn chu
• go out of fashion / come back into fashion – lỗi mốt / hợp mốt trở lại

Ngoại hình:
• look young for one's age – trông trẻ hơn tuổi
• judge people by their appearance – đánh giá người khác qua vẻ bề ngoài
• trendy – hợp mốt, sành điệu

⚠️ Lỗi hay gặp: “I wear a new shirt” khi muốn nói hành động mặc vào. Mặc vào → put on; đang mặc → wear: I put on my shirt and left. / She is wearing a red dress.

👉 Bạn có hay “dress up” không? Trả lời 1 câu tiếng Anh dưới bình luận và lưu bài lại nhé!""",
 comment="""✅ ĐÁP ÁN
1. dress up
2. appearance
3. went out of fashion
4. trendy""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 07/07 – Writing Task 2: tìm ý nhanh khi bí ý ----------------
post("2027-07-07", "task2-tim-y-nhanh-khi-bi-y", "skill", "sky",
 "Writing Task 2: tìm ý nhanh trong 2 phút khi “bí ý” bằng 2 câu hỏi gợi mở",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="💡",
       title="Task 2 “bí ý”?\n**Tìm ý trong 2 phút**\nvới 2 câu hỏi",
       sub="Cách tìm ý nhanh, chọn ý mạnh và tránh ý lạc đề – ví dụ chủ đề Books & reading.",
       tags=["Writing Task 2", "Books & reading"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="2 phút đầu tiên sau khi đọc đề",
       items=[
        dict(t="Hỏi: AI bị ảnh hưởng?", d="cá nhân – gia đình – xã hội / nhà nước"),
        dict(t="Hỏi: Ở KHÍA CẠNH nào?", d="học tập, sức khoẻ, tiền bạc, thời gian, văn hoá…"),
        dict(t="Chọn 2 ý MẠNH nhất", d="ý bạn giải thích được và có ví dụ – không phải ý “nghe sang” nhất"),
        dict(t="Ghi từ khoá, không viết câu", d="giữ thời gian cho phần viết và soát lỗi"),
       ]),
  dict(type="text", heading="Ví dụ: tìm ý trong 2 phút", fs=26, label="📝 Is reading novels a waste of time for students?",
       paras=["**Học sinh (cá nhân):** vocabulary ↑, concentration ↑; hiểu cảm xúc, hoàn cảnh người khác.",
              "**Gia đình:** đọc cùng nhau → gắn kết; ít tranh cãi vì điện thoại.",
              "**Xã hội:** người trẻ sáng tạo, biết đồng cảm hơn.",
              "**Chọn 2 ý mạnh nhất:** ① ngôn ngữ & khả năng tập trung (dễ có ví dụ) ② đồng cảm (lập luận sâu)."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Ý nào dùng được, ý nào **lạc đề**?",
       instr="Đề: What are the benefits of learning a musical instrument for children?",
       qs=["Regular practice helps children learn to manage their time.",
           "Musical instruments are very expensive in many countries.",
           "Playing in a school band teaches children to work as a team.",
           "Many famous singers have never learned an instrument."],
       cta="Comment “dùng được” / “lạc đề” cho 1–4 – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💡 WRITING TASK 2 “BÍ Ý”? TÌM Ý TRONG 2 PHÚT VỚI 2 CÂU HỎI

Đọc đề xong mà đầu trống rỗng – cảm giác rất quen với nhiều bạn. Thay vì ngồi chờ “cảm hứng”, hãy tự hỏi 2 câu:

1️⃣ AI bị ảnh hưởng? → cá nhân, gia đình, xã hội / nhà nước
2️⃣ Ở KHÍA CẠNH nào? → học tập, sức khoẻ, tiền bạc, thời gian, văn hoá…

Sau đó:
3️⃣ Chọn 2 ý MẠNH nhất – ý bạn giải thích được và có ví dụ
4️⃣ Ghi từ khoá, không viết thành câu

⚠️ Lỗi hay gặp: chọn ý “nghe hay” nhưng không trả lời đúng câu hỏi. Đề hỏi LỢI ÍCH mà bạn viết về chi phí → lạc đề, ảnh hưởng trực tiếp đến Task Response.

💡 2 phút tìm ý không phải là mất thời gian – nó giúp bạn viết nhanh hơn và không phải dừng giữa chừng để nghĩ.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. dùng được (lợi ích: biết quản lý thời gian)
2. lạc đề (nói về chi phí, không phải lợi ích)
3. dùng được (lợi ích: làm việc nhóm)
4. lạc đề (không nói về lợi ích cho trẻ em)""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 08/07 – Cụm từ: khen và đáp lại lời khen ----------------
post("2027-07-08", "cum-tu-khen-va-dap-loi-khen", "phrase", "grape",
 "6 cụm từ khen ngợi và đáp lại lời khen tự nhiên",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="😊",
       title="Khen ai đó\n**thật tự nhiên**\nkhông chỉ “beautiful”",
       sub="6 cụm để khen và đáp lại lời khen – về trang phục, gu thẩm mỹ và tài năng.",
       tags=["Speaking", "Giao tiếp"]),
  dict(type="vocab", heading="**Khen** người khác", items=[
       dict(w="look sharp", pos="(phrase)", vi="trông bảnh bao, chỉn chu",
            col=["You look really sharp!"],
            ex="You **look really sharp** in that suit – are you going to an interview?"),
       dict(w="have an eye for", pos="(phrase)", vi="có con mắt tinh tế về …",
            col=["have a good eye for colour"],
            ex="You really **have an eye for** colour – your outfits always go together perfectly."),
       dict(w="a natural", pos="(n)", vi="người có năng khiếu bẩm sinh",
            col=["be a natural at sth"],
            ex="You've only had five guitar lessons? You're **a natural**!"),
  ]),
  dict(type="vocab", heading="**Đáp lại** lời khen", items=[
       dict(w="You're too kind.", pos="(phrase)", vi="Bạn quá khen rồi.",
            col=["Oh, you're too kind!"],
            ex="“Your English is amazing!” – “Oh, **you're too kind** – I still make lots of mistakes.”"),
       dict(w="Oh, this old thing?", pos="(phrase)", vi="Ôi, đồ cũ ấy mà (khiêm tốn, vui vẻ)",
            col=["this old thing"],
            ex="“I love your jacket!” – “**Oh, this old thing?** I've had it for years.”"),
       dict(w="I can't take all the credit", pos="(phrase)", vi="Không phải công của riêng mình đâu",
            col=["take (all) the credit for sth"],
            ex="“The cake looks amazing!” – “Thanks, but **I can't take all the credit**. My sister helped.”"),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="have an eye for • a natural • too kind • take all the credit",
       qs=["“Your speech was brilliant!” – “Oh, you're ______!”",
           "Look at these photos! You definitely ______ good angles.",
           "She'd never played tennis before, but she was ______.",
           "Our project won first prize, but I can't ______ – it was a team effort."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""😊 KHEN AI ĐÓ THẬT TỰ NHIÊN – KHÔNG CHỈ “BEAUTIFUL”

Khen và nhận lời khen là tình huống giao tiếp hằng ngày – và cũng rất hữu ích khi kể chuyện trong Speaking Part 2 (a person you admire, a talented friend…).

Khi khen người khác:
• look sharp – trông bảnh bao, chỉn chu
• have an eye for … – có con mắt tinh tế về …
• be a natural (at sth) – có năng khiếu bẩm sinh

Khi đáp lại lời khen:
• You're too kind. – Bạn quá khen rồi.
• Oh, this old thing? – Ôi, đồ cũ ấy mà.
• I can't take all the credit. – Không phải công của riêng mình đâu.

⚠️ Thói quen của nhiều người Việt: đáp lại lời khen bằng cách phủ nhận thẳng “No, no, I'm not good.” Với người nói tiếng Anh, chỉ cần “Thank you!” hoặc một câu khiêm tốn nhẹ nhàng như trên là đủ.

👉 Hãy khen một người bạn bằng 1 cụm trong bài dưới phần bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. too kind
2. have an eye for
3. a natural
4. take all the credit""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 09/07 – Bài mẫu Task 2: ca sĩ có phải làm gương? ----------------
post("2027-07-09", "bai-mau-task2-ca-si-lam-guong", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree or disagree: ca sĩ nổi tiếng có trách nhiệm làm gương cho giới trẻ?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🎤",
       title="Ca sĩ nổi tiếng\nphải **làm gương**?\nbài mẫu Band 7",
       sub="Đề tự soạn dạng Agree or disagree – dàn ý, thân bài mẫu và cụm từ dùng lại được.",
       tags=["Writing Task 2", "Music"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people believe that famous singers and musicians have a responsibility to act as role models for young people. To what extent do you agree or disagree?__",
              "**Quan điểm:** đồng ý phần lớn.",
              "**Body 1 – Vì sao đồng ý:** ảnh hưởng rất lớn đến người hâm mộ trẻ tuổi.",
              "**Body 2 – Nhượng bộ:** nghệ sĩ cũng có đời tư; bố mẹ, thầy cô mới là tấm gương chính."]),
  dict(type="text", heading="Thân bài 1 – **Vì sao đồng ý**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**The main reason I agree is that** pop stars **wield enormous influence over** their young fans. Teenagers often copy the way their idols dress, speak and even think, and a single post can reach millions of followers within hours.",
              "**Given this reach**, a singer who **makes light of** bullying may lead fans to see such behaviour as acceptable. **Conversely**, artists who speak openly about mental health can **set a positive example for** an entire generation."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Agree / Disagree",
       items=[
        dict(t="The main reason I agree is that …", d="câu mở đoạn nêu thẳng lý do đồng ý"),
        dict(t="wield enormous influence over …", d="có sức ảnh hưởng rất lớn đến …"),
        dict(t="Given this reach, …", d="Với mức độ lan toả như vậy, …"),
        dict(t="make light of sth", d="xem nhẹ, đùa cợt về (chuyện nghiêm trọng)"),
        dict(t="set a positive example for …", d="làm gương tích cực cho …"),
       ]),
 ],
 caption="""🎤 BÀI MẪU WRITING TASK 2: CA SĨ NỔI TIẾNG CÓ PHẢI LÀM GƯƠNG?

Đề (tự soạn): Some people believe that famous singers and musicians have a responsibility to act as role models for young people. To what extent do you agree or disagree?

Quan điểm trong bài mẫu: ĐỒNG Ý phần lớn.

Dàn ý gọn:
• Body 1 – Vì sao đồng ý: nghệ sĩ có ảnh hưởng rất lớn đến người hâm mộ trẻ
• Body 2 – Nhượng bộ: nghệ sĩ cũng có đời tư; bố mẹ, thầy cô mới là tấm gương chính

Điểm hay của đoạn thân bài mẫu:
• Câu mở đoạn nêu thẳng lý do: The main reason I agree is that…
• Lập luận theo chuỗi: ảnh hưởng lớn → hành vi xấu dễ bị bắt chước → hành vi tốt cũng lan toả
• Ví dụ GIẢ ĐỊNH (a singer who…) – an toàn hơn việc nêu tên một ca sĩ thật kèm thông tin không chắc chắn

⚠️ Lỗi hay gặp: dùng “idol” trong mọi câu. Thay bằng pop stars, artists, famous musicians, public figures để bài viết đa dạng hơn.

👉 Thử viết câu chủ đề cho Body 2 (nhượng bộ) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 2:
“Admittedly, singers are entertainers, not teachers, and it may be unfair to expect them to be perfect in their private lives. Moreover, parents and teachers, who interact with children every day, arguably have a far greater influence on their values.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 10/07 – Bài mẫu Task 2: tài trợ ngành điện ảnh ----------------
post("2027-07-10", "bai-mau-task2-tai-tro-dien-anh", "writing", "cream",
 "Bài mẫu Writing Task 2 Discuss both views: nhà nước có nên tài trợ ngành điện ảnh?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🎞️",
       title="Nhà nước có nên\n**tài trợ điện ảnh?**\nbài mẫu Band 8",
       sub="Đề tự soạn dạng Discuss both views – dàn ý, thân bài mẫu và cụm từ C1.",
       tags=["Writing Task 2", "Films & TV"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people think governments should provide financial support for their country's film industry, while others believe this money would be better spent elsewhere. Discuss both views and give your opinion.__",
              "**Body 1 – Không nên:** ngân sách có hạn; y tế, giáo dục cấp thiết hơn.",
              "**Body 2 – Nên (quan điểm cá nhân):** giữ gìn bản sắc; cạnh tranh với phim nước ngoài; quảng bá đất nước."]),
  dict(type="text", heading="Thân bài 2 – **Quan điểm của tôi**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**Nevertheless, I would side with those who** favour public funding. Without state support, domestic studios **would be no match for** Hollywood blockbusters, which enjoy vast marketing budgets. Local audiences might then rarely **see their own language and history reflected on screen**.",
              "**Moreover**, a successful national film can **act as a powerful advertisement for** a country, drawing tourists to its filming locations and **generating revenue that may far exceed** the original investment."]),
  dict(type="list", pill="📌 CỤM TỪ C1", heading="Dùng lại cho đề Discuss both views",
       items=[
        dict(t="I would side with those who …", d="tôi đồng tình với những người …"),
        dict(t="be no match for …", d="không thể địch lại …"),
        dict(t="see sth reflected on screen", d="thấy … được phản ánh trên màn ảnh"),
        dict(t="act as a powerful advertisement for …", d="là một cách quảng bá hiệu quả cho …"),
        dict(t="generate revenue that may far exceed …", d="tạo ra nguồn thu có thể vượt xa …"),
       ]),
 ],
 caption="""🎞️ BÀI MẪU WRITING TASK 2: NHÀ NƯỚC CÓ NÊN TÀI TRỢ ĐIỆN ẢNH?

Đề (tự soạn): Some people think governments should provide financial support for their country's film industry, while others believe this money would be better spent elsewhere. Discuss both views and give your opinion.

Dàn ý gọn:
• Body 1 – Quan điểm 1: ngân sách có hạn, y tế và giáo dục cấp thiết hơn
• Body 2 – Quan điểm 2 (cũng là quan điểm của người viết): giữ gìn bản sắc, cạnh tranh với phim nước ngoài, quảng bá đất nước

Điểm “ăn tiền” của đoạn thân bài mẫu:
• Câu mở đoạn nêu rõ quan điểm cá nhân: I would side with those who…
• Lập luận theo chuỗi: không có hỗ trợ → không địch nổi phim bom tấn → khán giả hiếm khi thấy văn hoá của mình trên màn ảnh
• Khẳng định có chừng mực: may far exceed (không viết “will definitely”)

⚠️ Lỗi hay gặp: viết đoạn trình bày quan điểm mình KHÔNG theo còn dài và thuyết phục hơn đoạn của chính mình. Hãy trình bày công bằng, nhưng để lập luận mạnh nhất nằm ở phần quan điểm của bạn.

👉 Thử viết câu chủ đề cho Body 1 (quan điểm phản đối) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 1:
“On the one hand, opponents of state funding argue that public money is limited and should be directed towards more pressing needs. In a country where many hospitals are overcrowded and rural schools lack basic facilities, spending millions on films may seem difficult to justify.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 11/07 – Thử thách: giới từ khi nói về phim, sách, nhạc ----------------
post("2027-07-11", "thu-thach-gioi-tu-phim-sach-nhac", "quiz", "ink",
 "Thử thách 8 câu: chọn giới từ đúng khi nói về phim, sách và âm nhạc",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="on TV hay in TV?\n**8 câu giới từ**\nphim, sách & nhạc",
       sub="Những giới từ nhỏ nhưng sai rất nhiều khi nói về sở thích trong Speaking Part 1.",
       tags=["Speaking Part 1", "Films & Books"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn giới từ **đúng**",
       qs=[dict(q="I watched the final match ______ TV.", opts=["in", "on", "at"]),
           dict(q="We saw the new superhero film ______ the cinema last night.", opts=["at", "on", "by"]),
           dict(q="I heard an interview with the singer ______ the radio.", opts=["in", "by", "on"]),
           dict(q="My favourite novel is a story ______ a girl who travels back in time.", opts=["about", "with", "for"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="There's a great scene ______ the film where the two brothers meet again.", opts=["on", "in", "at"]),
           dict(q="This song is ______ my favourite band.", opts=["of", "at", "by"]),
           dict(q="The series is available ______ several streaming platforms.", opts=["on", "in", "at"]),
           dict(q="The answer is ______ page 45 of the textbook.", opts=["in", "at", "on"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="Giới từ hay dùng nhất",
       cols=["Giới từ", "Đi với"],
       rows=[["on", "TV, the radio, a platform, page 45"],
             ["at", "the cinema, a concert"],
             ["in", "a film, a book, a song (cảnh, chi tiết bên trong)"],
             ["by", "tác giả, ca sĩ, đạo diễn: a song by…"],
             ["about", "nội dung: a film about…"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: ON TV HAY IN TV? 8 CÂU GIỚI TỪ

“I watched it in TV”, “a song of my favourite band”, “The answer is in page 45”… Giới từ nhỏ xíu nhưng sai rất nhiều khi nói về phim, sách và âm nhạc trong Speaking Part 1.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

Giới từ hay dùng nhất:
• on – TV, the radio, a streaming platform, page 45
• at – the cinema, a concert
• in – a film, a book, a song (cảnh, chi tiết bên trong)
• by – tác giả, ca sĩ, đạo diễn: a song by…
• about – nội dung: a film about…

⚠️ Lỗi phổ biến nhất: “a song of + ca sĩ”. Người bản xứ nói “a song by …” (ca sĩ thể hiện / sáng tác).

👉 Lưu bài lại và trả lời câu “What did you last watch on TV?” bằng 1 câu tiếng Anh nhé!""",
 comment="""✅ ĐÁP ÁN
1. B – on TV
2. A – at the cinema
3. C – on the radio
4. A – a story about
5. B – in the film
6. C – by my favourite band
7. A – on streaming platforms
8. C – on page 45""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T2 12/07 – Ngữ pháp: while / whereas / on the other hand ----------------
post("2027-07-12", "while-whereas-on-the-other-hand", "grammar", "navy",
 "while / whereas / on the other hand: nối hai ý tương phản đúng cách",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="↔️",
       title="while, whereas hay\n**on the other hand?**\ndùng sao cho đúng",
       sub="3 cách nối hai ý TƯƠNG PHẢN – đúng dấu câu, đúng vị trí, dùng cho Task 1 & Task 2.",
       tags=["Writing Task 1", "Writing Task 2"]),
  dict(type="compare", pill="① KHÔNG TÁCH CÂU  •  ② KHÔNG THÊM BUT",
       heading="while / whereas nối **trong một câu**",
       rows=[
        dict(label="① while / whereas nối hai mệnh đề trong MỘT câu",
             bad="Teenagers prefer streaming. Whereas older people still watch live TV.",
             good="Teenagers prefer streaming, **whereas** older people still watch live TV.",
             note="“Whereas …” đứng riêng thành câu như trên là câu thiếu thành phần."),
        dict(label="② Đã có while / whereas thì không thêm but",
             bad="Whereas TV is free, but cinema tickets are expensive.",
             good="**Whereas** TV is free, cinema tickets are expensive.",
             note="Lỗi “dịch từng chữ” kiểu “trong khi…, nhưng…”."),
       ]),
  dict(type="compare", pill="③ ON THE OTHER HAND  •  ④ ON THE CONTRARY",
       heading="on the other hand nối **hai câu**",
       rows=[
        dict(label="③ On the other hand, … mở đầu câu mới",
             bad="E-books are cheap, on the other hand, printed books are nicer to hold.",
             good="E-books are cheap. **On the other hand,** printed books are nicer to hold.",
             note="Đây là trạng từ liên kết, không phải liên từ → dùng sau dấu chấm hoặc chấm phẩy."),
        dict(label="④ On the contrary ≠ On the other hand",
             bad="The film was rather long. On the contrary, the acting was superb.",
             good="The film was rather long. **On the other hand,** the acting was superb.",
             note="On the contrary = điều vừa nói là SAI: It wasn't boring. On the contrary, it was gripping."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Sửa lỗi trong mỗi câu",
       instr="Mỗi câu có 1 lỗi về cách nối ý tương phản.",
       qs=["Whereas audiobooks are convenient, but some people find them hard to follow.",
           "Streaming is cheap, on the other hand, it can be addictive.",
           "The concert wasn't disappointing. On the other hand, it was the best I've ever been to.",
           "Older people read newspapers. Whereas younger people get news from social media."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""↔️ WHILE, WHEREAS HAY ON THE OTHER HAND?

Cả ba đều dùng để nói về sự tương phản – nên rất hay xuất hiện trong Task 1 (so sánh hai nhóm số liệu) và Task 2 (hai mặt của vấn đề). Nhưng cách dùng thì khác hẳn nhau.

4 điểm cần nhớ:
① while / whereas nối hai mệnh đề trong MỘT câu
→ Teenagers prefer streaming, whereas older people still watch live TV.
② Đã có while / whereas thì KHÔNG thêm “but”
→ Whereas TV is free, cinema tickets are expensive.
③ On the other hand mở đầu câu mới (sau dấu chấm hoặc chấm phẩy)
→ E-books are cheap. On the other hand, printed books are nicer to hold.
④ On the contrary ≠ On the other hand
→ On the contrary dùng để bác bỏ điều vừa nói: It wasn't boring. On the contrary, it was gripping.

⚠️ Lỗi “dịch từng chữ” rất phổ biến: “Trong khi…, nhưng…” → Whereas…, but… ❌

👉 Sửa 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài để ôn!""",
 comment="""✅ ĐÁP ÁN
1. Whereas audiobooks are convenient, some people find them hard to follow. (bỏ “but”)
2. Streaming is cheap. On the other hand, it can be addictive. (hoặc dùng dấu chấm phẩy: cheap; on the other hand, …)
3. …wasn't disappointing. On the contrary, it was the best I've ever been to.
4. Older people read newspapers, whereas younger people get news from social media.""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 13/07 – Từ vựng: Ageing population ----------------
post("2027-07-13", "tu-vung-ageing-population-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Ageing population Band 7",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="👴",
       title="Chủ đề **Ageing**\n6 cụm từ Band 7\nngoài “old people”",
       sub="Từ vựng về dân số già và cuộc sống tuổi già – dùng cho Task 2 và Speaking Part 3.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Xu hướng **dân số**", items=[
       dict(w="a greying population", pos="(n phr)", vi="dân số đang già đi",
            col=["a rapidly greying population"],
            ex="Countries with **a rapidly greying population** will need more doctors who specialise in old age."),
       dict(w="the dependency ratio", pos="(n)", vi="tỉ lệ phụ thuộc (người không làm việc / người lao động)",
            col=["a rising dependency ratio"],
            ex="**A rising dependency ratio** means fewer workers are supporting each retiree."),
       dict(w="raise the retirement age", pos="(phrase)", vi="nâng tuổi nghỉ hưu",
            col=["raise the retirement age gradually"],
            ex="Several governments have decided to **raise the retirement age** gradually."),
  ]),
  dict(type="vocab", heading="Cuộc sống **tuổi già**", items=[
       dict(w="age gracefully", pos="(v phr)", vi="già đi một cách vui khoẻ, duyên dáng",
            col=["age gracefully"],
            ex="My grandparents have **aged gracefully**, staying active and curious about the world."),
       dict(w="social isolation", pos="(n)", vi="sự cô lập, tách biệt khỏi xã hội",
            col=["combat social isolation"],
            ex="Community clubs can help **combat social isolation** among older people."),
       dict(w="active ageing", pos="(n)", vi="già hoá chủ động (vẫn vận động, tham gia xã hội)",
            col=["promote active ageing"],
            ex="Free exercise classes for retirees help **promote active ageing**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="greying • dependency ratio • age gracefully • social isolation",
       qs=["Regular phone calls from family can reduce ______ among elderly people.",
           "A ______ population puts more pressure on the healthcare system.",
           "As the ______ rises, each worker has to support more retired people.",
           "Staying active and positive can help people ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""👴 CHỦ ĐỀ AGEING POPULATION: 6 CỤM TỪ BAND 7 NGOÀI “OLD PEOPLE”

Dân số già hoá là chủ đề Task 2 ngày càng phổ biến, và cũng hay xuất hiện ở Speaking Part 3 (family, elderly people, retirement…).

Xu hướng dân số:
• a greying population – dân số đang già đi
• a rising dependency ratio – tỉ lệ phụ thuộc tăng
• raise the retirement age – nâng tuổi nghỉ hưu

Cuộc sống tuổi già:
• age gracefully – già đi vui khoẻ, duyên dáng
• combat social isolation – chống lại sự cô lập xã hội
• promote active ageing – thúc đẩy già hoá chủ động

⚠️ Lỗi hay gặp: “the olds”, “the elders people”. Dùng: older people, the elderly (không thêm “people” sau “the elderly”), senior citizens.

👉 Ông bà bạn có “age gracefully” không? Kể 1 câu tiếng Anh dưới bình luận và lưu bài lại nhé!""",
 comment="""✅ ĐÁP ÁN
1. social isolation
2. greying
3. dependency ratio
4. age gracefully""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 14/07 – Nâng band Speaking Part 1: Films & TV ----------------
post("2027-07-14", "nang-band-speaking-part1-films-tv", "upgrade", "cream",
 "Một câu hỏi – ba band: nâng câu trả lời Speaking Part 1 chủ đề Films & TV",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="📺",
       title="Speaking Part 1\nBand 5.5 → **Band 7**\nchủ đề Films & TV",
       sub="Cùng một câu hỏi – ba cách trả lời. Xem bạn đang ở bậc nào.",
       tags=["Speaking Part 1", "Films & TV"]),
  dict(type="ladder", heading="Q1: Xem phim **ở nhà hay ngoài rạp?**",
       context="Do you prefer watching films at home or at the cinema?",
       steps=[
        dict(band="5.5", text="I like at home because it is cheap and I can watch anytime.", why="“like at home” thiếu động từ; trả lời cụt"),
        dict(band="6.5", text="I prefer watching films at home because it's cheaper and more comfortable.", why="đúng, rõ – nhưng chưa có chi tiết riêng"),
        dict(band="7.0", text="**Definitely at home.** I can **curl up on the sofa**, pause whenever I want, and I'm not **distracted by** people chatting behind me.", why="trả lời thẳng + chi tiết sống động + cụm tự nhiên"),
       ]),
  dict(type="ladder", heading="Q2: Hồi nhỏ bạn **hay xem gì?**",
       context="What kind of TV programmes did you watch as a child?",
       steps=[
        dict(band="5.5", text="When I was child, I watch cartoon every day.", why="lỗi mạo từ, thì, số nhiều"),
        dict(band="6.5", text="When I was a child, I watched cartoons every day after school.", why="đúng ngữ pháp, nhưng mới dừng ở liệt kê"),
        dict(band="7.0", text="**Mostly cartoons.** I **was glued to the screen** every afternoon, and I **would** even **rush through** my homework so I didn't miss an episode.", why="would + V kể thói quen cũ + cụm sinh động"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước từ 5.5 lên 7",
       items=[
        dict(t="Trả lời thẳng ngay câu đầu", d="Definitely at home. / Mostly cartoons."),
        dict(t="Thêm một chi tiết “có hình ảnh”", d="curl up on the sofa / glued to the screen"),
        dict(t="Dùng would để kể thói quen ngày xưa", d="I would rush through my homework …"),
        dict(t="Thử: “Do you watch the same programmes as your parents?”", d="Comment câu trả lời của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""📺 SPEAKING PART 1: CÙNG MỘT CÂU HỎI, VÌ SAO 5.5 VÀ 7.0?

Part 1 chủ đề Films & TV nghe thì dễ, nhưng câu trả lời “I like at home because it is cheap” vừa sai ngữ pháp vừa quá chung chung.

3 điểm khác biệt:

1️⃣ Trả lời thẳng ngay câu đầu
“Definitely at home.” / “Mostly cartoons.” – ngắn, tự nhiên như hội thoại thật

2️⃣ Thêm một chi tiết “có hình ảnh”
curl up on the sofa, be glued to the screen, not be distracted by people chatting

3️⃣ Dùng “would” để kể thói quen trong quá khứ
“I would even rush through my homework so I didn't miss an episode.”

⚠️ Lỗi band 5 rất hay gặp: “When I was child” → When I was A child; và quên chia quá khứ: “I watch” → I watched.

✍️ Thử thách: trả lời câu “Do you watch the same programmes as your parents?” theo 3 bước trên và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý câu trả lời Band 7:
“Not really. My parents are into news and documentaries, whereas I mostly watch dramas on my phone. We do sit down together for the occasional football match, though – that's probably the only thing we all agree on!”""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T5 15/07 – Bài mẫu Speaking Part 3: Reading habits ----------------
post("2027-07-15", "speaking-part3-reading-habits", "speaking", "grape",
 "Bài mẫu Speaking Part 3: Reading habits",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="📖",
       title="Part 3:\n**Reading habits**\ntrả lời như Band 8",
       sub="4 câu hỏi Part 3 về thói quen đọc – trả lời mẫu có lập luận, ví dụ và sắc thái.",
       tags=["Speaking Part 3", "Books & reading"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Why do some young people no longer read for pleasure?__",
              "I suspect it's **less about a lack of interest and more about** competition for their attention. A novel has to compete with endless short videos, and reading **demands a level of focus** that many teenagers aren't used to.",
              "__Q: Should parents make their children read?__",
              "Parents can **lead by example** – kids who see their parents reading tend to **pick up the habit** naturally. But forcing it **tends to backfire**; reading should feel like **a treat, not a chore**."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Are libraries still important in the digital age?__",
              "**Arguably more than ever.** They're one of the few public spaces where you don't have to spend money, and for families who can't afford books, they **level the playing field**.",
              "__Q: Is reading on a screen as good as reading a printed book?__",
              "**Not entirely.** Screens are great for skimming the news, but for long, complex texts, I find paper **makes it easier to absorb** information – partly because there are fewer distractions."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho nhiều chủ đề Part 3",
       items=[
        dict(t="It's less about X and more about Y", d="vấn đề không hẳn là X mà là Y"),
        dict(t="lead by example", d="làm gương"),
        dict(t="backfire", d="phản tác dụng"),
        dict(t="a treat, not a chore", d="một niềm vui, không phải việc bắt buộc"),
        dict(t="level the playing field", d="tạo cơ hội ngang bằng cho mọi người"),
       ]),
 ],
 caption="""📖 BÀI MẪU SPEAKING PART 3: READING HABITS

Part 3 không hỏi “Do you like reading?” như Part 1 – giám khảo muốn nghe bạn PHÂN TÍCH: vì sao, nên hay không, tương lai ra sao.

4 câu hỏi mẫu:
• Why do some young people no longer read for pleasure?
• Should parents make their children read?
• Are libraries still important in the digital age?
• Is reading on a screen as good as reading a printed book?

Điểm “ăn tiền” trong câu trả lời mẫu:
• Mở đầu có sắc thái: I suspect… / Arguably more than ever. / Not entirely.
• Có lập luận + ví dụ, không chỉ nêu ý kiến
• Cụm từ tự nhiên: lead by example, backfire, a treat not a chore, level the playing field

💡 Mẹo: cấu trúc “It's less about X and more about Y” giúp bạn trả lời câu “Why…?” sâu hơn hẳn – vì bạn vừa bác bỏ một lý do quen thuộc, vừa đưa ra lý do của mình.

👉 Theo bạn, vì sao giới trẻ ít đọc sách hơn? Trả lời bằng tiếng Anh dưới bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng cấu trúc “It's less about… and more about…” để trả lời câu “Why do people stop playing sports as they get older?”
Gợi ý: “I think it's less about a lack of energy and more about a lack of time…”""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T6 16/07 – Cách làm Reading Short-answer questions ----------------
post("2027-07-16", "reading-short-answer-questions", "skill", "sky",
 "Reading Short-answer questions: 4 bước + bài luyện thư viện di động",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="📝",
       title="Reading:\n**Short-answer**\nquestions",
       sub="Dạng trả lời ngắn “NO MORE THAN TWO WORDS” – 4 bước + bài luyện ngắn.",
       tags=["Reading", "Books & reading"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc giới hạn số từ trước tiên", d="NO MORE THAN TWO WORDS → viết 3 từ là sai, dù đúng ý"),
        dict(t="Gạch chân từ để hỏi", d="Who → người; What type → loại; How many → con số"),
        dict(t="Tìm từ khoá dễ quét", d="tên riêng, con số, năm – rồi đọc kỹ câu xung quanh"),
        dict(t="Chép đúng từ trong bài", d="không đổi dạng từ, soát chính tả"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn văn ngắn", fs=26, label="📖 READING (tự viết)",
       paras=["In 2018, a small town in the north of England turned an old school bus into a mobile library. Twice a week, the bus visits villages that have no bookshop.",
              "Its most frequent users are retired people, who often borrow detective novels. The project was started by a local teacher, but it is now run entirely by volunteers."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="NO MORE THAN TWO WORDS",
       instr="Trả lời bằng từ lấy trong đoạn văn.",
       qs=["What vehicle was turned into the library?",
           "Who uses the library most often?",
           "What type of books do these users often borrow?",
           "Who runs the project now?"],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""📝 READING SHORT-ANSWER QUESTIONS: ĐÚNG Ý MÀ VẪN SAI?

Dạng Short-answer questions trông rất dễ: đọc câu hỏi, tìm thông tin, trả lời ngắn. Nhưng nhiều bạn vẫn mất điểm vì viết thừa từ.

4 bước:
1️⃣ Đọc giới hạn số từ trước tiên: NO MORE THAN TWO WORDS → 3 từ là sai
2️⃣ Gạch chân từ để hỏi: Who → người; What type → loại; How many → con số
3️⃣ Tìm từ khoá dễ quét: tên riêng, con số, năm
4️⃣ Chép đúng từ trong bài, soát chính tả

⚠️ Bẫy trong bài luyện: câu 1 nếu viết “an old school bus” là 4 từ → sai. Chỉ cần “school bus”.

💡 Mẹo: mạo từ (a, an, the) và tính từ không cần thiết thường có thể bỏ để vừa giới hạn từ – miễn là câu trả lời vẫn đúng ý.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. (a) school bus
2. retired people
3. detective novels
4. volunteers""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T7 17/07 – Task 1 Table: tỉ lệ người trên 65 tuổi ----------------
post("2027-07-17", "task1-table-ti-le-nguoi-tren-65", "task1", "sky",
 "Bài mẫu Writing Task 1 Table: tỉ lệ người từ 65 tuổi trở lên ở 5 quốc gia",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="📋",
       title="Table:\n**Người trên 65 tuổi**\nở 5 quốc gia",
       sub="Bảng số liệu minh hoạ + bài mẫu: chọn số liệu nổi bật thay vì liệt kê cả bảng.",
       tags=["Writing Task 1", "Table"]),
  dict(type="table", pill="ĐỀ BÀI – TABLE", heading="Proportion of the population aged 65 and over",
       cols=["Country", "2000", "2025"],
       rows=[["Country A", "17%", "29%"],
             ["Country B", "12%", "21%"],
             ["Country C", "16%", "18%"],
             ["Country D", "6%", "11%"],
             ["Country E", "4%", "5%"]],
       tip="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, the proportion of older people **rose in all five countries**, with Country A **having the oldest population in both years**. However, **the scale of the increase varied considerably**.",
              "Countries A and B **saw the most significant increases**. **The share of over-65s** in Country A rose from 17% to 29%, while the figure for Country B **climbed from** 12% **to** 21%. **In contrast**, Country C, which had **the second-oldest population** in 2000 (16%), recorded only **a slight rise, to** 18%."]),
  dict(type="list", pill="📌 CỤM TỪ CHO TABLE", heading="Dùng lại cho bảng số liệu",
       items=[
        dict(t="the scale of the increase varied considerably", d="mức tăng rất khác nhau giữa các nhóm"),
        dict(t="see the most significant increases", d="có mức tăng đáng kể nhất"),
        dict(t="the share of over-65s", d="tỉ lệ người trên 65 tuổi"),
        dict(t="the second-oldest population", d="dân số già thứ hai"),
        dict(t="record only a slight rise, to …", d="chỉ tăng nhẹ, lên mức …"),
       ]),
 ],
 caption="""📋 BÀI MẪU WRITING TASK 1 – TABLE: TỈ LỆ NGƯỜI TỪ 65 TUỔI TRỞ LÊN

Đề: Bảng thể hiện tỉ lệ dân số từ 65 tuổi trở lên ở 5 quốc gia năm 2000 và 2025. (Số liệu minh hoạ)

Với dạng Table, lỗi lớn nhất là LIỆT KÊ cả bảng từ trên xuống dưới. Hãy nhóm số liệu:
• Overview: tỉ lệ tăng ở cả 5 nước; A già nhất ở cả hai năm; mức tăng rất khác nhau
• Body 1: nhóm tăng mạnh (A, B) và trường hợp đặc biệt (C – từng già thứ hai nhưng tăng rất ít)
• Body 2: hai nước có dân số trẻ nhất (D, E)

⚠️ Lỗi hay gặp: “Country A increased from 17% to 29%” – thứ tăng là TỈ LỆ người cao tuổi, không phải cả quốc gia. Viết: The share of over-65s in Country A rose…

Cụm từ dùng lại được:
• the scale of the increase varied considerably
• see the most significant increases
• the second-oldest population
• record only a slight rise, to …

👉 Thử viết Body 2 (Country D và E) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“The two youngest populations changed relatively little. In Country D, the proportion of people aged 65 and over almost doubled, from 6% to 11%, whereas in Country E it increased by just one percentage point, to 5%.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 18/07 – Thử thách: tổng ôn 5 điểm ngữ pháp ----------------
post("2027-07-18", "thu-thach-tong-on-ngu-phap-thang-7", "quiz", "ink",
 "Thử thách 8 câu: tổng ôn 5 điểm ngữ pháp (suggest, have sth done, which, whereas, It is + adj)",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="Tổng ôn ngữ pháp\n**5 điểm – 8 câu**\nbạn nhớ được mấy?",
       sub="suggest + V-ing, have sth done, “, which…”, whereas, It is + adj – ôn lại trong 5 phút.",
       tags=["Writing", "Speaking"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn đáp án **đúng**",
       qs=[dict(q="My teacher suggested ______ more English podcasts.", opts=["listening to", "to listen to", "me to listen to"]),
           dict(q="I need to get my bike ______ before the trip.", opts=["repair", "repaired", "repairing"]),
           dict(q="People are living longer, ______ means more care will be needed.", opts=["that", "what", "which"]),
           dict(q="______ my sister loves rock music, I prefer jazz.", opts=["Whereas", "On the other hand", "However"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="It was kind ______ you to lend me your notes.", opts=["for", "of", "to"]),
           dict(q="The coach insisted ______ training twice a week.", opts=["on", "to", "for"]),
           dict(q="We are having our kitchen ______ next month.", opts=["painting", "paint", "painted"]),
           dict(q="It is worth ______ the book before you see the film.", opts=["to read", "reading", "read"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 TÓM TẮT", heading="5 điểm ngữ pháp trong 5 tuần",
       cols=["Điểm ngữ pháp", "Công thức"],
       rows=[["suggest / recommend", "+ V-ing  hoặc  + that + S + V"],
             ["Thể sai khiến", "have / get + vật + V3/ed"],
             ["which nối cả mệnh đề", "…, which + V (số ít)"],
             ["while / whereas", "nối 2 vế trong 1 câu – không thêm but"],
             ["It is + adj", "for sb to V / of sb to V / worth + V-ing"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: TỔNG ÔN 5 ĐIỂM NGỮ PHÁP

5 tuần qua, mỗi thứ Hai chúng ta đã học một điểm ngữ pháp nâng band. Hôm nay ôn lại tất cả trong 8 câu – làm nhanh trong 5 phút xem bạn còn nhớ bao nhiêu nhé!

Luật chơi: mỗi câu chọn 1 đáp án A / B / C, rồi comment số câu bạn đúng.

Tóm tắt 5 điểm:
• suggest / recommend + V-ing hoặc + that + S + V
• Thể sai khiến: have / get + vật + V3/ed
• “, which…” thay cho cả mệnh đề phía trước
• while / whereas nối 2 vế trong 1 câu; On the other hand mở câu mới
• It is + adj + for sb to V / of sb to V; It is worth + V-ing

⚠️ Sai từ 3 câu trở lên? Đừng lo – kéo lại các bài thứ Hai trên trang để ôn đúng phần mình còn yếu.

👉 Lưu bài này làm “phiếu ôn tập” trước khi luyện Writing nhé!""",
 comment="""✅ ĐÁP ÁN
1. A – suggested listening to
2. B – get my bike repaired
3. C – which means
4. A – Whereas
5. B – kind of you
6. A – insisted on training
7. C – having our kitchen painted
8. B – worth reading""",
 tags="#NguPhapIELTS #IELTSWriting"),

]
