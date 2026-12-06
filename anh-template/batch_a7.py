"""Batch a7 – 35 bài ảnh (19/07 – 22/08/2027), mùa hè.
Chủ đề từ vựng: Friendship, Personality, Emotions & feelings, Food & cooking, Money & personal finance.
Ngữ pháp: There is/are vs It is, vị trí trạng từ, đồng vị ngữ, mạo từ nâng cao, hiện tại hoàn thành tiếp diễn.
Task 1: process, mixed (bar + line); dạng map nằm trong bài skill Writing 28/07."""
from kit_anh import post, pdf_post

POSTS = [
# ---------------- T2 19/07 – Ngữ pháp: Hiện tại hoàn thành tiếp diễn ----------------
post("2027-07-19", "hien-tai-hoan-thanh-tiep-dien", "grammar", "navy",
 "Hiện tại hoàn thành tiếp diễn: 4 quy tắc dùng đúng cho Speaking & Writing",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="⏱️",
       title="I am learning…\n**for 3 years**?\nSai ở đâu?",
       sub="Hiện tại hoàn thành tiếp diễn: 4 quy tắc dùng đúng cho Speaking & Writing.",
       tags=["Speaking Part 1", "Writing"]),
  dict(type="compare", pill="① KÉO DÀI ĐẾN NAY  •  ② THÓI QUEN GẦN ĐÂY",
       heading="Việc **vẫn đang tiếp diễn** đến hiện tại",
       rows=[
        dict(label="① for / since + hành động còn tiếp diễn → have been + V-ing",
             bad="I am playing the guitar for three years.",
             good="I **have been playing** the guitar for three years.",
             note="“Chơi được 3 năm rồi (và vẫn đang chơi)” → KHÔNG dùng hiện tại tiếp diễn."),
        dict(label="② lately / recently + việc mới bắt đầu, còn đang làm",
             bad="Recently, I try to cook more at home.",
             good="Recently, I **have been trying** to cook more at home.",
             note="Rất hợp Speaking Part 1: Lately, I've been getting into…"),
       ]),
  dict(type="compare", pill="③ CÓ SỐ LƯỢNG  •  ④ ĐỘNG TỪ TRẠNG THÁI",
       heading="Khi nào **không dùng** dạng tiếp diễn?",
       rows=[
        dict(label="③ Có số lượng / kết quả cụ thể → have + V3",
             bad="I have been writing three essays this week.",
             good="I **have written** three essays this week.",
             note="Hỏi “bao lâu” → been + V-ing; hỏi “được bao nhiêu” → have + V3."),
        dict(label="④ know, like, believe, own… → không chia tiếp diễn",
             bad="I have been knowing my best friend since primary school.",
             good="I **have known** my best friend since primary school.",
             note="Động từ chỉ trạng thái dùng hiện tại hoàn thành, dù có for / since."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia động từ trong ngoặc",
       instr="Hiện tại hoàn thành hay hiện tại hoàn thành tiếp diễn?",
       qs=["My best friend and I ______ (know) each other since we were six.",
           "I ______ (save) money for a new laptop since January.",
           "Minh ______ (read) four novels so far this summer.",
           "Your eyes are red. ______ you ______ (cry)?"],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⏱️ “I AM LEARNING ENGLISH FOR 3 YEARS” – SAI Ở ĐÂU?

Câu này nghe rất quen nhưng sai thì. Muốn nói một việc BẮT ĐẦU trong quá khứ và VẪN ĐANG tiếp diễn, bạn cần thì hiện tại hoàn thành tiếp diễn: have / has been + V-ing.

4 quy tắc cần nhớ:
① for / since + việc còn tiếp diễn → I have been playing the guitar for three years.
② lately / recently + thói quen mới → Recently, I have been trying to cook more at home.
③ Có số lượng, kết quả cụ thể → dùng have + V3: I have written three essays this week.
④ Động từ trạng thái (know, like, believe, own) → không chia tiếp diễn: I have known my best friend since primary school.

⚠️ Lỗi hay gặp: “I have been knowing her for ten years.” → know là động từ trạng thái, phải nói “I have known her for ten years.”

💡 Mùa hè là lúc nhiều bạn bắt đầu thói quen mới – thử kể bằng “Lately, I've been…” trong Speaking Part 1 nhé!

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án. Lưu bài để ôn lại!""",
 comment="""✅ ĐÁP ÁN
1. have known (know là động từ trạng thái)
2. have been saving (việc kéo dài từ tháng 1 đến nay)
3. has read (có số lượng: four novels)
4. Have … been crying (dấu hiệu còn thấy ở hiện tại)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 20/07 – Từ vựng: Personality ----------------
post("2027-07-20", "tu-vung-personality-sac-thai", "vocab", "mint",
 "6 tính từ tính cách Band 8 có sắc thái cho Speaking & Writing",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🎭",
       title="Chủ đề **Personality**\n6 tính từ Band 8\nđúng sắc thái",
       sub="Không chỉ “friendly, kind”: 6 tính từ tả tính cách có sắc thái, kèm collocation.",
       tags=["Speaking Part 2", "Writing Task 2"]),
  dict(type="vocab", heading="Tích cực – nhưng **đúng chỗ**", items=[
       dict(w="conscientious", pos="(adj)", vi="tận tâm, chu đáo, làm việc cẩn thận",
            col=["a conscientious student", "conscientious about sth"],
            ex="She is so **conscientious** that she double-checks every assignment."),
       dict(w="assertive", pos="(adj)", vi="quyết đoán, dám nói lên ý kiến (không gây hấn)",
            col=["assertive but polite"],
            ex="Being **assertive** is not the same as being aggressive."),
       dict(w="down-to-earth", pos="(adj)", vi="thực tế, giản dị, dễ gần",
            col=["remarkably down-to-earth"],
            ex="Despite her fame, the singer is remarkably **down-to-earth**."),
  ]),
  dict(type="vocab", heading="Trung tính & **dễ hiểu lầm**", items=[
       dict(w="reserved", pos="(adj)", vi="kín đáo, ít bộc lộ cảm xúc",
            col=["quiet and reserved"],
            ex="He seems **reserved** at first, but he's very warm once you get to know him."),
       dict(w="headstrong", pos="(adj)", vi="bướng bỉnh, cứng đầu",
            col=["a headstrong teenager"],
            ex="As a **headstrong** teenager, I rarely took my parents' advice."),
       dict(w="outspoken", pos="(adj)", vi="thẳng thắn, nói thẳng (dù có thể mất lòng)",
            col=["an outspoken critic of …"],
            ex="My aunt is very **outspoken** – she always says exactly what she thinks."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền tính từ phù hợp",
       instr="conscientious • reserved • assertive • down-to-earth",
       qs=["You need to be more ______ in meetings, or nobody will hear your ideas.",
           "Our new neighbour is rather ______ and rarely talks about herself.",
           "______ employees rarely miss a deadline.",
           "Despite being a millionaire, he is very ______ and still drives an old car."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎭 CHỦ ĐỀ PERSONALITY: 6 TÍNH TỪ BAND 8 ĐÚNG SẮC THÁI

Tả người trong Speaking Part 2 mà chỉ có “friendly”, “kind”, “funny” thì rất khó lên band 7+. Ở band cao, giám khảo muốn thấy bạn chọn từ ĐÚNG SẮC THÁI.

Tích cực – nhưng đúng chỗ:
• conscientious – tận tâm, làm việc cẩn thận
• assertive – quyết đoán, dám nói ý kiến (khác aggressive = hung hăng)
• down-to-earth – thực tế, giản dị, dễ gần

Trung tính & dễ hiểu lầm:
• reserved – kín đáo (không có nghĩa là “khó chịu”)
• headstrong – bướng bỉnh, cứng đầu
• outspoken – nói thẳng, đôi khi gây mất lòng

⚠️ Lỗi hay gặp: dùng “aggressive” để khen ai đó năng nổ. Muốn khen, hãy dùng “assertive” hoặc “proactive”.

💡 Mẹo: tả người nên đi kèm 1 ví dụ hành động – “She is so conscientious that she double-checks every assignment.”

👉 Bạn thấy mình giống tính từ nào nhất? Comment 1 câu tiếng Anh nhé!""",
 comment="""✅ ĐÁP ÁN
1. assertive
2. reserved
3. Conscientious
4. down-to-earth""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 21/07 – Lỗi sai: kể về bạn bè ----------------
post("2027-07-21", "loi-sai-khi-ke-ve-ban-be", "mistake", "lemon",
 "4 lỗi rất “Việt” khi kể về bạn bè trong Speaking",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="👫",
       title="Kể về **bạn thân**\nmà sai 4 lỗi này\nlà mất điểm",
       sub="4 lỗi rất “Việt” khi nói về bạn bè trong Speaking Part 1 & 2.",
       tags=["Speaking Part 1 & 2", "Friendship"]),
  dict(type="compare", heading="Lỗi **sở hữu** & **so sánh tuổi**",
       rows=[
        dict(label="① a friend of mine – không nói “a friend of me”",
             bad="A friend of me is studying in Japan.",
             good="A friend **of mine** is studying in Japan.",
             note="of + mine / yours / his / hers / ours / theirs."),
        dict(label="② Hơn kém tuổi: số năm đứng TRƯỚC “older”",
             bad="She is older than me two years.",
             good="She is **two years older than** me.",
             note="Tương tự: He is three years younger than me."),
       ]),
  dict(type="compare", heading="Lỗi **thì** & **đại từ**",
       rows=[
        dict(label="③ Làm quen lần đầu → met, không dùng knew",
             bad="I knew her in 2019 at a summer camp.",
             good="I **met** her in 2019 at a summer camp.",
             note="know = đã quen (trạng thái); met / got to know = làm quen lần đầu."),
        dict(label="④ Bạn nữ → she / her; bạn nam → he / him",
             bad="My best friend is Lan. He is very kind.",
             good="My best friend is Lan. **She** is very kind.",
             note="Tiếng Việt dùng chung “bạn ấy” nên khi nói nhanh rất dễ nhầm."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Kể về bạn bè – nói sao cho đúng?",
       cols=["Muốn nói", "Dùng"],
       rows=[["một người bạn của tôi", "a friend of mine"],
             ["hơn tôi 2 tuổi", "two years older than me"],
             ["quen nhau năm 2019", "met in 2019"],
             ["quen nhau từ 2019 đến nay", "have known each other since 2019"],
             ["bạn ấy (nữ)", "she / her"]],
       tip="Mẹo: tự ghi âm khi luyện nói, rồi nghe lại riêng các đại từ he và she."),
 ],
 caption="""👫 KỂ VỀ BẠN THÂN MÀ SAI 4 LỖI NÀY LÀ MẤT ĐIỂM

“Describe a friend…”, “Do you have many friends?” là đề Speaking rất quen. Nhưng nhiều bạn band 5 vẫn mắc những lỗi “dịch từ tiếng Việt” sau:

① “a friend of me” → a friend of mine
② “older than me two years” → two years older than me
③ “I knew her in 2019” (ý: làm quen năm 2019) → I met her in 2019
④ Bạn nữ mà nói “he” → she

⚠️ Lỗi ③ rất hay gặp: “know” chỉ TRẠNG THÁI đã quen. Muốn nói lần đầu gặp, dùng “met” hoặc “got to know”. Còn quen từ đó đến nay: “We have known each other since 2019.”

💡 Lỗi he / she nghe rất rõ với giám khảo. Hãy tập nói chậm lại ở đại từ, và tự ghi âm để kiểm tra.

👉 Bạn quen bạn thân của mình khi nào? Trả lời bằng 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Thử sức nhanh: sửa lỗi trong 3 câu sau
a) My brother is younger than me three years.
b) A cousin of me lives in Canada.
c) I knew him at university in 2023.
→ a) three years younger than me  b) a cousin of mine  c) I met him (hoặc got to know him)""",
 tags="#LoiSaiIELTS #IELTSSpeaking"),

# ---------------- T5 22/07 – Cụm từ: an ủi, động viên bạn bè ----------------
post("2027-07-22", "cum-tu-an-ui-dong-vien-ban-be", "phrase", "grape",
 "6 cụm từ tự nhiên để an ủi, động viên bạn bè",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🤗",
       title="An ủi **bạn thân**\nbằng tiếng Anh\nsao cho tự nhiên?",
       sub="6 cụm người bản xứ hay dùng khi bạn bè buồn, thi trượt hay đang áp lực.",
       tags=["Speaking", "Friendship"]),
  dict(type="vocab", heading="Khi bạn **buồn / thất bại**", items=[
       dict(w="It's not the end of the world.", pos="(câu)", vi="chuyện đâu đến mức tận thế",
            col=["It's not the end of the world if …"],
            ex="You failed one test – **it's not the end of the world**."),
       dict(w="look on the bright side", pos="(idiom)", vi="nhìn vào mặt tích cực",
            col=["try to look on the bright side"],
            ex="**Look on the bright side** – at least you know what to work on now."),
       dict(w="Hang in there!", pos="(câu)", vi="cố lên, gắng thêm chút nữa",
            col=["Hang in there – it'll get better."],
            ex="**Hang in there** – the exams will be over next week."),
  ]),
  dict(type="vocab", heading="Khi bạn **cần tâm sự**", items=[
       dict(w="get sth off your chest", pos="(idiom)", vi="nói ra cho nhẹ lòng",
            col=["get it off your chest"],
            ex="Tell me what's wrong – it'll help to **get it off your chest**."),
       dict(w="a shoulder to cry on", pos="(idiom)", vi="người để dựa vào, tâm sự lúc buồn",
            col=["need a shoulder to cry on"],
            ex="Whenever I need **a shoulder to cry on**, my best friend is there."),
       dict(w="take your mind off sth", pos="(phrase)", vi="giúp tạm quên (chuyện buồn, lo lắng)",
            col=["take your mind off the results"],
            ex="Let's watch a film to **take your mind off** the results."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="hang in there • take your mind off • get it off your chest • look on the bright side",
       qs=["I know job hunting is tough, but ______ – something will come up soon.",
           "You've been quiet all day. Want to talk? It might help to ______.",
           "Let's go for a walk – it'll ______ your exam results.",
           "We lost the match, but ______: we played much better than last time."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🤗 AN ỦI BẠN THÂN BẰNG TIẾNG ANH – ĐỪNG CHỈ “DON'T BE SAD”

Mùa hè cũng là mùa có kết quả thi. Khi bạn bè buồn hay thất vọng, “Don't be sad” nghe khá cứng. Thử những cụm tự nhiên hơn:

Khi bạn buồn, thất bại:
• It's not the end of the world. – chuyện đâu đến mức tận thế
• look on the bright side – nhìn vào mặt tích cực
• Hang in there! – cố lên, gắng thêm chút nữa

Khi bạn cần tâm sự:
• get sth off your chest – nói ra cho nhẹ lòng
• a shoulder to cry on – người để dựa vào lúc buồn
• take your mind off sth – giúp tạm quên chuyện lo lắng

⚠️ Lưu ý: đây là cụm khẩu ngữ – rất hợp cho Speaking (kể về một người bạn, một lần giúp đỡ ai đó), nhưng không dùng trong Writing Task 2.

💡 Đề Part 2 “Describe a time you helped a friend” – thử lồng 1–2 cụm trên vào câu chuyện của bạn.

👉 Lần gần nhất bạn động viên ai đó là khi nào? Kể 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. hang in there
2. get it off your chest
3. take your mind off
4. look on the bright side""",
 tags="#IELTSSpeaking #Idioms"),

# ---------------- T6 23/07 – Bài mẫu Writing Task 2: bạn bè online ----------------
post("2027-07-23", "bai-mau-task2-ban-be-online", "writing", "cream",
 "Bài mẫu Writing Task 2 Discuss both views: bạn qua mạng có ý nghĩa bằng bạn ngoài đời?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="💬",
       title="Bạn qua mạng\ncó “thật” bằng\n**bạn ngoài đời?**",
       sub="Dạng Discuss both views – đề tự soạn, dàn ý và đoạn thân bài mẫu tô sẵn cụm hay.",
       tags=["Writing Task 2", "Friendship"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people believe that friendships formed online can be just as meaningful as those formed face to face. Others think online friends can never replace real-life ones. Discuss both views and give your own opinion.__",
              "**Body 1 – Bạn online cũng ý nghĩa:** kết nối người cùng đam mê; chỗ dựa cho người nhút nhát, ở xa.",
              "**Body 2 – Gặp mặt sâu sắc hơn:** cử chỉ, giúp đỡ thực tế. **Quan điểm:** online có giá trị, nhưng bền nhất khi có cả gặp mặt."]),
  dict(type="text", heading="Thân bài 1 – **Bạn online cũng ý nghĩa**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**On the one hand**, online platforms allow people to **connect with like-minded individuals** **regardless of where they live**. A teenager who loves astronomy, for instance, may find no one at school who shares this passion but dozens of fellow enthusiasts online.",
              "Such friendships can also be **a source of comfort for** shy or isolated people, who often find it easier to **open up** behind a screen. For them, an online friend may offer genuine emotional support rather than **a poor substitute for** real-life contact."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho chủ đề Friendship & Technology",
       items=[
        dict(t="connect with like-minded individuals", d="kết nối với những người cùng chí hướng"),
        dict(t="regardless of where they live", d="bất kể họ sống ở đâu"),
        dict(t="be a source of comfort for sb", d="là nguồn an ủi, chỗ dựa tinh thần cho ai"),
        dict(t="open up (to sb)", d="mở lòng, chia sẻ thật với ai"),
        dict(t="a poor substitute for …", d="thứ thay thế kém xa …"),
       ]),
 ],
 caption="""💬 BÀI MẪU WRITING TASK 2: BẠN QUA MẠNG CÓ “THẬT” BẰNG BẠN NGOÀI ĐỜI?

Đề (tự soạn): Some people believe that friendships formed online can be just as meaningful as those formed face to face. Others think online friends can never replace real-life ones. Discuss both views and give your own opinion.

Dàn ý gọn:
• Body 1 – Bạn online cũng ý nghĩa: kết nối người cùng đam mê, là chỗ dựa cho người nhút nhát hoặc ở xa
• Body 2 – Gặp mặt sâu sắc hơn: cử chỉ, sự giúp đỡ thực tế
• Quan điểm: bạn online có giá trị, nhưng tình bạn bền nhất khi có cả gặp mặt

Điểm hay của đoạn mẫu:
• Ví dụ cụ thể (bạn mê thiên văn học không tìm được ai cùng sở thích ở trường)
• Cụm từ đắt: connect with like-minded individuals, a source of comfort for, a poor substitute for

⚠️ Lỗi hay gặp với dạng Discuss both views: chỉ bàn một phía, hoặc quên nêu quan điểm riêng. Đề yêu cầu cả HAI quan điểm + ý kiến của bạn.

👉 Thử viết câu chủ đề cho Body 2 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 2:
“On the other hand, critics argue that online friendships often lack the depth of those formed in person, since a supportive message can never fully replace a friend who turns up at your door when you are ill.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 24/07 – Bài mẫu Writing Task 2: lãng phí thực phẩm ----------------
post("2027-07-24", "bai-mau-task2-lang-phi-thuc-pham", "writing", "cream",
 "Bài mẫu Writing Task 2 Causes & Solutions: các gia đình lãng phí thực phẩm",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🍲",
       title="Lãng phí thực phẩm\nvì sao & làm gì?\n**Causes & Solutions**",
       sub="Đề tự soạn chủ đề Food – dàn ý gọn và đoạn thân bài nguyên nhân Band 7.",
       tags=["Writing Task 2", "Food"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__In many countries, households throw away a large amount of food every day. Why does this happen, and what can be done to reduce it?__",
              "**Body 1 – Nguyên nhân:** mua nhiều hơn cần (khuyến mãi “mua 1 tặng 1”); hiểu sai nhãn hạn dùng.",
              "**Body 2 – Giải pháp:** lên thực đơn và danh sách đi chợ; ghi nhãn hạn dùng rõ ràng hơn; chiến dịch nâng cao nhận thức."]),
  dict(type="text", heading="Thân bài 1 – **Nguyên nhân**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**One major cause is that** many households simply buy more than they need. Supermarket deals such as ‘buy one, get one free’ encourage shoppers to **stock up on** fresh produce, much of which **goes off** before it can be eaten.",
              "**Confusion over date labels also plays a part.** Many people do not realise that a ‘best before’ date refers to quality rather than safety, so they throw away **perfectly edible food** as soon as that date has passed."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Causes & Solutions",
       items=[
        dict(t="One major cause is that …", d="mở đoạn nguyên nhân – thay cho “Firstly, because…”"),
        dict(t="stock up on sth", d="mua tích trữ (số lượng lớn)"),
        dict(t="go off", d="(thực phẩm) bị hỏng, ôi thiu"),
        dict(t="… also plays a part.", d="… cũng góp phần (gây ra vấn đề)"),
        dict(t="perfectly edible food", d="thực phẩm vẫn hoàn toàn ăn được"),
       ]),
 ],
 caption="""🍲 BÀI MẪU WRITING TASK 2: LÃNG PHÍ THỰC PHẨM – VÌ SAO & LÀM GÌ?

Đề (tự soạn): In many countries, households throw away a large amount of food every day. Why does this happen, and what can be done to reduce it?

Dàn ý gọn:
• Body 1 – Nguyên nhân: mua nhiều hơn cần (khuyến mãi “mua 1 tặng 1”) + hiểu sai nhãn hạn dùng
• Body 2 – Giải pháp: lên thực đơn, đi chợ theo danh sách; ghi nhãn hạn dùng rõ hơn; chiến dịch nâng cao nhận thức

Điểm hay của đoạn mẫu:
• Mỗi nguyên nhân đều có GIẢI THÍCH: vì sao mua nhiều lại thành lãng phí (much of which goes off…)
• Kiến thức thực tế: “best before” nói về CHẤT LƯỢNG, không phải độ an toàn
• Cụm từ đắt: stock up on, go off, perfectly edible food

⚠️ Lỗi hay gặp: viết “food is wasted because people waste food” – lặp ý, không giải thích. Hãy hỏi tiếp “vì sao?” ít nhất một lần cho mỗi ý.

👉 Thử viết câu chủ đề cho Body 2 (giải pháp) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 2:
“To tackle this issue, families could plan their meals for the week and shop with a list, which would stop them from buying food they will never use. At the same time, supermarkets should be required to explain date labels more clearly.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 25/07 – Thử thách: trạng từ nhấn mạnh + tính từ ----------------
post("2027-07-25", "thu-thach-trang-tu-nhan-manh", "quiz", "ink",
 "Thử thách 8 câu: cặp trạng từ + tính từ tự nhiên (bitterly, fiercely, acutely…)",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu: **bitterly**\nhay **deeply**?\nbạn đúng mấy câu?",
       sub="Trạng từ + tính từ đi theo cặp cố định – chọn sai là nghe “rất Việt” ngay.",
       tags=["Speaking", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn trạng từ **tự nhiên nhất**",
       qs=[dict(q="I was ______ disappointed when my best friend moved abroad.", opts=["bitterly", "heavily", "strongly"]),
           dict(q="She is ______ loyal to her friends and never gossips about them.", opts=["highly", "fiercely", "heavily"]),
           dict(q="As a child, he was ______ shy and hardly spoke to anyone.", opts=["hurtfully", "sorely", "painfully"]),
           dict(q="It is ______ unlikely that money alone can make people happy.", opts=["highly", "deeply", "greatly"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="I am ______ grateful to my friends for their support.", opts=["highly", "deeply", "heavily"]),
           dict(q="The café quickly became ______ popular with students.", opts=["wildly", "fiercely", "deeply"]),
           dict(q="Most families are ______ aware of how much food prices have risen.", opts=["sharply", "heavily", "acutely"]),
           dict(q="He was ______ ill and had to spend a week in hospital.", opts=["heavily", "seriously", "strongly"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 cặp trạng từ – tính từ đáng lưu",
       cols=["Trạng từ", "Đi với"],
       rows=[["bitterly", "disappointed / cold"],
             ["fiercely", "loyal / competitive / independent"],
             ["painfully", "shy / slow / obvious"],
             ["highly", "unlikely / successful / recommended"],
             ["acutely", "aware / embarrassed"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: BITTERLY HAY DEEPLY?

Ở band 7–8, “very” được thay bằng những trạng từ đi theo CẶP CỐ ĐỊNH với tính từ. Chọn sai cặp (strongly disappointed, highly grateful) là câu nghe thiếu tự nhiên ngay.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 cặp đáng lưu:
• bitterly disappointed – thất vọng cay đắng
• fiercely loyal – trung thành tuyệt đối
• painfully shy – nhút nhát đến mức khổ sở
• highly unlikely – rất khó xảy ra
• acutely aware – nhận thức rất rõ

💡 Mẹo: khi gặp một tính từ hay, hãy tra luôn trạng từ hay đi kèm (từ điển collocation). Mỗi lần học 1 cặp, đừng học 1 từ.

⚠️ Đừng lạm dụng: 2–3 cặp đúng ngữ cảnh trong một bài nói là đủ tự nhiên.

👉 Lưu bài lại để ôn trước buổi luyện Speaking!""",
 comment="""✅ ĐÁP ÁN
1. A – bitterly disappointed
2. B – fiercely loyal
3. C – painfully shy
4. A – highly unlikely
5. B – deeply grateful
6. A – wildly popular
7. C – acutely aware
8. B – seriously ill""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T2 26/07 – Ngữ pháp: There is/are vs It is ----------------
post("2027-07-26", "there-is-are-hay-it-is", "grammar", "navy",
 "There is / are hay It is: 4 quy tắc gỡ lỗi “có” ở band 5",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🏘️",
       title="“It has many…”\nhay **“There are”**?\nĐừng dịch từng chữ",
       sub="There is / are và It is: 4 quy tắc gỡ lỗi “có” rất hay gặp ở band 5.",
       tags=["Speaking Part 1", "Writing"]),
  dict(type="compare", pill="① “CÓ” = THERE IS/ARE  •  ② IS HAY ARE",
       heading="Nói “ở đâu đó **có** cái gì”",
       rows=[
        dict(label="① “Có” (tồn tại) → There is / There are",
             bad="In my hometown has many small markets.",
             good="In my hometown, **there are** many small markets.",
             note="“Ở quê tôi có…” → there are; KHÔNG dùng “In … has” hay “It has”."),
        dict(label="② There is + N số ít / không đếm được • There are + N số nhiều",
             bad="There is many reasons why young people move to cities.",
             good="**There are** many reasons why young people move to cities.",
             note="Nhìn danh từ ngay sau is / are để chia động từ."),
       ]),
  dict(type="compare", pill="③ IT = THỨ ĐÃ NHẮC  •  ④ THỜI GIAN, KHOẢNG CÁCH",
       heading="Khi nào dùng **It is**?",
       rows=[
        dict(label="③ Nhận xét về thứ vừa nhắc đến → It is + adj",
             bad="I love the café near my school. There is very cosy.",
             good="I love the café near my school. **It is** very cosy.",
             note="There giới thiệu thứ MỚI; It thay cho thứ ĐÃ nói đến."),
        dict(label="④ Thời gian, khoảng cách, thời tiết → It is",
             bad="There is five kilometres from my house to school.",
             good="**It is** five kilometres from my house to school.",
             note="It's 7 o'clock. • It's very hot today. • It's a long way."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Điền There is / There are / It is",
       instr="Mỗi chỗ trống chỉ có 1 đáp án đúng.",
       qs=["______ a small market at the end of my street.",
           "______ lots of cheap places to eat near my university.",
           "I like my neighbourhood because ______ quiet and green.",
           "______ about ten minutes' walk from my home to the bus stop."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🏘️ “IT HAS MANY…” HAY “THERE ARE…”? ĐỪNG DỊCH TỪNG CHỮ

“Ở quê em có nhiều chợ” → nhiều bạn nói “In my hometown has many markets” hoặc “It has many markets”. Đây là lỗi dịch từng chữ rất hay gặp ở band 5.

4 quy tắc cần nhớ:
① “Có” (tồn tại) → There is / There are: In my hometown, there are many small markets.
② There is + danh từ số ít / không đếm được; There are + danh từ số nhiều: There are many reasons why…
③ Nhận xét thứ vừa nhắc đến → It is: I love the café near my school. It is very cosy.
④ Thời gian, khoảng cách, thời tiết → It is: It is five kilometres from my house to school.

⚠️ Lỗi hay gặp: “There is very hot today.” → It is very hot today.

💡 Mẹo nhớ: THERE = giới thiệu thứ mới xuất hiện; IT = nói tiếp về thứ đã biết (hoặc thời gian, thời tiết).

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Câu Speaking Part 1 “Describe your neighbourhood” sẽ dùng ngay!""",
 comment="""✅ ĐÁP ÁN
1. There is (a small market – số ít)
2. There are (lots of cheap places – số nhiều)
3. it is / it's (nhận xét về neighbourhood đã nhắc)
4. It is / It's (khoảng cách)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 27/07 – Từ vựng: Friendship ----------------
post("2027-07-27", "tu-vung-friendship-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Friendship Band 7: kết bạn, bạn thật – bạn giả",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="💛",
       title="Chủ đề **Friendship**\n6 cụm từ Band 7\nngoài “best friend”",
       sub="Kết bạn, giữ bạn, nhận ra “bạn giả” – collocation và câu ví dụ IELTS.",
       tags=["Speaking Part 2 & 3", "Writing Task 2"]),
  dict(type="vocab", heading="**Kết bạn**", items=[
       dict(w="strike up a friendship", pos="(phrase)", vi="bắt đầu làm quen, kết bạn",
            col=["strike up a friendship with sb"],
            ex="I **struck up a friendship** with my desk mate on the first day of Year 10."),
       dict(w="hit it off", pos="(idiom)", vi="hợp nhau ngay từ lần đầu",
            col=["hit it off straight away"],
            ex="We **hit it off** straight away because we both love football."),
       dict(w="a lifelong friend", pos="(n)", vi="người bạn suốt đời",
            col=["become lifelong friends"],
            ex="Some classmates **become lifelong friends**, while others are soon forgotten."),
  ]),
  dict(type="vocab", heading="Bạn thật – **bạn giả**", items=[
       dict(w="confide in sb", pos="(v)", vi="tâm sự, giãi bày (bí mật, lo lắng) với ai",
            col=["confide in a close friend"],
            ex="Teenagers often **confide in** friends rather than their parents."),
       dict(w="a fair-weather friend", pos="(n)", vi="bạn “lúc vui”, khó khăn thì biến mất",
            col=["just a fair-weather friend"],
            ex="**A fair-weather friend** disappears as soon as you run into trouble."),
       dict(w="mutual trust", pos="(n)", vi="sự tin tưởng lẫn nhau",
            col=["be built on mutual trust"],
            ex="Any lasting friendship **is built on mutual trust** and respect."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="hit it off • confide in • a fair-weather friend • mutual trust",
       qs=["Lan and I ______ at summer camp, and we've been close ever since.",
           "When I have a problem, I only ______ my two closest friends.",
           "He vanished when I needed help – he was just ______.",
           "True friendship is based on ______, not on expensive gifts."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💛 CHỦ ĐỀ FRIENDSHIP: 6 CỤM TỪ BAND 7 NGOÀI “BEST FRIEND”

Friendship xuất hiện ở cả Speaking Part 1 (Do you have many friends?), Part 2 (Describe a friend…) lẫn Part 3 (What makes a good friend?). Đây là 6 cụm giúp bạn nói có chiều sâu hơn:

Kết bạn:
• strike up a friendship with sb – bắt đầu làm quen, kết bạn
• hit it off – hợp nhau ngay từ lần đầu
• become lifelong friends – trở thành bạn suốt đời

Bạn thật – bạn giả:
• confide in sb – tâm sự, giãi bày với ai
• a fair-weather friend – bạn “lúc vui”, khó khăn thì biến mất
• be built on mutual trust – được xây dựng trên sự tin tưởng lẫn nhau

⚠️ Lỗi hay gặp: “confide with sb” → đúng là confide IN sb.

💡 Part 3 hỏi “What makes a good friend?” – thử trả lời bằng “mutual trust” và đối lập với “a fair-weather friend”.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. hit it off
2. confide in
3. a fair-weather friend
4. mutual trust""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 28/07 – Cách làm Writing Task 1 Map ----------------
post("2027-07-28", "task1-map-mo-ta-thay-doi", "skill", "sky",
 "Writing Task 1 Map: 4 bước mô tả thay đổi Before / After",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🗺️",
       title="Task 1 **Map**:\nmô tả thay đổi\nkhông bị rối",
       sub="4 bước + bảng minh hoạ Before / After + bài tập động từ mô tả thay đổi.",
       tags=["Writing Task 1", "Map"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Viết bài Map theo thứ tự này",
       items=[
        dict(t="Overview: nêu thay đổi LỚN NHẤT", d="VD: từ vùng nông thôn thành khu dân cư hiện đại"),
        dict(t="Chia body theo KHU VỰC hoặc LOẠI thay đổi", d="bắc – nam, hoặc xây mới – phá bỏ – giữ nguyên"),
        dict(t="Thay đổi đã xảy ra → bị động quá khứ", d="was built, was demolished, were replaced by…"),
        dict(t="Dùng giới từ vị trí chính xác", d="to the north of, next to, opposite, in the centre of"),
       ]),
  dict(type="table", pill="ĐỀ MINH HOẠ", heading="Một khu dân cư năm 2005 và 2025",
       cols=["Vị trí", "2005", "2025"],
       rows=[["North", "orchards", "housing estate"],
             ["Centre", "small market", "shopping centre"],
             ["East", "factory", "park with a lake"],
             ["South", "car park", "bus station"],
             ["West", "library", "library (unchanged)"]],
       tip="Bản đồ được chuyển thành bảng – số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm động từ phù hợp",
       instr="were replaced by • was demolished • was built • was converted into",
       qs=["Between 2005 and 2025, the orchards in the north ______ a housing estate.",
           "The factory in the east ______ to make way for a park.",
           "A new bus station ______ on the site of the old car park.",
           "The small market in the centre ______ a shopping centre."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🗺️ WRITING TASK 1 – MAP: MÔ TẢ THAY ĐỔI KHÔNG BỊ RỐI

Dạng Map (bản đồ một khu vực ở hai thời điểm) khiến nhiều bạn lúng túng vì không có số liệu. Bí quyết là viết theo đúng thứ tự:

1️⃣ Overview: nêu thay đổi LỚN NHẤT (VD: từ vùng nông thôn thành khu dân cư hiện đại)
2️⃣ Chia body theo khu vực (bắc – nam) hoặc theo loại thay đổi (xây mới – phá bỏ – giữ nguyên)
3️⃣ Thay đổi đã xảy ra → bị động quá khứ: was built, was demolished, were replaced by…
4️⃣ Giới từ vị trí chính xác: to the north of, next to, opposite…

⚠️ Lỗi hay gặp: “The factory demolished.” → thiếu “was”, câu thành “nhà máy tự phá bỏ”. Viết đúng: The factory was demolished.

💡 Đừng quên những thứ GIỮ NGUYÊN (như thư viện trong ví dụ) – đây cũng là thông tin nên nhắc tới.

👉 Làm 4 câu ở ảnh cuối rồi thử viết overview cho bảng minh hoạ, comment bên dưới nhé!""",
 comment="""✅ ĐÁP ÁN
1. were replaced by
2. was demolished
3. was built
4. was converted into

💡 Gợi ý overview: “Overall, the area became far more urban and residential: the orchards and the factory disappeared, and new housing, shops and green space were developed, while the library was the only feature left unchanged.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- T5 29/07 – Bài mẫu Speaking Part 2: người bạn lâu năm ----------------
post("2027-07-29", "speaking-part2-nguoi-ban-lau-nam", "speaking", "grape",
 "Bài mẫu Speaking Part 2: Describe a friend you have known for a long time",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="📸",
       title="Part 2:\nDescribe a **friend**\nyou've known for years",
       sub="Bài mẫu Band 7.5 tự nhiên + 5 cụm từ nói về tình bạn lâu năm.",
       tags=["Speaking Part 2", "Friendship"]),
  dict(type="cue", heading="Đề bài & cách triển khai",
       topic="Describe a friend you have known for a long time.",
       bullets=["who this friend is", "how and when you met", "what you usually do together",
                "and explain why your friendship has lasted so long."],
       tip="Ý cuối là phần “ăn điểm”: nêu 1–2 phẩm chất kèm ví dụ thật."),
  dict(type="text", heading="Bài mẫu (rút gọn)", fs=26, label="🎙️ SAMPLE ANSWER",
       paras=["I'd like to talk about Minh, a friend I've known since we were seven. We lived on the same street, so we basically **grew up together** – riding bikes and swapping comics after school.",
              "Even though we went to different universities, we've **stayed close**. We **get together** whenever he's back in town, and we've been planning a road trip for this summer.",
              "I think our friendship has lasted because I can **be completely myself around** him. He's the kind of person who **tells you the truth even when it hurts**, and I really value that."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho nhiều đề Part 2",
       items=[
        dict(t="grow up together", d="lớn lên cùng nhau"),
        dict(t="stay close", d="vẫn thân thiết (dù xa cách)"),
        dict(t="get together", d="tụ tập, gặp nhau"),
        dict(t="be completely yourself around sb", d="thoải mái là chính mình khi ở cạnh ai"),
        dict(t="tell sb the truth even when it hurts", d="nói thật dù có thể mất lòng"),
       ]),
 ],
 caption="""📸 BÀI MẪU SPEAKING PART 2: DESCRIBE A FRIEND YOU HAVE KNOWN FOR A LONG TIME

Hè là mùa gặp lại bạn cũ – và đề Part 2 về một người bạn lâu năm cũng rất hay gặp.

Cách triển khai 4 ý trong 2 phút:
• Người bạn là ai → tên + quen từ khi nào
• Gặp nhau thế nào → kể bối cảnh cụ thể (cùng xóm, cùng lớp…)
• Thường làm gì cùng nhau → 1–2 hoạt động, có chi tiết
• Vì sao tình bạn bền lâu → phẩm chất + cảm nhận của bạn

5 cụm từ có thể “mượn” cho nhiều đề khác (người thân, hàng xóm, người bạn ngưỡng mộ):
grow up together • stay close • get together • be completely yourself around sb • tell sb the truth even when it hurts

💡 Để ý cách bài mẫu dùng thì: “I've known him since we were seven” (quen đến nay), “we've been planning a road trip” (việc đang tiếp diễn).

👉 Bạn quen người bạn thân nhất từ khi nào? Kể 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng ít nhất 2 cụm trong bài để trả lời đề “Describe a neighbour you know well” (gợi ý: grow up together, get together).""",
 tags="#IELTSSpeaking #SpeakingPart2"),

# ---------------- T6 30/07 – Cách làm Speaking Part 3: câu hỏi “Do you agree…?” ----------------
post("2027-07-30", "speaking-part3-cau-hoi-do-you-agree", "skill", "sky",
 "Speaking Part 3: khung 4 bước trả lời câu hỏi “Do you agree…?”",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="💭",
       title="Part 3:\n“Do you agree…?”\n**trả lời có chiều sâu**",
       sub="Khung 4 bước cho câu hỏi quan điểm – ví dụ “Money can't buy happiness”.",
       tags=["Speaking Part 3", "Money"]),
  dict(type="list", pill="🧭 KHUNG 4 BƯỚC", heading="Có quan điểm, có sắc thái",
       items=[
        dict(t="Nêu quan điểm CÓ MỨC ĐỘ", d="To a large extent, yes. / Only up to a point, I'd say."),
        dict(t="Thừa nhận phía bên kia", d="There's no denying that … / Of course, …"),
        dict(t="Lý do chính + giải thích", d="That said, … / What really matters, though, is …"),
        dict(t="Ví dụ ngắn rồi chốt lại", d="Take …, for example. / So on balance, …"),
       ]),
  dict(type="text", heading="Ví dụ trả lời", fs=26, label="🎙️ Do you agree that money can't buy happiness?",
       paras=["**Only up to a point, I'd say.** **There's no denying that** money can't buy close friendships or a sense of purpose, and plenty of wealthy people are clearly unhappy.",
              "**That said**, it would be naive to claim money doesn't matter at all. Below a certain income, financial worries can easily **take over** people's lives.",
              "**Take** my aunt, **for example** – once she paid off her debts, she became noticeably more relaxed. **So on balance**, money doesn't guarantee happiness, but a lack of it can certainly **undermine** it."]),
  dict(type="list", pill="⚠️ BẪY CẦN TRÁNH", heading="3 lỗi hay gặp + thử thách",
       items=[
        dict(t="Chỉ nói “Yes, I agree.” rồi dừng", d="Part 3 cần lý do và ví dụ – đừng đợi giám khảo hỏi thêm"),
        dict(t="Khẳng định tuyệt đối: always, never, everyone", d="→ tend to, in many cases, up to a point"),
        dict(t="Kể chuyện cá nhân quá dài", d="Part 3 cần ý khái quát; ví dụ cá nhân chỉ 1–2 câu"),
        dict(t="Thử: “Do you agree that true friends are hard to find these days?”", d="Comment câu trả lời theo khung 4 bước!"),
       ]),
 ],
 caption="""💭 SPEAKING PART 3: “DO YOU AGREE…?” – TRẢ LỜI SAO CHO CÓ CHIỀU SÂU?

Với câu hỏi quan điểm, nhiều bạn chỉ trả lời “Yes, I agree because money is important.” – đúng nhưng nông. Band 7+ cần quan điểm CÓ MỨC ĐỘ và có lập luận hai chiều.

Khung 4 bước:
1️⃣ Nêu quan điểm có mức độ: To a large extent, yes. / Only up to a point, I'd say.
2️⃣ Thừa nhận phía bên kia: There's no denying that… / Of course, …
3️⃣ Lý do chính: That said, … / What really matters, though, is…
4️⃣ Ví dụ ngắn + chốt: Take…, for example. / So on balance, …

Mỗi bước 1–2 câu → câu trả lời khoảng 40–50 giây, đủ sâu mà không lan man.

⚠️ Lỗi hay gặp: dùng “always / never / everyone” cho mọi ý. Câu tuyệt đối dễ bị phản bác – hãy thêm “tend to”, “in many cases”.

👉 Thử trả lời câu “Do you agree that true friends are hard to find these days?” theo khung 4 bước và comment bên dưới nhé!""",
 comment="""💡 Gợi ý trả lời: “To some extent, yes. There's no denying that social media gives us hundreds of ‘friends’ we barely know. That said, I think true friends have always been rare – it's just easier to notice now. Take my parents, for example: they have only two or three close friends each, and they met them decades ago. So on balance, true friends are hard to find, but probably no harder than in the past.”""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T7 31/07 – Bài mẫu Writing Task 1 Process ----------------
post("2027-07-31", "task1-process-soi-pho-kho", "task1", "sky",
 "Bài mẫu Writing Task 1 Process: quy trình làm sợi phở khô",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🍜",
       title="Process:\n**Làm sợi phở khô**\nviết sao cho gọn?",
       sub="Quy trình minh hoạ 5 bước + bài mẫu dễ hiểu + từ nối trình tự cơ bản.",
       tags=["Writing Task 1", "Process"]),
  dict(type="list", pill="ĐỀ BÀI – QUY TRÌNH MINH HOẠ", heading="How dried rice noodles are made",
       items=[
        dict(t="Soak rice in water (8 hours)", d="ngâm gạo"),
        dict(t="Grind into a smooth batter", d="xay thành bột nước"),
        dict(t="Spread thinly and steam (1 minute)", d="tráng mỏng, hấp chín"),
        dict(t="Dry in the sun (about 6 hours)", d="phơi nắng"),
        dict(t="Cut into thin strips and pack", d="cắt sợi, đóng gói"),
       ]),
  dict(type="text", heading="Bài mẫu – Overview & Body", fs=26, label="✍️ SAMPLE",
       paras=["**Overall**, there are five main stages in the process, **beginning with** soaking the rice and **ending with** packing the finished noodles.",
              "**First**, the rice **is soaked** in water for eight hours, **after which** it **is ground into** a smooth batter. **Next**, the batter **is spread** thinly and **steamed** for one minute to form soft sheets.",
              "These sheets **are then left to dry** in the sun for about six hours. **Finally**, they **are cut into** thin strips and **packed** for sale."]),
  dict(type="list", pill="📌 CỤM TỪ CƠ BẢN", heading="Dùng lại cho mọi bài Process",
       items=[
        dict(t="There are five main stages in the process", d="câu overview an toàn: đếm số bước"),
        dict(t="beginning with … and ending with …", d="nêu bước đầu và bước cuối"),
        dict(t="is soaked / is ground / is steamed", d="bị động is / are + V3 cho từng bước"),
        dict(t="…, after which …", d="sau đó (nối 2 bước trong 1 câu)"),
        dict(t="be left to dry", d="được để cho khô"),
       ]),
 ],
 caption="""🍜 BÀI MẪU WRITING TASK 1 – PROCESS: QUY TRÌNH LÀM SỢI PHỞ KHÔ

Đề: Sơ đồ thể hiện các bước sản xuất sợi phở khô (quy trình minh hoạ do IELTS Ngọc Tỉnh tự tạo).

Cách viết overview cho Process: đếm số bước + nêu bước ĐẦU và bước CUỐI, không đi vào chi tiết.
→ There are five main stages, beginning with soaking the rice and ending with packing the finished noodles.

Body: đi lần lượt từng bước, dùng bị động (is soaked, is ground) và từ nối trình tự (First, Next, Finally).

⚠️ Lỗi hay gặp:
• Quên “is / are”: “The rice soaked in water” → The rice IS soaked in water.
• Sai V3 bất quy tắc: grind → ground (KHÔNG phải “grinded”).

Cụm từ dùng lại được:
• There are five main stages in the process
• beginning with … and ending with …
• …, after which …
• be left to dry

👉 Thử viết câu mở bài (paraphrase đề) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở bài:
“The diagram illustrates how dried rice noodles are produced, from soaking the rice to packing the final product.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 01/08 – Thử thách: sửa lỗi collocation chủ đề Money ----------------
post("2027-08-01", "thu-thach-sua-loi-collocation-tien-bac", "quiz", "ink",
 "Thử thách 8 câu: sửa lỗi collocation chủ đề tiền bạc",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu – 8 lỗi\n**chủ đề tiền bạc**\nbạn sửa được mấy?",
       sub="Mỗi câu có 1 lỗi dùng từ – collocation về tiền bạc mà band 6 vẫn sai.",
       tags=["Speaking", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Mỗi câu có **1 lỗi** dùng từ",
       qs=["Many students take a part-time job to win extra money.",
           "The prices in this café are quite expensive.",
           "I made a monthly budget, but I couldn't stick on it.",
           "Write down everything you buy to make track of your spending."]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["Many graduates get into debts soon after university.",
           "My parents opened a saving account for me when I was born.",
           "Credit card companies charge a high interest on unpaid bills.",
           "He spent his whole salary in a week, and now he's broken."],
       cta="Comment số câu bạn sửa đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="Đừng nói – hãy nói",
       cols=["❌ Đừng nói", "✅ Nói"],
       rows=[["win money (từ việc làm)", "earn money"],
             ["prices are expensive", "prices are high"],
             ["make track of", "keep track of"],
             ["a saving account", "a savings account"],
             ["I'm broken (hết tiền)", "I'm broke"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU – 8 LỖI CHỦ ĐỀ TIỀN BẠC

Nói về tiền tiêu vặt, lương làm thêm, chi tiêu… nghe thì dễ, nhưng rất nhiều bạn band 6 vẫn dùng sai cụm từ vì dịch thẳng từ tiếng Việt: “thắng tiền”, “giá đắt”, “tài khoản tiết kiệm”…

Luật chơi: mỗi câu có đúng 1 lỗi dùng từ. Tìm và sửa, rồi comment số câu bạn làm đúng nhé!

5 cụm hay sai nhất:
• earn money (kiếm tiền từ công việc) – “win” chỉ dùng cho giải thưởng, xổ số
• prices are high / low – đồ vật mới expensive / cheap
• keep track of your spending – theo dõi chi tiêu
• a savings account – tài khoản tiết kiệm (có “s”)
• I'm broke – tôi hết sạch tiền (KHÔNG phải “broken”)

💡 Mẹo: với chủ đề quen như Money, hãy học cả cụm động từ + danh từ: earn a salary, stick to a budget, get into debt.

👉 Lưu bài lại để ôn trước buổi luyện Speaking!""",
 comment="""✅ ĐÁP ÁN
1. win → earn (earn extra money)
2. expensive → high (prices are high)
3. stick on → stick to (stick to a budget)
4. make track → keep track (keep track of your spending)
5. debts → debt (get into debt)
6. saving → savings (a savings account)
7. a high interest → high interest / a high interest rate
8. broken → broke (hết sạch tiền)""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T2 02/08 – Ngữ pháp: vị trí trạng từ ----------------
post("2027-08-02", "vi-tri-trang-tu", "grammar", "navy",
 "Vị trí trạng từ: 4 quy tắc cho câu tự nhiên hơn",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🧭",
       title="“I like very much…”\nSai vị trí **trạng từ**\nlà mất điểm",
       sub="4 quy tắc đặt trạng từ đúng chỗ – câu tự nhiên hơn hẳn trong Speaking & Writing.",
       tags=["Speaking", "Writing"]),
  dict(type="compare", pill="① TẦN SUẤT  •  ② KHÔNG CHEN GIỮA V + O",
       heading="Đặt trạng từ **ở đâu**?",
       rows=[
        dict(label="① always, often, usually: trước động từ thường, sau “be”",
             bad="My friends and I go often to the night market.",
             good="My friends and I **often go** to the night market.",
             note="Với be: She is always late. (KHÔNG: She always is late.)"),
        dict(label="② Không đặt trạng từ giữa động từ và tân ngữ",
             bad="I like very much spicy food.",
             good="I like spicy food **very much**.",
             note="Tương tự: speak English fluently (KHÔNG: speak fluently English)."),
       ]),
  dict(type="compare", pill="③ SAU TRỢ ĐỘNG TỪ  •  ④ VỊ TRÍ CỦA ALSO",
       heading="Hai lỗi **band 6** vẫn mắc",
       rows=[
        dict(label="③ easily, already, probably: sau trợ động từ / modal",
             bad="Students easily can find part-time jobs online.",
             good="Students **can easily find** part-time jobs online.",
             note="will probably rise • have already spent • can easily afford"),
        dict(label="④ also: trước động từ thường, không đặt sau động từ",
             bad="Cooking at home saves also a lot of money.",
             good="Cooking at home **also saves** a lot of money.",
             note="Với be / trợ động từ: It is also cheaper. • It can also save time."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Đặt trạng từ vào đúng chỗ",
       instr="Viết lại câu với trạng từ trong ngoặc.",
       qs=["My family eats dinner together. (usually)",
           "My best friend cooks Vietnamese food. (well)",
           "We have saved enough money for the trip. (already)",
           "My sister is generous with her friends. (always)"],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🧭 “I LIKE VERY MUCH SPICY FOOD” – SAI VỊ TRÍ TRẠNG TỪ LÀ MẤT ĐIỂM

Tiếng Việt khá tự do về vị trí trạng từ, nên khi nói tiếng Anh, nhiều bạn đặt “very much”, “often”, “also” theo thói quen dịch. Câu vẫn hiểu được nhưng nghe rất thiếu tự nhiên.

4 quy tắc cần nhớ:
① always / often / usually: trước động từ thường, sau “be” → I often go… / She is always late.
② Không chen trạng từ giữa động từ và tân ngữ → I like spicy food very much.
③ easily / already / probably: sau trợ động từ hoặc modal → Students can easily find part-time jobs.
④ also: trước động từ thường → Cooking at home also saves a lot of money.

⚠️ Lỗi hay gặp nhất trong Speaking Part 1: “I like very much…” – hãy đổi thành “I really like…” hoặc “I like … very much”.

💡 Mẹo nhớ: động từ và tân ngữ là một “cặp đôi” – đừng chen gì vào giữa.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. My family usually eats dinner together.
2. My best friend cooks Vietnamese food well.
3. We have already saved enough money for the trip.
4. My sister is always generous with her friends.""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 03/08 – Từ vựng: Money & personal finance ----------------
post("2027-08-03", "tu-vung-money-personal-finance", "vocab", "mint",
 "6 cụm từ chủ đề Money & personal finance Band 7",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="💰",
       title="Chủ đề **Money**\n6 cụm từ Band 7\nngoài “save money”",
       sub="Chi tiêu, tiết kiệm, nợ nần – collocation cho Speaking Part 3 và Writing Task 2.",
       tags=["Speaking Part 3", "Writing Task 2"]),
  dict(type="vocab", heading="Chi tiêu **thông minh**", items=[
       dict(w="budget-conscious", pos="(adj)", vi="có ý thức chi tiêu theo ngân sách",
            col=["budget-conscious students / shoppers"],
            ex="**Budget-conscious** students often cook at home instead of eating out."),
       dict(w="set aside", pos="(phr v)", vi="để riêng (một khoản tiền) cho mục đích nào đó",
            col=["set aside money for …"],
            ex="I try to **set aside** a small amount every month for travel."),
       dict(w="an emergency fund", pos="(n)", vi="quỹ dự phòng (cho việc bất ngờ)",
            col=["build an emergency fund"],
            ex="Experts advise young workers to **build an emergency fund** before investing."),
  ]),
  dict(type="vocab", heading="Nợ nần & **sự an tâm**", items=[
       dict(w="fall into debt", pos="(phrase)", vi="rơi vào cảnh nợ nần",
            col=["fall into debt", "get out of debt"],
            ex="Easy access to credit can lead young people to **fall into debt**."),
       dict(w="a financial burden", pos="(n)", vi="gánh nặng tài chính",
            col=["place a financial burden on sb"],
            ex="Tuition fees **place a heavy financial burden on** many families."),
       dict(w="financial security", pos="(n)", vi="sự an toàn, ổn định về tài chính",
            col=["long-term financial security"],
            ex="Saving early is the key to **long-term financial security**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="budget-conscious • set aside • fall into debt • a financial burden",
       qs=["Caring for elderly parents can be ______ for young couples.",
           "______ shoppers always compare prices before buying.",
           "My parents ______ money every month for my university fees.",
           "Borrowing to buy luxury goods can cause young people to ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💰 CHỦ ĐỀ MONEY: 6 CỤM TỪ BAND 7 NGOÀI “SAVE MONEY”

Tiền bạc, chi tiêu, tiết kiệm là chủ đề quen thuộc của Speaking Part 3 (Should children learn to manage money?) và Writing Task 2. Thay vì “spend a lot”, “save money”, “have no money”, thử những cụm sau:

Chi tiêu thông minh:
• budget-conscious – có ý thức chi tiêu theo ngân sách
• set aside money for … – để riêng một khoản cho …
• build an emergency fund – lập quỹ dự phòng

Nợ nần & sự an tâm:
• fall into debt / get out of debt – rơi vào / thoát khỏi nợ nần
• place a financial burden on sb – tạo gánh nặng tài chính cho ai
• long-term financial security – sự ổn định tài chính lâu dài

⚠️ Lỗi hay gặp: “fall into debts” – trong cụm này debt KHÔNG thêm “s”: fall into debt, get out of debt.

💡 Kỳ nghỉ hè là dịp nhiều bạn đi làm thêm – thử dùng “set aside” khi kể bạn tiêu tiền lương đầu tiên thế nào nhé!

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối!""",
 comment="""✅ ĐÁP ÁN
1. a financial burden
2. Budget-conscious
3. set aside
4. fall into debt""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 04/08 – Nâng band câu: Food ----------------
post("2027-08-04", "nang-band-cau-fast-food", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề Food (đồ ăn nhanh & nấu ăn tại nhà)",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🍔",
       title="Cùng một ý\nBand 6 → Band 8\nchủ đề **Food**",
       sub="Đồ ăn nhanh & nấu ăn tại nhà – Writing Task 2. Câu Band 8 khác ở đâu?",
       tags=["Writing Task 2", "Food"]),
  dict(type="ladder", heading="Ý 1: Đồ ăn nhanh **rẻ và tiện**",
       steps=[
        dict(band="6.0", text="Fast food is cheap and convenient, so many people eat it every day.", why="đúng, rõ nhưng từ vựng đơn giản"),
        dict(band="7.0", text="Because fast food is cheap and widely available, it has become part of many people's daily diet.", why="collocation tốt hơn: widely available, daily diet"),
        dict(band="8.0", text="**Being both inexpensive and readily available**, fast food **has become a staple of** many urban diets, **often to the detriment of** people's health.", why="mệnh đề phân từ + nêu cái giá phải trả"),
       ]),
  dict(type="ladder", heading="Ý 2: Nấu ăn ở nhà **tốt hơn**",
       steps=[
        dict(band="6.0", text="Cooking at home is healthier and cheaper than buying food outside.", why="“buying food outside” chưa tự nhiên"),
        dict(band="7.0", text="Home cooking allows people to control what they eat, and it usually costs less.", why="cụ thể hơn: control what they eat"),
        dict(band="8.0", text="**Not only does** home cooking give people **far greater control over** what goes into their meals, **but it also tends to be** considerably cheaper in the long run.", why="đảo ngữ Not only + hai lợi ích"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước tự nâng band một câu",
       items=[
        dict(t="Thay từ chung chung bằng cụm chính xác", d="cheap → inexpensive; part of the diet → a staple of …"),
        dict(t="Nêu luôn cái giá phải trả", d="…, often to the detriment of people's health"),
        dict(t="Gộp hai lợi ích bằng cấu trúc nhấn mạnh", d="Not only does … but it also …"),
        dict(t="Thử: nâng câu “Many people order food online because they are busy.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🍔 CÙNG MỘT Ý, VÌ SAO NGƯỜI NÀY 6.0, NGƯỜI KIA 8.0?

Ở band 6.5–7, câu của bạn thường đã ĐÚNG. Muốn lên band 8, câu cần chính xác hơn, có sắc thái hơn – chứ không phải dài hơn.

Ý 1: Đồ ăn nhanh rẻ và tiện
6.0: Fast food is cheap and convenient, so many people eat it every day.
8.0: Being both inexpensive and readily available, fast food has become a staple of many urban diets, often to the detriment of people's health.

Ý 2: Nấu ăn ở nhà tốt hơn
6.0: Cooking at home is healthier and cheaper than buying food outside.
8.0: Not only does home cooking give people far greater control over what goes into their meals, but it also tends to be considerably cheaper in the long run.

3 điểm khác biệt:
1️⃣ Cụm từ chính xác: readily available, a staple of, far greater control over
2️⃣ Nêu cái giá phải trả: to the detriment of…
3️⃣ Cấu trúc nhấn mạnh dùng có chủ đích, không nhồi nhét

⚠️ Đảo ngữ “Not only does…” chỉ nên dùng 1 lần trong bài – dùng nhiều sẽ thành gượng ép.

✍️ Thử thách: nâng câu “Many people order food online because they are busy.” lên Band 8 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý một câu Band 8:
“With increasingly hectic schedules, many urban workers have come to rely on food delivery apps rather than preparing meals themselves.”
→ Lý do cụ thể (hectic schedules) + cụm chính xác (come to rely on, rather than…).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 05/08 – Cụm từ: gọi món & nhận xét món ăn ----------------
post("2027-08-05", "cum-tu-goi-mon-nhan-xet-mon-an", "phrase", "grape",
 "6 câu tiếng Anh dùng ngay khi đi ăn: gọi món & nhận xét món ăn",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🍽️",
       title="Đi ăn với bạn:\n**gọi món & khen**\nbằng tiếng Anh",
       sub="6 câu dùng ngay khi đi ăn – nói tự nhiên, không còn “I want this one”.",
       tags=["Speaking Part 1", "Food"]),
  dict(type="vocab", heading="Khi **gọi món**", items=[
       dict(w="What do you recommend?", pos="(câu)", vi="Bạn gợi ý món nào?",
            col=["What do you recommend here?"],
            ex="It's my first time here. **What do you recommend?**"),
       dict(w="I'll have …", pos="(câu)", vi="Cho tôi … (gọi món lịch sự)",
            col=["I'll have the …, please."],
            ex="**I'll have** the grilled pork with rice, please."),
       dict(w="Could we get the bill, please?", pos="(câu)", vi="Cho chúng tôi xin hoá đơn",
            col=["get / ask for the bill"],
            ex="We're finished, thanks. **Could we get the bill, please?**"),
  ]),
  dict(type="vocab", heading="Khi **nhận xét món ăn**", items=[
       dict(w="It's a bit too … for me.", pos="(câu)", vi="hơi … quá so với khẩu vị của tôi",
            col=["a bit too salty / spicy / sweet"],
            ex="The soup is nice, but **it's a bit too salty for me**."),
       dict(w="hit the spot", pos="(idiom)", vi="đúng món đang thèm, ăn “đã” thật",
            col=["really hit the spot"],
            ex="A bowl of hot noodles on a rainy day **really hits the spot**."),
       dict(w="I'm stuffed.", pos="(câu)", vi="Tôi no căng rồi",
            col=["I couldn't eat another bite."],
            ex="Thanks, but **I'm stuffed** – I couldn't eat another bite."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền câu / cụm phù hợp",
       instr="What do you recommend • I'll have • a bit too spicy • I'm stuffed",
       qs=["– Are you ready to order? – Yes, ______ the chicken curry, please.",
           "No more rice for me, thanks – ______!",
           "I can't decide what to order. ______?",
           "I love Thai food, but this dish is ______ for me."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🍽️ ĐI ĂN VỚI BẠN: GỌI MÓN & NHẬN XÉT MÓN ĂN BẰNG TIẾNG ANH

Hè là mùa đi ăn, đi chơi cùng bạn bè. Thử dùng những câu tự nhiên này – vừa để giao tiếp, vừa để kể chuyện trong Speaking Part 1 (food, restaurants, eating out):

Khi gọi món:
• What do you recommend? – Bạn gợi ý món nào?
• I'll have …, please. – Cho tôi …
• Could we get the bill, please? – Cho xin hoá đơn

Khi nhận xét món ăn:
• It's a bit too salty / spicy for me. – Hơi mặn / cay quá với tôi
• hit the spot – đúng món đang thèm, ăn “đã” thật
• I'm stuffed. / I couldn't eat another bite. – No căng rồi

⚠️ Lỗi hay gặp: gọi món bằng “I want this one” – nghe khá cộc. Dùng “I'll have…” hoặc “Could I have…” lịch sự hơn hẳn.

💡 “It's a bit too … for me” là cách chê rất nhẹ nhàng, lịch sự – nói về đồ ăn hay bất cứ thứ gì (a bit too loud, a bit too expensive).

👉 Món ăn nào luôn “hits the spot” với bạn? Trả lời 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. I'll have
2. I'm stuffed
3. What do you recommend
4. a bit too spicy""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 06/08 – Bài mẫu Writing Task 2: dạy quản lý tài chính ----------------
post("2027-08-06", "bai-mau-task2-giao-duc-tai-chinh", "writing", "cream",
 "Bài mẫu Writing Task 2 Agree/Disagree: dạy quản lý tài chính cá nhân ở trường phổ thông",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🏦",
       title="Dạy quản lý tiền\nở trường phổ thông:\n**đồng ý không?**",
       sub="Dạng Agree / Disagree – đề tự soạn, mở bài và thân bài mẫu chủ đề Money.",
       tags=["Writing Task 2", "Money"]),
  dict(type="text", heading="Đề bài & mở bài", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Some people think that personal finance, such as budgeting and saving, should be a compulsory subject in secondary schools. To what extent do you agree or disagree?__",
              "**Mở bài mẫu:** Many young people leave school able to solve complex equations yet unable to manage a monthly budget. I strongly agree that personal finance should be compulsory, as it would **prepare students for** the financial decisions they will face as adults."]),
  dict(type="text", heading="Thân bài 1 – **Lý do chính**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**The strongest argument for this policy is that** money mistakes made early in life can **have lasting consequences**. A young adult who does not understand interest rates, for example, may **run up** large credit card debts within months of starting work.",
              "Moreover, not every family is able to teach these skills at home. **Making the subject compulsory would ensure that** all students, **whatever their background**, leave school with the same basic financial knowledge."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Agree / Disagree",
       items=[
        dict(t="The strongest argument for … is that …", d="lập luận mạnh nhất ủng hộ … là …"),
        dict(t="have lasting consequences", d="để lại hậu quả lâu dài"),
        dict(t="run up (large) debts", d="để nợ chồng chất"),
        dict(t="Making … compulsory would ensure that …", d="bắt buộc … sẽ đảm bảo rằng …"),
        dict(t="whatever their background", d="dù xuất thân thế nào"),
       ]),
 ],
 caption="""🏦 BÀI MẪU WRITING TASK 2: DẠY QUẢN LÝ TIỀN Ở TRƯỜNG PHỔ THÔNG – ĐỒNG Ý KHÔNG?

Đề (tự soạn): Some people think that personal finance, such as budgeting and saving, should be a compulsory subject in secondary schools. To what extent do you agree or disagree?

Cách xử lý dạng Agree / Disagree:
• Mở bài: paraphrase đề + nêu RÕ mức độ đồng ý (I strongly agree that…)
• Body 1: lý do mạnh nhất + ví dụ cụ thể
• Body 2: lý do thứ hai, hoặc phản bác ý kiến trái chiều
• Kết bài: khẳng định lại quan điểm

Điểm hay của đoạn mẫu:
• Mở bài có hình ảnh đối lập: giải được phương trình khó nhưng không quản lý nổi ngân sách tháng
• Ví dụ cụ thể: không hiểu lãi suất → nợ thẻ tín dụng chồng chất
• Cụm từ đắt: have lasting consequences, run up debts, whatever their background

⚠️ Lỗi hay gặp: mở bài “I agree” nhưng thân bài lại bàn đều hai phía như dạng Discuss – quan điểm phải NHẤT QUÁN từ đầu đến cuối.

👉 Thử viết câu chủ đề cho Body 2 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2 (phản bác ý kiến trái chiều):
“Some argue that the curriculum is already overcrowded. However, a single lesson a week on budgeting and saving would take up little time while offering benefits that last a lifetime.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 07/08 – Bài mẫu Writing Task 2: tính cách hay bằng cấp ----------------
post("2027-08-07", "bai-mau-task2-tinh-cach-hay-bang-cap", "writing", "cream",
 "Bài mẫu Writing Task 2 câu hỏi kép: nhà tuyển dụng coi trọng tính cách hơn bằng cấp",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="👔",
       title="Tuyển dụng:\ntính cách hay\n**bằng cấp?**",
       sub="Dạng câu hỏi kép (Why? Positive or negative?) – đề tự soạn chủ đề Personality.",
       tags=["Writing Task 2", "Personality"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Many employers now say they value a candidate's personality more than their qualifications. Why is this the case? Is this a positive or negative development?__",
              "**Body 1 – Vì sao:** công việc hiện đại cần làm nhóm, giao tiếp; kỹ năng chuyên môn có thể đào tạo sau.",
              "**Body 2 – Quan điểm:** phần lớn tích cực, miễn là đánh giá công bằng – tránh chỉ chọn người hướng ngoại."]),
  dict(type="text", heading="Thân bài 1 – **Vì sao?**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**This is mainly because** most modern jobs **involve a great deal of** teamwork. An employee may be highly qualified, but if they cannot communicate well or **handle criticism constructively**, they are likely to **hold the whole team back**.",
              "In addition, many employers believe that technical skills **can be taught on the job**, whereas qualities such as resilience and a willingness to learn are much harder to develop later in life."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho chủ đề Work & Personality",
       items=[
        dict(t="This is mainly because …", d="mở đoạn trả lời câu hỏi “Why?”"),
        dict(t="involve a great deal of …", d="đòi hỏi rất nhiều …"),
        dict(t="handle criticism constructively", d="đón nhận góp ý một cách tích cực"),
        dict(t="hold sb back", d="kìm chân, làm chậm ai đó"),
        dict(t="be taught on the job", d="được đào tạo ngay trong quá trình làm việc"),
       ]),
 ],
 caption="""👔 BÀI MẪU WRITING TASK 2: TUYỂN DỤNG – TÍNH CÁCH HAY BẰNG CẤP?

Đề (tự soạn): Many employers now say they value a candidate's personality more than their qualifications. Why is this the case? Is this a positive or negative development?

Cách xử lý dạng câu hỏi kép (two-part question):
• Mỗi câu hỏi = 1 thân bài, trả lời ĐỦ cả hai
• Body 1 – Vì sao: công việc cần làm nhóm, giao tiếp; chuyên môn có thể đào tạo sau
• Body 2 – Tích cực hay tiêu cực: phần lớn tích cực, nhưng cần đánh giá công bằng

Điểm hay của đoạn mẫu:
• Câu mở đoạn trả lời thẳng câu hỏi “Why?”: This is mainly because…
• Lập luận có đối lập: kỹ năng chuyên môn dạy được – phẩm chất thì khó rèn
• Cụm từ đắt: handle criticism constructively, hold the whole team back, be taught on the job

⚠️ Lỗi hay gặp: viết rất dài cho câu hỏi 1 rồi chỉ 2–3 câu cho câu hỏi 2. Trả lời thiếu một câu hỏi sẽ ảnh hưởng rõ đến điểm Task Response.

👉 Thử viết câu chủ đề cho Body 2 và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 2:
“On the whole, I believe this is a positive development, provided that personality is assessed fairly rather than simply rewarding the most outgoing candidates.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 08/08 – Thử thách: phrasal verbs về bạn bè & cảm xúc ----------------
post("2027-08-08", "thu-thach-phrasal-verbs-ban-be", "quiz", "ink",
 "Thử thách 8 câu: phrasal verbs về bạn bè & cảm xúc",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 phrasal verbs\nvề **bạn bè**\nbạn đúng mấy câu?",
       sub="Chọn đúng giới từ / tiểu từ – đổi một chữ là đổi cả nghĩa.",
       tags=["Speaking", "Friendship"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn tiểu từ **đúng**",
       qs=[dict(q="I've always looked ______ to my older cousin – she's my role model.", opts=["after", "up", "for"]),
           dict(q="You can always count ______ me if you need help.", opts=["in", "at", "on"]),
           dict(q="When I'm stressed, I usually turn ______ my best friend for advice.", opts=["to", "on", "up"]),
           dict(q="She promised to come, but she let me ______ again.", opts=["off", "down", "out"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="We argued yesterday but made ______ this morning.", opts=["out", "off", "up"]),
           dict(q="Sorry – I shouldn't have taken my bad mood out ______ you.", opts=["on", "at", "to"]),
           dict(q="It took her months to get ______ the breakup.", opts=["across", "over", "along"]),
           dict(q="Good friends stick ______ you when times are hard.", opts=["on", "at", "by"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 phrasal verbs đáng lưu",
       cols=["Phrasal verb", "Nghĩa"],
       rows=[["look up to sb", "ngưỡng mộ, coi là tấm gương"],
             ["count on sb", "trông cậy, tin cậy vào ai"],
             ["let sb down", "làm ai thất vọng"],
             ["make up (with sb)", "làm lành"],
             ["take sth out on sb", "trút (bực bội) lên ai"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 PHRASAL VERBS VỀ BẠN BÈ

Kể về bạn bè, người thân trong Speaking mà dùng được phrasal verbs đúng chỗ sẽ nghe tự nhiên hơn hẳn. Nhưng chỉ cần sai một tiểu từ là nghĩa đổi hoàn toàn: look UP TO (ngưỡng mộ) ≠ look AFTER (chăm sóc).

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 phrasal verbs đáng lưu:
• look up to sb – ngưỡng mộ, coi là tấm gương
• count on sb – trông cậy vào ai
• let sb down – làm ai thất vọng
• make up (with sb) – làm lành
• take sth out on sb – trút bực bội lên ai

💡 Mẹo: học phrasal verb kèm 1 câu về chính bạn, ví dụ “I look up to my grandfather because he never gives up.”

⚠️ Phrasal verbs hợp với Speaking; trong Writing Task 2 nên dùng từ trang trọng hơn (admire, rely on, disappoint).

👉 Lưu bài lại để ôn nhé!""",
 comment="""✅ ĐÁP ÁN
1. B – look up to
2. C – count on
3. A – turn to
4. B – let me down
5. C – made up
6. A – take sth out on sb
7. B – get over
8. C – stick by""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T2 09/08 – Ngữ pháp: đồng vị ngữ ----------------
post("2027-08-09", "dong-vi-ngu-apposition", "grammar", "navy",
 "Đồng vị ngữ (apposition): 4 cách dùng tinh tế cho Writing Band 7+",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔗",
       title="Đồng vị ngữ:\nviết gọn như\n**người bản xứ**",
       sub="Apposition – 4 cách dùng tinh tế: dấu phẩy, “a trend that…”, “namely”.",
       tags=["Writing Task 2", "Band 7+"]),
  dict(type="compare", pill="① CÓ PHẨY  •  ② KHÔNG PHẨY",
       heading="Dấu phẩy **đổi cả nghĩa**",
       rows=[
        dict(label="① Thông tin thêm → đặt giữa hai dấu phẩy",
             bad="My uncle a chef in Hue taught me to cook.",
             good="My uncle, **a chef in Hue**, taught me to cook.",
             note="Bỏ cụm giữa hai dấu phẩy đi, câu vẫn đủ nghĩa."),
        dict(label="② Xác định “ai trong số nhiều người” → KHÔNG dùng phẩy",
             bad="My cousin, Nam, studies in Japan; my cousin, Lan, studies in Korea.",
             good="My cousin **Nam** studies in Japan; my cousin **Lan** studies in Korea.",
             note="Có phẩy = bạn chỉ có MỘT người anh/chị/em họ."),
       ]),
  dict(type="compare", pill="③ TÓM CẢ MỆNH ĐỀ  •  ④ NAMELY",
       heading="Hai cách **Band 8** hay dùng",
       rows=[
        dict(label="③ Tóm ý cả mệnh đề trước: …, a trend that …",
             bad="Young people are saving less, this worries economists.",
             good="Young people are saving less, **a trend that** worries economists.",
             note="Câu sai là comma splice; “a trend / a move / a change that…” vừa đúng vừa gọn."),
        dict(label="④ Nêu cụ thể: …, namely A and B",
             bad="A good friend needs two qualities, that are honesty and loyalty.",
             good="A good friend needs two qualities, **namely** honesty and loyalty.",
             note="namely = cụ thể là; hợp văn phong trang trọng của Writing."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chọn phương án **đúng nhất**",
       qs=[dict(q="You have three cousins. Which sentence is correct?", opts=["My cousin, Nam, is a chef.", "My cousin Nam is a chef."]),
           dict(q="Household debt has risen sharply, ______ that concerns many economists.", opts=["which trend", "a trend", "it is a trend"]),
           dict(q="Two traits, ______ patience and empathy, make her a great nurse.", opts=["namely", "such", "that are"]),
           dict(q="Pho, ______, is now sold all over the world.", opts=["is a Vietnamese noodle soup", "a Vietnamese noodle soup", "that a Vietnamese noodle soup"])],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔗 ĐỒNG VỊ NGỮ (APPOSITION): VIẾT GỌN NHƯ NGƯỜI BẢN XỨ

Đồng vị ngữ là cụm danh từ đứng cạnh một danh từ khác để giải thích cho nó. Dùng đúng, câu Writing vừa gọn vừa “học thuật” – nhưng chỉ cần sai dấu phẩy là đổi cả nghĩa.

4 cách dùng cần nắm:
① Thông tin thêm → giữa hai dấu phẩy: My uncle, a chef in Hue, taught me to cook.
② Xác định “ai trong số nhiều người” → không phẩy: My cousin Nam studies in Japan.
③ Tóm ý cả mệnh đề trước: Young people are saving less, a trend that worries economists.
④ Nêu cụ thể với “namely”: two qualities, namely honesty and loyalty.

⚠️ Lỗi tinh tế band 6.5 vẫn mắc: “…, this worries economists.” – hai mệnh đề nối bằng dấu phẩy là comma splice. Thay bằng “…, a trend that worries economists.”

💡 Cách ③ cực hợp cho Task 2: “…, a move that would…”, “…, a change that has…”.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. B – My cousin Nam is a chef. (có nhiều anh/chị/em họ → không dùng phẩy)
2. B – a trend
3. A – namely
4. B – a Vietnamese noodle soup""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 10/08 – Từ vựng: Food & cooking ----------------
post("2027-08-10", "tu-vung-food-cooking-co-ban", "vocab", "mint",
 "6 cụm từ cơ bản chủ đề Food & cooking dùng cho chuẩn",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🥗",
       title="Chủ đề **Food**\n6 cụm từ cơ bản\ndùng cho chuẩn",
       sub="Nấu ăn, ăn uống hằng ngày – từ quen thuộc nhưng phải đi đúng cụm.",
       tags=["Speaking Part 1", "Food"]),
  dict(type="vocab", heading="Nấu ăn **ở nhà**", items=[
       dict(w="follow a recipe", pos="(phrase)", vi="làm theo công thức nấu ăn",
            col=["follow a recipe step by step"],
            ex="I learned to make spring rolls by **following a recipe** online."),
       dict(w="fresh ingredients", pos="(n)", vi="nguyên liệu tươi",
            col=["buy fresh ingredients"],
            ex="My mum always buys **fresh ingredients** from the local market."),
       dict(w="nutritious", pos="(adj)", vi="bổ dưỡng",
            col=["a nutritious meal / breakfast"],
            ex="**A nutritious breakfast** helps students concentrate in class."),
  ]),
  dict(type="vocab", heading="Thói quen **ăn uống**", items=[
       dict(w="order a takeaway", pos="(phrase)", vi="gọi đồ ăn mang về / giao tận nơi",
            col=["order a takeaway (Anh) = order takeout (Mỹ)"],
            ex="When we're too tired to cook, we **order a takeaway**."),
       dict(w="a generous portion", pos="(n)", vi="suất ăn nhiều, đầy đặn",
            col=["serve generous portions"],
            ex="This restaurant is popular because it **serves generous portions**."),
       dict(w="go easy on sth", pos="(phrase)", vi="dùng ít, bớt (muối, đường…)",
            col=["go easy on the salt / sugar"],
            ex="My doctor told me to **go easy on** sugar and salt."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="follow a recipe • ingredients • nutritious • go easy on",
       qs=["Vegetables, fish and brown rice make a ______ meal.",
           "If you're new to cooking, it's best to ______ step by step.",
           "You can't make good food without fresh ______.",
           "If you want to lose weight, ______ fried food and sweet drinks."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🥗 CHỦ ĐỀ FOOD: 6 CỤM TỪ CƠ BẢN – DÙNG CHO CHUẨN

Food là chủ đề Speaking Part 1 cực quen (Do you like cooking? What do you usually eat?). Từ vựng không khó, nhưng phải đi đúng CỤM mới tự nhiên:

Nấu ăn ở nhà:
• follow a recipe – làm theo công thức
• fresh ingredients – nguyên liệu tươi
• a nutritious meal / breakfast – bữa ăn bổ dưỡng

Thói quen ăn uống:
• order a takeaway – gọi đồ ăn mang về / giao tận nơi
• serve generous portions – (quán) bán suất ăn nhiều
• go easy on sugar / salt – ăn bớt đường / muối

⚠️ Lỗi hay gặp: “a nutrition meal” → nutrition là danh từ. Trước danh từ “meal” cần tính từ: a nutritious meal.

💡 Mẹo trả lời Part 1: thêm 1 chi tiết thói quen – “I usually cook at home, but when I'm exhausted, I order a takeaway.”

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. nutritious
2. follow a recipe
3. ingredients
4. go easy on""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 11/08 – Lỗi sai: tính từ tính cách & cảm xúc dễ nhầm ----------------
post("2027-08-11", "loi-tinh-tu-cam-xuc-de-nham", "mistake", "lemon",
 "4 cặp tính từ tính cách & cảm xúc dễ nhầm: sympathetic, jealous, ashamed, nervous",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="😳",
       title="ashamed hay\n**embarrassed**?\n4 cặp từ dễ nhầm",
       sub="Tính từ tính cách & cảm xúc – dịch theo tiếng Việt rất dễ sai nghĩa.",
       tags=["Speaking", "Emotions"]),
  dict(type="compare", heading="Tính cách: **đừng dịch từng chữ**",
       rows=[
        dict(label="① sympathetic (cảm thông) ≠ likeable (dễ mến)",
             bad="Everyone loves my new classmate – she's so sympathetic.",
             good="Everyone loves my new classmate – she's so **likeable**.",
             note="sympathetic = biết cảm thông với nỗi buồn của người khác: a sympathetic listener."),
        dict(label="② envious (ghen tị) ≠ jealous (ghen, sợ mất ai đó)",
             bad="I get envious when my boyfriend talks to other girls.",
             good="I get **jealous** when my boyfriend talks to other girls.",
             note="Ghen trong tình cảm → chỉ dùng jealous."),
       ]),
  dict(type="compare", heading="Cảm xúc: **sắc thái** khác hẳn",
       rows=[
        dict(label="③ embarrassed (ngượng) ≠ ashamed (xấu hổ vì làm sai)",
             bad="I was so ashamed when I called my teacher “Mum” in class.",
             good="I was so **embarrassed** when I called my teacher “Mum” in class.",
             note="ashamed of + việc sai trái: He was ashamed of lying to his parents."),
        dict(label="④ nervous (hồi hộp) ≠ worried (lo lắng)",
             bad="I'm very nervous about my grandma's health.",
             good="I'm very **worried** about my grandma's health.",
             note="nervous: trước một sự kiện (exam, interview); worried: lo về một vấn đề."),
       ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Chọn từ **đúng**",
       qs=[dict(q="He felt ______ of cheating in the test and told his teacher.", opts=["embarrassed", "ashamed"]),
           dict(q="She's a ______ listener – you can tell her anything.", opts=["likeable", "sympathetic"]),
           dict(q="Parents are ______ about the rising cost of university fees.", opts=["worried", "nervous"]),
           dict(q="He gets ______ whenever his girlfriend talks to other boys.", opts=["envious", "jealous"])],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""😳 ASHAMED HAY EMBARRASSED? 4 CẶP TÍNH TỪ DỄ NHẦM

Tả cảm xúc và tính cách mà chọn sai từ thì câu đúng ngữ pháp vẫn… sai nghĩa. Đây là 4 cặp người Việt hay nhầm nhất:

① sympathetic (cảm thông) ≠ likeable (dễ mến)
→ “She's so sympathetic” KHÔNG có nghĩa “cô ấy dễ thương”.
② envious (ghen tị) ≠ jealous (ghen)
→ Ghen trong tình cảm chỉ dùng jealous.
③ embarrassed (ngượng) ≠ ashamed (xấu hổ vì làm điều sai)
→ Gọi nhầm cô giáo là “mẹ” → embarrassed, không phải ashamed.
④ nervous (hồi hộp) ≠ worried (lo lắng)
→ Lo cho sức khoẻ bà → worried.

💡 Lưu ý: trong văn nói, “jealous” còn được dùng với nghĩa “ghen tị” (I'm so jealous of your holiday!). Nhưng chiều ngược lại thì không: “envious” KHÔNG dùng cho ghen trong tình cảm.

⚠️ Speaking Part 2 hay có câu “how you felt” – chọn đúng tính từ cảm xúc là điểm cộng rõ rệt cho Lexical Resource.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. B – ashamed (làm điều sai trái)
2. B – sympathetic (biết cảm thông, lắng nghe)
3. A – worried (lo về một vấn đề)
4. B – jealous (ghen trong tình cảm)""",
 tags="#LoiSaiIELTS #IELTSSpeaking"),

# ---------------- T5 12/08 – Bài mẫu Speaking Part 1: Cooking ----------------
post("2027-08-12", "speaking-part1-cooking", "speaking", "grape",
 "Bài mẫu Speaking Part 1: Cooking",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🍳",
       title="Part 1:\n**Cooking**\ntrả lời tự nhiên",
       sub="4 câu hỏi Part 1 về nấu ăn + câu trả lời mẫu Band 7, tô sẵn cụm đáng học.",
       tags=["Speaking Part 1", "Food"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Do you like cooking?__",
              "I do, actually. I'm far from a great cook, but I can **whip up** a decent egg fried rice in ten minutes. I find cooking quite **calming** after a long day of studying.",
              "__Q: Who does most of the cooking in your family?__",
              "Definitely my mum. She never follows a recipe – she just **tastes as she goes**, and somehow everything turns out delicious."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Did you learn to cook as a child?__",
              "Not really. My parents wouldn't **let me near the stove** until I was about twelve, and my first attempt was **a complete disaster** – I burnt the rice!",
              "__Q: Do you think children should learn to cook?__",
              "Absolutely. It's an essential skill, and it can **save you a fortune** on takeaways. Kids also tend to be **less fussy** about food they've made themselves."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho chủ đề Food & Daily life",
       items=[
        dict(t="whip up (a meal)", d="nấu nhanh (một món)"),
        dict(t="find sth calming", d="thấy việc gì giúp mình thư thái"),
        dict(t="taste as you go", d="vừa nấu vừa nếm"),
        dict(t="a complete disaster", d="thảm hoạ (thường nói vui)"),
        dict(t="save (sb) a fortune / fussy about food", d="tiết kiệm bộn tiền / kén ăn"),
       ]),
 ],
 caption="""🍳 BÀI MẪU SPEAKING PART 1: COOKING

Nghỉ hè, nhiều bạn mới bắt đầu vào bếp – và Cooking cũng là chủ đề Part 1 rất hay gặp.

4 câu hỏi mẫu:
• Do you like cooking?
• Who does most of the cooking in your family?
• Did you learn to cook as a child?
• Do you think children should learn to cook?

Công thức trả lời Part 1 tự nhiên: trả lời thẳng (I do, actually / Not really) → 1 chi tiết cụ thể → 1 lý do hoặc cảm xúc. 2–3 câu là đủ.

Cụm từ đáng “mượn”: whip up • find sth calming • taste as you go • let me near the stove • a complete disaster • save you a fortune • fussy about food

⚠️ Lỗi hay gặp: “I can cook very well many dishes.” → “I can cook quite a few dishes well.” (đừng chen trạng từ giữa động từ và tân ngữ).

👉 Bạn có thích nấu ăn không? Trả lời câu 1 bằng 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Gợi ý luyện tập: trả lời câu “What's the first dish you learned to cook?” và dùng ít nhất 2 cụm trong bài (ví dụ: a complete disaster, whip up).""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T6 13/08 – Cách làm Listening Flow-chart Completion ----------------
post("2027-08-13", "listening-flow-chart-nau-an", "skill", "sky",
 "Listening Flow-chart Completion: 4 bước + bài luyện nghe hướng dẫn làm bánh flan",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🎧",
       title="Listening:\n**Flow-chart**\nnghe theo từng bước",
       sub="4 bước + bài luyện tự viết: nghe hướng dẫn làm bánh flan ở lớp nấu ăn mùa hè.",
       tags=["Listening", "Food"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc lướt cả flow-chart trước khi nghe", d="nắm thứ tự các bước và chủ đề"),
        dict(t="Đoán LOẠI TỪ cho từng chỗ trống", d="danh từ, động từ hay con số? số ít hay số nhiều?"),
        dict(t="Bám theo từ chỉ trình tự", d="first, next, once…, after that, finally"),
        dict(t="Cẩn thận thông tin gây nhiễu", d="người nói nhắc 2 lựa chọn rồi loại 1 – đọc kỹ cả câu"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn hướng dẫn", fs=26, label="📻 TRANSCRIPT (tự viết)",
       paras=["**Teacher:** First, melt the sugar in a pan until it turns golden brown, then pour it into small moulds.",
              "Next, whisk the eggs with fresh milk – not condensed milk, which makes it far too sweet. Once the mixture is smooth, pour it through a sieve to remove any bubbles.",
              "After that, steam the moulds for about 25 minutes. Finally, let them cool and keep them in the fridge for at least two hours."]),
  dict(type="quiz", pill="HOW TO MAKE CRÈME CARAMEL", heading="Complete the flow-chart",
       instr="Write ONE WORD AND/OR A NUMBER for each answer.",
       qs=["Melt the sugar → pour it into small ______",
           "Whisk the eggs with fresh ______",
           "Pour the mixture through a ______ to remove bubbles",
           "Steam for about ______ minutes → cool → keep in the fridge"],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎧 LISTENING FLOW-CHART COMPLETION: NGHE THEO TỪNG BƯỚC

Flow-chart (sơ đồ các bước) thường xuất hiện khi người nói mô tả một quy trình: cách làm một món ăn, các bước đăng ký, một thí nghiệm… Thử 4 bước sau:

1️⃣ Đọc lướt cả flow-chart trước khi nghe để nắm thứ tự các bước
2️⃣ Đoán LOẠI TỪ cho từng chỗ trống: danh từ, động từ hay con số?
3️⃣ Bám theo từ chỉ trình tự: first, next, once…, after that, finally
4️⃣ Cẩn thận thông tin gây nhiễu

⚠️ Bẫy trong bài luyện: người nói nhắc cả “fresh milk” và “condensed milk”, nhưng loại condensed milk ngay sau đó. Ghi từ đầu tiên nghe được là sai.

💡 Với yêu cầu “ONE WORD AND/OR A NUMBER”, đáp án có thể là 1 từ, 1 số, hoặc 1 từ + 1 số. Viết thừa từ là mất điểm dù đúng nội dung.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. moulds (Anh – Mỹ: molds)
2. milk (fresh milk – không phải condensed milk)
3. sieve
4. 25""",
 tags="#IELTSListening #MeoIELTS"),

# ---------------- T7 14/08 – Bài mẫu Writing Task 1 Mixed (bar + line) ----------------
post("2027-08-14", "task1-mixed-thu-nhap-chi-tieu", "task1", "sky",
 "Bài mẫu Writing Task 1 dạng kết hợp (bar + line): thu nhập, chi tiêu và thói quen lập ngân sách của người trẻ",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="📊",
       title="Bar + Line:\n**Thu nhập & chi tiêu**\ncủa người trẻ",
       sub="Dạng kết hợp 2 biểu đồ – cách nối số liệu như Band 8, kèm cụm từ dùng lại được.",
       tags=["Writing Task 1", "Mixed charts"]),
  dict(type="chart", heading="Đề bài (dạng kết hợp)", kind="bar",
       title="Average monthly income and spending of workers aged 22–30 (million VND)",
       labels=["2010", "2015", "2020", "2025"],
       series=[dict(name="Income", vals=[6, 8, 11, 14]), dict(name="Spending", vals=[4.5, 6.5, 9.5, 13])],
       unit="", max=16,
       source="Biểu đồ đường đi kèm: % người trẻ lập ngân sách hằng tháng – 18% (2010), 25%, 34%, 41% (2025). Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, both income and spending rose steadily over the period, **with spending growing at a faster rate**, while the proportion of young workers keeping a monthly budget **more than doubled**.",
              "In 2010, young workers earned 6 million VND a month on average and spent 4.5 million, **leaving a gap of** 1.5 million. This margin **remained unchanged until** 2020 **before narrowing to** just 1 million in 2025, **by which time** income had reached 14 million and spending 13 million."]),
  dict(type="list", pill="📌 CỤM TỪ BAND 8", heading="Nối số liệu cho dạng kết hợp",
       items=[
        dict(t="leaving a gap of …", d="tạo ra khoảng chênh lệch …"),
        dict(t="remain unchanged until … before narrowing to …", d="giữ nguyên đến … rồi thu hẹp còn …"),
        dict(t="by which time …", d="vào thời điểm đó thì … (thường đi với quá khứ hoàn thành)"),
        dict(t="more than double", d="tăng hơn gấp đôi"),
        dict(t="over the same period", d="trong cùng giai đoạn – dùng để nối sang biểu đồ thứ hai"),
       ]),
 ],
 caption="""📊 BÀI MẪU WRITING TASK 1 – DẠNG KẾT HỢP (BAR + LINE): THU NHẬP & CHI TIÊU CỦA NGƯỜI TRẺ

Đề: Biểu đồ cột thể hiện thu nhập và chi tiêu trung bình hằng tháng của người lao động 22–30 tuổi (2010–2025); biểu đồ đường thể hiện tỉ lệ người trẻ lập ngân sách hằng tháng: 18% → 25% → 34% → 41%. (Số liệu minh hoạ)

Cách viết overview cho 2 biểu đồ: mỗi biểu đồ 1 đặc điểm nổi bật, nối trong 1 câu.
→ Thu nhập và chi tiêu đều tăng, chi tiêu tăng nhanh hơn; tỉ lệ lập ngân sách tăng hơn gấp đôi.

Body 1: biểu đồ cột – so sánh khoảng chênh lệch thu – chi qua các năm.
Body 2: biểu đồ đường – nối bằng “Over the same period, …”.

⚠️ Lỗi hay gặp: tả 2 biểu đồ như 2 bài riêng biệt. Giám khảo muốn thấy bạn LIÊN KẾT chúng (khoảng chênh thu – chi hẹp lại, trong khi ngày càng nhiều người lập ngân sách).

Cụm từ dùng lại được: leaving a gap of… • remain unchanged until… before narrowing to… • by which time… • over the same period

👉 Thử viết Body 2 (biểu đồ đường) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“Over the same period, budgeting became considerably more common among young workers. The proportion who kept a monthly budget climbed from 18% in 2010 to 25% in 2015 and 34% in 2020, before reaching 41% in 2025 – more than double the initial figure.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 15/08 – Thử thách: từ dễ nhầm ăn uống & tiền bạc ----------------
post("2027-08-15", "thu-thach-tu-de-nham-an-uong-tien-bac", "quiz", "ink",
 "Thử thách 8 câu: từ dễ nhầm chủ đề Ăn uống & Tiền bạc (recipe/receipt, cost/take…)",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="recipe hay\n**receipt**?\n8 câu dễ nhầm",
       sub="Từ dễ nhầm chủ đề Ăn uống & Tiền bạc – lỗi band 5 rất hay gặp.",
       tags=["Speaking", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **đúng**",
       qs=[dict(q="This ______ for chicken soup is very easy to follow.", opts=["receipt", "recipe", "receive"]),
           dict(q="Keep the ______ in case you want to return the shirt.", opts=["recipe", "reception", "receipt"]),
           dict(q="It ______ me 20 minutes to walk to the market.", opts=["takes", "costs", "spends"]),
           dict(q="This bowl of phở ______ 50,000 dong.", opts=["pays", "costs", "spends"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="I spend a lot of money ______ coffee every month.", opts=["for", "in", "on"]),
           dict(q="Who will pay ______ the meal tonight?", opts=["for", "on", "to"]),
           dict(q="My aunt ______ a good salary as a nurse.", opts=["wins", "earns", "gains"]),
           dict(q="Let's ______ a table for six at the new restaurant.", opts=["book", "order", "take"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="5 cặp cần nhớ",
       cols=["Dễ nhầm", "Nhớ nhanh"],
       rows=[["recipe / receipt", "công thức nấu ăn / hoá đơn"],
             ["It takes / sth costs", "thời gian / tiền"],
             ["spend … on / pay for", "tiêu tiền vào / trả tiền cho"],
             ["earn / win", "kiếm (lương) / thắng (giải)"],
             ["book / order", "đặt bàn / gọi món"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: RECIPE HAY RECEIPT? 8 CÂU DỄ NHẦM

Chủ đề ăn uống và tiền bạc xuất hiện liên tục trong Speaking Part 1. Từ vựng không khó, nhưng nhầm một chữ là đổi nghĩa cả câu: “I lost the recipe” (mất công thức) khác hẳn “I lost the receipt” (mất hoá đơn)!

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 cặp cần nhớ:
• recipe (công thức nấu ăn) / receipt (hoá đơn – chữ p câm)
• It takes + thời gian / sth costs + tiền
• spend money ON sth / pay FOR sth
• earn (kiếm lương) / win (thắng giải)
• book a table (đặt bàn) / order food (gọi món)

⚠️ Lỗi hay gặp: “It costs me two hours to cook.” → với thời gian phải dùng TAKE: It takes me two hours to cook.

👉 Lưu bài lại để ôn trước buổi luyện Speaking nhé!""",
 comment="""✅ ĐÁP ÁN
1. B – recipe
2. C – receipt
3. A – takes (thời gian)
4. B – costs (giá tiền)
5. C – spend … on
6. A – pay for
7. B – earns a salary
8. A – book a table""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T2 16/08 – Ngữ pháp: mạo từ nâng cao ----------------
post("2027-08-16", "mao-tu-nang-cao-the-a", "grammar", "navy",
 "Mạo từ nâng cao: the + nhóm người, a + số liệu và tần suất",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔤",
       title="“The rich is…”\nhay **“The rich are”**?\nMạo từ nâng cao",
       sub="the + nhóm người, a + số liệu, tần suất: 4 quy tắc cho Task 1 & Task 2.",
       tags=["Writing Task 1 & 2", "Mạo từ"]),
  dict(type="compare", pill="① THE + ADJ  •  ② NÓI CHUNG: KHÔNG “THE”",
       heading="**the** + nhóm người",
       rows=[
        dict(label="① the + tính từ = cả nhóm người → động từ số nhiều",
             bad="The rich is getting richer, while the poor is struggling.",
             good="The rich **are** getting richer, while the poor **are** struggling.",
             note="the young, the homeless, the disabled… KHÔNG thêm -s vào tính từ."),
        dict(label="② Danh từ số nhiều nói chung → không dùng “the”",
             bad="The young people today spend more on food delivery.",
             good="**Young people** today spend more on food delivery.",
             note="Chỉ dùng “the” khi đã xác định: the young people in my class."),
       ]),
  dict(type="compare", pill="③ A + SỐ LIỆU  •  ④ A = MỖI",
       heading="**a / an** trong số liệu",
       rows=[
        dict(label="③ a + % / số + danh từ chỉ thay đổi",
             bad="There was 20% increase in spending on eating out.",
             good="There was **a** 20% increase in spending on eating out.",
             note="a 20% rise • a threefold increase • a third of • a quarter of"),
        dict(label="④ a / an = “mỗi” khi nói tần suất, giá",
             bad="I eat out three times in week.",
             good="I eat out three times **a** week.",
             note="twice a month • 30,000 dong a bowl • eight hours a day"),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Điền a / an / the hoặc để trống (–)",
       instr="Mỗi chỗ trống chỉ có 1 đáp án đúng.",
       qs=["______ homeless often struggle to find shelter in winter.",
           "Spending on takeaways saw ______ 15% rise last year.",
           "My family goes to the supermarket twice ______ month.",
           "Governments should do more to support ______ young."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔤 “THE RICH IS…” HAY “THE RICH ARE…”? MẠO TỪ NÂNG CAO

Bạn đã biết a / an / the cơ bản? Đây là 4 quy tắc nâng cao mà bài Writing band 6 vẫn hay sai:

① the + tính từ = cả nhóm người → động từ số nhiều
→ The rich are getting richer. (the young, the homeless, the disabled…)
② Danh từ số nhiều nói chung → KHÔNG dùng “the”
→ Young people today spend more on food delivery.
③ a + % / số liệu + danh từ chỉ thay đổi
→ There was a 20% increase in… / a threefold rise / a third of…
④ a / an = “mỗi” khi nói tần suất, giá
→ three times a week, 30,000 dong a bowl

⚠️ Lỗi hay gặp: “the olds”, “the richs” – tính từ sau “the” KHÔNG bao giờ thêm -s.

💡 Quy tắc ③ cực hữu ích cho Task 1: “a 15% rise”, “a sharp increase”, “a quarter of the budget”.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. The (the homeless – những người vô gia cư)
2. a (a 15% rise)
3. a (twice a month = mỗi tháng hai lần)
4. the (the young – cả nhóm người trẻ)""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 17/08 – Từ vựng: Emotions & feelings ----------------
post("2027-08-17", "tu-vung-emotions-feelings-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Emotions & feelings Band 7 cho Speaking và Task 2",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🌈",
       title="Chủ đề **Emotions**\n6 cụm từ Band 7\nngoài “happy, sad”",
       sub="Nói về cảm xúc có chiều sâu – dùng cho Speaking Part 2–3 và Writing Task 2.",
       tags=["Speaking Part 2 & 3", "Writing Task 2"]),
  dict(type="vocab", heading="Cảm xúc **mạnh**", items=[
       dict(w="a sense of relief", pos="(n)", vi="cảm giác nhẹ nhõm",
            col=["feel a huge sense of relief"],
            ex="I felt **a huge sense of relief** when I finally finished my exams."),
       dict(w="a lump in your throat", pos="(idiom)", vi="cảm giác nghẹn ngào (vì xúc động)",
            col=["have / get a lump in your throat"],
            ex="I **had a lump in my throat** as I watched my classmates' farewell video."),
       dict(w="on edge", pos="(idiom)", vi="bồn chồn, căng thẳng, dễ cáu",
            col=["feel on edge", "keep sb on edge"],
            ex="Waiting for my IELTS results **kept me on edge** all week."),
  ]),
  dict(type="vocab", heading="**Kiểm soát** cảm xúc", items=[
       dict(w="pent-up", pos="(adj)", vi="(cảm xúc) bị dồn nén",
            col=["pent-up anger / frustration"],
            ex="Exercise is a healthy way to release **pent-up** frustration."),
       dict(w="mood swings", pos="(n)", vi="tâm trạng thất thường",
            col=["suffer from mood swings"],
            ex="Lack of sleep can cause **mood swings** in teenagers."),
       dict(w="lift sb's spirits", pos="(phrase)", vi="làm ai vui lên, phấn chấn hơn",
            col=["lift your spirits"],
            ex="A short walk in the sun can really **lift your spirits**."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="on edge • pent-up • mood swings • lift your spirits",
       qs=["Listening to your favourite songs can ______ on a bad day.",
           "Going for a run helps me release ______ anger after a stressful day.",
           "Hormonal changes often cause ______ during puberty.",
           "The loud noises outside kept the whole family ______ all night."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🌈 CHỦ ĐỀ EMOTIONS: 6 CỤM TỪ BAND 7 NGOÀI “HAPPY, SAD”

Nhiều đề Speaking Part 2 kết thúc bằng “…and explain how you felt”. Nếu chỉ có “happy”, “sad”, “stressed”, phần quan trọng nhất của bài nói sẽ rất mờ nhạt.

Cảm xúc mạnh:
• a (huge) sense of relief – cảm giác nhẹ nhõm
• a lump in your throat – cảm giác nghẹn ngào
• on edge – bồn chồn, căng thẳng

Kiểm soát cảm xúc:
• pent-up anger / frustration – cảm xúc bị dồn nén
• mood swings – tâm trạng thất thường
• lift sb's spirits – làm ai vui lên

⚠️ Lỗi hay gặp: “I felt very relief.” → relief là danh từ. Nói “I felt a huge sense of relief” hoặc “I felt very relieved”.

💡 “pent-up frustration”, “mood swings” dùng được cả trong Writing Task 2 chủ đề sức khoẻ tinh thần của giới trẻ.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. lift your spirits
2. pent-up
3. mood swings
4. on edge""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 18/08 – Cách làm Reading Summary Completion (lấy từ trong bài) ----------------
post("2027-08-18", "reading-summary-completion-tinh-ban", "skill", "sky",
 "Reading Summary Completion lấy từ trong bài: 4 bước + bài luyện chủ đề tình bạn",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="📖",
       title="Reading:\n**Summary Completion**\nchép đúng từ trong bài",
       sub="Dạng điền từ lấy từ bài đọc – 4 bước + đoạn văn tự viết về tình bạn.",
       tags=["Reading", "Friendship"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Đọc bản tóm tắt, đoán LOẠI TỪ cần điền", d="danh từ? số ít hay số nhiều? có “a / an” đứng trước không?"),
        dict(t="Tìm đoạn văn tương ứng trong bài", d="thường tóm tắt một phần của bài, ý theo đúng trình tự"),
        dict(t="Chép NGUYÊN từ trong bài, không tự đổi dạng", d="đúng chính tả, đúng giới hạn số từ"),
        dict(t="Đọc lại cả câu sau khi điền", d="câu phải đúng ngữ pháp và đúng nghĩa với bài"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn văn ngắn", fs=26, label="📖 READING (tự viết)",
       paras=["Friendship is known to benefit mental health, but it may also protect the body: in one survey, adults with strong social ties reported fewer stress-related illnesses.",
              "According to another study, shared activities, rather than long conversations, are what turn classmates into friends. Proximity also matters – students who sit near each other are more likely to become close.",
              "However, building friendships takes time. People who move to a new city often need about a year to form close friendships."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Complete the summary",
       instr="Choose NO MORE THAN TWO WORDS from the passage for each answer.",
       qs=["Adults with strong social ties suffer from fewer ______.",
           "Classmates usually become friends through ______ rather than talking.",
           "Students who sit close together often become friends, which shows that ______ is important.",
           "After moving to a new city, people need roughly a ______ to make close friends."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""📖 READING SUMMARY COMPLETION: CHÉP ĐÚNG TỪ TRONG BÀI

Với dạng Summary Completion lấy từ trong bài (không có khung từ cho sẵn), nhiều bạn tìm đúng chỗ nhưng vẫn mất điểm vì tự đổi dạng từ hoặc viết quá số từ cho phép. Thử 4 bước:

1️⃣ Đọc bản tóm tắt, đoán LOẠI TỪ cần điền (danh từ số ít / số nhiều, có “a” đứng trước không…)
2️⃣ Tìm đoạn văn tương ứng – bản tóm tắt thường đi theo trình tự bài
3️⃣ Chép NGUYÊN từ trong bài, đúng chính tả, đúng giới hạn số từ
4️⃣ Đọc lại cả câu sau khi điền

⚠️ Bẫy hay gặp: câu 4 có sẵn “a” trước chỗ trống → chỉ cần điền “year”. Viết “a year” sẽ thành “a a year”.

💡 Ví dụ paraphrase trong bài luyện: “sit close together” = “sit near each other”; “make close friends” = “form close friendships”.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. stress-related illnesses
2. shared activities
3. proximity
4. year""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T5 19/08 – Cụm từ: idioms tiền bạc ----------------
post("2027-08-19", "cum-tu-idioms-tien-bac-band-8", "phrase", "grape",
 "6 idioms Band 8 nói về tiền bạc: kẹt tiền, chia tiền, vung tay chi tiêu",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="💸",
       title="Nói về **tiền bạc**\nnhư người bản xứ\n6 idioms Band 8",
       sub="Khi kẹt tiền, khi góp tiền, khi “vung tay” – đúng sắc thái, đúng ngữ cảnh.",
       tags=["Speaking Part 1–3", "Money"]),
  dict(type="vocab", heading="Khi **kẹt tiền**", items=[
       dict(w="be hard up", pos="(idiom)", vi="túng thiếu, đang kẹt tiền",
            col=["be a bit hard up"],
            ex="I'm a bit **hard up** this month, so I'll skip the concert."),
       dict(w="live from hand to mouth", pos="(idiom)", vi="kiếm đồng nào tiêu đồng ấy, sống chật vật",
            col=["live from hand to mouth"],
            ex="Many freelancers **live from hand to mouth** when work dries up."),
       dict(w="be in the red", pos="(idiom)", vi="bị âm tiền, thua lỗ",
            col=["my account is in the red"],
            ex="After the holiday, my bank account **was in the red** for weeks."),
  ]),
  dict(type="vocab", heading="Khi **góp tiền & chi tiêu**", items=[
       dict(w="foot the bill", pos="(idiom)", vi="đứng ra trả tiền (thường là khoản lớn)",
            col=["foot the bill for sth"],
            ex="My parents **footed the bill for** our family trip to Da Nang."),
       dict(w="chip in", pos="(phr v)", vi="góp tiền (mỗi người một ít)",
            col=["chip in for a gift"],
            ex="We all **chipped in** to buy our teacher a birthday present."),
       dict(w="splurge on sth", pos="(v)", vi="vung tay chi đậm (cho một món)",
            col=["splurge on a new phone"],
            ex="I saved for months, then **splurged on** a pair of designer trainers."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền idiom phù hợp",
       instr="footed the bill • chip in • hard up • splurge on",
       qs=["When my uncle got married, his parents ______ for the whole wedding.",
           "Let's all ______ and buy Linh a cake for her birthday.",
           "Many students are ______ by the end of the month.",
           "After getting my first salary, I decided to ______ a nice dinner for my parents."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💸 NÓI VỀ TIỀN BẠC NHƯ NGƯỜI BẢN XỨ: 6 IDIOMS BAND 8

Đề Speaking về tiền tiêu vặt, mua sắm, lương làm thêm, món đồ đắt nhất bạn từng mua… rất hay gặp. Thay vì “I have no money” hay “I spent a lot”, thử những idioms này:

Khi kẹt tiền:
• be hard up – túng thiếu, đang kẹt tiền
• live from hand to mouth – kiếm đồng nào tiêu đồng ấy
• be in the red – bị âm tiền, thua lỗ

Khi góp tiền & chi tiêu:
• foot the bill (for sth) – đứng ra trả tiền
• chip in – góp tiền, mỗi người một ít
• splurge on sth – vung tay chi đậm cho một món

⚠️ Sắc thái: “foot the bill” thường dùng cho khoản LỚN (đám cưới, chuyến du lịch), không dùng cho ly trà sữa. Và idioms chỉ dùng trong Speaking, không dùng trong Writing Task 2.

💡 Đừng nhồi nhét: 1–2 idioms đúng ngữ cảnh trong cả bài nói là đủ tự nhiên.

👉 Lần gần nhất bạn “splurge on” thứ gì? Kể 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. footed the bill
2. chip in
3. hard up
4. splurge on""",
 tags="#IELTSSpeaking #Idioms"),

# ---------------- T6 20/08 – Bài mẫu Writing Task 2: teen ngại tâm sự ----------------
post("2027-08-20", "bai-mau-task2-teen-chia-se-cam-xuc", "writing", "cream",
 "Bài mẫu Writing Task 2 câu hỏi kép: vì sao teen ngại tâm sự với bố mẹ?",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🧡",
       title="Vì sao teen\nngại tâm sự\n**với bố mẹ?**",
       sub="Dạng câu hỏi kép (Why? What can be done?) – bài mẫu dễ hiểu, câu rõ ràng.",
       tags=["Writing Task 2", "Emotions"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Many teenagers find it difficult to talk about their feelings with their parents. Why is this? What can be done to improve the situation?__",
              "**Body 1 – Lý do:** bố mẹ bận, ít thời gian trò chuyện; con sợ bị phán xét, bị mắng.",
              "**Body 2 – Giải pháp:** dành thời gian trò chuyện mỗi ngày (bữa tối không điện thoại); bố mẹ lắng nghe trước, góp ý sau."]),
  dict(type="text", heading="Thân bài 1 – **Lý do**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**There are two main reasons for this.** Firstly, many parents work long hours, so they **have little time to** talk with their children. When they come home tired, conversations are often short and only about school results.",
              "Secondly, some teenagers are **afraid of being judged**. If they share a problem and their parents **react angrily**, they may decide to **keep their feelings to themselves** next time."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Why? / What can be done?",
       items=[
        dict(t="There are two main reasons for this.", d="câu mở đoạn rõ ràng, an toàn"),
        dict(t="have little time to + V", d="có ít thời gian để …"),
        dict(t="be afraid of being judged", d="sợ bị phán xét"),
        dict(t="react angrily", d="phản ứng gay gắt"),
        dict(t="keep sth to yourself", d="giữ trong lòng, không nói ra"),
       ]),
 ],
 caption="""🧡 BÀI MẪU WRITING TASK 2: VÌ SAO TEEN NGẠI TÂM SỰ VỚI BỐ MẸ?

Đề (tự soạn): Many teenagers find it difficult to talk about their feelings with their parents. Why is this? What can be done to improve the situation?

Dàn ý gọn:
• Body 1 – Lý do: bố mẹ bận, ít thời gian trò chuyện; con sợ bị phán xét, bị mắng
• Body 2 – Giải pháp: dành thời gian trò chuyện mỗi ngày; bố mẹ lắng nghe trước, góp ý sau

Vì sao đoạn mẫu dễ đạt band 6–6.5:
• Câu mở đoạn nói rõ có mấy ý: There are two main reasons for this.
• Mỗi lý do đều có giải thích (When they come home tired…, If they share a problem…)
• Từ nối đơn giản nhưng đúng: Firstly, Secondly

⚠️ Lỗi hay gặp: “Teenagers are afraid of judged.” → sau giới từ “of” cần V-ing; bị động thì dùng “being + V3”: afraid of BEING judged.

💡 Không cần từ khó – câu đúng, ý rõ, có giải thích là đã đủ để vượt band 5.5.

👉 Thử viết câu chủ đề cho Body 2 (giải pháp) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“To improve the situation, families could set aside time every day to talk, for example by having dinner together without phones. Parents should also listen first and give advice later, so that their children feel safe to share their problems.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T7 21/08 – Bài mẫu Writing Task 2: thanh toán không tiền mặt ----------------
post("2027-08-21", "bai-mau-task2-thanh-toan-khong-tien-mat", "writing", "cream",
 "Bài mẫu Writing Task 2 Advantages outweigh disadvantages: thanh toán không tiền mặt",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="💳",
       title="Thanh toán\nkhông tiền mặt:\n**lợi hay hại?**",
       sub="Dạng Advantages outweigh disadvantages – đề tự soạn, mở bài và đoạn nhượng bộ mẫu.",
       tags=["Writing Task 2", "Money"]),
  dict(type="text", heading="Đề bài & mở bài", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__In many countries, people are increasingly using mobile payments instead of cash. Do the advantages of this trend outweigh the disadvantages?__",
              "**Mở bài mẫu:** With a quick scan of a QR code, people can now pay for almost anything, from a bowl of phở to their electricity bill. In my view, **the benefits of this trend clearly outweigh its drawbacks**."]),
  dict(type="text", heading="Thân bài 1 – **Đoạn nhượng bộ**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**It is true that** cashless payments **come with certain risks**. Because money no longer feels ‘real’ when it is spent with a single tap, some people **lose track of** their spending. Older people who are less confident with technology may also **be left behind**.",
              "**However**, these problems **can largely be addressed** through better education and simpler apps, whereas the advantages – speed, convenience and security – benefit almost everyone."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Advantages / Disadvantages",
       items=[
        dict(t="the benefits clearly outweigh the drawbacks", d="lợi ích rõ ràng lớn hơn tác hại"),
        dict(t="come with certain risks", d="đi kèm một số rủi ro"),
        dict(t="lose track of sth", d="không còn kiểm soát / theo dõi được"),
        dict(t="be left behind", d="bị bỏ lại phía sau"),
        dict(t="can largely be addressed", d="phần lớn có thể được giải quyết"),
       ]),
 ],
 caption="""💳 BÀI MẪU WRITING TASK 2: THANH TOÁN KHÔNG TIỀN MẶT – LỢI HAY HẠI?

Đề (tự soạn): In many countries, people are increasingly using mobile payments instead of cash. Do the advantages of this trend outweigh the disadvantages?

Cách xử lý dạng “Do the advantages outweigh the disadvantages?”:
• Mở bài: trả lời THẲNG câu hỏi – lợi nhiều hơn hay hại nhiều hơn
• Body 1: thừa nhận mặt hạn chế, nhưng cho thấy chúng có thể khắc phục (đoạn nhượng bộ)
• Body 2: những lợi ích lớn – lý do bạn chọn phe này
• Kết bài: nhắc lại kết luận

Điểm hay của đoạn mẫu:
• Mở đoạn nhượng bộ tự nhiên: It is true that… / However, …
• Hạn chế được giải thích cụ thể: tiền không còn “thật” khi chỉ cần chạm một lần
• Cụm từ đắt: come with certain risks, lose track of, be left behind

⚠️ Lỗi hay gặp: liệt kê lợi – hại đều nhau rồi kết luận “it depends”. Đề hỏi bên nào LỚN HƠN – bạn phải chọn và giải thích vì sao.

👉 Thử viết câu chủ đề cho Body 2 (lợi ích) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 2:
“The most significant advantage of mobile payments is convenience: transactions take seconds, and people no longer need to carry cash or wait for change.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 22/08 – Thử thách: paraphrase tính cách ----------------
post("2027-08-22", "thu-thach-paraphrase-tinh-cach", "quiz", "ink",
 "Thử thách 8 câu: chọn từ cùng nghĩa chủ đề Personality & Friendship",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu paraphrase\nchủ đề **tính cách**\nbạn đúng mấy câu?",
       sub="Chọn từ cùng nghĩa với câu mô tả – luyện từ vựng cho Speaking Part 2 tả người.",
       tags=["Speaking Part 2", "Reading"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **cùng nghĩa**",
       qs=[dict(q="someone who is easy to talk to", opts=["approachable", "outgoing", "talkative"]),
           dict(q="someone who keeps trying even when things get difficult", opts=["stubborn", "persistent", "ambitious"]),
           dict(q="someone you can always rely on", opts=["sociable", "confident", "dependable"]),
           dict(q="someone who thinks about other people's feelings", opts=["considerable", "considerate", "conscious"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="someone who is happy to give money or time to others", opts=["wealthy", "grateful", "generous"]),
           dict(q="friends who share many interests", opts=["have a lot in common", "are in common", "have common"]),
           dict(q="someone who gets angry very easily", opts=["short-sighted", "short-tempered", "short-handed"]),
           dict(q="someone who enjoys being with other people", opts=["societal", "sociable", "socialist"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 ĐỪNG NHẦM", heading="5 cặp từ dễ nhầm",
       cols=["Từ", "Dễ nhầm với"],
       rows=[["considerate (chu đáo)", "considerable (đáng kể)"],
             ["sociable (hoà đồng)", "societal (thuộc về xã hội)"],
             ["persistent (kiên trì)", "stubborn (bướng bỉnh)"],
             ["approachable (dễ gần)", "talkative (nói nhiều)"],
             ["short-tempered (nóng tính)", "short-sighted (cận thị, thiển cận)"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU PARAPHRASE CHỦ ĐỀ TÍNH CÁCH

Paraphrase là kỹ năng “2 trong 1”: giúp bạn tả người đa dạng hơn trong Speaking, và nhận ra đáp án được diễn đạt lại trong Reading.

Luật chơi: đọc câu mô tả, chọn từ / cụm cùng nghĩa (A / B / C). Làm xong comment số câu bạn đúng nhé!

5 cặp từ dễ nhầm:
• considerate (chu đáo) ≠ considerable (đáng kể)
• sociable (hoà đồng) ≠ societal (thuộc về xã hội)
• persistent (kiên trì – tích cực) ≠ stubborn (bướng bỉnh – tiêu cực)
• approachable (dễ gần) ≠ talkative (nói nhiều)
• short-tempered (nóng tính) ≠ short-sighted (cận thị, thiển cận)

⚠️ Lỗi hay gặp: “We have many common.” → đúng là “We have a lot in common.”

💡 Tả người trong Part 2: chọn 2 tính từ + 1 ví dụ hành động cho mỗi tính từ là đủ ấn tượng.

👉 Lưu bài lại để ôn nhé!""",
 comment="""✅ ĐÁP ÁN
1. A – approachable
2. B – persistent
3. C – dependable
4. B – considerate
5. C – generous
6. A – have a lot in common
7. B – short-tempered
8. B – sociable""",
 tags="#TuVungIELTS #IELTSSpeaking"),
]
