"""35 bài ảnh Fanpage – 01/03 → 04/04/2027 (batch a3).
Chủ đề từ vựng: News & media, Advertising, Crime & law, Government & society, Arts & culture."""
from kit_anh import post, pdf_post

POSTS = [
# ---------------- T2 01/03 – Ngữ pháp: danh từ hoá ----------------
post("2027-03-01", "danh-tu-hoa-cau-hoc-thuat", "grammar", "navy",
 "Danh từ hoá: biến mệnh đề thành cụm danh từ cho câu Writing học thuật",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🧱",
       title="Viết câu **học thuật**\nbằng danh từ hoá\nnhư Band 7",
       sub="4 cách biến cả mệnh đề thành một cụm danh từ – câu gọn, chặt và trang trọng hơn.",
       tags=["Writing Task 1 & 2", "Ví dụ ❌ → ✅"]),
  dict(type="compare", pill="① ĐỘNG TỪ → DANH TỪ  •  ② TÍNH TỪ → DANH TỪ",
       heading="Biến mệnh đề thành **cụm danh từ**",
       rows=[
        dict(label="① Động từ → danh từ làm chủ ngữ",
             bad="Because newspapers sell fewer copies, many journalists have lost their jobs.",
             good="**The decline in newspaper sales** has cost many journalists their jobs.",
             note="sell fewer → the decline in sales; mệnh đề “Because…” biến mất, câu gọn hơn."),
        dict(label="② Tính từ → danh từ",
             bad="Many readers worry that online news is often inaccurate.",
             good="**The inaccuracy of online news** is a growing concern for readers.",
             note="inaccurate → inaccuracy; worry → a (growing) concern."),
       ]),
  dict(type="compare", pill="③ GỘP HAI CÂU  •  ④ GIỚI TỪ ĐI KÈM",
       heading="Gọn hơn – nhưng **đừng sai giới từ**",
       rows=[
        dict(label="③ Gộp hai câu: trạng từ → tính từ",
             bad="Rumours spread quickly on social media. This can cause panic.",
             good="**The rapid spread of rumours** on social media can cause panic.",
             note="spread quickly → the rapid spread of …"),
        dict(label="④ Danh từ hoá đi với giới từ cố định",
             bad="The influence of television to children is widely debated.",
             good="The influence of television **on** children is widely debated.",
             note="influence / impact / effect ON • demand FOR • access TO • decline IN"),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Điền **danh từ + giới từ**",
       instr="Dùng dạng danh từ của từ in đậm, thêm giới từ phù hợp.",
       qs=["Online newspapers **grew** rapidly. → The rapid ______ online newspapers surprised many.",
           "Teenagers can easily **access** fake news. → Teenagers have easy ______ fake news.",
           "Readers increasingly **demand** short videos. → There is an increasing ______ short videos.",
           "Advertising strongly **influences** young viewers. → Advertising has a strong ______ young viewers."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧱 VIẾT CÂU HỌC THUẬT NHƯ BAND 7: DANH TỪ HOÁ

Văn viết học thuật thích CỤM DANH TỪ hơn mệnh đề dài. So sánh:
• Because newspapers sell fewer copies, many journalists have lost their jobs.
• The decline in newspaper sales has cost many journalists their jobs.
Câu thứ hai ngắn hơn, chặt hơn và rất “Writing”.

4 cách cần nhớ:
① Động từ → danh từ làm chủ ngữ: sell fewer → the decline in sales
② Tính từ → danh từ: inaccurate → the inaccuracy of …
③ Gộp hai câu, trạng từ → tính từ: spread quickly → the rapid spread of …
④ Nhớ giới từ đi kèm: influence / impact / effect ON, demand FOR, access TO, decline IN

⚠️ Lỗi hay gặp: “the influence of TV to children” → phải là “the influence of TV ON children”.

💡 Đừng danh từ hoá mọi câu – xen kẽ với câu ngắn, chủ động thì bài mới dễ đọc.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. growth of
2. access to
3. demand for
4. influence on""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 02/03 – Từ vựng: News & media ----------------
post("2027-03-02", "tu-vung-news-media-band-8", "vocab", "mint",
 "6 cụm từ chủ đề News & Media cho Writing Task 2 Band 7.5+",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="📰",
       title="Chủ đề **News & Media**\n6 cụm từ Band 8\nngoài “fake news”",
       sub="Nói về báo chí chất lượng và thông tin méo mó – đúng sắc thái, đúng collocation.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Báo chí **chất lượng**", items=[
       dict(w="editorial independence", pos="(n)", vi="sự độc lập trong biên tập (không bị chi phối)",
            col=["maintain editorial independence"],
            ex="Public broadcasters must **maintain editorial independence** from the government."),
       dict(w="investigative journalism", pos="(n)", vi="báo chí điều tra",
            col=["a piece of investigative journalism"],
            ex="**Investigative journalism** often exposes corruption that would otherwise stay hidden."),
       dict(w="the 24-hour news cycle", pos="(n)", vi="vòng quay tin tức liên tục 24/7",
            col=["driven by the 24-hour news cycle"],
            ex="**The 24-hour news cycle** pressures reporters to publish before checking every fact."),
  ]),
  dict(type="vocab", heading="Thông tin **méo mó**", items=[
       dict(w="disinformation", pos="(n)", vi="tin sai được tung ra CỐ Ý (≠ misinformation: sai nhưng vô tình)",
            col=["a disinformation campaign"],
            ex="**Disinformation campaigns** are designed to confuse voters before elections."),
       dict(w="a filter bubble", pos="(n)", vi="“bong bóng lọc” – thuật toán chỉ cho xem nội dung hợp ý mình",
            col=["be trapped in a filter bubble"],
            ex="Personalised news feeds can trap users in **a filter bubble**."),
       dict(w="undermine trust in", pos="(v)", vi="làm suy giảm niềm tin vào",
            col=["undermine public trust in the media"],
            ex="Repeated factual errors **undermine trust in** even respected newspapers."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="investigative journalism • disinformation • filter bubble • editorial independence",
       qs=["Months of ______ revealed that the factory had hidden safety problems.",
           "Fake accounts that spread false claims on purpose are a classic source of ______.",
           "If your feed only shows views you agree with, you may be stuck in a ______.",
           "A newspaper owned by a politician may struggle to keep its ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""📰 CHỦ ĐỀ NEWS & MEDIA: 6 CỤM TỪ BAND 8 NGOÀI “FAKE NEWS”

Đề Task 2 về báo chí, mạng xã hội, tin giả xuất hiện khá thường xuyên. Nhưng nếu cả bài chỉ có “fake news” và “social media” thì Lexical Resource rất khó lên 7+.

Báo chí chất lượng:
• maintain editorial independence – giữ sự độc lập trong biên tập
• investigative journalism – báo chí điều tra
• the 24-hour news cycle – vòng quay tin tức 24/7

Thông tin méo mó:
• disinformation – tin sai tung ra CỐ Ý
• a filter bubble – “bong bóng lọc” do thuật toán tạo ra
• undermine trust in … – làm suy giảm niềm tin vào …

⚠️ Phân biệt: misinformation = thông tin sai (người chia sẻ có thể không biết là sai); disinformation = thông tin sai được tung ra CỐ Ý để đánh lừa. Dùng đúng hai từ này là một điểm cộng rõ rệt.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. investigative journalism
2. disinformation
3. filter bubble
4. editorial independence""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 03/03 – Cách làm dạng bài: Listening Short-answer questions ----------------
post("2027-03-03", "listening-short-answer-bao-tang", "skill", "sky",
 "Listening Short-answer Questions: 4 bước + bài luyện ngắn chủ đề bảo tàng nghệ thuật",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🎧",
       title="Listening:\n**Short-answer**\nđừng mất điểm oan",
       sub="4 bước làm dạng trả lời câu hỏi ngắn + bài luyện ngắn: chuyến tham quan bảo tàng.",
       tags=["Listening", "Arts & culture"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc kỹ giới hạn số từ", d="ONE WORD AND/OR A NUMBER → viết 2 từ là sai"),
        dict(t="Gạch chân TỪ HỎI để biết cần nghe gì", d="Which day → thứ; How much → số tiền; What → đồ vật"),
        dict(t="Nghe cả câu, cẩn thận thông tin bị SỬA LẠI", d="“It used to be…, but now…” → đáp án là thông tin sau"),
        dict(t="Soát chính tả và số ít / số nhiều", d="viết sai chính tả thì không được điểm"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn nghe ngắn", fs=26, label="🎧 TRANSCRIPT (tự viết)",
       paras=["Welcome to the City Art Museum. We're open from half past nine every day except Monday.",
              "Adult tickets cost twelve dollars, but students pay half price, so that's six dollars.",
              "Paintings by local artists used to be on the ground floor, but they're now on the second floor.",
              "You're welcome to take photos, but please don't use a flash."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Trả lời – ONE WORD AND/OR A NUMBER",
       instr="Che ảnh 3, đọc câu hỏi trước rồi mới xem lại transcript.",
       qs=["Which day is the museum closed?",
           "How much does a student ticket cost?",
           "Which floor are the local artists' paintings on now?",
           "What must visitors NOT use when taking photos?"],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎧 LISTENING SHORT-ANSWER QUESTIONS: ĐỪNG MẤT ĐIỂM OAN

Dạng trả lời câu hỏi ngắn (Short-answer Questions) nhìn thì dễ, nhưng rất nhiều bạn mất điểm vì những lỗi nhỏ: viết quá số từ, sai chính tả, chọn thông tin bị người nói sửa lại.

4 bước cần nhớ:
1️⃣ Đọc kỹ giới hạn số từ: ONE WORD AND/OR A NUMBER → chỉ 1 từ và/hoặc 1 con số
2️⃣ Gạch chân từ hỏi để biết cần nghe gì: Which day → thứ, How much → số tiền, What → đồ vật
3️⃣ Nghe cả câu, cẩn thận thông tin bị sửa lại
4️⃣ Soát chính tả, số ít / số nhiều

⚠️ Bẫy kinh điển: “Paintings used to be on the ground floor, but they're now on the second floor.” → đáp án là second, không phải ground.

💡 Mẹo: tranh thủ thời gian đọc trước câu hỏi để gạch chân từ hỏi và từ khoá.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. Monday
2. 6 ($6)
3. second / 2nd (bẫy: ground – đó là vị trí cũ; viết “the second floor” là quá 1 từ)
4. flash""",
 tags="#IELTSListening #MeoIELTS"),

# ---------------- T5 04/03 – Cụm từ: nói về tin tức ----------------
post("2027-03-04", "cum-tu-noi-ve-tin-tuc", "phrase", "grape",
 "6 cụm từ tự nhiên khi nói về tin tức, thời sự trong Speaking",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🗞️",
       title="Nói về **tin tức**\nkhông chỉ\n“I read news”",
       sub="6 cụm từ tự nhiên khi kể bạn theo dõi tin tức thế nào – hợp Speaking Part 1–3.",
       tags=["Speaking Part 1 & 3", "News & media"]),
  dict(type="vocab", heading="Khi **theo dõi** tin tức", items=[
       dict(w="skim the headlines", pos="(phrase)", vi="đọc lướt các tiêu đề chính",
            col=["skim the headlines over breakfast"],
            ex="I usually just **skim the headlines** on my phone over breakfast."),
       dict(w="follow (a story) closely", pos="(phrase)", vi="theo dõi sát (một sự kiện)",
            col=["follow the election closely"],
            ex="I **followed the story closely** because it happened in my hometown."),
       dict(w="breaking news", pos="(n)", vi="tin nóng, tin vừa xảy ra",
            col=["a breaking news alert"],
            ex="My phone keeps buzzing with **breaking news** alerts."),
  ]),
  dict(type="vocab", heading="Khi tin **lan nhanh** hoặc đáng ngờ", items=[
       dict(w="take sth with a pinch of salt", pos="(idiom)", vi="nghe với thái độ dè chừng, không tin hết",
            col=["take online rumours with a pinch of salt"],
            ex="I **take** celebrity gossip **with a pinch of salt**."),
       dict(w="spread like wildfire", pos="(idiom)", vi="lan nhanh chóng mặt",
            col=["news spreads like wildfire"],
            ex="The video **spread like wildfire** – everyone had seen it by lunchtime."),
       dict(w="hit the headlines", pos="(idiom)", vi="lên báo, trở thành tin nổi bật",
            col=["hit the headlines for …"],
            ex="A local student **hit the headlines** for inventing a cheap water filter."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="skim the headlines • with a pinch of salt • spread like wildfire • hit the headlines",
       qs=["I don't have time to read every article, so I just ______.",
           "Rumours about exam papers being leaked always ______.",
           "Our school ______ when its robotics team won an international prize.",
           "Health tips from random TikTok accounts should be taken ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🗞️ NÓI VỀ TIN TỨC: ĐỪNG CHỈ “I READ NEWS EVERY DAY”

“Do you often read the news?”, “How do people in your country get news?” là câu hỏi quen thuộc trong Speaking Part 1 và Part 3. Thử 6 cụm tự nhiên này:

Khi theo dõi tin tức:
• skim the headlines – đọc lướt tiêu đề
• follow a story closely – theo dõi sát một sự kiện
• breaking news – tin nóng

Khi tin lan nhanh hoặc đáng ngờ:
• take sth with a pinch of salt – nghe với thái độ dè chừng
• spread like wildfire – lan nhanh chóng mặt
• hit the headlines – lên báo, thành tin nổi bật

⚠️ Lỗi hay gặp: “I read news” → nói “I read the news”. Và news là danh từ không đếm được: “a piece of news”, không nói “a news”.

👉 Bạn thường đọc tin tức ở đâu? Trả lời bằng 1–2 câu có dùng một cụm trong bài nhé!""",
 comment="""✅ ĐÁP ÁN
1. skim the headlines
2. spread like wildfire
3. hit the headlines
4. with a pinch of salt""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 05/03 – Bài mẫu Writing Task 2: quảng cáo ----------------
post("2027-03-05", "bai-mau-task2-quang-cao-discuss", "writing", "cream",
 "Bài mẫu Writing Task 2 Discuss both views: quảng cáo – tạo nhu cầu ảo hay cung cấp thông tin?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="📢",
       title="Quảng cáo:\n**gây lãng phí**\nhay hữu ích?",
       sub="Dạng Discuss both views – đề tự soạn, dàn ý và đoạn thân bài mẫu tô sẵn cụm hay.",
       tags=["Writing Task 2", "Advertising"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people think that advertising encourages us to buy things we do not really need. Others believe it gives consumers useful information about products. Discuss both views and give your own opinion.__",
              "**Body 1 – Quan điểm 1:** quảng cáo đánh vào cảm xúc, khiến ta muốn mua đồ không cần.",
              "**Body 2 – Quan điểm 2 (của mình):** giúp so sánh sản phẩm, hỗ trợ doanh nghiệp nhỏ → cạnh tranh, giá tốt hơn."]),
  dict(type="text", heading="Thân bài 2 – **quan điểm của mình**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**On the other hand**, advertising **plays a valuable role in** helping consumers **make informed choices**. Adverts for new smartphones, for example, **highlight key features** and prices, allowing buyers to compare options without visiting several shops.",
              "Advertising also gives small businesses a chance to reach customers, which **in turn** increases competition and **keeps prices down**."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Advertising",
       items=[
        dict(t="play a valuable role in + V-ing", d="đóng vai trò quan trọng trong việc …"),
        dict(t="make informed choices", d="lựa chọn sáng suốt (vì có đủ thông tin)"),
        dict(t="highlight key features", d="làm nổi bật tính năng chính"),
        dict(t="…, which in turn …", d="…, điều này đến lượt nó lại … (chuỗi hệ quả)"),
        dict(t="keep prices down", d="giữ giá ở mức thấp"),
       ]),
 ],
 caption="""📢 BÀI MẪU WRITING TASK 2: QUẢNG CÁO – GÂY LÃNG PHÍ HAY HỮU ÍCH?

Đề (tự soạn): Some people think that advertising encourages us to buy things we do not really need. Others believe it gives consumers useful information about products. Discuss both views and give your own opinion.

Dàn ý gọn:
• Body 1: quảng cáo đánh vào cảm xúc → mua đồ không cần
• Body 2 (quan điểm của mình): giúp so sánh sản phẩm + hỗ trợ doanh nghiệp nhỏ
• Kết bài: cả hai đều có lý, nhưng lợi ích lớn hơn nếu người mua tỉnh táo

Điểm hay của đoạn mẫu:
• Có ví dụ cụ thể (adverts for new smartphones…)
• Chuỗi hệ quả rõ ràng: small businesses reach customers → which in turn increases competition → keeps prices down
• Cụm từ đắt: make informed choices, highlight key features

⚠️ Lỗi hay gặp với dạng Discuss both views: quên nêu quan điểm của mình. Đề có “give your own opinion” thì mở bài và kết bài đều phải nói rõ bạn nghiêng về bên nào.

👉 Thử viết câu chủ đề cho Body 1 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“On the one hand, many adverts are designed to appeal to our emotions rather than our needs, persuading us that a new product will make us happier or more attractive.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 06/03 – Bài mẫu Writing Task 2: đọc tin trên mạng xã hội ----------------
post("2027-03-06", "bai-mau-task2-tin-tuc-mang-xa-hoi", "writing", "cream",
 "Bài mẫu Writing Task 2 Advantages/Disadvantages: đọc tin tức qua mạng xã hội",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="📲",
       title="Đọc tin qua\n**mạng xã hội**:\nlợi hay hại nhiều hơn?",
       sub="Dạng Advantages outweigh disadvantages? – đề tự soạn, mở bài và thân bài mẫu.",
       tags=["Writing Task 2", "News & media"]),
  dict(type="text", heading="Đề bài & mở bài", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Nowadays, more and more people get their news from social media rather than from newspapers or television. Do the advantages of this development outweigh the disadvantages?__",
              "**Mở bài mẫu:** Social media has become **the main source of news** for a growing number of people, **particularly the young**. Although this offers speed and convenience, I believe **the drawbacks outweigh the benefits**."]),
  dict(type="text", heading="Thân bài – **mặt hạn chế**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**The most serious drawback is** the spread of unreliable information. Unlike professional journalists, ordinary users **are not bound by** any **code of conduct**, so a rumour can reach millions of people before anyone checks it.",
              "**Moreover**, algorithms tend to show users stories that **confirm their existing views**, which may gradually make society more divided."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Advantages / Disadvantages",
       items=[
        dict(t="the main source of news / information", d="nguồn tin chính"),
        dict(t="the drawbacks outweigh the benefits", d="mặt hại lớn hơn mặt lợi – nêu rõ quan điểm ngay mở bài"),
        dict(t="The most serious drawback is …", d="mở đoạn hạn chế, thay cho “Firstly, …”"),
        dict(t="be (not) bound by a code of conduct", d="(không) bị ràng buộc bởi quy tắc nghề nghiệp"),
        dict(t="confirm one's existing views", d="củng cố quan điểm sẵn có"),
       ]),
 ],
 caption="""📲 BÀI MẪU WRITING TASK 2: ĐỌC TIN QUA MẠNG XÃ HỘI – LỢI HAY HẠI NHIỀU HƠN?

Đề (tự soạn): Nowadays, more and more people get their news from social media rather than from newspapers or television. Do the advantages of this development outweigh the disadvantages?

Cách xử lý dạng “Advantages outweigh disadvantages?”:
• Mở bài: paraphrase đề + trả lời THẲNG: lợi nhiều hơn hay hại nhiều hơn
• Body 1: mặt yếu hơn (tin nhanh, miễn phí, tiện)
• Body 2: mặt mạnh hơn – lý do bạn chọn (tin thất thiệt, thuật toán)
• Kết bài: khẳng định lại

Điểm hay của đoạn mẫu:
• Câu chủ đề rõ: The most serious drawback is…
• So sánh để giải thích: Unlike professional journalists, ordinary users…
• Hệ quả dài hạn: may gradually make society more divided

⚠️ Lỗi hay gặp: chỉ liệt kê lợi và hại mà không trả lời câu hỏi “bên nào lớn hơn” → Task Response khó vượt band 6.

👉 Thử viết câu chủ đề cho Body 1 (mặt lợi) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“Admittedly, social media allows people to follow events as they happen, often for free and with just a few taps on their phones.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 07/03 – Thử thách: sắc thái từ chủ đề Media ----------------
post("2027-03-07", "thu-thach-sac-thai-tu-media", "quiz", "ink",
 "Thử thách 8 câu: chọn từ đúng sắc thái chủ đề Media & Advertising",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu – 3 lựa chọn\n**đúng sắc thái**\nchủ đề Media",
       sub="Cả ba từ đều “na ná nghĩa” – nhưng chỉ một từ đúng ngữ cảnh. Thử sức Band 8!",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **đúng ngữ cảnh**",
       qs=[dict(q="The article ______ that the minister had lied, but offered no proof.", opts=["alleged", "proved", "confirmed"]),
           dict(q="The report was criticised for being ______, as it presented only one side.", opts=["partial", "impartial", "unbiased"]),
           dict(q="Celebrities who ______ products they have never used mislead their fans.", opts=["approve", "endorse", "support"]),
           dict(q="The newspaper had to ______ the story after it was proved false.", opts=["recall", "revoke", "retract"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="The advert was banned because it ______ the health benefits of the drink.", opts=["enlarged", "exaggerated", "expanded"]),
           dict(q="Journalists must protect the ______ of their sources.", opts=["anonymous", "unknown", "anonymity"]),
           dict(q="The documentary ______ a vivid picture of life in rural Vietnam.", opts=["paints", "draws", "makes"]),
           dict(q="The tabloid is known for its ______ headlines, designed to shock readers.", opts=["sensible", "sensational", "sensitive"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 cặp sắc thái đáng lưu",
       cols=["Từ", "Sắc thái"],
       rows=[["allege ≠ prove", "cáo buộc (chưa có bằng chứng) ≠ chứng minh"],
             ["partial ≠ impartial", "thiên vị ≠ công bằng, khách quan"],
             ["endorse a product", "đứng ra quảng bá, bảo chứng"],
             ["retract a story", "rút lại bài / tin đã đăng"],
             ["sensational ≠ sensible", "giật gân ≠ hợp lý, khôn ngoan"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU CHỌN TỪ ĐÚNG SẮC THÁI

Ở band 7.5–8, giám khảo chú ý xem bạn có dùng từ ĐÚNG SẮC THÁI không. “Allege” và “prove” đều liên quan đến việc khẳng định, nhưng một từ là chưa có bằng chứng, một từ là đã chứng minh xong.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 cặp sắc thái đáng lưu:
• allege ≠ prove – cáo buộc ≠ chứng minh
• partial ≠ impartial – thiên vị ≠ khách quan (partial ở đây KHÔNG có nghĩa “một phần”)
• endorse a product – đứng ra quảng bá, bảo chứng cho sản phẩm
• retract a story – rút lại bài báo đã đăng
• sensational ≠ sensible – giật gân ≠ hợp lý

💡 Mẹo: khi tra từ, đọc thêm 2–3 câu ví dụ để thấy từ đó hay đi với danh từ nào (paint a picture, retract a statement…).

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. A – alleged (cáo buộc, chưa có bằng chứng)
2. A – partial (thiên vị)
3. B – endorse
4. C – retract
5. B – exaggerated
6. C – anonymity (sau “the” cần danh từ)
7. A – paints (paint a vivid picture of …)
8. B – sensational""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 08/03 – Ngữ pháp: used to / be used to / get used to ----------------
post("2027-03-08", "used-to-be-used-to-get-used-to", "grammar", "navy",
 "used to / be used to / get used to: 4 quy tắc hết nhầm (ví dụ mừng 8/3)",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="💐",
       title="used to, be used to\nhay **get used to**?\nHết nhầm hôm nay",
       sub="3 cấu trúc trông giống nhau nhưng nghĩa khác hẳn – ví dụ dành tặng mẹ, bà, chị nhân 8/3.",
       tags=["Speaking Part 1 & 2", "Ví dụ ❌ → ✅"]),
  dict(type="compare", pill="① USED TO + V  •  ② BE USED TO + V-ING",
       heading="Thói quen **đã qua** hay **đã quen**?",
       rows=[
        dict(label="① used to + V: thói quen trong quá khứ, nay không còn",
             bad="My mother use to make cakes for us every Sunday.",
             good="My mother **used to make** cakes for us every Sunday.",
             note="Nói về hiện tại thì dùng usually: My mother usually makes…"),
        dict(label="② be used to + V-ing / N: đã quen với",
             bad="As a nurse, my aunt is used to work night shifts.",
             good="As a nurse, my aunt **is used to working** night shifts.",
             note="“to” ở đây là giới từ → theo sau là V-ing hoặc danh từ."),
       ]),
  dict(type="compare", pill="③ GET USED TO  •  ④ CÂU PHỦ ĐỊNH",
       heading="Quá trình **làm quen** & câu phủ định",
       rows=[
        dict(label="③ get used to + V-ing: dần dần quen",
             bad="It took my sister months to get used to live alone.",
             good="It took my sister months to **get used to living** alone.",
             note="Nhấn mạnh QUÁ TRÌNH: I'm still getting used to…"),
        dict(label="④ Sau did / didn't → use to",
             bad="My grandmother didn't used to wear glasses.",
             good="My grandmother **didn't use to** wear glasses.",
             note="Câu hỏi cũng vậy: Did you use to…?"),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia động từ trong ngoặc",
       instr="Dùng used to / be used to / get used to cho đúng dạng.",
       qs=["My grandmother ______ (walk) five kilometres to school every day.",
           "My aunt is a doctor, so she ______ (work) long hours.",
           "When Mum moved to Saigon, she couldn't ______ (drive) in heavy traffic.",
           "______ you ______ (play) with dolls when you were little?"],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💐 USED TO, BE USED TO HAY GET USED TO? HẾT NHẦM TỪ HÔM NAY

Nhân ngày 8/3, các ví dụ hôm nay dành tặng mẹ, bà, cô, chị – những người phụ nữ quanh ta 💐

3 cấu trúc này trông giống nhau nhưng nghĩa khác hẳn:
① used to + V – thói quen trong quá khứ, nay không còn: My mother used to make cakes every Sunday.
② be used to + V-ing / N – đã quen với: My aunt is used to working night shifts.
③ get used to + V-ing – dần dần quen: It took my sister months to get used to living alone.
④ Phủ định / câu hỏi: didn't use to, Did you use to…? (không thêm -d)

⚠️ Lỗi hay gặp: “I am used to get up early.” → “to” ở đây là giới từ, phải là “I am used to getting up early.”

💡 Speaking Part 2 khi kể về người thân rất hợp để dùng “used to”: She used to tell me stories every night.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Và đừng quên gửi một lời chúc 8/3 đến những người phụ nữ bạn yêu thương!""",
 comment="""✅ ĐÁP ÁN
1. used to walk
2. is used to working
3. get used to driving
4. Did you use to play""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 09/03 – Từ vựng: Advertising ----------------
post("2027-03-09", "tu-vung-advertising-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Advertising dùng được cả Speaking lẫn Writing",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🛍️",
       title="Chủ đề **Advertising**\n6 cụm từ Band 7\nkhông chỉ “attractive”",
       sub="Quảng cáo hoạt động thế nào và mặt trái của nó – có collocation và câu ví dụ IELTS.",
       tags=["Speaking Part 3", "Writing Task 2"]),
  dict(type="vocab", heading="Quảng cáo **hoạt động** thế nào", items=[
       dict(w="eye-catching", pos="(adj)", vi="bắt mắt, gây chú ý ngay",
            col=["an eye-catching design / slogan"],
            ex="An **eye-catching** slogan helps people remember a brand."),
       dict(w="launch a campaign", pos="(v)", vi="tung ra một chiến dịch (quảng cáo)",
            col=["launch an advertising campaign"],
            ex="The company **launched a campaign** aimed at first-year university students."),
       dict(w="word of mouth", pos="(n)", vi="sự truyền miệng",
            col=["spread by word of mouth"],
            ex="Small cafés often grow through **word of mouth** rather than paid adverts."),
  ]),
  dict(type="vocab", heading="Mặt trái của **quảng cáo**", items=[
       dict(w="exaggerated claims", pos="(n)", vi="những lời quảng cáo phóng đại",
            col=["make exaggerated claims about …"],
            ex="Many beauty products **make exaggerated claims** about their results."),
       dict(w="create artificial needs", pos="(v)", vi="tạo ra nhu cầu “ảo”",
            col=["create artificial needs among consumers"],
            ex="Critics argue that advertising **creates artificial needs**, making us want things we never missed."),
       dict(w="pester power", pos="(n)", vi="khả năng trẻ em nài nỉ bố mẹ mua đồ",
            col=["rely on pester power"],
            ex="Toy companies rely on **pester power** to reach parents through their children."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="eye-catching • word of mouth • exaggerated claims • pester power",
       qs=["Advertisers know that ______ can persuade parents to buy toys.",
           "The café became popular through ______ – it never paid for a single advert.",
           "Bright colours and big fonts make a poster ______.",
           "The skin cream was banned from TV for making ______ about its results."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🛍️ CHỦ ĐỀ ADVERTISING: 6 CỤM TỪ BAND 7 THAY CHO “ATTRACTIVE”

Advertising là chủ đề rất hay gặp trong Speaking Part 3 và Writing Task 2: quảng cáo có tốt không, có nên cấm quảng cáo nhắm vào trẻ em không…

Quảng cáo hoạt động thế nào:
• eye-catching – bắt mắt
• launch a campaign – tung ra một chiến dịch
• word of mouth – sự truyền miệng

Mặt trái của quảng cáo:
• make exaggerated claims about … – quảng cáo phóng đại về …
• create artificial needs – tạo ra nhu cầu “ảo”
• pester power – khả năng trẻ con nài nỉ bố mẹ mua đồ

⚠️ Lỗi hay gặp: “an advertising” ❌. Advertising là danh từ không đếm được (ngành / hoạt động quảng cáo). Một mẩu quảng cáo cụ thể là “an advertisement” hoặc “an advert”.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. pester power
2. word of mouth
3. eye-catching
4. exaggerated claims""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 10/03 – Nâng band câu: Media & Advertising ----------------
post("2027-03-10", "nang-band-cau-quang-cao-tin-tuc", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề Advertising & Media từ 5.5 lên 7",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="📺",
       title="Cùng một ý\nBand 5.5 → **Band 7**\nkhác nhau ở đâu?",
       sub="Chủ đề Advertising & Media – Writing Task 2. Xem từng bậc để biết mình đang ở đâu.",
       tags=["Writing Task 2", "Media"]),
  dict(type="ladder", heading="Ý 1: Quảng cáo khiến trẻ **đòi mua đồ**",
       steps=[
        dict(band="5.5", text="Advertising makes children want to buy many things.", why="ý đúng nhưng chung chung: many things"),
        dict(band="6.0", text="Advertising encourages children to ask their parents for products they do not need.", why="encourage sb to V + chi tiết hơn"),
        dict(band="7.0", text="Adverts **aimed at children**, often featuring cartoon characters, can persuade them to **pester their parents for** toys and snacks they **do not genuinely need**.", why="cụ thể (cartoon characters) + collocation pester sb for"),
       ]),
  dict(type="ladder", heading="Ý 2: Học sinh nên **kiểm tra tin** trước khi chia sẻ",
       steps=[
        dict(band="5.5", text="Students should check the news before they share it because many news are fake.", why="lỗi: news không đếm được"),
        dict(band="6.0", text="Students should learn to check whether a piece of news is true before sharing it.", why="đúng ngữ pháp, rõ ý"),
        dict(band="7.0", text="Schools should **equip students with the skills to** judge the reliability of online information, **as false stories can spread far faster than corrections**.", why="giải pháp cụ thể + lý do thuyết phục"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước tự nâng band một câu",
       items=[
        dict(t="Gọi tên cụ thể đối tượng", d="advertising → adverts aimed at children, featuring cartoon characters"),
        dict(t="Dùng collocation chính xác", d="ask for → pester sb for; check → judge the reliability of"),
        dict(t="Thêm lý do bằng “as / because”", d="…, as false stories can spread far faster than corrections"),
        dict(t="Thử: nâng câu “TV has many bad programmes for children.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""📺 CÙNG MỘT Ý, VÌ SAO NGƯỜI NÀY 5.5, NGƯỜI KIA 7.0?

Từ band 5.5 lên 7 không cần “từ khó”. Hãy xem câu thay đổi thế nào qua từng bậc:

1️⃣ Gọi tên cụ thể đối tượng
“advertising” → “adverts aimed at children, often featuring cartoon characters”

2️⃣ Collocation chính xác
“ask their parents for” → “pester their parents for”
“check the news” → “judge the reliability of online information”

3️⃣ Thêm lý do thuyết phục
“…, as false stories can spread far faster than corrections.”

⚠️ Lỗi band 5 hay gặp: “many news are fake”. News là danh từ không đếm được → “a lot of news is fake” hoặc “many news stories are fake”.

✍️ Thử thách: nâng câu “TV has many bad programmes for children.” lên Band 7 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 7:
“Many TV programmes aimed at young viewers contain violent scenes, which children may copy without understanding the consequences.”
→ Cụ thể (aimed at young viewers, violent scenes) + hệ quả (which children may copy…).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 11/03 – Bài mẫu Speaking Part 2: một tin tức thú vị ----------------
post("2027-03-11", "speaking-part2-tin-tuc-thu-vi", "speaking", "grape",
 "Bài mẫu Speaking Part 2: Describe a piece of news that you found interesting",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="📰",
       title="Part 2: Describe\na **piece of news**\nyou found interesting",
       sub="Bài mẫu Band 7.5 tự nhiên, kèm 6 cụm từ để bạn “mượn” cho nhiều đề khác.",
       tags=["Speaking Part 2", "News & media"]),
  dict(type="cue", heading="Đề bài & cách triển khai",
       topic="Describe a piece of news that you found interesting.",
       bullets=["what the news was", "when and where you heard or read it", "who was involved",
                "and explain why you found it interesting."],
       tip="Chọn tin TÍCH CỰC, gần gũi – dễ kể, dễ có cảm xúc hơn tin chính trị, kinh tế."),
  dict(type="text", heading="Bài mẫu (rút gọn)", fs=26, label="🎙️ SAMPLE ANSWER",
       paras=["I'd like to talk about a story I **came across** on a local news website last spring. It was about a retired teacher in my province who **turned his living room into** a free library for village kids.",
              "What struck me was that he'd bought most of the books **out of his own pocket**. Within a year, dozens of children were **dropping by** after school.",
              "I found it interesting because it was such **a heart-warming story**, and it really **restored my faith in** human kindness."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho nhiều đề Part 2",
       items=[
        dict(t="come across (a story / an article)", d="tình cờ đọc được, bắt gặp"),
        dict(t="turn A into B", d="biến A thành B"),
        dict(t="(pay) out of one's own pocket", d="tự bỏ tiền túi"),
        dict(t="drop by", d="ghé qua (không hẹn trước)"),
        dict(t="a heart-warming story / restore my faith in …", d="câu chuyện ấm lòng / khiến tôi tin lại vào …"),
       ]),
 ],
 caption="""📰 BÀI MẪU SPEAKING PART 2: DESCRIBE A PIECE OF NEWS YOU FOUND INTERESTING

Đề về tin tức khiến nhiều bạn bí vì nghĩ phải kể tin “to tát”. Thật ra, chọn một tin nhỏ, tích cực, gần gũi sẽ dễ kể và tự nhiên hơn nhiều.

Cách triển khai 4 ý trong 2 phút:
• Tin gì → 1 câu tóm tắt rõ ràng
• Đọc / nghe ở đâu, khi nào → 1 câu ngắn
• Ai liên quan → thêm 1–2 chi tiết đặc biệt (tự bỏ tiền túi, trẻ em ghé đọc sách…)
• Vì sao thú vị → cảm xúc + điều bạn rút ra

6 cụm từ “mượn” được cho nhiều đề khác (người, sự kiện, nơi chốn):
come across • turn A into B • out of one's own pocket • drop by • a heart-warming story • restore my faith in

⚠️ Lỗi hay gặp: “a news” ❌ → “a piece of news” hoặc “a news story”.

💡 Bài mẫu chỉ để tham khảo cách triển khai. Khi thi, hãy kể câu chuyện của chính bạn.

👉 Tin tức nào gần đây làm bạn ấn tượng? Kể 2–3 câu bằng tiếng Anh dưới bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng ít nhất 2 cụm trong bài để trả lời đề “Describe a person who has helped your local community” (gợi ý: out of one's own pocket, restore my faith in).""",
 tags="#IELTSSpeaking #SpeakingPart2"),

# ---------------- T6 12/03 – Cách làm dạng bài: Reading Matching Headings ----------------
post("2027-03-12", "reading-matching-headings-bao-chi", "skill", "sky",
 "Reading Matching Headings: 4 bước + bài luyện chủ đề báo chí thời mạng xã hội",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🔎",
       title="Reading:\n**Matching Headings**\nđừng sập bẫy chi tiết",
       sub="Chọn tiêu đề cho từng đoạn – 4 bước + bài luyện chủ đề báo chí thời mạng xã hội.",
       tags=["Reading", "News & media"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc danh sách heading trước", d="gạch từ khoá Ý CHÍNH của mỗi heading"),
        dict(t="Đọc lướt CẢ đoạn, đừng chỉ dựa vào câu đầu", d="ý chính có thể nằm ở câu thứ hai hoặc câu cuối"),
        dict(t="Heading phải tóm ý TOÀN đoạn", d="heading chỉ khớp một chi tiết nhỏ → gần như chắc chắn là bẫy"),
        dict(t="Cẩn thận heading lặp lại từ trong bài", d="trùng từ (readers, communities…) chưa chắc là trùng ý"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn văn ngắn", fs=26, label="📖 READING (tự viết)",
       paras=["**A** For most of the twentieth century, a handful of newspapers and broadcasters decided what counted as news. Readers could choose which paper to buy, but not what appeared in it.",
              "**B** Today, anyone with a phone can publish a story. This has given a voice to communities that were once ignored, yet it has also made it far harder to tell reporting from rumour.",
              "**C** Some newsrooms now explain how each story was checked, hoping that this openness will win back readers who have lost faith in the media."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Chọn heading cho đoạn **A, B, C**",
       instr="5 heading cho 3 đoạn → có 2 heading thừa.",
       qs=["Opening up the checking process",
           "The mixed effects of letting everyone publish",
           "How readers chose their newspapers",
           "A time when a few organisations set the agenda",
           "Communities overlooked by the media"]),
 ],
 caption="""🔎 READING MATCHING HEADINGS: ĐỪNG SẬP BẪY CHI TIẾT

Matching Headings yêu cầu chọn tiêu đề phù hợp cho từng đoạn. Bẫy lớn nhất: heading nhắc đúng MỘT CHI TIẾT trong đoạn, nghe rất “khớp”, nhưng không phải ý chính của cả đoạn.

4 bước:
1️⃣ Đọc danh sách heading trước, gạch từ khoá ý chính
2️⃣ Đọc lướt cả đoạn, đừng chỉ dựa vào câu đầu
3️⃣ Heading phải tóm ý TOÀN đoạn
4️⃣ Cẩn thận heading lặp lại từ trong bài – trùng từ chưa chắc trùng ý

⚠️ Ví dụ trong bài luyện: đoạn B có nhắc “communities that were once ignored”, nhưng đó chỉ là một chi tiết. Ý chính của cả đoạn là việc ai cũng đăng tin được có cả mặt tốt lẫn mặt xấu.

💡 Thường số heading nhiều hơn số đoạn – luôn có heading thừa để đánh lừa.

👉 Ghi số heading (1–5) cho đoạn A, B, C rồi comment nhé!""",
 comment="""✅ ĐÁP ÁN
Đoạn A – 4 (a handful of newspapers and broadcasters decided what counted as news = a few organisations set the agenda)
Đoạn B – 2 (given a voice … yet … far harder to tell reporting from rumour = mixed effects)
Đoạn C – 1 (explain how each story was checked = opening up the checking process)
Heading 3 và 5 là bẫy: chỉ khớp một chi tiết nhỏ trong đoạn A và B.""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T7 13/03 – Bài mẫu Task 1 Bar chart: tội phạm ----------------
post("2027-03-13", "task1-bar-toi-pham-thanh-pho", "task1", "sky",
 "Bài mẫu Writing Task 1 Bar chart: số vụ phạm tội theo loại ở một thành phố",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="📊",
       title="Bar chart:\n**Các loại tội phạm**\n2010 và 2025",
       sub="Biểu đồ minh hoạ + bài mẫu dễ hiểu + cụm từ so sánh cơ bản dùng lại được.",
       tags=["Writing Task 1", "Bar chart"]),
  dict(type="chart", heading="Đề bài", kind="bar",
       title="Reported crimes in a city by type, 2010 and 2025 (thousands)",
       labels=["Burglary", "Car theft", "Shoplifting", "Online fraud", "Robbery"],
       series=[dict(name="2010", vals=[32, 18, 24, 5, 12]), dict(name="2025", vals=[20, 8, 26, 35, 9])],
       unit="", max=40, source="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo"),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, online fraud rose dramatically to become **the most common** crime in 2025, while most other types of crime became less common.",
              "In 2010, burglary was the most common crime, with 32,000 cases, **followed by** shoplifting **at** 24,000. Online fraud was **the least common**, at only 5,000 cases. By 2025, however, this figure **had risen to** 35,000, **seven times higher than** in 2010."]),
  dict(type="list", pill="📌 CỤM TỪ CƠ BẢN", heading="Dùng lại cho mọi bar chart",
       items=[
        dict(t="the most common / the least common", d="phổ biến nhất / ít phổ biến nhất"),
        dict(t="followed by … at …", d="tiếp theo là … với (số liệu)"),
        dict(t="had risen to … (by + năm)", d="đã tăng lên đến … (tính đến năm …)"),
        dict(t="seven times higher than …", d="cao gấp bảy lần …"),
       ]),
 ],
 caption="""📊 BÀI MẪU WRITING TASK 1 – BAR CHART: CÁC LOẠI TỘI PHẠM 2010 VÀ 2025

Đề: Biểu đồ thể hiện số vụ phạm tội được báo cáo ở một thành phố theo 5 loại (trộm đột nhập, trộm xe, ăn cắp ở cửa hàng, lừa đảo trực tuyến, cướp) năm 2010 và 2025, đơn vị: nghìn vụ. (Số liệu minh hoạ)

Cách viết overview: tìm điểm nổi bật nhất, KHÔNG nêu số liệu.
→ Lừa đảo trực tuyến tăng vọt, trở thành loại phổ biến nhất; phần lớn các loại khác giảm.

Body 1: mô tả năm 2010 (cao nhất – thấp nhất), rồi nêu thay đổi nổi bật nhất (online fraud).

⚠️ Lỗi hay gặp: viết số sai đơn vị. Biểu đồ ghi “thousands” → 32 nghĩa là 32,000 cases (32 nghìn vụ), không phải 32 cases.

Cụm từ dùng lại được:
• the most common / the least common
• followed by … at …
• had risen to …
• seven times higher than …

👉 Thử viết Body 2 (Burglary, Car theft, Robbery và Shoplifting năm 2025) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“Meanwhile, burglary fell from 32,000 to 20,000 cases, and the number of car thefts more than halved, dropping from 18,000 to 8,000. Robbery also decreased slightly to 9,000. Shoplifting was the only other crime to increase, rising marginally from 24,000 to 26,000.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 14/03 – Thử thách: word form chủ đề Crime ----------------
post("2027-03-14", "thu-thach-word-form-crime", "quiz", "ink",
 "Thử thách 8 câu: dạng từ (word form) chủ đề Crime & Law",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu word form\nchủ đề **Crime & Law**\nbạn đúng mấy câu?",
       sub="Biết từ gốc chưa đủ – phải dùng đúng dạng: danh từ, tính từ, người hay hành động?",
       tags=["Writing Task 2", "Reading"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Điền **dạng đúng** của từ trong ngoặc",
       qs=["The police are still looking for the two ______. (rob)",
           "Shoplifting is ______ and can lead to a heavy fine. (legal)",
           "The ______ against him was not strong enough. (evident)",
           "Many people feel ______ walking alone at night. (safe)"]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["The new law led to a sharp fall in ______ activity. (crime)",
           "He was found ______ of fraud after a long trial. (guilt)",
           "Harsh ______ do not always stop people from breaking the law. (punish)",
           "The ______ into the robbery took almost two years. (investigate)"],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 HỌ TỪ CẦN NHỚ", heading="Một từ – nhiều dạng",
       cols=["Từ gốc", "Các dạng hay dùng"],
       rows=[["rob", "robber (người) • robbery (vụ cướp)"],
             ["crime", "criminal (n/adj) • criminologist"],
             ["evident", "evidence (n, không đếm được)"],
             ["guilt", "guilty (adj) • be found guilty of"],
             ["investigate", "investigation into • investigator"]],
       tip="Sau “the + tính từ / số đếm” thường là danh từ → xem có cần số nhiều không."),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU WORD FORM CHỦ ĐỀ CRIME & LAW

Word form (dạng từ) là lỗi khiến nhiều bài Writing mất điểm Lexical Resource oan: biết từ “crime” nhưng lại viết “crime activity” thay vì “criminal activity”.

Luật chơi: điền dạng đúng của từ trong ngoặc. Comment số câu bạn làm đúng nhé!

Họ từ cần nhớ:
• rob → robber (người) / robbery (vụ cướp)
• crime → criminal (người phạm tội / thuộc về tội phạm)
• evident → evidence (không đếm được: a piece of evidence)
• guilt → guilty: be found guilty of …
• investigate → investigation into …

⚠️ Lỗi hay gặp: “many evidences” ❌ → evidence không đếm được: “a lot of evidence”, “several pieces of evidence”.

💡 Mẹo: nhìn từ đứng TRƯỚC chỗ trống. Sau “the / a / tính từ” → danh từ; sau “be / feel / seem” → tính từ.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. robbers (the two → danh từ số nhiều)
2. illegal
3. evidence
4. unsafe
5. criminal
6. guilty
7. punishments
8. investigation""",
 tags="#TuVungIELTS #IELTSWriting"),
]

POSTS += [
# ---------------- T2 15/03 – Ngữ pháp: mệnh đề phân từ ----------------
post("2027-03-15", "menh-de-phan-tu-having-done", "grammar", "navy",
 "Mệnh đề phân từ: Feeling…, Having done…, Faced with… cho câu Writing gọn và chặt",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔗",
       title="Having done…\nFaced with…\n**Câu mở đầu Band 7**",
       sub="Mệnh đề phân từ: 3 dạng giúp câu gọn hơn + 1 lỗi khiến câu “buồn cười”.",
       tags=["Writing Task 2", "Ví dụ ❌ → ✅"]),
  dict(type="compare", pill="① V-ING  •  ② HAVING + V3",
       heading="Rút gọn khi hai vế **cùng chủ ngữ**",
       rows=[
        dict(label="① V-ing: lý do / hành động cùng lúc",
             bad="Because they feel unsafe, many residents avoid the park at night.",
             good="**Feeling unsafe**, many residents avoid the park at night.",
             note="Chủ ngữ hai vế đều là “many residents” → mới rút gọn được."),
        dict(label="② Having + V3: việc xảy ra TRƯỚC",
             bad="After the city had installed more streetlights, it saw fewer robberies.",
             good="**Having installed** more streetlights, the city saw fewer robberies.",
             note="Nhấn mạnh việc A xong rồi mới dẫn đến B."),
       ]),
  dict(type="compare", pill="③ V3 (BỊ ĐỘNG)  •  ④ LỖI CHỦ NGỮ TREO",
       heading="**Faced with…** và lỗi khiến câu “buồn cười”",
       rows=[
        dict(label="③ V3: nghĩa bị động (Faced with / Inspired by)",
             bad="Because the government was faced with rising crime, it hired more police.",
             good="**Faced with rising crime**, the government hired more police officers.",
             note="Faced with = khi phải đối mặt với; Inspired by = được truyền cảm hứng bởi."),
        dict(label="④ Chủ ngữ phải là người thực hiện hành động",
             bad="Walking home late, my phone was stolen.",
             good="**Walking home late**, I had my phone stolen.",
             note="Chiếc điện thoại không tự “đi bộ về nhà” → chủ ngữ phải là “I”."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Viết lại bằng **mệnh đề phân từ**",
       instr="Rút gọn vế đầu tiên của mỗi câu.",
       qs=["Because she felt nervous, she practised her speech again.",
           "After they had read the report, the ministers changed the policy.",
           "When the city was faced with heavy traffic, it built a metro line.",
           "As it was written in simple English, the law was easy to understand."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔗 HAVING DONE…, FACED WITH…: MỞ ĐẦU CÂU NHƯ BAND 7

Mệnh đề phân từ giúp bạn gộp hai ý vào một câu gọn gàng, đồng thời thể hiện Grammatical Range rõ rệt trong Writing Task 2.

3 dạng cần nhớ:
① V-ing – lý do / hành động cùng lúc: Feeling unsafe, many residents avoid the park at night.
② Having + V3 – việc xảy ra trước: Having installed more streetlights, the city saw fewer robberies.
③ V3 – nghĩa bị động: Faced with rising crime, the government hired more police officers.

⚠️ Lỗi “chủ ngữ treo” rất hay gặp: “Walking home late, my phone was stolen.” → nghe như chiếc điện thoại đang đi bộ! Sửa: “Walking home late, I had my phone stolen.”

💡 Quy tắc vàng: chỉ rút gọn khi hai vế CÙNG chủ ngữ. Viết xong, hỏi lại: “Ai làm hành động ở vế đầu?” – đó phải là chủ ngữ của vế sau.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. Feeling nervous, she practised her speech again.
2. Having read the report, the ministers changed the policy.
3. Faced with heavy traffic, the city built a metro line.
4. Written in simple English, the law was easy to understand.""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 16/03 – Từ vựng: Crime & law ----------------
post("2027-03-16", "tu-vung-crime-law-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Crime & Law cho Writing Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="⚖️",
       title="Chủ đề **Crime & Law**\n6 cụm từ Band 7\nkhông chỉ “bad people”",
       sub="Từ xét xử đến phòng chống tội phạm – có collocation và câu ví dụ IELTS.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="**Xét xử** & trừng phạt", items=[
       dict(w="be convicted of", pos="(v)", vi="bị kết án (vì tội gì)",
            col=["be convicted of theft / fraud"],
            ex="He **was convicted of** fraud and ordered to pay a heavy fine."),
       dict(w="a first-time offender", pos="(n)", vi="người phạm tội lần đầu",
            col=["first-time offenders deserve a second chance"],
            ex="Judges are often more lenient with **first-time offenders**."),
       dict(w="go unpunished", pos="(v)", vi="không bị trừng phạt",
            col=["crimes go unpunished"],
            ex="When crimes **go unpunished**, people lose faith in the system."),
  ]),
  dict(type="vocab", heading="**Phòng chống** & công bằng", items=[
       dict(w="crime prevention", pos="(n)", vi="việc phòng chống tội phạm",
            col=["invest in crime prevention"],
            ex="Street lighting is a cheap but effective form of **crime prevention**."),
       dict(w="a visible police presence", pos="(n)", vi="sự hiện diện rõ ràng của cảnh sát",
            col=["maintain a visible police presence"],
            ex="**A visible police presence** in parks makes residents feel safer."),
       dict(w="the right to a fair trial", pos="(n)", vi="quyền được xét xử công bằng",
            col=["guarantee the right to a fair trial"],
            ex="Everyone, whatever their crime, has **the right to a fair trial**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="first-time offenders • convicted • go unpunished • crime prevention",
       qs=["In some countries, ______ are given a warning instead of being sent to prison.",
           "She was ______ of fraud after a two-month trial.",
           "When minor crimes ______, people stop reporting them.",
           "Better street lighting is a simple form of ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⚖️ CHỦ ĐỀ CRIME & LAW: 6 CỤM TỪ BAND 7 THAY CHO “BAD PEOPLE”

Crime là chủ đề quen thuộc của Writing Task 2: nên phạt nặng hay giáo dục, làm sao giảm tội phạm, có nên lắp camera… Đây là 6 cụm giúp bài viết chính xác hơn:

Xét xử & trừng phạt:
• be convicted of … – bị kết án vì tội …
• a first-time offender – người phạm tội lần đầu
• go unpunished – không bị trừng phạt

Phòng chống & công bằng:
• crime prevention – phòng chống tội phạm
• a visible police presence – sự hiện diện rõ ràng của cảnh sát
• the right to a fair trial – quyền được xét xử công bằng

⚠️ Lỗi hay gặp: “He was convicted for stealing.” → chuẩn hơn là “convicted OF theft / stealing”.

💡 Đừng gọi người phạm tội là “bad people” trong Writing. Dùng: offenders, criminals, those who break the law.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. first-time offenders
2. convicted
3. go unpunished
4. crime prevention""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 17/03 – Lỗi sai hay gặp: từ vựng Xã hội & Pháp luật ----------------
post("2027-03-17", "loi-tu-vung-xa-hoi-phap-luat", "mistake", "lemon",
 "4 lỗi dùng từ chủ đề Xã hội & Pháp luật mà band 6.5 vẫn mắc",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="🧩",
       title="policy hay politics?\nLỗi dùng từ **Xã hội**\nband 6.5 vẫn mắc",
       sub="4 lỗi tinh tế khi viết về chính phủ, xã hội và pháp luật – sửa xong là thấy khác ngay.",
       tags=["Writing Task 2", "Government & law"]),
  dict(type="compare", heading="Từ gần nghĩa & **mạo từ**",
       rows=[
        dict(label="① policy (chính sách) ≠ politics (chính trị)",
             bad="The government should introduce a new politics to reduce youth crime.",
             good="The government should introduce a new **policy** to reduce youth crime.",
             note="politics: hoạt động chính trị (không đếm được); policy: chính sách cụ thể (đếm được)."),
        dict(label="② Society / public opinion nói chung → không “the”",
             bad="The society should do more to protect children online.",
             good="**Society** should do more to protect children online.",
             note="Chỉ dùng “the society” khi có phần bổ nghĩa: the society we live in."),
       ]),
  dict(type="compare", heading="Động từ pháp luật + **giới từ**",
       rows=[
        dict(label="③ sentence sb to + mức án",
             bad="He was punished three years in prison for fraud.",
             good="He was **sentenced to** three years in prison for fraud.",
             note="punish sb for + hành vi; sentence sb to + mức án."),
        dict(label="④ accuse sb of / charge sb with",
             bad="She was accused for stealing money from her employer.",
             good="She was **accused of** stealing money from her employer.",
             note="accuse sb OF + V-ing / tội; charge sb WITH + tội."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Viết đúng ngay lần đầu",
       cols=["Từ", "Cách dùng"],
       rows=[["policy", "đếm được: a new policy on …"],
             ["politics", "không đếm được: be interested in politics"],
             ["society / public opinion", "nói chung → không mạo từ"],
             ["sentence sb to", "+ mức án: five years in prison"],
             ["accuse sb of / charge sb with", "+ tội / V-ing"]]),
 ],
 caption="""🧩 POLICY HAY POLITICS? 4 LỖI DÙNG TỪ BAND 6.5 VẪN MẮC

Ở band 6.5, bài viết đã khá trôi chảy – nhưng vài lỗi dùng từ nhỏ lặp đi lặp lại có thể giữ bạn mãi ở mức đó. Chủ đề Government, Society, Crime là nơi những lỗi này xuất hiện nhiều nhất.

4 lỗi cần sửa:
① “a new politics” ❌ → a new policy (chính sách)
② “The society should…” ❌ → Society should… (nói chung, không mạo từ)
③ “He was punished three years in prison” ❌ → He was sentenced to three years in prison
④ “accused for stealing” ❌ → accused of stealing

⚠️ Tương tự “society”: public opinion, education, technology… khi nói chung chung đều không dùng “the”.

💡 Mẹo: với động từ pháp luật, học luôn cả giới từ đi kèm: convict sb OF, charge sb WITH, sentence sb TO, accuse sb OF.

👉 Lưu bài lại và tự soát 2 bài Task 2 gần nhất của bạn nhé!""",
 comment="""💡 Thử sức nhanh: câu nào ĐÚNG?
a) Politics is a topic many teenagers avoid.
b) The public opinion has changed a lot.
c) He was charged of robbery.
→ Chỉ câu a đúng. Sửa: b) Public opinion has changed a lot. c) He was charged WITH robbery.""",
 tags="#LoiSaiIELTS #IELTSWriting"),

# ---------------- T5 18/03 – Cụm từ: đi xem triển lãm, ca nhạc ----------------
post("2027-03-18", "cum-tu-di-xem-trien-lam-ca-nhac", "phrase", "grape",
 "6 cụm từ tự nhiên khi kể về đi xem triển lãm, ca nhạc, kịch",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🎭",
       title="Kể về đi xem\n**triển lãm, ca nhạc**\nthật tự nhiên",
       sub="6 cụm từ dễ dùng khi nói về nghệ thuật, sự kiện – hợp Speaking Part 1 và 2.",
       tags=["Speaking Part 1 & 2", "Arts & culture"]),
  dict(type="vocab", heading="Khi bạn **thích**", items=[
       dict(w="be into sth", pos="(phrase)", vi="mê, rất thích cái gì",
            col=["be really into street art"],
            ex="I'm really **into** photography at the moment."),
       dict(w="steal the show", pos="(idiom)", vi="nổi bật nhất, “chiếm spotlight” cả buổi diễn",
            col=["completely steal the show"],
            ex="The youngest dancer completely **stole the show**."),
       dict(w="be blown away (by sth)", pos="(phrase)", vi="bị choáng ngợp, cực kỳ ấn tượng",
            col=["be blown away by the performance"],
            ex="I **was blown away by** the dancers' energy."),
  ]),
  dict(type="vocab", heading="Khi **không hợp gu** hoặc lên kế hoạch", items=[
       dict(w="not my thing", pos="(phrase)", vi="không phải gu của tôi",
            col=["Opera's not really my thing."],
            ex="Classical music is **not really my thing**, but I enjoyed the show."),
       dict(w="sell out", pos="(phr v)", vi="bán hết vé",
            col=["The tickets sold out in minutes."],
            ex="The concert **sold out** within an hour."),
       dict(w="be worth seeing", pos="(phrase)", vi="đáng xem",
            col=["be well worth seeing"],
            ex="The old film studio is **well worth seeing** if you visit Da Lat."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="stole the show • sold out • not really my thing • blown away",
       qs=["We wanted to go, but the tickets had already ______.",
           "Horror films are ______ – I prefer comedies.",
           "I was ______ by how talented the young singers were.",
           "The comedian only appeared for five minutes, but he ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎭 KỂ VỀ ĐI XEM TRIỂN LÃM, CA NHẠC THẬT TỰ NHIÊN

“Do you like art?”, “Describe a performance you watched” – đề Speaking về nghệ thuật, sự kiện không hề hiếm. Thay vì “It was very good”, thử 6 cụm tự nhiên này:

Khi bạn thích:
• be into sth – mê, rất thích
• steal the show – nổi bật nhất buổi diễn
• be blown away by sth – cực kỳ ấn tượng

Khi không hợp gu hoặc lên kế hoạch:
• not my thing – không phải gu của tôi
• sell out – bán hết vé
• be worth seeing – đáng xem

⚠️ Lỗi hay gặp: “It is worth to see.” ❌ → sau worth dùng V-ing: “It is worth seeing.” / “It's well worth a visit.”

💡 “Not my thing” giúp bạn nói “không thích” một cách nhẹ nhàng, lịch sự – rất tự nhiên trong Part 1.

👉 Buổi biểu diễn / triển lãm gần nhất bạn đi xem là gì? Kể 1–2 câu có dùng một cụm trong bài nhé!""",
 comment="""✅ ĐÁP ÁN
1. sold out
2. not really my thing
3. blown away
4. stole the show""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 19/03 – Bài mẫu Writing Task 2: phạt người chưa thành niên ----------------
post("2027-03-19", "bai-mau-task2-toi-pham-vi-thanh-nien", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree/Disagree: có nên phạt thiếu niên phạm tội như người lớn?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="⚖️",
       title="Thiếu niên phạm tội\nnên bị phạt\n**như người lớn?**",
       sub="Dạng To what extent do you agree? – đề tự soạn, dàn ý và thân bài mẫu.",
       tags=["Writing Task 2", "Crime & law"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people believe that teenagers who commit serious crimes should be punished in the same way as adults. To what extent do you agree or disagree?__",
              "**Quan điểm:** không đồng ý phần lớn.",
              "**Body 1 – Nhượng bộ:** tội nghiêm trọng cần bị xử lý; nạn nhân cần công lý.",
              "**Body 2 – Lý do chính:** người trẻ chưa trưởng thành, dễ bị ảnh hưởng; nhà tù người lớn khiến các em dễ tái phạm."]),
  dict(type="text", heading="Thân bài 2 – **lý do chính**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**However**, treating teenagers exactly like adults **ignores the fact that** they are still developing. Young people are **easily influenced by their peers** and less able to **foresee the consequences of** their actions.",
              "Placing them in adult prisons may also **expose them to hardened criminals**, making it far more likely that they will return to crime after release."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Crime & Punishment",
       items=[
        dict(t="ignore the fact that …", d="bỏ qua thực tế rằng …"),
        dict(t="be easily influenced by one's peers", d="dễ bị bạn bè đồng trang lứa ảnh hưởng"),
        dict(t="foresee the consequences of …", d="lường trước hậu quả của …"),
        dict(t="expose sb to …", d="khiến ai tiếp xúc với (điều xấu)"),
        dict(t="hardened criminals", d="tội phạm “chai lì”, nhiều kinh nghiệm"),
       ]),
 ],
 caption="""⚖️ BÀI MẪU WRITING TASK 2: THIẾU NIÊN PHẠM TỘI CÓ NÊN BỊ PHẠT NHƯ NGƯỜI LỚN?

Đề (tự soạn): Some people believe that teenagers who commit serious crimes should be punished in the same way as adults. To what extent do you agree or disagree?

Dàn ý gọn (không đồng ý phần lớn):
• Body 1 – Nhượng bộ: tội nghiêm trọng vẫn cần xử lý, nạn nhân cần công lý
• Body 2 – Lý do chính: người trẻ chưa trưởng thành + nhà tù người lớn khiến các em dễ quay lại con đường phạm tội
• Kết bài: nên có hình phạt riêng, kết hợp giáo dục

Điểm hay của đoạn mẫu:
• Câu chủ đề phản bác rõ: treating teenagers exactly like adults ignores the fact that…
• Hai lý do nối mạch: chưa trưởng thành → môi trường nhà tù
• Cụm từ đắt: foresee the consequences of, expose them to hardened criminals

⚠️ Lỗi hay gặp với dạng To what extent: viết “I partly agree” nhưng hai thân bài lại nghiêng hẳn về một phía. Quan điểm ở mở bài, thân bài và kết bài phải thống nhất.

👉 Thử viết câu chủ đề cho Body 1 (nhượng bộ) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“Admittedly, some crimes committed by teenagers are so serious that a lenient punishment would be unfair to the victims and their families.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 20/03 – Bài mẫu Writing Task 2: đánh thuế người giàu ----------------
post("2027-03-20", "bai-mau-task2-danh-thue-nguoi-giau", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree/Disagree: có nên đánh thuế người giàu cao hơn để hỗ trợ người nghèo?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🏛️",
       title="Đánh thuế cao\n**người giàu**\nđể giúp người nghèo?",
       sub="Dạng Agree / Disagree chủ đề Government & Society – mở bài và thân bài mẫu.",
       tags=["Writing Task 2", "Government"]),
  dict(type="text", heading="Đề bài & mở bài", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people think that the government should make wealthy people pay much higher taxes in order to support the poor. To what extent do you agree or disagree?__",
              "**Mở bài mẫu:** As the gap between rich and poor continues to grow, some argue that the wealthy should **bear a heavier tax burden**. I **largely agree with this view**, although such a system must be designed carefully."]),
  dict(type="text", heading="Thân bài 1 – **lý do đồng ý**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**The strongest argument in favour of** higher taxes on the rich is that **those with the greatest means** can contribute the most **without suffering real hardship**.",
              "A small increase in the tax paid by high earners could fund free school meals or medical care for thousands of families on low incomes. **In this way**, children from poor backgrounds would have **a better start in life**."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Government & Society",
       items=[
        dict(t="bear a heavier tax burden", d="chịu gánh nặng thuế lớn hơn"),
        dict(t="I largely agree with this view, although …", d="nêu quan điểm rõ nhưng có giới hạn"),
        dict(t="The strongest argument in favour of … is that …", d="mở đoạn lập luận ủng hộ"),
        dict(t="those with the greatest means", d="những người có điều kiện nhất"),
        dict(t="without suffering real hardship / a better start in life", d="không thực sự bị khó khăn / khởi đầu tốt hơn trong đời"),
       ]),
 ],
 caption="""🏛️ BÀI MẪU WRITING TASK 2: CÓ NÊN ĐÁNH THUẾ NGƯỜI GIÀU CAO HƠN?

Đề (tự soạn): Some people think that the government should make wealthy people pay much higher taxes in order to support the poor. To what extent do you agree or disagree?

Dàn ý gọn (đồng ý phần lớn):
• Mở bài: paraphrase + quan điểm có giới hạn (largely agree, although…)
• Body 1: người có điều kiện đóng góp nhiều mà không thực sự khó khăn → tiền hỗ trợ bữa ăn, y tế
• Body 2: giới hạn – thuế quá cao có thể khiến doanh nghiệp, nhân tài rời đi → cần mức hợp lý
• Kết bài: đồng ý, với điều kiện thiết kế hợp lý

Điểm hay của đoạn mẫu:
• Câu chủ đề mạnh: The strongest argument in favour of … is that …
• Ví dụ cụ thể cho “support the poor”: free school meals, medical care
• Kết đoạn bằng hệ quả: In this way, children … would have a better start in life.

⚠️ Lỗi hay gặp: “the poors” ❌ → “the poor” (the + tính từ = nhóm người, động từ số nhiều).

👉 Thử viết câu chủ đề cho Body 2 (giới hạn) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 2:
“That said, if taxes become excessively high, successful entrepreneurs may move their businesses abroad, which could ultimately reduce the money available for public services.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 21/03 – Thử thách: collocation Arts & Government ----------------
post("2027-03-21", "thu-thach-collocation-arts-government", "quiz", "ink",
 "Thử thách 8 câu: chọn động từ đúng collocation chủ đề Arts & Government",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu collocation\n**Arts & Government**\nchọn đúng mấy câu?",
       sub="Động từ nào đi với exhibition, a play, a law, priority? Chọn từ tự nhiên nhất!",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn động từ **tự nhiên nhất**",
       qs=[dict(q="The museum is ______ an exhibition of Vietnamese silk painting.", opts=["holding", "doing", "making"]),
           dict(q="The school ______ a play every year to raise money for charity.", opts=["acts", "stages", "plays"]),
           dict(q="The council plans to ______ funding for local libraries.", opts=["shorten", "lower down", "cut"]),
           dict(q="The new law will ______ effect next month.", opts=["take", "make", "come"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="Street art can ______ new life into old neighbourhoods.", opts=["give", "breathe", "blow"]),
           dict(q="Governments should ______ priority to public health.", opts=["give", "make", "put"]),
           dict(q="The film ______ a lot of criticism for its violent scenes.", opts=["pulled", "took", "attracted"]),
           dict(q="Citizens have the right to ______ their opinions freely.", opts=["speak", "express", "tell"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 collocation đáng lưu",
       cols=["Động từ", "Đi với"],
       rows=[["hold", "an exhibition / an election / a meeting"],
             ["stage", "a play / a concert / a protest"],
             ["take effect", "(luật, quy định) có hiệu lực"],
             ["breathe new life into", "thổi luồng sinh khí mới vào …"],
             ["attract", "criticism / attention / visitors"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU COLLOCATION ARTS & GOVERNMENT

“Make an exhibition”, “make effect”, “speak opinions” – nghe thì hiểu, nhưng người bản xứ không nói vậy. Collocation (từ đi với từ) là thứ giúp câu của bạn “nghe” tự nhiên ngay lập tức.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 collocation đáng lưu:
• hold an exhibition / an election – tổ chức triển lãm / bầu cử
• stage a play – dàn dựng một vở kịch
• take effect – (luật) có hiệu lực
• breathe new life into … – thổi sinh khí mới vào …
• attract criticism / attention – vấp phải chỉ trích / thu hút sự chú ý

💡 Mẹo: khi gặp một danh từ quan trọng (exhibition, law, priority…), hãy ghi luôn 1–2 động từ hay đi với nó.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. A – holding (hold an exhibition)
2. B – stages (stage a play)
3. C – cut (cut funding)
4. A – take (take effect)
5. B – breathe (breathe new life into)
6. A – give (give priority to)
7. C – attracted (attract criticism)
8. B – express (express one's opinions)""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 22/03 – Ngữ pháp: mệnh đề danh từ ----------------
post("2027-03-22", "menh-de-danh-tu-what-whether", "grammar", "navy",
 "Mệnh đề danh từ What… / Whether… / The fact that…: dùng cả câu làm chủ ngữ",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🧠",
       title="What…, Whether…\nThe fact that…\n**Chủ ngữ là cả câu**",
       sub="Mệnh đề danh từ: 4 quy tắc giúp câu Writing đa dạng hơn – và 2 lỗi band 6.5 vẫn mắc.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="compare", pill="① WHAT…  •  ② WHETHER…",
       heading="Mệnh đề làm **chủ ngữ**",
       rows=[
        dict(label="① What + mệnh đề = “điều mà…”",
             bad="The thing what concerns me most is the spread of fake news.",
             good="**What concerns me most is** the spread of fake news.",
             note="What đã mang nghĩa “the thing that” → không thêm “the thing”. Động từ chính số ít: is."),
        dict(label="② Đầu câu dùng Whether, không dùng If",
             bad="If the new law will reduce crime remains to be seen.",
             good="**Whether the new law will reduce crime** remains to be seen.",
             note="If không đứng đầu câu làm chủ ngữ; sau động từ thì được: I wonder if …"),
       ]),
  dict(type="compare", pill="③ THE FACT THAT  •  ④ TRẬT TỰ TỪ",
       heading="Hai lỗi **band 6.5** vẫn mắc",
       rows=[
        dict(label="③ Mệnh đề làm chủ ngữ → The fact that …",
             bad="Young people rarely vote is worrying.",
             good="**The fact that young people rarely vote** is worrying.",
             note="Không thể dùng nguyên một mệnh đề trần làm chủ ngữ."),
        dict(label="④ Trong mệnh đề danh từ: trật tự câu KỂ",
             bad="It is debatable how effective are harsher punishments.",
             good="It is debatable **how effective harsher punishments are**.",
             note="Không đảo trợ động từ: what causes…, how much it costs, why it matters."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Viết lại, bắt đầu bằng **từ gợi ý**",
       instr="Giữ nguyên nghĩa, dùng mệnh đề danh từ.",
       qs=["Something surprised the researchers: crime fell in winter. → What …",
           "Will the policy work? Nobody knows yet. → Whether …",
           "Many crimes go unreported. This makes the statistics unreliable. → The fact that …",
           "How much does the new prison cost? The public has a right to know. → The public has a right to know …"],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧠 WHAT…, WHETHER…, THE FACT THAT…: KHI CHỦ NGỮ LÀ CẢ MỘT CÂU

Mệnh đề danh từ giúp bạn nhấn mạnh ý chính và đa dạng cấu trúc – rất hợp để mở đầu câu trong Task 2 và Speaking Part 3.

4 quy tắc:
① What + mệnh đề = “điều mà…”: What concerns me most is the spread of fake news.
② Đầu câu dùng Whether, không dùng If: Whether the new law will reduce crime remains to be seen.
③ Mệnh đề làm chủ ngữ → The fact that…: The fact that young people rarely vote is worrying.
④ Trật tự câu kể: It is debatable how effective harsher punishments are.

⚠️ Lỗi band 6.5 hay gặp: đảo trợ động từ như câu hỏi – “Nobody knows how much does it cost.” → “Nobody knows how much it costs.”

💡 Speaking Part 3: “What worries me is…”, “Whether it works or not depends on…” là cách mở đầu rất tự nhiên.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN (gợi ý)
1. What surprised the researchers was that crime fell in winter.
2. Whether the policy will work is not yet known. (hoặc: … remains to be seen.)
3. The fact that many crimes go unreported makes the statistics unreliable.
4. The public has a right to know how much the new prison costs.""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 23/03 – Từ vựng: Government & society ----------------
post("2027-03-23", "tu-vung-government-society-co-ban", "vocab", "mint",
 "6 cụm từ cơ bản chủ đề Government & Society dùng chính xác",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🏛️",
       title="Chủ đề **Government**\n& Society: 6 cụm\ndùng cho chuẩn",
       sub="Từ vựng quen mặt nhưng hay dùng sai – có nghĩa, collocation và câu ví dụ dễ nhớ.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Chính phủ & **dịch vụ công**", items=[
       dict(w="public services", pos="(n)", vi="dịch vụ công (bệnh viện, trường học, xe buýt…)",
            col=["improve public services"],
            ex="Taxes pay for **public services** such as hospitals and schools."),
       dict(w="local authorities", pos="(n)", vi="chính quyền địa phương",
            col=["the local authorities in my city"],
            ex="**Local authorities** should build more parks for children."),
       dict(w="government-funded", pos="(adj)", vi="do nhà nước chi tiền",
            col=["a government-funded programme"],
            ex="Many students study at **government-funded** universities."),
  ]),
  dict(type="vocab", heading="Một xã hội **công bằng**", items=[
       dict(w="low-income", pos="(adj)", vi="có thu nhập thấp",
            col=["low-income families / households"],
            ex="The city offers free bus passes to **low-income** families."),
       dict(w="equal opportunities", pos="(n)", vi="cơ hội bình đẳng",
            col=["equal opportunities for men and women"],
            ex="Every child deserves **equal opportunities** in education."),
       dict(w="vote in an election", pos="(v)", vi="đi bầu cử",
            col=["vote in the next election"],
            ex="Young people should **vote in elections** to make their voices heard."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="public services • local authorities • low-income • equal opportunities",
       qs=["Hospitals, schools and buses are all examples of ______.",
           "The ______ in our city have built three new parks this year.",
           "Free school meals help children from ______ families.",
           "Women and men should have ______ at work."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏛️ CHỦ ĐỀ GOVERNMENT & SOCIETY: 6 CỤM TỪ DÙNG CHO CHUẨN

Rất nhiều đề Writing Task 2 có cụm “The government should…”. Nhưng chỉ với “the government” và “people” thì bài viết sẽ lặp từ và thiếu chính xác.

Chính phủ & dịch vụ công:
• public services – dịch vụ công (bệnh viện, trường học, giao thông công cộng)
• local authorities – chính quyền địa phương
• government-funded – do nhà nước chi tiền

Một xã hội công bằng:
• low-income families – gia đình thu nhập thấp
• equal opportunities – cơ hội bình đẳng
• vote in an election – đi bầu cử

⚠️ Lỗi hay gặp: “poor-income families” ❌ → “low-income families”. Income đi với low / high, không đi với poor / rich.

💡 Đổi chủ ngữ cho đỡ lặp: the government → the authorities / the state / local authorities (khi nói việc của địa phương).

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. public services
2. local authorities
3. low-income
4. equal opportunities""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 24/03 – Cách làm dạng bài: Speaking Part 3 “Should the government…?” ----------------
post("2027-03-24", "speaking-part3-should-the-government", "skill", "sky",
 "Speaking Part 3: khung 4 bước trả lời câu hỏi “Should the government…?”",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🗣️",
       title="Part 3: câu hỏi\n**“Should the**\n**government…?”**",
       sub="Khung 4 bước trả lời cân bằng, có chính kiến – ví dụ chủ đề TV & Media.",
       tags=["Speaking Part 3", "Government"]),
  dict(type="list", pill="🧭 KHUNG 4 BƯỚC", heading="Có chính kiến mà vẫn cân bằng",
       items=[
        dict(t="Trả lời thẳng quan điểm", d="To some extent, yes. / Not really. / It depends on …"),
        dict(t="Lý do chính + giải thích", d="The main reason is that … / This is because …"),
        dict(t="Nhượng bộ: mặt còn lại", d="That said, … / Having said that, …"),
        dict(t="Chốt lại: ai nên làm gì", d="So on balance, I think the government should …"),
       ]),
  dict(type="text", heading="Ví dụ trả lời", fs=26, label="🎙️ Should the government control what is shown on TV?",
       paras=["**To some extent, yes.** **The main reason is** to protect children from violent content, which they might copy without understanding the consequences.",
              "**That said**, too much control could limit freedom of expression and turn TV into a tool for propaganda.",
              "**So on balance**, I think the government should set basic rules, such as age ratings, but leave the rest to viewers and parents."]),
  dict(type="list", pill="⚠️ BẪY CẦN TRÁNH", heading="3 lỗi hay gặp + thử thách",
       items=[
        dict(t="Chỉ nói “Yes, I agree” rồi dừng", d="Part 3 cần lý do và giải thích, không chỉ quan điểm"),
        dict(t="Nói một chiều tuyệt đối", d="thêm 1 câu nhượng bộ → câu trả lời chín chắn hơn"),
        dict(t="Kể chuyện cá nhân quá dài", d="Part 3 cần ý khái quát; ví dụ cá nhân chỉ 1–2 câu"),
        dict(t="Thử: “Should the government pay for public libraries?”", d="Comment câu trả lời theo khung 4 bước!"),
       ]),
 ],
 caption="""🗣️ SPEAKING PART 3: TRẢ LỜI “SHOULD THE GOVERNMENT…?” SAO CHO SÂU?

“Should the government…?” là dạng câu hỏi rất hay gặp trong Part 3: kiểm soát TV, chi tiền cho nghệ thuật, cấm quảng cáo… Nhiều bạn trả lời “Yes, I agree” rồi bí, hoặc nói một chiều tuyệt đối.

Khung 4 bước:
1️⃣ Trả lời thẳng: To some extent, yes. / Not really. / It depends on…
2️⃣ Lý do chính + giải thích: The main reason is that…
3️⃣ Nhượng bộ: That said, … / Having said that, …
4️⃣ Chốt lại: So on balance, I think the government should…

Mỗi bước 1–2 câu → khoảng 30–45 giây, có chính kiến mà vẫn cân bằng.

⚠️ Lỗi hay gặp: dùng “Government should…” thiếu mạo từ. Nói về chính phủ một nước → “the government”.

👉 Thử trả lời câu “Should the government pay for public libraries?” theo khung 4 bước và comment bên dưới nhé!""",
 comment="""💡 Gợi ý trả lời: “Yes, I think so. The main reason is that libraries give everyone free access to books and the internet, which matters most for students from poorer families. That said, the money has to be spent wisely – some libraries are almost empty. So on balance, the government should fund them, but also modernise them so that more young people actually use them.”""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T5 25/03 – Bài mẫu Speaking Part 1: Art ----------------
post("2027-03-25", "speaking-part1-art", "speaking", "grape",
 "Bài mẫu Speaking Part 1: Art & Museums",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🎨",
       title="Part 1:\n**Art & Museums**\ntrả lời tự nhiên",
       sub="4 câu hỏi Part 1 về nghệ thuật + câu trả lời mẫu Band 7, tô sẵn cụm từ đáng học.",
       tags=["Speaking Part 1", "Arts & culture"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Do you like art?__",
              "Yes, although I'm **no expert**. I **have a soft spot for** street art – there's a wall near my school covered in colourful murals, and I often **stop to take a look**.",
              "__Q: Did you learn to draw at school?__",
              "We had art lessons once a week in primary school, but I **wasn't much good at it**, to be honest. My drawings never looked like what I had in mind!"]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Have you visited a museum or gallery recently?__",
              "Actually, yes. Last month I went to the Vietnam Fine Arts Museum in Hanoi. I didn't expect to enjoy it that much, but some of the paintings were **absolutely stunning**.",
              "__Q: Would you like to have a painting at home?__",
              "I'd love to, but original paintings are **way out of my price range**. For now, I'll **make do with** a nice print of a landscape above my desk."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho chủ đề Art & Hobbies",
       items=[
        dict(t="I'm no expert, but …", d="tôi không rành lắm, nhưng … (mở đầu khiêm tốn)"),
        dict(t="have a soft spot for sth", d="có cảm tình đặc biệt với"),
        dict(t="not be much good at sth", d="không giỏi lắm việc gì"),
        dict(t="absolutely stunning", d="đẹp tuyệt vời (stunning không đi với “very”)"),
        dict(t="out of my price range / make do with sth", d="vượt quá túi tiền / tạm dùng (cái có sẵn)"),
       ]),
 ],
 caption="""🎨 BÀI MẪU SPEAKING PART 1: ART & MUSEUMS

Art là chủ đề Part 1 nhiều bạn “sợ” vì nghĩ phải hiểu biết về hội hoạ. Thật ra giám khảo chỉ cần bạn trả lời tự nhiên và thành thật – kể cả khi bạn không giỏi vẽ!

4 câu hỏi mẫu:
• Do you like art?
• Did you learn to draw at school?
• Have you visited a museum or gallery recently?
• Would you like to have a painting at home?

Công thức trả lời Part 1: trả lời thẳng → 1 chi tiết cụ thể → 1 lý do hoặc cảm xúc. 2–3 câu là đủ.

Cụm từ đáng “mượn”: I'm no expert • have a soft spot for • not be much good at • absolutely stunning • out of my price range • make do with

⚠️ Lỗi hay gặp: “very stunning”, “very amazing” ❌. Tính từ mạnh (stunning, amazing, fascinating) đi với absolutely / really, không đi với very.

👉 Bạn có thích nghệ thuật không? Trả lời câu 1 bằng 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Gợi ý luyện tập: trả lời câu “Do you think children should learn art at school?” và dùng ít nhất 2 cụm trong bài (ví dụ: I'm no expert, but…; not be much good at).""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T6 26/03 – Cách làm dạng bài: viết ví dụ trong Task 2 ----------------
post("2027-03-26", "writing-task2-cach-viet-vi-du", "skill", "sky",
 "Writing Task 2: 4 nguyên tắc viết ví dụ thuyết phục (chủ đề Crime)",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🧩",
       title="Task 2: ví dụ\n**thuyết phục**\nviết thế nào?",
       sub="4 nguyên tắc biến “For example, many people…” thành ví dụ khiến giám khảo gật gù.",
       tags=["Writing Task 2", "Crime & law"]),
  dict(type="list", pill="🧭 4 NGUYÊN TẮC", heading="Ví dụ tốt cần có gì?",
       items=[
        dict(t="Chứng minh ĐÚNG ý vừa nêu", d="ý về nhà tù → ví dụ về nhà tù, đừng lạc sang cảnh sát"),
        dict(t="Cụ thể: ai, ở đâu, chuyện gì", d="a teenager jailed for shoplifting / in many large cities…"),
        dict(t="Không bịa số liệu, nghiên cứu", d="“A study shows 97%…” nghe thiếu tin cậy – tình huống hợp lý là đủ"),
        dict(t="Câu cuối nối về luận điểm", d="This shows that … / In such cases, …"),
       ]),
  dict(type="compare", heading="Ví dụ **mờ nhạt** vs **thuyết phục**",
       rows=[
        dict(label="Ý: nhà tù khó giúp người trẻ thay đổi",
             bad="For example, many young people in prison are not good.",
             good="For instance, a teenager **jailed for shoplifting** may **pick up criminal habits** from older inmates.",
             note="Cụ thể: ai (a teenager), tội gì (shoplifting), hậu quả (pick up criminal habits)."),
        dict(label="Đừng bịa nghiên cứu",
             bad="A study in 2023 showed that 97% of young prisoners became worse.",
             good="**It is not uncommon for** young offenders to return to crime **soon after release**.",
             note="Khẳng định có chừng mực thay cho con số tự nghĩ ra."),
       ]),
  dict(type="list", pill="⚠️ BẪY CẦN TRÁNH", heading="3 lỗi hay gặp + thử thách",
       items=[
        dict(t="Ví dụ quá chung: “many people”, “some things”", d="→ thay bằng nhóm người, tình huống cụ thể"),
        dict(t="Kể chuyện cá nhân quá dài", d="Task 2 cần ví dụ khái quát; 1–2 câu là đủ"),
        dict(t="Ví dụ không khớp luận điểm", d="đọc lại câu chủ đề trước khi viết ví dụ"),
        dict(t="Thử: viết ví dụ cho ý “Online scams often target older people.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🧩 WRITING TASK 2: VIẾT VÍ DỤ THUYẾT PHỤC THẾ NÀO?

“For example, many people…” là kiểu ví dụ xuất hiện trong rất nhiều bài band 5.5–6. Ví dụ chung chung không chứng minh được gì, nên ý của bạn vẫn “lơ lửng”.

4 nguyên tắc:
1️⃣ Chứng minh ĐÚNG ý vừa nêu
2️⃣ Cụ thể: ai, ở đâu, chuyện gì
3️⃣ Không bịa số liệu, nghiên cứu – tình huống hợp lý là đủ
4️⃣ Câu cuối nối về luận điểm: This shows that…

So sánh:
❌ For example, many young people in prison are not good.
✅ For instance, a teenager jailed for shoplifting may pick up criminal habits from older inmates.

⚠️ Lỗi hay gặp: “According to a study, 97% of…” với số liệu tự nghĩ ra. Câu kiểu này dễ nghe thiếu tin cậy; một tình huống cụ thể, hợp lý thuyết phục hơn nhiều.

👉 Thử viết ví dụ cho ý “Online scams often target older people.” và comment bên dưới nhé!""",
 comment="""💡 Gợi ý ví dụ:
“For instance, an elderly person who is not familiar with banking apps may receive a call from someone pretending to be a bank employee and be persuaded to share their password. This shows how a lack of digital skills can make older people easy targets.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 27/03 – Bài mẫu Task 1 Line graph: lượt khách nơi văn hoá ----------------
post("2027-03-27", "task1-line-luot-khach-van-hoa", "task1", "sky",
 "Bài mẫu Writing Task 1 Line graph: lượt khách đến rạp chiếu phim, bảo tàng và nhà hát",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="📈",
       title="Line graph:\n**Rạp phim, bảo tàng**\nvà nhà hát",
       sub="Biểu đồ minh hoạ có “cú sập” năm 2020 – overview Band 8 và cụm từ mô tả phục hồi.",
       tags=["Writing Task 1", "Line graph"]),
  dict(type="chart", heading="Đề bài", kind="line",
       title="Annual visits to three types of cultural venue, 2000–2025 (millions)",
       labels=["2000", "2005", "2010", "2015", "2020", "2025"],
       series=[dict(name="Cinemas", vals=[40, 52, 61, 68, 15, 55]),
               dict(name="Museums & galleries", vals=[22, 25, 30, 38, 9, 42]),
               dict(name="Theatres", vals=[12, 11, 10, 10, 2, 13])],
       unit="", max=80, source="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo"),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, cinemas were the most visited venue throughout, and all three **collapsed** in 2020. By 2025, museums had **surpassed** their previous peak, **whereas** cinemas had not.",
              "Cinema visits climbed from 40 million in 2000 to **a peak of** 68 million in 2015, before **plummeting to** 15 million in 2020. Although the figure **rebounded to** 55 million in 2025, it remained **around a fifth below** its peak."]),
  dict(type="list", pill="📌 CỤM TỪ BAND 8", heading="Mô tả đỉnh – sập – phục hồi",
       items=[
        dict(t="reach a peak of … / an all-time high", d="đạt đỉnh … / mức cao nhất từ trước đến nay"),
        dict(t="plummet to / collapse", d="lao dốc xuống / sụp mạnh"),
        dict(t="rebound to …", d="phục hồi lên mức …"),
        dict(t="around a fifth below its peak", d="thấp hơn đỉnh khoảng 1/5"),
        dict(t="surpass its previous peak", d="vượt đỉnh cũ"),
       ]),
 ],
 caption="""📈 BÀI MẪU WRITING TASK 1 – LINE GRAPH: RẠP PHIM, BẢO TÀNG VÀ NHÀ HÁT

Đề: Biểu đồ đường thể hiện số lượt khách mỗi năm đến rạp chiếu phim, bảo tàng & phòng tranh và nhà hát ở một quốc gia, 2000–2025 (đơn vị: triệu lượt). (Số liệu minh hoạ)

Overview Band 8 cần 2–3 đặc điểm lớn nhất, KHÔNG số liệu:
→ Rạp phim luôn đông nhất
→ Cả ba cùng “sập” năm 2020
→ Đến 2025, bảo tàng vượt đỉnh cũ, còn rạp phim thì chưa

Body 1: rạp phim – tăng đều, đạt đỉnh 2015, lao dốc 2020, phục hồi nhưng vẫn thấp hơn đỉnh.
Body 2: bảo tàng (phục hồi mạnh nhất) và nhà hát (thấp nhất, gần như đi ngang).

⚠️ Lỗi hay gặp: chỉ mô tả từng năm một (“In 2000… In 2005… In 2010…”). Hãy gom theo GIAI ĐOẠN: tăng → đỉnh → sập → phục hồi.

Cụm từ dùng lại được: reach a peak of • plummet to • rebound to • around a fifth below its peak • surpass its previous peak

👉 Thử viết Body 2 (Museums & galleries và Theatres) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“Museums and galleries followed a similar pattern up to 2020, rising steadily from 22 to 38 million before falling to just 9 million. However, their recovery was considerably stronger, with visits reaching an all-time high of 42 million in 2025. Theatres, by contrast, attracted by far the fewest visitors, with figures hovering between 10 and 12 million for most of the period, dropping to 2 million in 2020 and then recovering to 13 million.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 28/03 – Thử thách: sửa lỗi chủ đề Media ----------------
post("2027-03-28", "thu-thach-sua-loi-chu-de-media", "quiz", "ink",
 "Thử thách 8 câu: sửa lỗi cơ bản khi nói về TV, tin tức, quảng cáo",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu – 8 lỗi\nnói về **TV & tin tức**\nbạn sửa được mấy?",
       sub="Lỗi nhỏ nhưng rất hay gặp trong Speaking Part 1 và Writing band 5.",
       tags=["Speaking", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Mỗi câu có **1 lỗi**",
       qs=["I usually watch news on TV in the evening.",
           "My favourite programme is on at 8 p.m. every Sundays.",
           "I read an interesting article in the internet yesterday.",
           "This advertisement is so bored that I always skip it."]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["There are too much adverts on YouTube these days.",
           "My brother wants to become a journalist since he was ten.",
           "I don't believe everything what I read online.",
           "Newspapers is less popular than they used to be."],
       cta="Comment số câu bạn sửa đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="4 quy tắc gỡ phần lớn lỗi",
       cols=["Trường hợp", "Đúng"],
       rows=[["xem / nghe tin tức", "watch / listen to the news"],
             ["trên mạng", "on the internet / online"],
             ["every + danh từ", "số ít: every Sunday"],
             ["adverts (đếm được)", "too many / so many adverts"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU – 8 LỖI KHI NÓI VỀ TV & TIN TỨC

“Do you watch TV?”, “How do you usually get the news?” là câu hỏi Part 1 rất quen thuộc. Nhưng chính những câu quen thuộc lại dễ có lỗi nhỏ lặp đi lặp lại.

Luật chơi: mỗi câu có đúng 1 lỗi. Sửa xong rồi comment số câu bạn làm đúng nhé!

4 quy tắc gỡ phần lớn lỗi:
• Xem tin tức → watch the news (có “the”)
• Trên mạng → on the internet / online (không dùng “in”)
• every + danh từ SỐ ÍT: every Sunday, every day
• adverts đếm được → too many adverts (không dùng much)

⚠️ Lỗi tính từ -ed / -ing: “The advert is bored” ❌ → The advert is boring (nó gây chán); I am bored (tôi thấy chán).

👉 Lưu bài để ôn trước buổi luyện Speaking!""",
 comment="""✅ ĐÁP ÁN
1. …watch the news…
2. …every Sunday.
3. …on the internet…
4. …so boring…
5. …too many adverts…
6. My brother has wanted to become a journalist since he was ten.
7. …everything (that) I read online. (bỏ “what”)
8. Newspapers are less popular…""",
 tags="#LoiSaiIELTS #IELTSSpeaking"),
]

POSTS += [
# ---------------- T2 29/03 – Ngữ pháp: modal suy đoán quá khứ ----------------
post("2027-03-29", "modal-suy-doan-must-have", "grammar", "navy",
 "Modal suy đoán quá khứ: must have / can't have / might have / should have",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🕵️",
       title="must have, might have\nhay **can't have**?\nSuy đoán quá khứ",
       sub="Nói như một thám tử: 4 cấu trúc suy đoán về quá khứ cho Speaking Part 3 và Writing.",
       tags=["Speaking Part 3", "Ví dụ ❌ → ✅"]),
  dict(type="compare", pill="① MUST HAVE  •  ② CAN'T HAVE",
       heading="Chắc chắn **đã** – chắc chắn **không**",
       rows=[
        dict(label="① must have + V3: gần như chắc chắn đã xảy ra",
             bad="The window is broken. The thief must entered through it.",
             good="The window is broken. The thief **must have entered** through it.",
             note="Có bằng chứng (cửa sổ vỡ) → kết luận gần như chắc chắn."),
        dict(label="② can't / couldn't have + V3: chắc chắn KHÔNG",
             bad="He mustn't have stolen the bike – he was abroad that week.",
             good="He **can't have stolen** the bike – he was abroad that week.",
             note="Phủ định của “must have” khi suy đoán là can't have, KHÔNG phải mustn't have."),
       ]),
  dict(type="compare", pill="③ MAY / MIGHT HAVE  •  ④ SHOULD HAVE",
       heading="Có thể đã… và **đáng lẽ** đã…",
       rows=[
        dict(label="③ may / might / could have + V3: có thể đã",
             bad="The witness maybe forgot some details because it was dark.",
             good="The witness **might have forgotten** some details because it was dark.",
             note="Chưa chắc chắn → may / might / could have."),
        dict(label="④ should have + V3: đáng lẽ nên (nhưng đã không)",
             bad="You must have locked the door – now our bike is gone!",
             good="You **should have locked** the door – now our bike is gone!",
             note="must have = suy đoán; should have = tiếc nuối / trách móc."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia động từ trong ngoặc",
       instr="Dùng must have / can't have / might have / should have + V3.",
       qs=["The streets are wet. It ______ (rain) last night.",
           "She ______ (see) the accident – she was at home all evening.",
           "I'm not sure why he's late. He ______ (miss) the bus.",
           "We ______ (buy) tickets earlier – the show is sold out now."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🕵️ MUST HAVE, MIGHT HAVE HAY CAN'T HAVE? SUY ĐOÁN VỀ QUÁ KHỨ

Khi không chắc chắn điều gì đã xảy ra, người bản xứ không nói “Maybe he did…” mãi, mà dùng modal + have + V3. Đây là cấu trúc rất hợp cho Speaking Part 3 (Why do you think people in the past…?).

4 cấu trúc cần nhớ:
① must have + V3 – gần như chắc chắn đã: The thief must have entered through the window.
② can't / couldn't have + V3 – chắc chắn không: He can't have stolen the bike – he was abroad.
③ may / might / could have + V3 – có thể đã: The witness might have forgotten some details.
④ should have + V3 – đáng lẽ nên (nhưng đã không): You should have locked the door!

⚠️ Lỗi hay gặp: “He mustn't have done it.” ❌ Khi suy đoán, phủ định của must have là can't have / couldn't have.

💡 Part 3 ví dụ: “People in the past must have had far fewer ways to get the news.”

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. must have rained
2. can't have seen (hoặc couldn't have seen)
3. might have missed (may / could have missed cũng đúng)
4. should have bought""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 30/03 – Từ vựng: Arts & culture ----------------
post("2027-03-30", "tu-vung-arts-culture-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Arts & Culture cho Writing Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🎨",
       title="Chủ đề **Arts & Culture**\n6 cụm từ Band 7\nkhông chỉ “beautiful”",
       sub="Vì sao nghệ thuật quan trọng và vì sao nó cần được hỗ trợ – có collocation, ví dụ IELTS.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Vì sao nghệ thuật **quan trọng**", items=[
       dict(w="a means of self-expression", pos="(n)", vi="phương tiện để thể hiện bản thân",
            col=["an important means of self-expression"],
            ex="For many teenagers, drawing is **an important means of self-expression**."),
       dict(w="enrich people's lives", pos="(v)", vi="làm đời sống tinh thần phong phú hơn",
            col=["enrich our lives"],
            ex="Free outdoor concerts **enrich people's lives** at very little cost."),
       dict(w="appeal to a wide audience", pos="(v)", vi="thu hút nhiều đối tượng khán giả",
            col=["appeal to a wide / young audience"],
            ex="Musicals tend to **appeal to a wide audience**, from children to grandparents."),
  ]),
  dict(type="vocab", heading="Nghệ thuật cần **hỗ trợ**", items=[
       dict(w="the performing arts", pos="(n)", vi="nghệ thuật biểu diễn (kịch, múa, âm nhạc…)",
            col=["funding for the performing arts"],
            ex="**The performing arts**, such as theatre and dance, rely heavily on ticket sales."),
       dict(w="underfunded", pos="(adj)", vi="thiếu kinh phí",
            col=["chronically underfunded"],
            ex="Many local museums are **chronically underfunded** and rely on volunteers."),
       dict(w="public art", pos="(n)", vi="nghệ thuật công cộng (tượng, tranh tường…)",
            col=["invest in public art"],
            ex="**Public art**, such as murals and sculptures, can make a city feel more welcoming."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="means of self-expression • enrich • underfunded • appeal to a wide audience",
       qs=["For my shy brother, writing songs is a valuable ______.",
           "Books, films and music ______ our lives in countless ways.",
           "The small theatre had to close because it was badly ______.",
           "Family-friendly films usually ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎨 CHỦ ĐỀ ARTS & CULTURE: 6 CỤM TỪ BAND 7 THAY CHO “BEAUTIFUL”

“Should the government fund the arts?”, “Is art important for children?” – các đề này không khó về ý, nhưng rất dễ lặp “art is good”, “art is beautiful”.

Vì sao nghệ thuật quan trọng:
• a means of self-expression – phương tiện thể hiện bản thân
• enrich people's lives – làm đời sống tinh thần phong phú hơn
• appeal to a wide audience – thu hút nhiều đối tượng khán giả

Nghệ thuật cần hỗ trợ:
• the performing arts – nghệ thuật biểu diễn
• (chronically) underfunded – thiếu kinh phí (kéo dài)
• public art – nghệ thuật công cộng

⚠️ Lỗi hay gặp: “the arts” (số nhiều, có “the”) = các loại hình nghệ thuật nói chung (hội hoạ, âm nhạc, sân khấu…). Viết “fund the arts”, không viết “fund the art”.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. means of self-expression
2. enrich
3. underfunded
4. appeal to a wide audience""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 31/03 – Nâng band câu: Arts & museums ----------------
post("2027-03-31", "nang-band-cau-bao-tang", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề bảo tàng & nghệ thuật từ 5.5 lên 7",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🏛️",
       title="Cùng một ý\nBand 5.5 → **Band 7**\nkhác nhau ở đâu?",
       sub="Chủ đề Arts & Culture – Writing Task 2: miễn phí vé bảo tàng và người trẻ chán bảo tàng.",
       tags=["Writing Task 2", "Arts & culture"]),
  dict(type="ladder", heading="Ý 1: Bảo tàng nên **miễn phí vé**",
       steps=[
        dict(band="5.5", text="Museums should be free so more people can go there.", why="ý rõ nhưng đơn giản, “go there” chung chung"),
        dict(band="6.0", text="If museums were free, more people would be able to visit them.", why="câu điều kiện đúng, nhưng chưa nói ai được lợi"),
        dict(band="7.0", text="**Abolishing entrance fees** would make museums **accessible to everyone, regardless of income**, and **encourage repeat visits**.", why="danh từ hoá + regardless of + 2 lợi ích"),
       ]),
  dict(type="ladder", heading="Ý 2: Người trẻ thấy **bảo tàng nhàm chán**",
       steps=[
        dict(band="5.5", text="Young people don't like museums because they are boring.", why="“they” mơ hồ: người trẻ hay bảo tàng?"),
        dict(band="6.0", text="Many young people find museums boring because the exhibits are not interactive.", why="find + O + adj, lý do cụ thể hơn"),
        dict(band="7.0", text="Many young people **find traditional museums uninspiring**, **largely because** most exhibits can only be **viewed behind glass rather than explored hands-on**.", why="từ chính xác + hedging + đối lập rõ"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước tự nâng band một câu",
       items=[
        dict(t="Danh từ hoá hành động chính", d="make museums free → abolishing entrance fees"),
        dict(t="Nói rõ AI được lợi / VÌ SAO", d="accessible to everyone, regardless of income"),
        dict(t="Dùng đối lập để giải thích", d="viewed behind glass rather than explored hands-on"),
        dict(t="Thử: nâng câu “Art lessons are good for children.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🏛️ CÙNG MỘT Ý, VÌ SAO NGƯỜI NÀY 5.5, NGƯỜI KIA 7.0?

Chủ đề hôm nay: bảo tàng & nghệ thuật – rất hợp với đề “Should museums be free?” hay “Why do young people rarely visit museums?”.

3 điểm khác biệt:

1️⃣ Danh từ hoá hành động chính
“make museums free” → “abolishing entrance fees”

2️⃣ Nói rõ ai được lợi, vì sao
“more people can go there” → “accessible to everyone, regardless of income”

3️⃣ Dùng đối lập để giải thích
“not interactive” → “viewed behind glass rather than explored hands-on”

⚠️ Lỗi hay gặp: dùng “they” mà không rõ chỉ ai. “Young people don't like museums because they are boring” – they là người trẻ hay bảo tàng? Viết rõ danh từ khi có thể gây hiểu nhầm.

✍️ Thử thách: nâng câu “Art lessons are good for children.” lên Band 7 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 7:
“Regular art lessons give children a means of self-expression and help them develop patience and attention to detail, skills that are valuable in every subject.”
→ Cụ thể (patience, attention to detail) + mở rộng giá trị (valuable in every subject).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 01/04 – Cụm từ: Cá tháng Tư – bị lừa, quảng cáo đáng ngờ ----------------
post("2027-04-01", "cum-tu-ca-thang-tu-bi-lua", "phrase", "grape",
 "6 cụm từ Cá tháng Tư: nói về bị trêu, bị lừa và quảng cáo đáng ngờ",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🐟",
       title="Cá tháng Tư:\nnói về **bị lừa**\nnhư người bản xứ",
       sub="6 cụm từ về trò đùa, mắc lừa và quảng cáo “ngon quá hoá đáng ngờ”.",
       tags=["Speaking Part 1–3", "Advertising"]),
  dict(type="vocab", heading="Khi bị **trêu** hoặc **mắc lừa**", items=[
       dict(w="pull sb's leg", pos="(idiom)", vi="trêu ai, nói đùa cho ai tin",
            col=["You're pulling my leg!"],
            ex="Don't worry, I'm just **pulling your leg** – the test isn't tomorrow."),
       dict(w="fall for sth", pos="(phr v)", vi="mắc bẫy, tin vào (trò lừa)",
            col=["fall for a trick / a scam"],
            ex="I can't believe I **fell for** such an obvious April Fool's joke."),
       dict(w="be taken in (by sth)", pos="(phr v)", vi="bị lừa (vì tin là thật)",
            col=["be taken in by a fake website"],
            ex="Thousands of shoppers **were taken in by** the fake website."),
  ]),
  dict(type="vocab", heading="Khi quảng cáo **đáng ngờ**", items=[
       dict(w="too good to be true", pos="(idiom)", vi="tốt đến mức khó tin (nên đáng ngờ)",
            col=["sound too good to be true"],
            ex="A phone for 99,000 đồng? That sounds **too good to be true**."),
       dict(w="read the small print", pos="(idiom)", vi="đọc kỹ các điều khoản chữ nhỏ",
            col=["always read the small print"],
            ex="Always **read the small print** before signing up for a “free” trial."),
       dict(w="a gimmick", pos="(n)", vi="chiêu trò thu hút sự chú ý (thường không có giá trị thật)",
            col=["a marketing gimmick"],
            ex="The “limited edition” label is just **a marketing gimmick**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="pulling your leg • fall for • too good to be true • small print",
       qs=["“Our teacher cancelled the exam!” – “Really? Or are you ______?”",
           "If a job offer promises huge pay for no work, it's probably ______.",
           "The “free” gym membership had a monthly fee hidden in the ______.",
           "Older people are more likely to ______ phone scams."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🐟 CÁ THÁNG TƯ: NÓI VỀ “BỊ LỪA” NHƯ NGƯỜI BẢN XỨ

Hôm nay là 1/4 – ngày “nói dối không bị trách” 😄 Cùng học 6 cụm từ về trò đùa, mắc lừa và những lời quảng cáo nghe ngon quá hoá đáng ngờ.

Khi bị trêu hoặc mắc lừa:
• pull sb's leg – trêu ai, nói đùa cho ai tin
• fall for sth – mắc bẫy, tin vào trò lừa
• be taken in by sth – bị lừa vì tin là thật

Khi quảng cáo đáng ngờ:
• too good to be true – tốt đến mức khó tin
• read the small print – đọc kỹ điều khoản chữ nhỏ
• a marketing gimmick – chiêu trò marketing

⚠️ Lưu ý: “pull sb's leg” là trêu đùa vô hại; “scam” mới là lừa đảo thật sự. Đừng dùng lẫn hai cái.

💡 Phần lớn cụm trên hợp với Speaking; riêng “read the small print”, “a marketing gimmick” có thể dùng cả trong Writing chủ đề Advertising.

👉 Bạn đã từng “fall for” trò đùa Cá tháng Tư nào chưa? Kể 1–2 câu bằng tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. pulling your leg
2. too good to be true
3. small print
4. fall for""",
 tags="#IELTSSpeaking #Idioms"),

# ---------------- T6 02/04 – Bài mẫu Writing Task 2: học nghệ thuật ở trường ----------------
post("2027-04-02", "bai-mau-task2-hoc-nghe-thuat-o-truong", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree/Disagree: môn Mỹ thuật, Âm nhạc có lãng phí thời gian?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🎵",
       title="Mỹ thuật, Âm nhạc\nở trường cấp 3:\n**lãng phí thời gian?**",
       sub="Dạng Agree / Disagree – đề tự soạn, dàn ý rõ và đoạn thân bài mẫu dễ học.",
       tags=["Writing Task 2", "Arts & culture"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people think that art and music lessons are a waste of time for secondary school students. To what extent do you agree or disagree?__",
              "**Quan điểm:** không đồng ý.",
              "**Body 1:** giúp học sinh thư giãn, giảm áp lực thi cử.",
              "**Body 2:** phát triển kỹ năng: sáng tạo, làm việc nhóm; có thể thành nghề nghiệp sau này."]),
  dict(type="text", heading="Thân bài 1 – **giảm áp lực**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**Firstly**, art and music lessons **help students relax**. Secondary school students **are under a lot of pressure** because they have so many exams.",
              "Spending an hour drawing or singing **gives them a break from** difficult subjects such as maths and physics. **As a result**, they often **feel more focused** when they return to their other lessons."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Education & Arts",
       items=[
        dict(t="help sb relax", d="giúp ai thư giãn (help + O + V nguyên mẫu)"),
        dict(t="be under a lot of pressure", d="chịu nhiều áp lực"),
        dict(t="give sb a break from sth", d="giúp ai tạm rời xa (việc gì)"),
        dict(t="As a result, …", d="kết quả là … (nối câu chỉ hệ quả)"),
        dict(t="feel more focused", d="tập trung hơn"),
       ]),
 ],
 caption="""🎵 BÀI MẪU WRITING TASK 2: MỸ THUẬT, ÂM NHẠC CÓ LÃNG PHÍ THỜI GIAN?

Đề (tự soạn): Some people think that art and music lessons are a waste of time for secondary school students. To what extent do you agree or disagree?

Dàn ý gọn (không đồng ý):
• Body 1: giúp học sinh thư giãn, giảm áp lực thi cử
• Body 2: phát triển kỹ năng sáng tạo, làm việc nhóm; có thể trở thành nghề nghiệp
• Kết bài: nhắc lại – đây là môn học cần thiết, không phải lãng phí

Điểm hay của đoạn mẫu (dễ học cho band 5.5–6):
• Câu chủ đề ngắn, rõ: Firstly, art and music lessons help students relax.
• Có giải thích (under a lot of pressure) + ví dụ (drawing or singing) + kết quả (As a result, …)
• Không cần từ khó – chỉ cần đúng và mạch lạc

⚠️ Lỗi hay gặp: “help students relaxing” ❌ → help + O + V nguyên mẫu (hoặc to V): help students (to) relax.

👉 Thử viết câu chủ đề cho Body 2 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 2:
“Secondly, these subjects help students develop useful skills. For example, playing in a school band teaches teamwork, and some students may even discover a talent that becomes their future career.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 03/04 – Bài mẫu Writing Task 2: camera giám sát ----------------
post("2027-04-03", "bai-mau-task2-camera-noi-cong-cong", "writing", "cream",
 "Bài mẫu Writing Task 2 Positive/Negative: lắp camera giám sát ở nơi công cộng",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="📹",
       title="Camera khắp phố:\nan toàn hơn hay\n**mất riêng tư?**",
       sub="Dạng Positive / Negative development – đề tự soạn, mở bài và thân bài mẫu.",
       tags=["Writing Task 2", "Crime & law"]),
  dict(type="text", heading="Đề bài & mở bài", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__In many cities, more and more security cameras are being installed in public places. Is this a positive or negative development?__",
              "**Mở bài mẫu:** CCTV cameras are now **a common sight** on streets, in parks and on public transport. While some people **raise concerns about** privacy, I believe this trend is, **on balance**, positive."]),
  dict(type="text", heading="Thân bài – **mặt tích cực**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**The main benefit of** CCTV is that it makes public spaces safer. People are far less likely to steal or start fights if they know they are being watched.",
              "Even when crimes do occur, video footage can **provide valuable evidence**, helping the police to **track down those responsible**. As a result, residents can walk home at night **with greater peace of mind**."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Positive / Negative",
       items=[
        dict(t="a common sight", d="cảnh thường thấy"),
        dict(t="raise concerns about …", d="bày tỏ lo ngại về …"),
        dict(t="on balance", d="cân nhắc mọi mặt thì … (nêu quan điểm)"),
        dict(t="provide valuable evidence", d="cung cấp bằng chứng giá trị"),
        dict(t="track down those responsible", d="truy tìm những kẻ gây ra"),
       ]),
 ],
 caption="""📹 BÀI MẪU WRITING TASK 2: CAMERA KHẮP PHỐ – TÍCH CỰC HAY TIÊU CỰC?

Đề (tự soạn): In many cities, more and more security cameras are being installed in public places. Is this a positive or negative development?

Cách xử lý dạng Positive / Negative development:
• Mở bài: paraphrase + nêu RÕ quan điểm (on balance, positive)
• Body 1: thừa nhận mặt trái (lo ngại quyền riêng tư, dữ liệu bị lạm dụng)
• Body 2: mặt tích cực – lý do bạn chọn phe này
• Kết bài: khẳng định lại quan điểm

Điểm hay của đoạn mẫu:
• Giải thích cơ chế: People are far less likely to steal if they know they are being watched.
• Hai lợi ích nối tiếp: ngăn chặn → hỗ trợ điều tra → người dân yên tâm
• Cụm từ đắt: provide valuable evidence, track down those responsible, with greater peace of mind

⚠️ Lỗi hay gặp: “camera” không phải lúc nào cũng là “CCTV”. Lần đầu nên viết rõ: security cameras / CCTV cameras, sau đó mới dùng CCTV cho gọn.

👉 Thử viết câu chủ đề cho Body 1 (mặt trái) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“Admittedly, constant surveillance can make people feel that their every move is being recorded, and the footage could be misused if it is not stored securely.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 04/04 – Thử thách: ôn ngữ pháp tháng 3 ----------------
post("2027-04-04", "thu-thach-on-ngu-phap-thang-3", "quiz", "ink",
 "Thử thách 8 câu: ôn tập ngữ pháp tháng 3 (danh từ hoá, phân từ, mệnh đề danh từ, modal, used to)",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="Ôn ngữ pháp\n**tháng 3**\nbạn nhớ bao nhiêu?",
       sub="8 câu trắc nghiệm ôn lại 5 điểm ngữ pháp nâng band đã học trong tháng.",
       tags=["Writing", "Speaking"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn đáp án **đúng nhất**",
       qs=[dict(q="______ he said in the interview surprised everyone.", opts=["What", "That", "Which"]),
           dict(q="______ by the news, she called her family at once.", opts=["Shocking", "Shocked", "Having shocked"]),
           dict(q="I'm not used to ______ in such a noisy city.", opts=["live", "lived", "living"]),
           dict(q="The road is wet. It ______ last night.", opts=["must have rained", "must rain", "should have rained"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="______ the new law will reduce crime is still unclear.", opts=["If", "What", "Whether"]),
           dict(q="______ finished the report, he sent it to his manager.", opts=["Having", "Being", "After"]),
           dict(q="There has been a sharp ______ in the number of museum visitors.", opts=["increasing", "increase", "increased"]),
           dict(q="She ______ have seen my message – her phone was switched off.", opts=["mustn't", "shouldn't", "can't"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 TÓM TẮT THÁNG 3", heading="5 điểm ngữ pháp nâng band",
       cols=["Điểm ngữ pháp", "Nhớ nhanh"],
       rows=[["Danh từ hoá", "a sharp increase in … / the impact of A on B"],
             ["Mệnh đề phân từ", "Shocked by… / Having finished… (cùng chủ ngữ)"],
             ["Mệnh đề danh từ", "What…, Whether… + động từ số ít"],
             ["Modal suy đoán", "must have / can't have / might have + V3"],
             ["be / get used to", "+ V-ing (≠ used to + V)"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: ÔN NGỮ PHÁP THÁNG 3

Tháng 3 chúng ta đã học 5 điểm ngữ pháp nâng band. Hôm nay là lúc kiểm tra xem bạn còn nhớ bao nhiêu!

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

Tóm tắt nhanh:
• Danh từ hoá: There has been a sharp increase in …
• Mệnh đề phân từ: Shocked by the news, … / Having finished the report, … (hai vế cùng chủ ngữ)
• Mệnh đề danh từ: What he said… / Whether the law works… + động từ số ít
• Modal suy đoán: must have / can't have / might have + V3
• be / get used to + V-ing ≠ used to + V

⚠️ Bẫy hay gặp: “mustn't have” ❌ khi suy đoán – phủ định đúng là “can't have”.

💡 Đúng 7–8 câu: bạn đã sẵn sàng dùng các cấu trúc này trong bài viết. Dưới 5 câu: lưu bài và xem lại các bài ngữ pháp thứ Hai trong tháng nhé!

👉 Comment số câu bạn đúng bên dưới!""",
 comment="""✅ ĐÁP ÁN
1. A – What (What he said = điều anh ấy nói)
2. B – Shocked (cô ấy BỊ sốc → V3)
3. C – living (be used to + V-ing)
4. A – must have rained
5. C – Whether (If không đứng đầu câu làm chủ ngữ)
6. A – Having (Having finished = sau khi đã hoàn thành)
7. B – increase (a sharp increase in)
8. C – can't""",
 tags="#NguPhapIELTS #IELTSWriting"),
]
