"""Batch a10 – 31 bài ảnh Fanpage, 01/11/2027 → 01/12/2027."""
from kit_anh import post, pdf_post

POSTS = [
# ---------------- T2 01/11 – Ngữ pháp: Unless / provided that / as long as ----------------
post("2027-11-01", "unless-provided-that-as-long-as", "grammar", "navy",
 "Unless, provided that, as long as: nói “trừ khi / miễn là” cho đúng",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔑",
       title="Unless, provided that\n**as long as**\ndùng sao cho đúng?",
       sub="3 cách nói “trừ khi… / miễn là…” giúp câu điều kiện đa dạng và chính xác hơn.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="compare", pill="① UNLESS = IF … NOT",
       heading="**Unless** đã mang nghĩa phủ định",
       rows=[
        dict(label="① Không thêm “not” sau unless",
             bad="Unless students don't get enough sleep, they will find it hard to focus.",
             good="**Unless** students **get** enough sleep, they will find it hard to focus.",
             note="Unless = if … not → mệnh đề sau unless để ở dạng khẳng định."),
        dict(label="② Không dùng “will” sau unless",
             bad="Ocean pollution will get worse unless governments will act now.",
             good="Ocean pollution will get worse **unless** governments **act** now.",
             note="Giống mệnh đề If: nói về tương lai nhưng dùng hiện tại đơn."),
       ]),
  dict(type="compare", pill="③ PROVIDED THAT  •  ④ UNLESS ≠ EXCEPT",
       heading="Hai chỗ **dễ nhầm nghĩa** nhất",
       rows=[
        dict(label="③ “Miễn là” = provided (that) / as long as – KHÔNG phải “if only”",
             bad="Video games can be educational if only they are carefully designed.",
             good="Video games can be educational **provided that** they are carefully designed.",
             note="If only = “giá mà”. Provided that trang trọng (Writing); as long as tự nhiên (Speaking)."),
        dict(label="④ Unless + mệnh đề; except + danh từ",
             bad="I study at the library every day unless Sundays.",
             good="I study at the library every day **except (on) Sundays**.",
             note="Hoặc: …every day **unless it's** Sunday. Sau unless phải có S + V."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chọn từ đúng",
       instr="Mỗi câu chỉ có một đáp án đúng.",
       qs=[dict(q="You won't improve your listening ______ you practise regularly.", opts=["unless", "provided that", "except"]),
           dict(q="Space tourism could take off ______ ticket prices fall dramatically.", opts=["except", "provided that", "unless"]),
           dict(q="The library is open every day ______ public holidays.", opts=["unless", "if only", "except"]),
           dict(q="Online games are harmless ______ players keep their spending under control.", opts=["if only", "as long as", "unless"])],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔑 UNLESS, PROVIDED THAT, AS LONG AS – NÓI “TRỪ KHI / MIỄN LÀ” CHO ĐÚNG

Ngoài “If…”, ba cách nói này giúp câu điều kiện trong Writing và Speaking đa dạng hơn. Nhưng chỉ cần nhầm một chút là câu đổi nghĩa hoàn toàn.

4 điểm cần nhớ:
① Unless = if … not → không thêm “not” phía sau: Unless students get enough sleep, …
② Sau unless không dùng “will”: … unless governments act now.
③ “Miễn là” = provided (that) / as long as. “If only” lại có nghĩa “giá mà”.
④ Unless + mệnh đề (S + V); except + danh từ: every day except Sundays.

💡 Mẹo chọn từ: provided that hợp với Writing Task 2 (trang trọng), as long as tự nhiên hơn khi nói.

⚠️ Lỗi hay gặp: “Unless you don't hurry, you'll miss the bus.” → Unless you hurry, …

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài lại để ôn khi luyện Task 2!""",
 comment="""✅ ĐÁP ÁN
1. A – unless (= if you don't practise)
2. B – provided that (= miễn là)
3. C – except + danh từ (public holidays)
4. B – as long as (= miễn là)""",
 tags="#NguPhapIELTS #WritingTask2"),

# ---------------- T3 02/11 – Từ vựng: Space exploration ----------------
post("2027-11-02", "tu-vung-space-exploration-c1", "vocab", "mint",
 "6 cụm từ C1 chủ đề Space exploration cho Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🚀",
       title="Chủ đề **Space**\n6 cụm từ C1\nthay cho “go to space”",
       sub="Space exploration – từ vựng đúng sắc thái cho Writing Task 2 & Speaking Part 3.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Khám phá vũ trụ: **lợi ích**", items=[
       dict(w="uncharted territory", pos="(n)", vi="vùng chưa ai khám phá; lĩnh vực hoàn toàn mới",
            col=["venture into uncharted territory"],
            ex="Crewed missions to Mars would take humanity into **uncharted territory**."),
       dict(w="spin-off", pos="(n)", vi="công nghệ / sản phẩm phát sinh từ một nghiên cứu",
            col=["technological spin-offs"],
            ex="Several everyday technologies began as **spin-offs** from space research."),
       dict(w="push the boundaries of", pos="(phrase)", vi="mở rộng giới hạn của",
            col=["push the boundaries of science"],
            ex="Space programmes constantly **push the boundaries of** engineering."),
  ]),
  dict(type="vocab", heading="Mặt trái & **tranh luận**", items=[
       dict(w="a drain on", pos="(n)", vi="gánh nặng làm hao tổn (ngân sách, nguồn lực)",
            col=["a drain on public funds"],
            ex="Critics see space missions as **a drain on public funds**."),
       dict(w="space debris", pos="(n)", vi="rác vũ trụ",
            col=["a build-up of space debris"],
            ex="**A build-up of space debris** could threaten future satellites."),
       dict(w="at the expense of", pos="(phrase)", vi="đánh đổi bằng, gây thiệt cho",
            col=["at the expense of healthcare"],
            ex="Space spending should not come **at the expense of** healthcare."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="uncharted territory • spin-offs • a drain on • space debris",
       qs=["Thousands of broken satellites now circle the Earth as ______.",
           "For a small country, a space programme may be ______ public funds.",
           "Some medical devices were originally ______ from space research.",
           "Building a base on the Moon would take engineers into ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🚀 CHỦ ĐỀ SPACE EXPLORATION: 6 CỤM TỪ C1 THAY CHO “GO TO SPACE”

“Có nên chi nhiều tiền cho khám phá vũ trụ?” là chủ đề quen thuộc của Writing Task 2 và Speaking Part 3. Muốn lập luận sắc, bạn cần từ vựng cho CẢ HAI phía.

Lợi ích:
• venture into uncharted territory – bước vào vùng chưa ai khám phá
• technological spin-offs – công nghệ phát sinh từ nghiên cứu vũ trụ
• push the boundaries of science – mở rộng giới hạn của khoa học

Mặt trái:
• a drain on public funds – gánh nặng cho ngân sách
• a build-up of space debris – rác vũ trụ ngày càng nhiều
• at the expense of healthcare – đánh đổi bằng y tế

💡 Mẹo: “at the expense of” rất hợp để viết câu nhượng bộ: “Exploring space is worthwhile, but not at the expense of basic services.”

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. space debris
2. a drain on
3. spin-offs
4. uncharted territory""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 03/11 – Lỗi sai: giấc ngủ & stress ----------------
post("2027-11-03", "loi-sai-giac-ngu-stress", "mistake", "lemon",
 "4 lỗi hay gặp khi nói về giấc ngủ và căng thẳng",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="😴",
       title="“Thức khuya” mà nói\n~~sleep late~~?\nSai nghĩa rồi!",
       sub="4 lỗi khi nói về giấc ngủ và stress mà rất nhiều bạn tưởng là đúng.",
       tags=["Speaking Part 1", "Writing"]),
  dict(type="compare", heading="Thức khuya hay **ngủ nướng**?",
       rows=[
        dict(label="① Thức khuya ≠ sleep late",
             bad="I often sleep late because I have to finish my homework.",
             good="I often **stay up late** because I have to finish my homework.",
             note="sleep late = ngủ nướng, dậy muộn vào buổi sáng."),
        dict(label="② “Ngủ lúc 11 giờ” ≠ slept at 11",
             bad="Last night I slept at 11 p.m. and woke up at 6.",
             good="Last night I **went to bed** at 11 p.m. and woke up at 6.",
             note="go to bed / fall asleep at + giờ; slept for 7 hours = ngủ được 7 tiếng."),
       ]),
  dict(type="compare", heading="Thiếu ngủ & **căng thẳng**",
       rows=[
        dict(label="③ lack (động từ) không đi với “of”",
             bad="Many students lack of sleep during the exam season.",
             good="Many students **lack sleep** / **don't get enough sleep** during the exam season.",
             note="Danh từ mới có “of”: a lack of sleep."),
        dict(label="④ “Làm mình stress” ≠ make me stress",
             bad="Exams always make me stress.",
             good="Exams always **stress me out**.",
             note="stress sb out (phr v) = khiến ai căng thẳng – rất tự nhiên khi nói."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Muốn nói – dùng gì?",
       cols=["Muốn nói", "Dùng"],
       rows=[["thức khuya", "stay up late"],
             ["ngủ nướng, dậy muộn", "sleep in / sleep late"],
             ["đi ngủ lúc 11 giờ", "go to bed at 11"],
             ["thiếu ngủ", "not get enough sleep / a lack of sleep"],
             ["làm ai căng thẳng", "stress sb out"]],
       tip="Thức trắng đêm: stay up all night."),
 ],
 caption="""😴 “THỨC KHUYA” MÀ NÓI “SLEEP LATE”? SAI NGHĨA RỒI!

Giấc ngủ và căng thẳng là chủ đề rất gần gũi trong Speaking Part 1 (daily routine, sleep, stress…). Nhưng chính vì quen quá nên nhiều bạn dịch thẳng từ tiếng Việt và nói sai.

4 lỗi cần sửa ngay:
① Thức khuya = stay up late. “Sleep late” lại là ngủ nướng, dậy muộn!
② Đi ngủ lúc 11 giờ = go to bed at 11, không phải “slept at 11”.
③ lack (động từ) không có “of”: Many students lack sleep. Danh từ mới có “of”: a lack of sleep.
④ Làm mình căng thẳng = stress me out, không phải “make me stress”.

💡 Mẹo nhỏ: “I slept for 7 hours” = mình ngủ được 7 tiếng – dùng “for” + khoảng thời gian.

👉 Tối qua bạn đi ngủ lúc mấy giờ? Trả lời bằng 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Thử sức nhanh: câu nào ĐÚNG?
a) I usually sleep in on Sundays.
b) I slept at midnight yesterday.
c) Deadlines really stress me out.
→ Câu a và c đúng. Sửa b: I went to bed at midnight yesterday.""",
 tags="#LoiSaiIELTS #IELTSSpeaking"),

# ---------------- T5 04/11 – Bài mẫu Speaking Part 2: a place near water ----------------
post("2027-11-04", "speaking-part2-noi-gan-nuoc", "speaking", "grape",
 "Bài mẫu Speaking Part 2: Describe a place near water you enjoy visiting",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🌊",
       title="Part 2:\nDescribe a place\n**near water**",
       sub="Bài mẫu tự nhiên về một nơi gần biển – kèm 5 cụm từ đáng “mượn”.",
       tags=["Speaking Part 2", "Water & oceans"]),
  dict(type="cue", heading="Đề bài & cách triển khai",
       topic="Describe a place near water (such as a river, a lake or the sea) that you enjoy visiting.",
       bullets=["where it is", "how often you go there", "what you do there",
                "and explain why you enjoy visiting this place."],
       tip="Chọn nơi bạn thật sự từng đến – chi tiết thật giúp bạn nói trôi chảy hơn."),
  dict(type="text", heading="Bài mẫu (rút gọn)", fs=26, label="🎙️ SAMPLE ANSWER",
       paras=["I'd like to talk about a small fishing village about an hour from my hometown. My family **heads down there** almost every summer, so it has become **something of a family tradition**.",
              "We usually spend the mornings **wading in** the shallow water and the evenings watching the fishermen **bring in their catch**. There's no traffic noise at all, just the sound of the waves.",
              "What I love most is that it lets me **leave all my worries behind**. After months of studying, a few days there feel like **pressing a reset button**."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho đề nơi chốn, kỳ nghỉ",
       items=[
        dict(t="head down (there / to the coast)", d="đi đến đâu đó – cách nói thân mật"),
        dict(t="something of a + danh từ", d="gần như là, phần nào là (một …)"),
        dict(t="wade in the water", d="lội nước"),
        dict(t="bring in the catch", d="mang mẻ cá (đánh bắt được) về"),
        dict(t="leave all my worries behind", d="gác lại mọi lo âu, bộn bề"),
       ]),
 ],
 caption="""🌊 BÀI MẪU SPEAKING PART 2: DESCRIBE A PLACE NEAR WATER

Đề về nơi chốn (a place you visited, a place near water, a quiet place…) rất phổ biến trong Part 2. Nhiều bạn chỉ tả “beautiful, peaceful” rồi… hết ý.

Cách triển khai 4 ý trong 2 phút:
• Ở đâu → nói ngắn gọn, đừng sa đà vào địa lý
• Bao lâu đi một lần → gắn với thói quen gia đình
• Làm gì ở đó → kể 2 hoạt động cụ thể (đây là phần giúp bạn nói đủ dài)
• Vì sao thích → cảm xúc, ý nghĩa với bản thân

Cụm từ đáng “mượn”: head down there • something of a family tradition • wade in the water • bring in the catch • leave all my worries behind • press a reset button

💡 Thay vì “It's very peaceful”, hãy cho giám khảo “nghe” thấy: “There's no traffic noise at all, just the sound of the waves.”

👉 Nơi gần sông, hồ hay biển mà bạn thích nhất là ở đâu? Kể 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng ít nhất 2 cụm trong bài để trả lời đề “Describe a place where you like to relax” (gợi ý: leave all my worries behind, something of a…).""",
 tags="#IELTSSpeaking #SpeakingPart2"),

# ---------------- T6 05/11 – Cách làm Reading: Summary completion ----------------
post("2027-11-05", "reading-summary-completion-word-box", "skill", "sky",
 "Reading Summary completion có khung từ: 4 bước + bài luyện chủ đề đại dương",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="📖",
       title="Reading:\n**Summary completion**\ncó sẵn khung từ",
       sub="Dạng điền tóm tắt chọn từ trong khung: 4 bước + bài luyện chủ đề đại dương.",
       tags=["Reading", "Water & oceans"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc lướt cả bản tóm tắt trước", d="nắm ý chung và biết tóm tắt nói về đoạn nào của bài"),
        dict(t="Đoán LOẠI TỪ cho từng chỗ trống", d="danh từ số ít / số nhiều, tính từ hay động từ?"),
        dict(t="Tìm ý tương ứng trong bài đọc", d="từ trong khung thường là từ PARAPHRASE, ít khi trùng nguyên văn"),
        dict(t="Loại các từ gây nhiễu", d="khung thường có nhiều từ hơn số chỗ trống"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn văn ngắn", fs=26, label="📖 READING (tự viết)",
       paras=["Scientists know surprisingly little about the deep ocean. Large areas of the seabed have never been mapped in detail, partly because sending people to such depths is both expensive and dangerous.",
              "Today, most deep-sea research is carried out by underwater robots. These machines can collect samples and images that human divers could never obtain.",
              "However, some researchers warn that deep-sea mining could damage these ecosystems before they are properly understood."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Complete the summary",
       instr="A costly • B robots • C divers • D fragile • E familiar • F mining",
       qs=["Exploring the deep sea with human crews is both risky and ______.",
           "Nowadays, scientists rely mainly on ______ to study the seabed.",
           "These can gather material that ______ would be unable to collect.",
           "Experts fear that ______ may harm deep-sea habitats."],
       cta="Comment đáp án 1–4 (A–F), đáp án ở bình luận đầu tiên!"),
 ],
 caption="""📖 READING SUMMARY COMPLETION (CÓ KHUNG TỪ): LÀM SAO CHO CHẮC?

Dạng điền tóm tắt chọn từ trong khung A–F trông dễ, nhưng rất nhiều bạn mất điểm vì chọn từ “nghe quen” với bài đọc mà không kiểm tra nghĩa.

4 bước:
1️⃣ Đọc lướt cả bản tóm tắt trước để nắm ý chung
2️⃣ Đoán LOẠI TỪ cho từng chỗ trống (danh từ, tính từ, số ít hay số nhiều?)
3️⃣ Tìm ý tương ứng trong bài – từ trong khung thường là từ paraphrase
4️⃣ Loại từ gây nhiễu: khung thường có nhiều từ hơn số chỗ trống

⚠️ Bẫy lớn nhất: chọn từ chỉ vì nó XUẤT HIỆN trong bài. Từ đúng phải khớp cả nghĩa lẫn ngữ pháp của câu tóm tắt.

💡 Ví dụ paraphrase trong bài luyện: “expensive” = “costly”, “human divers could never obtain” = “divers would be unable to collect”.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. A – costly (expensive = costly)
2. B – robots (underwater robots)
3. C – divers (human divers could never obtain)
4. F – mining (deep-sea mining could damage…)
Từ gây nhiễu: D fragile, E familiar.""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T7 06/11 – Bài mẫu Task 1: mixed chart ----------------
post("2027-11-06", "task1-mixed-choi-game-teen", "task1", "sky",
 "Bài mẫu Writing Task 1 Mixed chart (bar + line): thời gian chơi game của thanh thiếu niên",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🎮",
       title="Mixed chart:\n**Bar + Line**\nviết overview sao?",
       sub="Biểu đồ kết hợp về thói quen chơi game của thanh thiếu niên + bài mẫu + cụm từ.",
       tags=["Writing Task 1", "Mixed chart"]),
  dict(type="chart", heading="Đề bài (bar + line)", kind="bar",
       title="Bars: average weekly hours of video gaming (teenagers aged 13–17)\nLine: % mainly playing on smartphones: 25 → 40 → 60 → 75",
       labels=["2010", "2015", "2020", "2025"],
       series=[dict(name="Hours per week", vals=[6, 8, 12, 11])],
       unit="h", max=16, source="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo"),
  dict(type="text", heading="Bài mẫu – Overview & Body", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, teenagers spent more time playing video games over the period, **peaking in** 2020, while the proportion who mainly played on smartphones **rose steadily throughout**.",
              "**In terms of** gaming time, teenagers played for 6 hours a week in 2010. This figure **climbed to** 12 hours in 2020, **double the 2010 level**, before **dipping slightly** to 11 hours in 2025. **Meanwhile**, the share of smartphone gamers **tripled**, from 25% to 75%."]),
  dict(type="list", pill="📌 CỤM TỪ DÙNG LẠI", heading="Cho mọi mixed chart",
       items=[
        dict(t="In terms of …, … Meanwhile, …", d="chuyển ý giữa hai biểu đồ trong cùng một đoạn"),
        dict(t="peak in + năm / peak at + số liệu", d="đạt đỉnh vào năm … / ở mức …"),
        dict(t="dip slightly to …", d="giảm nhẹ xuống …"),
        dict(t="double / triple", d="tăng gấp đôi / gấp ba"),
        dict(t="rise steadily throughout (the period)", d="tăng đều suốt cả giai đoạn"),
       ]),
 ],
 caption="""🎮 BÀI MẪU WRITING TASK 1 – MIXED CHART (BAR + LINE): THỜI GIAN CHƠI GAME

Đề: Biểu đồ cột thể hiện số giờ chơi game trung bình mỗi tuần của thanh thiếu niên 13–17 tuổi; biểu đồ đường thể hiện tỉ lệ người chủ yếu chơi trên điện thoại, giai đoạn 2010–2025. (Số liệu minh hoạ)

Cách viết overview cho mixed chart: mỗi biểu đồ 1 đặc điểm nổi bật, nối bằng “while”.
→ Thời gian chơi tăng, đạt đỉnh năm 2020; tỉ lệ chơi trên điện thoại tăng đều.

Body: có thể viết mỗi biểu đồ một đoạn, hoặc gộp như bài mẫu với “In terms of… / Meanwhile…”.

⚠️ Lỗi hay gặp: chỉ tả một biểu đồ trong overview → bỏ sót thông tin chính, khó lên band 6 ở tiêu chí Task Achievement.

Cụm từ dùng lại được:
• peak in 2020 / peak at 12 hours
• dip slightly to …
• double / triple
• rise steadily throughout

👉 Thử viết lại câu overview bằng từ của bạn và comment bên dưới nhé!""",
 comment="""💡 Gợi ý overview khác:
“Overall, weekly gaming time among teenagers generally increased, reaching its highest point in 2020, and smartphones became by far the most popular way to play.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 07/11 – Thử thách collocation Space & Science ----------------
post("2027-11-07", "thu-thach-collocation-space-science", "quiz", "ink",
 "Thử thách 8 câu: collocation Band 8 chủ đề Space & Science",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🔭",
       title="8 câu collocation\n**Space & Science**\nbạn đúng mấy câu?",
       sub="Ở band 7+, giám khảo chấm từ đi ĐÚNG CỤM chứ không chỉ chấm từ khó.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **tự nhiên nhất**",
       qs=[dict(q="Scientists hope the new telescope will ______ light on how stars form.", opts=["give", "shed", "pour"]),
           dict(q="The discovery of ice on Mars ______ hopes of finding life there.", opts=["built", "lifted", "raised"]),
           dict(q="Agencies must ______ the risks of each mission against its benefits.", opts=["weigh", "count", "scale"]),
           dict(q="Private companies have made ______ progress in building reusable rockets.", opts=["high", "considerable", "large"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="The probe has ______ new insights into the planet's atmosphere.", opts=["made", "done", "yielded"]),
           dict(q="Sending humans to Mars remains a ______ challenge.", opts=["formidable", "tall", "deep"]),
           dict(q="The project was ______ to a halt when funding ran out.", opts=["taken", "brought", "put"]),
           dict(q="New data has ______ doubt on the original theory.", opts=["dropped", "placed", "cast"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 collocation đáng lưu",
       cols=["Cụm", "Nghĩa"],
       rows=[["shed light on …", "làm sáng tỏ …"],
             ["weigh A against B", "cân nhắc A so với B"],
             ["yield new insights into …", "mang lại hiểu biết mới về …"],
             ["a formidable challenge", "thử thách cực kỳ lớn"],
             ["cast doubt on …", "khiến người ta nghi ngờ …"]]),
 ],
 caption="""🔭 THỬ THÁCH CUỐI TUẦN: 8 CÂU COLLOCATION CHỦ ĐỀ SPACE & SCIENCE

