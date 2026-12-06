"""Batch a4 – 35 bài ảnh (05/04/2027 – 09/05/2027)."""
from kit_anh import post, pdf_post

POSTS = [
# ---------------- T2 05/04 – Ngữ pháp: thì tương lai & dự đoán xu hướng Task 1 ----------------
post("2027-04-05", "thi-tuong-lai-du-doan-task1", "grammar", "navy",
 "Thì tương lai & cấu trúc dự đoán xu hướng trong Writing Task 1",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔮",
       title="Biểu đồ có **2040**?\nViết thì tương lai\nsao cho đúng",
       sub="4 cấu trúc dự đoán xu hướng cho biểu đồ có số liệu tương lai – không chỉ “will”.",
       tags=["Writing Task 1", "Số liệu dự báo"]),
  dict(type="compare", pill="① KHÔNG DÙNG QUÁ KHỨ  •  ② BE PREDICTED",
       heading="Số liệu dự báo: đừng viết như **chuyện đã qua**",
       rows=[
        dict(label="① Năm trên biểu đồ chưa tới → is projected / expected to + V",
             bad="From 2025 to 2040, the number of electric cars increased sharply.",
             good="From 2025 to 2040, the number of electric cars **is projected to increase** sharply.",
             note="Số liệu tương lai chỉ là dự báo → không chia quá khứ."),
        dict(label="② be predicted: hai cấu trúc, đừng trộn lẫn",
             bad="The figure is predicted that it will reach 40%.",
             good="**It is predicted that** the figure will reach 40%.",
             note="Hoặc: The figure **is predicted to reach** 40%."),
       ]),
  dict(type="compare", pill="③ BY + NĂM  •  ④ BE LIKELY TO",
       heading="Hai điểm nâng câu dự đoán lên **Band 7**",
       rows=[
        dict(label="③ by + năm tương lai → will have + V3",
             bad="By 2040, the share of solar power will has risen to 30%.",
             good="By 2040, the share of solar power **will have risen** to 30%.",
             note="Sau will luôn là động từ nguyên mẫu: will HAVE + V3, không “will has”."),
        dict(label="④ Mức độ chắc chắn: be likely / set to + V",
             bad="Online sales are likely overtake in-store sales by 2035.",
             good="Online sales **are likely to overtake** in-store sales by 2035.",
             note="be likely to / be set to + V nguyên mẫu – đừng quên “to”."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia động từ trong ngoặc",
       instr="Số liệu trên biểu đồ là dự báo cho tương lai.",
       qs=["By 2050, the proportion of people over 65 ______ (rise) to 25%.",
           "The number of visitors is expected ______ (reach) 20 million in 2035.",
           "Between 2025 and 2040, coal use ______ (project) to fall by half.",
           "It ______ (predict) that online sales will overtake in-store sales."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔮 BIỂU ĐỒ CÓ NĂM 2040? VIẾT THÌ TƯƠNG LAI SAO CHO ĐÚNG

Gặp biểu đồ Task 1 có số liệu dự báo (2030, 2040, 2050…), nhiều bạn vẫn quen tay chia quá khứ hoặc chỉ dùng mỗi “will”. Kết quả: sai thì, câu đơn điệu.

4 điểm cần nhớ:
① Năm chưa tới → không dùng quá khứ: is projected / is expected to increase
② be predicted có hai cấu trúc: It is predicted that + S + will… hoặc S + is predicted to + V
③ by + năm tương lai → will have + V3: By 2040, it will have risen to 30%.
④ Thêm mức độ chắc chắn: be likely to / be set to + V

⚠️ Lỗi hay gặp: “The figure is predicted that it will…” – trộn hai cấu trúc làm một.

💡 Mẹo: trong một bài, xen kẽ is expected to / is projected to / will have + V3 để tránh lặp “will” liên tục.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài lại để ôn trước khi luyện Task 1!""",
 comment="""✅ ĐÁP ÁN
1. will have risen (By 2050 → will have + V3)
2. to reach (be expected to + V)
3. is projected (is projected to fall)
4. is predicted (It is predicted that…)""",
 tags="#NguPhapIELTS #WritingTask1"),

# ---------------- T3 06/04 – Từ vựng: Science & research ----------------
post("2027-04-06", "tu-vung-science-research-band-8", "vocab", "mint",
 "6 cụm từ chủ đề Science & research Band 8 cho Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🔬",
       title="Chủ đề **Science**\n6 cụm từ Band 8\nthay cho “new study”",
       sub="Sắc thái học thuật, collocation chuẩn – dùng cho đề về nghiên cứu, phát minh, y học.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Nghiên cứu & **phát hiện**", items=[
       dict(w="a breakthrough in", pos="(n)", vi="bước đột phá trong (lĩnh vực…)",
            col=["achieve a major breakthrough in …"],
            ex="Scientists have **achieved a major breakthrough in** the treatment of malaria."),
       dict(w="empirical evidence", pos="(n)", vi="bằng chứng thực nghiệm",
            col=["provide empirical evidence", "little empirical evidence"],
            ex="There is still **little empirical evidence** that brain-training apps improve memory."),
       dict(w="replicate", pos="(v)", vi="lặp lại (nghiên cứu) và cho kết quả tương tự",
            col=["replicate the results", "replicate a study"],
            ex="A finding is only reliable if other teams can **replicate the results**."),
  ]),
  dict(type="vocab", heading="Giá trị & **tranh cãi**", items=[
       dict(w="cutting-edge", pos="(adj)", vi="tiên tiến nhất, đi đầu",
            col=["cutting-edge research", "cutting-edge equipment"],
            ex="Universities need modern laboratories to carry out **cutting-edge research**."),
       dict(w="raise ethical concerns", pos="(phrase)", vi="gây lo ngại về mặt đạo đức",
            col=["raise serious ethical concerns about …"],
            ex="Gene editing in humans **raises serious ethical concerns**."),
       dict(w="tangible benefits", pos="(n)", vi="lợi ích hữu hình, thấy rõ",
            col=["bring tangible benefits to …"],
            ex="Not all research **brings tangible benefits** in the short term, yet it may prove invaluable later."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="breakthrough • replicate • empirical evidence • raises ethical concerns",
       qs=["Without ______, a theory remains little more than an educated guess.",
           "Using animals in medical tests ______ for many people.",
           "The vaccine was hailed as a ______ in the fight against the disease.",
           "Other laboratories failed to ______ the results, so the study was questioned."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔬 CHỦ ĐỀ SCIENCE: 6 CỤM TỪ BAND 8 THAY CHO “NEW STUDY”

Đề Task 2 và Speaking Part 3 về khoa học, nghiên cứu, y học xuất hiện khá thường xuyên. Nếu chỉ có “a new study shows…”, “very modern” thì rất khó chạm band 7+.

Nghiên cứu & phát hiện:
• achieve a major breakthrough in … – tạo bước đột phá lớn trong …
• empirical evidence – bằng chứng thực nghiệm
• replicate the results – lặp lại nghiên cứu và cho kết quả tương tự

Giá trị & tranh cãi:
• cutting-edge research – nghiên cứu tiên tiến nhất
• raise ethical concerns – gây lo ngại về đạo đức
• bring tangible benefits – mang lại lợi ích thấy rõ

⚠️ Lỗi hay gặp: dùng “cutting-edge” như danh từ. Cutting-edge (có gạch nối) là tính từ: cutting-edge research. Muốn dùng danh từ thì nói: at the cutting edge of science.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. empirical evidence
2. raises ethical concerns
3. breakthrough
4. replicate""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 07/04 – Lỗi sai: từ vựng mua sắm & giá cả ----------------
post("2027-04-07", "loi-tu-vung-mua-sam-gia-ca", "mistake", "lemon",
 "4 lỗi dùng từ khi nói về mua sắm và giá cả",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="🛒",
       title="Giá “expensive”?\n4 lỗi **mua sắm**\nai cũng từng nói",
       sub="Lỗi dùng từ về giá cả, tiền bạc rất hay gặp ở Speaking Part 1 chủ đề Shopping.",
       tags=["Speaking Part 1", "Writing"]),
  dict(type="compare", heading="**Giá cả** và **tiêu tiền**",
       rows=[
        dict(label="① price + high / low, không dùng expensive / cheap",
             bad="The prices in this shopping mall are very expensive.",
             good="The prices in this shopping mall are very **high**.",
             note="Món hàng thì expensive / cheap; còn price, cost, fee → high / low."),
        dict(label="② spend money ON + N",
             bad="Teenagers spend a lot of money for clothes and snacks.",
             good="Teenagers spend a lot of money **on** clothes and snacks.",
             note="spend + tiền / thời gian + on + N; spend + thời gian + V-ing: spend hours shopping."),
       ]),
  dict(type="compare", heading="**pay** và **buy**: thiếu hay thừa giới từ",
       rows=[
        dict(label="③ pay FOR + món hàng",
             bad="Can I pay the shoes by card?",
             good="Can I **pay for** the shoes by card?",
             note="pay for the shoes, nhưng pay the cashier / pay the bill (không cần for)."),
        dict(label="④ buy sb sth / buy sth for sb",
             bad="My mum bought for me a new backpack last week.",
             good="My mum **bought me** a new backpack last week.",
             note="buy me a backpack = buy a backpack for me."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Nói về tiền – dùng thế nào?",
       cols=["✅ Nói", "❌ Không nói"],
       rows=[["a high / low price", "an expensive price"],
             ["spend money on sth", "spend money for sth"],
             ["pay for the shoes", "pay the shoes"],
             ["buy me a gift", "buy for me a gift"],
             ["It costs 200,000 đồng.", "It is cost 200,000 đồng."]],
       tip="Mẹo: “expensive” mô tả MÓN HÀNG, “high” mô tả GIÁ."),
 ],
 caption="""🛒 “THE PRICE IS EXPENSIVE”? 4 LỖI MUA SẮM AI CŨNG TỪNG NÓI

Shopping là chủ đề Speaking Part 1 rất quen thuộc. Ý thì dễ, nhưng chỉ vài lỗi dùng từ nhỏ cũng khiến câu trả lời nghe “rất Việt”.

4 lỗi cần sửa ngay:
① price đi với high / low: The prices are very HIGH (không nói “expensive price”)
② spend money ON sth: spend a lot of money on clothes
③ pay FOR + món hàng: Can I pay for the shoes by card?
④ buy sb sth / buy sth for sb: My mum bought me a new backpack.

⚠️ Bẫy: “It is cost 200,000 đồng” → cost là động từ: It costs 200,000 đồng.

💡 Mẹo: expensive / cheap dùng cho MÓN HÀNG (an expensive phone), còn high / low dùng cho GIÁ (a high price).

👉 Lưu bài lại và thử kể 2 câu về món đồ gần nhất bạn mua dưới phần bình luận nhé!""",
 comment="""💡 Thử sức nhanh: câu nào ĐÚNG?
a) I spent two hours to choose a new phone.
b) The cost of living in big cities is very high.
c) Who paid the dinner last night?
→ Chỉ câu b đúng. Sửa: a) spent two hours CHOOSING… c) Who paid FOR dinner…""",
 tags="#LoiSaiIELTS #IELTSSpeaking"),

# ---------------- T5 08/04 – Bài mẫu Speaking Part 3: Globalisation ----------------
post("2027-04-08", "speaking-part3-globalisation", "speaking", "grape",
 "Bài mẫu Speaking Part 3: Globalisation & văn hoá địa phương",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🌏",
       title="Part 3:\n**Globalisation**\ntrả lời sâu, tự nhiên",
       sub="4 câu hỏi Part 3 về toàn cầu hoá + câu trả lời mẫu Band 7, tô sẵn cụm đáng học.",
       tags=["Speaking Part 3", "Globalisation"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Why do young people like international brands?__",
              "I think it's partly about image. Wearing a global brand makes them **feel part of a wider world**. Also, these companies **invest heavily in** advertising, so they're hard to ignore.",
              "__Q: Are traditional customs disappearing in your country?__",
              "Some are. Fewer families make bánh chưng at home now, because it's easier to buy it. But I wouldn't say our traditions are dying out – Tết is still **deeply rooted in** our culture."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Is it good that people everywhere eat the same fast food?__",
              "It's **a double-edged sword**. It's convenient, but if every city has the same chains, local restaurants may **struggle to compete**, and towns start to **lose their character**.",
              "__Q: How can a country protect its culture in a global age?__",
              "Schools play a big part. If children learn about local history and crafts from a young age, they're more likely to **take pride in** them."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho chủ đề Culture & Globalisation",
       items=[
        dict(t="feel part of a wider world", d="cảm thấy mình thuộc về một thế giới rộng lớn hơn"),
        dict(t="invest heavily in …", d="đầu tư mạnh vào …"),
        dict(t="be deeply rooted in …", d="ăn sâu, bám rễ trong …"),
        dict(t="a double-edged sword", d="con dao hai lưỡi"),
        dict(t="lose their character / take pride in …", d="mất bản sắc riêng / tự hào về …"),
       ]),
 ],
 caption="""🌏 BÀI MẪU SPEAKING PART 3: GLOBALISATION & VĂN HOÁ ĐỊA PHƯƠNG

Part 3 hỏi về xã hội, không hỏi về bạn – nên câu trả lời cần có LÝ DO và VÍ DỤ, không chỉ “Yes, I think so”.

4 câu hỏi mẫu:
• Why do young people like international brands?
• Are traditional customs disappearing in your country?
• Is it good that people everywhere eat the same fast food?
• How can a country protect its culture in a global age?

Cách trả lời tự nhiên: nêu quan điểm → 1 lý do → 1 ví dụ gần gũi (bánh chưng, Tết, quán ăn địa phương…). 3–4 câu là vừa.

Cụm từ đáng “mượn”: feel part of a wider world • invest heavily in • be deeply rooted in • a double-edged sword • lose their character • take pride in

💡 Mẹo: “Some are, but I wouldn't say…” – trả lời kiểu cân bằng giúp bạn nghe chín chắn và có thêm ý để nói.

