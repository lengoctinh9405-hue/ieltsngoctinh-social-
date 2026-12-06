"""Batch a9 – 35 bài ảnh (27/09/2027 – 31/10/2027)."""
from kit_anh import post, pdf_post

POSTS = [
# ---------------- T2 27/09 – Ngữ pháp: as … as / not as … as / twice as … as ----------------
post("2027-09-27", "so-sanh-ngang-as-as", "grammar", "navy",
 "as … as / not as … as / twice as … as: so sánh ngang và so sánh gấp … lần",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="⚖️",
       title="as … as\n**twice as … as**\ndùng sao cho đúng?",
       sub="So sánh ngang và so sánh gấp … lần: 4 quy tắc cho Writing Task 1 và Speaking.",
       tags=["Writing Task 1", "Speaking"]),
  dict(type="compare", pill="① NOT AS … AS  •  ② AS MUCH / MANY … AS",
       heading="Hai lỗi **so sánh ngang** hay gặp",
       rows=[
        dict(label="① Mở bằng “as” thì đóng bằng “as”",
             bad="Life in the countryside is not as stressful than city life.",
             good="Life in the countryside is **not as stressful as** city life.",
             note="Muốn dùng “than” → đổi thành: less stressful than city life."),
        dict(label="② Có danh từ: as much (không đếm được) / as many (đếm được)",
             bad="Villages don't have as much shops as towns.",
             good="Villages don't have **as many shops as** towns.",
             note="shops đếm được → many; traffic, noise, space → much."),
       ]),
  dict(type="compare", pill="③ GẤP … LẦN  •  ④ MỨC ĐỘ",
       heading="So sánh **bội số** & **mức độ**",
       rows=[
        dict(label="③ twice / three times + as … as",
             bad="Rents in the city centre are two times higher as those in the suburbs.",
             good="Rents in the city centre are **twice as high as** those in the suburbs.",
             note="Với “twice”, dùng twice as … as; không viết “twice higher than”."),
        dict(label="④ Thêm từ chỉ mức độ: nearly / just / nowhere near",
             bad="The suburbs are not as much crowded as the centre.",
             good="The suburbs are **nowhere near as crowded as** the centre.",
             note="nowhere near as = kém xa; nearly as = gần bằng; just as = y như."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Điền vào chỗ trống",
       instr="Mỗi chỗ trống điền 1–2 từ.",
       qs=["Buses in rural areas are not as frequent ______ those in the city.",
           "Small towns don't have ______ traffic as big cities.",
           "The city has ______ (gấp đôi) as many cinemas as the whole province.",
           "My village is ______ near as noisy as Ho Chi Minh City."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⚖️ “AS … AS” VÀ “TWICE AS … AS”: DÙNG SAO CHO ĐÚNG?

So sánh ngang và so sánh gấp … lần xuất hiện rất nhiều trong Writing Task 1 (so sánh số liệu) và Speaking (so sánh quê với thành phố). Nhưng chỉ một chữ “than” đặt sai chỗ là câu mất điểm ngữ pháp.

4 quy tắc cần nhớ:
① Mở bằng “as” thì đóng bằng “as”: not as stressful AS city life
② Có danh từ: as much + N không đếm được / as many + N đếm được: as many shops as
③ Gấp … lần: twice / three times as high as …
④ Thêm mức độ: nearly as (gần bằng), just as (y như), nowhere near as (kém xa)

⚠️ Lỗi hay gặp: “two times higher as” → viết “twice as high as”.

💡 Trong Task 1, so sánh bằng “twice as many … as” giúp bạn nêu số liệu mà không phải liệt kê từng con số.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài lại để ôn trước khi viết Task 1!""",
 comment="""✅ ĐÁP ÁN
1. as (not as frequent as)
2. as much (traffic không đếm được)
3. twice (twice as many … as)
4. nowhere (nowhere near as … as)""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 28/09 – Từ vựng: Urban vs rural life ----------------
post("2027-09-28", "tu-vung-urban-rural-band-8", "vocab", "mint",
 "6 cụm từ Band 8 chủ đề Thành thị vs Nông thôn cho Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🏙️",
       title="Thành thị vs\n**nông thôn**\n6 cụm từ Band 8",
       sub="Sắc thái học thuật cho Task 2 và Speaking Part 3 – ngoài “modern” và “peaceful”.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Thành phố & **khoảng cách**", items=[
       dict(w="the urban–rural divide", pos="(n)", vi="khoảng cách (thu nhập, cơ hội) giữa thành thị và nông thôn",
            col=["narrow the urban–rural divide"],
            ex="Investment in rural schools could help **narrow the urban–rural divide**."),
       dict(w="amenities", pos="(n)", vi="tiện ích (bệnh viện, trường học, chợ…)",
            col=["access to basic amenities", "local amenities"],
            ex="Some villagers still travel for hours to gain **access to basic amenities**."),
       dict(w="gentrification", pos="(n)", vi="quá trình “nâng cấp” khu phố cũ khiến giá nhà tăng, dân gốc phải rời đi",
            col=["undergo gentrification"],
            ex="As the old quarter **underwent gentrification**, many long-term residents were priced out."),
  ]),
  dict(type="vocab", heading="Nông thôn **vắng dần**", items=[
       dict(w="rural depopulation", pos="(n)", vi="sự suy giảm dân số ở nông thôn",
            col=["accelerate rural depopulation"],
            ex="A lack of skilled jobs has **accelerated rural depopulation** in many provinces."),
       dict(w="a close-knit community", pos="(n)", vi="cộng đồng gắn bó, thân thiết",
            col=["a close-knit rural community"],
            ex="Villages often have **a close-knit community** where neighbours look out for one another."),
       dict(w="(be) left behind", pos="(phrase)", vi="bị bỏ lại phía sau (về kinh tế, cơ hội)",
            col=["feel left behind", "risk being left behind"],
            ex="Without investment, remote areas **risk being left behind** economically."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="urban–rural divide • amenities • rural depopulation • close-knit",
       qs=["Young people moving away for work is the main cause of ______.",
           "In a ______ village, everyone knows everyone else.",
           "The new suburb offers residents better ______, such as parks and clinics.",
           "Better roads and clinics in villages could help narrow the ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏙️ THÀNH THỊ VS NÔNG THÔN: 6 CỤM TỪ BAND 8 NGOÀI “MODERN” VÀ “PEACEFUL”

Đề Task 2 và Speaking Part 3 về thành thị – nông thôn rất hay gặp: vì sao người trẻ rời quê? Thành phố phát triển thì ai chịu thiệt? Muốn lên band 7–8, bạn cần từ vựng có sắc thái thay vì chỉ “modern”, “crowded”, “peaceful”.

Thành phố & khoảng cách:
• narrow the urban–rural divide – thu hẹp khoảng cách thành thị – nông thôn
• access to basic amenities – được tiếp cận tiện ích cơ bản
• undergo gentrification – khu phố cũ bị “nâng cấp”, giá nhà tăng

Nông thôn vắng dần:
• accelerate rural depopulation – đẩy nhanh việc nông thôn vắng người
• a close-knit community – cộng đồng gắn bó
• risk being left behind – có nguy cơ bị bỏ lại phía sau

💡 Mẹo: “amenities” luôn dùng số nhiều khi nói chung về tiện ích: access to basic amenities (không viết “an amenity” trong trường hợp này).

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. rural depopulation
2. close-knit
3. amenities
4. urban–rural divide""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 29/09 – Cách làm Speaking Part 1: khung A-R-E ----------------
post("2027-09-29", "speaking-part1-tra-loi-du-y-are", "skill", "sky",
 "Speaking Part 1: trả lời đủ ý với khung Answer – Reason – Example",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🗣️",
       title="Part 1: trả lời\n**quá ngắn**?\nThử khung A-R-E",
       sub="Answer – Reason – Example: 3 bước để câu trả lời Part 1 dài 2–3 câu, tự nhiên.",
       tags=["Speaking Part 1", "Online learning"]),
  dict(type="list", pill="🧭 KHUNG 3 BƯỚC", heading="Mỗi câu trả lời = 2–3 câu",
       items=[
        dict(t="ANSWER: trả lời thẳng câu hỏi", d="Yes, I do. / Not really. / I prefer …"),
        dict(t="REASON: nêu 1 lý do", d="because … / The main reason is that …"),
        dict(t="EXAMPLE: thêm 1 ví dụ hoặc chi tiết", d="For example, … / Last week, I …"),
        dict(t="Nối bằng từ đơn giản", d="because, so, actually, for example – không cần từ khó"),
       ]),
  dict(type="text", heading="Ví dụ: **ngắn** vs **A-R-E**", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Do you like studying online?__",
              "❌ Yes, I like it.",
              "✅ **[A]** Yes, I quite like it. **[R]** The main reason is that I can study at home, so I don't waste time travelling. **[E]** For example, last term I took an online maths course and watched the lessons again before my exam.",
              "__Q: Do you prefer studying alone or with friends?__",
              "✅ **[A]** With friends, definitely. **[R]** I find it easier to stay focused when someone is studying next to me. **[E]** My best friend and I often revise together at a café near my house."]),
  dict(type="list", pill="⚠️ BẪY CẦN TRÁNH", heading="3 lỗi hay gặp + thử thách",
       items=[
        dict(t="Chỉ trả lời Yes / No", d="giám khảo gần như không có gì để đánh giá"),
        dict(t="Lặp nguyên câu hỏi", d="Do you like…? → Yes, I like… → thử: Yes, I'm really into…"),
        dict(t="Kể lan man như Part 2", d="Part 1 chỉ cần 2–3 câu cho mỗi câu hỏi"),
        dict(t="Thử: “Do you use the Internet a lot?”", d="Comment câu trả lời A-R-E của bạn!"),
       ]),
 ],
 caption="""🗣️ SPEAKING PART 1: TRẢ LỜI QUÁ NGẮN? THỬ KHUNG A-R-E

“Do you like studying online?” – “Yes, I like it.” Câu trả lời đúng ngữ pháp nhưng quá ngắn, giám khảo gần như không có gì để đánh giá khả năng nói của bạn.

Khung A-R-E giúp mỗi câu trả lời dài 2–3 câu, tự nhiên:
1️⃣ ANSWER – trả lời thẳng: Yes, I quite like it. / Not really.
2️⃣ REASON – 1 lý do: The main reason is that …
3️⃣ EXAMPLE – 1 ví dụ hoặc chi tiết: For example, last term I …

Chỉ cần nối bằng từ đơn giản: because, so, actually, for example.

⚠️ Lỗi hay gặp: lặp nguyên câu hỏi – “Do you like…? → Yes, I like…”. Thử đổi cách nói: Yes, I'm really into it. / Yes, I quite enjoy it.

💡 Part 1 không cần dài: 2–3 câu là đủ. Nói quá dài như Part 2 dễ bị “lạc đề” và hết thời gian cho câu sau.

👉 Trả lời câu “Do you use the Internet a lot?” theo khung A-R-E và comment bên dưới nhé!""",
 comment="""💡 Gợi ý trả lời A-R-E:
“Yes, quite a lot, actually. That's because most of my homework is online now. For example, last night I spent about two hours on a history project website.”
→ A: Yes, quite a lot • R: most of my homework is online • E: last night I spent…""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T5 30/09 – Cụm từ: kể về học online ----------------
post("2027-09-30", "cum-tu-ke-ve-hoc-online", "phrase", "grape",
 "6 cụm từ tự nhiên khi kể về việc học online (Speaking)",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="💻",
       title="Kể về **học online**\nkhông chỉ\n“it's convenient”",
       sub="6 cụm từ tự nhiên khi kể chuyện học qua Zoom, Google Meet – hợp cho Speaking Part 1–2.",
       tags=["Speaking Part 1 & 2", "Online learning"]),
  dict(type="vocab", heading="Khi học online **thuận lợi**", items=[
       dict(w="at my own pace", pos="(phrase)", vi="theo tốc độ của riêng mình",
            col=["learn at your own pace"],
            ex="With recorded lectures, I can learn **at my own pace** and rewatch the hard parts."),
       dict(w="fit sth around sth", pos="(phr v)", vi="sắp xếp (việc học) xen vào (lịch khác)",
            col=["fit my studies around my job"],
            ex="Online courses let me **fit my studies around** my part-time job."),
       dict(w="catch up on", pos="(phr v)", vi="học bù, theo kịp phần bị lỡ",
            col=["catch up on missed lessons"],
            ex="When I was ill, I **caught up on** the missed lessons over the weekend."),
  ]),
  dict(type="vocab", heading="Khi có **trục trặc**", items=[
       dict(w="my connection keeps dropping", pos="(phrase)", vi="mạng cứ bị rớt liên tục",
            col=["the connection dropped"],
            ex="I missed half the lecture because **my connection kept dropping**."),
       dict(w="zone out", pos="(phr v)", vi="lơ đãng, “bay” mất tập trung",
            col=["zone out during long lectures"],
            ex="It's easy to **zone out** when you're staring at a screen for hours."),
       dict(w="keep up with", pos="(phr v)", vi="theo kịp (lớp, bài giảng)",
            col=["keep up with the class"],
            ex="Some students struggle to **keep up with** the class without a teacher beside them."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="at my own pace • fit … around • zoned out • keep up with",
       qs=["I can pause the videos, so I learn ______.",
           "Sorry, I ______ for a minute. Could you repeat that?",
           "She has to ______ her evening classes ______ her full-time job.",
           "The course moves so fast that I can hardly ______ it."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💻 KỂ VỀ HỌC ONLINE – ĐỪNG CHỈ NÓI “IT'S CONVENIENT”

“Do you like studying online?”, “Describe an online course you took” – học online giờ là chủ đề rất gần gũi trong Speaking Part 1–2. Đây là 6 cụm từ giúp bạn kể chuyện tự nhiên hơn hẳn.

Khi học online thuận lợi:
• learn at my own pace – học theo tốc độ của mình
• fit my studies around my job – sắp xếp việc học xen vào lịch làm
• catch up on missed lessons – học bù bài bị lỡ

Khi có trục trặc:
• my connection keeps dropping – mạng cứ bị rớt
• zone out – lơ đãng, mất tập trung
• keep up with the class – theo kịp lớp

⚠️ Lưu ý: “zone out” và “my connection keeps dropping” là khẩu ngữ – rất hợp cho Speaking, không dùng trong Writing Task 2.

👉 Bạn thích học online hay học trực tiếp hơn? Trả lời 1–2 câu tiếng Anh có dùng một cụm trong bài nhé!""",
 comment="""✅ ĐÁP ÁN
1. at my own pace
2. zoned out
3. fit … around (fit her evening classes around her full-time job)
4. keep up with""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 01/10 – Bài mẫu Writing Task 2: học online vs học trực tiếp ----------------
post("2027-10-01", "bai-mau-task2-hoc-online-vs-truc-tiep", "writing", "cream",
 "Bài mẫu Writing Task 2 Discuss both views: học online có thay thế lớp học truyền thống?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🏫",
       title="Học online\n**thay thế lớp học?**\nDiscuss both views",
       sub="Đề tự soạn + dàn ý + đoạn thân bài mẫu, tô sẵn cụm từ dùng lại được.",
       tags=["Writing Task 2", "Online learning"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people believe that online courses will soon replace traditional classroom learning, while others think face-to-face teaching will always be necessary. Discuss both views and give your own opinion.__",
              "**Body 1 – Quan điểm 1:** học online linh hoạt, rẻ, học được từ trường hàng đầu.",
              "**Body 2 – Quan điểm 2 (đồng ý):** lớp trực tiếp giữ kỷ luật, phản hồi ngay, rèn kỹ năng xã hội."]),
  dict(type="text", heading="Thân bài 2 – **Quan điểm của tôi**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**On the other hand, there is a strong case for arguing that** classrooms are unlikely to disappear. Face-to-face teaching provides a structure that many learners, particularly teenagers, **find hard to impose on themselves** at home.",
              "In a physical classroom, teachers can **spot confusion at a glance** and adjust their explanation immediately, something that is far more difficult through a screen. **Equally important**, school is where young people learn to cooperate and **resolve conflicts with their peers** – skills that no video lecture can fully teach."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Discuss both views",
       items=[
        dict(t="There is a strong case for arguing that …", d="có cơ sở vững chắc để cho rằng … (mở đoạn)"),
        dict(t="find sth hard to impose on oneself", d="khó tự áp đặt (kỷ luật, nề nếp) cho bản thân"),
        dict(t="spot confusion at a glance", d="nhìn qua là nhận ra người học đang bối rối"),
        dict(t="Equally important, …", d="quan trọng không kém – thay cho “Moreover”"),
        dict(t="resolve conflicts with one's peers", d="giải quyết mâu thuẫn với bạn bè cùng trang lứa"),
       ]),
 ],
 caption="""🏫 BÀI MẪU WRITING TASK 2: HỌC ONLINE CÓ THAY THẾ ĐƯỢC LỚP HỌC?

Đề (tự soạn): Some people believe that online courses will soon replace traditional classroom learning, while others think face-to-face teaching will always be necessary. Discuss both views and give your own opinion.

Dàn ý gọn:
• Body 1 – Quan điểm 1: học online linh hoạt, rẻ, học được từ trường hàng đầu
• Body 2 – Quan điểm 2 (cũng là ý kiến của người viết): lớp trực tiếp giữ kỷ luật, giáo viên phản hồi ngay, rèn kỹ năng xã hội

Điểm hay của đoạn thân bài mẫu:
• Câu mở đoạn rõ ràng: There is a strong case for arguing that…
• Mỗi lý do đều được GIẢI THÍCH (giáo viên nhận ra học sinh bối rối và giảng lại ngay)
• So sánh trực tiếp với học online: something that is far more difficult through a screen

⚠️ Lỗi hay gặp: với dạng Discuss both views, nhiều bạn quên nêu ý kiến riêng. Hãy nói rõ quan điểm ở mở bài và nhắc lại ở kết bài.

👉 Thử viết câu chủ đề cho Body 1 (quan điểm ủng hộ học online) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“On the one hand, supporters of online learning point out that it offers a level of flexibility that traditional schools cannot match.”
→ Sau đó giải thích: học mọi lúc mọi nơi, chi phí thấp hơn, học được khoá của các trường danh tiếng.""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 02/10 – Bài mẫu Writing Task 2: liên lạc nhân viên ngoài giờ ----------------
post("2027-10-02", "bai-mau-task2-lien-lac-ngoai-gio", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree/Disagree: cấm sếp liên lạc nhân viên ngoài giờ làm?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="📵",
       title="Cấm sếp nhắn tin\n**ngoài giờ làm?**\nAgree or disagree",
       sub="Chủ đề Work-life balance – đề tự soạn, dàn ý và đoạn thân bài mẫu tô sẵn cụm hay.",
       tags=["Writing Task 2", "Work-life balance"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people think that employers should not be allowed to contact their staff outside working hours. To what extent do you agree or disagree?__",
              "**Quan điểm:** đồng ý phần lớn (largely agree).",
              "**Body 1:** tin nhắn ngoài giờ → không nghỉ ngơi thật sự, giảm năng suất.",
              "**Body 2:** ngoại lệ: tình huống khẩn cấp, ngành y tế → cần quy định rõ, không cấm tuyệt đối."]),
  dict(type="text", heading="Thân bài 1 – **Vì sao đồng ý**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**The main argument for such a rule is that** constant messages **turn home into an extension of the office**. When employees know their manager may call at any moment, they are **never truly off duty**, even during dinner or at weekends.",
              "Over time, this can harm their sleep and family life. **Ironically**, it may also reduce productivity, since tired workers tend to make more mistakes. A clear boundary, by contrast, allows staff to **return to work refreshed**."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Agree / Disagree",
       items=[
        dict(t="The main argument for … is that …", d="lý lẽ chính ủng hộ … là … (mở đoạn)"),
        dict(t="turn home into an extension of the office", d="biến nhà thành “văn phòng nối dài”"),
        dict(t="be never truly off duty", d="không bao giờ thật sự được nghỉ, luôn trong tư thế làm việc"),
        dict(t="Ironically, …", d="trớ trêu thay – nêu hệ quả ngược với mong muốn"),
        dict(t="return to work refreshed", d="quay lại làm việc với tinh thần sảng khoái"),
       ]),
 ],
 caption="""📵 BÀI MẪU WRITING TASK 2: CÓ NÊN CẤM SẾP LIÊN LẠC NHÂN VIÊN NGOÀI GIỜ?

Đề (tự soạn): Some people think that employers should not be allowed to contact their staff outside working hours. To what extent do you agree or disagree?

Dàn ý gọn (đồng ý phần lớn):
• Body 1 – Vì sao đồng ý: tin nhắn ngoài giờ khiến nhân viên không nghỉ ngơi thật sự → hại sức khoẻ, giảm năng suất
• Body 2 – Ngoại lệ: tình huống khẩn cấp, ngành y tế → nên có quy định rõ ràng thay vì cấm tuyệt đối

Điểm hay của đoạn thân bài mẫu:
• Chuỗi lập luận rõ: tin nhắn liên tục → không nghỉ ngơi → mệt mỏi → năng suất giảm
• “Ironically, …” – chỉ ra hệ quả ngược, khiến lập luận sắc hơn
• Cụm đắt: turn home into an extension of the office, never truly off duty

💡 Mẹo: với đề “To what extent…”, đồng ý PHẦN LỚN kèm một ngoại lệ hợp lý thường thuyết phục hơn đồng ý 100%.

👉 Thử viết câu chủ đề cho Body 2 (ngoại lệ) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 2:
“That said, a complete ban would be unrealistic in certain professions, such as healthcare, where an emergency can arise at any hour.”
→ Kết đoạn: đề xuất quy định rõ ràng (chỉ liên lạc khi khẩn cấp, có trả thêm lương) thay vì cấm tuyệt đối.""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 03/10 – Thử thách odd one out: collocation thiên tai & ô nhiễm ----------------
post("2027-10-03", "thu-thach-odd-one-out-collocation", "quiz", "ink",
 "Thử thách 8 câu odd one out: từ nào KHÔNG đi được với cụm (thiên tai & ô nhiễm)",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="Odd one out:\n**từ nào lạc loài?**\n8 câu Band 8",
       sub="Thiên tai & ô nhiễm: 3 từ đi được với cụm, 1 từ thì không – tìm ra nó!",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Từ nào **KHÔNG** đi được?",
       qs=[dict(q="______ the risk of flooding", opts=["reduce", "shorten", "minimise", "lessen"]),
           dict(q="______ wind", opts=["strong", "high", "heavy", "gale-force"]),
           dict(q="______ rain", opts=["strong", "heavy", "torrential", "driving"]),
           dict(q="______ emissions", opts=["cut", "curb", "slash", "decline"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="______ damage", opts=["extensive", "wide", "widespread", "severe"]),
           dict(q="a ______ threat", opts=["serious", "grave", "high", "major"]),
           dict(q="______ a flood warning", opts=["issue", "do", "lift", "put out"]),
           dict(q="______ a disaster", opts=["deter", "avert", "prevent", "avoid"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="Đúng cụm – sai cụm",
       cols=["✅ Nói", "❌ Không nói"],
       rows=[["heavy / torrential rain", "~~strong rain~~"],
             ["strong / high winds", "~~heavy wind~~"],
             ["cut / curb emissions", "~~decline emissions~~"],
             ["widespread damage", "~~wide damage~~"],
             ["avert a disaster", "~~deter a disaster~~"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: ODD ONE OUT – TỪ NÀO “LẠC LOÀI”?

Tiếng Việt nói “mưa to, gió to” – nhưng tiếng Anh lại là HEAVY rain và STRONG wind. Collocation không theo logic dịch từng chữ, chỉ có cách học theo cụm.

Luật chơi: mỗi câu có 4 từ, 3 từ đi được với cụm, 1 từ thì KHÔNG. Tìm từ “lạc loài” rồi comment số câu bạn đúng nhé!

5 cặp đúng – sai đáng nhớ:
• heavy / torrential rain – không nói “strong rain”
• strong / high winds – không nói “heavy wind”
• cut / curb emissions – không nói “decline emissions” (decline là nội động từ: emissions declined)
• widespread damage – không nói “wide damage”
• avert a disaster – không nói “deter a disaster”

💡 Mẹo: khi học một danh từ chủ đề (rain, damage, emissions…), ghi luôn 2–3 động từ / tính từ đi kèm nó.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN (từ KHÔNG đi được)
1. B – shorten (reduce / minimise / lessen the risk)
2. C – heavy (strong / high / gale-force wind)
3. A – strong (heavy / torrential / driving rain)
4. D – decline (cut / curb / slash emissions)
5. B – wide (extensive / widespread / severe damage)
6. C – high (a serious / grave / major threat)
7. B – do (issue / lift / put out a warning)
8. A – deter (avert / prevent / avoid a disaster)""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 04/10 – Ngữ pháp: tính từ đuôi -ed / -ing ----------------
post("2027-10-04", "tinh-tu-duoi-ed-ing", "grammar", "navy",
 "Tính từ đuôi -ed / -ing: 4 quy tắc tránh lỗi band 5",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="😴",
       title="bored hay\n**boring**?\nSai là đổi nghĩa!",
       sub="Tính từ đuôi -ed / -ing: 4 quy tắc + bài tập – lỗi band 5 rất hay gặp khi nói.",
       tags=["Speaking", "Writing"]),
  dict(type="compare", pill="① -ED: CẢM XÚC  •  ② -ING: TÍNH CHẤT",
       heading="Ai **cảm thấy**, cái gì **gây ra**?",
       rows=[
        dict(label="① -ed: người cảm thấy thế nào",
             bad="I was very boring during the online lesson.",
             good="I was very **bored** during the online lesson.",
             note="“I was boring” = tôi là người nhạt nhẽo 😅 – nghĩa khác hẳn!"),
        dict(label="② -ing: sự việc gây ra cảm xúc",
             bad="Living in a big city can be very tired.",
             good="Living in a big city can be very **tiring**.",
             note="Cuộc sống ở thành phố khiến ta mệt → tiring."),
       ]),
  dict(type="compare", pill="③ NGƯỜI + -ING  •  ④ -ED + GIỚI TỪ",
       heading="Hai chỗ **dễ nhầm** hơn",
       rows=[
        dict(label="③ -ing cho người = người đó gây cảm xúc cho người khác",
             bad="Our teacher is very interested, so nobody falls asleep.",
             good="Our teacher is very **interesting**, so nobody falls asleep.",
             note="interested = (mình) thấy hứng thú; interesting = thú vị (với người khác)."),
        dict(label="④ Cảm xúc + giới từ: excited about, interested in…",
             bad="I'm really exciting about my trip to the countryside.",
             good="I'm really **excited about** my trip to the countryside.",
             note="Sau giới từ chỉ cảm xúc luôn là dạng -ed: worried about, disappointed with."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia tính từ -ed hay -ing",
       instr="Viết đúng dạng của từ trong ngoặc.",
       qs=["The news about the flood was really ______ (shock).",
           "I felt ______ (relax) after a weekend in my grandparents' village.",
           "Waiting in traffic every day is so ______ (annoy).",
           "My little brother is ______ (frighten) of thunderstorms."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""😴 “I'M BORING” HAY “I'M BORED”? SAI LÀ ĐỔI NGHĨA!

Nói “I was very boring in class” nghĩa là… bạn là người nhạt nhẽo, chứ không phải bạn thấy chán. Lỗi -ed / -ing rất nhỏ nhưng làm giám khảo hiểu sai ý bạn.

4 quy tắc cần nhớ:
① -ed: người CẢM THẤY thế nào → I was bored. I felt relaxed.
② -ing: sự việc GÂY RA cảm xúc → Living in a big city is tiring.
③ -ing cũng dùng cho người khi người đó gây cảm xúc cho người khác → Our teacher is interesting.
④ Cảm xúc + giới từ → luôn -ed: excited about, interested in, worried about

⚠️ Lỗi hay gặp: “I'm interesting in music.” → I'm interested in music.

💡 Mẹo: tự hỏi “Ai CẢM THẤY?” → -ed. “Cái gì GÂY RA cảm xúc?” → -ing.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài để ôn lại!""",
 comment="""✅ ĐÁP ÁN
1. shocking (tin tức gây sốc)
2. relaxed (tôi cảm thấy thư giãn)
3. annoying (việc chờ đợi gây khó chịu)
4. frightened (em tôi cảm thấy sợ – frightened of)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 05/10 – Từ vựng: Online learning ----------------
post("2027-10-05", "tu-vung-online-learning-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Online learning Band 7 cho Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🎓",
       title="Chủ đề\n**Online learning**\n6 cụm từ Band 7",
       sub="Nói được cả lợi ích lẫn thách thức của học online – có collocation và câu ví dụ Task 2.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="**Lợi ích** của học online", items=[
       dict(w="make sth accessible to", pos="(phrase)", vi="giúp (ai) dễ tiếp cận (cái gì)",
            col=["make education accessible to everyone"],
            ex="Online platforms have **made higher education accessible to** people in remote areas."),
       dict(w="interactive", pos="(adj)", vi="có tính tương tác",
            col=["interactive exercises", "interactive quizzes"],
            ex="**Interactive quizzes** keep learners far more engaged than long video lectures."),
       dict(w="a wealth of", pos="(phrase)", vi="rất nhiều, dồi dào (tài liệu, nguồn…)",
            col=["a wealth of resources"],
            ex="Learners now have **a wealth of** free resources, from lectures to practice tests."),
  ]),
  dict(type="vocab", heading="**Thách thức**", items=[
       dict(w="self-discipline", pos="(n)", vi="tính tự giác, kỷ luật bản thân",
            col=["require a great deal of self-discipline"],
            ex="Studying online **requires a great deal of self-discipline**."),
       dict(w="dropout rate", pos="(n)", vi="tỉ lệ bỏ học giữa chừng",
            col=["a high dropout rate"],
            ex="Free online courses often have **a high dropout rate**."),
       dict(w="face-to-face interaction", pos="(n)", vi="sự tương tác trực tiếp",
            col=["a lack of face-to-face interaction"],
            ex="**A lack of face-to-face interaction** can leave online learners feeling isolated."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="accessible to • a wealth of • self-discipline • dropout rate",
       qs=["Nobody checks your homework online, so you need strong ______.",
           "The library website offers ______ e-books and journals.",
           "Free video lessons make good teaching ______ anyone with a phone.",
           "Only 15% of learners finished the course – the ______ was very high."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎓 CHỦ ĐỀ ONLINE LEARNING: 6 CỤM TỪ BAND 7

Học online là chủ đề rất “thời sự” của Writing Task 2 và Speaking Part 3. Nếu chỉ có “convenient” và “cheap”, bài của bạn khó vượt band 6.

Lợi ích:
• make education accessible to … – giúp … dễ tiếp cận giáo dục
• interactive exercises / quizzes – bài tập có tính tương tác
• a wealth of resources – nguồn tài liệu dồi dào

Thách thức:
• require a great deal of self-discipline – đòi hỏi rất nhiều tự giác
• a high dropout rate – tỉ lệ bỏ học cao
• a lack of face-to-face interaction – thiếu tương tác trực tiếp

⚠️ Lỗi hay gặp: “a wealth of” đi với danh từ số nhiều hoặc không đếm được: a wealth of resources / information – không nói “a wealth of book”.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. self-discipline
2. a wealth of
3. accessible to
4. dropout rate""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 06/10 – Nâng band câu: Work-life balance ----------------
post("2027-10-06", "nang-band-cau-work-life-balance", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề Work-life balance",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🧘",
       title="Cùng một ý\nBand 5 → Band 7\nchủ đề **Work-life**",
       sub="Work-life balance – Writing Task 2. Xem từng bậc để biết câu của bạn đang ở đâu.",
       tags=["Writing Task 2", "Work-life balance"]),
  dict(type="ladder", heading="Ý 1: Làm quá giờ **hại sức khoẻ**",
       steps=[
        dict(band="5.0", text="Working too much is not good for health and people feel tired.", why="từ chung chung: too much, not good"),
        dict(band="6.0", text="Working long hours can damage people's health and cause stress.", why="đúng collocation, nhưng chưa nói vì sao"),
        dict(band="7.0", text="**Routinely working long hours** leaves little time for rest or exercise, **gradually undermining** both physical and mental well-being.", why="cụ thể (routinely, rest or exercise) + hệ quả V-ing"),
       ]),
  dict(type="ladder", heading="Ý 2: Công ty nên cho **giờ làm linh hoạt**",
       steps=[
        dict(band="5.0", text="Companies should let workers choose their time to work.", why="“choose their time to work” – diễn đạt vụng"),
        dict(band="6.0", text="Companies should offer flexible working hours to their employees.", why="đúng, rõ, nhưng còn đơn giản"),
        dict(band="7.0", text="**Employers would benefit from offering** flexible hours, as staff who can **juggle work and family commitments** more easily tend to be more loyal.", why="chỉ ra lợi ích cho chính công ty → thuyết phục hơn"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước tự nâng band một câu",
       items=[
        dict(t="Thay từ chung chung bằng collocation", d="not good for health → undermine well-being"),
        dict(t="Thêm chi tiết cụ thể", d="working too much → routinely working long hours"),
        dict(t="Nêu lý do / hệ quả cho người được thuyết phục", d="…, as staff who … tend to be more loyal"),
        dict(t="Thử: nâng câu “Many people have no time for their family.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🧘 CÙNG MỘT Ý VỀ WORK-LIFE BALANCE: VÌ SAO NGƯỜI NÀY 5.0, NGƯỜI KIA 7.0?

Work-life balance là chủ đề Task 2 rất quen thuộc. Khác biệt giữa câu band 5 và band 7 không nằm ở “từ khó”, mà ở 3 điểm:

1️⃣ Collocation chính xác thay cho từ chung chung
“not good for health” → “damage people's health” → “undermine physical and mental well-being”

2️⃣ Chi tiết cụ thể
“working too much” → “routinely working long hours”

3️⃣ Lý do thuyết phục đúng đối tượng
Muốn thuyết phục công ty, hãy nêu lợi ích cho chính công ty: nhân viên gắn bó hơn (more loyal).

⚠️ Lỗi hay gặp: “let workers choose their time to work” – diễn đạt kiểu dịch từng chữ. Hãy dùng cụm có sẵn: flexible working hours.

✍️ Thử thách: nâng câu “Many people have no time for their family.” lên Band 7 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý một câu Band 7+:
“Long working hours and lengthy commutes leave many parents with little quality time to spend with their children.”
→ Cụ thể (long working hours, lengthy commutes) + collocation (quality time).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 07/10 – Bài mẫu Speaking Part 2: thời tiết xấu ----------------
post("2027-10-07", "speaking-part2-thoi-tiet-xau", "speaking", "grape",
 "Bài mẫu Speaking Part 2: Describe a time when bad weather changed your plans",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🌧️",
       title="Part 2:\nWhen **bad weather**\nchanged your plans",
       sub="Bài mẫu Band 7.5 tự nhiên + 5 cụm từ kể chuyện thời tiết, bão lũ.",
       tags=["Speaking Part 2", "Natural disasters"]),
  dict(type="cue", heading="Đề bài & cách triển khai",
       topic="Describe a time when bad weather changed your plans.",
       bullets=["when it happened", "what you had planned to do", "what the weather was like",
                "and explain how you felt about it."],
       tip="Ý 4 (cảm xúc) nên có “twist”: lúc đầu thất vọng, sau lại thấy hoá hay."),
  dict(type="text", heading="Bài mẫu (rút gọn)", fs=26, label="🎙️ SAMPLE ANSWER",
       paras=["I'd like to talk about a trip to Ha Long Bay that my classmates and I had planned to celebrate the end of our exams.",
              "Two days before we left, a typhoon **was forecast to make landfall** nearby, and all boats were ordered to stay in port. It **poured with rain** for three days, and our trip **was called off**.",
              "I was **gutted** at first, but we ended up having a sleepover at a friend's place, playing board games while the wind howled outside. Looking back, it was **a blessing in disguise** – we were safe, and it's one of my favourite memories."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho đề thời tiết, sự kiện",
       items=[
        dict(t="make landfall", d="(bão) đổ bộ vào đất liền"),
        dict(t="pour with rain", d="mưa như trút nước"),
        dict(t="be called off", d="bị huỷ (chuyến đi, sự kiện)"),
        dict(t="gutted", d="cực kỳ thất vọng (khẩu ngữ, Anh – Anh)"),
        dict(t="a blessing in disguise", d="trong cái rủi có cái may"),
       ]),
 ],
 caption="""🌧️ BÀI MẪU SPEAKING PART 2: DESCRIBE A TIME WHEN BAD WEATHER CHANGED YOUR PLANS

Mùa mưa bão miền Trung – và đề Part 2 về thời tiết, sự kiện bất ngờ cũng rất hay gặp.

Cách triển khai 4 ý:
• Khi nào → gắn với một dịp cụ thể (đi chơi sau kỳ thi)
• Định làm gì → nói ngắn gọn, có chi tiết (cruise, Ha Long Bay)
• Thời tiết thế nào → dùng cụm “đắt”: make landfall, pour with rain
• Cảm thấy thế nào → tạo “twist”: thất vọng → hoá ra lại hay (a blessing in disguise)

5 cụm từ có thể “mượn” cho nhiều đề khác (sự kiện bị huỷ, chuyến đi, kỷ niệm):
make landfall • pour with rain • be called off • gutted • a blessing in disguise

💡 Để ý: “had planned” – khi kể chuyện, việc xảy ra TRƯỚC một mốc quá khứ khác dùng quá khứ hoàn thành.

👉 Bạn đã bao giờ bị “lỡ kèo” vì thời tiết chưa? Kể 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng ít nhất 2 cụm trong bài để trả lời đề “Describe an event that was cancelled” (gợi ý: be called off, gutted, a blessing in disguise).""",
 tags="#IELTSSpeaking #SpeakingPart2"),

# ---------------- T6 08/10 – Cách làm Reading Yes / No / Not Given ----------------
post("2027-10-08", "reading-yes-no-not-given-canh-bao-thien-tai", "skill", "sky",
 "Reading Yes / No / Not Given: 4 bước + bẫy “No hay Not Given” (bài luyện về cảnh báo thiên tai)",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🔎",
       title="Reading:\n**Yes / No / Not Given**\nđọc đúng ý tác giả",
       sub="Đoạn văn về cảnh báo thiên tai – 4 bước + bẫy “No hay Not Given” của band 7+.",
       tags=["Reading", "Natural disasters"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="YNNG hỏi về QUAN ĐIỂM của tác giả", d="khác True/False/Not Given (hỏi thông tin thực tế)"),
        dict(t="Gạch từ thể hiện thái độ trong câu hỏi", d="should, more useful than, only, the main reason…"),
        dict(t="NO = tác giả nói NGƯỢC lại", d="phải tìm được câu thể hiện quan điểm trái chiều"),
        dict(t="NOT GIVEN = tác giả không bày tỏ ý kiến", d="đừng suy luận bằng kiến thức của mình"),
       ]),
  dict(type="text", heading="Luyện thử: **đoạn văn ngắn**", fs=26, label="📖 READING (tự viết)",
       paras=["Early warning systems are widely credited with saving lives, yet in my view sensors and sirens are only part of the story. In several recent floods, alerts reached residents in time, but many did not know where to go.",
              "Far more valuable, I would argue, are regular evacuation drills in schools and villages. Such drills are cheap to organise, and when a real alert sounds, residents' response becomes almost automatic."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Do the statements agree with the writer's views?",
       instr="Ghi YES, NO hoặc NOT GIVEN.",
       qs=["Warning technology on its own cannot keep people safe.",
           "Evacuation drills are less useful than warning systems.",
           "Evacuation drills do not cost much to run.",
           "Governments should install new sirens in every village."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔎 READING YES / NO / NOT GIVEN: ĐỌC ĐÚNG Ý TÁC GIẢ

Yes / No / Not Given khác True / False / Not Given ở một điểm quan trọng: câu hỏi hỏi về QUAN ĐIỂM của tác giả, không phải thông tin thực tế. Đây là dạng mà cả bạn band 6.5–7 vẫn hay nhầm giữa NO và NOT GIVEN.

4 bước làm bài:
1️⃣ Xác định: câu hỏi đang hỏi tác giả NGHĨ gì
2️⃣ Gạch từ thể hiện thái độ: should, more useful than, only…
3️⃣ NO = tác giả nói NGƯỢC lại
4️⃣ NOT GIVEN = tác giả không bày tỏ ý kiến về điều đó

⚠️ Bẫy lớn nhất: câu 4 nghe rất “hợp lý” và có từ “sirens” giống bài – nhưng tác giả KHÔNG hề nói chính phủ nên lắp thêm còi → NOT GIVEN.

💡 Paraphrase cần để ý: “only part of the story” = “on its own cannot…”; “far more valuable” ngược với “less useful”; “cheap to organise” = “do not cost much”.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. YES (sensors and sirens are only part of the story)
2. NO (tác giả nói drills “far more valuable” – ngược lại)
3. YES (cheap to organise = do not cost much)
4. NOT GIVEN (tác giả không nói gì về việc lắp còi mới)""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T7 09/10 – Bài mẫu Writing Task 1 Process: ủ rác thành phân ----------------
post("2027-10-09", "task1-process-u-rac-thanh-phan", "task1", "sky",
 "Bài mẫu Writing Task 1 Process: ủ rác thực phẩm thành phân compost",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🍂",
       title="Process:\n**Ủ rác thành phân**\nviết thế nào?",
       sub="Quy trình minh hoạ 5 bước + bài mẫu dễ hiểu + từ nối trình tự cơ bản.",
       tags=["Writing Task 1", "Process"]),
  dict(type="list", pill="ĐỀ BÀI – PROCESS (minh hoạ tự tạo)", heading="How food waste is turned into compost",
       items=[
        dict(t="Food scraps are collected in a kitchen bin", d="vỏ rau củ, bã cà phê, vỏ trứng"),
        dict(t="They are put into a compost bin with dry leaves"),
        dict(t="The mixture is turned once a week", d="để không khí lọt vào"),
        dict(t="After 2–3 months, it breaks down into compost"),
        dict(t="The compost is used to grow vegetables"),
       ]),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, there are **five main stages** in the process, **beginning with** the collection of food scraps and **ending with** the use of compost to grow vegetables.",
              "**First**, food scraps such as vegetable peelings **are collected** in a kitchen bin. **Next**, they **are put** into a larger compost bin together with dry leaves. **After that**, the mixture **is turned** once a week **so that** air can reach it."]),
  dict(type="list", pill="📌 CỤM TỪ CƠ BẢN", heading="Dùng lại cho mọi process",
       items=[
        dict(t="There are five main stages in the process", d="câu overview: đếm số bước"),
        dict(t="beginning with … and ending with …", d="nêu bước đầu và bước cuối"),
        dict(t="First, … Next, … After that, … Finally, …", d="từ nối trình tự – đừng dùng mãi “then”"),
        dict(t="is / are + V3", d="bị động: are collected, is turned"),
        dict(t="so that + S + can …", d="nêu mục đích của một bước"),
       ]),
 ],
 caption="""🍂 BÀI MẪU WRITING TASK 1 – PROCESS: Ủ RÁC THỰC PHẨM THÀNH PHÂN COMPOST

Đề: Sơ đồ thể hiện quy trình biến rác thực phẩm thành phân compost để trồng rau. (Quy trình minh hoạ)

Cách viết overview cho process: nêu SỐ BƯỚC + bước đầu và bước cuối.
→ There are five main stages, beginning with … and ending with …

Body: mô tả lần lượt từng bước, dùng bị động (is / are + V3) và từ nối trình tự.

⚠️ Lỗi hay gặp: quên “is / are” → “Food scraps collected in a kitchen bin.” Câu thiếu động từ chính → mất điểm ngữ pháp.

Cụm từ dùng lại được:
• There are five main stages in the process
• beginning with … and ending with …
• First, … Next, … After that, … Finally, …
• so that + S + can …

👉 Thử viết Body 2 (bước 4 và 5) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“After two to three months, the mixture breaks down into compost. Finally, the compost is used to grow vegetables, and the leftover vegetable scraps can be collected again to start a new cycle.”
→ Để ý: “breaks down” là nội động từ → dùng chủ động, không viết “is broken down into”.""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 10/10 – Thử thách chính tả ----------------
post("2027-10-10", "thu-thach-chinh-ta-tu-hay-viet-sai", "quiz", "ink",
 "Thử thách 8 câu: chọn cách viết đúng chính tả của 8 từ hay viết sai",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 từ hay viết sai\n**chính tả**\nbạn đúng mấy từ?",
       sub="Sai chính tả ở Listening là mất điểm câu đó – ở Writing là kéo điểm từ vựng.",
       tags=["Listening", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn cách viết **đúng**",
       qs=[dict(q="Plastic waste harms the ______.", opts=["enviroment", "environment", "enviornment"]),
           dict(q="The ______ should invest in flood defences.", opts=["government", "goverment", "govermant"]),
           dict(q="Is ______ included in the course fee?", opts=["accomodation", "acommodation", "accommodation"]),
           dict(q="Is it ______ to bring a laptop to class?", opts=["necessary", "neccessary", "necesary"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="I'd ______ this online course to beginners.", opts=["reccomend", "recommend", "recomend"]),
           dict(q="The first lesson is on ______.", opts=["Wenesday", "Wendesday", "Wednesday"]),
           dict(q="Online learning is ______ here to stay.", opts=["definitely", "definately", "defenitely"]),
           dict(q="Please arrive at the ______ of the lesson.", opts=["begining", "beginning", "beggining"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 MẸO NHỚ", heading="Nhớ mặt chữ bằng “mẹo”",
       cols=["Từ", "Mẹo"],
       rows=[["environment", "có chữ N ẩn: enviroN-ment"],
             ["government", "govern + ment"],
             ["accommodation", "2 chữ c, 2 chữ m"],
             ["necessary", "1 chữ c, 2 chữ s"],
             ["recommend", "1 chữ c, 2 chữ m"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 TỪ HAY VIẾT SAI CHÍNH TẢ

Nghe đúng mà vẫn mất điểm? Trong Listening, đáp án viết sai chính tả sẽ không được tính điểm. Trong Writing, lỗi chính tả lặp lại cũng ảnh hưởng đến tiêu chí Lexical Resource.

Luật chơi: mỗi câu chọn 1 cách viết đúng A / B / C. Comment số câu bạn đúng nhé!

Mẹo nhớ mặt chữ:
• environment – có chữ N ẩn: enviroN-ment
• government – govern + ment
• accommodation – 2 chữ c, 2 chữ m
• necessary – 1 chữ c, 2 chữ s
• recommend – 1 chữ c, 2 chữ m

⚠️ Lỗi hay gặp trong Listening: Wednesday, February – đọc lên không có âm “d” hay “r” rõ ràng nên rất dễ viết thiếu chữ.

💡 Mẹo luyện: mỗi tuần chép tay 10 từ hay sai, đọc to từng chữ cái (spell out) – vừa nhớ mặt chữ, vừa luyện nghe đánh vần.

👉 Lưu bài lại để ôn nhé!""",
 comment="""✅ ĐÁP ÁN
1. B – environment
2. A – government
3. C – accommodation
4. A – necessary
5. B – recommend
6. C – Wednesday
7. A – definitely
8. B – beginning""",
 tags="#IELTSListening #IELTSWriting"),

# ---------------- T2 11/10 – Ngữ pháp: câu hỏi đuôi & câu hỏi gián tiếp ----------------
post("2027-10-11", "cau-hoi-duoi-cau-hoi-gian-tiep", "grammar", "navy",
 "Câu hỏi đuôi & câu hỏi gián tiếp: 4 quy tắc cho Speaking",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="💬",
       title="isn't it? và\n**I wonder why…**\nnói sao cho đúng?",
       sub="Câu hỏi đuôi & câu hỏi gián tiếp – 4 quy tắc giúp Speaking tự nhiên, đúng ngữ pháp.",
       tags=["Speaking Part 1 & 3", "Ví dụ ❌ → ✅"]),
  dict(type="compare", pill="① ĐUÔI CƠ BẢN  •  ② TRƯỜNG HỢP ĐẶC BIỆT",
       heading="Câu hỏi đuôi: **mượn đúng trợ động từ**",
       rows=[
        dict(label="① Khẳng định → đuôi phủ định, dùng trợ động từ của vế trước",
             bad="Traffic jams are getting worse, don't they?",
             good="Traffic jams are getting worse, **aren't they**?",
             note="Vế trước có “are” → đuôi “aren't”; động từ thường → don't / doesn't / didn't."),
        dict(label="② Chủ ngữ this / that → đuôi dùng “it”",
             bad="That's a tricky question, isn't that?",
             good="That's a tricky question, **isn't it**?",
             note="Cũng cần nhớ: I am … → aren't I? – Let's … → shall we?"),
       ]),
  dict(type="compare", pill="③ TRẬT TỰ TỪ  •  ④ IF / WHETHER",
       heading="Câu hỏi gián tiếp: **không đảo ngữ**",
       rows=[
        dict(label="③ I'm not sure / I wonder + từ để hỏi + S + V",
             bad="I'm not sure why do young people leave their villages.",
             good="I'm not sure **why young people leave** their villages.",
             note="Giữ trật tự câu khẳng định, bỏ do / does / did."),
        dict(label="④ Câu hỏi Yes/No → thêm if / whether",
             bad="I wonder do people in rural areas feel lonely.",
             good="I wonder **whether people in rural areas feel** lonely.",
             note="Không có từ để hỏi (what, why…) → dùng if / whether."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Hoàn thành câu",
       instr="Điền câu hỏi đuôi hoặc hoàn thành câu hỏi gián tiếp.",
       qs=["You live near the city centre, ______?",
           "There isn't much pollution in your hometown, ______?",
           "I'm not sure where ______ (the nearest hospital / be).",
           "I wonder ______ online classes will ever replace schools."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💬 “ISN'T IT?” VÀ “I WONDER WHY…”: NÓI SAO CHO ĐÚNG?

Hai cấu trúc này giúp câu nói tự nhiên hơn hẳn – nhưng cũng là chỗ rất nhiều bạn nói sai mà không biết.

Câu hỏi đuôi:
① Mượn đúng trợ động từ của vế trước: Traffic jams ARE getting worse, AREN'T they?
② Chủ ngữ this / that → đuôi dùng “it”: That's a tricky question, isn't it?
(Đặc biệt: I am … → aren't I? / Let's … → shall we?)

Câu hỏi gián tiếp:
③ Không đảo ngữ: I'm not sure why young people leave… (không phải “why do young people leave”)
④ Câu hỏi Yes/No → if / whether: I wonder whether people in rural areas feel lonely.

⚠️ Lỗi hay gặp nhất: “I don't know what is the answer.” → I don't know what the answer is.

💡 Trong Speaking Part 3, “I'm not sure whether…, but I think…” là cách mở câu rất tự nhiên khi gặp câu hỏi khó.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. don't you (live là động từ thường → don't)
2. is there (vế trước phủ định → đuôi khẳng định; there → there)
3. the nearest hospital is (không đảo ngữ)
4. whether (hoặc if) – câu hỏi Yes/No""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 12/10 – Từ vựng: Natural disasters ----------------
post("2027-10-12", "tu-vung-natural-disasters-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Natural disasters Band 7: thiệt hại và ứng phó",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🌪️",
       title="Chủ đề\n**Natural disasters**\n6 cụm từ Band 7",
       sub="Bão lũ, hạn hán: collocation + câu ví dụ Task 2 – nói được cả thiệt hại lẫn ứng phó.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="**Thiệt hại**", items=[
       dict(w="be prone to", pos="(phrase)", vi="dễ bị, thường xuyên gặp (điều xấu)",
            col=["be prone to flooding", "flood-prone areas"],
            ex="Coastal provinces **are** particularly **prone to** flooding during the rainy season."),
       dict(w="wreak havoc on", pos="(phrase)", vi="tàn phá, gây thiệt hại nặng nề cho",
            col=["wreak havoc on crops"],
            ex="The storm **wreaked havoc on** rice fields across the region."),
       dict(w="the death toll", pos="(n)", vi="số người thiệt mạng",
            col=["the death toll rose to …"],
            ex="Thanks to early warnings, **the death toll** was much lower than expected."),
  ]),
  dict(type="vocab", heading="**Ứng phó** & phục hồi", items=[
       dict(w="the relief effort", pos="(n)", vi="công tác cứu trợ",
            col=["join the relief effort", "coordinate the relief effort"],
            ex="Volunteers from across the country joined **the relief effort**."),
       dict(w="flood defences", pos="(n)", vi="công trình chống lũ (đê, kè…)",
            col=["strengthen flood defences"],
            ex="The city has invested heavily in **flood defences** along the river."),
       dict(w="resilient (to)", pos="(adj)", vi="chống chịu tốt, phục hồi nhanh (trước)",
            col=["resilient communities", "resilient to storms"],
            ex="Farmers need support to build homes that are more **resilient to** storms."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="prone to • wreaked havoc on • relief effort • flood defences",
       qs=["Low-lying villages are ______ flooding every rainy season.",
           "The typhoon ______ the island's power network.",
           "Students raised money to support the ______ after the floods.",
           "Stronger ______ could protect the city from rising rivers."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🌪️ CHỦ ĐỀ NATURAL DISASTERS: 6 CỤM TỪ BAND 7

Tháng 10 là mùa mưa bão – và thiên tai cũng là chủ đề hay gặp trong Writing Task 2, Speaking Part 3. Đây là 6 cụm từ giúp bạn nói được cả thiệt hại lẫn cách ứng phó.

Thiệt hại:
• be prone to flooding – thường xuyên bị ngập lụt
• wreak havoc on … – tàn phá nặng nề …
• the death toll – số người thiệt mạng

Ứng phó & phục hồi:
• join the relief effort – tham gia công tác cứu trợ
• strengthen flood defences – gia cố công trình chống lũ
• resilient to storms – chống chịu tốt trước bão

⚠️ Lỗi hay gặp: “wreak” chia quá khứ là “wreaked” (hoặc “wrought”), không phải “wrecked” – hai từ khác nhau!

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. prone to
2. wreaked havoc on
3. relief effort
4. flood defences""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 13/10 – Lỗi sai: giọng văn (register) trong Task 2 ----------------
post("2027-10-13", "loi-giong-van-register-task-2", "mistake", "lemon",
 "4 lỗi giọng văn (register) khiến bài Task 2 band 6.5 khó lên 7",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="👔",
       title="Viết Task 2 như\n**nhắn tin**?\n4 lỗi giọng văn",
       sub="Từ ngữ quá suồng sã kéo bài band 6.5 xuống – 4 lỗi register và cách sửa.",
       tags=["Writing Task 2", "Ví dụ ❌ → ✅"]),
  dict(type="compare", heading="Lỗi 1–2: **viết tắt & từ suồng sã**",
       rows=[
        dict(label="① Không viết tắt (don't, can't, it's) trong Task 2",
             bad="Online courses can't replace teachers, and they don't suit every student.",
             good="Online courses **cannot** replace teachers, and they **do not** suit every student.",
             note="Speaking thì thoải mái; Writing Task 2 nên viết đầy đủ."),
        dict(label="② Thay từ khẩu ngữ: kids, stuff, a lot of",
             bad="Kids throw away a lot of stuff that could be recycled.",
             good="**Children** throw away **many items** that could be recycled.",
             note="kids → children; stuff → items; get rid of → dispose of."),
       ]),
  dict(type="compare", heading="Lỗi 3–4: **nói với “you”** & **câu cảm thán**",
       rows=[
        dict(label="③ Không nói chuyện trực tiếp với người đọc bằng “you”",
             bad="If you work 60 hours a week, you will have no time for your family.",
             good="**Those who work** 60 hours a week **are likely to have** little time for their families.",
             note="you → people / those who … / employees."),
        dict(label="④ Bỏ câu hỏi tu từ và dấu chấm than",
             bad="Who wants to breathe polluted air every day?!",
             good="**Few people would willingly** breathe polluted air every day.",
             note="Nêu lập luận bằng câu khẳng định, không hỏi người đọc."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Khẩu ngữ → giọng Task 2",
       cols=["Khẩu ngữ", "Task 2"],
       rows=[["don't / can't / it's", "do not / cannot / it is"],
             ["kids", "children"],
             ["stuff / things", "items, belongings, issues"],
             ["a lot of", "a large number of / a great deal of"],
             ["get rid of", "eliminate / dispose of"]],
       tip="Ở Speaking, cách nói tự nhiên như kids, a lot of vẫn hoàn toàn ổn."),
 ],
 caption="""👔 VIẾT TASK 2 NHƯ… NHẮN TIN? 4 LỖI GIỌNG VĂN BAND 6.5 VẪN MẮC

Nhiều bài Task 2 đủ ý, đúng ngữ pháp nhưng đọc lên giống tin nhắn hơn bài luận: “Kids don't care about stuff like that!” Từ vựng sai giọng văn (register) khiến bài khó vượt band 6.5.

4 lỗi cần sửa:
① Viết tắt: can't, don't, it's → cannot, do not, it is
② Từ khẩu ngữ: kids, stuff, a lot of → children, items, a large number of
③ Nói chuyện với người đọc bằng “you” → people / those who …
④ Câu hỏi tu từ, dấu chấm than → câu khẳng định: Few people would willingly…

⚠️ Đừng “sửa quá tay”: trang trọng không có nghĩa là nhồi từ thật khó. “Children throw away many items” vẫn đơn giản nhưng đúng giọng học thuật.

💡 Ngược lại, ở Speaking, nói “kids”, “a lot of”, “don't” hoàn toàn tự nhiên – đừng nói như đọc bài luận.

👉 Lưu bài lại và soát bài Task 2 gần nhất của bạn theo 4 lỗi này nhé!""",
 comment="""💡 Thử sức nhanh: viết lại câu sau theo giọng Task 2
“Lots of people think it's OK to throw stuff on the street.”
→ Gợi ý: “Many people consider it acceptable to drop litter in the street.”
(Lots of → Many; it's OK → acceptable; throw stuff → drop litter)""",
 tags="#LoiSaiIELTS #IELTSWriting"),

# ---------------- T5 14/10 – Cụm từ: than phiền về ô nhiễm quanh nhà ----------------
post("2027-10-14", "cum-tu-than-phien-o-nhiem", "phrase", "grape",
 "6 cụm từ đơn giản để than phiền về ô nhiễm, rác thải nơi mình sống",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="😷",
       title="Than phiền về\n**ô nhiễm & rác**\nnói sao cho tự nhiên?",
       sub="6 cụm từ đơn giản, đúng – trả lời “Is there much pollution where you live?”",
       tags=["Speaking Part 1", "Pollution"]),
  dict(type="vocab", heading="Khi **than phiền**", items=[
       dict(w="put up with", pos="(phr v)", vi="chịu đựng (điều khó chịu)",
            col=["put up with the noise"],
            ex="We have to **put up with** the noise from the building site next door."),
       dict(w="be thick with", pos="(phrase)", vi="(không khí) đặc, mù mịt (khói, bụi)",
            col=["the air is thick with dust"],
            ex="In the dry season, the air near my house **is thick with** dust."),
       dict(w="drop litter", pos="(phrase)", vi="xả rác bừa bãi",
            col=["drop litter on the beach"],
            ex="Some people still **drop litter** on the beach after picnics."),
  ]),
  dict(type="vocab", heading="Khi nói về **rác** & việc mình làm", items=[
       dict(w="pile up", pos="(phr v)", vi="chất đống",
            col=["rubbish piles up"],
            ex="After Tết, rubbish **piles up** on the street corner for days."),
       dict(w="be clogged with", pos="(phrase)", vi="bị tắc nghẽn vì (rác, lá…)",
            col=["drains clogged with plastic"],
            ex="The drains **are clogged with** plastic bags, so the street floods easily."),
       dict(w="pick up rubbish", pos="(phrase)", vi="nhặt rác",
            col=["pick up rubbish along the river"],
            ex="Every Sunday, my club **picks up rubbish** along the river."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="put up with • drop litter • piling up • pick up",
       qs=["Please don't ______ – there's a bin over there.",
           "I can't ______ the smell from the rubbish dump any longer.",
           "Nobody has collected the bags, so the rubbish keeps ______.",
           "Our class volunteered to ______ plastic bottles on the beach."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""😷 THAN PHIỀN VỀ Ô NHIỄM & RÁC – NÓI SAO CHO TỰ NHIÊN?

“Is there much pollution where you live?” là câu hỏi Part 1 rất quen. Nhiều bạn chỉ trả lời “Yes, it's very polluted” rồi… hết ý. Đây là 6 cụm từ đơn giản giúp bạn nói cụ thể hơn.

Khi than phiền:
• put up with the noise – chịu đựng tiếng ồn
• the air is thick with dust – không khí mù mịt bụi
• drop litter – xả rác bừa bãi

Khi nói về rác & việc mình làm:
• rubbish piles up – rác chất đống
• drains clogged with plastic – cống tắc vì rác nhựa
• pick up rubbish – nhặt rác

⚠️ Lỗi hay gặp: “throw rubbish everywhere” không sai nhưng rất “dịch từng chữ”. “Drop litter” là cách nói tự nhiên hơn.

💡 Công thức trả lời Part 1: Yes/No → 1 ví dụ cụ thể (cụm từ trong bài) → 1 cảm xúc hoặc việc bạn làm.

👉 Nơi bạn sống có bị ô nhiễm không? Trả lời 2–3 câu bằng tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. drop litter
2. put up with
3. piling up (keep + V-ing)
4. pick up""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 15/10 – Bài mẫu Writing Task 2: ô nhiễm tiếng ồn ----------------
post("2027-10-15", "bai-mau-task2-o-nhiem-tieng-on", "writing", "cream",
 "Bài mẫu Writing Task 2 Problems & Solutions: ô nhiễm tiếng ồn ở thành phố",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🔊",
       title="Ô nhiễm tiếng ồn\n**Problems & Solutions**\nviết thế nào?",
       sub="Đề tự soạn + dàn ý + đoạn thân bài mẫu, tô sẵn cụm từ dùng lại được.",
       tags=["Writing Task 2", "Pollution"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Noise pollution has become a serious problem in many cities. What problems does it cause, and what can be done to reduce it?__",
              "**Body 1 – Vấn đề:** mất ngủ kéo dài → mệt mỏi, khó tập trung; trẻ em bị ảnh hưởng việc học.",
              "**Body 2 – Giải pháp:** giới hạn giờ thi công, phạt xe độ ống xả, trồng cây và làm tường chắn âm."]),
  dict(type="text", heading="Thân bài 1 – **Vấn đề**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**The most obvious consequence of** constant noise is its impact on sleep. Residents living near busy roads or building sites are often woken up at night, and over time, **chronic sleep deprivation** can leave them **irritable** and less able to concentrate.",
              "**Children are particularly vulnerable.** Pupils whose classrooms face a busy road may struggle to hear their teachers, which can **hold back their learning**."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Problems & Solutions",
       items=[
        dict(t="The most obvious consequence of … is …", d="mở đoạn vấn đề – thay cho “Firstly, …”"),
        dict(t="chronic sleep deprivation", d="tình trạng thiếu ngủ kéo dài"),
        dict(t="irritable", d="dễ cáu gắt"),
        dict(t="… are particularly vulnerable", d="… đặc biệt dễ bị ảnh hưởng"),
        dict(t="hold back sb's learning", d="kìm hãm việc học của ai"),
       ]),
 ],
 caption="""🔊 BÀI MẪU WRITING TASK 2: Ô NHIỄM TIẾNG ỒN – PROBLEMS & SOLUTIONS

Đề (tự soạn): Noise pollution has become a serious problem in many cities. What problems does it cause, and what can be done to reduce it?

Dàn ý gọn:
• Body 1 – Vấn đề: mất ngủ kéo dài → mệt mỏi, khó tập trung; trẻ em bị ảnh hưởng việc học
• Body 2 – Giải pháp: giới hạn giờ thi công, phạt xe độ ống xả, trồng cây và làm tường chắn âm

Điểm hay của đoạn thân bài mẫu:
• Câu mở đoạn rõ: The most obvious consequence of … is …
• Chuỗi hệ quả: tiếng ồn → mất ngủ → cáu gắt, khó tập trung
• Nêu một nhóm bị ảnh hưởng nặng nhất: Children are particularly vulnerable.

⚠️ Lỗi hay gặp: viết “noise pollution makes people unhealthy” rồi dừng. Hãy chỉ ra CƠ CHẾ: ồn → mất ngủ → hệ quả cụ thể.

👉 Thử viết 1 câu giải pháp cho Body 2 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 2:
“To tackle this issue, local authorities could restrict construction work to daytime hours and impose heavy fines on vehicles with illegally modified exhausts. In the long term, planting trees and building noise barriers along major roads would also help to absorb traffic noise.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 16/10 – Bài mẫu Writing Task 2: phòng chống thiên tai ----------------
post("2027-10-16", "bai-mau-task2-phong-chong-thien-tai", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree/Disagree: chi cho phòng chống thiên tai hay khắc phục hậu quả?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🌊",
       title="Thiên tai:\n**phòng hay chữa?**\nAgree or disagree",
       sub="Đề tự soạn + Mở bài + đoạn thân bài mẫu, tô sẵn cụm từ dùng lại được.",
       tags=["Writing Task 2", "Natural disasters"]),
  dict(type="text", heading="Đề bài & **Mở bài**", fs=26, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people think governments should spend more money on preventing natural disasters than on helping communities recover after them. To what extent do you agree or disagree?__",
              "**Mở bài:** It is often said that **prevention is better than cure**, and this is particularly true of natural disasters. **While** recovery funding will always be needed, **I largely agree that** investing in prevention **offers far greater long-term benefits**."]),
  dict(type="text", heading="Thân bài 1 – **Vì sao đồng ý**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**First and foremost**, prevention saves lives in a way that recovery cannot. Well-built dykes, evacuation plans and storm-proof schools protect people **before disaster strikes**, whereas aid arrives only after the damage has been done.",
              "Prevention is also **more economical in the long run**. Every typhoon that destroys roads and bridges forces the state to **rebuild them from scratch**, while stronger infrastructure can **withstand** repeated storms."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Agree / Disagree",
       items=[
        dict(t="Prevention is better than cure.", d="phòng bệnh hơn chữa bệnh – mở bài tự nhiên"),
        dict(t="I largely agree that …", d="đồng ý phần lớn – thể hiện quan điểm rõ ràng"),
        dict(t="before disaster strikes", d="trước khi thảm hoạ ập đến"),
        dict(t="rebuild sth from scratch", d="xây lại từ đầu"),
        dict(t="withstand repeated storms", d="chịu được nhiều trận bão liên tiếp"),
       ]),
 ],
 caption="""🌊 BÀI MẪU WRITING TASK 2: THIÊN TAI – PHÒNG HAY CHỮA?

Đề (tự soạn): Some people think governments should spend more money on preventing natural disasters than on helping communities recover after them. To what extent do you agree or disagree?

Dàn ý gọn (đồng ý phần lớn):
• Body 1: phòng chống cứu được người + tiết kiệm hơn về lâu dài
• Body 2: vẫn cần quỹ khắc phục vì không thể ngăn mọi thảm hoạ

Điểm hay của bài mẫu:
• Mở bài dùng câu thành ngữ quen thuộc “prevention is better than cure” rồi nêu quan điểm rõ ràng
• Mỗi lý do có ví dụ cụ thể: dykes, evacuation plans, storm-proof schools
• So sánh hai phía bằng whereas / while

⚠️ Lỗi hay gặp: “disaster” dùng như danh từ đếm được – “a disaster”, “natural disasters”. Riêng cụm cố định “before disaster strikes” không cần mạo từ.

👉 Thử viết câu chủ đề cho Body 2 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 2:
“Nevertheless, no amount of preparation can prevent every disaster, so governments must still set aside sufficient funds to help affected communities rebuild their lives.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 17/10 – Thử thách ôn tập ngữ pháp nửa đầu tháng 10 ----------------
post("2027-10-17", "thu-thach-on-ngu-phap-thang-10", "quiz", "ink",
 "Thử thách 8 câu: ôn 3 điểm ngữ pháp đầu tháng 10 (as … as, -ed/-ing, câu hỏi đuôi & gián tiếp)",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="Ôn ngữ pháp\n**3 tuần qua**\nbạn nhớ bao nhiêu?",
       sub="as … as, tính từ -ed / -ing, câu hỏi đuôi & câu hỏi gián tiếp – 8 câu chọn nhanh.",
       tags=["Speaking", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="as … as & **-ed / -ing**",
       qs=[dict(q="My hometown is not as crowded ______ Hanoi.", opts=["than", "as", "like"]),
           dict(q="Rents here are ______ those in the suburbs.", opts=["twice as high as", "two times higher as", "twice higher as"]),
           dict(q="I found the documentary about the flood really ______.", opts=["moved", "moving", "move"]),
           dict(q="Students get ______ when the Wi-Fi keeps dropping.", opts=["frustrating", "frustrated", "frustration"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Câu hỏi đuôi & **gián tiếp** 🔥",
       qs=[dict(q="You've studied online before, ______?", opts=["haven't you", "didn't you", "don't you"]),
           dict(q="Nobody likes noisy neighbours, ______?", opts=["don't they", "do they", "does he"]),
           dict(q="I'm not sure ______.", opts=["when does the course start", "when starts the course", "when the course starts"]),
           dict(q="I wonder ______ the flood defences will be strong enough.", opts=["if", "what", "that"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 TÓM TẮT", heading="3 điểm ngữ pháp vừa học",
       cols=["Điểm", "Nhớ nhanh"],
       rows=[["as … as / twice as … as", "mở bằng “as” thì đóng bằng “as”"],
             ["-ed / -ing", "-ed: người cảm thấy; -ing: sự việc gây ra"],
             ["Câu hỏi đuôi", "mượn trợ động từ, đổi khẳng định ↔ phủ định"],
             ["Câu hỏi gián tiếp", "không đảo ngữ; câu Yes/No → if / whether"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: ÔN 3 ĐIỂM NGỮ PHÁP ĐẦU THÁNG 10

Ba tuần qua chúng ta đã học: so sánh as … as, tính từ -ed / -ing và câu hỏi đuôi – câu hỏi gián tiếp. Học xong mà không ôn thì rất nhanh quên – làm thử 8 câu này để kiểm tra nhé!

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Comment số câu bạn đúng nhé!

Nhớ nhanh:
• as … as: mở bằng “as” thì đóng bằng “as” – twice as high as
• -ed: người cảm thấy (frustrated); -ing: sự việc gây ra cảm xúc (moving)
• Câu hỏi đuôi: mượn đúng trợ động từ – You've studied…, haven't you?
• Câu hỏi gián tiếp: không đảo ngữ – I'm not sure when the course starts.

⚠️ Bẫy hay gặp: “Nobody” mang nghĩa phủ định → câu hỏi đuôi ở dạng khẳng định và dùng “they”: Nobody likes…, do they?

👉 Sai câu nào, xem lại bài ngữ pháp tương ứng trên page và lưu bài này để ôn nhé!""",
 comment="""✅ ĐÁP ÁN
1. B – not as crowded as
2. A – twice as high as
3. B – moving (bộ phim gây xúc động)
4. B – frustrated (học sinh cảm thấy bực bội)
5. A – haven't you (vế trước dùng “have”)
6. B – do they (nobody → đuôi khẳng định, chủ ngữ “they”)
7. C – when the course starts (không đảo ngữ)
8. A – if (câu hỏi Yes/No → if / whether)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T2 18/10 – Ngữ pháp: cụm danh từ dài ----------------
post("2027-10-18", "cum-danh-tu-dai-writing", "grammar", "navy",
 "Cụm danh từ dài (noun phrases) trong Writing: 4 cách nén ý như Band 8",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🧱",
       title="Viết câu “đặc”\nbằng **cụm danh từ**\nkiểu Band 8",
       sub="Noun phrases: 4 cách nén ý cho Writing Task 1 & 2 – và lỗi “chồng danh từ” cần tránh.",
       tags=["Writing Task 1 & 2", "Ví dụ ❌ → ✅"]),
  dict(type="compare", pill="① DANH TỪ BỔ NGHĨA  •  ② TÍNH TỪ + DANH TỪ",
       heading="Nén ý **trước** danh từ chính",
       rows=[
        dict(label="① Danh từ / số đếm đứng trước → luôn số ít",
             bad="The government launched a five-years plan to prevent floods.",
             good="The government launched **a five-year flood prevention plan**.",
             note="five-year (không có -s), flood prevention: danh từ làm tính từ."),
        dict(label="② Tính từ + danh từ thay cả mệnh đề",
             bad="Problems that are related to the environment hit people who live in cities hardest.",
             good="**Environmental problems** hit **urban residents** hardest.",
             note="Câu ngắn hơn một nửa mà ý không đổi."),
       ]),
  dict(type="compare", pill="③ DỒN Ý RA SAU  •  ④ ĐỪNG CHỒNG DANH TỪ",
       heading="Nén ý **sau** danh từ chính",
       rows=[
        dict(label="③ the + adj + N + in / of … → một chủ ngữ “đặc”",
             bad="Plastic waste increases quickly in coastal towns, and this worries scientists.",
             good="**The rapid increase in plastic waste in coastal towns** worries scientists.",
             note="Giới từ đúng: an increase IN, the impact OF A ON B."),
        dict(label="④ Không xếp quá 3 danh từ liền nhau",
             bad="The city centre car parking fee increase policy was unpopular.",
             good="**The policy of raising parking fees in the city centre** was unpopular.",
             note="Chồng danh từ → khó đọc; tách bằng of / in / for."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chọn cụm danh từ **đúng nhất**",
       qs=[dict(q="The government approved a ______ plan.", opts=["ten-years", "ten-year", "ten years"]),
           dict(q="There has been a sharp rise ______ the number of urban residents.", opts=["in", "of", "for"]),
           dict(q="______ is a growing concern.", opts=["The noise impact children", "Noise's impact of children", "The impact of noise on children"]),
           dict(q="Cách viết nào rõ ràng nhất?", opts=["The town flood budget cut plan", "The plan to cut the town's flood budget", "The town's plan flood budget cut"])],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧱 VIẾT CÂU “ĐẶC” NHƯ BAND 8 BẰNG CỤM DANH TỪ

Văn học thuật tiếng Anh “nén” rất nhiều thông tin vào cụm danh từ, thay vì nối nhiều mệnh đề ngắn bằng and, which, that. Dùng tốt cụm danh từ giúp câu gọn và chặt hơn – đúng chất Writing band cao.

4 quy tắc cần nhớ:
① Danh từ / số đếm đứng trước làm tính từ → số ít: a five-year flood prevention plan
② Tính từ + danh từ thay cả mệnh đề: people who live in cities → urban residents
③ Dồn ý ra sau bằng giới từ: the rapid increase in plastic waste in coastal towns
④ KHÔNG chồng quá 3 danh từ liền nhau – tách bằng of / in / for

⚠️ Lỗi hay gặp: “a five-years plan”, “a ten-years-old boy” → a five-year plan, a ten-year-old boy.

💡 Đừng lạm dụng: mỗi đoạn chỉ cần 1–2 cụm danh từ “đặc”, xen với câu ngắn cho dễ đọc.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. B – ten-year (danh từ làm tính từ → số ít, có gạch nối)
2. A – a rise in
3. C – the impact of A on B
4. B – tách bằng “to” và sở hữu cách, không chồng danh từ""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 19/10 – Từ vựng: Pollution & waste ----------------
post("2027-10-19", "tu-vung-pollution-waste-co-ban", "vocab", "mint",
 "6 từ vựng cơ bản chủ đề Pollution & waste dùng đúng collocation",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🏭",
       title="Chủ đề **Pollution**\n6 từ cơ bản\ndùng cho đúng",
       sub="Từ quen nhưng hay dùng sai cụm – có collocation và câu ví dụ đơn giản.",
       tags=["Writing Task 2", "Speaking Part 1 & 3"]),
  dict(type="vocab", heading="Nói về **ô nhiễm**", items=[
       dict(w="exhaust fumes", pos="(n)", vi="khói xe, khí thải từ ống xả",
            col=["breathe in exhaust fumes"],
            ex="Street vendors **breathe in exhaust fumes** all day long."),
       dict(w="harmful (to)", pos="(adj)", vi="có hại (cho)",
            col=["harmful to health", "harmful chemicals"],
            ex="Burning rubbish releases **harmful chemicals** into the air."),
       dict(w="pollute", pos="(v)", vi="làm ô nhiễm",
            col=["pollute rivers", "pollute the air"],
            ex="Factories that **pollute rivers** should be closed down."),
  ]),
  dict(type="vocab", heading="Nói về **rác thải** & giải pháp", items=[
       dict(w="dispose of", pos="(phr v)", vi="xử lý, vứt bỏ (đúng cách)",
            col=["dispose of waste properly"],
            ex="Many households do not know how to **dispose of** old batteries safely."),
       dict(w="environmentally friendly", pos="(adj)", vi="thân thiện với môi trường",
            col=["environmentally friendly products"],
            ex="Paper straws are a more **environmentally friendly** choice than plastic ones."),
       dict(w="be fined (for)", pos="(phrase)", vi="bị phạt tiền (vì)",
            col=["be fined for littering"],
            ex="People who dump rubbish in rivers should **be fined**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="exhaust fumes • harmful • disposed of • fined",
       qs=["Smoke from burning rice straw is ______ to people's lungs.",
           "Walking along busy roads means breathing in ______ all day.",
           "Old phones should be ______ properly, not thrown in the bin.",
           "In some countries, you can be ______ for dropping litter."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏭 CHỦ ĐỀ POLLUTION: 6 TỪ CƠ BẢN – DÙNG CHO ĐÚNG

Ai cũng biết “pollution”, nhưng không phải ai cũng dùng đúng cụm. Với band 5–6, dùng CHÍNH XÁC từ cơ bản quan trọng hơn cố nhồi từ khó.

Nói về ô nhiễm:
• breathe in exhaust fumes – hít phải khói xe
• harmful to health / harmful chemicals – có hại cho sức khoẻ / hoá chất độc hại
• pollute rivers / the air – làm ô nhiễm sông / không khí

Nói về rác thải & giải pháp:
• dispose of waste properly – xử lý rác đúng cách
• environmentally friendly products – sản phẩm thân thiện với môi trường
• be fined for littering – bị phạt vì xả rác

⚠️ Lỗi hay gặp: “dispose waste” (thiếu “of”) và “harmful for health” → dispose OF waste, harmful TO health.

💡 Nhớ phân biệt: pollute (động từ) – pollution (danh từ) – polluted (tính từ): a polluted river.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. harmful (harmful to)
2. exhaust fumes
3. disposed of (bị động: should be disposed of)
4. fined""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 20/10 – Cách làm Listening Sentence completion ----------------
post("2027-10-20", "listening-sentence-completion-hoc-online", "skill", "sky",
 "Listening Sentence completion: 4 bước + bài luyện bài giảng ngắn về học online",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🎧",
       title="Listening:\n**Sentence completion**\nnghe đúng, viết đủ",
       sub="Bài giảng ngắn về học online – 4 bước + transcript tự viết, kèm bẫy paraphrase.",
       tags=["Listening", "Online learning"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc câu, đoán LOẠI TỪ cần điền", d="sau “a / the / few” → danh từ; trước danh từ → tính từ…"),
        dict(t="Gạch từ khoá – nhưng chờ PARAPHRASE", d="người nói hiếm khi dùng lại đúng từ trong câu hỏi"),
        dict(t="Điền xong, đọc lại cả câu", d="câu phải đúng ngữ pháp: số ít / số nhiều, dạng từ"),
        dict(t="Không viết quá số từ cho phép", d="ONE WORD ONLY → viết “the motivation” là sai"),
       ]),
  dict(type="text", heading="Luyện thử: **transcript**", fs=26, label="🎧 TRANSCRIPT (tự viết)",
       paras=["**Lecturer:** Today I'd like to look at why some students struggle with online courses. The biggest problem, according to our survey, isn't technology – it's motivation. Without classmates around them, many learners simply stop logging in after a few weeks.",
              "One solution that has worked well is pairing students with a study partner. Partners agree on weekly goals and check each other's progress, usually through a short video call every Sunday."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Complete the sentences",
       instr="Write ONE WORD ONLY for each answer.",
       qs=["According to the survey, the main difficulty for online learners is ______.",
           "Many learners stop logging in after a few ______.",
           "Study partners set ______ goals together.",
           "Partners usually talk on a video call every ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎧 LISTENING SENTENCE COMPLETION: NGHE ĐÚNG, VIẾT ĐỦ

Dạng hoàn thành câu thường xuất hiện trong các bài nghe dài như bài giảng. Khó nhất không phải là nghe từ, mà là nhận ra câu hỏi đã được PARAPHRASE.

4 bước làm bài:
1️⃣ Đọc câu, đoán loại từ cần điền (danh từ, tính từ, số…)
2️⃣ Gạch từ khoá – nhưng chờ cách diễn đạt khác: “the main difficulty” = “the biggest problem”
3️⃣ Điền xong, đọc lại cả câu xem có đúng ngữ pháp không
4️⃣ Không viết quá số từ cho phép

⚠️ Bẫy trong bài luyện: người nói nhắc đến “technology” trước – nhưng ngay sau đó phủ định (“isn't technology – it's motivation”). Đáp án là từ đứng SAU.

💡 Câu 3 cần một tính từ đứng trước “goals” → “weekly”, không phải “week”.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. motivation (the biggest problem … isn't technology – it's motivation)
2. weeks
3. weekly (tính từ trước danh từ “goals”)
4. Sunday""",
 tags="#IELTSListening #MeoIELTS"),

# ---------------- T5 21/10 – Bài mẫu Speaking Part 3: Work-life balance ----------------
post("2027-10-21", "speaking-part3-work-life-balance", "speaking", "grape",
 "Bài mẫu Speaking Part 3: Work-life balance",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="⚖️",
       title="Part 3:\n**Work-life balance**\ntrả lời có chiều sâu",
       sub="4 câu hỏi Part 3 + câu trả lời mẫu Band 7.5, tô sẵn cụm từ đáng học.",
       tags=["Speaking Part 3", "Work-life balance"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Why do some people find it hard to balance work and personal life?__",
              "I think technology is largely to blame. Because we can check emails on our phones, work **follows us home**, and many people feel they have to **be available around the clock**.",
              "__Q: Should companies be responsible for their employees' well-being?__",
              "To some extent, yes. A company that overloads its staff will **pay the price** in the end, through sick leave and people quitting. So **it's in their own interest** to care."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Do young people today work harder than their parents did?__",
              "In some ways, yes. My parents had fairly fixed hours, whereas my cousins in tech **are expected to** reply to messages late at night. **That said**, physical work was much harder in the past.",
              "__Q: What can individuals do to avoid overwork?__",
              "**Set clear boundaries**, I'd say – for example, turning off notifications after 8 p.m. It also helps to **learn to say no** to tasks that aren't urgent."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho chủ đề Work",
       items=[
        dict(t="work follows sb home", d="công việc “theo” về tận nhà"),
        dict(t="be available around the clock", d="sẵn sàng (trả lời) suốt ngày đêm"),
        dict(t="pay the price", d="phải trả giá"),
        dict(t="It's in their own interest to …", d="làm … là vì lợi ích của chính họ"),
        dict(t="set clear boundaries / learn to say no", d="đặt ranh giới rõ ràng / học cách từ chối"),
       ]),
 ],
 caption="""⚖️ BÀI MẪU SPEAKING PART 3: WORK-LIFE BALANCE

Part 3 không cần câu trả lời dài lê thê, nhưng cần có LẬP LUẬN: nêu quan điểm → giải thích → ví dụ hoặc ý cân bằng.

4 câu hỏi mẫu:
• Why do some people find it hard to balance work and personal life?
• Should companies be responsible for their employees' well-being?
• Do young people today work harder than their parents did?
• What can individuals do to avoid overwork?

Kỹ thuật trong bài mẫu:
• Trả lời thẳng: “To some extent, yes.” / “In some ways, yes.”
• Thêm ý cân bằng: “That said, …” – cho thấy bạn nhìn vấn đề nhiều chiều
• Ví dụ thật: my cousins in tech, turning off notifications after 8 p.m.

Cụm từ đáng “mượn”: work follows us home • be available around the clock • pay the price • it's in their own interest to … • set clear boundaries • learn to say no

👉 Bạn có “tắt máy” được sau giờ học, giờ làm không? Trả lời câu 4 bằng 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Gợi ý luyện tập: trả lời câu “Is it better to have a well-paid job with long hours or a lower-paid job with more free time?” và dùng ít nhất 2 cụm trong bài (ví dụ: pay the price, set clear boundaries, That said, …).""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T6 22/10 – Cách viết kết bài Writing Task 2 ----------------
post("2027-10-22", "writing-task2-viet-ket-bai", "skill", "sky",
 "Writing Task 2: viết kết bài gọn trong 2 câu, không thêm ý mới",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="✍️",
       title="Kết bài Task 2:\n**2 câu là đủ**\nviết sao cho chắc?",
       sub="Khung kết bài 2 câu + ví dụ đề học online – và 3 lỗi khiến đoạn kết mất điểm.",
       tags=["Writing Task 2", "Online learning"]),
  dict(type="list", pill="🧭 KHUNG KẾT BÀI", heading="2 câu – không hơn",
       items=[
        dict(t="Câu 1: nhắc lại quan điểm bằng cách diễn đạt KHÁC", d="In conclusion, … / To conclude, I believe that …"),
        dict(t="Câu 2: tóm tắt lý do chính đã có ở thân bài", d="This is because … / …, since … and …"),
        dict(t="Dùng từ đồng nghĩa, không chép lại mở bài", d="replace → take the place of; classroom learning → face-to-face teaching"),
        dict(t="Giữ đúng lập trường như mở bài", d="mở bài “largely agree” thì kết bài cũng “largely agree”"),
       ]),
  dict(type="text", heading="Kết bài mẫu: **học online**", fs=26, label="✍️ SAMPLE CONCLUSION",
       paras=["__Đề (bài mẫu 01/10): Online courses will soon replace classroom learning – Discuss both views and give your opinion.__",
              "**In conclusion**, although online learning offers **unmatched flexibility**, I believe it is **more likely to complement than replace** face-to-face teaching. **This is because** classrooms provide the structure, instant feedback and social skills that screens **cannot fully deliver**.",
              "→ Câu 1: quan điểm (bổ trợ chứ không thay thế) • Câu 2: tóm 3 lý do đã có ở Body 2."]),
  dict(type="list", pill="⚠️ BẪY CẦN TRÁNH", heading="3 lỗi hay gặp + thử thách",
       items=[
        dict(t="Thêm ý hoặc ví dụ MỚI ở kết bài", d="ý mới phải nằm ở thân bài; kết bài chỉ tóm lại"),
        dict(t="Chép nguyên câu mở bài", d="đổi từ đồng nghĩa và cấu trúc câu"),
        dict(t="Viết kết bài quá dài", d="2 câu là đủ; để dành thời gian soát lỗi"),
        dict(t="Thử: kết bài cho đề ô nhiễm tiếng ồn (15/10)", d="Comment đoạn kết 2 câu của bạn!"),
       ]),
 ],
 caption="""✍️ KẾT BÀI TASK 2: 2 CÂU LÀ ĐỦ – VIẾT SAO CHO CHẮC?

Nhiều bạn dành quá nhiều thời gian cho kết bài, thậm chí thêm cả ý mới. Thật ra, một đoạn kết tốt chỉ cần 2 câu rõ ràng.

Khung kết bài 2 câu:
1️⃣ Nhắc lại quan điểm bằng cách diễn đạt KHÁC mở bài: In conclusion, …
2️⃣ Tóm tắt lý do chính đã có ở thân bài: This is because …

Kết bài mẫu cho đề học online (bài mẫu ngày 01/10):
“In conclusion, although online learning offers unmatched flexibility, I believe it is more likely to complement than replace face-to-face teaching. This is because classrooms provide the structure, instant feedback and social skills that screens cannot fully deliver.”

⚠️ 3 lỗi hay gặp:
• Thêm ý hoặc ví dụ mới ở kết bài
• Chép nguyên câu mở bài
• Đổi lập trường so với mở bài

💡 Cụm “more likely to complement than replace” rất hữu ích cho các đề “A sẽ thay thế B?” – công nghệ, sách điện tử, làm việc từ xa…

👉 Thử viết kết bài 2 câu cho đề ô nhiễm tiếng ồn (bài mẫu 15/10) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý kết bài cho đề ô nhiễm tiếng ồn:
“In conclusion, noise pollution seriously affects city dwellers' sleep and children's learning. However, stricter rules on construction hours and noisy vehicles, combined with more trees and noise barriers, could make urban areas considerably quieter.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 23/10 – Bài mẫu Writing Task 1 Maps: làng thành khu ven đô ----------------
post("2027-10-23", "task1-map-lang-thanh-khu-ven-do", "task1", "sky",
 "Bài mẫu Writing Task 1 Maps: một ngôi làng trở thành khu ven đô (2000 & 2025)",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🗺️",
       title="Maps:\n**Làng → khu ven đô**\nviết Band 8 thế nào?",
       sub="Hai bản đồ minh hoạ (2000 & 2025) + bài mẫu + cụm từ mô tả thay đổi Band 8.",
       tags=["Writing Task 1", "Maps"]),
  dict(type="table", pill="ĐỀ BÀI – 2 MAPS (tóm tắt)", heading="Changes to Tan Lap village, 2000–2025",
       cols=["Area", "2000", "2025"],
       rows=[["North", "rice fields", "industrial park"],
             ["South", "pond", "apartment blocks"],
             ["Riverside", "bamboo forest", "riverside park"],
             ["Centre", "primary school", "larger school + sports ground"],
             ["West", "temple", "temple (unchanged)"]],
       tip="Bản đồ minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, Tan Lap **lost much of its rural character** over the period, as farmland and natural areas **were redeveloped as** industrial, residential and leisure space. The only feature that **stayed exactly the same** was the temple in the west.",
              "**The most striking change** occurred in the north, where an industrial park **was built over** the former rice fields. To the south, the pond **was filled in** and apartment blocks **were erected in its place**, while the bamboo forest along the river was cleared to create a park."]),
  dict(type="list", pill="📌 CỤM TỪ BAND 8", heading="Mô tả thay đổi trên bản đồ",
       items=[
        dict(t="lose much of its rural character", d="mất đi phần lớn nét nông thôn (overview)"),
        dict(t="be redeveloped as …", d="được quy hoạch lại thành …"),
        dict(t="be built over (sth)", d="được xây đè lên (đất ruộng, ao…)"),
        dict(t="be filled in", d="(ao, hồ) bị san lấp"),
        dict(t="be erected in its place", d="được dựng lên ở chính chỗ đó"),
       ]),
 ],
 caption="""🗺️ BÀI MẪU WRITING TASK 1 – MAPS: LÀNG QUÊ THÀNH KHU VEN ĐÔ

Đề: Hai bản đồ thể hiện làng Tân Lập năm 2000 và 2025. (Bản đồ minh hoạ – tóm tắt dưới dạng bảng Before/After)

Cách viết overview cho dạng Maps: nêu XU HƯỚNG THAY ĐỔI chung + điều gì giữ nguyên.
→ Làng mất dần nét nông thôn: đất nông nghiệp và thiên nhiên chuyển thành khu công nghiệp, nhà ở, công viên; chỉ có ngôi chùa phía tây là giữ nguyên.

Body 1: bắt đầu bằng thay đổi lớn nhất (phía bắc), rồi đi tiếp sang các khu vực khác (phía nam, bờ sông).

⚠️ Lỗi hay gặp: viết “The pond was disappeared.” – disappear là nội động từ, không dùng bị động. Viết: “The pond was filled in.” hoặc “The pond disappeared.”

Cụm từ Band 8 nên học:
• lose much of its rural character
• be redeveloped as …
• be built over (the former rice fields)
• be filled in
• be erected in its place

👉 Thử viết Body 2 (trường học và ngôi chùa) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“In the centre of the village, the primary school was expanded, and a sports ground was added next to it. The temple in the west, by contrast, remained untouched throughout the period.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 24/10 – Thử thách sửa lỗi: nói về quê hương ----------------
post("2027-10-24", "thu-thach-sua-loi-noi-ve-que", "quiz", "ink",
 "Thử thách 8 câu: sửa lỗi khi nói về quê hương & thành phố (Speaking Part 1)",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu – 8 lỗi\n**nói về quê bạn**\nsửa được mấy câu?",
       sub="Speaking Part 1: Hometown – lỗi band 5 rất quen khi nói về quê và thành phố.",
       tags=["Speaking Part 1", "Hometown"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Mỗi câu có **1 lỗi**",
       qs=["I live in countryside with my grandparents.",
           "My hometown is very peace and quiet.",
           "There have many old houses in my village.",
           "People in my city is very friendly."]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["I was born and grow up in Nam Dinh.",
           "My village has changed a lot, it has a new school now.",
           "Most of people in my village are farmers.",
           "I want to live in a big city because there are more job."],
       cta="Comment số câu bạn sửa đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="5 quy tắc gỡ phần lớn lỗi",
       cols=["Trường hợp", "Dùng"],
       rows=[["the countryside", "luôn có “the”"],
             ["Có / tồn tại ở đâu đó", "There is / There are (không dùng “There have”)"],
             ["people", "số nhiều → are, have"],
             ["most + N chung chung", "most people (hoặc most of the people)"],
             ["Hai mệnh đề", "nối bằng and / so hoặc tách câu – không chỉ dùng dấu phẩy"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU – 8 LỖI KHI NÓI VỀ QUÊ BẠN

“Where is your hometown?”, “Do you like living there?” – Hometown là chủ đề Part 1 gần như ai cũng gặp. Và đây là 8 lỗi band 5 rất quen khi trả lời.

Luật chơi: mỗi câu có đúng 1 lỗi. Sửa xong rồi comment số câu bạn làm đúng nhé!

5 quy tắc gỡ phần lớn lỗi:
• the countryside – luôn có “the”
• Có cái gì ở đâu → There is / There are, không dùng “There have”
• people là số nhiều → People ARE friendly
• most people / most of the people – không nói “most of people”
• Hai mệnh đề hoàn chỉnh không nối bằng dấu phẩy → dùng and / so hoặc tách câu

⚠️ Lỗi hay gặp: “My hometown is very peace.” → peace là danh từ; cần tính từ: peaceful.

👉 Lưu bài để ôn trước khi luyện Speaking Part 1 nhé!""",
 comment="""✅ ĐÁP ÁN
1. …live in the countryside…
2. …very peaceful and quiet. (peace là danh từ)
3. There are many old houses…
4. People in my city are very friendly.
5. I was born and grew up in Nam Dinh.
6. My village has changed a lot, and it has a new school now. (hoặc tách thành 2 câu)
7. Most people in my village… (hoặc Most of the people…)
8. …there are more jobs.""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T2 25/10 – Ngữ pháp: quá khứ hoàn thành khi kể chuyện ----------------
post("2027-10-25", "qua-khu-hoan-thanh-ke-chuyen-part2", "grammar", "navy",
 "Thì quá khứ hoàn thành khi kể chuyện Speaking Part 2: 4 quy tắc",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="📖",
       title="Kể chuyện Part 2:\n**had + V3**\ndùng lúc nào?",
       sub="Thì quá khứ hoàn thành – 4 quy tắc giúp câu chuyện Part 2 mạch lạc, đúng thì.",
       tags=["Speaking Part 2", "Ví dụ ❌ → ✅"]),
  dict(type="compare", pill="① VIỆC XẢY RA TRƯỚC  •  ② BY THE TIME",
       heading="Hai việc quá khứ: **việc nào trước?**",
       rows=[
        dict(label="① Việc xảy ra TRƯỚC một việc quá khứ khác → had + V3",
             bad="When I arrived at the station, the last train already left.",
             good="When I arrived at the station, the last train **had already left**.",
             note="Tàu đi TRƯỚC khi tôi đến → had left."),
        dict(label="② By the time + quá khứ đơn, … had + V3",
             bad="By the time we reached the village, it already stopped raining.",
             good="By the time we reached the village, it **had already stopped** raining.",
             note="Mưa đã tạnh trước lúc chúng tôi tới nơi."),
       ]),
  dict(type="compare", pill="③ BỐI CẢNH, LÝ DO  •  ④ ĐỪNG LẠM DỤNG",
       heading="Dùng **đúng chỗ**, không dùng tràn lan",
       rows=[
        dict(label="③ Giải thích bối cảnh, lý do trước câu chuyện",
             bad="I was nervous because I never spoke to a foreigner before.",
             good="I was nervous because I **had never spoken** to a foreigner before.",
             note="“never … before” tính đến một lúc trong quá khứ → had never + V3."),
        dict(label="④ Kể các việc theo đúng thứ tự → quá khứ đơn là đủ",
             bad="First, I had packed my bag, then I had taken a taxi to the airport.",
             good="First, I **packed** my bag, then I **took** a taxi to the airport.",
             note="Việc nối tiếp nhau theo thứ tự → không cần had + V3."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia động từ trong ngoặc",
       instr="Quá khứ đơn hay quá khứ hoàn thành?",
       qs=["I ______ (never / see) the sea before that trip.",
           "When we got to the cinema, the film ______ (already / start).",
           "She ______ (lose) her phone, so she couldn't call us.",
           "We ______ (arrive) at 7 and ______ (have) dinner straight away."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""📖 KỂ CHUYỆN PART 2: “HAD + V3” DÙNG LÚC NÀO?

Rất nhiều đề Part 2 yêu cầu kể lại một trải nghiệm: a trip, a time you were late, a time you felt nervous… Dùng đúng quá khứ hoàn thành giúp câu chuyện rõ việc nào xảy ra trước – và cho thấy Grammatical Range tốt.

4 quy tắc cần nhớ:
① Việc xảy ra TRƯỚC một việc quá khứ khác → had + V3: the train had already left.
② By the time + quá khứ đơn → vế còn lại had + V3
③ Giải thích bối cảnh / lý do: I was nervous because I had never spoken to a foreigner before.
④ Kể các việc theo ĐÚNG thứ tự → quá khứ đơn là đủ, đừng lạm dụng had + V3

⚠️ Lỗi hay gặp: dùng had + V3 cho mọi câu vì nghĩ “nghe cao cấp hơn”. Giám khảo sẽ thấy ngay câu chuyện bị rối thì.

💡 Một câu chuyện Part 2 tốt thường chỉ cần 1–2 câu quá khứ hoàn thành, đặt đúng chỗ.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. had never seen (trước chuyến đi đó)
2. had already started (phim bắt đầu trước khi chúng tôi đến)
3. had lost (mất điện thoại trước, nên không gọi được)
4. arrived – had (hai việc nối tiếp theo thứ tự → quá khứ đơn)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 26/10 – Từ vựng: Work-life balance ----------------
post("2027-10-26", "tu-vung-work-life-balance-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Work-life balance Band 7 cho Task 2 và Speaking",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="⏰",
       title="Chủ đề\n**Work-life balance**\n6 cụm từ Band 7",
       sub="Khi công việc lấn át cuộc sống – và cách lấy lại cân bằng. Có collocation và câu ví dụ.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Khi công việc **lấn át**", items=[
       dict(w="a long-hours culture", pos="(n)", vi="văn hoá làm việc nhiều giờ (ở lại muộn là “bình thường”)",
            col=["challenge the long-hours culture"],
            ex="In **a long-hours culture**, leaving the office on time can look lazy."),
       dict(w="be on call", pos="(phrase)", vi="trực, sẵn sàng khi được gọi",
            col=["be on call at weekends"],
            ex="Junior doctors are often **on call** at weekends."),
       dict(w="work-related stress", pos="(n)", vi="căng thẳng do công việc",
            col=["suffer from work-related stress"],
            ex="Many office workers **suffer from work-related stress** but rarely talk about it."),
  ]),
  dict(type="vocab", heading="Lấy lại **cân bằng**", items=[
       dict(w="a four-day working week", pos="(n)", vi="tuần làm việc 4 ngày",
            col=["trial a four-day working week"],
            ex="Some companies have begun to **trial a four-day working week**."),
       dict(w="downtime", pos="(n)", vi="thời gian nghỉ ngơi, thư giãn",
            col=["enough downtime"],
            ex="Everyone needs some **downtime** to recharge after a busy week."),
       dict(w="unplug", pos="(v)", vi="“ngắt kết nối”, tạm rời xa thiết bị và công việc",
            col=["unplug completely on holiday"],
            ex="On holiday, I try to **unplug** completely and leave my laptop at home."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="long-hours culture • on call • downtime • unplug",
       qs=["In a ______, staff often stay late just because their boss does.",
           "My uncle is an engineer, so he is ______ whenever the machines break down.",
           "Weekends give me some ______ to read and relax.",
           "It's hard to ______ when your phone keeps buzzing with work emails."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⏰ CHỦ ĐỀ WORK-LIFE BALANCE: 6 CỤM TỪ BAND 7

“Work-life balance” là cụm ai cũng biết – nhưng nếu cả bài chỉ lặp lại cụm này thì rất khó lên band 7. Đây là 6 cụm giúp bạn nói cụ thể hơn.

Khi công việc lấn át:
• a long-hours culture – văn hoá làm việc nhiều giờ
• be on call – trực, sẵn sàng khi được gọi
• suffer from work-related stress – bị căng thẳng do công việc

Lấy lại cân bằng:
• trial a four-day working week – thử nghiệm tuần làm 4 ngày
• enough downtime – đủ thời gian nghỉ ngơi
• unplug – tạm “ngắt kết nối” khỏi công việc, thiết bị

⚠️ Lỗi hay gặp: “a four-days working week” → a four-day working week (số + danh từ làm tính từ thì danh từ để số ít).

💡 “unplug” và “downtime” hợp với Speaking; trong Task 2 có thể dùng “a long-hours culture”, “work-related stress”.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. long-hours culture
2. on call
3. downtime
4. unplug""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 27/10 – Nâng band câu: thành thị vs nông thôn ----------------
post("2027-10-27", "nang-band-cau-thanh-thi-nong-thon", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề thành thị và nông thôn",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🌾",
       title="Cùng một ý\nBand 5 → Band 7\n**quê vs phố**",
       sub="Chủ đề Urban vs rural – Writing Task 2. Xem từng bậc để biết câu của bạn đang ở đâu.",
       tags=["Writing Task 2", "Urban vs rural"]),
  dict(type="ladder", heading="Ý 1: Người trẻ **rời quê** lên phố",
       steps=[
        dict(band="5.0", text="Many young people go to the city because the countryside has no jobs.", why="“has no jobs” – tuyệt đối hoá, chung chung"),
        dict(band="6.0", text="Many young people move to cities because there are more job opportunities there.", why="đúng, rõ, nhưng chưa có chi tiết"),
        dict(band="7.0", text="**Drawn by** better-paid jobs and a wider range of services, **a growing number of** young people are leaving their villages, **often never to return**.", why="mở bằng cụm phân từ + ý kết mạnh"),
       ]),
  dict(type="ladder", heading="Ý 2: Nông thôn **cần được đầu tư**",
       steps=[
        dict(band="5.0", text="The government should give more money to villages.", why="chung chung: give more money"),
        dict(band="6.0", text="The government should invest more in rural areas to improve living conditions.", why="collocation đúng, còn khái quát"),
        dict(band="7.0", text="**Investing in** rural schools, clinics and broadband would make village life far more attractive, **encouraging** young people to **build their futures closer to home**.", why="giải pháp cụ thể + kết quả V-ing"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước tự nâng band một câu",
       items=[
        dict(t="Tránh tuyệt đối hoá", d="has no jobs → fewer / better-paid jobs elsewhere"),
        dict(t="Nêu chi tiết cụ thể", d="give more money → invest in schools, clinics and broadband"),
        dict(t="Thêm cụm mở đầu hoặc hệ quả", d="Drawn by…, … / …, encouraging…"),
        dict(t="Thử: nâng câu “Cities are too crowded and noisy.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🌾 CÙNG MỘT Ý VỀ QUÊ VÀ PHỐ: VÌ SAO NGƯỜI NÀY 5.0, NGƯỜI KIA 7.0?

Đề Task 2 về thành thị – nông thôn rất quen thuộc. Nhưng câu “The countryside has no jobs” khiến bài của bạn vừa chung chung vừa thiếu chính xác.

3 điểm tạo nên khác biệt:
1️⃣ Tránh tuyệt đối hoá
“has no jobs” → “better-paid jobs” (so sánh, không phủ định hoàn toàn)

2️⃣ Chi tiết cụ thể
“give more money to villages” → “invest in rural schools, clinics and broadband”

3️⃣ Cụm mở đầu hoặc hệ quả
“Drawn by better-paid jobs…, …” / “…, encouraging young people to build their futures closer to home.”

⚠️ Lỗi hay gặp: dùng “no / all / never” quá tay trong Task 2 → lập luận thiếu thuyết phục. Thay bằng many, fewer, often.

✍️ Thử thách: nâng câu “Cities are too crowded and noisy.” lên Band 7 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý một câu Band 7+:
“Overcrowding in major cities has led to chronic traffic congestion and noise levels that many residents find hard to tolerate.”
→ Cụ thể (overcrowding, traffic congestion, noise levels) + mệnh đề quan hệ nêu hệ quả.""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 28/10 – Cụm từ: idioms "bão giông" ----------------
post("2027-10-28", "idioms-bao-giong-band-8", "phrase", "grape",
 "6 idioms gốc “bão giông” nói về khó khăn và sự ồn ào (Band 8)",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="⛈️",
       title="**Weather the storm**\nvà 5 idioms\n“bão giông”",
       sub="Idioms gốc thời tiết để nói về khó khăn, khủng hoảng – dùng đúng chỗ là “ăn điểm”.",
       tags=["Speaking Part 2 & 3", "Idioms"]),
  dict(type="vocab", heading="Khi **khó khăn ập đến**", items=[
       dict(w="weather the storm", pos="(idiom)", vi="vượt qua giai đoạn khó khăn",
            col=["manage to weather the storm"],
            ex="Small businesses that cut costs early managed to **weather the storm**."),
       dict(w="the calm before the storm", pos="(idiom)", vi="sự yên ắng trước biến cố",
            col=["it was the calm before the storm"],
            ex="The school was strangely quiet on Sunday – **the calm before the storm** of exam week."),
       dict(w="a perfect storm", pos="(idiom)", vi="nhiều yếu tố xấu cùng ập đến một lúc",
            col=["a perfect storm of …"],
            ex="Rising rents and low wages created **a perfect storm** for young workers."),
  ]),
  dict(type="vocab", heading="Khi **ồn ào & gây chú ý**", items=[
       dict(w="take sth by storm", pos="(idiom)", vi="gây sốt, chinh phục nhanh chóng",
            col=["take the world by storm"],
            ex="The young singer **took the music industry by storm** with her first album."),
       dict(w="steal sb's thunder", pos="(idiom)", vi="cướp mất sự chú ý / công lao của ai",
            col=["steal my thunder"],
            ex="I was about to share my news, but my brother **stole my thunder**."),
       dict(w="a storm in a teacup", pos="(idiom)", vi="chuyện bé xé ra to",
            col=["it's just a storm in a teacup"],
            ex="Our argument over the group project was **a storm in a teacup**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền idiom phù hợp",
       instr="weather the storm • a storm in a teacup • took … by storm • stole my thunder",
       qs=["Their little café ______ the neighbourhood ______ – there are queues every morning.",
           "Don't worry about the rumour; it's just ______.",
           "The company lost money for a year but managed to ______.",
           "I'd planned to announce my results, but my best friend ______ by announcing hers first."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⛈️ “WEATHER THE STORM” VÀ 5 IDIOMS “BÃO GIÔNG” BAND 8

Tiếng Anh có rất nhiều idioms gốc thời tiết để nói về khó khăn hay sự ồn ào. Dùng đúng chỗ trong Speaking giúp câu trả lời tự nhiên, giàu hình ảnh.

Khi khó khăn ập đến:
• weather the storm – vượt qua giai đoạn khó khăn
• the calm before the storm – sự yên ắng trước biến cố
• a perfect storm (of …) – nhiều yếu tố xấu cùng ập đến

Khi ồn ào & gây chú ý:
• take sth by storm – gây sốt, chinh phục nhanh chóng
• steal sb's thunder – cướp mất sự chú ý của ai
• a storm in a teacup – chuyện bé xé ra to

⚠️ Lưu ý: idioms hợp với Speaking hơn Writing Task 2. Mỗi câu trả lời chỉ nên dùng 1 idiom – dùng dồn dập nghe rất gượng.

💡 “Weather the storm” có thể dùng trong Task 2 khi nói về kinh tế, doanh nghiệp: help small businesses weather the economic storm.

👉 Đặt 1 câu với “a storm in a teacup” về chuyện của bạn dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. took … by storm (took the neighbourhood by storm)
2. a storm in a teacup
3. weather the storm
4. stole my thunder""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 29/10 – Bài mẫu Writing Task 2: lớn lên ở quê hay thành phố ----------------
post("2027-10-29", "bai-mau-task2-lon-len-o-que-hay-pho", "writing", "cream",
 "Bài mẫu Writing Task 2 Discuss both views: trẻ em nên lớn lên ở quê hay ở thành phố?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🏡",
       title="Lớn lên ở quê\nhay **ở thành phố**?\nDiscuss both views",
       sub="Đề tự soạn + dàn ý + đoạn thân bài mẫu dễ hiểu, tô sẵn cấu trúc dùng lại được.",
       tags=["Writing Task 2", "Urban vs rural"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people think it is better for children to grow up in the countryside, while others believe a city is a better place for them. Discuss both views and give your own opinion.__",
              "**Body 1 – Quê:** không khí trong lành, nhiều chỗ chơi, gần gũi gia đình.",
              "**Body 2 – Thành phố (ý kiến của tôi):** trường tốt hơn, nhiều hoạt động, cơ hội học hỏi."]),
  dict(type="text", heading="Thân bài 1 – **Lợi ích ở quê**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**On the one hand**, the countryside **has several advantages for** young children. **Firstly**, the air is cleaner and there is more space, so children can play outdoors safely.",
              "**Secondly**, village life is usually quieter, **which means** children can **spend more time with** their families. **For example**, many rural children help their parents in the garden and **learn practical skills** from an early age."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Discuss both views",
       items=[
        dict(t="On the one hand, … / On the other hand, …", d="mở Body 1 / Body 2"),
        dict(t="have several advantages for …", d="có một số lợi ích cho …"),
        dict(t="Firstly, … Secondly, … For example, …", d="sắp xếp lý do và ví dụ rõ ràng"),
        dict(t="…, which means …", d="nối hệ quả – thay cho câu mới bắt đầu bằng “So”"),
        dict(t="learn practical skills", d="học kỹ năng thực tế"),
       ]),
 ],
 caption="""🏡 BÀI MẪU WRITING TASK 2: TRẺ EM NÊN LỚN LÊN Ở QUÊ HAY THÀNH PHỐ?

Đề (tự soạn): Some people think it is better for children to grow up in the countryside, while others believe a city is a better place for them. Discuss both views and give your own opinion.

Dàn ý gọn:
• Body 1 – Ở quê: không khí trong lành, nhiều chỗ chơi, gần gũi gia đình
• Body 2 – Ở thành phố (ý kiến người viết): trường tốt hơn, nhiều hoạt động, nhiều cơ hội học hỏi

Điểm hay của đoạn thân bài mẫu:
• Bố cục rõ: On the one hand → Firstly → Secondly → For example
• Mỗi lý do có giải thích ngắn: more space → play outdoors safely
• Câu đơn giản nhưng ĐÚNG – nền tảng vững để lên band 6

⚠️ Lỗi hay gặp: nối hai câu hoàn chỉnh bằng dấu phẩy – “The air is cleaner, children can play outside.” → dùng “so” hoặc tách thành 2 câu.

👉 Thử viết câu chủ đề cho Body 2 (lợi ích của thành phố) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 2:
“On the other hand, I believe that cities offer children better opportunities for their education and future careers.”
→ Sau đó giải thích: trường học tốt hơn, nhiều câu lạc bộ, thư viện, bảo tàng.""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 30/10 – Bài mẫu Writing Task 2: rác thải bao bì ----------------
post("2027-10-30", "bai-mau-task2-rac-bao-bi-nha-san-xuat", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree/Disagree: nhà sản xuất hay người tiêu dùng chịu trách nhiệm giảm rác bao bì?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="📦",
       title="Rác bao bì:\n**ai chịu trách nhiệm?**\nAgree or disagree",
       sub="Đề tự soạn + Mở bài + đoạn thân bài mẫu, tô sẵn cụm từ dùng lại được.",
       tags=["Writing Task 2", "Pollution & waste"]),
  dict(type="text", heading="Đề bài & **Mở bài**", fs=26, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Manufacturers, rather than consumers, should be responsible for reducing the amount of packaging waste. To what extent do you agree or disagree?__",
              "**Mở bài:** Packaging waste has become one of the most visible environmental problems of modern life. **Although consumers have a part to play**, I **firmly believe that** manufacturers should **bear the main responsibility for** tackling it."]),
  dict(type="text", heading="Thân bài 1 – **Vì sao đồng ý**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**The main reason is that** packaging decisions are made long before a product **reaches the shelves**. A shopper who wants to buy biscuits **has little choice but to** accept the plastic tray and wrapping they come in.",
              "Manufacturers, by contrast, **are in a position to** redesign packaging or switch to recyclable materials. If companies were required to pay for the waste they create, they would **have a strong incentive to** do so."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Agree / Disagree",
       items=[
        dict(t="bear the main responsibility for …", d="chịu trách nhiệm chính về …"),
        dict(t="reach the shelves", d="(sản phẩm) được bày bán"),
        dict(t="have little choice but to …", d="gần như không còn cách nào khác ngoài …"),
        dict(t="be in a position to …", d="có khả năng, có điều kiện để …"),
        dict(t="have a strong incentive to …", d="có động lực mạnh để …"),
       ]),
 ],
 caption="""📦 BÀI MẪU WRITING TASK 2: RÁC BAO BÌ – NHÀ SẢN XUẤT HAY NGƯỜI TIÊU DÙNG CHỊU TRÁCH NHIỆM?

Đề (tự soạn): Manufacturers, rather than consumers, should be responsible for reducing the amount of packaging waste. To what extent do you agree or disagree?

Dàn ý gọn (đồng ý):
• Body 1: nhà sản xuất quyết định bao bì; người mua gần như không có lựa chọn
• Body 2: người tiêu dùng vẫn góp phần (mang túi riêng, chọn sản phẩm ít bao bì) nhưng chỉ là vai trò phụ

Điểm hay của bài mẫu:
• Mở bài thừa nhận phía còn lại (Although consumers have a part to play) rồi nêu quan điểm rõ ràng
• Ví dụ đời thường, dễ hình dung: mua bánh quy là phải nhận cả khay nhựa
• Câu điều kiện loại 2 đưa ra giải pháp: If companies were required to pay…, they would…

⚠️ Lỗi hay gặp: “packaging” là danh từ không đếm được – không viết “packagings”.

👉 Thử viết câu chủ đề cho Body 2 (vai trò của người tiêu dùng) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 2:
“Admittedly, consumers can still make a difference by choosing products with minimal packaging and bringing their own bags and containers.”
→ Kết đoạn: nhưng những thay đổi này chỉ hiệu quả khi nhà sản xuất cung cấp lựa chọn ít bao bì hơn.""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 31/10 – Thử thách Halloween idioms ----------------
post("2027-10-31", "thu-thach-halloween-idioms", "quiz", "ink",
 "Thử thách Halloween: 8 idioms “rùng rợn” dùng hằng ngày",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎃",
       title="Halloween:\n**8 idioms “rùng rợn”**\nbạn đoán đúng mấy?",
       sub="Cụm từ gốc ma quỷ, bóng tối nhưng người bản xứ dùng hằng ngày – chọn nghĩa đúng.",
       tags=["Speaking", "Halloween"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn **nghĩa đúng**",
       qs=[dict(q="After the factory closed, the town became a **ghost town**.", opts=["thị trấn vắng tanh", "thị trấn có ma", "thị trấn cổ"]),
           dict(q="That empty old house **gives me the creeps**.", opts=["làm tôi tò mò", "làm tôi thấy rợn người", "làm tôi nhớ nhà"]),
           dict(q="Every family has **a skeleton in the cupboard**.", opts=["một món đồ cổ quý", "một người họ hàng xa", "một bí mật đáng xấu hổ"]),
           dict(q="The investigation turned into **a witch-hunt**.", opts=["cuộc truy lùng, đổ lỗi bất công", "lễ hội hoá trang", "trò chơi trốn tìm"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="The thieves broke in **in the dead of night**.", opts=["lúc chạng vạng", "lúc nửa đêm vắng lặng", "lúc rạng sáng"]),
           dict(q="My old laptop finally **gave up the ghost**.", opts=["bị mất trộm", "được sửa xong", "hỏng hẳn"]),
           dict(q="Her story **made my blood run cold**.", opts=["khiến tôi sợ lạnh người", "khiến tôi tức giận", "khiến tôi buồn ngủ"]),
           dict(q="Only **a skeleton staff** works on public holidays.", opts=["số nhân viên tối thiểu", "nhân viên gầy gò", "nhân viên mới"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 DÙNG Ở ĐÂU?", heading="5 idioms dễ dùng nhất",
       cols=["Cụm", "Dùng khi…"],
       rows=[["a ghost town", "tả nơi vắng vẻ, bị bỏ hoang"],
             ["give sb the creeps", "tả nơi chốn, bộ phim gây rợn"],
             ["give up the ghost", "đồ dùng hỏng hẳn"],
             ["a skeleton staff", "nói về công việc ngày lễ"],
             ["in the dead of night", "kể chuyện (Part 2)"]]),
 ],
 caption="""🎃 THỬ THÁCH HALLOWEEN: 8 IDIOMS “RÙNG RỢN” DÙNG HẰNG NGÀY

Ma, xương, phù thuỷ… nhưng những cụm này lại xuất hiện rất nhiều trong tiếng Anh hằng ngày – và nghĩa thường KHÔNG đáng sợ chút nào!

Luật chơi: mỗi câu chọn 1 nghĩa A / B / C. Làm xong comment số câu bạn đúng nhé!

5 idioms dễ dùng nhất trong Speaking:
• a ghost town – nơi vắng tanh (rất hợp khi nói về làng quê vắng người trẻ)
• give sb the creeps – làm ai thấy rợn người
• give up the ghost – (đồ dùng) hỏng hẳn
• a skeleton staff – số nhân viên tối thiểu
• in the dead of night – lúc nửa đêm vắng lặng

💡 Ví dụ Speaking Part 1: “During Tết, my city becomes a ghost town because everyone goes back to their hometown.”

⚠️ Lưu ý: idioms hợp với Speaking, hạn chế dùng trong Writing Task 2.

👉 Happy Halloween! Lưu bài lại và comment số câu bạn đúng nhé 🎃""",
 comment="""✅ ĐÁP ÁN
1. A – a ghost town: nơi vắng tanh
2. B – give sb the creeps: làm ai rợn người
3. C – a skeleton in the cupboard: bí mật đáng xấu hổ
4. A – a witch-hunt: cuộc truy lùng, đổ lỗi bất công
5. B – in the dead of night: lúc nửa đêm vắng lặng
6. C – give up the ghost: hỏng hẳn
7. A – make sb's blood run cold: khiến ai sợ lạnh người
8. A – a skeleton staff: số nhân viên tối thiểu""",
 tags="#IELTSSpeaking #TuVungIELTS"),
]
