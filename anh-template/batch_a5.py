"""35 bài ảnh Fanpage – 10/05 → 13/06/2027 (batch a5).
Từ vựng: Energy, Climate change & weather, Social media, Artificial intelligence, Childhood & parenting.
Ngữ pháp: trạng từ liên kết, comma splice, cấu trúc song song, wish / if only, so / such / too / enough.
"""
from kit_anh import post, pdf_post

POSTS = [
# ---------------- T2 10/05 – Ngữ pháp: trạng từ liên kết ----------------
post("2027-05-10", "trang-tu-lien-ket-moreover-nevertheless", "grammar", "navy",
 "Trạng từ liên kết moreover, nevertheless, consequently: đúng dấu câu, đúng nghĩa",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔗",
       title="Trạng từ liên kết:\n**dấu câu & nghĩa**\nđặt sao cho đúng?",
       sub="moreover, nevertheless, consequently – 4 quy tắc nối ý mạch lạc cho Writing Task 2.",
       tags=["Writing Task 2", "Ví dụ ❌ → ✅"]),
  dict(type="compare", pill="① DẤU CÂU  •  ② VỊ TRÍ GIỮA CÂU",
       heading="Trạng từ liên kết **không nối** hai câu",
       rows=[
        dict(label="① Không dùng dấu phẩy để nối 2 câu bằng however / moreover",
             bad="Solar panels are expensive, however, they save money in the long term.",
             good="Solar panels are expensive. **However,** they save money in the long term.",
             note="Dùng dấu chấm hoặc dấu chấm phẩy: …expensive; however, they…"),
        dict(label="② Đứng giữa câu → kẹp giữa hai dấu phẩy",
             bad="Coal is cheap. It is however highly polluting.",
             good="Coal is cheap. It is**, however,** highly polluting.",
             note="Đặt giữa câu giúp văn đỡ đơn điệu hơn so với luôn mở câu bằng However."),
       ]),
  dict(type="compare", pill="③ CONSEQUENTLY  •  ④ NEVERTHELESS",
       heading="Chọn từ theo **quan hệ giữa hai ý**",
       rows=[
        dict(label="③ consequently = vì vậy (kết quả), KHÔNG dùng để thêm ý",
             bad="Wind power is clean. Consequently, it creates jobs in rural areas.",
             good="Wind power is clean. **Moreover,** it creates jobs in rural areas.",
             note="Thêm ý: moreover, furthermore • Kết quả: consequently, therefore"),
        dict(label="④ nevertheless = dù vậy (ý sau đi ngược kỳ vọng)",
             bad="Nuclear energy is low-carbon. Nevertheless, it is very efficient.",
             good="Nuclear energy is low-carbon. **Nevertheless,** many people still fear accidents.",
             note="Hai ý cùng chiều (low-carbon + efficient) → dùng Moreover."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="moreover, nevertheless hay consequently?",
       instr="Điền 1 từ – một từ có thể dùng nhiều lần.",
       qs=["Electricity prices rose sharply last year. ______, many families used their air conditioners less.",
           "Electric cars produce no exhaust fumes. ______, they are cheaper to run than petrol cars.",
           "Solar power depends on the weather. ______, it is growing rapidly in many countries.",
           "The factory switched to wind power. ______, its carbon emissions fell by half."],
       cta="Comment đáp án 1–4 – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔗 MOREOVER, NEVERTHELESS, CONSEQUENTLY: DÙNG SAI LÀ MẤT ĐIỂM COHERENCE

Trạng từ liên kết giúp bài Task 2 mạch lạc – nhưng chỉ khi dùng đúng DẤU CÂU và đúng NGHĨA. Dùng sai, giám khảo thấy ngay bạn “rải từ nối” cho có.

4 quy tắc cần nhớ:
① Không nối 2 câu bằng dấu phẩy + however/moreover → dùng dấu chấm hoặc dấu chấm phẩy
② Đứng giữa câu → kẹp giữa 2 dấu phẩy: It is, however, highly polluting.
③ consequently = vì vậy (kết quả) – không dùng để thêm ý
④ nevertheless = dù vậy – ý sau phải đi NGƯỢC kỳ vọng từ ý trước

Nhóm nghĩa:
• Thêm ý: moreover, furthermore
• Kết quả: consequently, therefore
• Tương phản: however, nevertheless

⚠️ Lỗi hay gặp: mở MỌI câu bằng một từ nối. Bài Band 7 dùng từ nối vừa đủ, đúng chỗ – không phải câu nào cũng cần.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài để ôn khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. Consequently (giá điện tăng → kết quả: dùng điều hoà ít hơn)
2. Moreover (thêm một lợi ích)
3. Nevertheless (phụ thuộc thời tiết nhưng vẫn tăng nhanh → ngược kỳ vọng)
4. Consequently (chuyển sang điện gió → kết quả: khí thải giảm)""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 11/05 – Từ vựng: Artificial Intelligence ----------------
post("2027-05-11", "tu-vung-tri-tue-nhan-tao-c1", "vocab", "mint",
 "6 từ vựng C1 chủ đề Artificial Intelligence: sắc thái replace / displace / augment",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🤖",
       title="Chủ đề **AI**\n6 từ vựng C1\nngoài “smart robots”",
       sub="Sắc thái chính xác + collocation + ví dụ Task 2 – đúng ngữ cảnh mới ăn điểm.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="AI và **việc làm**", items=[
       dict(w="automate", pos="(v)", vi="tự động hoá (một công việc, quy trình)",
            col=["automate routine tasks", "highly automated"],
            ex="Banks have **automated** many routine tasks once done by clerks."),
       dict(w="displace", pos="(v)", vi="thay thế, đẩy (người lao động) khỏi vị trí",
            col=["displace workers", "be displaced by machines"],
            ex="Some fear that AI will **displace** millions of office workers."),
       dict(w="augment", pos="(v)", vi="bổ trợ, tăng cường (chứ không thay thế)",
            col=["augment human skills", "augment rather than replace"],
            ex="Ideally, AI should **augment** doctors' judgement **rather than replace** it."),
  ]),
  dict(type="vocab", heading="Những **lo ngại** về AI", items=[
       dict(w="algorithmic bias", pos="(n)", vi="sự thiên lệch do thuật toán",
            col=["reduce algorithmic bias"],
            ex="**Algorithmic bias** can lead to unfair decisions in hiring."),
       dict(w="accountability", pos="(n)", vi="trách nhiệm giải trình",
            col=["a lack of accountability", "ensure accountability"],
            ex="When an AI system makes a mistake, there is often **a lack of accountability**."),
       dict(w="safeguard", pos="(n/v)", vi="biện pháp bảo vệ / bảo vệ",
            col=["put safeguards in place", "safeguard privacy"],
            ex="Governments must **put safeguards in place** before AI is used in courts."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ phù hợp",
       instr="automate • displace • augment • safeguards (đổi dạng từ nếu cần)",
       qs=["Self-checkout machines have ______ many cashiers in supermarkets.",
           "Teachers can use AI to ______ marking, freeing up time for lessons.",
           "Strict ______ are needed to protect users' personal data.",
           "Used wisely, AI can ______ students' creativity rather than replace it."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🤖 CHỦ ĐỀ AI: 6 TỪ VỰNG C1 – ĐỪNG CHỈ NÓI “AI WILL REPLACE HUMANS”

AI là chủ đề “nóng” của Writing Task 2 và Speaking Part 3. Ở band cao, giám khảo chú ý bạn có phân biệt được SẮC THÁI hay không.

AI và việc làm:
• automate routine tasks – tự động hoá việc lặp lại
• displace workers – đẩy người lao động khỏi vị trí (nghĩa tiêu cực)
• augment human skills – bổ trợ, tăng cường kỹ năng con người (nghĩa tích cực)

Những lo ngại:
• algorithmic bias – thiên lệch do thuật toán
• a lack of accountability – thiếu trách nhiệm giải trình
• put safeguards in place – đặt ra biện pháp bảo vệ

💡 Sắc thái: replace = thay thế (trung tính); displace = thay thế và khiến người đó mất chỗ đứng; augment = hỗ trợ, làm mạnh thêm. Một câu “AI should augment rather than replace teachers” thể hiện quan điểm rất rõ.

👉 Lưu bài lại và làm 4 câu ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. displaced
2. automate
3. safeguards
4. augment""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 12/05 – Nâng band câu: Social media ----------------
post("2027-05-12", "nang-band-cau-mang-xa-hoi", "upgrade", "cream",
 "Một ý – ba band: nâng câu chủ đề Social media từ 4.5 lên 6",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="📲",
       title="Cùng một ý\nBand 4.5 → **Band 6**\nsửa từ đâu?",
       sub="Chủ đề Social media – Writing Task 2. Sửa đúng lỗi cơ bản trước khi “nâng cấp”.",
       tags=["Writing Task 2", "Social media"]),
  dict(type="ladder", heading="Ý 1: Học sinh dùng mạng xã hội **quá nhiều**",
       steps=[
        dict(band="4.5", text="Student use social media too much, it is not good.", why="thiếu -s, nối 2 câu bằng dấu phẩy, “not good” chung chung"),
        dict(band="5.0", text="Many students use social media too much, and this is bad for their studies.", why="đúng ngữ pháp, nhưng từ còn đơn giản"),
        dict(band="6.0", text="Many students **spend several hours a day on** social media, which can **distract them from** their studies.", why="chi tiết cụ thể + which nối hệ quả"),
       ]),
  dict(type="ladder", heading="Ý 2: Mạng xã hội giúp **giữ liên lạc**",
       steps=[
        dict(band="4.5", text="Social media help people talk with friend far away.", why="help → helps; friend → friends"),
        dict(band="5.0", text="Social media helps people talk to their friends who live far away.", why="đúng, nhưng “talk to” còn đơn giản"),
        dict(band="6.0", text="Social media **makes it easier for people to keep in touch with** friends and relatives **living abroad**.", why="make it easier for sb to V + collocation keep in touch with"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước sửa một câu Band 4.5",
       items=[
        dict(t="Soát lỗi cơ bản trước: -s, số ít / số nhiều", d="Student use → Many students use; Social media help → helps"),
        dict(t="Không nối 2 câu bằng dấu phẩy", d="…too much, it is… → dùng and / which hoặc tách thành 2 câu"),
        dict(t="Thay từ chung chung bằng cụm cụ thể", d="not good → distract them from their studies"),
        dict(t="Thử: sửa câu “Social media make people lazy, they don't go out.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""📲 TỪ BAND 4.5 LÊN 6: SỬA TỪ ĐÂU TRƯỚC?

Nhiều bạn mới học muốn “nâng band” bằng cách học thật nhiều từ khó. Nhưng ở band 4.5–5, thứ kéo điểm xuống thường là LỖI CƠ BẢN, không phải thiếu từ hay.

Thứ tự sửa một câu:

1️⃣ Soát lỗi cơ bản: thêm -s, chia động từ số ít / số nhiều
“Student use…” → “Many students use…”
“Social media help…” → “Social media helps…”

2️⃣ Không nối 2 câu bằng dấu phẩy
“…too much, it is not good.” → dùng “which…” hoặc tách câu

3️⃣ Thay từ chung chung bằng cụm cụ thể
“not good” → “distract them from their studies”
“talk to friends far away” → “keep in touch with friends and relatives living abroad”

💡 Câu Band 6 vẫn rất đơn giản – chỉ cần ĐÚNG và CỤ THỂ.

✍️ Thử thách: sửa câu “Social media make people lazy, they don't go out.” lên Band 6 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 6:
“Social media can make people less active, as many of them prefer staying at home and looking at their phones to going out.”
→ Sửa make → can make, bỏ dấu phẩy nối câu, thay “lazy” bằng ý cụ thể (prefer staying at home… to going out).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 13/05 – Cụm từ: công nghệ trong đời sống hằng ngày ----------------
post("2027-05-13", "cum-tu-cong-nghe-hang-ngay", "phrase", "grape",
 "6 cụm từ tự nhiên nói về công nghệ và AI trong cuộc sống hằng ngày",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="⌨️",
       title="Rành công nghệ hay\n**“mù” công nghệ?**\nnói sao tự nhiên?",
       sub="6 cụm từ tự nhiên cho Speaking Part 1–2 khi nói về điện thoại, ứng dụng và AI.",
       tags=["Speaking Part 1 & 2", "Technology"]),
  dict(type="vocab", heading="Bạn và **công nghệ**", items=[
       dict(w="tech-savvy", pos="(adj)", vi="rành công nghệ",
            col=["a tech-savvy teenager"],
            ex="My little brother is far more **tech-savvy** than I am."),
       dict(w="hopeless with", pos="(phrase)", vi="rất kém về (máy móc, công nghệ…)",
            col=["hopeless with computers / smartphones"],
            ex="My grandma is **hopeless with** smartphones, so I set up all her apps."),
       dict(w="figure out", pos="(phr v)", vi="tự mày mò hiểu ra",
            col=["figure out how to …"],
            ex="It took me ages to **figure out how to** use the new AI app."),
  ]),
  dict(type="vocab", heading="Công nghệ trong **đời sống**", items=[
       dict(w="can't do without", pos="(phrase)", vi="không thể thiếu",
            col=["something I can't do without"],
            ex="My phone is the one thing I **can't do without**."),
       dict(w="come in handy", pos="(idiom)", vi="có lúc dùng đến, rất tiện",
            col=["come in really handy"],
            ex="Translation apps **come in really handy** when I travel abroad."),
       dict(w="keep up with", pos="(phr v)", vi="theo kịp (cái mới)",
            col=["keep up with the latest gadgets"],
            ex="Honestly, I don't try to **keep up with** the latest gadgets."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="tech-savvy • figure out • come in handy • can't do without",
       qs=["I couldn't ______ how to turn off the subtitles.",
           "A power bank can ______ on long trips.",
           "My dad is surprisingly ______ – he even builds his own apps.",
           "Coffee and my laptop are two things I ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⌨️ RÀNH CÔNG NGHỆ HAY “MÙ” CÔNG NGHỆ? 6 CỤM TỪ NÓI CHO TỰ NHIÊN

Speaking Part 1–2 rất hay hỏi về điện thoại, ứng dụng, công nghệ: “Are you good with technology?”, “Describe a useful app…”. Thay vì “I use my phone very much”, thử 6 cụm từ sau:

Bạn và công nghệ:
• tech-savvy – rành công nghệ
• hopeless with computers / smartphones – rất kém về máy móc
• figure out how to … – tự mày mò hiểu ra cách …

Công nghệ trong đời sống:
• something I can't do without – thứ không thể thiếu
• come in (really) handy – rất tiện, có lúc dùng đến
• keep up with the latest gadgets – theo kịp đồ công nghệ mới

⚠️ Lỗi hay gặp: “I'm not good in technology.” → nói tự nhiên: “I'm not very good WITH technology.” hoặc “I'm hopeless with technology.”

💡 Đây là cụm từ khẩu ngữ – rất hợp cho Speaking, không nên dùng trong Writing Task 2.

👉 Bạn rành công nghệ hay “mù” công nghệ? Trả lời 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. figure out
2. come in handy
3. tech-savvy
4. can't do without""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 14/05 – Bài mẫu Writing Task 2: tiết kiệm năng lượng ----------------
post("2027-05-14", "bai-mau-task2-tiet-kiem-nang-luong", "writing", "cream",
 "Bài mẫu Writing Task 2 Discuss both views: tiết kiệm năng lượng là trách nhiệm của ai?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="💡",
       title="Tiết kiệm năng lượng:\n**cá nhân hay chính phủ?**\nbài mẫu Task 2",
       sub="Dạng Discuss both views – đề tự soạn, dàn ý và đoạn thân bài mẫu tô sẵn cụm từ.",
       tags=["Writing Task 2", "Energy"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people believe that individuals should be responsible for reducing energy consumption, while others argue that this is mainly the job of governments and large companies. Discuss both views and give your own opinion.__",
              "**Body 1 – Cá nhân:** mỗi hộ tiết kiệm một ít → tổng rất lớn; thói quen tốt truyền sang con cái.",
              "**Body 2 – Chính phủ & doanh nghiệp (quan điểm):** nhà máy, văn phòng dùng nhiều điện; chỉ chính phủ mới đặt được tiêu chuẩn."]),
  dict(type="text", heading="Thân bài 2 – **quan điểm của tôi**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**On the other hand**, I would argue that **the bulk of the responsibility lies with** governments and large companies. In many countries, factories, offices and shopping centres **consume considerably more energy than** households, so even small improvements in these sectors **make a far bigger difference**.",
              "**Moreover**, only governments have the power to **set efficiency standards** for buildings and appliances. Without such rules, individual efforts, **however well-intentioned**, will **only go so far**."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Discuss both views",
       items=[
        dict(t="The bulk of the responsibility lies with …", d="phần lớn trách nhiệm thuộc về …"),
        dict(t="consume considerably more energy than …", d="tiêu thụ nhiều năng lượng hơn đáng kể so với …"),
        dict(t="make a far bigger difference", d="tạo ra khác biệt lớn hơn nhiều"),
        dict(t="set efficiency standards for …", d="đặt tiêu chuẩn sử dụng năng lượng hiệu quả cho …"),
        dict(t="however well-intentioned, … will only go so far", d="dù xuất phát từ ý tốt, … cũng chỉ có tác dụng đến một mức nào đó"),
       ]),
 ],
 caption="""💡 BÀI MẪU WRITING TASK 2: TIẾT KIỆM NĂNG LƯỢNG – TRÁCH NHIỆM CỦA AI?

Đề (tự soạn): Some people believe that individuals should be responsible for reducing energy consumption, while others argue that this is mainly the job of governments and large companies. Discuss both views and give your own opinion.

Cách xử lý dạng Discuss both views:
• Mở bài: giới thiệu 2 quan điểm + nêu rõ ý kiến của bạn
• Body 1: quan điểm bạn KHÔNG chọn (vẫn phải giải thích công bằng)
• Body 2: quan điểm bạn ủng hộ – lý do mạnh hơn, ví dụ cụ thể hơn
• Kết bài: nhắc lại quan điểm

Điểm hay của đoạn mẫu:
• Câu chủ đề nêu thẳng quan điểm: “the bulk of the responsibility lies with…”
• Có so sánh để chứng minh: factories, offices… consume considerably more energy than households
• Câu kết đoạn có nhượng bộ khéo: individual efforts, however well-intentioned, will only go so far

⚠️ Lỗi hay gặp: viết Body 1 thật hời hợt (1–2 câu) chỉ để “cho có”. Đề yêu cầu bàn CẢ HAI quan điểm, nên quan điểm bạn không chọn vẫn cần lý do và ví dụ rõ ràng.

👉 Thử viết câu chủ đề cho Body 1 (vai trò của cá nhân) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 1:
“Those who emphasise personal responsibility argue that small changes add up. If millions of households switched off unused appliances and used fans instead of air conditioners, the total savings would be considerable. Such habits are also likely to be passed on to the next generation.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 15/05 – Bài mẫu Writing Task 2: học thêm ----------------
post("2027-05-15", "bai-mau-task2-hoc-them", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree/Disagree: trẻ em đi học thêm quá nhiều",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🎒",
       title="Học thêm kín lịch:\n**tốt hay hại cho trẻ?**\nbài mẫu Task 2",
       sub="Dạng Agree / Disagree – đề tự soạn, mở bài nêu rõ quan điểm và thân bài mẫu.",
       tags=["Writing Task 2", "Childhood"]),
  dict(type="text", heading="Đề bài & mở bài", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Many parents enrol their children in extra classes after school and at weekends. Some people think this does more harm than good. To what extent do you agree or disagree?__",
              "**Mở bài mẫu:** In many countries, including Vietnam, it is common for children to **attend extra classes** after school. **I largely agree that** this practice **is counterproductive**, as it **eats into the time children need for** rest and play."]),
  dict(type="text", heading="Thân bài 1 – **lý do chính**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**The most serious problem is** exhaustion. A child who studies from early morning until late in the evening **has little energy left for** independent thinking, so extra lessons often **yield diminishing returns**.",
              "**Furthermore**, childhood is a time to develop social skills through play. Children who spend every weekend in a classroom **miss out on** these experiences, which are **just as essential as** good grades."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Agree / Disagree",
       items=[
        dict(t="I largely agree that …", d="nêu quan điểm rõ nhưng có chừng mực"),
        dict(t="eat into (the time for …)", d="lấn sang, “ăn” mất (thời gian dành cho …)"),
        dict(t="have little energy left for …", d="còn rất ít sức cho …"),
        dict(t="yield diminishing returns", d="càng làm nhiều càng kém hiệu quả"),
        dict(t="miss out on (experiences)", d="bỏ lỡ (trải nghiệm)"),
       ]),
 ],
 caption="""🎒 BÀI MẪU WRITING TASK 2: HỌC THÊM KÍN LỊCH – TỐT HAY HẠI?

Đề (tự soạn): Many parents enrol their children in extra classes after school and at weekends. Some people think this does more harm than good. To what extent do you agree or disagree?

Cách xử lý dạng “To what extent do you agree or disagree?”:
• Mở bài: nêu RÕ mức độ đồng ý (I largely agree / I completely disagree…)
• Body 1: lý do mạnh nhất cho quan điểm của bạn
• Body 2: lý do thứ hai, hoặc nhượng bộ một phần rồi phản bác
• Kết bài: nhắc lại quan điểm – không đổi ý giữa chừng

Điểm hay của đoạn mẫu:
• Mở bài không chép đề: “does more harm than good” → “is counterproductive”
• Mỗi lý do đều có giải thích: học từ sáng đến tối → không còn sức để tự suy nghĩ
• Cụm từ đắt: eat into the time children need, yield diminishing returns, miss out on

⚠️ Lỗi hay gặp: viết “I agree and disagree” ở mở bài → giám khảo không biết quan điểm của bạn là gì.

👉 Bạn đồng ý hay không đồng ý với đề này? Comment 1 câu nêu quan điểm bằng tiếng Anh nhé!""",
 comment="""💡 Gợi ý Body 2 (nhượng bộ rồi phản bác):
“Of course, extra lessons can benefit children who are falling behind in a particular subject. Even so, one or two targeted sessions a week are usually enough, and anything more risks turning learning into a chore.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 16/05 – Thử thách collocation Climate change ----------------
post("2027-05-16", "thu-thach-collocation-climate-change", "quiz", "ink",
 "Thử thách 8 câu: chọn collocation Band 8 chủ đề Climate change",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu collocation\n**Climate change**\nđúng được mấy câu?",
       sub="Chủ đề quen, nhưng chọn đúng từ đi kèm mới là thứ phân biệt Band 6.5 và Band 8.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **tự nhiên nhất**",
       qs=[dict(q="The effects of climate change are already being ______ around the world.", opts=["felt", "sensed", "touched"]),
           dict(q="Climate change will have ______ consequences for farming.", opts=["far-going", "far-reaching", "long-reaching"]),
           dict(q="Parts of the region are suffering from a ______ drought.", opts=["heavy", "thick", "severe"]),
           dict(q="Farmers have had to ______ to a warmer, drier climate.", opts=["adapt", "suit", "fit"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="Fossil fuels ______ for the largest share of global emissions.", opts=["take", "make", "account"]),
           dict(q="Many experts warn that the world is not ______ track to meet its climate targets.", opts=["in", "on", "at"]),
           dict(q="Governments need to take ______ action before it is too late.", opts=["decisive", "decided", "deciding"]),
           dict(q="Rising temperatures are ______ the melting of glaciers.", opts=["accelerating", "hurrying", "rushing"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 collocation đáng lưu",
       cols=["Từ", "Đi với"],
       rows=[["far-reaching", "consequences / effects / changes"],
             ["severe", "drought / weather / damage"],
             ["adapt to", "a warmer climate / new conditions"],
             ["on track to", "meet a target / reach a goal"],
             ["take decisive", "action"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU COLLOCATION CHỦ ĐỀ CLIMATE CHANGE

Climate change là chủ đề ai cũng “có ý”, nhưng để lên Band 7.5–8, bạn cần dùng từ ĐI ĐÚNG CỤM. “Far-going consequences” hay “a heavy drought” nghe có vẻ hợp lý – nhưng người bản xứ không nói vậy.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 collocation đáng lưu:
• far-reaching consequences – hệ quả sâu rộng
• a severe drought – đợt hạn hán nghiêm trọng
• adapt to a warmer climate – thích nghi với khí hậu nóng hơn
• (not) on track to meet a target – (chưa) đúng hướng để đạt mục tiêu
• take decisive action – hành động quyết liệt

💡 Mẹo: “heavy” đi với rain, traffic, smoker; “severe” đi với drought, damage, weather. Học tính từ kèm danh từ đi cùng, đừng học riêng lẻ.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. A – the effects are being felt
2. B – far-reaching consequences
3. C – a severe drought
4. A – adapt to
5. C – account for
6. B – on track to
7. A – take decisive action
8. A – accelerate the melting of""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 17/05 – Ngữ pháp: comma splice ----------------
post("2027-05-17", "loi-comma-splice-dau-phay", "grammar", "navy",
 "Lỗi comma splice: nối hai câu bằng dấu phẩy và 4 cách sửa",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="✏️",
       title="Một dấu phẩy\n**nối 2 câu**\nsai từ gốc!",
       sub="Lỗi comma splice – rất hay gặp ở bài band 5. 4 cách sửa đơn giản, dùng được ngay.",
       tags=["Writing", "Ví dụ ❌ → ✅"]),
  dict(type="compare", pill="① DẤU CHẤM  •  ② AND / BUT / SO",
       heading="Hai câu hoàn chỉnh **không** nối bằng dấu phẩy",
       rows=[
        dict(label="① Tách thành 2 câu bằng dấu chấm",
             bad="It rained heavily all night, the streets were flooded in the morning.",
             good="It rained heavily all night**. The** streets were flooded in the morning.",
             note="Mỗi bên dấu phẩy đều có chủ ngữ + động từ → đó là 2 câu."),
        dict(label="② Thêm and / but / so sau dấu phẩy",
             bad="My hometown is hot in summer, I usually stay indoors at noon.",
             good="My hometown is hot in summer**, so** I usually stay indoors at noon.",
             note="Dấu phẩy + and / but / so / or thì nối được 2 câu."),
       ]),
  dict(type="compare", pill="③ BECAUSE / WHEN / ALTHOUGH  •  ④ DẤU ;",
       heading="Hai cách giúp câu **liền mạch hơn**",
       rows=[
        dict(label="③ Biến một câu thành mệnh đề phụ",
             bad="The weather was very cold, many people stayed at home.",
             good="**Because** the weather was very cold, many people stayed at home.",
             note="Mệnh đề because / when / although đứng đầu câu → có dấu phẩy sau nó."),
        dict(label="④ Dấu chấm phẩy (;) khi 2 ý rất gần nhau",
             bad="Summer is my favourite season, I can go swimming every day.",
             good="Summer is my favourite season**;** I can go swimming every day.",
             note="Dấu ; đứng ở vị trí của dấu chấm. Dùng vừa phải, đừng lạm dụng."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Câu nào **đúng**, câu nào **sai**?",
       instr="Ghi Đ (đúng) hoặc S (sai – lỗi comma splice).",
       qs=["I love rainy days, they make me feel relaxed.",
           "I love rainy days because they make me feel relaxed.",
           "The bus was late, so I missed the first lesson.",
           "My sister likes summer, I prefer winter."],
       cta="Comment Đ/S cho 4 câu – đáp án & cách sửa ở bình luận đầu tiên!"),
 ],
 caption="""✏️ MỘT DẤU PHẨY NỐI 2 CÂU – LỖI “COMMA SPLICE” AI CŨNG TỪNG MẮC

Trong tiếng Việt, ta hay nối các ý bằng dấu phẩy: “Trời mưa to, đường ngập hết.” Nhưng trong tiếng Anh, hai câu hoàn chỉnh (đều có chủ ngữ + động từ) KHÔNG được nối chỉ bằng dấu phẩy.

❌ It rained heavily all night, the streets were flooded.

4 cách sửa:
① Tách thành 2 câu bằng dấu chấm
② Dấu phẩy + and / but / so
③ Biến một vế thành mệnh đề phụ: Because…, When…, Although…
④ Dùng dấu chấm phẩy (;) khi 2 ý rất gần nhau

💡 Mẹo tự kiểm tra: thấy dấu phẩy, hãy nhìn 2 bên. Nếu bên nào cũng có thể đứng một mình thành câu → bạn cần sửa.

⚠️ Lỗi này kéo điểm Grammatical Range & Accuracy xuống và khiến câu văn khó theo dõi.

👉 Làm 4 câu ở ảnh cuối rồi comment Đ/S nhé. Lưu bài lại để soát bài viết tiếp theo!""",
 comment="""✅ ĐÁP ÁN
1. S → I love rainy days because they make me feel relaxed. (hoặc tách 2 câu)
2. Đ
3. Đ (dấu phẩy + so)
4. S → My sister likes summer, but I prefer winter.""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 18/05 – Từ vựng: Energy ----------------
post("2027-05-18", "tu-vung-energy-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Energy Band 7: nguồn năng lượng và dùng điện hiệu quả",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="⚡",
       title="Chủ đề **Energy**\n6 cụm từ Band 7\nngoài “save energy”",
       sub="Collocation + câu ví dụ – nói được về nguồn năng lượng lẫn cách dùng hiệu quả.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="**Nguồn** năng lượng", items=[
       dict(w="phase out", pos="(phr v)", vi="loại bỏ dần (theo lộ trình)",
            col=["phase out fossil fuels", "phase out coal power"],
            ex="Many countries plan to **phase out** coal power over the next few decades."),
       dict(w="harness", pos="(v)", vi="khai thác, tận dụng (sức gió, nắng…)",
            col=["harness solar power", "harness the wind"],
            ex="Vietnam's long coastline is well suited to **harnessing wind power**."),
       dict(w="energy security", pos="(n)", vi="an ninh năng lượng",
            col=["ensure energy security"],
            ex="Producing more electricity at home helps a country **ensure energy security**."),
  ]),
  dict(type="vocab", heading="Dùng năng lượng **hiệu quả**", items=[
       dict(w="energy-efficient", pos="(adj)", vi="tiết kiệm năng lượng",
            col=["energy-efficient appliances", "energy-efficient buildings"],
            ex="**Energy-efficient appliances** cost more at first but save money over time."),
       dict(w="peak demand", pos="(n)", vi="nhu cầu (điện) giờ cao điểm",
            col=["at times of peak demand"],
            ex="Power cuts are more likely **at times of peak demand** in summer."),
       dict(w="a power shortage", pos="(n)", vi="tình trạng thiếu điện",
            col=["face a power shortage"],
            ex="Factories may have to cut production when the country **faces a power shortage**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="phase out • harness • energy-efficient • peak demand",
       qs=["In some countries, electricity costs more at times of ______.",
           "LED bulbs are far more ______ than traditional light bulbs.",
           "Coastal regions can ______ the wind to generate electricity.",
           "The government plans to ______ coal power stations by 2050."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⚡ CHỦ ĐỀ ENERGY: 6 CỤM TỪ BAND 7 NGOÀI “SAVE ENERGY”

Energy hay xuất hiện trong Writing Task 2 (năng lượng tái tạo, tiết kiệm điện) và cả Task 1 (biểu đồ nguồn điện). Đây là 6 cụm từ dùng được ngay:

Nguồn năng lượng:
• phase out coal power / fossil fuels – loại bỏ dần
• harness solar power / the wind – khai thác sức nắng, sức gió
• ensure energy security – đảm bảo an ninh năng lượng

Dùng năng lượng hiệu quả:
• energy-efficient appliances – thiết bị tiết kiệm điện
• at times of peak demand – vào giờ cao điểm
• face a power shortage – đối mặt tình trạng thiếu điện

⚠️ Lỗi hay gặp: viết “use energy efficiency” → đúng là “use energy efficiently” (trạng từ) hoặc “improve energy efficiency” (danh từ).

💡 Mẹo: “harness” rất hợp với sức mạnh tự nhiên (the sun, the wind, solar power) – đừng dùng “harness electricity”.

👉 Lưu bài lại và làm 4 câu ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. peak demand
2. energy-efficient
3. harness
4. phase out""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 19/05 – Lỗi sai: cặp từ dễ nhầm chủ đề Energy & Technology ----------------
post("2027-05-19", "loi-electric-electronic-technique", "mistake", "lemon",
 "4 cặp từ dễ nhầm chủ đề Energy & Technology: electric/electronic, technique/technology…",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="🔌",
       title="electric hay\n**electronic**?\n4 cặp từ dễ nhầm",
       sub="Chủ đề Energy & Technology – những cặp từ “na ná” khiến câu sai nghĩa dù đúng ngữ pháp.",
       tags=["Writing Task 2", "Speaking"]),
  dict(type="compare", heading="Điện & **thiết bị**",
       rows=[
        dict(label="① electric (chạy bằng điện) ≠ electronic (điện tử)",
             bad="Most teenagers own at least one electric device, such as a phone or a tablet.",
             good="Most teenagers own at least one **electronic device**, such as a phone or a tablet.",
             note="electric car, electric fan • electronic device, e-waste"),
        dict(label="② electricity (danh từ) ≠ electric (tính từ)",
             bad="Electric prices have risen sharply this year.",
             good="**Electricity prices** have risen sharply this year.",
             note="electricity bill, electricity prices, electricity supply"),
       ]),
  dict(type="compare", heading="Công nghệ & **hiệu quả**",
       rows=[
        dict(label="③ technology (công nghệ) ≠ technique (cách làm, kỹ thuật)",
             bad="Good breathing technology can help you stay calm in exams.",
             good="Good breathing **techniques** can help you stay calm in exams.",
             note="technique: revision / breathing technique • technology: máy móc, ứng dụng"),
        dict(label="④ effective (đạt kết quả) ≠ efficient (ít hao phí)",
             bad="LED bulbs are more effective than old bulbs because they use less electricity.",
             good="LED bulbs are more **efficient** than old bulbs because they use less electricity.",
             note="efficient = ít tốn năng lượng / thời gian • effective = giải quyết được vấn đề"),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Từ nào – đi với gì?",
       cols=["Từ", "Hay đi với"],
       rows=[["electric", "car, fan, bike, guitar"],
             ["electronic", "device, waste, music"],
             ["electricity", "bill, prices, supply"],
             ["technique", "revision / breathing / teaching technique"],
             ["efficient / effective", "energy-efficient • an effective solution"]],
       tip="“Hiệu quả” trong tiếng Việt ứng với 2 từ: effective (đạt mục tiêu) và efficient (ít lãng phí)."),
 ],
 caption="""🔌 ELECTRIC HAY ELECTRONIC? 4 CẶP TỪ DỄ NHẦM CHỦ ĐỀ ENERGY & TECHNOLOGY

Những cặp từ “na ná” này khiến câu sai nghĩa dù ngữ pháp hoàn toàn đúng – và giám khảo sẽ trừ điểm Lexical Resource.

4 cặp cần nhớ:
① electric (chạy bằng điện: electric car, electric fan) ≠ electronic (điện tử: electronic devices, e-waste)
② electricity là DANH TỪ → electricity prices, electricity bill (không nói “electric prices”)
③ technology (công nghệ) ≠ technique (cách làm): revision techniques, breathing techniques
④ efficient (ít hao phí: energy-efficient) ≠ effective (đạt mục tiêu: an effective solution)

⚠️ Bẫy lớn nhất là cặp ④: tiếng Việt chỉ có một từ “hiệu quả”. Hãy tự hỏi: đang nói “làm được việc” (effective) hay “ít tốn kém, ít lãng phí” (efficient)?

💡 Một biện pháp có thể effective (giảm được ô nhiễm) nhưng không efficient (quá tốn kém) – dùng cả hai trong một câu là dấu hiệu Band 7+.

👉 Lưu bài lại và soát bài Writing gần nhất của bạn nhé!""",
 comment="""💡 Thử sức nhanh: chọn từ đúng
a) The new metro line is very (efficient / effective) – it uses half the energy of buses.
b) Our (electric / electricity) bill doubled in June.
c) She used a clever (technique / technology) to remember new words.
→ a) efficient  b) electricity  c) technique""",
 tags="#LoiSaiIELTS #TuVungIELTS"),

# ---------------- T5 20/05 – Bài mẫu Speaking Part 1: Weather ----------------
post("2027-05-20", "speaking-part1-weather-seasons", "speaking", "grape",
 "Bài mẫu Speaking Part 1: Weather & Seasons",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="☀️",
       title="Part 1:\n**Weather & Seasons**\ntrả lời tự nhiên",
       sub="4 câu hỏi Part 1 hay gặp đầu mùa hè + trả lời mẫu, tô sẵn cụm từ đáng học.",
       tags=["Speaking Part 1", "Weather"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: What's the weather like in your hometown?__",
              "It's tropical, so it's **hot and humid** for most of the year. In summer, temperatures **regularly climb above** 35 degrees, and we often get **sudden downpours** in the afternoon.",
              "__Q: Which season do you like best?__",
              "Definitely autumn. The air is **crisp and cool**, and there's a lovely smell of flowers in the evenings. It's **the perfect weather for** a walk around the lake."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Does the weather affect your mood?__",
              "Quite a lot, actually. **Gloomy, overcast days** make me feel a bit sluggish, whereas a bright, sunny morning **brightens my day** straight away.",
              "__Q: Has the weather in your country changed in recent years?__",
              "I think so. Summers seem to be **getting hotter and longer**, and storms are **less predictable** than they used to be. My grandparents say they never experienced heat like this when they were young."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho chủ đề Weather & Seasons",
       items=[
        dict(t="hot and humid", d="nóng ẩm"),
        dict(t="a sudden downpour", d="cơn mưa rào bất chợt"),
        dict(t="(the air is) crisp and cool", d="(không khí) mát mẻ, trong lành"),
        dict(t="gloomy, overcast days", d="những ngày u ám, nhiều mây"),
        dict(t="brighten sb's day", d="khiến ai thấy vui, tươi tỉnh hơn"),
       ]),
 ],
 caption="""☀️ BÀI MẪU SPEAKING PART 1: WEATHER & SEASONS

Hè đến rồi – và Weather / Seasons là chủ đề Part 1 rất quen thuộc. Nhưng nhiều bạn chỉ trả lời được “It's very hot” rồi… hết ý.

4 câu hỏi mẫu:
• What's the weather like in your hometown?
• Which season do you like best?
• Does the weather affect your mood?
• Has the weather in your country changed in recent years?

Công thức trả lời Part 1: trả lời thẳng → 1 chi tiết cụ thể (nhiệt độ, mùi, cảm giác) → 1 lý do hoặc ví dụ. 2–3 câu là đủ.

Cụm từ đáng “mượn”: hot and humid • a sudden downpour • crisp and cool • gloomy, overcast days • brighten my day • the perfect weather for…

⚠️ Lỗi hay gặp: “The weather is very hot, I don't like.” → “It's very hot, and I don't like it.” (thiếu “it” và nối 2 câu bằng dấu phẩy).

👉 Bạn thích mùa nào nhất? Trả lời 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Gợi ý luyện tập: trả lời câu “Do you prefer hot weather or cold weather?” và dùng ít nhất 2 cụm trong bài (ví dụ: hot and humid, brighten my day, the perfect weather for…).""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T6 21/05 – Cách làm Reading Matching Features ----------------
post("2027-05-21", "reading-matching-features-ai", "skill", "sky",
 "Reading Matching Features: nối nhận định với nhà nghiên cứu (chủ đề AI)",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🔎",
       title="Reading:\n**Matching Features**\nai nói điều gì?",
       sub="Dạng nối nhận định với nhà nghiên cứu – 4 bước + bài luyện ngắn chủ đề AI.",
       tags=["Reading", "AI"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Khoanh TÊN người trong bài trước", d="tên viết hoa dễ thấy – đánh dấu mọi chỗ mỗi người được nhắc tới"),
        dict(t="Gạch từ khoá trong từng nhận định", d="chú ý từ chỉ mức độ: may, only, mainly, all…"),
        dict(t="Đọc kỹ quanh mỗi tên, so với từng nhận định", d="nhận định thường không theo thứ tự trong bài"),
        dict(t="Loại ý “gần đúng”", d="cùng chủ đề nhưng khác mức độ hoặc khác quan điểm → không chọn"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn văn ngắn", fs=26, label="📖 READING (tự viết)",
       paras=["**Dr Helen Park** believes that AI tools will mainly take over repetitive tasks, leaving humans free to focus on creative work.",
              "**Professor Liam Ortega** is less optimistic. He warns that, without proper regulation, AI systems could reinforce existing inequalities. However, he admits that AI has already improved the early detection of some diseases.",
              "**Dr Amira Hassan** argues that the real challenge is educational: schools must teach students to question the answers AI gives them."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Which researcher…",
       instr="A Park • B Ortega • C Hassan. NB: một người có thể dùng nhiều lần.",
       qs=["mentions a medical benefit of AI",
           "says young people need to learn to judge AI's output critically",
           "predicts that AI will free people from routine work",
           "suggests that AI might make society less fair"],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔎 READING MATCHING FEATURES: AI NÓI ĐIỀU GÌ?

Dạng bài nối nhận định với tên người (nhà nghiên cứu, chuyên gia…) thường xuất hiện trong những bài đọc có nhiều quan điểm khác nhau. Khó ở chỗ: mỗi người có thể được nhắc ở nhiều đoạn, và ý kiến của họ luôn được PARAPHRASE.

4 bước:
1️⃣ Khoanh tên người trong bài trước – tên viết hoa nên tìm rất nhanh
2️⃣ Gạch từ khoá trong từng nhận định, chú ý từ chỉ mức độ
3️⃣ Đọc kỹ quanh mỗi tên, so với từng nhận định
4️⃣ Loại ý “gần đúng”: cùng chủ đề nhưng khác mức độ hoặc khác quan điểm

⚠️ Bẫy lớn nhất: một người có thể nói cả ý tích cực lẫn tiêu cực. Trong bài luyện, Professor Ortega “less optimistic” nhưng vẫn “admits” một lợi ích của AI – đọc lướt rất dễ bỏ sót.

💡 Ví dụ paraphrase: “a medical benefit” = “improved the early detection of some diseases”; “make society less fair” = “reinforce existing inequalities”.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. B (a medical benefit = improved the early detection of some diseases)
2. C (judge AI's output critically = question the answers AI gives them)
3. A (free people from routine work = take over repetitive tasks, leaving humans free…)
4. B (make society less fair = reinforce existing inequalities)""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T7 22/05 – Bài mẫu Task 1 Line graph: nguồn điện ----------------
post("2027-05-22", "task1-line-nguon-dien", "task1", "sky",
 "Bài mẫu Writing Task 1 Line graph: tỉ lệ điện từ than, điện mặt trời và điện gió",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="📈",
       title="Line graph:\n**Than, nắng và gió**\nviết thế nào?",
       sub="Biểu đồ minh hoạ + bài mẫu dễ hiểu + cụm từ mô tả xu hướng cơ bản.",
       tags=["Writing Task 1", "Line graph"]),
  dict(type="chart", heading="Đề bài", kind="line",
       title="Share of electricity generated from three sources in a country, 2000–2025",
       labels=["2000", "2005", "2010", "2015", "2020", "2025"],
       series=[dict(name="Coal", vals=[60, 58, 55, 50, 42, 35]),
               dict(name="Solar", vals=[0, 1, 3, 8, 15, 22]),
               dict(name="Wind", vals=[2, 3, 5, 7, 10, 14])],
       unit="%", max=80, source="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo"),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, the share of electricity generated from coal **declined steadily**, while the figures for solar and wind power **both grew**. **However**, coal **remained the largest source throughout the period**.",
              "In 2000, coal **produced 60% of** the country's electricity. This figure **dropped gradually** to 50% in 2015 and then **fell more sharply** to 35% in 2025."]),
  dict(type="list", pill="📌 CỤM TỪ CƠ BẢN", heading="Dùng lại cho mọi line graph",
       items=[
        dict(t="the share of electricity generated from …", d="tỉ lệ điện được sản xuất từ …"),
        dict(t="produce X% of …", d="tạo ra X% …"),
        dict(t="drop gradually / fall more sharply", d="giảm từ từ / giảm mạnh hơn"),
        dict(t="remain the largest source throughout the period", d="vẫn là nguồn lớn nhất trong suốt giai đoạn"),
        dict(t="Năm trong quá khứ → thì quá khứ đơn", d="dropped, fell, grew – không dùng thì hiện tại"),
       ]),
 ],
 caption="""📈 BÀI MẪU WRITING TASK 1 – LINE GRAPH: ĐIỆN TỪ THAN, NẮNG VÀ GIÓ

Đề: Biểu đồ đường thể hiện tỉ lệ điện được sản xuất từ than, năng lượng mặt trời và gió ở một quốc gia từ 2000 đến 2025. (Số liệu minh hoạ)

Cách viết overview: nêu XU HƯỚNG CHUNG + điểm nổi bật, không đưa số liệu.
→ Than giảm đều; điện mặt trời và điện gió đều tăng; nhưng than vẫn là nguồn lớn nhất.

Body 1: chọn đường nổi bật nhất (coal), nêu điểm đầu – điểm giữa – điểm cuối, kèm tốc độ thay đổi (gradually → more sharply).

⚠️ Lỗi hay gặp: viết “Coal decreased from 60% to 35%”. Thứ giảm là TỈ LỆ điện từ than, không phải “than”. Viết: “The share of electricity generated from coal fell from 60% to 35%.”

Cụm từ dùng lại được:
• the share of electricity generated from …
• produce X% of …
• drop gradually / fall more sharply
• remain the largest source throughout the period

👉 Thử viết Body 2 (Solar và Wind) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“Meanwhile, solar power grew from almost nothing in 2000 to 22% in 2025, the biggest increase of the three sources. Wind power also rose steadily, from 2% to 14% over the same period.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 23/05 – Thử thách paraphrase Social media ----------------
post("2027-05-23", "thu-thach-paraphrase-social-media", "quiz", "ink",
 "Thử thách 8 câu: chọn paraphrase đúng chủ đề Social media",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu paraphrase\nchủ đề **Social media**\nbạn đúng mấy câu?",
       sub="Cùng một ý, nói theo cách khác – kỹ năng “ăn điểm” ở cả Reading lẫn Writing.",
       tags=["Reading", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn cách nói **cùng nghĩa**",
       qs=[dict(q="post content regularly", opts=["post content from time to time", "post content on a regular basis", "post content carefully"]),
           dict(q="share personal information online", opts=["protect personal details", "give away personal details", "update personal details"]),
           dict(q="a sharp rise in screen time", opts=["a dramatic increase in time spent on devices", "a slight increase in device use", "a sudden drop in screen time"]),
           dict(q="invade users' privacy", opts=["protect users' personal data", "intrude on users' private lives", "share users' opinions"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="people who use social media a lot", opts=["heavy users", "hard users", "thick users"]),
           dict(q="advertisers target young people", opts=["aim products at them", "avoid them", "employ them"]),
           dict(q="the negative effects on mental health", opts=["benefits for mental health", "harmful impact on psychological well-being", "influence of mental health"]),
           dict(q="users can express themselves freely", opts=["users can use it for free", "users express their thanks", "users enjoy freedom of expression"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 PARAPHRASE NHANH", heading="5 cặp hay gặp trong đề",
       cols=["Cách nói thường", "Paraphrase"],
       rows=[["regularly", "on a regular basis"],
             ["share personal information", "give away personal details"],
             ["invade privacy", "intrude on sb's private life"],
             ["use … a lot", "heavy users of …"],
             ["target young people", "aim products at young people"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU PARAPHRASE CHỦ ĐỀ SOCIAL MEDIA

Social media là chủ đề cực quen trong cả Reading lẫn Writing Task 2. Và ở cả hai kỹ năng, PARAPHRASE là chìa khoá:
• Reading: câu hỏi và bài đọc gần như không bao giờ dùng y hệt từ của nhau
• Writing: mở bài cần viết lại đề bằng từ của chính bạn

Luật chơi: chọn cách diễn đạt GIỮ NGUYÊN NGHĨA (A / B / C), rồi comment số câu bạn làm đúng nhé!

5 cặp paraphrase hay gặp:
• regularly → on a regular basis
• share personal information → give away personal details
• invade privacy → intrude on sb's private life
• people who use social media a lot → heavy social media users
• advertisers target young people → aim their products at young people

⚠️ Bẫy: “give away” ở đây là để lộ, tiết lộ (thông tin) – không phải “cho đi, tặng”. Và người dùng nhiều là “heavy users”, không nói “strong users” hay “thick users”.

👉 Lưu bài lại để ôn khi luyện Reading!""",
 comment="""✅ ĐÁP ÁN
1. B – post content on a regular basis
2. B – give away personal details
3. A – a dramatic increase in time spent on devices
4. B – intrude on users' private lives
5. A – heavy (social media) users
6. A – aim their products at young people
7. B – the harmful impact on psychological well-being
8. C – users enjoy freedom of expression""",
 tags="#IELTSReading #TuVungIELTS"),

# ---------------- T2 24/05 – Ngữ pháp: cấu trúc song song ----------------
post("2027-05-24", "cau-truc-song-song-parallelism", "grammar", "navy",
 "Cấu trúc song song (parallelism): 4 quy tắc giúp câu Writing gọn và chuẩn",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="📏",
       title="Liệt kê lộn xộn?\n**Cấu trúc song song**\ncho câu Band 7",
       sub="Parallelism – các vế nối bằng and / or / but phải CÙNG DẠNG. 4 quy tắc + bài tập.",
       tags=["Writing Task 2", "Speaking"]),
  dict(type="compare", pill="① LIỆT KÊ  •  ② NOT ONLY … BUT ALSO",
       heading="Các vế nối nhau phải **cùng dạng**",
       rows=[
        dict(label="① Liệt kê bằng and / or: cùng loại từ",
             bad="Good parents are patient, caring and they listen to their children.",
             good="Good parents are patient, caring and **willing to listen**.",
             note="3 tính từ / 3 V-ing / 3 cụm danh từ – đừng trộn tính từ với mệnh đề."),
        dict(label="② not only … but also: hai vế cùng cấu trúc",
             bad="Playing outdoors not only keeps children fit but also their social skills.",
             good="Playing outdoors not only **keeps children fit** but also **improves their social skills**.",
             note="Sau not only là động từ → sau but also cũng phải là động từ."),
       ]),
  dict(type="compare", pill="③ SO SÁNH  •  ④ CHUỖI TO V",
       heading="Hai bẫy **tinh tế** hơn",
       rows=[
        dict(label="③ So sánh: vế sau phải tương ứng vế trước",
             bad="Reading to children is more useful than to let them watch cartoons.",
             good="Reading to children is more useful than **letting them watch** cartoons.",
             note="V-ing … than V-ing; to V … than to V."),
        dict(label="④ Không trộn to V và V-ing trong một chuỗi",
             bad="Parents should encourage children to read, to draw and playing sports.",
             good="Parents should encourage children to read, draw and **play sports**.",
             note="Sau “to” đầu tiên có thể lược “to” ở các vế sau: to read, draw and play."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Sửa vế bị “lệch dạng”",
       instr="Mỗi câu có 1 vế không song song – viết lại vế đó.",
       qs=["My parents taught me to be honest, respectful and working hard.",
           "Children learn best by playing, exploring and to ask questions.",
           "Raising children is both rewarding and it is exhausting.",
           "Spending time with grandparents is better than to stay at home alone."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""📏 LIỆT KÊ LỘN XỘN? CẤU TRÚC SONG SONG CHO CÂU BAND 7

Khi nối các ý bằng and / or / but, not only … but also, hay so sánh với than…, các vế phải CÙNG DẠNG ngữ pháp. Đây gọi là parallelism – dấu hiệu của câu viết chắc tay.

4 quy tắc:
① Liệt kê: cùng loại từ
→ patient, caring and willing to listen
② not only … but also: hai vế cùng cấu trúc
→ not only keeps children fit but also improves their social skills
③ So sánh: V-ing … than V-ing
→ Reading to children is more useful than letting them watch cartoons.
④ Chuỗi to V: không chen V-ing vào giữa
→ to read, draw and play sports

💡 Mẹo tự kiểm tra: gạch dưới từng vế sau and / or / than, đọc riêng từng vế với phần đầu câu. Vế nào đọc lên “lệch” là vế cần sửa.

⚠️ Lỗi song song không làm câu khó hiểu, nhưng khiến câu “gập ghềnh” – giám khảo dễ nhận ra bạn chưa kiểm soát tốt câu dài.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. …honest, respectful and hard-working.
2. …by playing, exploring and asking questions.
3. Raising children is both rewarding and exhausting.
4. …is better than staying at home alone.""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 25/05 – Từ vựng: Social media ----------------
post("2027-05-25", "tu-vung-social-media-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Social media Band 7: lợi ích và tác hại",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="💬",
       title="Chủ đề **Social media**\n6 cụm từ Band 7\nngoài “waste time”",
       sub="Collocation + ví dụ Task 2 – nói được cả lợi ích lẫn tác hại của mạng xã hội.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="**Lợi ích**", items=[
       dict(w="amplify", pos="(v)", vi="khuếch đại, giúp (tiếng nói) lan rộng hơn",
            col=["amplify the voices of …"],
            ex="Social media can **amplify the voices of** people who are often ignored."),
       dict(w="crowdfunding", pos="(n)", vi="gây quỹ cộng đồng (qua mạng)",
            col=["a crowdfunding campaign"],
            ex="**A crowdfunding campaign** on Facebook raised money for flood victims."),
       dict(w="a sense of community", pos="(n)", vi="tinh thần cộng đồng, cảm giác gắn kết",
            col=["build a sense of community"],
            ex="Online groups can **build a sense of community** among people with rare illnesses."),
  ]),
  dict(type="vocab", heading="**Tác hại**", items=[
       dict(w="echo chamber", pos="(n)", vi="“buồng vang” – chỉ nghe những ý kiến giống mình",
            col=["trapped in an echo chamber"],
            ex="Algorithms can trap users in **echo chambers**, where they only see views they agree with."),
       dict(w="social comparison", pos="(n)", vi="việc so sánh bản thân với người khác",
            col=["constant social comparison"],
            ex="**Constant social comparison** can damage teenagers' self-esteem."),
       dict(w="curated", pos="(adj)", vi="được chọn lọc, “sắp đặt” kỹ",
            col=["a carefully curated image"],
            ex="Many influencers share **a carefully curated version** of their lives."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="amplify • echo chamber • curated • crowdfunding",
       qs=["Holiday photos online often show a ______ picture of reality.",
           "The students used ______ to pay for a new school library.",
           "If you only follow people who think like you, you may end up in an ______.",
           "Hashtags can ______ the voices of young activists."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💬 CHỦ ĐỀ SOCIAL MEDIA: 6 CỤM TỪ BAND 7 NGOÀI “WASTE TIME”

Viết về mạng xã hội mà chỉ có “waste time”, “bad for health”, “connect with friends” thì rất khó vượt band 6. Thử 6 cụm từ cụ thể hơn:

Lợi ích:
• amplify the voices of … – giúp tiếng nói của … lan rộng hơn
• a crowdfunding campaign – chiến dịch gây quỹ cộng đồng qua mạng
• build a sense of community – tạo tinh thần gắn kết cộng đồng

Tác hại:
• trapped in an echo chamber – mắc kẹt trong “buồng vang”, chỉ thấy ý kiến giống mình
• constant social comparison – liên tục so sánh mình với người khác
• a carefully curated image – hình ảnh được chọn lọc, sắp đặt kỹ

💡 Mẹo Task 2: dùng “echo chamber” kèm giải thích ngắn (“where they only see views they agree with”) – vừa thể hiện từ vựng, vừa giúp ý rõ ràng.

⚠️ “Social media” thường đi với động từ số ít trong văn viết hiện đại: Social media HAS changed…

👉 Lưu bài lại và làm 4 câu ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. curated
2. crowdfunding
3. echo chamber
4. amplify""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 26/05 – Writing Task 2: viết câu chủ đề (topic sentence) ----------------
post("2027-05-26", "writing-task2-cau-chu-de-topic-sentence", "skill", "sky",
 "Writing Task 2: viết câu chủ đề (topic sentence) rõ ý, đúng phạm vi (ví dụ AI trong y tế)",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🧠",
       title="Task 2:\n**câu chủ đề**\nviết sao cho “trúng”?",
       sub="4 nguyên tắc viết topic sentence cho mỗi thân bài – ví dụ chủ đề AI trong y tế.",
       tags=["Writing Task 2", "Coherence & Cohesion"]),
  dict(type="list", pill="🧭 4 NGUYÊN TẮC", heading="Một đoạn – một câu chủ đề",
       items=[
        dict(t="Đặt ở ĐẦU đoạn", d="người đọc biết ngay cả đoạn sẽ chứng minh điều gì"),
        dict(t="Nêu một Ý, không chỉ nêu chủ đề", d="“AI in hospitals” là chủ đề; “AI can speed up diagnosis” mới là ý"),
        dict(t="Không quá rộng, không quá hẹp", d="ví dụ, số liệu để dành cho các câu sau"),
        dict(t="Khớp với quan điểm ở mở bài", d="đọc riêng các câu chủ đề phải thấy được cả lập luận"),
       ]),
  dict(type="compare", pill="❌ CHƯA TRÚNG → ✅ TRÚNG", heading="Ví dụ: AI trong **bệnh viện**",
       rows=[
        dict(label="Chỉ nêu chủ đề, chưa có ý",
             bad="Firstly, I will talk about AI in hospitals.",
             good="Firstly, AI can help doctors **detect some diseases at a much earlier stage**.",
             note="Câu sau đó mới giải thích vì sao và đưa ví dụ."),
        dict(label="Quá hẹp – nhét luôn ví dụ vào câu chủ đề",
             bad="Another point is that a robot in one hospital can talk to patients.",
             good="**Another key benefit is that** AI chatbots can answer patients' routine questions **at any time of day**.",
             note="“Robot ở một bệnh viện” là ví dụ – đưa xuống câu thứ 2–3."),
       ]),
  dict(type="list", pill="⚠️ BẪY CẦN TRÁNH", heading="3 lỗi hay gặp + thử thách",
       items=[
        dict(t="Mở đoạn bằng câu hỏi tu từ", d="“Is AI good for hospitals?” → giám khảo chưa biết ý của bạn"),
        dict(t="Hai câu chủ đề nói cùng một ý", d="“AI is fast” và “AI saves time” → thực chất là một"),
        dict(t="Câu chủ đề một đằng, đoạn văn một nẻo", d="viết xong đoạn, đọc lại câu đầu để soát"),
        dict(t="Thử: viết câu chủ đề cho đoạn nói về HẠN CHẾ của AI trong y tế", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🧠 WRITING TASK 2: VIẾT CÂU CHỦ ĐỀ (TOPIC SENTENCE) SAO CHO “TRÚNG”?

Câu chủ đề là câu đầu tiên của mỗi thân bài – nó cho giám khảo biết cả đoạn sẽ chứng minh điều gì. Viết câu chủ đề rõ ràng là cách nhanh nhất để bài viết mạch lạc hơn (tiêu chí Coherence & Cohesion).

4 nguyên tắc:
1️⃣ Đặt ở ĐẦU đoạn
2️⃣ Nêu một Ý, không chỉ nêu chủ đề
❌ Firstly, I will talk about AI in hospitals.
✅ Firstly, AI can help doctors detect some diseases at a much earlier stage.
3️⃣ Không quá rộng, không quá hẹp – ví dụ, số liệu để dành cho các câu sau
4️⃣ Khớp với quan điểm ở mở bài

💡 Mẹo tự kiểm tra: chép riêng mở bài + các câu chủ đề ra một chỗ. Nếu đọc lên đã thấy đủ lập luận của cả bài → bạn viết đúng.

⚠️ Lỗi hay gặp: mở đoạn bằng câu hỏi tu từ (“Is AI good for hospitals?”). Câu hỏi không phải là một ý – hãy nói thẳng ý của bạn.

👉 Thử viết câu chủ đề cho đoạn nói về HẠN CHẾ của AI trong y tế và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề:
“On the other hand, relying too heavily on AI could make doctors less likely to question its recommendations.”
→ Nêu rõ MỘT ý (bác sĩ dễ tin máy), chưa đưa ví dụ; câu sau sẽ giải thích vì sao và đưa tình huống cụ thể.""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 27/05 – Cụm từ: nắng nóng, điều hoà, tiền điện ----------------
post("2027-05-27", "cum-tu-dieu-hoa-tien-dien-mua-he", "phrase", "grape",
 "6 cụm từ đơn giản nói về nắng nóng, điều hoà và tiền điện mùa hè",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🥵",
       title="Mùa hè nắng nóng:\n**điều hoà & tiền điện**\nnói sao cho đúng?",
       sub="6 cụm từ dễ dùng khi kể về thói quen dùng điện mùa hè trong Speaking Part 1.",
       tags=["Speaking Part 1", "Energy"]),
  dict(type="vocab", heading="Khi trời **nóng**", items=[
       dict(w="put the air conditioner on", pos="(phrase)", vi="bật điều hoà",
            col=["leave the air conditioner on"],
            ex="When it's 38 degrees, I **put the air conditioner on** as soon as I get home."),
       dict(w="set (sth) to … degrees", pos="(phrase)", vi="để (điều hoà) ở … độ",
            col=["set the air conditioner to 26 degrees"],
            ex="My dad always **sets the air conditioner to 26 degrees** to save electricity."),
       dict(w="a power cut", pos="(n)", vi="sự cố mất điện",
            col=["have a power cut"],
            ex="We **had a power cut** last night, so the whole street sat outside to keep cool."),
  ]),
  dict(type="vocab", heading="Khi muốn **tiết kiệm điện**", items=[
       dict(w="the electricity bill", pos="(n)", vi="hoá đơn tiền điện",
            col=["a high electricity bill"],
            ex="**Our electricity bill** almost doubles in summer."),
       dict(w="unplug", pos="(v)", vi="rút phích cắm",
            col=["unplug the charger", "unplug appliances"],
            ex="I always **unplug** my phone charger when I'm not using it."),
       dict(w="on standby", pos="(phrase)", vi="ở chế độ chờ",
            col=["leave the TV on standby"],
            ex="Leaving the TV **on standby** still uses a little electricity."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="power cut • electricity bill • unplug • on standby",
       qs=["There was a ______ during the storm, so we used candles.",
           "Don't leave your laptop ______ all night – turn it off.",
           "Please ______ the iron after you finish using it.",
           "Our ______ was very high last month because of the heat."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🥵 MÙA HÈ NẮNG NÓNG: NÓI VỀ ĐIỀU HOÀ & TIỀN ĐIỆN BẰNG TIẾNG ANH

Speaking Part 1 có thể hỏi: “Do you like summer?”, “How do you keep cool in hot weather?”, “Do you try to save electricity?”. Đây là 6 cụm từ đơn giản giúp bạn kể cụ thể:

Khi trời nóng:
• put the air conditioner on – bật điều hoà
• set the air conditioner to 26 degrees – để điều hoà ở 26 độ
• have a power cut – bị mất điện

Khi muốn tiết kiệm điện:
• the electricity bill – hoá đơn tiền điện
• unplug the charger – rút phích sạc
• leave the TV on standby – để TV ở chế độ chờ

⚠️ Lỗi hay gặp: “open the air conditioner” (dịch từ “mở điều hoà”) → nói “turn on / put on the air conditioner”. Tương tự: “close the light” → “turn off the light”.

💡 Mẹo Part 1: trả lời + 1 thói quen cụ thể. “Yes, I try to. For example, I always unplug my charger when I'm not using it.”

👉 Nhà bạn để điều hoà bao nhiêu độ? Trả lời 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. power cut
2. on standby
3. unplug
4. electricity bill""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 28/05 – Bài mẫu Writing Task 2: làm influencer ----------------
post("2027-05-28", "bai-mau-task2-uoc-mo-influencer", "writing", "cream",
 "Bài mẫu Writing Task 2 Positive/Negative: giới trẻ muốn trở thành influencer",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🎥",
       title="Ước mơ làm influencer:\n**tích cực hay tiêu cực?**\nbài mẫu Task 2",
       sub="Dạng Positive / Negative development – đề tự soạn, mở bài và đoạn thân bài mẫu.",
       tags=["Writing Task 2", "Social media"]),
  dict(type="text", heading="Đề bài & mở bài", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Nowadays, a growing number of young people say they would like to become social media influencers rather than follow traditional careers. Is this a positive or negative development?__",
              "**Mở bài mẫu:** Becoming an online content creator has turned into **a dream job for many teenagers**. Although this career path **offers genuine opportunities**, I believe the trend is **largely negative**, as few aspiring influencers ever **earn a stable income**."]),
  dict(type="text", heading="Thân bài – **mặt tiêu cực**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**The main concern is** financial insecurity. Only **a small minority of** content creators **earn enough to live on**, and their income **depends heavily on** algorithms that can change overnight.",
              "**What is more**, young people who **pin all their hopes on** online fame may neglect their studies, leaving them with **few fallback options** if their channel **fails to take off**."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Positive / Negative",
       items=[
        dict(t="a small minority of …", d="một số ít trong số …"),
        dict(t="earn enough to live on", d="kiếm đủ sống"),
        dict(t="pin all one's hopes on …", d="đặt hết hy vọng vào …"),
        dict(t="a fallback option", d="phương án dự phòng"),
        dict(t="take off", d="thành công, “cất cánh” (kênh, sự nghiệp)"),
       ]),
 ],
 caption="""🎥 BÀI MẪU WRITING TASK 2: ƯỚC MƠ LÀM INFLUENCER – TÍCH CỰC HAY TIÊU CỰC?

Đề (tự soạn): Nowadays, a growing number of young people say they would like to become social media influencers rather than follow traditional careers. Is this a positive or negative development?

Cách xử lý dạng Positive / Negative development:
• Mở bài: paraphrase đề + nêu RÕ quan điểm (largely negative)
• Body 1: thừa nhận mặt tích cực (học được kỹ năng quay dựng, marketing…)
• Body 2: mặt tiêu cực – lý do bạn chọn phe này
• Kết bài: khẳng định lại quan điểm

Điểm hay của đoạn mẫu:
• Câu chủ đề ngắn, rõ: “The main concern is financial insecurity.”
• Có giải thích cơ chế: thu nhập phụ thuộc thuật toán có thể thay đổi “overnight”
• Cụm từ đắt: a small minority of, pin all their hopes on, few fallback options

⚠️ Lỗi hay gặp: viết “influencer is a bad job” → quá tuyệt đối. Hãy nói có chừng mực: “largely negative”, “may neglect”, “few … ever…”.

👉 Thử viết câu chủ đề cho Body 1 (mặt tích cực) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“To be fair, creating content can teach young people valuable skills such as video editing, marketing and public speaking, all of which are useful in many other careers.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 29/05 – Bài mẫu Writing Task 2: dùng AI làm bài tập ----------------
post("2027-05-29", "bai-mau-task2-ai-lam-bai-tap", "writing", "cream",
 "Bài mẫu Writing Task 2 Advantages/Disadvantages: học sinh dùng AI để làm bài tập",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="💻",
       title="Dùng AI làm bài tập:\n**lợi hay hại?**\nbài mẫu Task 2",
       sub="Dạng Advantages / Disadvantages – đề tự soạn, dàn ý và đoạn thân bài mẫu.",
       tags=["Writing Task 2", "AI"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__More and more students are using AI chatbots to help them with their homework. What are the advantages and disadvantages of this trend?__",
              "**Body 1 – Lợi ích:** giải thích kiến thức khó ngay lập tức; như “gia sư” miễn phí cho học sinh không có điều kiện học thêm.",
              "**Body 2 – Hạn chế:** dễ chép nguyên câu trả lời; thông tin đôi khi sai nhưng nghe rất thuyết phục."]),
  dict(type="text", heading="Thân bài 1 – **Lợi ích**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**On the positive side**, AI chatbots can **explain difficult concepts on demand**. A student stuck on a maths problem at midnight no longer has to wait for the next lesson; they can **get step-by-step guidance** instantly.",
              "**This is particularly valuable for** families who cannot afford private tutors, as it **gives students from poorer families a fairer chance** to keep up."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Advantages / Disadvantages",
       items=[
        dict(t="On the positive side, …", d="mở đoạn nêu lợi ích"),
        dict(t="explain … on demand", d="giải thích ngay khi cần"),
        dict(t="get step-by-step guidance", d="được hướng dẫn từng bước"),
        dict(t="This is particularly valuable for …", d="điều này đặc biệt có ích cho …"),
        dict(t="give sb a fairer chance", d="cho ai cơ hội công bằng hơn"),
       ]),
 ],
 caption="""💻 BÀI MẪU WRITING TASK 2: HỌC SINH DÙNG AI LÀM BÀI TẬP – LỢI HAY HẠI?

Đề (tự soạn): More and more students are using AI chatbots to help them with their homework. What are the advantages and disadvantages of this trend?

Cách xử lý dạng Advantages / Disadvantages (không hỏi ý kiến):
• Mở bài: paraphrase đề + nói bài viết sẽ bàn cả lợi ích và hạn chế
• Body 1: lợi ích – 1–2 ý, có giải thích và ví dụ
• Body 2: hạn chế – 1–2 ý, có giải thích và ví dụ
• Kết bài: tóm tắt hai mặt

Điểm hay của đoạn mẫu:
• Ví dụ rất đời: học sinh bí bài Toán lúc nửa đêm
• Mở rộng ý sang khía cạnh xã hội: giúp học sinh không có điều kiện học thêm
• Cụm từ đắt: on demand, step-by-step guidance, give … a fairer chance

⚠️ Lỗi hay gặp: đề chỉ hỏi “What are the advantages and disadvantages?” mà bài lại dành cả đoạn tranh luận lợi hơn hay hại hơn. Hãy bàn đủ CẢ HAI mặt, cân đối.

👉 Thử viết Body 2 (hạn chế) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“On the downside, some students simply copy the chatbot's answers without trying to understand them. Moreover, AI tools sometimes produce information that sounds convincing but is factually wrong, and younger students may not be able to spot these errors.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 30/05 – Thử thách word form ----------------
post("2027-05-30", "thu-thach-word-form-energy-ai", "quiz", "ink",
 "Thử thách 8 câu: chọn dạng từ đúng (word form) chủ đề Energy & AI",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu word form\nchủ đề **Energy & AI**\nchọn đúng mấy câu?",
       sub="Đúng từ nhưng sai DẠNG từ – lỗi rất phổ biến ở bài Writing band 5.5–6.",
       tags=["Writing", "Speaking"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn **dạng từ** đúng",
       qs=[dict(q="Solar panels have become far more ______ in recent years.", opts=["afford", "affordable", "affordability"]),
           dict(q="Many people are worried about the ______ of jobs to robots.", opts=["lose", "lost", "loss"]),
           dict(q="This new air conditioner uses electricity very ______.", opts=["efficient", "efficiency", "efficiently"]),
           dict(q="Governments should invest more in ______ energy.", opts=["renew", "renewable", "renewal"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="AI has made huge ______ in medical research.", opts=["advance", "advances", "advanced"]),
           dict(q="The ______ of fossil fuels is a major cause of air pollution.", opts=["burn", "burnt", "burning"]),
           dict(q="Some people feel ______ about the rapid growth of AI.", opts=["anxious", "anxiety", "anxiously"]),
           dict(q="We need to reduce our ______ on coal.", opts=["dependent", "depend", "dependence"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 NHẬN DIỆN NHANH", heading="Vị trí nào – dạng từ nào?",
       cols=["Vị trí", "Dạng từ"],
       rows=[["sau the / a / our / huge …", "danh từ: loss, dependence, advances"],
             ["sau become / feel / be", "tính từ: affordable, anxious"],
             ["trước danh từ", "tính từ: renewable energy"],
             ["bổ nghĩa cho động từ", "trạng từ: uses … efficiently"]],
       tip="Đuôi gợi ý: -able, -ous → tính từ; -ence, -ity → danh từ; -ly → trạng từ."),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU WORD FORM CHỦ ĐỀ ENERGY & AI

Bạn biết nghĩa từ “depend”, “efficient”, “afford”… nhưng có chọn đúng DẠNG từ khi đặt vào câu không? Sai word form là lỗi rất phổ biến ở bài Writing band 5.5–6, ảnh hưởng cả Lexical Resource lẫn Grammatical Accuracy.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

Mẹo chọn dạng từ theo VỊ TRÍ:
• Sau the / a / our / huge … → danh từ (the loss of jobs, our dependence on coal)
• Sau become / feel / be → tính từ (become affordable, feel anxious)
• Trước danh từ → tính từ (renewable energy)
• Bổ nghĩa cho động từ → trạng từ (use electricity efficiently)

⚠️ Bẫy câu 5: “huge” đứng trước danh từ số nhiều “advances”. Nếu muốn dùng số ít, phải có mạo từ: “a huge advance”.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. B – affordable
2. C – loss
3. C – efficiently
4. B – renewable
5. B – advances
6. C – burning
7. A – anxious
8. C – dependence""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 31/05 – Ngữ pháp: wish / if only ----------------
post("2027-05-31", "wish-if-only-nang-cao", "grammar", "navy",
 "wish / if only nâng cao: tiếc nuối hiện tại, quá khứ và phàn nàn với would",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="💭",
       title="I wish I knew…\n**hay had known?**\nwish & if only",
       sub="Ba tầng nghĩa của wish / if only + bẫy “wish + would” mà band 6.5 vẫn dùng sai.",
       tags=["Speaking Part 2 & 3", "Writing"]),
  dict(type="compare", pill="① HIỆN TẠI  •  ② QUÁ KHỨ",
       heading="Lùi **một thì** so với thực tế",
       rows=[
        dict(label="① Tiếc điều ở hiện tại → wish + quá khứ đơn",
             bad="I wish I can spend more time with my parents.",
             good="I wish I **could spend** more time with my parents.",
             note="Thực tế: bây giờ không thể → lùi về could / were / had."),
        dict(label="② Tiếc điều đã xảy ra → wish + quá khứ hoàn thành",
             bad="I wish I listened to my teachers when I was at school.",
             good="I wish I **had listened** to my teachers when I was at school.",
             note="Mốc quá khứ (when I was…) → had + V3."),
       ]),
  dict(type="compare", pill="③ WISH + WOULD  •  ④ IF ONLY",
       heading="Hai điểm **band 6.5 vẫn sai**",
       rows=[
        dict(label="③ wish + would = mong NGƯỜI KHÁC thay đổi hành động",
             bad="I wish I would be taller.",
             good="I wish I **were** taller.",
             note="Không dùng wish + would cho chính mình hay cho trạng thái. Đúng: I wish my neighbours would turn the music down."),
        dict(label="④ If only = wish nhưng cảm xúc mạnh hơn",
             bad="If only I have known about the scholarship earlier!",
             good="If only I **had known** about the scholarship earlier!",
             note="Văn trang trọng dùng were cho mọi ngôi: If only I were…"),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia động từ trong ngoặc",
       instr="wish / if only + thì nào?",
       qs=["I wish my little brother ______ (stop) using my laptop without asking.",
           "If only we ______ (not sell) our old house – prices have doubled since then.",
           "Many adults wish they ______ (can) go back to their childhood.",
           "She wishes she ______ (choose) a different major three years ago."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💭 “I WISH I KNEW” HAY “I WISH I HAD KNOWN”? – WISH & IF ONLY NÂNG CAO

Wish / if only cực hợp với Speaking Part 2 (kể một điều hối tiếc, một kỹ năng muốn học…) và Part 3. Nhưng ngay cả bạn band 6.5 vẫn hay nhầm thì.

Nguyên tắc chung: LÙI MỘT THÌ so với thực tế.
① Tiếc ở hiện tại → wish + quá khứ đơn
→ I wish I could spend more time with my parents.
② Tiếc ở quá khứ → wish + quá khứ hoàn thành
→ I wish I had listened to my teachers.
③ wish + would → mong NGƯỜI KHÁC thay đổi hành động (thường là phàn nàn)
→ I wish my neighbours would turn the music down.
④ If only → giống wish nhưng cảm xúc mạnh hơn
→ If only I had known about the scholarship earlier!

⚠️ Bẫy lớn nhất: “I wish I would…” – không dùng would cho chính mình. Muốn nói về khả năng của bản thân → I wish I could…

💡 Văn trang trọng dùng “were” cho mọi ngôi: I wish I were…; trong văn nói, “I wish I was…” vẫn rất phổ biến.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. would stop (phàn nàn về hành động của người khác)
2. hadn't sold (tiếc điều đã xảy ra)
3. could (tiếc điều không thể ở hiện tại)
4. had chosen (mốc quá khứ: three years ago)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 01/06 – Từ vựng: Weather & Climate change ----------------
post("2027-06-01", "tu-vung-weather-climate-co-ban", "vocab", "mint",
 "6 từ vựng cơ bản chủ đề Weather & Climate change dùng cho Speaking và Writing",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🌦️",
       title="Chủ đề **Thời tiết**\n& biến đổi khí hậu\n6 từ dùng đúng",
       sub="Từ vựng cơ bản cho Speaking Part 1 và Writing – kèm collocation và câu ví dụ.",
       tags=["Speaking Part 1", "Writing Task 2"]),
  dict(type="vocab", heading="Thời tiết **cực đoan**", items=[
       dict(w="heatwave", pos="(n)", vi="đợt nắng nóng",
            col=["during a heatwave"],
            ex="Older people should stay indoors **during a heatwave**."),
       dict(w="typhoon", pos="(n)", vi="bão lớn (vùng Tây Thái Bình Dương)",
            col=["a typhoon hits …"],
            ex="**A typhoon hit** the central coast last October."),
       dict(w="drought", pos="(n)", vi="hạn hán",
            col=["suffer from drought"],
            ex="Farmers in the Mekong Delta often **suffer from drought** in the dry season."),
  ]),
  dict(type="vocab", heading="**Biến đổi khí hậu**", items=[
       dict(w="global warming", pos="(n)", vi="sự nóng lên toàn cầu",
            col=["the effects of global warming"],
            ex="**Global warming** is causing sea levels to rise."),
       dict(w="greenhouse gases", pos="(n)", vi="khí nhà kính",
            col=["produce greenhouse gases"],
            ex="Cars and factories **produce greenhouse gases**."),
       dict(w="extreme weather", pos="(n)", vi="thời tiết cực đoan",
            col=["extreme weather events"],
            ex="**Extreme weather events** are becoming more common."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ phù hợp",
       instr="heatwave • typhoon • greenhouse gases • global warming",
       qs=["The ______ brought strong winds and heavy rain to the coast.",
           "Burning coal releases ______ into the air.",
           "During the ______, the temperature reached 40°C.",
           "Melting ice is one effect of ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🌦️ CHỦ ĐỀ THỜI TIẾT & BIẾN ĐỔI KHÍ HẬU: 6 TỪ CƠ BẢN PHẢI DÙNG ĐÚNG

Đầu tháng 6, nắng nóng bắt đầu gay gắt – đúng lúc ôn lại nhóm từ về thời tiết. Chủ đề này xuất hiện ở cả Speaking Part 1 (weather) lẫn Writing Task 2 (environment, climate change).

Thời tiết cực đoan:
• heatwave – đợt nắng nóng (during a heatwave)
• typhoon – bão lớn (a typhoon hits…)
• drought – hạn hán (suffer from drought)

Biến đổi khí hậu:
• global warming – sự nóng lên toàn cầu
• greenhouse gases – khí nhà kính
• extreme weather events – các hiện tượng thời tiết cực đoan

⚠️ Lỗi hay gặp: nhầm “climate” và “weather”. Weather là thời tiết từng ngày (The weather is hot today); climate là khí hậu – kiểu thời tiết lâu dài của một vùng (Vietnam has a tropical climate).

💡 Mẹo: học từ kèm động từ đi cùng – a typhoon HITS, farmers SUFFER FROM drought, factories PRODUCE greenhouse gases.

👉 Lưu bài lại và làm 4 câu ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. typhoon
2. greenhouse gases
3. heatwave
4. global warming""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 02/06 – Nâng band câu: AI ----------------
post("2027-06-02", "nang-band-cau-tri-tue-nhan-tao", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề AI từ 5.5 lên 7",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🦾",
       title="Cùng một ý về AI\nBand 5.5 → **Band 7**\nkhác nhau ở đâu?",
       sub="Chủ đề Artificial Intelligence – Writing Task 2. Xem từng bậc để biết mình đang ở đâu.",
       tags=["Writing Task 2", "AI"]),
  dict(type="ladder", heading="Ý 1: AI có thể **lấy mất việc làm**",
       steps=[
        dict(band="5.5", text="AI can take many jobs of people in the future.", why="“jobs of people” không tự nhiên"),
        dict(band="6.0", text="AI may replace many workers, especially in factories and offices.", why="đúng, rõ nhưng còn chung chung"),
        dict(band="7.0", text="AI **is likely to** replace workers in **routine, repetitive roles** such as data entry, **forcing many of them to retrain** for new careers.", why="cụ thể loại việc + nêu hệ quả bằng V-ing"),
       ]),
  dict(type="ladder", heading="Ý 2: Nên dạy học sinh **dùng AI đúng cách**",
       steps=[
        dict(band="5.5", text="Schools should teach students how to use AI good.", why="good → well; “đúng cách” là gì?"),
        dict(band="6.0", text="Schools should teach students to use AI tools responsibly.", why="đúng, nhưng chưa nói dạy cái gì"),
        dict(band="7.0", text="**Rather than banning** AI tools, schools should teach students **to check** AI answers **and to treat them as** a starting point, **not a substitute for** their own thinking.", why="đối lập (Rather than…) + nói rõ dạy gì"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước từ 5.5 lên 7",
       items=[
        dict(t="Sửa cụm không tự nhiên trước", d="jobs of people → workers; use AI good → use AI well"),
        dict(t="Nói rõ AI tác động đến AI, việc GÌ", d="many jobs → workers in routine, repetitive roles"),
        dict(t="Thêm hệ quả hoặc vế đối lập", d="…, forcing many of them to retrain / Rather than banning…"),
        dict(t="Thử: nâng câu “AI makes our life more easy.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🦾 CÙNG MỘT Ý VỀ AI: BAND 5.5 VÀ BAND 7 KHÁC NHAU Ở ĐÂU?

AI là chủ đề Task 2 ngày càng hay gặp. Ý thì ai cũng có (“AI lấy mất việc làm”, “nên dạy học sinh dùng AI”) – khác biệt nằm ở CÁCH VIẾT.

3 bước nâng câu:

1️⃣ Sửa cụm không tự nhiên trước
“jobs of people” → “workers”; “use AI good” → “use AI well”

2️⃣ Nói rõ AI tác động đến AI, việc GÌ
“many jobs” → “workers in routine, repetitive roles such as data entry”

3️⃣ Thêm hệ quả hoặc vế đối lập
“…, forcing many of them to retrain for new careers”
“Rather than banning AI tools, schools should…”

💡 Câu Band 7 ở ý 2 còn dùng cấu trúc song song: to check … and to treat them as … – gọn và rõ.

⚠️ Đừng viết “AI will destroy all jobs” – quá tuyệt đối. Dùng “is likely to”, “may” để lập luận có chừng mực.

✍️ Thử thách: nâng câu “AI makes our life more easy.” lên Band 7 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 7:
“AI-powered apps have made many everyday tasks, from translating menus to planning travel routes, far quicker and more convenient.”
→ Sửa “more easy” → “easier” (hoặc thay bằng quicker and more convenient) + thêm ví dụ cụ thể (from … to …).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 03/06 – Bài mẫu Speaking Part 3: Childhood & Parenting ----------------
post("2027-06-03", "speaking-part3-childhood-parenting", "speaking", "grape",
 "Bài mẫu Speaking Part 3: Childhood & Parenting",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🧸",
       title="Part 3:\n**Childhood & Parenting**\ntrả lời có chiều sâu",
       sub="4 câu hỏi Part 3 sau dịp 1/6 + trả lời mẫu Band 7, tô sẵn cụm từ đáng học.",
       tags=["Speaking Part 3", "Childhood"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Is childhood today happier than it was in the past?__",
              "**In some ways, yes.** Kids today have far more toys and learning resources. **That said**, they have less freedom – my parents spent whole afternoons **roaming around** the village, whereas many children now are rarely allowed out alone.",
              "__Q: Should parents choose their children's hobbies?__",
              "**It depends on the child.** Parents can introduce kids to different activities, but forcing a child to play the piano for years **can easily kill their interest** in music."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Why do some parents put so much pressure on their children?__",
              "**Largely out of love and anxiety**, I think. In a competitive society, parents fear their children will **lag behind their peers**, so they push them hard, often without realising how stressful it is.",
              "__Q: What skills should children learn outside school?__",
              "Practical life skills, **first and foremost** – cooking, managing money, looking after themselves. They make **the transition to adulthood** much smoother."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho Part 3 nhiều chủ đề",
       items=[
        dict(t="In some ways, yes. That said, …", d="đồng ý một phần rồi bổ sung ý ngược lại"),
        dict(t="roam around (the village)", d="rong chơi, đi khắp nơi"),
        dict(t="kill sb's interest in sth", d="làm ai mất hết hứng thú với …"),
        dict(t="lag behind one's peers", d="tụt lại sau bạn bè cùng trang lứa"),
        dict(t="the transition to adulthood", d="giai đoạn bước sang tuổi trưởng thành"),
       ]),
 ],
 caption="""🧸 BÀI MẪU SPEAKING PART 3: CHILDHOOD & PARENTING

Vừa qua 1/6 – Quốc tế Thiếu nhi, cùng luyện một chủ đề Part 3 rất hay gặp: tuổi thơ và cách nuôi dạy con.

4 câu hỏi mẫu:
• Is childhood today happier than it was in the past?
• Should parents choose their children's hobbies?
• Why do some parents put so much pressure on their children?
• What skills should children learn outside school?

Điểm khác của Part 3 so với Part 1: cần trả lời có CHIỀU SÂU – nêu quan điểm, giải thích, có thể so sánh xưa và nay.

Cách mở câu “ăn điểm” trong bài mẫu:
• In some ways, yes. That said, … – đồng ý một phần
• It depends on the child. – tuỳ từng trường hợp (nhớ nói rõ tuỳ vào gì)
• Largely out of … – phần lớn là vì …
• … first and foremost – trước hết là …

⚠️ Lỗi hay gặp: trả lời Part 3 bằng câu chuyện cá nhân quá dài. Ví dụ cá nhân chỉ nên 1 câu, phần còn lại là ý khái quát.

👉 Theo bạn, tuổi thơ ngày nay có hạnh phúc hơn ngày xưa không? Trả lời 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Gợi ý luyện tập: trả lời câu “Do you think children today grow up too fast?” và dùng ít nhất 2 cụm trong bài (ví dụ: In some ways, yes. That said, … / lag behind their peers / the transition to adulthood).""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T6 04/06 – Speaking Part 1: câu hỏi “How often…?” ----------------
post("2027-06-04", "speaking-part1-cau-hoi-how-often", "skill", "sky",
 "Speaking Part 1: trả lời câu hỏi “How often…?” cụ thể và tự nhiên (chủ đề mạng xã hội)",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="⏰",
       title="Part 1:\n**“How often…?”**\nđừng chỉ nói “often”",
       sub="4 bước trả lời câu hỏi tần suất cụ thể, tự nhiên – ví dụ chủ đề mạng xã hội.",
       tags=["Speaking Part 1", "Social media"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Trả lời gọn trong 3–4 câu",
       items=[
        dict(t="Nói tần suất CỤ THỂ", d="every evening / a couple of times a week / hardly ever"),
        dict(t="Thêm lúc nào, ở đâu", d="first thing in the morning / mostly on the bus to school"),
        dict(t="Nêu lý do", d="It's my main way of … / mainly because …"),
        dict(t="(Thêm nếu muốn) một thay đổi gần đây", d="That said, I've recently started …"),
       ]),
  dict(type="text", heading="Ví dụ trả lời", fs=26, label="🎙️ How often do you use social media?",
       paras=["**Probably more than I should, to be honest!** I check Instagram **first thing in the morning** and then **on and off** throughout the day, mostly on the bus to school.",
              "It's **my main way of keeping up with** what my friends are doing.",
              "**That said**, during exam season I've started leaving my phone in another room while I study, and it's **made a real difference**."]),
  dict(type="list", pill="⚠️ BẪY CẦN TRÁNH", heading="3 lỗi hay gặp + thử thách",
       items=[
        dict(t="Chỉ nói “often” hoặc “sometimes”", d="thêm con số hoặc thời điểm cụ thể cho câu trả lời có hình ảnh"),
        dict(t="Viết / nói “I use it everyday.”", d="→ every day (2 từ). “everyday” là tính từ: my everyday routine"),
        dict(t="Trả lời một câu rồi dừng", d="Part 1 nên có 2–4 câu: tần suất + chi tiết + lý do"),
        dict(t="Thử: “How often do you take photos?”", d="Comment câu trả lời theo 4 bước!"),
       ]),
 ],
 caption="""⏰ SPEAKING PART 1: “HOW OFTEN…?” – ĐỪNG CHỈ NÓI “OFTEN”

“How often do you use social media?”, “How often do you go out with friends?”… Câu hỏi tần suất rất hay gặp trong Part 1, nhưng nhiều bạn chỉ trả lời “Very often” hoặc “Sometimes” rồi dừng.

4 bước:
1️⃣ Nói tần suất CỤ THỂ: every evening, a couple of times a week, hardly ever
2️⃣ Thêm lúc nào, ở đâu: first thing in the morning, mostly on the bus to school
3️⃣ Nêu lý do: It's my main way of keeping up with…
4️⃣ (Nếu muốn) một thay đổi gần đây: That said, I've recently started…

Cụm tần suất tự nhiên: first thing in the morning • on and off (lúc có lúc không, rải rác) • a couple of times a week • hardly ever • once in a while

⚠️ Lỗi chính tả hay gặp: “everyday” (tính từ: my everyday routine) ≠ “every day” (trạng ngữ: I use it every day).

💡 Câu trả lời mẫu chỉ 4 câu nhưng đủ chi tiết – không cần dài như Part 3.

👉 Thử trả lời câu “How often do you take photos?” theo 4 bước và comment bên dưới nhé!""",
 comment="""💡 Gợi ý trả lời: “Almost every day, actually. I mostly take photos of food or funny things I see on the way to school. It's a quick way to remember small moments. That said, I hardly ever print them – they just stay on my phone.”""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T7 05/06 – Bài mẫu Task 1 Map: trường học ----------------
post("2027-06-05", "task1-map-truong-hoc-2010-nay", "task1", "sky",
 "Bài mẫu Writing Task 1 Map: một trường trung học năm 2010 và hiện nay",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🗺️",
       title="Maps:\n**Trường học**\n2010 vs hiện nay",
       sub="Viết overview & mô tả thay đổi như Band 8 – kèm cụm từ “mở rộng, di dời, nâng cấp”.",
       tags=["Writing Task 1", "Map"]),
  dict(type="table", pill="ĐỀ BÀI – 2 MAPS", heading="A secondary school in 2010 and today",
       cols=["Location", "2010", "Today"],
       rows=[["South", "grass football pitch", "artificial pitch + running track"],
             ["East", "car park", "two-storey science block"],
             ["North", "vegetable garden", "car park (moved here)"],
             ["West", "small canteen", "canteen extended, library above"],
             ["Entrance", "one gate (main road)", "+ second gate (side street)"]],
       tip="Bản đồ minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, the school **has been considerably expanded**, with new teaching facilities added and the sports area upgraded, **while** its vegetable garden **has disappeared**.",
              "**The most noticeable change** is on the eastern side, where the car park **has been replaced by** a two-storey science block. **As a result**, parking **has been relocated to** the north of the site, on land **previously occupied by** a vegetable garden."]),
  dict(type="list", pill="📌 CỤM TỪ BAND 8 CHO MAP", heading="Mô tả thay đổi tự nhiên",
       items=[
        dict(t="be considerably expanded", d="được mở rộng đáng kể"),
        dict(t="The most noticeable change is …", d="thay đổi dễ thấy nhất là …"),
        dict(t="be relocated to …", d="được di dời đến …"),
        dict(t="land previously occupied by …", d="khu đất trước đây là …"),
        dict(t="be upgraded to / be extended", d="được nâng cấp thành / được nới rộng"),
       ]),
 ],
 caption="""🗺️ BÀI MẪU WRITING TASK 1 – MAPS: MỘT TRƯỜNG TRUNG HỌC 2010 VS HIỆN NAY

Đề: Hai bản đồ thể hiện một trường trung học năm 2010 và hiện nay. (Bản đồ minh hoạ – các thay đổi được tóm tắt ở bảng trong ảnh 2)

Cách viết overview cho map: nêu THAY ĐỔI LỚN NHẤT về tổng thể, không liệt kê từng chi tiết.
→ Trường được mở rộng: thêm khu học tập, nâng cấp khu thể thao, nhưng mất vườn rau.

Body 1: bắt đầu bằng thay đổi dễ thấy nhất (phía đông) rồi nối sang thay đổi liên quan (bãi đỗ xe chuyển lên phía bắc).

⚠️ Lỗi hay gặp: dùng chủ động cho công trình – “The car park built a science block.” Viết bị động: “The car park has been replaced by a science block.”

💡 Thì: năm 2010 → quá khứ đơn; “today” → hiện tại hoàn thành (has been expanded, has been relocated).

Cụm từ Band 8:
• be considerably expanded
• The most noticeable change is …
• be relocated to …
• land previously occupied by …

👉 Thử viết Body 2 (sân bóng, căng tin, cổng trường) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“In the south, the grass football pitch has been upgraded to an artificial pitch surrounded by a running track. The canteen on the western side has also been extended, with a library built above it. Finally, a second gate has been added on the side street, giving the school two entrances instead of one.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 06/06 – Thử thách sửa lỗi kể về tuổi thơ ----------------
post("2027-06-06", "thu-thach-sua-loi-ke-tuoi-tho", "quiz", "ink",
 "Thử thách 8 câu: sửa lỗi cơ bản khi kể về tuổi thơ",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu – 8 lỗi\nkể về **tuổi thơ**\nsửa được mấy câu?",
       sub="Lỗi band 5 hay gặp khi kể chuyện quá khứ: thì, dạng từ, số thứ tự… Mỗi câu 1 lỗi.",
       tags=["Speaking Part 1 & 2", "Childhood"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Mỗi câu có **1 lỗi**",
       qs=["When I was a child, I live in a small village.",
           "My grandmother looked after me when my parents are at work.",
           "My favourite toy was a red bicycle that my dad gave me on my eight birthday.",
           "We often played football after school, it was so much fun."]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["I remember to climb trees with my cousins every summer.",
           "There was no Internet, so we spent most of time outdoors.",
           "My parents didn't allowed me to watch TV on school nights.",
           "I miss my childhood because life was more easy then."],
       cta="Comment số câu bạn sửa đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="5 điều nhớ khi kể chuyện quá khứ",
       cols=["Trường hợp", "Nhớ"],
       rows=[["Kể chuyện đã qua", "động từ quá khứ: lived, were"],
             ["didn't + …", "V nguyên mẫu: didn't allow"],
             ["remember + V-ing", "nhớ lại việc ĐÃ làm"],
             ["Số thứ tự", "eighth, ninth, twelfth"],
             ["Tính từ ngắn", "easy → easier (không “more easy”)"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU KỂ VỀ TUỔI THƠ – MỖI CÂU 1 LỖI

Tuần này có ngày 1/6, cùng “sửa lỗi” khi kể về tuổi thơ nhé! Đây là chủ đề Speaking rất quen (Part 1: childhood; Part 2: a toy, a game, a childhood memory…) – và cũng là lúc lỗi thì quá khứ xuất hiện nhiều nhất.

Luật chơi: mỗi câu có đúng 1 lỗi. Sửa xong comment số câu bạn làm đúng nhé!

5 điều cần nhớ khi kể chuyện quá khứ:
• Chuyện đã qua → động từ quá khứ: lived, were
• didn't + V nguyên mẫu: didn't allow (không phải didn't allowed)
• remember + V-ing = nhớ lại việc đã làm
• Số thứ tự: eighth, ninth, twelfth
• Tính từ ngắn: easy → easier

⚠️ Câu 4 là lỗi “comma splice” – nối 2 câu bằng dấu phẩy. Bạn còn nhớ 4 cách sửa trong bài hôm 17/5 không?

👉 Lưu bài để ôn trước buổi luyện Speaking!""",
 comment="""✅ ĐÁP ÁN
1. …I lived in a small village.
2. …when my parents were at work.
3. …on my eighth birthday.
4. …after school. It was so much fun. (hoặc: …after school, and it was so much fun.)
5. I remember climbing trees…
6. …we spent most of our time outdoors. (hoặc: most of the time)
7. My parents didn't allow me…
8. …life was easier then.""",
 tags="#LoiSaiIELTS #IELTSSpeaking"),

# ---------------- T2 07/06 – Ngữ pháp: so / such / too / enough ----------------
post("2027-06-07", "so-such-too-enough", "grammar", "navy",
 "so / such / too / enough: 4 quy tắc dùng đúng trong Speaking & Writing",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🌡️",
       title="so hot hay **such hot**?\ntoo hay very?\nenough đặt ở đâu?",
       sub="4 quy tắc so / such / too / enough – ví dụ chủ đề nắng nóng & mùa thi.",
       tags=["Speaking", "Writing"]),
  dict(type="compare", pill="① SO + ADJ  •  ② SUCH + (A) + ADJ + N",
       heading="so hay such? Nhìn **từ phía sau**",
       rows=[
        dict(label="① so + tính từ / trạng từ (… that …)",
             bad="It was such hot that we couldn't sleep.",
             good="It was **so hot** that we couldn't sleep.",
             note="Sau so KHÔNG có danh từ: so hot, so quickly, so many people."),
        dict(label="② such + (a/an) + tính từ + danh từ",
             bad="It was so a stressful exam that I nearly forgot my candidate number.",
             good="It was **such a stressful exam** that I nearly forgot my candidate number.",
             note="such a + N số ít; such + N số nhiều / không đếm được: such hot weather."),
       ]),
  dict(type="compare", pill="③ TOO ≠ VERY  •  ④ VỊ TRÍ CỦA ENOUGH",
       heading="too và enough: **dùng đúng nghĩa, đặt đúng chỗ**",
       rows=[
        dict(label="③ too = quá mức đến nỗi có vấn đề, KHÔNG = very",
             bad="Hoi An is too beautiful. I love it.",
             good="Hoi An is **really beautiful**. I love it.",
             note="too … (for sb) to V: It's too hot to study in my room."),
        dict(label="④ tính từ + enough, nhưng enough + danh từ",
             bad="The room isn't enough big for 40 students.",
             good="The room isn't **big enough** for 40 students.",
             note="big enough, fast enough; nhưng enough time, enough money."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="so, such, too hay enough?",
       instr="Điền 1 từ vào mỗi chỗ trống.",
       qs=["It was ______ a hot day that the exam room felt like an oven.",
           "The questions were ______ difficult that many students ran out of time.",
           "I'm ______ tired to revise any more tonight.",
           "Did you have ______ time to check your answers?"],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🌡️ SO HOT HAY SUCH HOT? 4 QUY TẮC SO / SUCH / TOO / ENOUGH

Tháng 6: trời nóng, mùa thi đến – và đây cũng là lúc bạn nói rất nhiều câu “nóng quá”, “khó quá”, “không đủ thời gian”. Dùng đúng so / such / too / enough là điểm cộng cho cả Speaking lẫn Writing.

4 quy tắc:
① so + tính từ / trạng từ
→ It was so hot that we couldn't sleep.
② such + (a/an) + tính từ + danh từ
→ It was such a stressful exam that…
③ too = quá mức đến nỗi có vấn đề (KHÔNG = very)
→ It's too hot to study in my room.
④ tính từ + enough, nhưng enough + danh từ
→ big enough / enough time

⚠️ Lỗi rất hay gặp: “Hoi An is too beautiful” để khen. Người nghe sẽ hiểu là “đẹp quá mức, có vấn đề”. Khen thì dùng really / very / so beautiful.

💡 Mẹo: nhìn từ ĐỨNG SAU chỗ trống. Có danh từ → such (hoặc enough + N); chỉ có tính từ → so / too / adj + enough.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Chúc các sĩ tử mùa thi bình tĩnh và làm bài thật tốt!""",
 comment="""✅ ĐÁP ÁN
1. such (such a hot day)
2. so (so difficult that…)
3. too (too tired to revise)
4. enough (enough time)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 08/06 – Từ vựng: Childhood & Parenting ----------------
post("2027-06-08", "tu-vung-childhood-parenting-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Childhood & Parenting Band 7 cho Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="👶",
       title="Chủ đề **Childhood**\n& Parenting\n6 cụm từ Band 7",
       sub="Bàn về cách nuôi dạy con và sự phát triển của trẻ – có collocation và câu ví dụ.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Cách **nuôi dạy** con", items=[
       dict(w="helicopter parenting", pos="(n)", vi="kiểu nuôi con “trực thăng” – luôn kè kè giám sát",
            col=["helicopter parents"],
            ex="**Helicopter parenting** can leave children unable to solve problems on their own."),
       dict(w="lay down rules", pos="(phrase)", vi="đặt ra quy tắc (rõ ràng)",
            col=["lay down clear rules about …"],
            ex="Children feel safer when parents **lay down clear rules** about bedtime."),
       dict(w="nurture", pos="(v)", vi="nuôi dưỡng, vun đắp (tài năng, sự tò mò)",
            col=["nurture curiosity", "nurture a talent"],
            ex="Good teachers **nurture** children's natural **curiosity**."),
  ]),
  dict(type="vocab", heading="Tuổi thơ & **sự phát triển**", items=[
       dict(w="formative years", pos="(n)", vi="những năm tháng định hình tính cách",
            col=["in sb's formative years"],
            ex="What children experience **in their formative years** shapes their attitudes for life."),
       dict(w="unstructured play", pos="(n)", vi="vui chơi tự do (không bị sắp xếp sẵn)",
            col=["time for unstructured play"],
            ex="Kids need **time for unstructured play**, not just organised activities."),
       dict(w="resilience", pos="(n)", vi="sức bật tinh thần, khả năng vượt qua khó khăn",
            col=["build resilience"],
            ex="Facing small failures helps children **build resilience**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="helicopter • lay down rules • formative years • resilience",
       qs=["Experiences in our ______ can influence us for the rest of our lives.",
           "Losing a game now and then helps children develop ______.",
           "Parents need to ______ about screen time from an early age.",
           "______ parents rarely let their children walk to school alone."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""👶 CHỦ ĐỀ CHILDHOOD & PARENTING: 6 CỤM TỪ BAND 7

Nuôi dạy con, áp lực học hành, tuổi thơ xưa và nay… là những đề rất hay gặp trong Writing Task 2 và Speaking Part 3. Thay vì “parents love their children too much” hay “children need to play”, thử 6 cụm từ sau:

Cách nuôi dạy con:
• helicopter parenting / helicopter parents – kiểu nuôi con “trực thăng”, luôn kè kè giám sát
• lay down clear rules about … – đặt ra quy tắc rõ ràng về …
• nurture curiosity / a talent – nuôi dưỡng sự tò mò / tài năng

Tuổi thơ & sự phát triển:
• in their formative years – trong những năm tháng định hình tính cách
• time for unstructured play – thời gian vui chơi tự do
• build resilience – rèn sức bật tinh thần

💡 Mẹo Task 2: “helicopter parenting” rất hợp để mở đầu một ý phản biện: “While parents mean well, helicopter parenting can…”

⚠️ “Resilience” là danh từ không đếm được: build resilience (không nói “a resilience”).

👉 Lưu bài lại và làm 4 câu ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. formative years
2. resilience
3. lay down rules
4. Helicopter""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 09/06 – Lỗi sai: let / make / allow / help ----------------
post("2027-06-09", "loi-let-make-allow-help", "mistake", "lemon",
 "4 lỗi với let / make / allow / help + tân ngữ khi nói về cha mẹ và con cái",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="🚦",
       title="let me to go?\n**allow me go?**\nsai cả hai rồi!",
       sub="let / make / allow / help – mỗi động từ một “luật” riêng. Ví dụ chủ đề cha mẹ & con cái.",
       tags=["Speaking", "Writing Task 2"]),
  dict(type="compare", heading="let & make: **không có to**",
       rows=[
        dict(label="① let + tân ngữ + V nguyên mẫu",
             bad="My parents never let me to play video games on weekdays.",
             good="My parents never **let me play** video games on weekdays.",
             note="let sb do sth – không bao giờ có “to”."),
        dict(label="② make sb do (chủ động)  •  be made to do (bị động)",
             bad="I was made tidy my room every Sunday.",
             good="I was **made to tidy** my room every Sunday.",
             note="Chủ động: Mum made me tidy… → Bị động: I was made TO tidy…"),
       ]),
  dict(type="compare", heading="allow & help: **cẩn thận với to**",
       rows=[
        dict(label="③ allow + tân ngữ + to V",
             bad="Some parents allow their children use phones at dinner.",
             good="Some parents **allow their children to use** phones at dinner.",
             note="allow / encourage / force sb TO do sth. Bị động: be allowed to."),
        dict(label="④ help + tân ngữ + (to) V – không dùng V-ing",
             bad="Grandparents can help parents looking after young children.",
             good="Grandparents can **help parents look after** young children.",
             note="help sb do và help sb to do đều đúng."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Động từ nào – cấu trúc nào?",
       cols=["Động từ", "Cấu trúc"],
       rows=[["let", "let sb + V"],
             ["make", "make sb + V  •  be made + to V"],
             ["allow / encourage / force", "sb + to V"],
             ["help", "help sb + (to) V"]],
       tip="Bị động của let thường thay bằng be allowed to: I wasn't allowed to go out."),
 ],
 caption="""🚦 LET ME TO GO? ALLOW ME GO? – 4 LỖI VỚI LET / MAKE / ALLOW / HELP

Khi nói về cha mẹ và con cái (Speaking Part 1–3, Task 2 về parenting), bạn sẽ dùng rất nhiều câu “bố mẹ cho phép / bắt / giúp…”. Và đây là 4 động từ hay bị dùng sai nhất:

① let + sb + V (không có to)
→ My parents never let me play video games on weekdays.
② make + sb + V, nhưng bị động: be made + TO V
→ I was made to tidy my room every Sunday.
③ allow + sb + TO V
→ Some parents allow their children to use phones at dinner.
④ help + sb + (to) V – không dùng V-ing
→ Grandparents can help parents look after young children.

⚠️ Bẫy: “let” gần như không dùng ở dạng bị động. Muốn nói “tôi không được phép…” → I wasn't allowed to…

💡 Mẹo nhớ: let và make đi với V nguyên mẫu (không to); allow, encourage, force cần thêm to.

👉 Lưu bài lại và thử đặt 1 câu về điều bố mẹ không cho bạn làm hồi nhỏ nhé!""",
 comment="""💡 Thử sức nhanh: chia động từ
a) My mum made me ___ (eat) vegetables every day.
b) We weren't allowed ___ (use) phones in class.
c) The teacher let us ___ (leave) early on Friday.
→ a) eat  b) to use  c) leave""",
 tags="#LoiSaiIELTS #IELTSSpeaking"),

# ---------------- T5 10/06 – Cụm từ: áp lực thi cử & kỳ vọng của bố mẹ ----------------
post("2027-06-10", "cum-tu-ap-luc-thi-cu-ky-vong", "phrase", "grape",
 "6 cụm từ C1 nói về áp lực thi cử và kỳ vọng của bố mẹ",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="😓",
       title="Mùa thi & **kỳ vọng**\ncủa bố mẹ\nnói sao cho “sâu”?",
       sub="6 cụm từ C1 cho Speaking Part 2–3 khi nói về áp lực học hành – đúng mùa thi.",
       tags=["Speaking Part 2 & 3", "Mùa thi"]),
  dict(type="vocab", heading="**Áp lực** thi cử", items=[
       dict(w="under immense pressure", pos="(phrase)", vi="chịu áp lực cực lớn",
            col=["under immense pressure to succeed"],
            ex="Final-year students **are under immense pressure to** get into a top university."),
       dict(w="make-or-break", pos="(adj)", vi="mang tính quyết định thành bại",
            col=["a make-or-break exam / moment"],
            ex="For many teenagers, the national exam feels like **a make-or-break moment**."),
       dict(w="buckle under the pressure", pos="(idiom)", vi="gục ngã trước áp lực",
            col=["buckle under the pressure"],
            ex="Some students **buckle under the pressure** and stop sleeping properly."),
  ]),
  dict(type="vocab", heading="**Kỳ vọng** & cách đối mặt", items=[
       dict(w="live up to", pos="(phr v)", vi="đáp ứng được (kỳ vọng, tiêu chuẩn)",
            col=["live up to my parents' expectations"],
            ex="I worked hard because I wanted to **live up to my parents' expectations**."),
       dict(w="set one's heart on", pos="(idiom)", vi="khao khát, quyết tâm (điều gì)",
            col=["set my heart on studying medicine"],
            ex="My mum **had set her heart on** me becoming a doctor."),
       dict(w="take sth in one's stride", pos="(idiom)", vi="bình thản đón nhận (khó khăn)",
            col=["take the exam in my stride"],
            ex="My older brother **took the exam in his stride** and even slept well the night before."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="make-or-break • buckle under • live up to • set her heart on",
       qs=["She had ______ studying abroad since she was twelve.",
           "Even talented players sometimes ______ the pressure in a final.",
           "He worried he could never ______ the high standards his sister had set.",
           "This interview is a ______ moment for my career."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""😓 MÙA THI & KỲ VỌNG CỦA BỐ MẸ: 6 CỤM TỪ C1 NÓI SAO CHO “SÂU”

Tháng 6 là mùa thi. Nếu gặp đề Speaking như “Describe a time you felt under pressure” hay câu Part 3 “Do parents put too much pressure on children?”, đây là 6 cụm từ giúp bạn diễn đạt tinh tế hơn “I was very stressed”:

Áp lực thi cử:
• be under immense pressure to … – chịu áp lực cực lớn phải …
• a make-or-break exam / moment – kỳ thi / thời điểm quyết định thành bại
• buckle under the pressure – gục ngã trước áp lực

Kỳ vọng & cách đối mặt:
• live up to sb's expectations – đáp ứng kỳ vọng của ai
• set one's heart on sth – khao khát, quyết tâm điều gì
• take sth in one's stride – bình thản đón nhận

⚠️ Lỗi hay gặp: “live up to my parents' expect” → sau “live up to” là DANH TỪ: expectations, standards, a reputation.

💡 Phần lớn là cụm khẩu ngữ – rất hợp cho Speaking. Trong Writing Task 2, “under immense pressure” và “live up to expectations” vẫn dùng tự nhiên.

👉 Chúc các sĩ tử mùa thi giữ bình tĩnh! Kể 1 câu về áp lực thi cử của bạn bằng tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. set her heart on
2. buckle under
3. live up to
4. make-or-break""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 11/06 – Bài mẫu Writing Task 2: thành phố nóng lên ----------------
post("2027-06-11", "bai-mau-task2-thanh-pho-nong-len", "writing", "cream",
 "Bài mẫu Writing Task 2 Problems & Solutions: mùa hè ở thành phố ngày càng nóng",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🌇",
       title="Thành phố nóng lên:\n**vấn đề & giải pháp**\nbài mẫu dễ hiểu",
       sub="Dạng Problems & Solutions – đề tự soạn, dàn ý đơn giản và đoạn thân bài mẫu.",
       tags=["Writing Task 2", "Climate & weather"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Summers in many cities are becoming hotter every year. What problems does this cause, and what can be done to solve them?__",
              "**Body 1 – Vấn đề:** ảnh hưởng sức khoẻ (người già, trẻ nhỏ); dùng điều hoà nhiều → nhu cầu điện tăng, có thể mất điện.",
              "**Body 2 – Giải pháp:** trồng thêm cây xanh, làm thêm công viên; dùng mái nhà màu sáng để giảm nóng."]),
  dict(type="text", heading="Thân bài 1 – **Vấn đề**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**The first problem is** the effect on people's health. Very hot weather **is dangerous for** older people and young children, and it **makes it hard for** everyone **to sleep** well.",
              "**Another problem is that** people use their air conditioners for longer. **As a result**, the need for electricity **rises sharply**, and some areas **may experience** power cuts."]),
  dict(type="list", pill="📌 CẤU TRÚC ĐƠN GIẢN", heading="Dùng được ngay cho đề Problems & Solutions",
       items=[
        dict(t="The first problem is …", d="mở ý vấn đề thứ nhất"),
        dict(t="Another problem is that + S + V", d="mở ý thứ hai (nhớ có “that” + mệnh đề)"),
        dict(t="be dangerous for …", d="nguy hiểm cho …"),
        dict(t="make it hard for sb to V", d="khiến ai khó làm gì"),
        dict(t="As a result, …", d="vì vậy (nêu hậu quả)"),
       ]),
 ],
 caption="""🌇 BÀI MẪU WRITING TASK 2: THÀNH PHỐ NGÀY CÀNG NÓNG – VẤN ĐỀ & GIẢI PHÁP

Đề (tự soạn): Summers in many cities are becoming hotter every year. What problems does this cause, and what can be done to solve them?

Cách xử lý dạng Problems & Solutions:
• Mở bài: paraphrase đề + nói bài sẽ bàn vấn đề và giải pháp
• Body 1: 2 vấn đề, mỗi vấn đề có giải thích
• Body 2: 2 giải pháp – nên khớp với vấn đề ở Body 1
• Kết bài: tóm tắt ngắn

Điểm hay của đoạn mẫu:
• Câu đơn giản nhưng đúng và rõ – không cần từ khó
• Mỗi vấn đề đều có hậu quả cụ thể: khó ngủ, mất điện
• Cấu trúc dễ dùng: The first problem is… / Another problem is that… / As a result, …

⚠️ Lỗi hay gặp: “Another problem is people use…” → thiếu “that”. Viết: “Another problem is THAT people use…”

👉 Thử viết Body 2 (giải pháp) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“To solve these problems, city governments should plant more trees and build more parks, because green spaces help to cool the air. In addition, new buildings could use light-coloured roofs, which reflect sunlight and keep homes cooler.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 12/06 – Bài mẫu Writing Task 2: trẻ ít chơi ngoài trời ----------------
post("2027-06-12", "bai-mau-task2-tre-it-choi-ngoai-troi", "writing", "cream",
 "Bài mẫu Writing Task 2 Two-part question: trẻ em ngày càng ít chơi ngoài trời",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🪁",
       title="Trẻ ít ra ngoài chơi:\n**vì sao & làm gì?**\nbài mẫu Task 2",
       sub="Dạng câu hỏi kép (two-part question) – đề tự soạn, dàn ý và đoạn thân bài mẫu.",
       tags=["Writing Task 2", "Childhood"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Children today spend much less time playing outdoors than previous generations did. Why is this the case? What can parents do to encourage outdoor play?__",
              "**Body 1 – Vì sao:** thiếu chỗ chơi an toàn ở đô thị; bố mẹ lo về giao thông; màn hình hấp dẫn hơn.",
              "**Body 2 – Bố mẹ làm gì:** thay bớt thời gian xem màn hình bằng hoạt động cả nhà; phối hợp với hàng xóm thay phiên trông trẻ."]),
  dict(type="text", heading="Thân bài 2 – **Bố mẹ làm gì?**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**The most effective step parents can take is to** swap some of their own screen time for family outings. Children are far more likely to **head outdoors** if their parents suggest a bike ride instead of a film on a Sunday afternoon.",
              "Parents could also **join forces with** neighbours to **take turns supervising** children in local parks. This not only **eases safety concerns** but also gives children **a regular group of playmates**."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề hỏi giải pháp",
       items=[
        dict(t="The most effective step … is to V", d="bước hiệu quả nhất là …"),
        dict(t="head outdoors", d="ra ngoài trời"),
        dict(t="join forces with …", d="hợp sức với …"),
        dict(t="take turns + V-ing", d="thay phiên nhau làm gì"),
        dict(t="ease safety concerns", d="giảm bớt lo ngại về an toàn"),
       ]),
 ],
 caption="""🪁 BÀI MẪU WRITING TASK 2: TRẺ EM NGÀY CÀNG ÍT RA NGOÀI CHƠI – VÌ SAO & LÀM GÌ?

Đề (tự soạn): Children today spend much less time playing outdoors than previous generations did. Why is this the case? What can parents do to encourage outdoor play?

Cách xử lý dạng câu hỏi kép (two-part question):
• Mở bài: paraphrase đề + trả lời ngắn CẢ HAI câu hỏi
• Body 1: trả lời câu hỏi 1 (vì sao)
• Body 2: trả lời câu hỏi 2 (bố mẹ làm gì)
• Kết bài: tóm tắt hai câu trả lời

Điểm hay của đoạn mẫu:
• Giải pháp gắn đúng ĐỐI TƯỢNG đề hỏi: “parents” – không lạc sang “the government”
• Ví dụ đời thường: rủ cả nhà đạp xe thay vì xem phim chiều Chủ nhật
• Cấu trúc not only … but also … nêu được hai lợi ích trong một câu

⚠️ Lỗi hay gặp: đề hỏi “What can PARENTS do?” nhưng bài lại bàn chính phủ, nhà trường → trả lời lệch câu hỏi, Task Response bị ảnh hưởng.

👉 Thử viết Body 1 (vì sao trẻ ít ra ngoài chơi) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 1:
“The most obvious reason is the shortage of safe play spaces in cities, where vacant land has been swallowed up by apartment blocks and car parks. Many parents are also worried about traffic and are reluctant to let their children play outside unsupervised. Meanwhile, screens offer an easy, ever-available alternative.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 13/06 – Thử thách collocation AI & công nghệ ----------------
post("2027-06-13", "thu-thach-collocation-ai-cong-nghe", "quiz", "ink",
 "Thử thách 8 câu: chọn từ đi kèm đúng chủ đề AI & công nghệ",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu collocation\nchủ đề **AI & công nghệ**\nđúng được mấy câu?",
       sub="Động từ nào đi với danh từ nào? Chọn sai là câu nghe “Việt hoá” ngay.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **tự nhiên nhất**",
       qs=[dict(q="Hackers ______ access to millions of customers' records.", opts=["won", "earned", "gained"]),
           dict(q="Robots can ______ dangerous tasks in factories.", opts=["carry out", "carry on", "carry off"]),
           dict(q="Remember to ______ your apps regularly to fix security problems.", opts=["renew", "update", "refresh"]),
           dict(q="You should ______ a strong password for every account.", opts=["set", "do", "put"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="It's hard for older people to ______ pace with new technology.", opts=["hold", "stay", "keep"]),
           dict(q="Tech companies ______ huge amounts of data about their users.", opts=["collect", "pick", "earn"]),
           dict(q="The new AI app ______ a lot of attention when it was launched.", opts=["pulled", "attracted", "brought"]),
           dict(q="Many workers fear that AI will make their skills ______.", opts=["old", "obsolete", "ancient"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 collocation đáng lưu",
       cols=["Từ", "Đi với"],
       rows=[["gain", "access to …"],
             ["carry out", "tasks / research / tests"],
             ["set", "a password / a goal / a limit"],
             ["keep", "pace with …"],
             ["make … obsolete", "skills / jobs / technology"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU COLLOCATION CHỦ ĐỀ AI & CÔNG NGHỆ

Bạn biết hết các từ trong câu, nhưng chọn ĐÚNG TỪ ĐI KÈM thì sao? “Win access”, “do a password”, “make skills old”… là những lỗi rất hay gặp khi dịch từ tiếng Việt sang.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 collocation đáng lưu:
• gain access to … – có được quyền truy cập vào …
• carry out tasks / research – thực hiện nhiệm vụ / nghiên cứu
• set a password / a goal – đặt mật khẩu / mục tiêu
• keep pace with … – theo kịp …
• make sth obsolete – khiến cái gì trở nên lỗi thời

💡 Mẹo: carry out = thực hiện; carry on = tiếp tục; carry off = mang đi / làm tốt một việc khó. Chỉ một chữ khác mà nghĩa khác hẳn!

⚠️ “Old” dùng cho người, đồ vật cũ; khi nói kỹ năng, công nghệ không còn giá trị sử dụng → obsolete / outdated.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. C – gain access to
2. A – carry out tasks
3. B – update your apps
4. A – set a password
5. C – keep pace with
6. A – collect data
7. B – attract attention
8. B – make skills obsolete""",
 tags="#TuVungIELTS #IELTSWriting"),
]