👉 Theo bạn, phong tục nào của Việt Nam đang dần mai một? Trả lời 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Gợi ý luyện tập: trả lời câu “Do you think it's important to buy local products?” và dùng ít nhất 2 cụm trong bài (ví dụ: take pride in, struggle to compete, lose their character).""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T6 09/04 – Cách làm Reading Table Completion ----------------
post("2027-04-09", "reading-table-completion-khoa-hoc-cong-dong", "skill", "sky",
 "Reading Table Completion: 4 bước + bài luyện về các dự án khoa học cộng đồng",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🗂️",
       title="Reading:\n**Table Completion**\nđiền bảng thật nhanh",
       sub="4 bước điền bảng trong Reading + bài luyện ngắn chủ đề Science & research.",
       tags=["Reading", "Science"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc tiêu đề cột & hàng trước", d="biết mỗi ô cần loại thông tin gì: việc làm, dụng cụ, số lượng…"),
        dict(t="Đoán loại từ cho từng ô trống", d="sau “a / an / one” → danh từ số ít; sau động từ → thường là danh từ"),
        dict(t="Dùng tên ở cột đầu làm “mốc” để dò bài", d="tên riêng, con số giúp tìm đúng đoạn rất nhanh"),
        dict(t="Kiểm tra giới hạn từ & chính tả", d="ONE WORD ONLY → chỉ 1 từ; chép đúng từ có trong bài"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn văn ngắn", fs=26, label="📖 READING (tự viết)",
       paras=["Citizen science projects allow ordinary people to collect data for researchers.",
              "In the **Garden Bird Survey**, volunteers watch their gardens for one hour and count the birds they see. All they need is a free identification chart.",
              "**Moth Night** participants leave a bright lamp on overnight and photograph the insects it attracts.",
              "In **Rain Watch**, families measure daily rainfall with a simple plastic gauge and upload the readings to a shared map."]),
  dict(type="table", pill="✍️ THỬ NGAY", heading="Hoàn thành bảng – **ONE WORD ONLY**",
       cols=["Project", "Volunteers' task", "Equipment"],
       rows=[["Garden Bird Survey", "count birds for one (1) ______", "identification chart"],
             ["Moth Night", "photograph (2) ______", "a bright (3) ______"],
             ["Rain Watch", "measure daily rainfall", "a plastic (4) ______"]],
       tip="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🗂️ READING TABLE COMPLETION: ĐIỀN BẢNG THẬT NHANH

Dạng điền bảng trong Reading thường gói gọn trong một vài đoạn văn. Bảng đã cho sẵn “khung” thông tin – nếu biết đọc bảng trước, bạn sẽ tìm đáp án nhanh hơn rất nhiều.

4 bước:
1️⃣ Đọc tiêu đề cột & hàng trước – mỗi ô cần loại thông tin gì?
2️⃣ Đoán loại từ cho từng ô trống (danh từ, số ít hay số nhiều?)
3️⃣ Dùng tên ở cột đầu làm “mốc” để dò bài
4️⃣ Kiểm tra giới hạn từ & chính tả

⚠️ Bẫy trong bài luyện: ô (1) nhiều bạn viết “one hour” – trong bảng đã có sẵn “one”, và đề chỉ cho ONE WORD, nên đáp án là “hour”.

💡 Paraphrase cần bắt: equipment = all they need / with a simple plastic gauge; volunteers' task = what volunteers do.

👉 Đọc đoạn văn rồi comment đáp án 1–4 nhé!""",
 comment="""✅ ĐÁP ÁN
1. hour
2. insects
3. lamp
4. gauge""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T7 10/04 – Bài mẫu Task 1 Pie charts: mua sắm online ----------------
post("2027-04-10", "task1-pie-chi-tieu-mua-sam-online", "task1", "sky",
 "Bài mẫu Writing Task 1 Pie charts: chi tiêu mua sắm online theo nhóm hàng 2015 và 2025",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🛍️",
       title="Pie charts:\n**Mua sắm online**\n2015 vs 2025",
       sub="Viết overview khi “ngôi vương” đổi chủ – kèm cụm từ xếp hạng, so sánh tỉ lệ.",
       tags=["Writing Task 1", "Pie chart"]),
  dict(type="table", pill="ĐỀ BÀI – 2 PIE CHARTS", heading="Online spending by category in a country",
       cols=["Category", "2015", "2025"],
       rows=[["Electronics", "35%", "20%"],
             ["Clothing", "28%", "26%"],
             ["Groceries", "6%", "24%"],
             ["Beauty & health", "11%", "18%"],
             ["Books & media", "20%", "12%"]],
       tip="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, electronics **lost its position as the leading category**, while groceries saw the most dramatic growth. By 2025, online spending **was spread far more evenly across** the five categories.",
              "In 2015, electronics accounted for just over a third of online spending (35%), whereas groceries made up **a mere 6%**. Ten years later, the share of groceries **had quadrupled** to 24%, while electronics fell to 20%, **slipping to third place behind** clothing (26%) and groceries."]),
  dict(type="list", pill="📌 CỤM TỪ BAND 7+", heading="So sánh tỉ lệ & thứ hạng",
       items=[
        dict(t="lose its position as the leading …", d="mất vị trí dẫn đầu"),
        dict(t="a mere 6%", d="chỉ vỏn vẹn 6% – nhấn mạnh con số nhỏ"),
        dict(t="quadruple (to …)", d="tăng gấp bốn lần"),
        dict(t="slip to third place behind …", d="tụt xuống vị trí thứ ba, sau …"),
        dict(t="be spread more evenly across …", d="được phân bổ đều hơn giữa …"),
       ]),
 ],
 caption="""🛍️ BÀI MẪU WRITING TASK 1 – PIE CHARTS: MUA SẮM ONLINE 2015 VS 2025

Đề: Hai biểu đồ tròn thể hiện tỉ lệ chi tiêu mua sắm online theo 5 nhóm hàng ở một quốc gia năm 2015 và 2025. (Số liệu minh hoạ)

Cách viết overview cho 2 pie charts: tìm thay đổi về THỨ HẠNG và mức độ phân bổ.
→ Electronics mất vị trí dẫn đầu; groceries tăng mạnh nhất; năm 2025 chi tiêu chia đều hơn giữa các nhóm.

Body 1: ghép nhóm giảm mạnh (electronics) với nhóm tăng mạnh (groceries) để so sánh.

Cụm từ Band 7+ nên học:
• lose its position as the leading category
• a mere 6%
• quadruple (to …)
• slip to third place behind …
• be spread more evenly across …

⚠️ Lỗi hay gặp: viết “Electronics decreased from 35% to 20%”. Thứ giảm là TỈ LỆ CHI TIÊU cho electronics → “the share of spending on electronics fell…”.

👉 Thử viết Body 2 (Beauty & health, Books & media) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“Spending on beauty and health products also grew, rising from 11% to 18%. By contrast, the proportion spent on books and media fell from 20% to 12%, making it the smallest category in 2025.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 11/04 – Thử thách: từ gần nghĩa chủ đề Science ----------------
post("2027-04-11", "thu-thach-tu-gan-nghia-science", "quiz", "ink",
 "Thử thách 8 câu: chọn từ đúng sắc thái chủ đề Science",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu Science:\n**từ gần nghĩa**\nchọn đúng sắc thái",
       sub="Cả 3 đáp án đều “có vẻ đúng” – chỉ một từ hợp với ngữ cảnh học thuật.",
       tags=["Writing Task 2", "Reading"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **chính xác nhất**",
       qs=[dict(q="The results ______ that exercise may slow memory loss, but more studies are needed.", opts=["prove", "suggest", "confirm"]),
           dict(q="Penicillin was ______ by Alexander Fleming in 1928.", opts=["invented", "discovered", "created"]),
           dict(q="Researchers ______ out a series of experiments on 200 volunteers.", opts=["carried", "made", "did"]),
           dict(q="The study's ______ were published in a leading science journal.", opts=["finds", "foundings", "findings"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="The study was ______ by a drug company, which raised questions about bias.", opts=["paid", "funded", "spent"]),
           dict(q="The theory was widely ______ by other scientists when it was first published.", opts=["criticised", "blamed", "accused"]),
           dict(q="Animal testing remains a highly ______ issue.", opts=["arguable", "debating", "controversial"]),
           dict(q="The experiment was repeated because the sample size was too ______.", opts=["little", "small", "short"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="Cặp từ dễ nhầm chủ đề Science",
       cols=["Từ", "Dùng khi"],
       rows=[["suggest / indicate", "kết quả chưa chắc chắn hoàn toàn"],
             ["prove", "đã chứng minh chắc chắn – rất ít dùng"],
             ["discover / invent", "tìm ra cái có sẵn / tạo ra cái mới"],
             ["findings", "kết quả nghiên cứu – không nói “finds”"],
             ["a small / large sample", "cỡ mẫu – không nói “little sample”"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU TỪ GẦN NGHĨA CHỦ ĐỀ SCIENCE

Ở band 7+, giám khảo chú ý đến SẮC THÁI: “prove” và “suggest” đều nói về kết quả nghiên cứu, nhưng một từ khẳng định chắc chắn, một từ thận trọng. Dùng sai là câu lập luận mất độ chính xác ngay.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 điểm đáng lưu:
• suggest / indicate – khi kết quả chưa chắc chắn hoàn toàn
• prove – chỉ dùng khi đã chứng minh chắc chắn
• discover (tìm ra cái có sẵn) ≠ invent (tạo ra cái mới)
• findings – kết quả nghiên cứu (không nói “finds”)
• a small sample – không nói “little sample”

💡 Mẹo: trong Writing Task 2, “Research suggests that…” an toàn hơn nhiều so với “Research proves that…”.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. B – suggest (kết quả chưa chắc chắn: “more studies are needed”)
2. B – discovered (penicillin có sẵn trong tự nhiên)
3. A – carried out experiments
4. C – findings (kết quả nghiên cứu)
5. B – funded
6. A – criticised (blame / accuse đi với người + for / of)
7. C – controversial
8. B – small (a small sample size)""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 12/04 – Ngữ pháp: lượng từ ----------------
post("2027-04-12", "luong-tu-few-little-much-many", "grammar", "navy",
 "Lượng từ few / a few, little / a little, much / many: 4 quy tắc dùng đúng",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔢",
       title="a few hay few?\n**much** hay **many**?\nNói sao cho đúng",
       sub="4 quy tắc lượng từ cơ bản – sửa ngay lỗi band 5 trong Speaking & Writing.",
       tags=["Speaking", "Writing"]),
  dict(type="compare", pill="① MANY / MUCH  •  ② A LOT OF",
       heading="Đếm được hay **không đếm được**?",
       rows=[
        dict(label="① many + N số nhiều  •  much + N không đếm được",
             bad="There isn't many space in my flat for a pet.",
             good="There isn't **much** space in my flat for a pet.",
             note="space, time, money, homework → much; books, pets, shops → many."),
        dict(label="② Câu khẳng định: a lot of tự nhiên hơn much",
             bad="I spend much money on snacks every week.",
             good="I spend **a lot of** money on snacks every week.",
             note="much thường dùng trong câu phủ định, câu hỏi: How much…? / not much…"),
       ]),
  dict(type="compare", pill="③ A LITTLE / LITTLE  •  ④ FEW / LITTLE",
       heading="Dễ nhầm nhất: **few** và **little**",
       rows=[
        dict(label="③ a little = một chút (đủ dùng)  •  little = rất ít",
             bad="I have little free time today, so let's go shopping together!",
             good="I have **a little** free time today, so let's go shopping together!",
             note="Câu mang ý tích cực (vẫn có thời gian để đi) → a little."),
        dict(label="④ few + N đếm được  •  little + N không đếm được",
             bad="There are very little green spaces in my city.",
             good="There are very **few** green spaces in my city.",
             note="few parks, few shops; little time, little money."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chọn từ đúng",
       instr="Chọn 1 từ trong ngoặc.",
       qs=["How (much / many) bags of rice did you buy?",
           "Hurry up! We only have (a little / little) time before the shop closes.",
           "(Few / A few) tourists visit the village in winter, so it is very quiet.",
           "There is very (few / little) traffic in my village early in the morning."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔢 A FEW HAY FEW? MUCH HAY MANY? NÓI SAO CHO ĐÚNG

Lượng từ là phần ngữ pháp “nhỏ mà có võ”: dùng sai không chỉ mất điểm ngữ pháp mà còn có thể làm ĐỔI NGHĨA cả câu.

4 quy tắc cần nhớ:
① many + danh từ đếm được số nhiều; much + danh từ không đếm được
→ There isn't much space in my flat.
② Câu khẳng định: dùng a lot of thay cho much
→ I spend a lot of money on snacks.
③ a little = một chút (ý tích cực); little = rất ít, gần như không có
→ I have a little free time today, so let's go shopping!
④ few + danh từ đếm được; little + danh từ không đếm được
→ There are very few green spaces in my city.

⚠️ Lỗi hay gặp: “There are very little parks…” → parks đếm được → very FEW parks.

💡 Mẹo: hỏi “có đếm được không?” trước, rồi mới hỏi “ý tích cực hay tiêu cực?” để chọn có “a” hay không.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. many (bags – đếm được)
2. a little (only a little = chỉ còn một chút)
3. Few (rất ít khách → làng rất yên tĩnh)
4. little (traffic – không đếm được)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 13/04 – Từ vựng: Globalisation ----------------
post("2027-04-13", "tu-vung-globalisation-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Globalisation Band 7: lợi ích và mặt trái",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🌐",
       title="Chủ đề\n**Globalisation**\n6 cụm từ Band 7",
       sub="Nói được cả mặt lợi lẫn mặt hại của toàn cầu hoá – cho Task 2 và Speaking Part 3.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Mặt **tích cực**", items=[
       dict(w="multinational corporations", pos="(n)", vi="các tập đoàn đa quốc gia",
            col=["large multinational corporations"],
            ex="**Multinational corporations** have created thousands of jobs in developing countries."),
       dict(w="cross-cultural exchange", pos="(n)", vi="giao lưu văn hoá",
            col=["promote cross-cultural exchange"],
            ex="Student exchange programmes **promote cross-cultural exchange** and mutual understanding."),
       dict(w="a global village", pos="(n)", vi="“ngôi làng toàn cầu” – thế giới kết nối chặt chẽ",
            col=["the world has become a global village"],
            ex="Thanks to the Internet, **the world has become a global village**."),
  ]),
  dict(type="vocab", heading="Mặt **trái**", items=[
       dict(w="cultural homogenisation", pos="(n)", vi="sự đồng nhất hoá văn hoá",
            col=["lead to cultural homogenisation"],
            ex="Critics argue that globalisation **leads to cultural homogenisation**, as cities start to look alike."),
       dict(w="exploit cheap labour", pos="(phrase)", vi="bóc lột lao động giá rẻ",
            col=["exploit cheap labour"],
            ex="Some factories **exploit cheap labour** to keep their prices low."),
       dict(w="brain drain", pos="(n)", vi="“chảy máu chất xám”",
            col=["suffer from brain drain"],
            ex="Poorer countries often **suffer from brain drain** as skilled workers move abroad."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="multinational corporations • cultural homogenisation • a global village • exploit cheap labour",
       qs=["When every high street has the same shops, it is a clear sign of ______.",
           "Many ______ move their factories to countries where wages are lower.",
           "With video calls and social media, the world feels like ______.",
           "Firms that ______ often pay workers far less than a living wage."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🌐 CHỦ ĐỀ GLOBALISATION: 6 CỤM TỪ BAND 7 CHO CẢ HAI MẶT

Toàn cầu hoá là đề “hai mặt” kinh điển của Task 2: bạn cần từ vựng cho cả lợi ích lẫn tác hại để lập luận cân bằng.

Mặt tích cực:
• multinational corporations – các tập đoàn đa quốc gia
• promote cross-cultural exchange – thúc đẩy giao lưu văn hoá
• the world has become a global village – thế giới thành “ngôi làng toàn cầu”

Mặt trái:
• lead to cultural homogenisation – dẫn đến đồng nhất hoá văn hoá
• exploit cheap labour – bóc lột lao động giá rẻ
• suffer from brain drain – bị “chảy máu chất xám”

⚠️ Lỗi hay gặp: viết “globalization make…”. Globalisation là danh từ không đếm được → globalisation MAKES / HAS made…

💡 “Globalisation” (Anh – Anh) hay “globalization” (Anh – Mỹ) đều được, miễn dùng thống nhất cả bài.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. cultural homogenisation
2. multinational corporations
3. a global village
4. exploit cheap labour""",
 tags="#TuVungIELTS #WritingTask2"),