“Give light on”, “make new insights”, “large progress”… nghe có vẻ hợp lý, nhưng người bản xứ không nói vậy. Ở band 7–8, từ vựng không chỉ cần “khó” mà phải đi đúng cụm.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 collocation đáng lưu:
• shed light on … – làm sáng tỏ …
• weigh the risks against the benefits – cân nhắc rủi ro so với lợi ích
• yield new insights into … – mang lại hiểu biết mới về …
• a formidable challenge – thử thách cực kỳ lớn
• cast doubt on … – khiến người ta nghi ngờ …

💡 Mẹo: “progress” là danh từ không đếm được và đi với make: make considerable / significant progress – không nói “a progress” hay “large progress”.

👉 Lưu bài lại để ôn trước khi viết Task 2 chủ đề khoa học!""",
 comment="""✅ ĐÁP ÁN
1. B – shed light on
2. C – raised hopes of
3. A – weigh the risks against the benefits
4. B – made considerable progress
5. C – yielded new insights into
6. A – a formidable challenge
7. B – brought to a halt
8. C – cast doubt on""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 08/11 – Ngữ pháp: due to / lead to / result in ----------------
post("2027-11-08", "nguyen-nhan-ket-qua-due-to-lead-to", "grammar", "navy",
 "Due to, lead to, result in: 4 quy tắc nói nguyên nhân – kết quả cho đúng",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔗",
       title="due to, lead to\n**result in**\ndùng sai là mất điểm",
       sub="Nói nguyên nhân – kết quả đúng ngữ pháp: 4 quy tắc nền tảng cần nắm chắc.",
       tags=["Writing Task 2", "Speaking"]),
  dict(type="compare", pill="① DUE TO  •  ② BECAUSE … SO",
       heading="Sau due to là **danh từ**",
       rows=[
        dict(label="① due to / because of + danh từ",
             bad="Many students feel tired due to they sleep too little.",
             good="Many students feel tired **due to a lack of sleep**.",
             note="Muốn dùng S + V → because: …because they sleep too little."),
        dict(label="② Không dùng cả “because” và “so” trong một câu",
             bad="Because the exam was difficult, so many students failed.",
             good="**Because** the exam was difficult, many students failed.",
             note="Hoặc: The exam was difficult, **so** many students failed. Chỉ chọn MỘT từ."),
       ]),
  dict(type="compare", pill="③ LEAD TO  •  ④ RESULT IN / FROM",
       heading="Nguyên nhân **→** kết quả",
       rows=[
        dict(label="③ lead to + danh từ / V-ing (“to” là giới từ)",
             bad="Playing games all night can lead to feel sleepy at school.",
             good="Playing games all night can **lead to poor concentration** at school.",
             note="lead to + N / V-ing, KHÔNG + V nguyên mẫu."),
        dict(label="④ result in (gây ra) ≠ result from (do … gây ra)",
             bad="Water pollution results from the death of many fish.",
             good="Water pollution **results in** the death of many fish.",
             note="Nguyên nhân + result in + kết quả. Kết quả + result from + nguyên nhân."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chọn đáp án đúng",
       instr="Chú ý: phía sau là danh từ hay mệnh đề?",
       qs=[dict(q="The match was cancelled ______ heavy rain.", opts=["due to", "because", "so"]),
           dict(q="Too much screen time can ______ eye problems.", opts=["lead", "lead to have", "lead to"]),
           dict(q="Many floods ______ days of heavy rainfall.", opts=["result in", "result from", "result"]),
           dict(q="______ the library was closed, we studied at a café.", opts=["Because", "Due to", "Because of"])],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔗 DUE TO, LEAD TO, RESULT IN – DÙNG SAI LÀ MẤT ĐIỂM

Nói nguyên nhân – kết quả là việc bạn làm trong gần như mọi bài Task 2 và câu trả lời Speaking. Nhưng chỉ cần sai cấu trúc, câu sẽ bị tính là lỗi ngữ pháp ngay.

4 quy tắc nền tảng:
① due to / because of + DANH TỪ: …tired due to a lack of sleep.
② Không dùng cả because và so trong một câu – chỉ chọn một.
③ lead to + danh từ / V-ing: lead to poor concentration (KHÔNG “lead to feel”).
④ result in = gây ra; result from = do … gây ra. Đừng đảo ngược!

⚠️ Lỗi hay gặp nhất: “due to + mệnh đề” – “due to they sleep too little” ❌ → “because they sleep too little” ✅

💡 Mẹo nhớ: nguyên nhân đứng trước → result IN; kết quả đứng trước → result FROM.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. A – due to + danh từ (heavy rain)
2. C – lead to + danh từ (eye problems)
3. B – result from (lũ lụt DO mưa lớn gây ra)
4. A – Because + mệnh đề (the library was closed)""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 09/11 – Từ vựng: Video games ----------------
post("2027-11-09", "tu-vung-video-games-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Video games Band 7 cho Speaking và Writing",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🕹️",
       title="Chủ đề **Video games**\n6 cụm từ Band 7\nngoài “very fun”",
       sub="Bàn về game ở cả hai mặt tích cực và tiêu cực – dùng được cho Speaking và Writing.",
       tags=["Speaking Part 3", "Writing Task 2"]),
  dict(type="vocab", heading="Mặt **tích cực** của game", items=[
       dict(w="hand-eye coordination", pos="(n)", vi="sự phối hợp giữa tay và mắt",
            col=["improve hand-eye coordination"],
            ex="Fast-paced games may **improve hand-eye coordination**."),
       dict(w="strategic thinking", pos="(n)", vi="tư duy chiến lược",
            col=["develop strategic thinking"],
            ex="City-building games can help players **develop strategic thinking**."),
       dict(w="a social outlet", pos="(n)", vi="kênh để giao lưu, kết nối với người khác",
            col=["serve as a social outlet"],
            ex="For shy teenagers, online games can **serve as a social outlet**."),
  ]),
  dict(type="vocab", heading="Mặt **tiêu cực** của game", items=[
       dict(w="for hours on end", pos="(phrase)", vi="liền tù tì nhiều giờ",
            col=["play for hours on end"],
            ex="Some teenagers **play for hours on end** without taking a break."),
       dict(w="in-game purchases", pos="(n)", vi="việc mua vật phẩm trong game",
            col=["spend money on in-game purchases"],
            ex="Some children spend large sums **on in-game purchases** without telling their parents."),
       dict(w="desensitise sb to", pos="(v)", vi="khiến ai trở nên chai sạn, vô cảm với",
            col=["desensitise players to violence"],
            ex="Some fear that brutal games may **desensitise young players to** violence."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="strategic thinking • a social outlet • for hours on end • in-game purchases",
       qs=["Chess and other strategy games can help children develop ______.",
           "At weekends, my brother plays ______ without a single break.",
           "Parents can set limits on ______ to protect their children's savings.",
           "For many people who live alone, online games serve as ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🕹️ CHỦ ĐỀ VIDEO GAMES: 6 CỤM TỪ BAND 7 NGOÀI “VERY FUN”

Video games là chủ đề “ruột” của học sinh, sinh viên – và cũng xuất hiện trong Speaking Part 3, Writing Task 2. Muốn bàn sâu, bạn cần từ vựng cho cả hai mặt.

Mặt tích cực:
• improve hand-eye coordination – cải thiện phối hợp tay – mắt
• develop strategic thinking – phát triển tư duy chiến lược
• serve as a social outlet – là kênh giao lưu, kết nối

Mặt tiêu cực:
• play for hours on end – chơi liền tù tì nhiều giờ
• spend money on in-game purchases – tiêu tiền mua vật phẩm trong game
• desensitise players to violence – khiến người chơi chai sạn trước bạo lực

💡 Mẹo: “for hours on end” rất tự nhiên khi kể chuyện trong Speaking; còn “develop strategic thinking”, “desensitise players to violence” hợp với Writing Task 2.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. strategic thinking
2. for hours on end
3. in-game purchases
4. a social outlet""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 10/11 – Cách làm Listening: Table completion ----------------
post("2027-11-10", "listening-table-completion-cau-lac-bo", "skill", "sky",
 "Listening Table completion: 4 bước + bài luyện về câu lạc bộ sinh viên",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🎧",
       title="Listening:\n**Table completion**\nđiền bảng không sót",
       sub="Dạng điền bảng: 4 bước + đoạn nghe luyện thử về các câu lạc bộ sinh viên.",
       tags=["Listening", "University life"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc tên CỘT và HÀNG trước khi nghe", d="đoán loại thông tin: ngày, số tiền, đồ vật, tháng…"),
        dict(t="Kiểm tra giới hạn từ", d="“ONE WORD AND/OR A NUMBER” → viết 2 từ là sai"),
        dict(t="Nghe lần lượt theo từng hàng", d="thông tin thường xuất hiện theo thứ tự của bảng"),
        dict(t="Coi chừng thông tin bị SỬA lại", d="“sorry, it's moved to…” → chọn thông tin sau cùng"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn nghe", fs=26, label="🎧 TRANSCRIPT (tự viết)",
       paras=["The Photography Club meets on Tuesday evenings – sorry, it's moved to Thursdays this term. Membership costs fifteen pounds a year.",
              "The Hiking Club is free to join, but you'll need your own boots. They go walking every other Saturday.",
              "Finally, the Debating Society meets in Room 204, and its biggest event of the year is a competition in March."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Complete the table",
       instr="Write ONE WORD AND/OR A NUMBER for each answer.",
       qs=["Photography Club – meets on ______ evenings",
           "Photography Club – fee: £______ per year",
           "Hiking Club – members must bring their own ______",
           "Debating Society – main competition in ______"],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎧 LISTENING TABLE COMPLETION: ĐIỀN BẢNG KHÔNG SÓT

Dạng điền bảng nhìn có vẻ rối vì nhiều ô, nhiều cột. Nhưng chính cái bảng lại là “bản đồ” giúp bạn đoán trước mình cần nghe gì.

4 bước:
1️⃣ Đọc tên cột và hàng trước khi nghe → đoán loại thông tin (ngày, số tiền, đồ vật…)
2️⃣ Kiểm tra giới hạn từ: ONE WORD AND/OR A NUMBER → viết 2 từ là sai
3️⃣ Nghe lần lượt theo từng hàng – thông tin thường theo thứ tự của bảng
4️⃣ Coi chừng thông tin bị sửa lại: “sorry, it's moved to…”

⚠️ Bẫy trong bài luyện: người nói nhắc “Tuesday” trước, rồi sửa thành “Thursdays”. Đáp án là thông tin SAU CÙNG.

💡 Số tiền nghe bằng chữ (“fifteen pounds”) thì cứ viết bằng số (15) cho nhanh và ít sai chính tả.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. Thursday (Tuesday là bẫy – lịch đã đổi)
2. 15 (fifteen pounds a year)
3. boots (you'll need your own boots)
4. March""",
 tags="#IELTSListening #MeoIELTS"),

# ---------------- T5 11/11 – Cụm từ: chuyện học hành ở đại học ----------------
post("2027-11-11", "cum-tu-chuyen-hoc-dai-hoc", "phrase", "grape",
 "6 cụm từ tự nhiên khi nói về chuyện học hành, thi cử ở đại học",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="📚",
       title="Nói về **việc học**\nở đại học\nnhư người bản xứ",
       sub="6 cụm từ tự nhiên khi kể chuyện học hành, bài vở và thi cử cho Speaking.",
       tags=["Speaking Part 1 & 3", "University life"]),
  dict(type="vocab", heading="Khi việc học **suôn sẻ**", items=[
       dict(w="get to grips with", pos="(phrase)", vi="bắt đầu hiểu và xử lý được (việc khó)",
            col=["get to grips with a subject"],
            ex="Academic writing was tough at first, but I've finally **got to grips with** it."),
       dict(w="sail through", pos="(phr v)", vi="vượt qua (kỳ thi) một cách dễ dàng",
            col=["sail through an exam"],
            ex="She **sailed through** her first-year exams."),
       dict(w="keep on top of", pos="(phrase)", vi="theo kịp, kiểm soát tốt (khối lượng việc)",
            col=["keep on top of assignments"],
            ex="A weekly planner helps me **keep on top of** my assignments."),
  ]),
  dict(type="vocab", heading="Khi mọi thứ **quá tải**", items=[
       dict(w="bite off more than you can chew", pos="(idiom)", vi="ôm đồm quá sức mình",
            col=[],
            ex="Taking six courses in one term, I **bit off more than I could chew**."),
       dict(w="scrape through", pos="(phr v)", vi="qua (kỳ thi) một cách sát nút",
            col=["scrape through an exam"],
            ex="I only just **scraped through** statistics last semester."),
       dict(w="go over", pos="(phr v)", vi="xem lại, ôn lại (bài, ghi chép)",
            col=["go over my notes"],
            ex="I try to **go over** my lecture notes on the same evening."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="get to grips with • scraped through • keep on top of • go over",
       qs=["Before the exam, I'll ______ all the past papers one more time.",
           "Coding seemed impossible, but after a month I started to ______ it.",
           "I ______ the final exam – I passed by just one mark.",
           "It's hard to ______ your coursework if you work part-time."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""📚 NÓI VỀ VIỆC HỌC Ở ĐẠI HỌC NHƯ NGƯỜI BẢN XỨ

“Do you enjoy your studies?”, “Is there anything difficult about your course?” – những câu hỏi về việc học rất quen thuộc trong Speaking. Thay vì chỉ nói “easy / difficult”, thử dùng các cụm sau:

Khi việc học suôn sẻ:
• get to grips with sth – bắt đầu hiểu và xử lý được (việc khó)
• sail through (an exam) – qua kỳ thi dễ dàng
• keep on top of (assignments) – theo kịp, kiểm soát tốt bài vở

Khi quá tải:
• bite off more than you can chew – ôm đồm quá sức
• scrape through (an exam) – qua sát nút
• go over (my notes) – xem lại, ôn lại

⚠️ Lưu ý: sail through ≠ scrape through. Cả hai đều là “qua môn”, nhưng một bên nhẹ nhàng, một bên “trầy trật”.

💡 Đây là cụm từ khẩu ngữ – rất hợp cho Speaking, hạn chế dùng trong Writing Task 2.

👉 Học kỳ này bạn đang “sail through” hay “bite off more than you can chew”? Kể 1 câu dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. go over
2. get to grips with
3. scraped through
4. keep on top of""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 12/11 – Bài mẫu Writing Task 2: chi tiền cho vũ trụ ----------------
post("2027-11-12", "bai-mau-task2-chi-tien-cho-vu-tru", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree/Disagree: chi tiền cho khám phá vũ trụ hay giải quyết vấn đề Trái Đất",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🛰️",
       title="Chi tiền cho\n**vũ trụ** hay\ncho Trái Đất?",
       sub="Đề tự soạn + dàn ý + đoạn thân bài mẫu Band 8, tô sẵn cụm từ dùng lại được.",
       tags=["Writing Task 2", "Space exploration"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people believe that the vast sums spent on space exploration would be better used to tackle problems on Earth, such as poverty and disease. To what extent do you agree or disagree?__",
              "**Quan điểm:** đồng ý một phần – cần ưu tiên vấn đề cấp bách, nhưng không nên cắt hẳn.",
              "**Body 1:** nhượng bộ – nghèo đói, bệnh tật là nhu cầu trước mắt.",
              "**Body 2:** nghiên cứu vũ trụ mang lại lợi ích gián tiếp cho Trái Đất."]),
  dict(type="text", heading="Thân bài 2 – **Phản biện**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**That said, it would be short-sighted to dismiss** space research as a luxury. Much of the technology we now **take for granted**, **most notably** weather satellites, **grew out of** space programmes.",
              "These satellites allow forecasters to **track storms days in advance**, **potentially saving** thousands of lives. **In this sense**, money spent beyond our atmosphere **often pays dividends** here on Earth."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Agree/Disagree",
       items=[
        dict(t="That said, it would be short-sighted to …", d="chuyển sang phản biện – “thật thiển cận nếu …”"),
        dict(t="take sth for granted", d="coi điều gì là hiển nhiên"),
        dict(t="grow out of …", d="bắt nguồn, phát triển từ …"),
        dict(t="track storms days in advance", d="theo dõi bão trước nhiều ngày"),
        dict(t="pay dividends", d="mang lại lợi ích (về lâu dài)"),
       ]),
 ],
 caption="""🛰️ BÀI MẪU WRITING TASK 2: CHI TIỀN CHO VŨ TRỤ HAY CHO TRÁI ĐẤT?

Đề (tự soạn): Some people believe that the vast sums spent on space exploration would be better used to tackle problems on Earth, such as poverty and disease. To what extent do you agree or disagree?

Dàn ý gọn:
• Quan điểm: đồng ý một phần
• Body 1 – Nhượng bộ: nghèo đói, bệnh tật là nhu cầu trước mắt
• Body 2 – Phản biện: nghiên cứu vũ trụ mang lại lợi ích gián tiếp (vệ tinh thời tiết giúp theo dõi bão)

Điểm hay của đoạn thân bài mẫu:
• Câu chuyển ý mượt: That said, it would be short-sighted to…
• Ví dụ CỤ THỂ thay vì nói chung chung “space research is useful”
• Khẳng định có chừng mực: potentially saving, often pays dividends

⚠️ Lỗi hay gặp với đề “To what extent”: viết hai phía cân bằng nhưng không nêu rõ mình đồng ý đến mức nào → khó vượt band 6 ở Task Response.

👉 Thử viết câu chủ đề cho Body 1 (nhượng bộ) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 1:
“Admittedly, when millions of people still lack access to clean water and basic healthcare, it is difficult to justify spending billions on missions to distant planets. Redirecting even a fraction of these budgets could fund vaccination programmes or build schools in the poorest regions.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 13/11 – Bài mẫu Writing Task 2: học sinh thiếu ngủ ----------------
post("2027-11-13", "bai-mau-task2-hoc-sinh-thieu-ngu", "writing", "cream",
 "Bài mẫu Writing Task 2 Causes & Solutions: học sinh thiếu ngủ",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🌙",
       title="Học sinh **thiếu ngủ**\nCauses & Solutions\nviết thế nào?",
       sub="Đề tự soạn + dàn ý + đoạn thân bài mẫu rõ ràng, dễ học cho người mới.",
       tags=["Writing Task 2", "Sleep & stress"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Many teenagers today do not get enough sleep. What are the causes of this problem, and what can be done to solve it?__",
              "**Body 1 – Nguyên nhân:** bài tập và lịch học thêm dày đặc; dùng điện thoại trên giường.",
              "**Body 2 – Giải pháp:** nhà trường giảm bài tập về nhà; gia đình đặt giờ cất điện thoại."]),
  dict(type="text", heading="Thân bài 1 – **Nguyên nhân**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**There are two main reasons for this problem.** **Firstly**, many students have **a heavy workload**. After school, they often attend extra classes and then do homework until late at night.",
              "**Secondly**, a large number of teenagers use their phones in bed. **As a result**, they **fall asleep much later than they planned** and feel exhausted the next morning."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Causes & Solutions",
       items=[
        dict(t="There are two main reasons for this problem.", d="câu mở đoạn đơn giản, rõ ràng"),
        dict(t="Firstly, … Secondly, …", d="liệt kê ý – mỗi ý PHẢI kèm giải thích"),
        dict(t="a heavy workload", d="khối lượng bài vở / công việc nặng"),
        dict(t="As a result, …", d="nối nguyên nhân với kết quả"),
        dict(t="fall asleep later than planned", d="ngủ muộn hơn dự định"),
       ]),
 ],
 caption="""🌙 BÀI MẪU WRITING TASK 2: HỌC SINH THIẾU NGỦ – CAUSES & SOLUTIONS

Đề (tự soạn): Many teenagers today do not get enough sleep. What are the causes of this problem, and what can be done to solve it?

Dàn ý gọn:
• Body 1 – Nguyên nhân: bài vở, học thêm dày đặc + dùng điện thoại trên giường
• Body 2 – Giải pháp: giảm bài tập về nhà + đặt giờ cất điện thoại

Vì sao đoạn mẫu dễ học mà vẫn hiệu quả?
• Câu mở đoạn nói rõ có 2 nguyên nhân → giám khảo theo dõi dễ
• Mỗi nguyên nhân đều có câu GIẢI THÍCH (học thêm rồi làm bài đến khuya…)
• Từ nối đơn giản nhưng đúng chỗ: Firstly, Secondly, As a result

⚠️ Lỗi hay gặp: viết “Firstly, students have a lot of homework.” rồi chuyển luôn sang ý khác – thiếu phần giải thích nên đoạn văn rất “mỏng”.

👉 Thử viết câu chủ đề cho Body 2 (giải pháp) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 2:
“There are several ways to tackle this problem. Firstly, schools could reduce the amount of homework they set, so that students can go to bed earlier. Secondly, parents should encourage their children to leave their phones outside the bedroom at night.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 14/11 – Thử thách phrasal verbs ----------------
post("2027-11-14", "thu-thach-phrasal-verbs-giac-ngu-stress", "quiz", "ink",
 "Thử thách 8 câu: phrasal verbs về giấc ngủ, căng thẳng và thói quen",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🧠",
       title="8 câu phrasal verbs\n**ngủ & căng thẳng**\nbạn đúng mấy câu?",
       sub="Cụm động từ giúp câu nói tự nhiên hơn hẳn – nhưng đổi một giới từ là đổi nghĩa.",
       tags=["Speaking Part 1", "Speaking Part 3"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn cụm động từ **đúng nghĩa**",
       qs=[dict(q="I usually read for half an hour to ______ before bed.", opts=["wind down", "wind up", "break down"]),
           dict(q="The film was so boring that I ______ halfway through.", opts=["dropped out", "nodded off", "passed by"]),
           dict(q="Try to ______ coffee completely if it keeps you awake at night.", opts=["give in", "give out", "give up"]),
           dict(q="I always ______ my assignments until the last minute.", opts=["put off", "put on", "put up"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="Gaming late at night can ______ your sleep schedule.", opts=["make up", "look up", "mess up"]),
           dict(q="It took me ages to ______ after that scary film.", opts=["calm down", "slow down", "turn down"]),
           dict(q="A funny video always helps me ______ after a bad day.", opts=["cheer on", "cheer up", "cheer for"]),
           dict(q="If something is ______ you, share it with a friend.", opts=["weighing up", "weighing in", "weighing on"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="6 phrasal verbs đáng lưu",
       cols=["Cụm", "Nghĩa"],
       rows=[["wind down", "thư giãn dần (trước khi ngủ)"],
             ["nod off", "ngủ gật"],
             ["put off", "trì hoãn"],
             ["mess up", "làm rối tung, làm hỏng"],
             ["cheer up", "vui lên, phấn chấn trở lại"],
             ["weigh on sb", "đè nặng lên tâm trí ai"]]),
 ],
 caption="""🧠 THỬ THÁCH CUỐI TUẦN: 8 CÂU PHRASAL VERBS VỀ GIẤC NGỦ & CĂNG THẲNG

Phrasal verbs (cụm động từ) giúp câu trả lời Speaking tự nhiên hơn hẳn. Nhưng chỉ cần đổi giới từ là nghĩa đổi hoàn toàn: wind DOWN (thư giãn dần) ≠ wind UP (kết thúc, chọc tức ai).

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

6 phrasal verbs đáng lưu:
• wind down – thư giãn dần trước khi ngủ
• nod off – ngủ gật
• put off – trì hoãn
• mess up – làm rối tung (lịch sinh hoạt)
• cheer up – vui lên, phấn chấn trở lại
• weigh on sb – đè nặng lên tâm trí ai

💡 Mẹo: phrasal verbs hợp với Speaking. Trong Writing Task 2, hãy dùng từ trang trọng hơn: put off → postpone, mess up → disrupt.

👉 Lưu bài lại để ôn nhé!""",
 comment="""✅ ĐÁP ÁN
1. A – wind down
2. B – nodded off
3. C – give up
4. A – put off
5. C – mess up
6. A – calm down
7. B – cheer up
8. C – weighing on""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T2 15/11 – Ngữ pháp: từ thay thế this / such / the former / the latter ----------------
post("2027-11-15", "tu-thay-the-this-such-former-latter", "grammar", "navy",
 "This, such, the former / the latter: tránh lặp từ để bài viết mạch lạc hơn",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔁",
       title="Hết lặp từ với\n**this, such,**\n**the former/latter**",
       sub="Dùng từ thay thế để câu văn mạch lạc hơn – điểm cộng cho Coherence and Cohesion.",
       tags=["Writing Task 2", "Cohesion"]),
  dict(type="compare", pill="① THIS + DANH TỪ  •  ② SUCH + DANH TỪ",
       heading="Thay vì **lặp lại cả ý**",
       rows=[
        dict(label="① This + danh từ tóm ý câu trước",
             bad="Many students work part-time. Working part-time helps them pay their bills.",
             good="Many students work part-time. **This arrangement** helps them pay their bills.",
             note="this trend / this problem / this approach – rõ nghĩa hơn “This” đứng một mình."),
        dict(label="② Such + danh từ = (những) … như vậy",
             bad="Some games include gambling features. These gambling features should be banned.",
             good="Some games include gambling features. **Such features** should be banned.",
             note="such + N số nhiều / không đếm được; such a + N số ít: such a policy."),
       ]),
  dict(type="compare", pill="③ THE FORMER / THE LATTER  •  ④ CHIA ĐỘNG TỪ",
       heading="Hai lựa chọn: **cái trước – cái sau**",
       rows=[
        dict(label="③ the former = cái nhắc trước; the latter = cái nhắc sau",
             bad="Students can live in dormitories or rent flats. Rent flats is more expensive.",
             good="Students can live in dormitories or rent flats. **The latter** is more expensive.",
             note="Chỉ dùng khi có ĐÚNG HAI đối tượng."),
        dict(label="④ Động từ chia theo danh từ được thay thế",
             bad="Some students prefer lectures, while others prefer seminars. The latter is more interactive.",
             good="Some students prefer lectures, while others prefer seminars. The latter **are** more interactive.",
             note="the latter = seminars (số nhiều) → are."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Điền **this / such / the former / the latter**",
       instr="Mỗi từ dùng một lần.",
       qs=["You can study at a university or a vocational college. ______ usually involves more theory.",
           "Some apps track your sleep and give advice. ______ apps can help users build better habits.",
           "Students can join a sports club or a debate club. ______ is ideal for improving speaking skills.",
           "Many students revise late into the night. ______ habit can harm their memory."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔁 HẾT LẶP TỪ VỚI THIS, SUCH, THE FORMER / THE LATTER

Bài Writing lặp đi lặp lại một cụm từ sẽ đọc rất nặng nề. Dùng từ thay thế (reference words) giúp câu văn gọn và mạch lạc hơn – đây là một phần của tiêu chí Coherence and Cohesion.

4 điểm cần nhớ:
① This + danh từ để tóm ý câu trước: This arrangement / This trend / This problem…
② Such + danh từ = những … như vậy: Such features should be banned.
③ The former (cái trước) / the latter (cái sau) – chỉ dùng khi có ĐÚNG HAI đối tượng.
④ Động từ chia theo danh từ được thay thế: the latter (= seminars) ARE…

⚠️ Lỗi hay gặp: “Such habit” ❌ → “such a habit” hoặc “this habit” ✅ (danh từ đếm được số ít cần “a”).

💡 Mẹo: “This” đứng một mình dễ mơ hồ. Thêm một danh từ phía sau (this habit, this policy) để người đọc biết bạn đang nói về điều gì.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. The former (= a university)
2. Such (such + danh từ số nhiều: such apps)
3. The latter (= a debate club)
4. This (this + danh từ số ít: this habit)""",
 tags="#NguPhapIELTS #WritingTask2"),

# ---------------- T3 16/11 – Từ vựng: Sleep & stress ----------------
post("2027-11-16", "tu-vung-sleep-stress-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Sleep & Stress Band 7 cho Speaking và Writing",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🛌",
       title="Chủ đề **Sleep & Stress**\n6 cụm từ Band 7\nngoài “I can't sleep”",
       sub="Từ vựng về giấc ngủ và căng thẳng – dùng được cho Speaking Part 1–3 và Task 2.",
       tags=["Speaking", "Writing Task 2"]),
  dict(type="vocab", heading="Nói về **giấc ngủ**", items=[
       dict(w="a restless night", pos="(n)", vi="một đêm ngủ chập chờn, trằn trọc",
            col=["have a restless night"],
            ex="I **had a restless night** before my driving test."),
       dict(w="a power nap", pos="(n)", vi="giấc ngủ ngắn để lấy lại sức",
            col=["take a power nap"],
            ex="I often **take a power nap** after lunch to stay alert."),
       dict(w="sleep pattern", pos="(n)", vi="nếp ngủ, thói quen ngủ",
            col=["a regular sleep pattern", "disrupt sleep patterns"],
            ex="Working night shifts can seriously **disrupt sleep patterns**."),
  ]),
  dict(type="vocab", heading="Nói về **căng thẳng**", items=[
       dict(w="stretched too thin", pos="(phrase)", vi="quá tải vì ôm quá nhiều việc",
            col=["feel stretched too thin"],
            ex="Juggling three clubs and a full timetable, I feel **stretched too thin**."),
       dict(w="unwind", pos="(v)", vi="thư giãn, xả hơi",
            col=["a way to unwind", "unwind after work"],
            ex="Listening to music is my favourite **way to unwind**."),
       dict(w="chronic stress", pos="(n)", vi="căng thẳng kéo dài",
            col=["suffer from chronic stress"],
            ex="**Chronic stress** can weaken the immune system."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="restless • unwind • stretched too thin • power nap",
       qs=["After a ______ night, I could hardly keep my eyes open in class.",
           "Yoga is a great way to ______ after a long day.",
           "With three deadlines this week, I feel ______.",
           "A short ______ after lunch can boost your energy."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🛌 CHỦ ĐỀ SLEEP & STRESS: 6 CỤM TỪ BAND 7 NGOÀI “I CAN'T SLEEP”

Giấc ngủ và căng thẳng là chủ đề quen thuộc trong Speaking (daily routine, relaxing, stress…) và cả Writing Task 2 (áp lực học tập, sức khoẻ tinh thần).

Nói về giấc ngủ:
• have a restless night – một đêm ngủ chập chờn
• take a power nap – chợp mắt ngắn để lấy lại sức
• disrupt sleep patterns – làm rối loạn nếp ngủ

Nói về căng thẳng:
• feel stretched too thin – quá tải vì ôm quá nhiều việc
• a way to unwind – cách để thư giãn
• chronic stress – căng thẳng kéo dài

💡 Mẹo: “stretched too thin” và “unwind” rất tự nhiên khi nói; còn “chronic stress”, “disrupt sleep patterns” hợp với Writing Task 2.

👉 Bạn thường “unwind” bằng cách nào sau một ngày dài? Trả lời bằng 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. restless
2. unwind
3. stretched too thin
4. power nap""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 17/11 – Nâng band câu: Video games ----------------
post("2027-11-17", "nang-band-cau-video-games", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề Video games từ 6.5 lên 8",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🎯",
       title="Cùng một ý\nBand 6.5 → **Band 8**\nchủ đề game",
       sub="Video games – Writing Task 2. Từ câu “đúng” đến câu “sắc” qua 3 bậc.",
       tags=["Writing Task 2", "Video games"]),
  dict(type="ladder", heading="Ý 1: Game có thể giúp **học tập**",
       steps=[
        dict(band="6.5", text="Some video games can help students learn better because they are fun.", why="đúng, nhưng lý do chung chung (fun)"),
        dict(band="7.0", text="Well-designed educational games can make learning more engaging and motivate students to practise.", why="cụ thể hơn: well-designed, engaging"),
        dict(band="8.0", text="**When carefully designed**, games **reward persistence** and **turn repetitive practice into a challenge**, something traditional worksheets rarely achieve.", why="mở câu rút gọn + nêu cơ chế + so sánh ngầm"),
       ]),
  dict(type="ladder", heading="Ý 2: Chơi game quá nhiều **có hại** cho trẻ",
       steps=[
        dict(band="6.5", text="If children play games too much, it can affect their health and studies.", why="“affect” mơ hồ – tốt hay xấu?"),
        dict(band="7.0", text="Excessive gaming can have a negative impact on children's physical health and academic performance.", why="excessive + collocation chính xác"),
        dict(band="8.0", text="**Left unchecked**, excessive gaming **is liable to** crowd out sleep and exercise, **with knock-on effects on** children's concentration in class.", why="mở câu rút gọn + hedging + hệ quả dây chuyền"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước từ 6.5 lên 8",
       items=[
        dict(t="Nêu CƠ CHẾ: game tác động thế nào?", d="reward persistence / crowd out sleep and exercise"),
        dict(t="Mở câu bằng cụm rút gọn", d="When carefully designed, … / Left unchecked, …"),
        dict(t="Kết câu bằng hệ quả hoặc so sánh", d="…, with knock-on effects on … / …, something … rarely achieve"),
        dict(t="Thử: nâng câu “Online games make students lazy.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🎯 TỪ BAND 6.5 LÊN 8: VIẾT VỀ VIDEO GAMES SAO CHO “SẮC”?

Ở band 6.5, câu của bạn đã đúng và rõ. Để lên 7.5–8, giám khảo cần thấy lập luận chặt hơn – không phải từ khó hơn.

3 điểm khác biệt:

1️⃣ Nêu cơ chế, không chỉ nêu kết quả
“because they are fun” → “games reward persistence and turn repetitive practice into a challenge”

2️⃣ Mở câu bằng cụm rút gọn
When carefully designed, … / Left unchecked, …

3️⃣ Kết câu bằng hệ quả hoặc so sánh
“…, with knock-on effects on children's concentration in class.”

⚠️ Tránh “affect” chung chung: nó không cho biết tác động tốt hay xấu. Hãy nói rõ: have a negative impact on / undermine / boost…

✍️ Thử thách: nâng câu “Online games make students lazy.” lên Band 8 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 8:
“Hours spent on online games can sap students' motivation to tackle more demanding tasks, such as revising for exams or reading in depth.”
→ Cụ thể (hours spent) + cơ chế (sap motivation) + ví dụ (revising, reading in depth).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 18/11 – Bài mẫu Speaking Part 1: Studies ----------------
post("2027-11-18", "speaking-part1-your-studies", "speaking", "grape",
 "Bài mẫu Speaking Part 1: Your studies",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🎓",
       title="Part 1:\n**Your studies**\ntrả lời tự nhiên",
       sub="4 câu hỏi Part 1 về việc học + câu trả lời mẫu dễ học, tô sẵn cụm từ hay.",
       tags=["Speaking Part 1", "University life"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: What subject are you studying?__",
              "I'm **majoring in** Business Administration at a university in Hanoi. I'm **in my second year** now, and so far I'm really enjoying it.",
              "__Q: Why did you choose this subject?__",
              "Mainly because I'd like to **run my own business** one day. My parents own a small shop, so I **grew up around** buying and selling."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: What do you like most about your university?__",
              "Probably the campus. It's quite green and peaceful, so it's **a great place to study between classes**.",
              "__Q: Is there anything you find difficult about your studies?__",
              "Yes, the group projects. It's not always easy to **meet deadlines** when everyone **has a different schedule**."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho chủ đề Study",
       items=[
        dict(t="major in + ngành", d="học chuyên ngành …"),
        dict(t="be in my second / final year", d="đang học năm hai / năm cuối"),
        dict(t="run my own business", d="tự kinh doanh, làm chủ"),
        dict(t="grow up around (sth)", d="lớn lên trong môi trường (gì đó)"),
        dict(t="meet a deadline", d="kịp hạn nộp"),
       ]),
 ],
 caption="""🎓 BÀI MẪU SPEAKING PART 1: YOUR STUDIES

Nếu bạn đang đi học, rất có thể giám khảo sẽ hỏi về việc học của bạn ngay ở Part 1. Đây là phần “khởi động” – trả lời tự nhiên, đúng trọng tâm là ghi điểm.

4 câu hỏi mẫu:
• What subject are you studying?
• Why did you choose this subject?
• What do you like most about your university?
• Is there anything you find difficult about your studies?

Công thức trả lời Part 1: trả lời thẳng → 1 lý do hoặc chi tiết → (tuỳ chọn) 1 cảm xúc. 2–3 câu là đủ.

Cụm từ đáng “mượn”: major in • be in my second year • run my own business • grow up around • meet deadlines

⚠️ Lỗi hay gặp: “I study at second year.” → “I'm in my second year.” và “I learn university.” → “I'm at university / I study at university.”

👉 Bạn đang học ngành gì? Trả lời câu 1 bằng 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Gợi ý luyện tập: trả lời câu “Do you prefer studying alone or in a group?” và dùng ít nhất 2 cụm trong bài (ví dụ: meet deadlines, have a different schedule).""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T6 19/11 – Cách làm Speaking Part 3: câu hỏi “A hay B?” ----------------
post("2027-11-19", "speaking-part3-cau-hoi-a-hay-b", "skill", "sky",
 "Speaking Part 3: 4 bước trả lời câu hỏi so sánh “Is it better to … or …?”",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🤔",
       title="Part 3:\ncâu hỏi **“A hay B?”**\ntrả lời sao cho sâu?",
       sub="Dạng “Is it better to … or …?” – 4 bước + bài mẫu chủ đề đời sống sinh viên.",
       tags=["Speaking Part 3", "University life"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="So sánh cả hai, chốt một bên",
       items=[
        dict(t="Chọn bên một cách có chừng mực", d="Overall, I'd go for… / For most people, A is probably better."),
        dict(t="Nêu ưu điểm chính của lựa chọn đó", d="The main advantage is that… + 1 ví dụ"),
        dict(t="Thừa nhận điểm mạnh của bên kia", d="That said, B has its own benefits…"),
        dict(t="Chốt lại kèm điều kiện", d="So I'd say A is better, unless…"),
       ]),
  dict(type="text", heading="Ví dụ trả lời", fs=26, label="🎙️ Is it better for students to live on campus or at home?",
       paras=["**Overall, I'd go for** living on campus, at least in the first year. **The main advantage is that** students learn to **stand on their own two feet** – cooking, budgeting and managing their time.",
              "**That said**, living at home **has its own benefits**, especially financially, since rent can be quite high.",
              "**So I'd say** campus life is better for most students, **unless** their university is close enough to commute to."]),
  dict(type="list", pill="⚠️ BẪY CẦN TRÁNH", heading="3 lỗi hay gặp + thử thách",
       items=[
        dict(t="Chỉ nói về MỘT lựa chọn", d="câu hỏi so sánh → nhắc đến cả hai phía"),
        dict(t="Dùng “more better”", d="~~more better~~ → better / much better / far better"),
        dict(t="Nói “It depends” rồi dừng", d="→ It depends on + điều kiện cụ thể, rồi giải thích"),
        dict(t="Thử: “Is it better to take a gap year or go straight to university?”", d="Comment câu trả lời theo 4 bước!"),
       ]),
 ],
 caption="""🤔 SPEAKING PART 3: CÂU HỎI “A HAY B?” – TRẢ LỜI SAO CHO SÂU?

“Is it better to … or …?”, “Which is more important, … or …?” – dạng câu hỏi so sánh hai lựa chọn khá quen thuộc trong Part 3. Nhiều bạn chọn một bên rồi chỉ nói về bên đó, nên câu trả lời thiếu chiều sâu.

4 bước:
1️⃣ Chọn bên có chừng mực: Overall, I'd go for… / For most people, … is probably better.
2️⃣ Nêu ưu điểm chính + 1 ví dụ: The main advantage is that…
3️⃣ Thừa nhận điểm mạnh của bên kia: That said, … has its own benefits.
4️⃣ Chốt lại kèm điều kiện: So I'd say…, unless…

⚠️ Lỗi hay gặp: “Living on campus is more better.” → “Living on campus is better / much better.”

💡 Bước 3 là chỗ ăn điểm: thừa nhận bên kia cho thấy bạn suy nghĩ đa chiều – đúng tinh thần của Part 3.

👉 Thử trả lời câu “Is it better to take a gap year or go straight to university?” theo 4 bước và comment bên dưới nhé!""",
 comment="""💡 Gợi ý trả lời: “For most people, I'd say going straight to university is probably better, mainly because they keep their study habits and don't lose momentum. That said, a gap year has its own benefits – working or travelling for a year can help young people figure out what they really want to study. So I'd recommend going straight to university, unless someone is genuinely unsure about their major.”""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T7 20/11 – Bài mẫu Task 1 Bar chart: tuần của sinh viên ----------------
post("2027-11-20", "task1-bar-tuan-cua-sinh-vien", "task1", "sky",
 "Bài mẫu Writing Task 1 Bar chart: thời gian sinh viên năm nhất và năm cuối dành cho 5 hoạt động",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="📊",
       title="Bar chart:\n**Tuần của sinh viên**\nnăm nhất vs năm cuối",
       sub="Mừng 20/11! Biểu đồ minh hoạ + bài mẫu + cụm từ so sánh hai nhóm đối tượng.",
       tags=["Writing Task 1", "Bar chart"]),
  dict(type="chart", heading="Đề bài", kind="bar",
       title="Average weekly hours spent on five activities by university students",
       labels=["Lectures", "Self-study", "Paid work", "Clubs", "Gaming"],
       series=[dict(name="First-year", vals=[20, 8, 6, 5, 7]), dict(name="Final-year", vals=[12, 15, 14, 2, 4])],
       unit="h", max=24, source="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo"),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, final-year students **devoted far more time to** self-study and paid work than first-year students, while the opposite was true for lectures, clubs and gaming.",
              "First-year students spent 20 hours a week in lectures, **the highest figure in the chart**, **compared with** just 12 hours for final-year students. **By contrast**, final-year students did 15 hours of self-study, **almost twice as much as** first-year students, and worked **more than twice as many hours** in paid jobs (14 **versus** 6)."]),
  dict(type="list", pill="📌 CỤM TỪ SO SÁNH", heading="Dùng lại cho bar chart 2 nhóm",
       items=[
        dict(t="devote (far) more time to …", d="dành (nhiều hơn hẳn) thời gian cho …"),
        dict(t="the opposite was true for …", d="điều ngược lại đúng với … – gom nhóm nhanh"),
        dict(t="the highest figure in the chart", d="số liệu cao nhất trong biểu đồ"),
        dict(t="compared with … / By contrast, …", d="so với … / Ngược lại, …"),
        dict(t="X versus Y", d="X so với Y – ghi số liệu gọn trong ngoặc"),
       ]),
 ],
 caption="""📊 BÀI MẪU WRITING TASK 1 – BAR CHART: TUẦN CỦA SINH VIÊN NĂM NHẤT VS NĂM CUỐI

Nhân ngày Nhà giáo Việt Nam 20/11, IELTS Ngọc Tỉnh chúc các thầy cô luôn mạnh khoẻ và tràn đầy cảm hứng đứng lớp! 💐 Và đây là bài mẫu Task 1 về chính “đời sống học đường”.

Đề: Biểu đồ cột thể hiện số giờ trung bình mỗi tuần sinh viên năm nhất và năm cuối dành cho 5 hoạt động. (Số liệu minh hoạ)

Cách viết overview: gom các hạng mục thành 2 nhóm, KHÔNG nêu số liệu.
→ Năm cuối: tự học và đi làm thêm nhiều hơn hẳn; ngược lại với lên lớp, câu lạc bộ, chơi game.

⚠️ Lỗi hay gặp: tả lần lượt từng cột từ trái sang phải → bài thành bản liệt kê số, thiếu so sánh.

Cụm từ dùng lại được:
• devote far more time to …
• the opposite was true for …
• the highest figure in the chart
• compared with … / By contrast, …

👉 Thử viết Body 2 (Clubs và Gaming) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“First-year students were also more active outside their studies, spending 5 hours a week on clubs and 7 hours on gaming, compared with only 2 and 4 hours respectively among final-year students.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 21/11 – Thử thách khẩu ngữ → trang trọng ----------------
post("2027-11-21", "thu-thach-khau-ngu-sang-trang-trong", "quiz", "ink",
 "Thử thách 8 câu: đổi từ khẩu ngữ sang từ trang trọng cho Writing (chủ đề đời sinh viên)",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="Nói thì được\nviết thì **chưa ổn**\n8 câu đổi giọng văn",
       sub="Đổi từ khẩu ngữ sang từ trang trọng – kỹ năng cần có cho Writing Task 2.",
       tags=["Writing Task 2", "University life"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **trang trọng** thay cho phần tô đậm",
       qs=[dict(q="Lots of **kids** today spend hours online.", opts=["children", "guys", "teens"]),
           dict(q="Tuition fees have risen **a lot** in recent years.", opts=["loads", "considerably", "so much"]),
           dict(q="Many students **find out about** scholarships too late.", opts=["get to know", "look out", "learn of"]),
           dict(q="Universities should **think about** offering more online courses.", opts=["consider", "think over", "reckon"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="Part-time jobs can **get in the way of** students' studies.", opts=["mess with", "interfere with", "block up"]),
           dict(q="**Loads of** graduates struggle to find jobs.", opts=["Tons of", "Plenty much", "A large number of"]),
           dict(q="The government should **cut** the cost of student housing.", opts=["reduce", "chop", "drop down"]),
           dict(q="Living on campus is **really good** for first-year students.", opts=["super good", "highly beneficial", "very nice"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="Nói vs viết",
       cols=["Khẩu ngữ (Speaking)", "Trang trọng (Writing)"],
       rows=[["kids", "children"],
             ["a lot / loads of", "considerably / a large number of"],
             ["find out (about) / think about", "discover, learn of / consider"],
             ["get in the way of", "interfere with"],
             ["really good", "highly beneficial"]],
       tip="Speaking dùng khẩu ngữ là tự nhiên – chỉ cần “đổi giọng” khi viết Task 2."),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: NÓI THÌ ĐƯỢC, VIẾT THÌ CHƯA ỔN

Tuần lễ tri ân thầy cô, mình cùng ôn một điều thầy cô nào cũng nhắc khi chữa bài: Writing Task 2 cần giọng văn trang trọng! “Lots of kids”, “a lot”, “really good”… rất tự nhiên khi nói, nhưng đưa vào bài viết học thuật thì nghe như văn nói.

Luật chơi: chọn từ trang trọng thay cho phần tô đậm (A / B / C). Làm xong comment số câu bạn đúng nhé!

Ghi nhớ nhanh:
• kids → children
• a lot → considerably; loads of → a large number of
• find out about → learn of / discover; think about → consider
• get in the way of → interfere with
• really good → highly beneficial

💡 Mẹo: nhiều cụm động từ (phrasal verbs) có một động từ đơn trang trọng hơn: find out → discover, cut down → reduce, put off → postpone.

⚠️ Không có nghĩa là Speaking phải nói “trang trọng” – Speaking dùng khẩu ngữ đúng chỗ lại càng tự nhiên.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. A – children
2. B – considerably
3. C – learn of
4. A – consider
5. B – interfere with
6. C – A large number of
7. A – reduce
8. B – highly beneficial""",
 tags="#IELTSWriting #TuVungIELTS"),

# ---------------- T2 22/11 – Ngữ pháp: động từ tường thuật ----------------
post("2027-11-22", "dong-tu-tuong-thuat-claim-argue", "grammar", "navy",
 "Động từ tường thuật claim, argue, suggest, concede: chọn đúng sắc thái trong Task 2",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🗣️",
       title="claim, argue,\n**suggest**…\nchọn sai là lệch ý",
       sub="Mỗi động từ tường thuật mang một sắc thái – chọn đúng để lập luận sắc hơn.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="compare", pill="① CLAIM  •  ② SUGGEST / INDICATE",
       heading="Mỗi động từ một **thái độ**",
       rows=[
        dict(label="① claim = cho là (người viết còn hoài nghi)",
             bad="Scientists claim that lack of sleep weakens the immune system.",
             good="Scientists **have shown** that lack of sleep weakens the immune system.",
             note="Điều đã được chứng minh → show / demonstrate. Claim ngầm ý “chưa chắc đúng”."),
        dict(label="② suggest / indicate = (dữ liệu) cho thấy – thận trọng",
             bad="This small study proves that video games improve memory.",
             good="This small study **suggests** that video games **may** improve memory.",
             note="Một nghiên cứu nhỏ chưa đủ để “prove” – hãy dùng suggest / indicate."),
       ]),
  dict(type="compare", pill="③ ARGUE  •  ④ CONCEDE / ACKNOWLEDGE",
       heading="Lập luận và **nhượng bộ**",
       rows=[
        dict(label="③ argue that … – KHÔNG dùng “discuss that”",
             bad="Many people discuss that university education should be free.",
             good="Many people **argue that** university education should be free.",
             note="discuss + danh từ (discuss an issue); muốn nối mệnh đề → argue that."),
        dict(label="④ concede / acknowledge = thừa nhận (một điểm của phía bên kia)",
             bad="I agree that games can be educational, but I disagree with this view.",
             good="**I concede that** games can be educational, but their drawbacks outweigh this.",
             note="“agree” rồi lại “disagree” → tự mâu thuẫn. Concede: thừa nhận một phần, rồi phản bác."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chọn động từ **đúng sắc thái**",
       instr="Mỗi câu chỉ có một đáp án hợp lý nhất.",
       qs=[dict(q="The company ______ that its energy drink boosts exam results, but there is little evidence.", opts=["claims", "demonstrates", "proves"]),
           dict(q="Early data ______ that the new app may reduce anxiety.", opts=["proves", "indicates", "claims"]),
           dict(q="Opponents of the policy ______ that it will hurt small businesses.", opts=["discuss", "argue", "concede"]),
           dict(q="While I ______ that tuition fees fund better facilities, I believe they exclude poorer students.", opts=["concede", "claim", "prove"])],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🗣️ CLAIM, ARGUE, SUGGEST… CHỌN SAI LÀ LỆCH Ý

Ở band 7+, động từ tường thuật không chỉ để “thay cho say”. Mỗi động từ thể hiện THÁI ĐỘ của người viết với thông tin – chọn sai là cả câu lệch ý.

4 điểm cần nhớ:
① claim = cho là (người viết còn hoài nghi) → điều đã chứng minh thì dùng show / demonstrate
② suggest / indicate = dữ liệu cho thấy (thận trọng) → đừng dùng “prove” cho một nghiên cứu nhỏ
③ argue that … = lập luận rằng; KHÔNG viết “discuss that…”
④ concede / acknowledge that … = thừa nhận một điểm của phía bên kia trước khi phản bác

⚠️ Lỗi hay gặp: “Some people discuss that…” → “Some people argue that…”

💡 Mẹo Task 2: dùng “concede” trong đoạn nhượng bộ (I concede that…, but…) giúp lập luận cân bằng và thuyết phục hơn.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. A – claims (có “little evidence” → người viết hoài nghi)
2. B – indicates (dữ liệu ban đầu + “may” → thận trọng)
3. B – argue that
4. A – concede (thừa nhận rồi phản bác)""",
 tags="#NguPhapIELTS #WritingTask2"),

# ---------------- T3 23/11 – Từ vựng: University life ----------------
post("2027-11-23", "tu-vung-university-life-co-ban", "vocab", "mint",
 "6 từ cơ bản chủ đề University life dùng cho đúng",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🏫",
       title="Chủ đề **University**\n6 từ quen thuộc\nnhưng hay dùng sai",
       sub="Từ vựng đời sinh viên – học đúng nghĩa, đúng cụm để nói và viết chính xác.",
       tags=["Speaking Part 1", "Writing Task 2"]),
  dict(type="vocab", heading="Chuyện **học hành**", items=[
       dict(w="lecturer", pos="(n)", vi="giảng viên đại học",
            col=["a lecturer in economics"],
            ex="My **lecturer** explains difficult ideas very clearly."),
       dict(w="semester", pos="(n)", vi="học kỳ",
            col=["at the end of the semester"],
            ex="I have five exams **at the end of this semester**."),
       dict(w="graduate from", pos="(v)", vi="tốt nghiệp (trường …)",
            col=["graduate from university"],
            ex="My brother **graduated from** university last year."),
  ]),
  dict(type="vocab", heading="Cuộc sống **sinh viên**", items=[
       dict(w="campus", pos="(n)", vi="khuôn viên trường",
            col=["live on campus"],
            ex="Many first-year students **live on campus**."),
       dict(w="dormitory (dorm)", pos="(n)", vi="ký túc xá",
            col=["share a dorm room"],
            ex="I **share a dorm room** with two other students."),
       dict(w="scholarship", pos="(n)", vi="học bổng",
            col=["win a scholarship", "apply for a scholarship"],
            ex="She **won a full scholarship** to study in Australia."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="lecturer • graduated from • on campus • scholarship",
       qs=["Living ______ saves me a lot of travelling time.",
           "Our ______ gave us extra reading for the weekend.",
           "He ______ the University of Danang in 2024.",
           "Without a ______, I couldn't afford to study abroad."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏫 CHỦ ĐỀ UNIVERSITY: 6 TỪ QUEN THUỘC NHƯNG HAY DÙNG SAI

Từ vựng đời sinh viên ai cũng “biết”, nhưng khi nói và viết lại hay sai cụm: “graduate university”, “live in campus”, “get a scholarship from studying”…

Chuyện học hành:
• lecturer – giảng viên đại học (không gọi là “teacher”)
• semester – học kỳ: at the end of the semester
• graduate FROM university – tốt nghiệp đại học

Cuộc sống sinh viên:
• live ON campus – sống trong khuôn viên trường
• share a dorm room – ở chung phòng ký túc xá
• win / apply for a scholarship – giành / nộp hồ sơ học bổng

⚠️ Lỗi hay gặp: “I graduated university in 2024.” → “I graduated FROM university in 2024.”

💡 Mẹo: ở đại học, người dạy bạn thường được gọi là “lecturer” hoặc “professor”; “teacher” thường dùng cho trường phổ thông.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. on campus
2. lecturer
3. graduated from
4. scholarship""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 24/11 – Lỗi sai: viết về video games ----------------
post("2027-11-24", "loi-sai-viet-ve-video-games", "mistake", "lemon",
 "4 lỗi hay gặp khi nói và viết về video games",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="👾",
       title="Viết về **game**\n4 lỗi khiến bài\ntụt band",
       sub="Lỗi tính từ, danh từ và cấu trúc hay gặp khi nói, viết về video games.",
       tags=["Writing Task 2", "Speaking"]),
  dict(type="compare", heading="Lỗi **từ loại & danh từ**",
       rows=[
        dict(label="① violence (danh từ) ≠ violent (tính từ)",
             bad="Parents worry that violence games make children aggressive.",
             good="Parents worry that **violent games** make children aggressive.",
             note="Đứng trước danh từ → cần tính từ: violent games, violent scenes."),
        dict(label="② entertainment là danh từ không đếm được",
             bad="Video games are a good entertainment for teenagers.",
             good="Video games are **a good form of entertainment** for teenagers.",
             note="Không dùng “a/an” trước entertainment; muốn đếm → a form of entertainment."),
       ]),
  dict(type="compare", heading="Lỗi **cấu trúc**",
       rows=[
        dict(label="③ “Dễ bị …” ≠ be easy to",
             bad="Teenagers are easy to become obsessed with online games.",
             good="Teenagers **can easily become** obsessed with online games.",
             note="S + be easy to V chỉ dùng khi S là TÂN NGỮ của V: This game is easy to play."),
        dict(label="④ make sb + tính từ / V nguyên mẫu (không “to”)",
             bad="Long gaming sessions can make players to become aggressive.",
             good="Long gaming sessions can **make players** more aggressive.",
             note="Hoặc: make players **become** aggressive (bỏ “to”)."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Sửa nhanh trước khi nộp bài",
       cols=["❌ Sai", "✅ Đúng"],
       rows=[["violence games", "violent games"],
             ["a good entertainment", "a good form of entertainment"],
             ["Teenagers are easy to become…", "Teenagers can easily become…"],
             ["make sb to become", "make sb + adj / make sb + V"]],
       tip="“Dễ bị …” → can easily + V / be prone to + N."),
 ],
 caption="""👾 VIẾT VỀ GAME: 4 LỖI KHIẾN BÀI TỤT BAND

Video games là chủ đề quen thuộc, nhưng chính vì “quen miệng” nên nhiều bạn mắc lỗi mà không để ý. Mỗi lỗi nhỏ, nhưng lặp lại nhiều lần sẽ kéo điểm Grammatical Range & Accuracy và Lexical Resource xuống.

4 lỗi cần sửa ngay:
① violence games ❌ → violent games (trước danh từ cần tính từ)
② a good entertainment ❌ → a good form of entertainment (entertainment không đếm được)
③ Teenagers are easy to become obsessed… ❌ → Teenagers can easily become obsessed…
④ make players to become aggressive ❌ → make players more aggressive / make players become aggressive

⚠️ Lỗi ③ là kiểu “dịch từng chữ” rất hay gặp: “dễ bị” KHÔNG phải “be easy to”. Cấu trúc này chỉ đúng khi chủ ngữ là thứ được tác động: This game is easy to learn.

💡 Mẹo: các danh từ không đếm được hay gặp khi viết về giải trí: entertainment, fun, equipment, advice → không dùng “a/an”.

👉 Lưu bài lại và soát lại bài viết gần nhất của bạn nhé!""",
 comment="""💡 Thử sức nhanh: câu nào ĐÚNG?
a) This puzzle game is easy to learn.
b) Football is a popular entertainment in my country.
c) Some games can make players more patient.
→ Câu a và c đúng. Sửa b: Football is a popular form of entertainment in my country.""",
 tags="#LoiSaiIELTS #IELTSWriting"),

# ---------------- T5 25/11 – Cụm từ: idioms về nước ----------------
post("2027-11-25", "idioms-ve-nuoc-water-sea", "phrase", "grape",
 "6 idioms có “water” và “sea / ocean” dùng tự nhiên trong Speaking",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="💧",
       title="6 idioms về\n**nước & biển**\nnói cực tự nhiên",
       sub="Thành ngữ liên quan đến nước – giúp câu trả lời Speaking sinh động hơn.",
       tags=["Speaking", "Idioms"]),
  dict(type="vocab", heading="Khi gặp **khó khăn**", items=[
       dict(w="in hot water", pos="(idiom)", vi="gặp rắc rối, bị khiển trách",
            col=["get into hot water"],
            ex="I **got into hot water** for forgetting my mum's birthday."),
       dict(w="keep your head above water", pos="(idiom)", vi="cố xoay xở để trụ được",
            col=["struggle to keep my head above water"],
            ex="With exams and a part-time job, I'm **struggling to keep my head above water**."),
       dict(w="a drop in the ocean", pos="(idiom)", vi="muối bỏ bể, chẳng thấm vào đâu",
            col=[],
            ex="My savings are **a drop in the ocean** compared with the cost of studying abroad."),
  ]),
  dict(type="vocab", heading="Khi **thử sức** & mọi việc suôn sẻ", items=[
       dict(w="test the waters", pos="(idiom)", vi="thăm dò trước khi quyết định",
            col=[],
            ex="I took a short online course to **test the waters** before choosing my major."),
       dict(w="plain sailing", pos="(idiom)", vi="suôn sẻ, dễ dàng",
            col=["not all plain sailing"],
            ex="Living abroad hasn't been **all plain sailing**, but I've learned a lot."),
       dict(w="water under the bridge", pos="(idiom)", vi="chuyện đã qua, bỏ qua đi",
            col=[],
            ex="We argued last year, but that's all **water under the bridge** now."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền idiom phù hợp",
       instr="in hot water • a drop in the ocean • test the waters • plain sailing",
       qs=["One small donation is just ______, but every little helps.",
           "He'll be ______ if his boss finds out he missed the meeting.",
           "Before opening a café, she sold coffee at a weekend market to ______.",
           "My first semester wasn't ______ – I almost failed two modules."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💧 6 IDIOMS VỀ NƯỚC & BIỂN – NÓI CỰC TỰ NHIÊN

Idioms dùng đúng lúc giúp câu trả lời Speaking sinh động và “có hồn” hơn. Hôm nay là 6 thành ngữ liên quan đến nước:

Khi gặp khó khăn:
• in hot water – gặp rắc rối, bị khiển trách
• keep your head above water – cố xoay xở để trụ được
• a drop in the ocean – muối bỏ bể

Khi thử sức & mọi việc suôn sẻ:
• test the waters – thăm dò trước khi quyết định
• plain sailing – suôn sẻ, dễ dàng
• water under the bridge – chuyện đã qua, bỏ qua đi

⚠️ Đừng nhồi idioms vào mọi câu. 1–2 idioms đúng ngữ cảnh trong cả phần thi là đủ tự nhiên.

💡 Đây là cách nói khẩu ngữ – rất hợp cho Speaking, không nên dùng trong Writing Task 2.

👉 Gần đây bạn có “get into hot water” vì chuyện gì không? Kể 1 câu dưới bình luận nhé 😄""",
 comment="""✅ ĐÁP ÁN
1. a drop in the ocean
2. in hot water
3. test the waters
4. plain sailing""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 26/11 – Bài mẫu Writing Task 2: chọn ngành học ----------------
post("2027-11-26", "bai-mau-task2-chon-nganh-dai-hoc", "writing", "cream",
 "Bài mẫu Writing Task 2 Discuss both views: chọn ngành theo đam mê hay theo việc làm",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🏛️",
       title="Học ngành mình thích\nhay ngành **dễ xin việc**?\nDiscuss both views",
       sub="Đề tự soạn + dàn ý + đoạn thân bài mẫu, tô sẵn cụm từ dùng lại được.",
       tags=["Writing Task 2", "University life"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people believe that students should choose a university subject they are passionate about, while others think they should choose one that leads to a well-paid job. Discuss both views and give your own opinion.__",
              "**Body 1:** chọn theo đam mê → động lực học lâu dài.",
              "**Body 2:** chọn theo việc làm → an toàn tài chính.",
              "**Quan điểm:** chọn ngành mình thích nhưng có nhu cầu tuyển dụng."]),
  dict(type="text", heading="Thân bài 1 – **Theo đam mê**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**Those who favour following their passion argue that** genuine interest **is the key to** long-term success. Students who enjoy their subject **are more inclined to** read beyond the syllabus, and this enthusiasm often **translates into** better grades.",
              "**By contrast**, someone **pushed into** a field they find dull may quickly lose motivation and even drop out before graduating."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Discuss both views",
       items=[
        dict(t="Those who favour … argue that …", d="mở đoạn trình bày quan điểm của một phía"),
        dict(t="be the key to …", d="là chìa khoá cho …"),
        dict(t="be more inclined to + V", d="có xu hướng … hơn"),
        dict(t="translate into …", d="chuyển hoá thành (kết quả cụ thể)"),
        dict(t="be pushed into (a field)", d="bị ép vào (một ngành học)"),
       ]),
 ],
 caption="""🏛️ BÀI MẪU WRITING TASK 2: HỌC NGÀNH MÌNH THÍCH HAY NGÀNH DỄ XIN VIỆC?

Đề (tự soạn): Some people believe that students should choose a university subject they are passionate about, while others think they should choose one that leads to a well-paid job. Discuss both views and give your own opinion.

Dàn ý gọn:
• Body 1 – Theo đam mê: có động lực học lâu dài, dễ đạt kết quả tốt
• Body 2 – Theo việc làm: an toàn tài chính, nhất là khi chi phí học tập cao
• Quan điểm: chọn ngành mình thích nhưng có nhu cầu tuyển dụng

Điểm hay của đoạn thân bài mẫu:
• Câu mở đoạn nêu rõ đây là quan điểm của ai: Those who favour… argue that…
• Lập luận có chuỗi nguyên nhân – kết quả: thích → đọc thêm → điểm cao
• Có phản đề ngắn (By contrast…) để làm ý chính thêm thuyết phục

⚠️ Lỗi hay gặp với đề “Discuss both views”: quên nêu ý kiến riêng → mất điểm Task Response dù hai đoạn thân bài viết rất tốt.

👉 Bạn chọn ngành theo đam mê hay theo cơ hội việc làm? Comment lý do bằng 1–2 câu tiếng Anh nhé!""",
 comment="""💡 Gợi ý mở đầu Body 2:
“On the other hand, supporters of a more practical approach argue that university is a costly investment that should lead to stable employment. Graduates in fields with strong demand, such as nursing or engineering, are far less likely to struggle financially after leaving university.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 27/11 – Bài mẫu Writing Task 2: khan hiếm nước sạch ----------------
post("2027-11-27", "bai-mau-task2-khan-hiem-nuoc-ngot", "writing", "cream",
 "Bài mẫu Writing Task 2 Causes & Solutions: khan hiếm nước ngọt",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🚰",
       title="Khủng hoảng\n**nước ngọt**\nCauses & Solutions",
       sub="Đề tự soạn + dàn ý + đoạn thân bài mẫu Band 8 về tình trạng khan hiếm nước ngọt.",
       tags=["Writing Task 2", "Water"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__In many parts of the world, fresh water is becoming increasingly scarce. What are the main causes of this, and what measures can be taken to address it?__",
              "**Body 1 – Nguyên nhân:** tưới tiêu nông nghiệp lãng phí; nhiệt độ tăng làm hạn hán kéo dài.",
              "**Body 2 – Giải pháp:** tưới nhỏ giọt; tái sử dụng nước thải đã qua xử lý."]),
  dict(type="text", heading="Thân bài 1 – **Nguyên nhân**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**By far the largest consumer of** fresh water is agriculture. In many regions, crops are still irrigated by **flooding entire fields**, a method in which much of the water **evaporates before it ever reaches** the roots.",
              "**Compounding this problem**, rising temperatures are making droughts longer and more frequent, **leaving** rivers and reservoirs **unable to recover** between dry seasons."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Causes & Solutions",
       items=[
        dict(t="By far the largest consumer of … is …", d="mở đoạn bằng nguyên nhân lớn nhất"),
        dict(t="evaporate before it ever reaches …", d="bay hơi trước khi kịp đến …"),
        dict(t="Compounding this problem, …", d="làm vấn đề thêm trầm trọng (thay cho “Moreover”)"),
        dict(t="leave sth unable to + V", d="khiến … không thể …"),
        dict(t="become increasingly scarce", d="ngày càng khan hiếm"),
       ]),
 ],
 caption="""🚰 BÀI MẪU WRITING TASK 2: KHAN HIẾM NƯỚC NGỌT – CAUSES & SOLUTIONS

Đề (tự soạn): In many parts of the world, fresh water is becoming increasingly scarce. What are the main causes of this, and what measures can be taken to address it?

Dàn ý gọn:
• Body 1 – Nguyên nhân: tưới tiêu nông nghiệp lãng phí + nhiệt độ tăng khiến hạn hán kéo dài
• Body 2 – Giải pháp: tưới nhỏ giọt + tái sử dụng nước thải đã qua xử lý

Vì sao đoạn mẫu đạt mức Band 8?
• Câu mở đoạn đi thẳng vào nguyên nhân LỚN NHẤT: By far the largest consumer of fresh water is agriculture.
• Giải thích CƠ CHẾ: tưới ngập cả cánh đồng → nước bay hơi trước khi tới rễ
• Nối nguyên nhân thứ hai tinh tế: Compounding this problem, … thay cho “Moreover, …”

⚠️ Lỗi hay gặp: viết “water is scarce because people waste water” – đúng nhưng quá chung chung. Hãy chỉ ra AI lãng phí và lãng phí THẾ NÀO.

👉 Thử viết câu chủ đề cho Body 2 (giải pháp) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 2:
“The most effective solution would be to modernise irrigation. Drip systems, which deliver water directly to the roots, can sharply reduce waste, and governments could subsidise them for small farmers. In cities, treated wastewater could also be reused for industry and landscaping, easing the pressure on rivers and reservoirs.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 28/11 – Thử thách: định nghĩa → từ vựng ----------------
post("2027-11-28", "thu-thach-dinh-nghia-ra-tu-vung", "quiz", "ink",
 "Thử thách 8 câu: đọc định nghĩa tiếng Anh, tìm từ vựng",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🔍",
       title="Đọc định nghĩa\n**đoán đúng từ**\nbạn được mấy câu?",
       sub="Luyện “nghĩ bằng tiếng Anh”: đọc định nghĩa, tìm từ – có sẵn chữ cái đầu gợi ý.",
       tags=["Từ vựng", "Speaking"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Tìm từ theo **định nghĩa**",
       instr="Chữ cái đầu đã cho sẵn.",
       qs=["d______ : a reduction in the usual price, e.g. on Black Friday",
           "s______ : money given to a student to help pay for their studies",
           "c______ : the land and buildings of a university",
           "d______ : a long period with little or no rain"]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["o______ : a very large area of salt water, such as the Pacific",
           "s______ : one of the two main periods of a university year",
           "d______ : the qualification you get when you finish university",
           "n______ : a short sleep, usually during the day"],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 HỌC LUÔN CỤM", heading="Từ + collocation hay đi kèm",
       cols=["Từ", "Cụm hay dùng"],
       rows=[["discount", "get a 20% discount on …"],
             ["drought", "a severe / prolonged drought"],
             ["semester", "at the end of the semester"],
             ["degree", "a degree in economics"],
             ["nap", "take a short nap"]],
       tip="Học từ bằng định nghĩa tiếng Anh giúp bạn paraphrase nhanh hơn khi nói."),
 ],
 caption="""🔍 THỬ THÁCH CUỐI TUẦN: ĐỌC ĐỊNH NGHĨA – ĐOÁN ĐÚNG TỪ

Black Friday vừa qua bạn có “săn” được discount nào không? 😄 Hôm nay mình “săn từ” nhé!

Luật chơi: đọc định nghĩa tiếng Anh và tìm từ phù hợp (đã có chữ cái đầu gợi ý). Làm xong comment số câu bạn đúng nhé!

Vì sao nên luyện kiểu này?
• Tập “nghĩ bằng tiếng Anh” thay vì dịch từ tiếng Việt
• Khi quên một từ lúc thi Speaking, bạn có thể diễn đạt bằng định nghĩa: “the money a student gets to help pay for university” thay cho “scholarship”
• Định nghĩa trong từ điển Anh – Anh chính là kho paraphrase miễn phí

💡 Mẹo: khi tra từ mới, đọc định nghĩa tiếng Anh TRƯỚC, nghĩa tiếng Việt SAU.

👉 Lưu bài lại để ôn nhé!""",
 comment="""✅ ĐÁP ÁN
1. discount
2. scholarship
3. campus
4. drought
5. ocean
6. semester
7. degree
8. nap""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T2 29/11 – Ngữ pháp: chủ ngữ giả It (quan điểm khách quan) ----------------
post("2027-11-29", "chu-ngu-gia-it-quan-diem-khach-quan", "grammar", "navy",
 "Chủ ngữ giả “It” để nêu quan điểm khách quan: It is believed / It could be argued that…",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="⚖️",
       title="Viết khách quan\nvới **It is said that**\nthay vì “I think”",
       sub="Chủ ngữ giả “It” giúp câu Task 2 khách quan, học thuật hơn – 4 điểm dùng đúng.",
       tags=["Writing Task 2", "Academic style"]),
  dict(type="compare", pill="① IT IS + V3 + THAT  •  ② IT COULD BE ARGUED",
       heading="Biến “people think” thành **câu khách quan**",
       rows=[
        dict(label="① It is widely believed / thought / said that …",
             bad="Lots of people think video games are bad for children.",
             good="**It is widely believed that** video games are harmful to children.",
             note="Dùng khi nêu quan điểm phổ biến – hợp với câu mở bài, câu nêu ý kiến trái chiều."),
        dict(label="② It could be argued that … – nêu lập luận nhẹ nhàng",
             bad="I think that space research is a waste of money.",
             good="**It could be argued that** space research is a poor use of public money.",
             note="Hợp khi đưa ra một lập luận chưa phải quan điểm cuối cùng của bạn."),
       ]),
  dict(type="compare", pill="③ KHÔNG BỎ “IT”  •  ④ KHÔNG TRỘN CẤU TRÚC",
       heading="Hai lỗi **chủ ngữ giả** cần tránh",
       rows=[
        dict(label="③ Tiếng Anh luôn cần chủ ngữ",
             bad="Is believed that sleep plays a key role in memory.",
             good="**It is believed that** sleep plays a key role in memory.",
             note="“Người ta cho rằng…” → vẫn phải có “It” ở đầu câu."),
        dict(label="④ Không viết “People are believed that …”",
             bad="People were once believed that the oceans could absorb any amount of waste.",
             good="**It was once believed that** the oceans could absorb any amount of waste.",
             note="Cách 2: The oceans were once believed **to be able to** absorb any amount of waste."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Viết lại câu bắt đầu bằng **It**",
       instr="Giữ nguyên nghĩa câu gốc.",
       qs=["People say that sleep is the best medicine.\n→ It ______",
           "Experts estimate that millions of tonnes of plastic enter the oceans every year.\n→ It ______",
           "Many people believe that university education should be free.\n→ It ______",
           "Someone could argue that video games teach teamwork.\n→ It ______"],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⚖️ VIẾT KHÁCH QUAN VỚI “IT IS SAID THAT” THAY VÌ “I THINK”

Trong Writing Task 2, viết “Lots of people think…” hay “I think…” liên tục khiến bài nghe như văn nói. Chủ ngữ giả “It” giúp câu khách quan và học thuật hơn.

4 điểm cần nhớ:
① It is widely believed / thought / said that … – nêu quan điểm phổ biến
② It could be argued that … – nêu một lập luận một cách nhẹ nhàng
③ Không bỏ “It”: “Is believed that…” ❌ → “It is believed that…” ✅
④ Không viết “People are believed that…” ❌ → “It is believed that…” hoặc “… are believed to + V”

💡 Mẹo dùng trong bài: câu mở bài nêu quan điểm phổ biến (It is often said that…), câu nêu lập luận phía bên kia (It could be argued that…). Phần ý kiến cá nhân thì cứ dùng “I believe…” cho rõ ràng.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. It is said that sleep is the best medicine.
2. It is estimated that millions of tonnes of plastic enter the oceans every year.
3. It is (widely) believed that university education should be free.
4. It could be argued that video games teach teamwork.""",
 tags="#NguPhapIELTS #WritingTask2"),

# ---------------- T3 30/11 – Từ vựng: Water & oceans ----------------
post("2027-11-30", "tu-vung-water-oceans-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Water & Oceans Band 7 cho Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🐋",
       title="Chủ đề **Oceans**\n6 cụm từ Band 7\nthay cho “dirty sea”",
       sub="Từ vựng về nước và đại dương cho Writing Task 2 & Speaking Part 3.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Tài nguyên **nước**", items=[
       dict(w="water-intensive", pos="(adj)", vi="tốn rất nhiều nước",
            col=["water-intensive crops"],
            ex="Rice and cotton are notoriously **water-intensive crops**."),
       dict(w="depletion", pos="(n)", vi="sự cạn kiệt",
            col=["the depletion of groundwater"],
            ex="**The depletion of groundwater** is forcing farmers to dig deeper wells."),
       dict(w="conserve", pos="(v)", vi="tiết kiệm, bảo tồn (tài nguyên)",
            col=["conserve water", "water conservation"],
            ex="Simple habits like taking shorter showers help **conserve water**."),
  ]),
  dict(type="vocab", heading="**Đại dương** đang bị đe doạ", items=[
       dict(w="marine reserve", pos="(n)", vi="khu bảo tồn biển",
            col=["establish a marine reserve"],
            ex="Fish populations often recover inside **marine reserves**, where fishing is banned."),
       dict(w="sustainable fishing", pos="(n)", vi="đánh bắt bền vững",
            col=["promote sustainable fishing"],
            ex="Strict catch limits are a key part of **sustainable fishing**."),
       dict(w="coral bleaching", pos="(n)", vi="hiện tượng san hô bị tẩy trắng",
            col=["cause coral bleaching"],
            ex="Warmer seas are a major cause of **coral bleaching**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="water-intensive • conserve • sustainable fishing • coral bleaching",
       qs=["Fixing leaking taps is an easy way to ______ water at home.",
           "Producing a single pair of jeans is surprisingly ______.",
           "Buying seafood from well-managed fisheries supports ______.",
           "As ocean temperatures rise, ______ becomes more common."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🐋 CHỦ ĐỀ WATER & OCEANS: 6 CỤM TỪ BAND 7 THAY CHO “DIRTY SEA”

Nước và đại dương là chủ đề hay gặp trong Writing Task 2 (môi trường, tài nguyên) và Speaking Part 3. Đừng chỉ dừng ở “the sea is dirty” hay “save water”!

Tài nguyên nước:
• water-intensive crops – cây trồng tốn nhiều nước
• the depletion of groundwater – sự cạn kiệt nước ngầm
• conserve water – tiết kiệm nước

Đại dương đang bị đe doạ:
• establish marine reserves – lập khu bảo tồn biển
• promote sustainable fishing – thúc đẩy đánh bắt bền vững
• cause coral bleaching – gây ra hiện tượng san hô bị tẩy trắng

💡 Mẹo: “conserve” trang trọng hơn “save” – rất hợp Writing: “Governments should encourage households to conserve water.”

⚠️ Số nhiều của “fish” thường vẫn là “fish”: Millions of fish are caught every day (“fishes” chỉ dùng khi nói về nhiều loài cá khác nhau).

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. conserve
2. water-intensive
3. sustainable fishing
4. coral bleaching""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 01/12 – Cách làm Writing: checklist soát lỗi 5 phút cuối ----------------
post("2027-12-01", "writing-checklist-soat-loi-5-phut", "skill", "sky",
 "Writing: checklist 4 bước soát lỗi trong 5 phút cuối",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="✅",
       title="5 phút cuối\nsoát bài Writing\n**theo checklist**",
       sub="Những lỗi “dễ sửa nhất” thường bị bỏ sót – checklist 4 bước + đoạn văn luyện soát lỗi.",
       tags=["Writing Task 1 & 2", "Accuracy"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Soát lần lượt từng loại lỗi",
       items=[
        dict(t="Động từ: đúng thì, đúng số ít / số nhiều?", d="The number of cars IS… / Most people HAVE…"),
        dict(t="Danh từ: đã có -s hoặc a / the chưa?", d="đọc riêng từng danh từ đếm được"),
        dict(t="Câu: có đủ chủ ngữ + động từ chính?", d="cẩn thận câu cụt bắt đầu bằng Because… / Which…"),
        dict(t="Từ nối: có lặp quá nhiều không?", d="Firstly, Moreover, In addition… mỗi đoạn 1–2 từ là đủ"),
       ]),
  dict(type="text", heading="Luyện thử: tìm **4 lỗi**", fs=27, label="🔍 ĐOẠN VĂN (tự viết)",
       paras=["Nowadays, many teenager spend several hours a day playing video games. This habit have both benefits and drawbacks.",
              "On the one hand, strategy games can improve problem-solving skill. Because players must plan several moves ahead.",
              "On the other hand, playing for too long can affect their sleep."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Tìm và sửa 4 lỗi",
       instr="Gợi ý: mỗi dòng dưới đây là một loại lỗi.",
       qs=["Một danh từ thiếu “-s” (câu 1)",
           "Một động từ chia sai số ít / số nhiều (câu 2)",
           "Một danh từ nữa cần ở dạng số nhiều (câu 3)",
           "Một câu cụt – thiếu mệnh đề chính (câu 4)"],
       cta="Comment 4 chỗ sửa – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""✅ 5 PHÚT CUỐI: SOÁT BÀI WRITING THEO CHECKLIST

Tháng 12 – mùa thi cuối kỳ và cũng là lúc nhiều bạn chốt lịch thi IELTS. Một thói quen nhỏ giúp bài viết “sạch” hơn hẳn: dành vài phút cuối để soát lỗi theo checklist, thay vì đọc lướt một lượt.

4 bước soát lỗi:
1️⃣ Động từ: đúng thì, đúng số ít / số nhiều? (The number of cars IS…)
2️⃣ Danh từ: đã có -s hoặc a / the chưa? (two reasonS, a problem)
3️⃣ Câu: có đủ chủ ngữ + động từ chính? (tránh câu cụt bắt đầu bằng “Because…”)
4️⃣ Từ nối: có lặp Firstly, Moreover… quá nhiều không?

💡 Mẹo: mỗi lượt soát chỉ tìm MỘT loại lỗi. Đọc 4 lượt nhanh, mỗi lượt một mục, sẽ hiệu quả hơn đọc 1 lượt chậm mà tìm mọi thứ.

⚠️ Lỗi hay gặp: “Many people prefer buses. Because they are cheap.” – vế “Because they are cheap.” đứng riêng là câu cụt → nối lại: Many people prefer buses because they are cheap.

👉 Tìm 4 lỗi trong đoạn văn ở ảnh 3 rồi comment cách sửa nhé!""",
 comment="""✅ ĐÁP ÁN
1. many teenager → many teenagers
2. This habit have → This habit has
3. improve problem-solving skill → improve problem-solving skills
4. “Because players must plan several moves ahead.” → nối vào câu trước: …can improve problem-solving skills because players must plan several moves ahead.""",
 tags="#IELTSWriting #MeoIELTS"),
]