# ---------------- T4 14/04 – Cách làm Listening Matching ----------------
post("2027-04-14", "listening-matching-y-kien-dong-vat", "skill", "sky",
 "Listening Matching: 4 bước + transcript luyện thử chủ đề Animals",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🎧",
       title="Listening:\n**Matching**\nđừng chỉ bắt từ khoá",
       sub="Dạng nối thông tin ở Listening: 4 bước + transcript luyện thử chủ đề Animals.",
       tags=["Listening", "Animals"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc kỹ các lựa chọn A–E trước", d="gạch từ khoá, nghĩ sẵn cách nói khác: expensive → cost a fortune"),
        dict(t="Nghe theo thứ tự câu 1, 2, 3…", d="các lựa chọn A–E thì KHÔNG theo thứ tự bài nghe"),
        dict(t="Nghe hết ý, chú ý từ đổi hướng", d="but, actually, I thought… but → ý nhắc đến đầu tiên thường là bẫy"),
        dict(t="Nhớ rằng sẽ có lựa chọn thừa", d="số lựa chọn thường nhiều hơn số câu hỏi"),
       ]),
  dict(type="text", heading="Luyện thử: transcript ngắn", fs=26, label="🎧 TRANSCRIPT (tự viết)",
       paras=["**Mia:** What about the otters? People assume they're easy to film, but they only come out at night.",
              "**Tom:** And the hedgehogs? I thought we'd need a permit, but the ranger says that's fine. The problem is there are hardly any left around here.",
              "**Mia:** Owls are easy to find, but filming them needs special cameras, and those cost a fortune.",
              "**Tom:** Frogs, then? Oh wait – we can't handle them unless the park office approves it first."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Mỗi con vật gặp **vấn đề** gì?",
       instr="A. hard to see in the daytime  •  B. rare in the area\nC. expensive to film  •  D. need official permission\nE. easy to film",
       qs=["otters", "hedgehogs", "owls", "frogs"],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎧 LISTENING MATCHING: ĐỪNG CHỈ BẮT TỪ KHOÁ

Ở dạng Matching, bạn nghe nhiều người bàn luận rồi nối mỗi câu hỏi với một lựa chọn A, B, C… Khó ở chỗ người nói thường nhắc đến NHIỀU lựa chọn trước khi chốt ý thật.

4 bước:
1️⃣ Đọc kỹ các lựa chọn trước, nghĩ sẵn cách nói khác (expensive → cost a fortune)
2️⃣ Thông tin đến theo thứ tự câu hỏi; các lựa chọn thì không
3️⃣ Nghe hết ý, chú ý từ đổi hướng: but, actually, I thought… but…
4️⃣ Luôn nhớ có lựa chọn thừa

⚠️ Bẫy trong bài luyện: “People assume they're easy to film, but…” – nghe thấy “easy to film” là chọn E ngay thì sai!

💡 Paraphrase cần bắt: only come out at night = hard to see in the daytime; hardly any left = rare; unless the park office approves = need official permission.

👉 Đọc transcript rồi comment đáp án 1–4 nhé!""",
 comment="""✅ ĐÁP ÁN
1. otters – A (only come out at night)
2. hedgehogs – B (hardly any left around here; “permit” là bẫy)
3. owls – C (special cameras… cost a fortune)
4. frogs – D (unless the park office approves it)
→ E là lựa chọn thừa (bẫy ở câu 1).""",
 tags="#IELTSListening #MeoIELTS"),

# ---------------- T5 15/04 – Cụm từ: mua sắm ----------------
post("2027-04-15", "cum-tu-mua-sam-tu-nhien", "phrase", "grape",
 "6 cụm từ tự nhiên nói về mua sắm và chi tiêu cho Speaking",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="💸",
       title="Nói về **mua sắm**\nnhư người bản xứ\nkhông chỉ “buy”",
       sub="6 cụm từ tự nhiên cho Speaking Part 1–2: săn đồ hời, chi tiêu eo hẹp, mua theo cảm hứng.",
       tags=["Speaking Part 1 & 2", "Shopping"]),
  dict(type="vocab", heading="Khi **mua sắm khôn ngoan**", items=[
       dict(w="shop around", pos="(phr v)", vi="so sánh giá nhiều nơi trước khi mua",
            col=["shop around for a better deal"],
            ex="It's worth **shopping around** before you buy a new laptop."),
       dict(w="a real bargain", pos="(n)", vi="món hời",
            col=["get a real bargain"],
            ex="I got these trainers for half price – **a real bargain**!"),
       dict(w="be on a tight budget", pos="(phrase)", vi="chi tiêu eo hẹp",
            col=["be on a tight budget"],
            ex="As a student, I'm **on a tight budget**, so I rarely eat out."),
  ]),
  dict(type="vocab", heading="Khi **lỡ tay** chi tiêu", items=[
       dict(w="buy sth on impulse", pos="(phrase)", vi="mua theo cảm hứng nhất thời",
            col=["an impulse buy"],
            ex="I **bought this jacket on impulse**, and I've only worn it once."),
       dict(w="a rip-off", pos="(n, informal)", vi="giá “cắt cổ”, bị “chặt chém”",
            col=["a total rip-off"],
            ex="Twenty dollars for a coffee? That's **a total rip-off**!"),
       dict(w="go window-shopping", pos="(phrase)", vi="đi ngắm hàng, không định mua",
            col=["go window-shopping at the mall"],
            ex="On Sundays, my friends and I often **go window-shopping** at the mall."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="shop around • a rip-off • on a tight budget • on impulse",
       qs=["I'm ______ this month, so I'll cook at home instead of eating out.",
           "Don't buy the first phone you see – ______ for a better price.",
           "I bought this lamp ______, and now I don't know where to put it.",
           "Ten dollars for a bottle of water? What ______!"],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💸 NÓI VỀ MUA SẮM NHƯ NGƯỜI BẢN XỨ – KHÔNG CHỈ “BUY”

Shopping, Money, A thing you bought… là nhóm đề rất hay gặp ở Speaking Part 1–2. Thay vì chỉ “I buy…”, “It's cheap”, thử dùng các cụm tự nhiên này:

Khi mua sắm khôn ngoan:
• shop around – so sánh giá nhiều nơi trước khi mua
• a real bargain – món hời
• be on a tight budget – chi tiêu eo hẹp

Khi lỡ tay chi tiêu:
• buy sth on impulse – mua theo cảm hứng nhất thời
• a rip-off – giá “cắt cổ”
• go window-shopping – đi ngắm hàng, không định mua

⚠️ “a rip-off” là từ khẩu ngữ – rất hợp cho Speaking, nhưng không dùng trong Writing Task 2.

💡 Mẹo kéo dài câu trả lời Part 1: nêu thói quen + 1 ví dụ cụ thể. “I usually shop around before buying anything expensive. Last month, for example, I…”

👉 Món đồ bạn mua “on impulse” gần nhất là gì? Kể 1–2 câu tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. on a tight budget
2. shop around
3. on impulse
4. a rip-off""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 16/04 – Bài mẫu Writing Task 2: Globalisation ----------------
post("2027-04-16", "bai-mau-task2-toan-cau-hoa-van-hoa", "writing", "cream",
 "Bài mẫu Writing Task 2 Discuss both views: toàn cầu hoá và bản sắc văn hoá",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🗺️",
       title="Toàn cầu hoá:\n**Discuss both views**\nviết Band 8 thế nào?",
       sub="Đề tự soạn + dàn ý + đoạn thân bài mẫu, tô sẵn cụm từ & cấu trúc dùng lại được.",
       tags=["Writing Task 2", "Globalisation"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people believe globalisation is erasing the cultural identity of individual nations. Others argue that it allows local cultures to reach a wider audience. Discuss both views and give your opinion.__",
              "**Body 1 – Lo ngại:** chuỗi thương hiệu, phim ảnh toàn cầu → thị hiếu ngày càng giống nhau.",
              "**Body 2 – Cơ hội (quan điểm người viết):** nền tảng số đưa âm nhạc, ẩm thực địa phương ra thế giới."]),
  dict(type="text", heading="Thân bài 2 – **Quan điểm người viết**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**That said, I would argue that** globalisation has given local cultures **a stage they never had before**. Streaming platforms allow a folk musician from a remote province to **reach a global audience** without the backing of a major record label. Similarly, the worldwide popularity of dishes such as phở has **sparked genuine curiosity about** Vietnamese culture as a whole.",
              "**Far from erasing** national identity, global exposure can actually strengthen it, as people **take renewed pride in** traditions that the rest of the world finds worth celebrating."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Culture & Globalisation",
       items=[
        dict(t="That said, I would argue that …", d="chuyển sang quan điểm của mình – mềm mà chắc"),
        dict(t="give sth a stage it never had before", d="tạo cho … cơ hội thể hiện chưa từng có"),
        dict(t="reach a global audience", d="tiếp cận khán giả toàn cầu"),
        dict(t="spark genuine curiosity about …", d="khơi gợi sự tò mò thực sự về …"),
        dict(t="Far from V-ing …, X can actually …", d="không những không …, X còn …"),
       ]),
 ],
 caption="""🗺️ BÀI MẪU WRITING TASK 2: TOÀN CẦU HOÁ CÓ XOÁ NHOÀ BẢN SẮC?

Đề (tự soạn): Some people believe globalisation is erasing the cultural identity of individual nations. Others argue that it allows local cultures to reach a wider audience. Discuss both views and give your opinion.

Dàn ý gọn:
• Body 1 – Quan điểm lo ngại: thương hiệu, phim ảnh toàn cầu khiến thị hiếu ngày càng giống nhau
• Body 2 – Quan điểm người viết: nền tảng số giúp văn hoá địa phương vươn ra thế giới

Điểm hay của đoạn thân bài mẫu:
• Chuyển ý mượt sang quan điểm cá nhân: That said, I would argue that…
• Ví dụ cụ thể, gần gũi: nhạc dân gian, phở
• Câu kết đoạn đảo ngược lập luận đối lập: Far from erasing national identity, …

⚠️ Lỗi hay gặp: viết đoạn quan điểm đối lập dài và hay hơn cả đoạn quan điểm của mình. Đoạn trình bày ý kiến của bạn nên là đoạn có lập luận chặt chẽ và ví dụ thuyết phục nhất.

👉 Thử viết câu chủ đề cho Body 1 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“Those who see globalisation as a threat point out that a handful of global brands and Hollywood films now dominate markets almost everywhere, gradually narrowing young people's tastes.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 17/04 – Bài mẫu Writing Task 2: cho trẻ học tiếng Anh sớm ----------------
post("2027-04-17", "bai-mau-task2-hoc-tieng-anh-som", "writing", "cream",
 "Bài mẫu Writing Task 2 Positive/Negative: cho trẻ học tiếng Anh từ rất sớm",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🔤",
       title="Cho con học tiếng Anh\n**từ rất sớm**:\ntốt hay không?",
       sub="Đề tự soạn dạng Positive/Negative + dàn ý + đoạn thân bài mẫu dễ hiểu, dễ học theo.",
       tags=["Writing Task 2", "Language learning"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Many parents now send their children to English classes before they can even read in their mother tongue. Is this a positive or negative development?__",
              "**Quan điểm:** tích cực là chính, nếu trẻ được học vui, vừa sức.",
              "**Body 1 – Tích cực:** trẻ bắt chước âm rất tự nhiên, không sợ sai, tự tin từ sớm.",
              "**Body 2 – Lưu ý:** học quá nhiều dễ gây áp lực, thiếu thời gian cho tiếng mẹ đẻ."]),
  dict(type="text", heading="Thân bài 1 – **Mặt tích cực**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**The main advantage of** learning English early **is that** young children can imitate new sounds very easily. **For example**, a six-year-old who listens to English songs every day can often copy the pronunciation better than a teenager.",
              "**In addition**, small children are **less afraid of making mistakes**, so they are more willing to speak. **As a result**, they **build confidence in** the language from an early age, which makes later learning much easier."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Positive/Negative",
       items=[
        dict(t="The main advantage of … is that …", d="mở đoạn lợi ích – rõ ràng, dễ dùng"),
        dict(t="For example, …", d="đưa ví dụ cụ thể ngay sau ý chính"),
        dict(t="be less afraid of making mistakes", d="ít sợ mắc lỗi hơn"),
        dict(t="As a result, …", d="nêu kết quả của ý vừa nói"),
        dict(t="build confidence in …", d="xây dựng sự tự tin với …"),
       ]),
 ],
 caption="""🔤 BÀI MẪU WRITING TASK 2: CHO CON HỌC TIẾNG ANH TỪ RẤT SỚM – TỐT HAY KHÔNG?

Đề (tự soạn): Many parents now send their children to English classes before they can even read in their mother tongue. Is this a positive or negative development?

Dàn ý gọn:
• Quan điểm: tích cực là chính, nếu trẻ được học vui, vừa sức
• Body 1 – Tích cực: bắt chước âm tự nhiên, không sợ sai, tự tin từ sớm
• Body 2 – Lưu ý: học quá nhiều dễ áp lực, thiếu thời gian cho tiếng mẹ đẻ

Đoạn thân bài mẫu đi theo khung dễ học: Ý chính → Ví dụ → Ý phụ → Kết quả. Câu không cần dài hay khó, chỉ cần rõ ràng và nối ý mạch lạc.

⚠️ Lỗi dùng từ hay gặp: “mother language”. Cách nói tự nhiên là mother tongue, first language hoặc native language.

👉 Thử viết 2–3 câu cho Body 2 (mặt cần lưu ý) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“However, if children spend too many hours in extra classes, they may feel stressed and lose interest in learning. They may also have less time to read in Vietnamese, which is just as important for their development.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 18/04 – Thử thách word form ----------------
post("2027-04-18", "thu-thach-word-form-globalisation", "quiz", "ink",
 "Thử thách 8 câu: điền dạng đúng của từ chủ đề Globalisation & Shopping",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu word form:\n**chọn đúng dạng từ**\nđúng hết không?",
       sub="Danh từ, tính từ hay trạng từ? Chủ đề Globalisation & Shopping.",
       tags=["Writing Task 2", "Speaking"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Điền **dạng đúng** của từ in hoa",
       qs=["Globalisation has brought huge ______ benefits to poorer countries. (ECONOMY)",
           "Online shopping has become ______ popular among older people. (INCREASE)",
           "Household ______ of plastic has risen sharply. (CONSUME)",
           "Tourists often prefer ______ made souvenirs to mass-produced ones. (LOCAL)"]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["Some brands are criticised for the ______ of workers in poorer countries. (EXPLOIT)",
           "Cheap flights have made travel far more ______ for ordinary people. (AFFORD)",
           "The company's products are now sold ______. (WORLD)",
           "Critics say global chains make towns look ______ similar. (STRIKE)"],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 ĐUÔI TỪ HAY GẶP", heading="Nhìn đuôi – đoán loại từ",
       cols=["Đuôi", "Loại từ – ví dụ"],
       rows=[["-tion / -ment / -ity", "danh từ: consumption, exploitation"],
             ["-ic / -able / -ive", "tính từ: economic, affordable"],
             ["-ly", "trạng từ: increasingly, locally"],
             ["-er / -or", "người: consumer, investor"],
             ["-wide", "khắp …: worldwide, nationwide"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU WORD FORM

Biết nghĩa nhưng dùng sai DẠNG TỪ là lỗi cực kỳ phổ biến ở band 5.5–6: “economy benefits”, “increase popular”, “local made”… Giám khảo chấm lỗi này ở cả Lexical Resource.

Luật chơi: điền dạng đúng của từ in hoa vào chỗ trống. Làm xong comment số câu bạn đúng nhé!

Cách đoán loại từ cần điền:
• Trước danh từ → tính từ: huge ECONOMIC benefits
• Trước tính từ → trạng từ: INCREASINGLY popular, STRIKINGLY similar
• Sau mạo từ / tính từ → danh từ: the EXPLOITATION of workers
• Sau động từ, cuối câu → thường là trạng từ: sold WORLDWIDE

⚠️ Bẫy: economic (thuộc về kinh tế) ≠ economical (tiết kiệm). “Economic benefits” mới là lợi ích kinh tế.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. economic
2. increasingly
3. consumption
4. locally (locally made = sản xuất tại địa phương)
5. exploitation
6. affordable
7. worldwide
8. strikingly""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 19/04 – Ngữ pháp: câu tường thuật trong Speaking ----------------
post("2027-04-19", "cau-tuong-thuat-speaking", "grammar", "navy",
 "Câu tường thuật trong Speaking: 4 quy tắc kể lại lời người khác",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="💬",
       title="“My mum said me…”?\n**Câu tường thuật**\nnói sao cho đúng",
       sub="4 quy tắc kể lại lời người khác – rất cần cho Speaking Part 2 khi kể chuyện.",
       tags=["Speaking Part 2", "Speaking Part 3"]),
  dict(type="compare", pill="① SAY / TELL  •  ② LÙI THÌ",
       heading="Lỗi **hay gặp nhất** khi kể lại lời ai đó",
       rows=[
        dict(label="① tell + người + (that)…  •  say + (that)…",
             bad="My teacher said me that I should read more English news.",
             good="My teacher **told me** that I should read more English news.",
             note="say không đi thẳng với người: said that… / said to me that…"),
        dict(label="② Lời nói trong quá khứ → lùi thì",
             bad="The examiner said I can start speaking now.",
             good="The examiner said I **could** start speaking.",
             note="can → could, will → would, is → was. Bỏ “now”, “today” nếu không còn đúng."),
       ]),
  dict(type="compare", pill="③ CÂU HỎI  •  ④ LỜI KHUYÊN, YÊU CẦU",
       heading="Tường thuật **câu hỏi** và **lời dặn**",
       rows=[
        dict(label="③ Câu hỏi tường thuật: KHÔNG đảo trợ động từ",
             bad="She asked me where did I buy my bike.",
             good="She asked me **where I bought** my bike.",
             note="Câu hỏi Yes/No → asked (me) if / whether: She asked if I liked it."),
        dict(label="④ Lời khuyên, yêu cầu → tell / ask / advise + sb + (not) to V",
             bad="My coach told me don't give up.",
             good="My coach told me **not to give up**.",
             note="Phủ định: not đứng TRƯỚC to V."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chuyển sang câu tường thuật",
       instr="Viết tiếp phần còn thiếu.",
       qs=["“I will call you tonight.” → She said ______.",
           "“Do you live near here?” → He asked me ______.",
           "“Don't be late.” → My mum told me ______.",
           "“What's your favourite subject?” → The examiner asked me ______."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💬 “MY MUM SAID ME…”? CÂU TƯỜNG THUẬT NÓI SAO CHO ĐÚNG

Khi kể chuyện trong Speaking Part 2 (a piece of advice, a conversation, a time someone helped you…), bạn sẽ liên tục phải kể lại lời người khác. Đây là chỗ lỗi ngữ pháp xuất hiện dày đặc.

4 quy tắc cần nhớ:
① tell + người: My teacher TOLD ME that… (không nói “said me”)
② Lời nói trong quá khứ → lùi thì: can → could, will → would
③ Câu hỏi tường thuật không đảo trợ động từ: She asked me where I bought my bike.
④ Lời khuyên, yêu cầu: told / asked / advised me (not) to V

⚠️ Lỗi hay gặp: “She asked me what is my name.” → She asked me what my name was.

💡 Mẹo Speaking: thay “said” bằng động từ có nghĩa hơn khi phù hợp: advised me to…, reminded me to…, promised to…, warned me not to…

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. She said (that) she would call me that night.
2. He asked me if / whether I lived near there.
3. My mum told me not to be late.
4. The examiner asked me what my favourite subject was.
(Câu 1, 2: nếu kể lại ngay trong ngày, giữ “tonight / here” vẫn được.)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 20/04 – Từ vựng: Shopping & consumerism ----------------
post("2027-04-20", "tu-vung-consumerism-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Shopping & consumerism Band 7 cho Task 2",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🏷️",
       title="Chủ đề **Consumerism**\n6 cụm từ Band 7\ncho Task 2",
       sub="Bàn về văn hoá tiêu dùng, mua sắm quá đà – collocation chuẩn + câu ví dụ học thuật.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Vì sao ta **mua nhiều**?", items=[
       dict(w="consumer culture", pos="(n)", vi="văn hoá tiêu dùng",
            col=["a consumer culture driven by advertising"],
            ex="In **a consumer culture**, people are often judged by what they own."),
       dict(w="disposable income", pos="(n)", vi="thu nhập khả dụng (tiền còn lại để chi tiêu)",
            col=["have more disposable income"],
            ex="As **disposable income** rises, young people spend more on gadgets and travel."),
       dict(w="fuel demand for", pos="(phrase)", vi="thúc đẩy nhu cầu về",
            col=["fuel demand for luxury goods"],
            ex="Social media influencers **fuel demand for** products people do not really need."),
  ]),
  dict(type="vocab", heading="Hệ quả & **giải pháp**", items=[
       dict(w="materialistic", pos="(adj)", vi="coi trọng vật chất",
            col=["a materialistic society", "become increasingly materialistic"],
            ex="Some argue that children are **becoming increasingly materialistic**."),
       dict(w="planned obsolescence", pos="(n)", vi="chiến lược cố ý làm sản phẩm nhanh lỗi thời",
            col=["the practice of planned obsolescence"],
            ex="**Planned obsolescence** pushes consumers to replace their phones every few years."),
       dict(w="live within your means", pos="(phrase)", vi="chi tiêu trong khả năng của mình",
            col=["learn to live within their means"],
            ex="Schools should teach teenagers how to **live within their means**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="disposable income • materialistic • planned obsolescence • live within their means",
       qs=["Families with little ______ have to think carefully before buying anything.",
           "Printers that stop working after two years are a classic example of ______.",
           "Young people who use credit cards must learn to ______.",
           "A ______ person often believes that happiness comes from owning more things."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏷️ CHỦ ĐỀ CONSUMERISM: 6 CỤM TỪ BAND 7 CHO TASK 2

Đề về văn hoá tiêu dùng (“People buy more than they need”, “Advertising and children”, “Throwaway society”…) rất hay gặp trong Task 2. Đây là 6 cụm giúp bạn lập luận sắc hơn “people buy too much”.

Vì sao ta mua nhiều:
• consumer culture – văn hoá tiêu dùng
• disposable income – thu nhập khả dụng
• fuel demand for … – thúc đẩy nhu cầu về …

Hệ quả & giải pháp:
• materialistic – coi trọng vật chất
• planned obsolescence – cố ý làm sản phẩm nhanh lỗi thời
• live within your means – chi tiêu trong khả năng

⚠️ Lỗi hay gặp: “disposable income” KHÔNG phải thu nhập “dùng một lần”. Đó là phần tiền còn lại sau thuế và các khoản chi thiết yếu.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. disposable income
2. planned obsolescence
3. live within their means
4. materialistic""",
 tags="#TuVungIELTS #WritingTask2"),

# ---------------- T4 21/04 – Nâng band câu: Animals & wildlife ----------------
post("2027-04-21", "nang-band-cau-dong-vat-hoang-da", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề Wildlife từ 6.5 lên 8",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🐘",
       title="Cùng một ý\nBand 6.5 → **Band 8**\nchủ đề Wildlife",
       sub="Writing Task 2 – bảo vệ động vật hoang dã. Từ câu “đúng” đến câu “sắc”.",
       tags=["Writing Task 2", "Animals & wildlife"]),
  dict(type="ladder", heading="Ý 1: Phá rừng đe doạ **động vật hoang dã**",
       steps=[
        dict(band="6.5", text="Cutting down forests destroys the homes of many wild animals.", why="đúng, rõ – nhưng từ vựng phổ thông"),
        dict(band="7.0", text="Deforestation leads to habitat loss, pushing many species towards extinction.", why="collocation chủ đề + cụm V-ing nêu hệ quả"),
        dict(band="8.0", text="**The relentless clearing of** forests for farmland **deprives** countless species **of** their natural habitat, **leaving many on the brink of extinction**.", why="nêu rõ nguyên nhân (for farmland) + deprive sb of + cụm hệ quả"),
       ]),
  dict(type="ladder", heading="Ý 2: Nên **mạnh tay** với nạn buôn bán động vật",
       steps=[
        dict(band="6.5", text="Governments should stop people from buying and selling wild animals.", why="đúng, nhưng giải pháp chung chung"),
        dict(band="7.0", text="Stricter penalties are needed to deter people from trading in endangered species.", why="deter sb from + trade in – chính xác hơn"),
        dict(band="8.0", text="**Tougher penalties alone are unlikely to** end the illegal wildlife trade **unless they are coupled with** efforts to **reduce demand at its source**.", why="hedging + giải pháp hai tầng (luật + nhu cầu)"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước từ 6.5 lên 8",
       items=[
        dict(t="Gọi đúng tên nguyên nhân", d="cutting down forests → the relentless clearing of forests for farmland"),
        dict(t="Dùng cấu trúc động từ học thuật", d="deprive sb of sth / deter sb from V-ing"),
        dict(t="Thừa nhận giới hạn của giải pháp", d="… alone are unlikely to … unless they are coupled with …"),
        dict(t="Thử: nâng câu “Many people keep wild animals as pets, which is bad.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🐘 TỪ BAND 6.5 LÊN 8: CHỦ ĐỀ WILDLIFE KHÁC NHAU Ở ĐÂU?

Ở band 6.5, câu của bạn đã đúng và rõ. Để lên 7.5–8, cần lập luận chính xác hơn – không phải nhồi thêm từ khó.

3 điểm khác biệt:

1️⃣ Gọi đúng tên nguyên nhân
“cutting down forests” → “the relentless clearing of forests for farmland”

2️⃣ Cấu trúc động từ học thuật
deprive species of their natural habitat / deter people from trading in endangered species

3️⃣ Thừa nhận giới hạn của giải pháp
“Tougher penalties alone are unlikely to end… unless they are coupled with efforts to reduce demand at its source.”

⚠️ Đừng viết “animals will extinct”. Extinct là TÍNH TỪ → become extinct / face extinction / be on the brink of extinction.

✍️ Thử thách: nâng câu “Many people keep wild animals as pets, which is bad.” lên Band 8 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 8:
“The growing fashion for keeping exotic animals as pets not only causes considerable suffering to the animals themselves but may also fuel the illegal trade that is pushing many species towards extinction.”
→ Cụ thể (exotic animals) + hai hệ quả (not only… but also) + hedging (may).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 22/04 – Bài mẫu Speaking Part 1: Animals & pets ----------------
post("2027-04-22", "speaking-part1-animals-pets", "speaking", "grape",
 "Bài mẫu Speaking Part 1: Animals & Pets",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🐶",
       title="Part 1:\n**Animals & Pets**\ntrả lời tự nhiên",
       sub="4 câu hỏi Part 1 hay gặp + câu trả lời mẫu dễ học, tô sẵn cụm từ dùng lại được.",
       tags=["Speaking Part 1", "Animals"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Do you have a pet?__",
              "Yes, I've got a cat called Mochi. She sleeps most of the day, but she always **comes running** when I open her food. She really **keeps me company** when I study late.",
              "__Q: What's your favourite animal?__",
              "Probably elephants. I saw some in a national park last year, and I was **amazed by** how gentle they were. They seem to **look after** each other like a family."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Did you have any pets when you were a child?__",
              "Yes, we had a dog when I was little. I **was in charge of** walking him after school, so I guess he taught me to be more responsible.",
              "__Q: Do people in your country like keeping pets?__",
              "Definitely, especially in big cities. More and more young people **treat their pets like family** – they buy them clothes and even **throw them birthday parties**!"]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho chủ đề Animals & Pets",
       items=[
        dict(t="keep sb company", d="bầu bạn, làm bạn với ai"),
        dict(t="come running", d="chạy ngay đến (khi được gọi)"),
        dict(t="be amazed by …", d="ngạc nhiên, thán phục vì …"),
        dict(t="be in charge of + V-ing", d="phụ trách việc …"),
        dict(t="treat sb like family", d="đối xử như người nhà"),
       ]),
 ],
 caption="""🐶 BÀI MẪU SPEAKING PART 1: ANIMALS & PETS

Animals, Pets là chủ đề Part 1 rất quen thuộc. Câu hỏi dễ, nhưng nhiều bạn chỉ trả lời “Yes, I have a dog. It's cute.” rồi dừng.

4 câu hỏi mẫu:
• Do you have a pet?
• What's your favourite animal?
• Did you have any pets when you were a child?
• Do people in your country like keeping pets?

Công thức trả lời Part 1: trả lời thẳng → 1 chi tiết cụ thể (tên, thói quen của con vật) → 1 cảm xúc hoặc lý do. 2–3 câu là đủ.

Cụm từ đáng “mượn”: keep sb company • come running • be amazed by • be in charge of + V-ing • treat sb like family

⚠️ Lỗi hay gặp: “I raise a cat.” → người bản xứ thường nói “I have / I've got a cat”. “Raise” dùng cho việc nuôi con hoặc chăn nuôi gia súc.

👉 Bạn có nuôi thú cưng không? Trả lời câu 1 bằng 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Gợi ý luyện tập: trả lời câu “Would you like to have a pet in the future?” và dùng ít nhất 2 cụm trong bài (ví dụ: keep me company, be in charge of).""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T6 23/04 – Writing Task 2: lập dàn ý 5 phút ----------------
post("2027-04-23", "writing-task2-lap-dan-y-5-phut", "skill", "sky",
 "Writing Task 2: lập dàn ý trong 5 phút để không lạc đề (chủ đề Language learning)",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🧱",
       title="Task 2 hay lạc đề?\n**Lập dàn ý 5 phút**\ntrước khi viết",
       sub="4 bước lập dàn ý nhanh, giữ bài đúng hướng – minh hoạ với đề về học ngoại ngữ qua app.",
       tags=["Writing Task 2", "Language learning"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="5 phút đầu tiên làm gì?",
       items=[
        dict(t="Gạch chân chủ đề + yêu cầu của đề", d="apps vs classroom • as effective as • To what extent → nêu mức độ đồng ý"),
        dict(t="Chốt quan điểm trong 1 câu", d="phần lớn không đồng ý: app hữu ích nhưng chưa thay được lớp học"),
        dict(t="Mỗi thân bài: 1 ý chính + 1 ví dụ", d="chỉ ghi từ khoá, không viết câu hoàn chỉnh"),
        dict(t="Soát lại: mọi ý có trả lời ĐÚNG câu hỏi?", d="ý nào không giúp trả lời “app có hiệu quả bằng lớp học không?” → bỏ"),
       ]),
  dict(type="text", heading="Ví dụ: dàn ý trong **5 phút**", fs=26, label="📝 DÀN Ý MẪU (tự soạn)",
       paras=["__Some people think learning a language through apps is as effective as learning in a classroom. To what extent do you agree or disagree?__",
              "**Quan điểm:** disagree phần lớn",
              "**Body 1 (nhượng bộ):** apps → practise anytime, short bursts | VD: 20 new words on the bus",
              "**Body 2 (lý do chính):** classroom → instant feedback, real conversation | VD: teacher corrects pronunciation",
              "**Kết bài:** apps = useful supplement, not a replacement"]),
  dict(type="list", pill="⚠️ LỖI BẪY", heading="Vì sao bài viết bị lạc hướng?",
       items=[
        dict(t="Bỏ qua bước lập dàn ý", d="viết đến giữa bài mới đổi quan điểm"),
        dict(t="Dàn ý quá chi tiết", d="viết nháp cả câu → không đủ thời gian viết bài"),
        dict(t="Ý hay nhưng lệch đề", d="bàn “dùng app hại mắt” – không liên quan đến HIỆU QUẢ học"),
        dict(t="Thử: lập dàn ý cho đề “Living abroad is the only way to become fluent in a foreign language.”", d="Comment dàn ý của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🧱 TASK 2 HAY LẠC ĐỀ? LẬP DÀN Ý 5 PHÚT TRƯỚC KHI VIẾT

Nhiều bạn vừa đọc đề xong là viết ngay vì sợ thiếu thời gian. Kết quả: viết đến giữa bài mới đổi ý, hoặc có những đoạn rất hay nhưng… không trả lời câu hỏi. Dành khoảng 5 phút lập dàn ý giúp bạn tiết kiệm thời gian hơn rất nhiều.

4 bước:
1️⃣ Gạch chân chủ đề + yêu cầu của đề (To what extent → phải nêu mức độ đồng ý)
2️⃣ Chốt quan điểm trong 1 câu
3️⃣ Mỗi thân bài: 1 ý chính + 1 ví dụ – chỉ ghi từ khoá
4️⃣ Soát lại: ý nào không giúp trả lời câu hỏi thì bỏ

⚠️ Bẫy: đề hỏi về HIỆU QUẢ học (as effective as), nhưng bài lại bàn “dùng app nhiều hại mắt” – ý đúng nhưng lệch đề, Task Response sẽ bị ảnh hưởng.

💡 Mẹo: viết dàn ý bằng cả tiếng Anh lẫn tiếng Việt đều được – miễn là nhanh và bạn đọc hiểu.

👉 Thử lập dàn ý cho đề “Living abroad is the only way to become fluent in a foreign language.” và comment bên dưới nhé!""",
 comment="""💡 Gợi ý dàn ý:
• Quan điểm: disagree – sống ở nước ngoài giúp nhanh hơn, nhưng không phải cách DUY NHẤT
• Body 1 (nhượng bộ): living abroad → daily exposure, real situations | VD: du học sinh nghe tiếng Anh cả ngày
• Body 2 (lý do chính): online resources, conversation clubs, films → fluency at home | VD: người học thành thạo nhờ podcast + nói với bạn qua video call
• Kết bài: helpful, but not essential""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 24/04 – Bài mẫu Task 1 Table: học ngoại ngữ ----------------
post("2027-04-24", "task1-table-hoc-ngoai-ngu", "task1", "sky",
 "Bài mẫu Writing Task 1 Table: số học viên 5 khoá ngoại ngữ năm 2015 và 2025",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🗣️",
       title="Table:\n**Học ngoại ngữ**\n2015 vs 2025",
       sub="Bảng số liệu nhiều hàng – chọn ý nào cho overview, so sánh thế nào cho gọn.",
       tags=["Writing Task 1", "Table"]),
  dict(type="table", pill="ĐỀ BÀI – TABLE", heading="Learners enrolled at a city language centre",
       cols=["Language", "2015", "2025"],
       rows=[["English", "1,200", "1,500"],
             ["Chinese", "300", "650"],
             ["Japanese", "400", "550"],
             ["Korean", "150", "900"],
             ["French", "250", "200"]],
       tip="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, English remained the most popular language in both years, but Korean **recorded the most striking growth**. French was **the only course to lose learners**.",
              "In 2015, English **attracted** 1,200 learners, **far ahead of** Japanese, the second most popular choice (400). By 2025, the figure for English **had climbed to** 1,500. The most remarkable change, however, was in Korean, which **soared sixfold** from just 150 to 900, **propelling it into second place**."]),
  dict(type="list", pill="📌 CỤM TỪ BAND 7+", heading="Mô tả bảng nhiều hàng",
       items=[
        dict(t="record the most striking growth", d="có mức tăng ấn tượng nhất"),
        dict(t="attract X learners", d="thu hút X người học"),
        dict(t="far ahead of …", d="bỏ xa …"),
        dict(t="soar sixfold (from … to …)", d="tăng vọt gấp sáu lần"),
        dict(t="propel sth into second place", d="đẩy … lên vị trí thứ hai"),
       ]),
 ],
 caption="""🗣️ BÀI MẪU WRITING TASK 1 – TABLE: HỌC VIÊN 5 KHOÁ NGOẠI NGỮ

Đề: Bảng thể hiện số học viên đăng ký 5 khoá ngoại ngữ tại một trung tâm ở thành phố năm 2015 và 2025. (Số liệu minh hoạ)

Với bảng nhiều hàng, đừng mô tả lần lượt từng dòng. Hãy tìm:
• Dòng lớn nhất (English – dẫn đầu cả hai năm)
• Dòng thay đổi mạnh nhất (Korean – gấp 6 lần)
• Dòng “ngược xu hướng” (French – khoá duy nhất giảm)
→ Ba ý này đủ cho một overview Band 7+.

Cụm từ nên học:
• record the most striking growth
• attract X learners
• far ahead of …
• soar sixfold (from … to …)
• propel sth into second place

⚠️ Lỗi hay gặp: nhét quá nhiều số liệu vào overview. Overview chỉ nêu xu hướng nổi bật – để số liệu cho phần thân bài.

👉 Thử viết Body 2 (Chinese, Japanese, French) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“Chinese and Japanese also became more popular, rising from 300 to 650 and from 400 to 550 learners respectively. By contrast, French saw a slight decline, with enrolment falling from 250 to 200, making it the least popular language in 2025.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 25/04 – Thử thách sửa lỗi chủ đề Shopping ----------------
post("2027-04-25", "thu-thach-sua-loi-shopping", "quiz", "ink",
 "Thử thách 8 câu: sửa lỗi khi viết và nói về mua sắm",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu Shopping\n**mỗi câu 1 lỗi**\nbạn sửa được mấy?",
       sub="Lỗi giới từ, dạng động từ, chính tả khi nói về mua sắm – lỗi band 6 rất hay gặp.",
       tags=["Writing Task 2", "Speaking"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Tìm & sửa **1 lỗi** mỗi câu",
       qs=["Online shopping saves a lot of time, especially for working parent.",
           "Many customers are not satisfied about the quality of cheap products.",
           "Shoppers should compare prices before make a purchase.",
           "This shop sells a wide range of good-quality cloths."]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["Advertising persuades people buying things they do not need.",
           "The demand of second-hand goods has risen in recent years.",
           "If customers are not happy with the goods, they can return it within 30 days.",
           "The money spent on online shopping have increased dramatically."],
       cta="Comment số câu bạn sửa đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 lỗi đáng lưu",
       cols=["❌ Sai", "✅ Đúng"],
       rows=[["satisfied about", "satisfied with"],
             ["before make", "before making"],
             ["persuade sb buying", "persuade sb to buy"],
             ["the demand of", "the demand for"],
             ["the goods … return it", "the goods … return them"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU SHOPPING – MỖI CÂU 1 LỖI

Chủ đề mua sắm, tiêu dùng xuất hiện ở cả Speaking lẫn Writing Task 2. Ý thì dễ, nhưng lỗi nhỏ về giới từ, dạng động từ lại rất dày.

Luật chơi: mỗi câu có đúng 1 lỗi. Sửa xong rồi comment số câu bạn làm đúng nhé!

5 lỗi đáng lưu:
• satisfied WITH (không phải about)
• before + V-ing: before making a purchase
• persuade sb TO V: persuade people to buy
• the demand FOR + N
• the goods là danh từ số nhiều → thay bằng THEM, không phải “it”

⚠️ Bẫy chính tả: clothes (quần áo) ≠ cloths (những tấm vải).

💡 Mẹo: với chủ ngữ dài như “The money spent on online shopping”, hãy tìm danh từ chính (money – không đếm được) để chia động từ cho đúng.

👉 Lưu bài lại để ôn nhé!""",
 comment="""✅ ĐÁP ÁN
1. working parent → working parents
2. satisfied about → satisfied with
3. before make → before making
4. cloths → clothes
5. persuades people buying → persuades people to buy
6. The demand of → The demand for
7. return it → return them (the goods – số nhiều)
8. have increased → has increased (chủ ngữ chính: the money)""",
 tags="#LoiSaiIELTS #IELTSWriting"),

# ---------------- T2 26/04 – Ngữ pháp: hedging ----------------
post("2027-04-26", "hedging-tend-to-arguably", "grammar", "navy",
 "Hedging trong Writing Task 2: tend to, arguably, to some extent, could potentially",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🎚️",
       title="Khẳng định quá đà?\n**Hedging** như\nngười viết Band 8",
       sub="tend to, arguably, to some extent… – viết thận trọng mà vẫn rõ quan điểm.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="compare", pill="① TEND TO  •  ② ARGUABLY",
       heading="Bớt **tuyệt đối hoá**, thêm sức thuyết phục",
       rows=[
        dict(label="① Khái quát về một nhóm người → tend to",
             bad="Young people waste all their money on unnecessary things.",
             good="Young people **tend to** spend a large share of their income on non-essential items.",
             note="Bỏ all / always / never khi không có bằng chứng – lập luận có chừng mực thuyết phục hơn."),
        dict(label="② Quan điểm mạnh nhưng có chỗ lùi → arguably",
             bad="English is the most important skill for young people.",
             good="English is **arguably** the most valuable skill a young person can acquire.",
             note="arguably + so sánh nhất = “có thể nói là …” – mạnh nhưng không tuyệt đối."),
       ]),
  dict(type="compare", pill="③ TO SOME EXTENT  •  ④ COULD POTENTIALLY",
       heading="Đồng ý **một phần** & dự đoán **có chừng mực**",
       rows=[
        dict(label="③ Đồng ý một phần → to some extent / to a large extent",
             bad="I totally agree that globalisation destroys local culture.",
             good="I agree **to some extent** that globalisation **may weaken** local traditions.",
             note="to some extent = phần nào; to a large extent = phần lớn. Giữ quan điểm nhất quán cả bài."),
        dict(label="④ Dự đoán → could / may + potentially; giới hạn phạm vi",
             bad="Electric cars will completely solve the problem of air pollution.",
             good="Electric cars **could potentially** reduce air pollution **in major cities**.",
             note="Thu hẹp phạm vi (in major cities, in the short term) cũng là một cách hedging."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Viết lại cho “mềm” hơn",
       instr="Dùng từ gợi ý trong ngoặc.",
       qs=["Rich countries are responsible for climate change. (largely)",
           "Older people dislike online shopping. (tend)",
           "Animal testing is the most controversial issue in science. (arguably)",
           "Learning apps will replace traditional classes. (may / partly)"],
       cta="Comment câu viết lại – gợi ý ở bình luận đầu tiên!"),
 ],
 caption="""🎚️ KHẲNG ĐỊNH QUÁ ĐÀ? VIẾT “HEDGING” NHƯ NGƯỜI VIẾT BAND 8

“All young people are addicted to phones.” “Technology will definitely replace teachers.” – Những câu khẳng định tuyệt đối như vậy rất dễ bị phản bác, và cho thấy người viết chưa cân nhắc kỹ.

Hedging = nói có chừng mực, đúng mức độ chắc chắn. 4 cách dùng ngay:
① tend to + V – khái quát về một nhóm: Young people tend to…
② arguably + so sánh nhất – mạnh nhưng có chỗ lùi: arguably the most valuable skill
③ to some extent / to a large extent – đồng ý một phần / phần lớn
④ could / may + potentially – dự đoán thận trọng, kèm giới hạn phạm vi

⚠️ Đừng hedging mọi câu! “It may possibly perhaps be true” khiến bài viết thiếu quan điểm. Quan điểm chính (thesis) vẫn phải rõ ràng.

💡 Mẹo: tự soát bài và khoanh tròn all, always, never, definitely, completely – hỏi lại xem mình có đủ bằng chứng không.

👉 Làm 4 câu ở ảnh cuối rồi comment nhé!""",
 comment="""💡 GỢI Ý ĐÁP ÁN (có thể diễn đạt khác)
1. Rich countries are largely responsible for climate change.
2. Older people tend to dislike online shopping. / Older people tend not to like online shopping.
3. Animal testing is arguably the most controversial issue in science.
4. Learning apps may partly replace traditional classes.""",
 tags="#NguPhapIELTS #WritingTask2"),

# ---------------- T3 27/04 – Từ vựng: Animals & wildlife ----------------
post("2027-04-27", "tu-vung-animals-wildlife-co-ban", "vocab", "mint",
 "6 từ và cụm từ cơ bản chủ đề Animals & wildlife",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🦁",
       title="Chủ đề **Animals**\n6 cụm từ cơ bản\ndùng đúng ngay",
       sub="Từ vựng về động vật hoang dã, môi trường sống, bảo tồn – có ví dụ dễ hiểu.",
       tags=["Speaking", "Writing Task 2"]),
  dict(type="vocab", heading="Động vật & **nơi sống**", items=[
       dict(w="wildlife", pos="(n, không đếm được)", vi="động vật hoang dã",
            col=["protect wildlife", "local wildlife"],
            ex="There is a lot of **wildlife** near my grandparents' village."),
       dict(w="natural habitat", pos="(n)", vi="môi trường sống tự nhiên",
            col=["in their natural habitat"],
            ex="I'd love to see tigers **in their natural habitat**, not in a cage."),
       dict(w="national park", pos="(n)", vi="vườn quốc gia",
            col=["visit a national park"],
            ex="**Cúc Phương National Park** is home to many rare animals."),
  ]),
  dict(type="vocab", heading="Đe doạ & **bảo vệ**", items=[
       dict(w="endangered", pos="(adj)", vi="có nguy cơ tuyệt chủng",
            col=["endangered species", "protect endangered animals"],
            ex="The government should do more to **protect endangered species**."),
       dict(w="be hunted for", pos="(phrase)", vi="bị săn bắt để lấy …",
            col=["be hunted for their horns / fur"],
            ex="Rhinos **are hunted for** their horns."),
       dict(w="die out", pos="(phr v)", vi="tuyệt chủng, biến mất hẳn",
            col=["be in danger of dying out"],
            ex="Some animals are **in danger of dying out** because of pollution."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="wildlife • natural habitat • endangered • die out",
       qs=["Tigers are an ______ species, so hunting them is illegal.",
           "If we don't protect them, these birds may ______ completely.",
           "Monkeys should live in their ______, not in small cages.",
           "Cameras help scientists count the ______ in the forest without disturbing it."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🦁 CHỦ ĐỀ ANIMALS: 6 TỪ & CỤM TỪ CƠ BẢN DÙNG ĐÚNG NGAY

Animals xuất hiện ở cả Speaking (pets, favourite animal, zoo) lẫn Writing Task 2 (bảo vệ động vật hoang dã). Nắm chắc 6 từ cơ bản này trước khi học từ khó hơn.

Động vật & nơi sống:
• wildlife – động vật hoang dã (không đếm được)
• natural habitat – môi trường sống tự nhiên
• national park – vườn quốc gia

Đe doạ & bảo vệ:
• endangered species – loài có nguy cơ tuyệt chủng
• be hunted for … – bị săn bắt để lấy …
• die out – tuyệt chủng, biến mất hẳn

⚠️ Lỗi hay gặp: “wildlifes”, “a wildlife”. Wildlife không đếm được → a lot of wildlife, local wildlife.

💡 Mẹo: “endangered” là tính từ (endangered species), “extinct” cũng là tính từ (become extinct). Không nói “animals will extinct”.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. endangered
2. die out
3. natural habitat
4. wildlife""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 28/04 – Lỗi sai: câu cụt (sentence fragment) ----------------
post("2027-04-28", "loi-cau-cut-sentence-fragment", "mistake", "lemon",
 "4 kiểu câu cụt (sentence fragment) khiến bài Writing mất điểm ngữ pháp",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="🚧",
       title="Câu **thiếu vế**:\nlỗi “Because…”\nai cũng từng viết",
       sub="4 kiểu câu cụt (sentence fragment) khiến bài Writing band 6 mất điểm ngữ pháp.",
       tags=["Writing Task 2", "Writing Task 1"]),
  dict(type="compare", heading="Câu bắt đầu bằng **Because / Although**",
       rows=[
        dict(label="① Because + mệnh đề đứng một mình → câu cụt",
             bad="Many people shop online. Because it saves time.",
             good="Many people shop online **because** it saves time.",
             note="Because / Since / When… cần mệnh đề chính đi kèm trong CÙNG một câu."),
        dict(label="② Although / While… cũng cần mệnh đề chính",
             bad="Although learning apps are convenient. They cannot replace teachers.",
             good="Although learning apps are convenient, **they cannot replace teachers**.",
             note="Nối hai vế bằng dấu phẩy, không tách thành hai câu."),
       ]),
  dict(type="compare", heading="**Ví dụ** và **V-ing** đứng một mình",
       rows=[
        dict(label="③ For example + cụm danh từ → thiếu động từ",
             bad="Some animals are hunted for their body parts. For example, rhinos.",
             good="Some animals are hunted for their body parts. **For example, rhinos are killed for their horns.**",
             note="Hoặc gộp: Some animals, such as rhinos, are hunted for…"),
        dict(label="④ Cụm V-ing đứng riêng thành câu",
             bad="Scientists are testing a new drug. Hoping it will slow the disease.",
             good="Scientists are testing a new drug, **hoping it will slow the disease**.",
             note="Cụm V-ing bổ sung ý → nối vào câu trước bằng dấu phẩy."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Gặp câu cụt – sửa thế nào?",
       cols=["Kiểu câu cụt", "Cách sửa"],
       rows=[["Because / Although + mệnh đề.", "gắn vào mệnh đề chính"],
             ["For example, + cụm danh từ.", "thêm động từ, hoặc dùng such as"],
             ["V-ing … đứng riêng", "nối vào câu trước bằng dấu phẩy"],
             ["Such as + danh sách.", "gắn vào câu trước"]],
       tip="Mẹo: đọc riêng từng câu – nghe “lửng lơ”, chưa trọn ý là câu cụt."),
 ],
 caption="""🚧 CÂU THIẾU VẾ: LỖI “BECAUSE…” AI CŨNG TỪNG VIẾT

“Many people shop online. Because it saves time.” – Nói thì không sao, nhưng trong Writing, “Because it saves time.” là một câu cụt (sentence fragment): không có mệnh đề chính, chưa trọn nghĩa.

4 kiểu câu cụt hay gặp:
① Because / Since / When + mệnh đề đứng một mình
② Although / While + mệnh đề đứng một mình
③ For example / Such as + cụm danh từ, không có động từ
④ Cụm V-ing tách riêng thành câu: “Hoping it will…”

Cách sửa: gắn vào mệnh đề chính, hoặc thêm chủ ngữ + động từ cho đủ câu.

⚠️ Lưu ý: câu cụt là lỗi CÂU, không phải lỗi từ. Lặp lại nhiều lần sẽ ảnh hưởng tiêu chí Grammatical Range & Accuracy.

💡 Mẹo tự soát: đọc riêng từng câu, như thể không có câu đứng trước. Câu nào nghe “lửng lơ” → sửa.

👉 Lưu bài lại và soát bài Writing gần nhất của bạn nhé!""",
 comment="""💡 Thử sức nhanh: câu nào ĐÚNG?
a) Prices are rising. Especially in big cities.
b) Although it was expensive, I bought it anyway.
c) Many species are endangered. Such as tigers and elephants.
→ Chỉ câu b đúng. Sửa: a) Prices are rising, especially in big cities. c) Many species, such as tigers and elephants, are endangered.""",
 tags="#LoiSaiIELTS #IELTSWriting"),

# ---------------- T5 29/04 – Cụm từ: học ngoại ngữ ----------------
post("2027-04-29", "cum-tu-hoc-ngoai-ngu", "phrase", "grape",
 "6 cụm từ tự nhiên nói về việc học ngoại ngữ cho Speaking",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🧠",
       title="Nói về việc\n**học ngoại ngữ**\nthật tự nhiên",
       sub="6 cụm từ cho Speaking Part 1–2: tiến bộ, chững lại, “quên” bớt vì lâu không dùng…",
       tags=["Speaking Part 1 & 2", "Language learning"]),
  dict(type="vocab", heading="Khi **học tốt**", items=[
       dict(w="pick up (a language)", pos="(phr v)", vi="học được (một cách tự nhiên, không qua lớp)",
            col=["pick up a bit of Thai"],
            ex="I **picked up** a bit of Thai while volunteering in Chiang Mai."),
       dict(w="have a good ear for", pos="(idiom)", vi="có khiếu nghe, bắt chước âm tốt",
            col=["have a good ear for languages"],
            ex="My sister **has a good ear for** languages – she can copy almost any accent."),
       dict(w="make steady progress", pos="(phrase)", vi="tiến bộ đều đặn",
            col=["make steady progress in English"],
            ex="If you practise a little every day, you'll **make steady progress**."),
  ]),
  dict(type="vocab", heading="Khi **chững lại** hoặc **quên bớt**", items=[
       dict(w="a bit rusty", pos="(phrase)", vi="kém đi, “lụt” vì lâu không dùng",
            col=["my French is a bit rusty"],
            ex="I studied French at school, but it's **a bit rusty** now."),
       dict(w="hit a plateau", pos="(phrase)", vi="chững lại, mãi không tiến bộ thêm",
            col=["hit a plateau in my speaking"],
            ex="After a year of fast progress, I **hit a plateau** and felt stuck."),
       dict(w="get by (in a language)", pos="(phr v)", vi="xoay xở được, biết đủ dùng",
            col=["get by in English"],
            ex="My Japanese isn't great, but I can **get by** when I travel."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="rusty • hit a plateau • get by • picked up",
       qs=["I ______ a few Spanish words while working in a café in Barcelona.",
           "I haven't spoken Chinese for years, so it's quite ______.",
           "You don't need perfect English to ______ in most tourist areas.",
           "After six months of rapid progress, many learners ______ and lose motivation."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧠 NÓI VỀ VIỆC HỌC NGOẠI NGỮ THẬT TỰ NHIÊN

“Learning languages”, “A skill you learned”, “A time you used a foreign language”… – chủ đề học ngoại ngữ rất hay xuất hiện trong Speaking. Thay vì lặp “learn” và “improve”, thử dùng:

Khi học tốt:
• pick up a language – học được một cách tự nhiên
• have a good ear for languages – có khiếu nghe, bắt chước âm tốt
• make steady progress – tiến bộ đều đặn

Khi chững lại hoặc quên bớt:
• a bit rusty – kém đi vì lâu không dùng
• hit a plateau – chững lại, mãi không tiến bộ thêm
• get by in a language – biết đủ dùng, xoay xở được

⚠️ Lỗi hay gặp: “My English is rusty” chỉ dùng khi bạn TỪNG giỏi rồi kém đi vì lâu không dùng. Nếu chưa bao giờ giỏi, nói “My English isn't very good yet”.

💡 Đây là cụm từ khẩu ngữ – rất hợp cho Speaking, ít dùng trong Writing Task 2.

👉 Ngoài tiếng Anh, bạn có “pick up” được chút ngoại ngữ nào khác không? Kể 1–2 câu dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. picked up
2. rusty
3. get by
4. hit a plateau""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 30/04 – Bài mẫu Writing Task 2: sở thú ----------------
post("2027-04-30", "bai-mau-task2-so-thu-con-can-khong", "writing", "cream",
 "Bài mẫu Writing Task 2 To what extent: sở thú có còn cần thiết?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🦒",
       title="Sở thú còn cần không?\n**To what extent**\nviết Band 7",
       sub="Đề tự soạn chủ đề Animals + dàn ý + đoạn thân bài mẫu, tô sẵn cụm từ dùng lại được.",
       tags=["Writing Task 2", "Animals & wildlife"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Thanks to wildlife documentaries and virtual tours, people can now watch animals in their natural habitats without leaving home. Some therefore argue that zoos are no longer necessary. To what extent do you agree or disagree?__",
              "**Quan điểm:** phần lớn không đồng ý – sở thú hiện đại vẫn cần thiết.",
              "**Body 1:** thừa nhận phim tài liệu giáo dục rất tốt.",
              "**Body 2:** sở thú có vai trò bảo tồn mà phim ảnh không thay được."]),
  dict(type="text", heading="Thân bài 2 – **Vai trò bảo tồn**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**More importantly**, well-run zoos **play a vital role in** conservation that no documentary can replace. Many of them **run breeding programmes for** endangered species, and some animals bred in captivity **have been successfully reintroduced into the wild**.",
              "Zoos also **provide a safe haven for** injured animals that would not survive on their own. In this sense, closing zoos would arguably **do more harm than good** to the very animals we want to protect."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Animals & Conservation",
       items=[
        dict(t="play a vital role in …", d="đóng vai trò thiết yếu trong …"),
        dict(t="run breeding programmes for …", d="thực hiện chương trình nhân giống cho …"),
        dict(t="be reintroduced into the wild", d="được thả trở lại tự nhiên"),
        dict(t="provide a safe haven for …", d="là nơi trú ẩn an toàn cho …"),
        dict(t="do more harm than good", d="hại nhiều hơn lợi"),
       ]),
 ],
 caption="""🦒 BÀI MẪU WRITING TASK 2: SỞ THÚ CÓ CÒN CẦN THIẾT?

Nghỉ lễ 30/4 – 1/5, nhiều gia đình lại đưa con đi sở thú. Nhưng với phim tài liệu và tour thực tế ảo, sở thú có còn cần không? Đây là một đề Task 2 rất đáng luyện.

Đề (tự soạn): Thanks to wildlife documentaries and virtual tours, people can now watch animals in their natural habitats without leaving home. Some therefore argue that zoos are no longer necessary. To what extent do you agree or disagree?

Dàn ý gọn:
• Quan điểm: phần lớn không đồng ý
• Body 1: thừa nhận phim tài liệu có giá trị giáo dục lớn
• Body 2: sở thú có vai trò bảo tồn – nhân giống, cứu hộ – mà phim ảnh không thay được

Điểm hay của đoạn mẫu: mỗi ý đều có “bằng chứng” cụ thể (breeding programmes, reintroduced into the wild, injured animals) và câu kết quay lại trả lời đề.

⚠️ Lỗi hay gặp: lập luận cảm tính kiểu “Zoos are prisons for animals.” Hãy chứng minh bằng vai trò cụ thể (nhân giống, cứu hộ…) thì bài viết mới thuyết phục.

👉 Thử viết câu chủ đề cho Body 1 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“Admittedly, high-quality documentaries allow viewers to observe animals behaving naturally in the wild, something that even the best zoo enclosure cannot fully recreate.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 01/05 – Bài mẫu Writing Task 2: tài trợ nghiên cứu khoa học ----------------
post("2027-05-01", "bai-mau-task2-tai-tro-nghien-cuu", "writing", "cream",
 "Bài mẫu Writing Task 2 Two-part question: chính phủ chỉ tài trợ nghiên cứu “thực dụng”",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🧪",
       title="Tiền cho khoa học:\n**Two-part question**\nviết Band 8",
       sub="Đề tự soạn chủ đề Science + dàn ý + đoạn thân bài mẫu Band 8, tô sẵn cụm đắt.",
       tags=["Writing Task 2", "Science & research"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Many governments now prefer to fund scientific research that promises quick, practical results. Why is this the case? Is this a positive or negative development?__",
              "**Body 1 – Vì sao:** ngân sách hạn hẹp; người dân muốn thấy kết quả cụ thể; áp lực cạnh tranh kinh tế.",
              "**Body 2 – Đánh giá (tiêu cực là chính):** nhiều phát minh lớn đến từ nghiên cứu xuất phát từ sự tò mò thuần tuý."]),
  dict(type="text", heading="Thân bài 2 – **Đánh giá**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["In my view, this shift is **largely a negative one**. History shows that **many of the most transformative discoveries** emerged from research **with no obvious application at the time**. The physicists who first studied the behaviour of electrons, for instance, could hardly have foreseen that their work would one day **underpin** every smartphone.",
              "By favouring projects with immediate returns, governments **risk starving** the very kind of research that most often leads to such advances."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Science & Funding",
       items=[
        dict(t="be largely a negative development", d="phần lớn là xu hướng tiêu cực"),
        dict(t="many of the most transformative discoveries", d="nhiều phát hiện mang tính thay đổi lớn nhất"),
        dict(t="with no obvious application at the time", d="khi đó chưa thấy ứng dụng rõ ràng"),
        dict(t="underpin sth", d="làm nền tảng cho …"),
        dict(t="risk starving sth (of funding)", d="có nguy cơ “bỏ đói”, cắt nguồn lực của …"),
       ]),
 ],
 caption="""🧪 BÀI MẪU WRITING TASK 2: CHÍNH PHỦ CHỈ NÊN TÀI TRỢ NGHIÊN CỨU “THỰC DỤNG”?

Đề (tự soạn): Many governments now prefer to fund scientific research that promises quick, practical results. Why is this the case? Is this a positive or negative development?

Đây là dạng Two-part question – đề có HAI câu hỏi, bài viết phải trả lời đủ cả hai.

Dàn ý gọn:
• Body 1 – Vì sao: ngân sách hạn hẹp, người dân muốn thấy kết quả cụ thể, áp lực cạnh tranh kinh tế
• Body 2 – Đánh giá: tiêu cực là chính, vì nhiều phát minh lớn đến từ nghiên cứu “thuần tò mò”

Điểm hay của đoạn mẫu:
• Nêu quan điểm ngay câu đầu: In my view, this shift is largely a negative one.
• Ví dụ lịch sử khiến lập luận thuyết phục: nghiên cứu về electron → nền tảng của smartphone
• Câu kết chỉ ra hệ quả: risk starving the very kind of research that…

⚠️ Lỗi hay gặp với dạng Two-part: viết rất dài cho câu hỏi 1 rồi trả lời câu hỏi 2 qua loa trong vài dòng. Hãy chia đều hai đoạn thân bài.

👉 Thử viết câu chủ đề cho Body 1 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“The main reason for this preference is financial pressure: with limited budgets and voters demanding visible results, governments find it far easier to justify spending on projects that promise new medicines or technologies within a few years.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 02/05 – Thử thách: cặp từ dễ nhầm (nghỉ lễ) ----------------
post("2027-05-02", "thu-thach-cap-tu-de-nham-nghi-le", "quiz", "ink",
 "Thử thách 8 câu: cặp từ dễ nhầm khi kể về kỳ nghỉ lễ",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="Nghỉ lễ 30/4 – 1/5:\n**8 cặp từ dễ nhầm**\nbạn chọn đúng mấy?",
       sub="Cặp từ cơ bản ai cũng biết nghĩa nhưng rất hay dùng sai khi kể về kỳ nghỉ.",
       tags=["Speaking", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **đúng**",
       qs=[dict(q="We almost ______ the bus to Vũng Tàu because of the traffic.", opts=["missed", "lost"]),
           dict(q="Please ______ me to bring my charger before we leave.", opts=["remember", "remind"]),
           dict(q="Our ______ to Đà Lạt lasted four days.", opts=["trip", "travel"]),
           dict(q="Someone ______ my phone while I was on the beach.", opts=["robbed", "stole"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="The water park was great ______ – we stayed there all day.", opts=["funny", "fun"]),
           dict(q="Did you ______ the fireworks on TV last night?", opts=["watch", "look"]),
           dict(q="I could ______ music from the café next to our hotel.", opts=["listen", "hear"]),
           dict(q="Hotel prices always ______ sharply during the holiday.", opts=["raise", "rise"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 cặp từ đáng lưu",
       cols=["Cặp từ", "Phân biệt"],
       rows=[["miss / lose", "lỡ (xe, chuyến bay) / làm mất (đồ)"],
             ["remember / remind", "tự nhớ / nhắc người khác nhớ"],
             ["trip / travel", "một chuyến đi (n) / việc đi lại nói chung"],
             ["rob / steal", "rob + người, nơi chốn / steal + đồ vật"],
             ["rise / raise", "tự tăng / làm cho cái gì tăng (cần tân ngữ)"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CẶP TỪ DỄ NHẦM KHI KỂ VỀ KỲ NGHỈ

Sau kỳ nghỉ 30/4 – 1/5, chắc hẳn bạn có cả tá chuyện để kể. Nhưng kể bằng tiếng Anh thì cẩn thận với những cặp từ “biết nghĩa mà vẫn dùng sai” này!

Luật chơi: mỗi câu chọn A hoặc B. Làm xong comment số câu bạn đúng nhé!

5 cặp từ đáng lưu:
• miss the bus (lỡ xe) ≠ lose my phone (làm mất đồ)
• remember (tự nhớ) ≠ remind sb (nhắc ai đó nhớ)
• a trip (một chuyến đi) ≠ travel (việc đi lại nói chung, thường không đếm được)
• rob a person / a bank ≠ steal a thing
• prices rise (tự tăng) ≠ raise prices (làm tăng giá)

⚠️ Lỗi hay gặp: “I had a great travel to Đà Lạt.” → I had a great TRIP to Đà Lạt.

💡 Mẹo: fun = vui (thú vị); funny = buồn cười. “The trip was really funny” nghĩa là chuyến đi… gây cười!

👉 Lưu bài lại và kể 1 câu về kỳ nghỉ lễ của bạn dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. A – missed (lỡ xe)
2. B – remind (nhắc tôi)
3. A – trip
4. B – stole (steal + đồ vật)
5. B – fun
6. A – watch
7. B – hear (listen phải đi với “to”)
8. B – rise (giá tự tăng, không có tân ngữ)""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T2 03/05 – Ngữ pháp: giới từ sau tính từ ----------------
post("2027-05-03", "gioi-tu-sau-tinh-tu", "grammar", "navy",
 "Giới từ sau tính từ: aware of, dependent on, accustomed to, familiar with",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🧷",
       title="aware **of**, reliant **on**…\nGiới từ sau tính từ\nnhớ sao cho trúng?",
       sub="4 nhóm tính từ + giới từ hay sai nhất trong Speaking & Writing band 6.",
       tags=["Speaking", "Writing Task 2"]),
  dict(type="compare", pill="① OF  •  ② ON",
       heading="Nhóm **of** và nhóm **on**",
       rows=[
        dict(label="① aware / capable / conscious + of",
             bad="Many shoppers are not aware about where their clothes are made.",
             good="Many shoppers are not **aware of** where their clothes are made.",
             note="aware of, capable of, conscious of – không dùng about."),
        dict(label="② dependent / reliant / based + on",
             bad="Many young adults are still financially dependent of their parents.",
             good="Many young adults are still financially **dependent on** their parents.",
             note="dependent on, reliant on, based on. Ngược lại: independent OF."),
       ]),
  dict(type="compare", pill="③ TO  •  ④ WITH",
       heading="Nhóm **to** và nhóm **with**",
       rows=[
        dict(label="③ accustomed / opposed / committed + to",
             bad="Students from rural areas soon become accustomed with city life.",
             good="Students from rural areas soon become **accustomed to** city life.",
             note="“to” ở đây là giới từ → opposed to building…, accustomed to living…"),
        dict(label="④ familiar / popular / content + with",
             bad="Most students are familiar to this type of question.",
             good="Most students are **familiar with** this type of question.",
             note="familiar WITH sth (ai biết rõ cái gì) ≠ familiar TO sb (cái gì quen thuộc với ai)."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Điền 1 giới từ",
       instr="of • on • to • with",
       qs=["Scientists are fully aware ______ the risks of this experiment.",
           "Many farmers are heavily reliant ______ rain for their crops.",
           "Local people are strongly opposed ______ building a new airport.",
           "This song is very popular ______ teenagers in Korea."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧷 AWARE OF, RELIANT ON… GIỚI TỪ SAU TÍNH TỪ NHỚ SAO CHO TRÚNG?

Giới từ sau tính từ gần như không có quy tắc – nhưng có thể học theo NHÓM để nhớ nhanh hơn. Sai giới từ là lỗi rất hay gặp ở band 6, kể cả khi bạn dùng từ vựng khá tốt.

4 nhóm cần nhớ:
① OF: aware of, capable of, conscious of
② ON: dependent on, reliant on, based on (nhưng independent OF)
③ TO: accustomed to, opposed to, committed to (+ V-ing)
④ WITH: familiar with, popular with, content with

⚠️ Bẫy: familiar WITH ≠ familiar TO
• I'm familiar with this app. (tôi biết rõ app này)
• This app is familiar to me. (app này quen thuộc với tôi)

💡 Mẹo: “to” trong opposed to, accustomed to là GIỚI TỪ → theo sau là V-ing: opposed to building, accustomed to living.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. of (aware of)
2. on (reliant on)
3. to (opposed to + V-ing)
4. with (popular with)""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 04/05 – Từ vựng: Language learning ----------------
post("2027-05-04", "tu-vung-language-learning-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Language learning Band 7 cho Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🔠",
       title="Chủ đề\n**Language learning**\n6 cụm từ Band 7",
       sub="Song ngữ, học qua “ngâm”, tiếng mẹ đẻ – collocation chuẩn cho Task 2 & Part 3.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Học & **sử dụng** ngôn ngữ", items=[
       dict(w="bilingual", pos="(adj)", vi="song ngữ, dùng thành thạo hai ngôn ngữ",
            col=["be raised bilingual", "bilingual education"],
            ex="Children who **are raised bilingual** often switch between languages with ease."),
       dict(w="immersion", pos="(n)", vi="học bằng cách “ngâm” hoàn toàn trong ngôn ngữ",
            col=["language immersion", "full immersion"],
            ex="Living abroad offers **full immersion**, which can speed up learning considerably."),
       dict(w="achieve fluency in", pos="(phrase)", vi="đạt mức trôi chảy trong (ngôn ngữ)",
            col=["achieve fluency in a new language"],
            ex="It can take years to **achieve fluency in** a new language."),
  ]),
  dict(type="vocab", heading="Ngôn ngữ & **bản sắc**", items=[
       dict(w="mother tongue", pos="(n)", vi="tiếng mẹ đẻ",
            col=["lose touch with your mother tongue"],
            ex="Children should not **lose touch with their mother tongue** while learning English."),
       dict(w="lingua franca", pos="(n)", vi="ngôn ngữ chung (giữa những người khác tiếng mẹ đẻ)",
            col=["serve as a global lingua franca"],
            ex="English **serves as a global lingua franca** in business and science."),
       dict(w="endangered languages", pos="(n)", vi="ngôn ngữ có nguy cơ biến mất",
            col=["revive endangered languages"],
            ex="Some communities use apps to **revive endangered languages**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="bilingual • immersion • mother tongue • lingua franca",
       qs=["At international conferences, English often acts as a ______.",
           "Her father is French and her mother is Vietnamese, so she grew up ______.",
           "Many experts believe children should first learn to read in their ______.",
           "A summer camp where students speak only English is a form of language ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔠 CHỦ ĐỀ LANGUAGE LEARNING: 6 CỤM TỪ BAND 7

Đề về học ngoại ngữ (“Should children learn a foreign language early?”, “Is English becoming too dominant?”…) rất hợp với học sinh, sinh viên – vì đây là trải nghiệm của chính bạn!

Học & sử dụng ngôn ngữ:
• be raised bilingual – được nuôi dạy song ngữ
• full immersion – học bằng cách “ngâm” hoàn toàn trong ngôn ngữ
• achieve fluency in … – đạt mức trôi chảy

Ngôn ngữ & bản sắc:
• lose touch with your mother tongue – xa rời tiếng mẹ đẻ
• serve as a global lingua franca – đóng vai trò ngôn ngữ chung toàn cầu
• revive endangered languages – hồi sinh ngôn ngữ có nguy cơ biến mất

⚠️ Lỗi hay gặp: “speak English fluency”. Fluency là danh từ → speak English FLUENTLY / achieve FLUENCY in English.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. lingua franca
2. bilingual
3. mother tongue
4. immersion""",
 tags="#TuVungIELTS #WritingTask2"),

# ---------------- T4 05/05 – Chiến lược Speaking Part 1: câu hỏi "Do you prefer A or B?" ----------------
post("2027-05-05", "speaking-part1-cau-hoi-prefer-a-or-b", "skill", "sky",
 "Speaking Part 1: 4 bước trả lời câu hỏi “Do you prefer A or B?” (chủ đề Shopping)",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="⚖️",
       title="“Do you prefer…?”\nĐừng chỉ đáp\n**“Online.”**",
       sub="4 bước trả lời câu hỏi lựa chọn trong Speaking Part 1 – minh hoạ chủ đề Shopping.",
       tags=["Speaking Part 1", "Shopping"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Trả lời gọn mà đủ ý",
       items=[
        dict(t="Chọn rõ MỘT bên ngay câu đầu", d="“I'd say in stores, for the most part.” – không vòng vo"),
        dict(t="Nêu 1 lý do gắn với bản thân", d="trải nghiệm thật của bạn, không cần lý lẽ “to tát”"),
        dict(t="Nhắc nhanh bên còn lại", d="“Having said that, for … I usually …” – câu trả lời có chiều sâu hơn"),
        dict(t="Dừng ở 2–4 câu", d="Part 1 không cần dài như Part 3"),
       ]),
  dict(type="text", heading="Cùng một câu hỏi – **cụt** vs **đủ**", fs=26, label="🎙️ Q: Do you prefer shopping online or in stores?",
       paras=["❌ ~~Online. It is convenient.~~",
              "✅ **I'd say** in stores, **for the most part**. I like being able to **try things on** before I buy them, especially clothes and shoes. **Having said that**, for small things like phone cases or books, I usually just order online because it's quicker."]),
  dict(type="list", pill="⚠️ LỖI BẪY", heading="Câu trả lời bị “cụt” vì…",
       items=[
        dict(t="Trả lời đúng 1 từ: “Online.”", d="giám khảo cần nghe bạn phát triển ý"),
        dict(t="Nói “It depends.” rồi dừng", d="phải nói rõ phụ thuộc vào điều gì"),
        dict(t="“I like both.” mà không có lý do", d="nghe như đang né câu hỏi"),
        dict(t="Thử: “Do you prefer shopping alone or with friends?”", d="Comment câu trả lời 2–4 câu của bạn!"),
       ]),
 ],
 caption="""⚖️ “DO YOU PREFER…?” – ĐỪNG CHỈ ĐÁP “ONLINE.”

Câu hỏi lựa chọn “Do you prefer A or B?” xuất hiện rất thường xuyên trong Speaking Part 1. Vì câu hỏi dễ, nhiều bạn trả lời đúng một từ – và bỏ lỡ cơ hội thể hiện khả năng nói.

4 bước:
1️⃣ Chọn rõ MỘT bên ngay câu đầu: I'd say… / Definitely…
2️⃣ Nêu 1 lý do gắn với trải nghiệm của bạn
3️⃣ Nhắc nhanh bên còn lại: Having said that, for … I usually …
4️⃣ Dừng ở 2–4 câu – Part 1 không cần dài

Ví dụ:
❌ Online. It is convenient.
✅ I'd say in stores, for the most part. I like being able to try things on before I buy them…

⚠️ Bẫy: “It depends.” rồi im lặng. Nếu muốn nói “tuỳ”, hãy nói rõ tuỳ vào gì: It depends on what I'm buying – clothes in stores, but books online.

💡 Cụm nên dùng: I'd say… • for the most part • Having said that, …

👉 Thử trả lời “Do you prefer shopping alone or with friends?” bằng 2–4 câu dưới bình luận nhé!""",
 comment="""💡 Gợi ý trả lời:
“Definitely alone, to be honest. I can take my time and compare prices without feeling rushed. Having said that, if I'm buying something expensive, like a laptop, I usually bring a friend along for a second opinion.”""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T5 06/05 – Bài mẫu Speaking Part 2: dùng ngoại ngữ giải quyết sự cố ----------------
post("2027-05-06", "speaking-part2-dung-ngoai-ngu-giai-quyet-su-co", "speaking", "grape",
 "Bài mẫu Speaking Part 2: Describe a time you used a foreign language to solve a problem",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🧳",
       title="Part 2:\nDùng **ngoại ngữ**\nđể giải quyết sự cố",
       sub="Bài mẫu Band 8 kể chuyện tự nhiên + 5 cụm từ “đắt” dùng lại cho nhiều đề.",
       tags=["Speaking Part 2", "Language learning"]),
  dict(type="cue", heading="Đề bài & cách triển khai",
       topic="Describe a time when you had to use a foreign language to solve a problem.",
       bullets=["when and where it happened", "what the problem was", "how you used the language",
                "and explain how you felt about the experience."],
       tip="Ý 3 là “xương sống”: kể chi tiết bạn đã nói gì, xoay xở ra sao."),
  dict(type="text", heading="Bài mẫu (rút gọn)", fs=26, label="🎙️ SAMPLE ANSWER",
       paras=["A couple of years ago, I left my wallet in a taxi in Seoul. My Korean was **rudimentary at best**, but I **summoned up the courage** to explain the situation at a police station, **piecing together** phrases I'd learnt from TV dramas.",
              "The officer was incredibly patient, and **between my broken Korean and a lot of gesturing**, we managed to track down the driver. What struck me was that perfect grammar mattered far less than simply being willing to try. I **came away feeling** much more confident."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho nhiều đề Part 2",
       items=[
        dict(t="rudimentary at best", d="cùng lắm chỉ ở mức sơ đẳng"),
        dict(t="summon up the courage to V", d="lấy hết can đảm để …"),
        dict(t="piece together …", d="chắp nối, ghép lại (từ những mảnh rời rạc)"),
        dict(t="between A and B, we managed to …", d="nhờ kết hợp cả A lẫn B, chúng tôi đã …"),
        dict(t="come away feeling …", d="ra về với cảm giác …"),
       ]),
 ],
 caption="""🧳 BÀI MẪU SPEAKING PART 2: DÙNG NGOẠI NGỮ ĐỂ GIẢI QUYẾT SỰ CỐ

“Describe a time you used a foreign language” là đề Part 2 khá quen thuộc. Bạn không cần câu chuyện “hoành tráng” – một sự cố nhỏ khi đi du lịch, khi gặp khách nước ngoài cũng đủ.

Cách triển khai 4 ý:
• Khi nào, ở đâu → 1 câu ngắn, vào chuyện ngay
• Vấn đề là gì → nêu rõ, cụ thể (để quên ví trên taxi)
• Đã dùng ngôn ngữ thế nào → phần dài nhất: bạn nói gì, xoay xở ra sao
• Cảm nhận → bài học rút ra, cảm xúc sau sự việc

5 cụm từ “đắt” dùng lại được cho nhiều đề (kỹ năng, thử thách, chuyến đi):
rudimentary at best • summon up the courage to • piece together • between A and B, we managed to… • come away feeling…

💡 Mẹo: câu “What struck me was that…” giúp bạn chuyển sang phần cảm nhận rất tự nhiên.

👉 Bạn đã bao giờ phải dùng tiếng Anh để “cứu nguy” chưa? Kể 2–3 câu dưới bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng ít nhất 2 cụm trong bài để trả lời đề “Describe a time you were in a difficult situation while travelling” (gợi ý: summon up the courage, come away feeling).""",
 tags="#IELTSSpeaking #SpeakingPart2"),

# ---------------- T6 07/05 – Cách làm Reading Sentence Completion ----------------
post("2027-05-07", "reading-sentence-completion-gioi-han-tu", "skill", "sky",
 "Reading Sentence Completion: 4 bước + bài luyện chủ đề mua đồ cũ",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="📝",
       title="Reading:\n**Sentence Completion**\nđừng mất điểm oan",
       sub="Dạng điền từ vào câu: 4 bước + bài luyện ngắn chủ đề mua đồ cũ (second-hand).",
       tags=["Reading", "Shopping"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc kỹ GIỚI HẠN TỪ", d="NO MORE THAN TWO WORDS → viết 3 từ là sai, dù đúng ý"),
        dict(t="Đoán loại từ cần điền", d="sau “a” → danh từ số ít; sau “very” → tính từ"),
        dict(t="Tìm từ khoá đã được paraphrase", d="đáp án thường theo thứ tự bài đọc"),
        dict(t="Chép đúng từ trong bài, soát chính tả", d="sai chính tả là mất điểm câu đó; đọc lại cả câu xem đã đúng ngữ pháp chưa"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn văn ngắn", fs=26, label="📖 READING (tự viết)",
       paras=["Second-hand shopping, once seen as a sign of poverty, has become fashionable among young people in many cities. Online platforms have made it easy to sell unwanted clothes, and many buyers say they enjoy the thrill of finding a unique item.",
              "Environmental groups also support the trend, pointing out that reusing a single cotton shirt can save a large amount of water. However, some shop owners complain that the most valuable items are now bought by professional resellers within minutes."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền KHÔNG QUÁ HAI TỪ",
       instr="Dùng từ trong đoạn văn.",
       qs=["In the past, buying used goods was linked to ______.",
           "Many young buyers enjoy the thrill of finding a ______.",
           "Reusing one cotton shirt can save a lot of ______.",
           "The best items are often bought quickly by ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""📝 READING SENTENCE COMPLETION: ĐỪNG MẤT ĐIỂM OAN

Sentence Completion là dạng “dễ ăn điểm” – nhưng cũng là dạng bị mất điểm oan nhiều nhất vì… viết quá số từ hoặc sai chính tả.

4 bước:
1️⃣ Đọc kỹ giới hạn từ: NO MORE THAN TWO WORDS → 3 từ là sai
2️⃣ Đoán loại từ cần điền (danh từ, tính từ, số nhiều hay số ít?)
3️⃣ Tìm từ khoá đã được paraphrase – đáp án thường theo thứ tự bài đọc
4️⃣ Chép đúng từ trong bài, soát chính tả, đọc lại cả câu

⚠️ Bẫy trong bài luyện: câu 1 nhiều bạn chép “a sign of poverty” (4 từ) → sai giới hạn. Chỉ cần “poverty”.

💡 Paraphrase cần bắt: in the past = once; buying used goods = second-hand shopping; a lot of = a large amount of.

👉 Đọc đoạn văn rồi comment đáp án 1–4 nhé!""",
 comment="""✅ ĐÁP ÁN
1. poverty (once seen as a sign of poverty)
2. unique item
3. water
4. professional resellers (hoặc: resellers)""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T7 08/05 – Bài mẫu Task 1 Process: phát triển thuốc mới ----------------
post("2027-05-08", "task1-process-phat-trien-thuoc-moi", "task1", "sky",
 "Bài mẫu Writing Task 1 Process: quy trình phát triển một loại thuốc mới",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="💊",
       title="Process:\n**Một loại thuốc mới**\nra đời thế nào?",
       sub="Quy trình nhiều bước, không có số liệu – viết overview và nối các bước cho mượt.",
       tags=["Writing Task 1", "Process"]),
  dict(type="list", pill="ĐỀ BÀI – SƠ ĐỒ MINH HOẠ", heading="How a new medicine is developed",
       items=[
        dict(t="Laboratory research", d="scientists identify a promising compound"),
        dict(t="Pre-clinical testing", d="tested on cells and animals for safety"),
        dict(t="Clinical trials (3 phases)", d="a small group of volunteers → hundreds → thousands of patients"),
        dict(t="Government approval", d="regulators review the trial results"),
        dict(t="Manufacturing & monitoring", d="mass production; side effects are still tracked"),
       ]),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, the development of a new medicine **involves five main stages**, **beginning with** laboratory research and **culminating in** mass production, with testing on humans taking place only after safety has been checked.",
              "In the first stage, scientists identify a promising compound, which is then tested on cells and animals. **Once its safety has been confirmed**, the medicine **moves on to** clinical trials, which **are carried out in three phases**, starting with a small group of volunteers and gradually expanding to thousands of patients."]),
  dict(type="list", pill="📌 CỤM TỪ BAND 7+", heading="Nối các bước cho mượt",
       items=[
        dict(t="involve X main stages", d="gồm X giai đoạn chính"),
        dict(t="begin with … and culminate in …", d="bắt đầu bằng … và kết thúc với …"),
        dict(t="Once sth has been confirmed, …", d="khi … đã được xác nhận thì …"),
        dict(t="move on to (the next stage)", d="chuyển sang (giai đoạn tiếp theo)"),
        dict(t="be carried out in three phases", d="được tiến hành theo ba giai đoạn"),
       ]),
 ],
 caption="""💊 BÀI MẪU WRITING TASK 1 – PROCESS: MỘT LOẠI THUỐC MỚI RA ĐỜI THẾ NÀO?

Đề: Sơ đồ thể hiện quy trình phát triển một loại thuốc mới, từ phòng thí nghiệm đến khi sản xuất hàng loạt. (Sơ đồ minh hoạ do IELTS Ngọc Tỉnh tự tạo)

Cách viết overview cho Process: nêu SỐ GIAI ĐOẠN + điểm BẮT ĐẦU + điểm KẾT THÚC. Không cần số liệu.
→ five main stages, beginning with laboratory research and culminating in mass production.

Body: chia quy trình làm 2 nửa, mỗi đoạn 2–3 bước. Dùng từ nối thời gian đa dạng thay vì “First… Second… Third…”.

Cụm từ nên học:
• involve X main stages
• begin with … and culminate in …
• Once sth has been confirmed, …
• move on to the next stage
• be carried out in three phases

⚠️ Lỗi hay gặp: dùng chủ động với chủ ngữ là vật: “The medicine tests on animals.” → The medicine IS TESTED on animals.

👉 Thử viết Body 2 (Government approval, Manufacturing & monitoring) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“After the trials, the results are reviewed by government regulators, and the medicine can only be sold once it has been approved. Finally, it is manufactured on a large scale, although its side effects continue to be monitored.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 09/05 – Thử thách điền 1 từ (Wildlife) ----------------
post("2027-05-09", "thu-thach-dien-1-tu-wildlife", "quiz", "ink",
 "Thử thách 8 câu: điền 1 từ (open cloze) chủ đề Wildlife",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="Điền 1 từ:\n**8 chỗ trống**\nchủ đề Wildlife",
       sub="Giới từ, mạo từ, cấu trúc… – mỗi chỗ trống chỉ có 1 từ đúng. Thử trước khi xem đáp án nhé!",
       tags=["Reading", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Điền **1 từ** vào mỗi chỗ trống",
       qs=["Many species are ______ the verge of extinction.",
           "Bees play a key role ______ pollinating crops.",
           "Tigers are ______ largest members of the cat family.",
           "Plastic waste has a devastating impact ______ marine life."]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["Not ______ do zoos protect animals, but they also educate visitors.",
           "Many people are unaware ______ how many animals die on our roads.",
           "Hunting has been banned, ______ means that wildlife numbers are recovering.",
           "The more forests we cut down, ______ fewer places animals have to live."],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 cấu trúc đáng lưu",
       cols=["Cấu trúc", "Ví dụ"],
       rows=[["on the verge of", "on the verge of extinction"],
             ["play a role in + V-ing", "play a key role in pollinating crops"],
             ["have an impact on", "a devastating impact on marine life"],
             ["Not only + đảo ngữ, but also", "Not only do zoos protect…"],
             ["The + so sánh hơn, the + so sánh hơn", "The more…, the fewer…"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: ĐIỀN 1 TỪ – CHỦ ĐỀ WILDLIFE

Dạng điền 1 từ (open cloze) không cho sẵn lựa chọn – bạn phải hiểu CẤU TRÚC của cả câu. Đây là cách luyện ngữ pháp và collocation rất hiệu quả.

Luật chơi: điền đúng 1 từ vào mỗi chỗ trống. Làm xong comment số câu bạn đúng nhé!

5 cấu trúc đáng lưu:
• on the verge of extinction – bên bờ tuyệt chủng
• play a key role in + V-ing – đóng vai trò quan trọng trong …
• have a devastating impact on … – tác động tàn phá lên …
• Not only + trợ động từ + S + V, but … also … – không những … mà còn …
• The + so sánh hơn …, the + so sánh hơn … – càng … càng …

⚠️ Bẫy: câu 7 – “which” nối cả mệnh đề phía trước (việc cấm săn bắt), không thể thay bằng “that” sau dấu phẩy.

💡 Mẹo: trước khi điền, đọc cả câu và hỏi “chỗ trống cần loại từ gì?” – giới từ, mạo từ, đại từ quan hệ hay trạng từ?

👉 Lưu bài lại để ôn nhé!""",
 comment="""✅ ĐÁP ÁN
1. on (on the verge of)
2. in (play a role in)
3. the (the largest)
4. on (have an impact on)
5. only (Not only… but also)
6. of (unaware of)
7. which
8. the (The more…, the fewer…)""",
 tags="#TuVungIELTS #IELTSReading"),
]
