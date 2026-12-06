"""Batch a1 – 35 bài (21/12/2026 – 24/01/2027): 30 bài ảnh + 5 bài tặng PDF."""
from kit_anh import post, pdf_post

POSTS = [
# ---------------- T2 21/12 – Ngữ pháp: Hiện tại hoàn thành vs Quá khứ đơn ----------------
post("2026-12-21", "hien-tai-hoan-thanh-vs-qua-khu-don", "grammar", "navy",
 "Hiện tại hoàn thành hay quá khứ đơn: 4 quy tắc cho Speaking & Writing",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="⏳",
       title="has changed hay\n**changed**?\nĐừng chọn bừa nữa",
       sub="Hiện tại hoàn thành vs quá khứ đơn: 4 quy tắc dùng ngay cho Speaking & Writing.",
       tags=["Speaking", "Writing Task 1 & 2"]),
  dict(type="compare", pill="① MỐC QUÁ KHỨ  •  ② KÉO DÀI ĐẾN NAY",
       heading="Thời gian **đã kết thúc** hay **chưa**?",
       rows=[
        dict(label="① Có mốc quá khứ (in 2019, last year, … ago) → quá khứ đơn",
             bad="I have started learning English in 2019.",
             good="I **started** learning English in 2019.",
             note="Đã có “in 2019 / last year / … ago” thì KHÔNG dùng have + V3."),
        dict(label="② Kéo dài đến hiện tại (for, since) → hiện tại hoàn thành",
             bad="I live in Da Nang since 2020.",
             good="I **have lived** in Da Nang since 2020.",
             note="since + mốc thời gian, for + khoảng thời gian; việc vẫn còn đúng ở hiện tại."),
       ]),
  dict(type="compare", pill="③ TASK 2: XU HƯỚNG  •  ④ TASK 1: NĂM ĐÃ QUA",
       heading="Hai chỗ **dễ sai nhất** trong Writing",
       rows=[
        dict(label="③ Task 2: thay đổi kéo dài đến nay → hiện tại hoàn thành",
             bad="In recent years, online learning became more popular.",
             good="In recent years, online learning **has become** more popular.",
             note="in recent years / over the past decade / so far → have + V3."),
        dict(label="④ Task 1: số liệu những năm đã qua → quá khứ đơn",
             bad="The number of visitors has doubled between 2010 and 2020.",
             good="The number of visitors **doubled** between 2010 and 2020.",
             note="Khoảng thời gian đã kết thúc → quá khứ đơn, dù số liệu tăng mạnh."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia động từ trong ngoặc",
       instr="Quá khứ đơn hay hiện tại hoàn thành?",
       qs=["My family ______ (move) to Hanoi five years ago.",
           "The number of tourists ______ (double) since 2015.",
           "I ______ (not see) my cousins since last summer.",
           "Car ownership ______ (fall) slightly in 2018."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⏳ “HAS CHANGED” HAY “CHANGED”? ĐỪNG CHỌN BỪA NỮA!

Hiện tại hoàn thành và quá khứ đơn là cặp thì bị nhầm nhiều nhất trong cả Speaking lẫn Writing. Chỉ cần tự hỏi: khoảng thời gian đã KẾT THÚC chưa?

4 quy tắc cần nhớ:
① Có mốc quá khứ (in 2019, last year, … ago) → quá khứ đơn: I started learning English in 2019.
② Kéo dài đến hiện tại (for, since) → hiện tại hoàn thành: I have lived in Da Nang since 2020.
③ Task 2 – thay đổi kéo dài đến nay (in recent years, over the past decade) → has become, has increased…
④ Task 1 – số liệu những năm đã qua → quá khứ đơn: doubled between 2010 and 2020.

⚠️ Lỗi hay gặp: “I have visited Da Lat last year.” → có “last year” thì phải là “I visited Da Lat last year.”

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài lại để ôn trước khi viết Task 1!""",
 comment="""✅ ĐÁP ÁN
1. moved (five years ago → quá khứ đơn)
2. has doubled (since 2015 → hiện tại hoàn thành)
3. haven't seen (since last summer → hiện tại hoàn thành)
4. fell (in 2018 → quá khứ đơn)""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 22/12 – Từ vựng: Work & careers ----------------
post("2026-12-22", "tu-vung-work-careers-band-8", "vocab", "mint",
 "6 cụm từ chủ đề Work & careers Band 8 cho Speaking Part 3 và Task 2",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="💼",
       title="Chủ đề **Work**\n6 cụm từ Band 8\nthay cho “good job”",
       sub="Sắc thái tinh tế, collocation chuẩn – dùng được cả Speaking Part 3 lẫn Task 2.",
       tags=["Speaking Part 3", "Writing Task 2"]),
  dict(type="vocab", heading="Chọn nghề & **phát triển**", items=[
       dict(w="a sense of fulfilment", pos="(n)", vi="cảm giác thoả mãn, ý nghĩa trong công việc",
            col=["derive a sense of fulfilment from …"],
            ex="Many nurses **derive a sense of fulfilment from** helping patients recover."),
       dict(w="career progression", pos="(n)", vi="sự thăng tiến trong sự nghiệp",
            col=["opportunities for career progression"],
            ex="Young employees often leave firms that offer few **opportunities for career progression**."),
       dict(w="transferable skills", pos="(n)", vi="kỹ năng dùng được ở nhiều nghề",
            col=["develop transferable skills"],
            ex="Part-time jobs help students **develop transferable skills** such as teamwork."),
  ]),
  dict(type="vocab", heading="Áp lực & **sự bấp bênh**", items=[
       dict(w="burnout", pos="(n)", vi="tình trạng kiệt sức vì công việc",
            col=["suffer from burnout", "lead to burnout"],
            ex="Long working hours without proper rest can **lead to burnout**."),
       dict(w="precarious", pos="(adj)", vi="bấp bênh, không ổn định",
            col=["precarious employment", "a precarious income"],
            ex="Many gig workers rely on **a precarious income** with no sick pay."),
       dict(w="strike a balance between", pos="(phrase)", vi="cân bằng giữa (hai điều)",
            col=["strike a balance between work and family"],
            ex="It is increasingly difficult to **strike a balance between** work and family life."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="transferable skills • precarious • burnout • a sense of fulfilment",
       qs=["Communication and problem-solving are ______ that every employer values.",
           "Without proper contracts, delivery drivers often face ______ employment.",
           "Teachers who work every weekend are at high risk of ______.",
           "Many volunteers say they gain ______ that money cannot buy."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💼 CHỦ ĐỀ WORK: 6 CỤM TỪ BAND 8 THAY CHO “GOOD JOB”

Nói về công việc mà chỉ có “good job”, “high salary”, “stressful” thì rất khó lên band 7+. Giám khảo muốn thấy từ vựng có sắc thái và đi đúng cụm.

Chọn nghề & phát triển:
• derive a sense of fulfilment from … – thấy công việc ý nghĩa nhờ …
• opportunities for career progression – cơ hội thăng tiến
• develop transferable skills – rèn kỹ năng dùng được ở nhiều nghề

Áp lực & sự bấp bênh:
• lead to / suffer from burnout – (dẫn đến) kiệt sức vì công việc
• precarious employment / income – việc làm, thu nhập bấp bênh
• strike a balance between work and family – cân bằng công việc và gia đình

💡 Mẹo: “precarious” mạnh và học thuật hơn “unstable” – rất hợp khi bàn về gig economy (shipper, tài xế công nghệ) trong Task 2.

👉 Lưu bài lại và làm bài tập ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. transferable skills
2. precarious
3. burnout
4. a sense of fulfilment""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 23/12 – Lỗi sai: hoà hợp chủ ngữ – động từ ----------------
post("2026-12-23", "loi-chia-dong-tu-so-it-so-nhieu", "mistake", "lemon",
 "4 bẫy chia động từ số ít / số nhiều khiến bài Writing mất điểm",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="🧩",
       title="is hay are?\nLỗi **chia động từ**\nai cũng từng mắc",
       sub="4 bẫy hoà hợp chủ ngữ – động từ khiến bài Writing band 5 mất điểm oan.",
       tags=["Writing", "Speaking"]),
  dict(type="compare", heading="Chủ ngữ dài & **danh từ không đếm được**",
       rows=[
        dict(label="① Chủ ngữ dài: tìm danh từ CHÍNH",
             bad="The number of students in my class are increasing.",
             good="The number of students in my class **is** increasing.",
             note="Danh từ chính là “the number” → số ít. (A number of + N → are)"),
        dict(label="② Danh từ không đếm được → số ít",
             bad="The information on these websites are not always reliable.",
             good="The information on these websites **is** not always reliable.",
             note="information, advice, news, homework, equipment → is / has."),
       ]),
  dict(type="compare", heading="V-ing làm chủ ngữ & **everyone / each**",
       rows=[
        dict(label="③ V-ing làm chủ ngữ → số ít",
             bad="Doing exercise every day help people stay healthy.",
             good="Doing exercise every day **helps** people stay healthy.",
             note="Cả cụm “Doing exercise every day” là MỘT việc → helps."),
        dict(label="④ Everyone / each / every + N → số ít",
             bad="Everyone in my family love watching football.",
             good="Everyone in my family **loves** watching football.",
             note="everyone, everybody, each student, every child → V-s/es."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Chủ ngữ nào – động từ nào?",
       cols=["Chủ ngữ", "Động từ"],
       rows=[["The number of + N số nhiều", "số ít: is / has"],
             ["A number of + N số nhiều", "số nhiều: are / have"],
             ["Information, advice, news…", "số ít"],
             ["V-ing làm chủ ngữ", "số ít"],
             ["Everyone, each, every + N", "số ít"]],
       tip="Mẹo: che cụm giới từ (of…, in…, on…) để tìm chủ ngữ thật."),
 ],
 caption="""🧩 IS HAY ARE? 4 BẪY CHIA ĐỘNG TỪ AI CŨNG TỪNG MẮC

Chia sai động từ số ít / số nhiều là lỗi rất “band 5”: nhỏ nhưng lặp lại nhiều lần sẽ kéo điểm Grammatical Range & Accuracy xuống.

4 bẫy cần nhớ:
① Chủ ngữ dài → tìm danh từ CHÍNH: The number of students in my class IS increasing.
② Danh từ không đếm được → số ít: The information on these websites IS…
③ V-ing làm chủ ngữ → số ít: Doing exercise every day HELPS…
④ Everyone / each / every + N → số ít: Everyone in my family LOVES…

⚠️ Phân biệt: “The number of + N” → số ít, nhưng “A number of + N” (= nhiều) → số nhiều: A number of students ARE absent today.

💡 Mẹo tự kiểm tra: che cụm giới từ (of…, in…) đi, đọc lại chủ ngữ + động từ xem đã khớp chưa.

👉 Lưu bài lại và tự soát 3 bài Writing gần nhất của bạn nhé!""",
 comment="""💡 Thử sức nhanh: câu nào ĐÚNG?
a) The news are shocking.
b) Each of the students has a laptop.
c) Watching films help me relax.
→ Chỉ câu b đúng. Sửa: a) The news IS shocking. c) Watching films HELPS me relax.""",
 tags="#LoiSaiIELTS #IELTSWriting"),

# ---------------- T5 24/12 – Cụm từ: gia đình & các mối quan hệ ----------------
post("2026-12-24", "cum-tu-gia-dinh-moi-quan-he", "phrase", "grape",
 "6 cụm từ tự nhiên nói về gia đình và các mối quan hệ",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🤝",
       title="Nói về **gia đình**\nvà các mối quan hệ\nthật tự nhiên",
       sub="6 cụm từ người bản xứ hay dùng – hợp cho Speaking Part 1–2 mùa sum họp cuối năm.",
       tags=["Speaking Part 1 & 2", "Family"]),
  dict(type="vocab", heading="Khi mọi người **thân thiết**", items=[
       dict(w="take after", pos="(phr v)", vi="giống (bố, mẹ, ông bà…) về tính cách / ngoại hình",
            col=["take after my mother"],
            ex="I **take after** my dad – we're both quiet but stubborn."),
       dict(w="get on like a house on fire", pos="(idiom)", vi="hợp nhau ngay, rất thân",
            col=["get on like a house on fire with sb"],
            ex="My sister and her new roommate **get on like a house on fire**."),
       dict(w="be there for someone", pos="(phrase)", vi="luôn ở bên, sẵn sàng giúp đỡ ai",
            col=["always be there for me"],
            ex="My grandparents have always **been there for me** when I needed advice."),
  ]),
  dict(type="vocab", heading="Khi có **bất đồng** hoặc xa cách", items=[
       dict(w="fall out (with sb)", pos="(phr v)", vi="cãi nhau, giận nhau",
            col=["fall out with my brother", "fall out over sth"],
            ex="My cousin and I **fell out over** something silly, but it didn't last long."),
       dict(w="patch things up", pos="(phrase)", vi="làm lành",
            col=["patch things up with sb"],
            ex="We **patched things up** over a cup of hot chocolate on Christmas Eve."),
       dict(w="drift apart", pos="(phr v)", vi="dần xa cách",
            col=["drift apart over the years"],
            ex="Old friends can **drift apart** after they move to different cities."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="take after • fell out • patch things up • drift apart",
       qs=["People say I ______ my grandfather because we both love gardening.",
           "Linh and her sister ______ over who should use the laptop.",
           "It's never too late to call your old friend and ______.",
           "Without regular contact, even close friends can ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🤝 NÓI VỀ GIA ĐÌNH & CÁC MỐI QUAN HỆ – ĐỪNG CHỈ “WE ARE CLOSE”

Mùa Giáng sinh, cuối năm là lúc cả nhà quây quần – cũng là chủ đề rất hay gặp trong Speaking Part 1–2 (family, friends, a person you admire…).

Khi thân thiết:
• take after sb – giống ai đó (tính cách / ngoại hình)
• get on like a house on fire – hợp nhau ngay, rất thân
• be there for sb – luôn ở bên ai

Khi có bất đồng, xa cách:
• fall out (with sb / over sth) – cãi nhau, giận nhau
• patch things up – làm lành
• drift apart – dần xa cách

⚠️ Lưu ý: “look like” chỉ nói về ngoại hình. Muốn nói giống bố / mẹ cả về tính cách → dùng “take after”.

💡 Đây là cụm từ khẩu ngữ – rất hợp cho Speaking, không nên dùng trong Writing Task 2.

👉 Bạn giống bố hay mẹ hơn? Trả lời bằng 1 câu có “take after” dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. take after
2. fell out
3. patch things up
4. drift apart""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 25/12 – Tặng PDF ----------------
pdf_post("2026-12-25", "GAPFILL"),

# ---------------- T7 26/12 – Bài mẫu Writing Task 2: rác thải sinh hoạt ----------------
post("2026-12-26", "bai-mau-task2-rac-thai-sinh-hoat", "writing", "cream",
 "Bài mẫu Writing Task 2 Causes & Solutions: rác thải sinh hoạt tăng nhanh",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="♻️",
       title="Rác thải sinh hoạt\n**Causes & Solutions**\nviết thế nào?",
       sub="Đề tự soạn + dàn ý + đoạn thân bài mẫu, tô sẵn cụm từ dùng lại được.",
       tags=["Writing Task 2", "Environment"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__Households in many cities are producing more rubbish than ever before. What are the causes of this problem, and what measures could be taken to tackle it?__",
              "**Body 1 – Nguyên nhân:** mua sắm online, đồ dùng một lần → nhiều bao bì; thói quen “dùng rồi vứt”.",
              "**Body 2 – Giải pháp:** thu phí theo lượng rác thải; khuyến khích phân loại và tái sử dụng."]),
  dict(type="text", heading="Thân bài 1 – **Nguyên nhân**", fs=26, label="✍️ SAMPLE (Body 1)",
       paras=["**The main reason for this trend is** the rapid growth of online shopping. Every order, however small, **comes wrapped in** layers of plastic and cardboard, most of which are thrown away within minutes.",
              "**Another contributing factor is** our increasingly **throwaway culture**. Because many products are cheap and **designed to be replaced rather than repaired**, people tend to discard items that could still be used, **adding to the growing mountain of waste** sent to landfill every day."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Causes & Solutions",
       items=[
        dict(t="The main reason for this trend is …", d="mở đoạn nguyên nhân – thay cho “Firstly, because…”"),
        dict(t="Another contributing factor is …", d="nêu nguyên nhân thứ hai"),
        dict(t="a throwaway culture", d="lối sống “dùng rồi vứt”"),
        dict(t="be designed to be replaced rather than repaired", d="được làm ra để thay mới chứ không để sửa"),
        dict(t="add to the growing mountain of waste", d="làm “núi rác” ngày càng cao thêm"),
       ]),
 ],
 caption="""♻️ BÀI MẪU WRITING TASK 2: RÁC THẢI SINH HOẠT – CAUSES & SOLUTIONS

Đề (tự soạn): Households in many cities are producing more rubbish than ever before. What are the causes of this problem, and what measures could be taken to tackle it?

Dàn ý gọn:
• Body 1 – Nguyên nhân: mua sắm online (nhiều bao bì) + thói quen “dùng rồi vứt”
• Body 2 – Giải pháp: thu phí theo lượng rác + khuyến khích phân loại, tái sử dụng

Điểm hay của đoạn thân bài mẫu:
• Mỗi nguyên nhân đều có GIẢI THÍCH cụ thể (every order comes wrapped in layers of plastic…)
• Câu mở đoạn rõ ràng: The main reason for this trend is… / Another contributing factor is…
• Cụm từ đắt: a throwaway culture, designed to be replaced rather than repaired

⚠️ Lỗi hay gặp: chỉ liệt kê nguyên nhân mà không giải thích “vì sao dẫn đến nhiều rác” → Task Response khó vượt band 6.

👉 Thử viết câu chủ đề cho Body 2 (giải pháp) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý mở đầu Body 2:
“To tackle this problem, local authorities could introduce a ‘pay-as-you-throw’ scheme, under which households are charged according to the amount of rubbish they produce. This would give families a clear financial incentive to sort, reuse and recycle more.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 27/12 – Thử thách collocation ----------------
post("2026-12-27", "thu-thach-collocation-band-8", "quiz", "ink",
 "Thử thách 8 câu: chọn collocation Band 8 (Environment & Health)",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu collocation\n**Band 8**\nchọn đúng mấy câu?",
       sub="Từ nào cũng “nghe hợp lý” – nhưng chỉ một từ đi tự nhiên với cả cụm.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn từ **tự nhiên nhất**",
       qs=[dict(q="Governments must act now to ______ the effects of climate change.", opts=["mitigate", "soothe", "shrink"]),
           dict(q="A diet high in sugar can ______ the risk of diabetes.", opts=["lift", "raise", "grow"]),
           dict(q="Deforestation has caused ______ damage to local wildlife.", opts=["unfixable", "unrepairable", "irreparable"]),
           dict(q="Stress at work can ______ a toll on mental health.", opts=["take", "make", "put"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="Factories should be held ______ for the pollution they cause.", opts=["blamable", "accountable", "guilty"]),
           dict(q="Regular exercise can significantly ______ stress.", opts=["drop", "lower down", "alleviate"]),
           dict(q="The new law aims to ______ down on illegal logging.", opts=["crack", "break", "knock"]),
           dict(q="Air pollution has ______ effects on children's lungs.", opts=["hurtful", "detrimental", "painful"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="5 collocation đáng lưu",
       cols=["Từ", "Đi với"],
       rows=[["mitigate", "the effects / the impact of …"],
             ["raise", "the risk of … / awareness of …"],
             ["take a toll", "on health / on the environment"],
             ["crack down", "on crime / illegal logging"],
             ["detrimental", "effects / impact on …"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI NĂM: 8 CÂU COLLOCATION BAND 8

Ở band 7–8, giám khảo không chỉ chấm “từ khó” mà chấm từ ĐI ĐÚNG CỤM. “Lift the risk”, “unrepairable damage” nghe có vẻ hợp lý nhưng người bản xứ không nói vậy.

Luật chơi: mỗi câu chọn 1 đáp án A / B / C. Làm xong comment số câu bạn đúng nhé!

5 collocation đáng lưu:
• mitigate the effects / impact of … – giảm nhẹ tác động của …
• raise the risk of … – làm tăng nguy cơ …
• take a toll on health – gây tổn hại cho sức khoẻ
• crack down on … – trấn áp, xử lý mạnh tay …
• detrimental effects on … – tác động có hại đến …

💡 Mẹo: khi học một từ mới, hãy chép luôn cả “bạn đồng hành” của nó (động từ + danh từ, tính từ + danh từ). Đó là cách nhanh nhất để tăng điểm Lexical Resource.

👉 Lưu bài lại để ôn trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. A – mitigate the effects of
2. B – raise the risk of
3. C – irreparable damage
4. A – take a toll on
5. B – be held accountable for
6. C – alleviate stress
7. A – crack down on
8. B – detrimental effects on""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T2 28/12 – Ngữ pháp: V-ing hay to V ----------------
post("2026-12-28", "v-ing-hay-to-v", "grammar", "navy",
 "V-ing hay to V: 4 quy tắc dùng đúng trong Speaking & Writing",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔀",
       title="enjoy to read?\nhay **enjoy reading**?\nNhớ 1 lần là xong",
       sub="4 quy tắc V-ing / to V hay gặp nhất trong Speaking Part 1 và Writing.",
       tags=["Speaking Part 1", "Writing"]),
  dict(type="compare", pill="① SAU MỘT SỐ ĐỘNG TỪ  •  ② SAU GIỚI TỪ",
       heading="Khi nào **bắt buộc** dùng V-ing?",
       rows=[
        dict(label="① enjoy, avoid, mind, finish, keep + V-ing",
             bad="I enjoy to cook with my mum at weekends.",
             good="I enjoy **cooking** with my mum at weekends.",
             note="Nhóm động từ “thích, tránh, hoàn thành, tiếp tục” luôn đi với V-ing."),
        dict(label="② Sau giới từ (in, of, about, at, without…) → V-ing",
             bad="She is good at draw cartoons.",
             good="She is good at **drawing** cartoons.",
             note="Động từ đứng ngay sau giới từ luôn ở dạng V-ing."),
       ]),
  dict(type="compare", pill="③ TO V  •  ④ ĐỔI NGHĨA",
       heading="Khi nào dùng **to V**?",
       rows=[
        dict(label="③ want, plan, decide, hope, afford + to V",
             bad="My parents decided sending me to a boarding school.",
             good="My parents decided **to send** me to a boarding school.",
             note="Nhóm “dự định, quyết định, mong muốn” → to V."),
        dict(label="④ stop + V-ing ≠ stop + to V",
             bad="He stopped to smoke last year because of his health.",
             good="He stopped **smoking** last year because of his health.",
             note="stop + V-ing = bỏ hẳn; stop + to V = dừng lại để làm việc khác."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia động từ trong ngoặc",
       instr="V-ing hay to V?",
       qs=["I can't afford ______ (buy) a new laptop this year.",
           "Students should avoid ______ (stay) up late before an exam.",
           "My brother is thinking of ______ (become) a pilot.",
           "Please remember ______ (lock) the door when you leave."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔀 “ENJOY TO READ” HAY “ENJOY READING”? NHỚ 1 LẦN LÀ XONG

Đây là lỗi rất hay gặp ở Speaking Part 1 (hobbies, free time…) và cả Writing. Chỉ cần nhớ 4 quy tắc:

① enjoy, avoid, mind, finish, keep + V-ing
→ I enjoy cooking with my mum at weekends.
② Sau giới từ → V-ing
→ She is good at drawing cartoons.
③ want, plan, decide, hope, afford + to V
→ My parents decided to send me to a boarding school.
④ Một số động từ đổi nghĩa
→ stop smoking (bỏ hẳn) ≠ stop to smoke (dừng lại để hút thuốc)
→ remember to lock (nhớ để làm) ≠ remember locking (nhớ là đã làm)

⚠️ Bẫy: “look forward to”, “be used to” có “to” là GIỚI TỪ → theo sau là V-ing: I look forward to hearing from you.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé. Lưu bài để ôn lại!""",
 comment="""✅ ĐÁP ÁN
1. to buy (afford + to V)
2. staying (avoid + V-ing)
3. becoming (sau giới từ “of”)
4. to lock (remember + to V = nhớ để làm việc sắp tới)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T3 29/12 – Từ vựng: Environment ----------------
post("2026-12-29", "tu-vung-environment-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Environment Band 7: vấn đề, hậu quả, giải pháp",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🌍",
       title="Chủ đề **Environment**\n6 cụm từ Band 7\nngoài “pollution”",
       sub="Collocation + câu ví dụ Task 2 – nói được cả nguyên nhân, hậu quả lẫn giải pháp.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Vấn đề & **hậu quả**", items=[
       dict(w="deplete", pos="(v)", vi="làm cạn kiệt",
            col=["deplete natural resources", "deplete fish stocks"],
            ex="Overfishing has severely **depleted fish stocks** in many coastal areas."),
       dict(w="irreversible", pos="(adj)", vi="không thể đảo ngược",
            col=["irreversible damage"],
            ex="Once a forest is cleared, the damage to wildlife may be **irreversible**."),
       dict(w="biodiversity loss", pos="(n)", vi="sự suy giảm đa dạng sinh học",
            col=["a major driver of biodiversity loss"],
            ex="Urban expansion is **a major driver of biodiversity loss**."),
  ]),
  dict(type="vocab", heading="**Giải pháp**", items=[
       dict(w="curb", pos="(v)", vi="kiềm chế, hạn chế",
            col=["curb emissions", "curb plastic use"],
            ex="Stricter regulations are needed to **curb** carbon emissions from factories."),
       dict(w="make the switch to", pos="(phrase)", vi="chuyển hẳn sang",
            col=["make the switch to renewable energy"],
            ex="Many countries are gradually **making the switch to** solar and wind power."),
       dict(w="end up in landfill", pos="(phrase)", vi="cuối cùng bị chôn ở bãi rác",
            col=["end up in landfill / in the ocean"],
            ex="Most plastic packaging **ends up in landfill** or in the ocean."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="deplete • irreversible • curb • end up in landfill",
       qs=["Old phones often ______ instead of being recycled.",
           "Melting glaciers may cause ______ changes to the planet.",
           "Cities could ______ traffic pollution by charging drivers to enter the centre.",
           "If we keep cutting down trees, we will ______ our forests within decades."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🌍 CHỦ ĐỀ ENVIRONMENT: 6 CỤM TỪ BAND 7 NGOÀI “POLLUTION”

Environment là chủ đề “quốc dân” của Writing Task 2. Muốn bài viết nổi bật, bạn cần từ vựng cho cả 3 phần: vấn đề – hậu quả – giải pháp.

Vấn đề & hậu quả:
• deplete natural resources / fish stocks – làm cạn kiệt tài nguyên
• irreversible damage – thiệt hại không thể đảo ngược
• a major driver of biodiversity loss – nguyên nhân lớn gây suy giảm đa dạng sinh học

Giải pháp:
• curb emissions / plastic use – hạn chế khí thải / đồ nhựa
• make the switch to renewable energy – chuyển hẳn sang năng lượng tái tạo
• end up in landfill – cuối cùng bị chôn ở bãi rác

⚠️ Lỗi hay gặp: “destroy the environment” dùng cho mọi thứ. Hãy cụ thể hơn: deplete resources, cause irreversible damage, accelerate biodiversity loss.

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. end up in landfill
2. irreversible
3. curb
4. deplete""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 30/12 – Cách làm Reading Matching Information ----------------
post("2026-12-30", "reading-matching-information", "skill", "sky",
 "Reading Matching Information: 4 bước + bài luyện chủ đề Health",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🔎",
       title="Reading:\n**Matching Information**\nlàm sao cho nhanh?",
       sub="Dạng “Which paragraph contains…” – 4 bước + bài luyện ngắn chủ đề Health.",
       tags=["Reading", "Health"]),
  dict(type="list", pill="🧭 4 BƯỚC", heading="Làm theo thứ tự này",
       items=[
        dict(t="Gạch chân LOẠI THÔNG TIN cần tìm", d="an example, a reason, a comparison, a suggestion…"),
        dict(t="Đọc lướt từng đoạn, ghi 3–5 từ ý chính", d="ghi ngay bên lề để không phải đọc lại"),
        dict(t="Tìm ý được PARAPHRASE, đừng dò từ trùng", d="câu hỏi hiếm khi lặp nguyên văn từ trong bài"),
        dict(t="Câu dễ làm trước, câu khó để sau", d="câu hỏi KHÔNG theo thứ tự bài; thấy “NB” thì một đoạn có thể dùng nhiều lần"),
       ]),
  dict(type="text", heading="Luyện thử: đoạn văn ngắn", fs=26, label="📖 READING (tự viết)",
       paras=["**A** Sitting for long periods has become normal for office workers. Some researchers now call it “the new smoking”, although this comparison remains controversial.",
              "**B** In one study, employees who stood up for five minutes every hour reported less back pain after three months.",
              "**C** Experts therefore advise setting a timer as a reminder to move, especially for people who work from home."]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Which paragraph contains…",
       instr="Chọn A, B hoặc C. NB: một đoạn có thể dùng nhiều lần.",
       qs=["a practical tip for remote workers",
           "the findings of a piece of research",
           "a comparison that not everyone agrees with",
           "a health problem that became less serious"],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔎 READING MATCHING INFORMATION: LÀM SAO CHO NHANH?

Dạng “Which paragraph contains the following information?” khiến nhiều bạn mất thời gian vì phải đọc đi đọc lại cả bài. Thử 4 bước sau:

1️⃣ Gạch chân LOẠI THÔNG TIN cần tìm: an example, a reason, a comparison, a suggestion…
2️⃣ Đọc lướt từng đoạn, ghi 3–5 từ ý chính bên lề
3️⃣ Tìm ý được PARAPHRASE, đừng dò từ trùng
4️⃣ Câu dễ làm trước, câu khó để sau

⚠️ Bẫy lớn nhất: câu hỏi KHÔNG theo thứ tự đoạn văn. Ngoài ra, nếu đề có dòng “NB You may use any letter more than once” thì một đoạn có thể là đáp án của nhiều câu.

💡 Ví dụ paraphrase trong bài luyện: “remote workers” = “people who work from home”, “not everyone agrees” = “remains controversial”.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. C (remote workers = people who work from home)
2. B (findings of research = in one study, … reported)
3. A (not everyone agrees = remains controversial)
4. B (became less serious = less back pain)""",
 tags="#IELTSReading #MeoIELTS"),

# ---------------- T5 31/12 – Bài mẫu Speaking Part 1: Exercise ----------------
post("2026-12-31", "speaking-part1-exercise", "speaking", "grape",
 "Bài mẫu Speaking Part 1: Exercise & Fitness",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🏃",
       title="Part 1:\n**Exercise & Fitness**\ntrả lời tự nhiên",
       sub="4 câu hỏi Part 1 hay gặp + câu trả lời mẫu Band 7, tô sẵn cụm từ đáng học.",
       tags=["Speaking Part 1", "Health"]),
  dict(type="text", heading="Câu 1–2", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Do you do any exercise?__",
              "Yes, I try to. I'm not really a gym person, but I **go jogging** around the lake near my house three times a week. It really **clears my head** after a long day at school.",
              "__Q: Did you do a lot of sport when you were a child?__",
              "Not really. I spent most of my free time indoors, to be honest. I only **got into** badminton at about fourteen, when my best friend **dragged me along** to her club."]),
  dict(type="text", heading="Câu 3–4", fs=26, label="🎙️ SAMPLE ANSWERS",
       paras=["__Q: Do you think people today exercise enough?__",
              "Probably not. Most of us **lead quite sedentary lives** – we sit in class or at a desk all day. People know exercise matters, but they **struggle to find the time**.",
              "__Q: What would encourage you to exercise more?__",
              "Having a workout partner, definitely. When someone's waiting for me, I can't **make excuses**, so I find it much easier to **stay motivated**."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho chủ đề Health & Sport",
       items=[
        dict(t="clear my head", d="giúp đầu óc thư thái, tỉnh táo"),
        dict(t="get into (a sport / hobby)", d="bắt đầu thích, bắt đầu chơi (môn gì)"),
        dict(t="drag sb along (to …)", d="lôi kéo ai đi cùng"),
        dict(t="lead a sedentary life", d="sống ít vận động"),
        dict(t="make excuses / stay motivated", d="viện cớ / giữ được động lực"),
       ]),
 ],
 caption="""🏃 BÀI MẪU SPEAKING PART 1: EXERCISE & FITNESS

Năm mới, “tập thể dục đều hơn” chắc chắn nằm trong danh sách mục tiêu của nhiều bạn 😄 Và Exercise / Sport cũng là chủ đề Part 1 rất hay gặp.

4 câu hỏi mẫu:
• Do you do any exercise?
• Did you do a lot of sport when you were a child?
• Do you think people today exercise enough?
• What would encourage you to exercise more?

Công thức trả lời Part 1 tự nhiên: trả lời thẳng (Yes, I try to / Not really) → 1 chi tiết cụ thể → 1 lý do hoặc cảm xúc. 2–3 câu là đủ.

Cụm từ đáng “mượn”: clear my head • get into badminton • drag sb along • lead a sedentary life • struggle to find the time • stay motivated

⚠️ Lỗi hay gặp: “I usually play exercise.” → nói “do exercise”, “go jogging”, “play badminton”.

👉 Bạn có tập thể dục không? Trả lời câu 1 bằng 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""💡 Gợi ý luyện tập: trả lời câu “Do you prefer exercising alone or with others?” và dùng ít nhất 2 cụm trong bài (ví dụ: stay motivated, make excuses, drag sb along).""",
 tags="#IELTSSpeaking #SpeakingPart1"),

# ---------------- T6 01/01 – Tặng PDF ----------------
pdf_post("2027-01-01", "LINE"),

# ---------------- T7 02/01 – Bài mẫu Task 1 Line graph ----------------
post("2027-01-02", "task1-line-gio-tap-the-thao", "task1", "sky",
 "Bài mẫu Writing Task 1 Line graph: số giờ chơi thể thao của 3 nhóm tuổi",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="📈",
       title="Line graph:\n**Giờ tập thể thao**\ncủa 3 nhóm tuổi",
       sub="Biểu đồ minh hoạ + bài mẫu dễ hiểu + cụm từ mô tả xu hướng cơ bản.",
       tags=["Writing Task 1", "Line graph"]),
  dict(type="chart", heading="Đề bài", kind="line",
       title="Average hours of sport per week by age group, 2000–2025",
       labels=["2000", "2005", "2010", "2015", "2020", "2025"],
       series=[dict(name="Teenagers", vals=[6, 5.5, 5, 4.5, 4, 3.5]),
               dict(name="Adults", vals=[2, 2, 2.5, 3, 3.5, 4]),
               dict(name="Over 60s", vals=[1, 1.5, 2, 2, 2.5, 3])],
       unit="h", max=8, source="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo"),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, teenagers spent less and less time on sport over the period, **while** the figures for adults and people over 60 **went up**.",
              "In 2000, teenagers did around 6 hours of sport per week, **far more than** adults (2 hours) and the over-60s (1 hour). **However**, this figure **fell steadily** to just 3.5 hours in 2025, **slightly lower than** the figure for adults."]),
  dict(type="list", pill="📌 CỤM TỪ CƠ BẢN", heading="Dùng lại cho mọi line graph",
       items=[
        dict(t="spend less and less time on …", d="dành ngày càng ít thời gian cho …"),
        dict(t="go up / fall steadily", d="tăng lên / giảm đều"),
        dict(t="far more than …", d="nhiều hơn hẳn …"),
        dict(t="fall TO 3.5 hours ≠ fall BY 3.5 hours", d="to = giảm còn; by = giảm đi một lượng"),
        dict(t="slightly lower than the figure for …", d="thấp hơn một chút so với số liệu của …"),
       ]),
 ],
 caption="""📈 BÀI MẪU WRITING TASK 1 – LINE GRAPH: GIỜ TẬP THỂ THAO CỦA 3 NHÓM TUỔI

Đề: Biểu đồ đường thể hiện số giờ chơi thể thao trung bình mỗi tuần của thanh thiếu niên, người trưởng thành và người trên 60 tuổi từ 2000 đến 2025. (Số liệu minh hoạ)

Cách viết overview: chỉ nêu XU HƯỚNG CHUNG, không đưa số liệu.
→ Teenagers giảm dần; adults và over 60s đều tăng.

Body 1: chọn nhóm nổi bật nhất (teenagers), nêu điểm đầu – điểm cuối và so sánh với nhóm khác.

⚠️ Lỗi hay gặp: nhầm “fall to” và “fall by”.
• fell TO 3.5 hours = giảm còn 3,5 giờ
• fell BY 2.5 hours = giảm đi 2,5 giờ

Cụm từ dùng lại được:
• spend less and less time on …
• go up / fall steadily
• far more than …
• slightly lower than the figure for …

👉 Thử viết Body 2 (Adults và Over 60s) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“By contrast, adults spent more time on sport, with the figure doubling from 2 to 4 hours a week. Similarly, the figure for people over 60 tripled, rising from 1 hour to 3 hours by 2025.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 03/01 – Thử thách paraphrase Education ----------------
post("2027-01-03", "thu-thach-paraphrase-education", "quiz", "ink",
 "Thử thách 8 câu: chọn paraphrase đúng chủ đề Education",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu paraphrase\nchủ đề **Education**\nbạn đúng mấy câu?",
       sub="Chọn cách diễn đạt GIỮ NGUYÊN NGHĨA – kỹ năng cần cho cả Reading lẫn Writing.",
       tags=["Reading", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Chọn cách nói **cùng nghĩa**",
       qs=[dict(q="students who leave school early", opts=["early school leavers", "school leavers", "former students"]),
           dict(q="compulsory subjects", opts=["optional subjects", "mandatory subjects", "popular subjects"]),
           dict(q="tuition fees", opts=["the cost of tutors", "the cost of studying", "school uniforms"]),
           dict(q="learn by doing", opts=["learn through practice", "learn by heart", "learn from books"])]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=[dict(q="a large proportion of students", opts=["a big amount of students", "a significant share of students", "a large size of students"]),
           dict(q="improve students' results", opts=["rise academic performance", "raise up results", "boost academic performance"]),
           dict(q="teachers with years of experience", opts=["seasoned teachers", "aged teachers", "elderly teachers"]),
           dict(q="go to university", opts=["follow high education", "pursue higher education", "take higher school"])],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 PARAPHRASE NHANH", heading="5 cặp hay gặp trong đề",
       cols=["Cách nói thường", "Paraphrase"],
       rows=[["compulsory", "mandatory / obligatory"],
             ["a large proportion of", "a significant share of"],
             ["improve results", "boost academic performance"],
             ["experienced teachers", "seasoned teachers"],
             ["go to university", "pursue higher education"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU PARAPHRASE CHỦ ĐỀ EDUCATION

Paraphrase là kỹ năng “2 trong 1”:
• Reading: đáp án gần như luôn được diễn đạt lại, không lặp nguyên từ trong câu hỏi
• Writing: mở bài và overview cần viết lại đề bằng từ của mình

Luật chơi: chọn cách diễn đạt GIỮ NGUYÊN NGHĨA (A / B / C), rồi comment số câu bạn làm đúng nhé!

5 cặp paraphrase hay gặp:
• compulsory → mandatory
• a large proportion of → a significant share of
• improve results → boost academic performance
• experienced teachers → seasoned teachers
• go to university → pursue higher education

⚠️ Bẫy: “school leavers” KHÔNG có nghĩa là học sinh bỏ học – đó là người vừa học xong phổ thông. Bỏ học sớm là “early school leavers” hoặc “dropouts”.

👉 Lưu bài lại để ôn khi luyện Reading!""",
 comment="""✅ ĐÁP ÁN
1. A – early school leavers
2. B – mandatory subjects
3. B – the cost of studying
4. A – learn through practice
5. B – a significant share of students
6. C – boost academic performance
7. A – seasoned teachers
8. B – pursue higher education""",
 tags="#IELTSReading #TuVungIELTS"),

# ---------------- T2 04/01 – Ngữ pháp: câu điều kiện loại 1–2 trong Task 2 ----------------
post("2027-01-04", "cau-dieu-kien-loai-1-2-task-2", "grammar", "navy",
 "Câu điều kiện loại 1 và 2 trong Writing Task 2: dùng đúng, tránh lỗi would",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔮",
       title="If… trong Task 2:\n**Loại 1 hay loại 2?**\nchọn sai là lạc ý",
       sub="Dùng câu điều kiện đúng để đưa giải pháp và giả định thuyết phục hơn.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="compare", pill="① LOẠI 1 – THỰC TẾ  •  ② LOẠI 2 – GIẢ ĐỊNH",
       heading="Khả năng **thật** hay **giả định**?",
       rows=[
        dict(label="① Loại 1: If + hiện tại đơn, will / can + V",
             bad="If schools will offer more practical courses, students are better prepared for work.",
             good="If schools **offer** more practical courses, students **will be** better prepared for work.",
             note="Mệnh đề If KHÔNG dùng “will”."),
        dict(label="② Loại 2: If + quá khứ đơn, would + V",
             bad="If every family recycles its waste, cities would be much cleaner.",
             good="If every family **recycled** its waste, cities **would be** much cleaner.",
             note="Giả định khó xảy ra ở hiện tại; dùng “were” cho mọi ngôi: If I were…"),
       ]),
  dict(type="compare", pill="③ AS LONG AS  •  ④ LỖI “WOULD”",
       heading="Hai lỗi **band 6** vẫn hay gặp",
       rows=[
        dict(label="③ As long as / Provided that = miễn là",
             bad="Online learning is effective as long as students will stay focused.",
             good="Online learning is effective **as long as** students **stay** focused.",
             note="Giống mệnh đề If: KHÔNG dùng “will” sau as long as / provided that."),
        dict(label="④ “would” chỉ ở mệnh đề chính",
             bad="If students would have more free time, they would be less stressed.",
             good="If students **had** more free time, they **would be** less stressed.",
             note="Mệnh đề If loại 2 dùng quá khứ đơn, không dùng would."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia động từ trong ngoặc",
       instr="Chú ý: mệnh đề chính đang dùng will hay would?",
       qs=["If cities ______ (plant) more trees, the air will be cleaner.",
           "If I ______ (be) the Minister of Education, I would reduce homework.",
           "Companies will attract young talent as long as they ______ (offer) clear career paths.",
           "If people ______ (not use) cars so often, there would be less pollution."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔮 “IF…” TRONG TASK 2: LOẠI 1 HAY LOẠI 2? CHỌN SAI LÀ LẠC Ý

Câu điều kiện là công cụ tuyệt vời để đưa giải pháp và nêu hệ quả trong Task 2. Nhưng chọn sai loại thì ý nghĩa thay đổi hẳn:

① Loại 1 – giải pháp THỰC TẾ, có thể xảy ra:
If schools offer more practical courses, students will be better prepared for work.
② Loại 2 – GIẢ ĐỊNH, khó xảy ra ở hiện tại:
If every family recycled its waste, cities would be much cleaner.
③ As long as / Provided that = miễn là (không dùng will phía sau)
④ “would” chỉ nằm ở mệnh đề chính, KHÔNG nằm ở mệnh đề If

⚠️ Lỗi hay gặp nhất: “If the government will invest…” → “If the government invests…”

💡 Mẹo Task 2: đề xuất giải pháp mà bạn tin là khả thi → loại 1; tưởng tượng một tình huống lý tưởng → loại 2.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. plant (loại 1)
2. were (loại 2 – dùng “were” cho mọi ngôi)
3. offer (as long as + hiện tại đơn)
4. didn't use (loại 2)""",
 tags="#NguPhapIELTS #WritingTask2"),

# ---------------- T3 05/01 – Từ vựng: Education ----------------
post("2027-01-05", "tu-vung-education-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Education Band 7 ngoài “study hard”",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="🎓",
       title="Chủ đề **Education**\n6 cụm từ Band 7\nngoài “study hard”",
       sub="Từ vựng học đường dùng được cho Task 2 và Speaking Part 3 – có ví dụ cụ thể.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Học thế nào cho **hiệu quả**", items=[
       dict(w="foster", pos="(v)", vi="nuôi dưỡng, thúc đẩy (một phẩm chất)",
            col=["foster creativity", "foster critical thinking"],
            ex="Project-based learning can **foster creativity** and teamwork."),
       dict(w="a well-rounded education", pos="(n)", vi="nền giáo dục toàn diện",
            col=["receive a well-rounded education"],
            ex="Art and sport are essential parts of **a well-rounded education**."),
       dict(w="extracurricular activities", pos="(n)", vi="hoạt động ngoại khoá",
            col=["take part in extracurricular activities"],
            ex="Students who **take part in extracurricular activities** often have stronger social skills."),
  ]),
  dict(type="vocab", heading="Áp lực & **hệ quả**", items=[
       dict(w="academic pressure", pos="(n)", vi="áp lực học tập",
            col=["intense academic pressure"],
            ex="**Intense academic pressure** can leave teenagers anxious and exhausted."),
       dict(w="spoon-feed", pos="(v)", vi="“mớm” sẵn kiến thức, dạy thụ động",
            col=["spoon-feed students"],
            ex="Teachers who **spoon-feed** students may discourage them from thinking for themselves."),
       dict(w="fall behind", pos="(phr v)", vi="bị tụt lại phía sau",
            col=["fall behind classmates", "fall behind with schoolwork"],
            ex="Students who miss lessons regularly tend to **fall behind** their classmates."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="foster • well-rounded • spoon-feed • fall behind",
       qs=["A ______ education includes music, sport and life skills, not just exams.",
           "Debating clubs can ______ critical thinking and confidence.",
           "If you skip too many lessons, you will ______.",
           "Good teachers guide students rather than simply ______ them."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🎓 CHỦ ĐỀ EDUCATION: 6 CỤM TỪ BAND 7 NGOÀI “STUDY HARD”

Education là chủ đề gần gũi nhất với học sinh, sinh viên – nhưng cũng dễ “nhàm” nhất nếu chỉ dùng study hard, good students, important subjects.

Học thế nào cho hiệu quả:
• foster creativity / critical thinking – nuôi dưỡng sự sáng tạo / tư duy phản biện
• a well-rounded education – nền giáo dục toàn diện
• take part in extracurricular activities – tham gia hoạt động ngoại khoá

Áp lực & hệ quả:
• intense academic pressure – áp lực học tập nặng nề
• spoon-feed students – “mớm” kiến thức cho học sinh
• fall behind (classmates) – bị tụt lại phía sau

💡 Mẹo: “spoon-feed” rất hợp để bàn về lối học thuộc lòng trong Task 2: “Students who are spoon-fed answers rarely learn to think independently.”

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. well-rounded
2. foster
3. fall behind
4. spoon-feed""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 06/01 – Nâng band câu: Health ----------------
post("2027-01-06", "nang-band-cau-suc-khoe", "upgrade", "cream",
 "Một ý – ba band: nâng câu Task 2 chủ đề Health từ 6.5 lên 8",
 [
  dict(type="cover", pal="sunset", pill="NÂNG BAND TỪNG CÂU", emoji="🥗",
       title="Cùng một ý\nBand 6.5 → **Band 8**\nkhác nhau ở đâu?",
       sub="Chủ đề Health – Writing Task 2. Từ “đúng” đến “sắc” chỉ cách nhau vài lựa chọn.",
       tags=["Writing Task 2", "Health"]),
  dict(type="ladder", heading="Ý 1: Đồ ăn nhanh gây **béo phì**",
       steps=[
        dict(band="6.5", text="Eating too much fast food can lead to obesity, especially among children.", why="đúng, rõ – nhưng ý quen thuộc"),
        dict(band="7.0", text="A diet heavily reliant on fast food is a major contributor to childhood obesity.", why="cụm danh từ + collocation chính xác"),
        dict(band="8.0", text="The **ready availability of** cheap, calorie-dense fast food **goes a long way towards explaining** the rise in childhood obesity.", why="nêu cơ chế (rẻ, nhiều calo, dễ mua) + cụm học thuật tự nhiên"),
       ]),
  dict(type="ladder", heading="Ý 2: Nên **đánh thuế** đồ uống có đường",
       steps=[
        dict(band="6.5", text="The government should tax sugary drinks so that people buy fewer of them.", why="đúng, nhưng chỉ nêu giải pháp"),
        dict(band="7.0", text="Imposing a tax on sugary drinks would discourage people from consuming them.", why="impose a tax on + discourage sb from"),
        dict(band="8.0", text="**Were governments to** tax sugary drinks, consumption **would likely fall**, **while the revenue could be channelled into** public health campaigns.", why="đảo ngữ điều kiện + hedging + lợi ích kép"),
       ]),
  dict(type="list", pill="📌 RÚT RA", heading="3 bước từ 6.5 lên 8",
       items=[
        dict(t="Nêu CƠ CHẾ, không chỉ nêu kết quả", d="cheap, calorie-dense → vì sao đồ ăn nhanh gây béo phì"),
        dict(t="Khẳng định có chừng mực (hedging)", d="would likely fall / goes a long way towards explaining"),
        dict(t="Một câu – hai lợi ích", d="…, while the revenue could be channelled into …"),
        dict(t="Thử: nâng câu “Young people sleep too little because of their phones.”", d="Comment câu của bạn – thầy sẽ góp ý!"),
       ]),
 ],
 caption="""🥗 TỪ BAND 6.5 LÊN 8: KHÁC NHAU Ở ĐÂU?

Ở band 6.5, câu của bạn đã đúng và rõ. Để lên 7.5–8, giám khảo cần thấy lập luận SẮC hơn, không phải từ khó hơn.

3 điểm khác biệt:

1️⃣ Nêu cơ chế, không chỉ nêu kết quả
“fast food can lead to obesity” → “the ready availability of cheap, calorie-dense fast food goes a long way towards explaining…”

2️⃣ Khẳng định có chừng mực (hedging)
would likely fall / goes a long way towards explaining – thay vì khẳng định tuyệt đối

3️⃣ Một câu – hai lợi ích
“…, while the revenue could be channelled into public health campaigns.”

⚠️ Đừng nhồi đảo ngữ vào mọi câu. Một câu “Were governments to…” trong cả bài là đủ ấn tượng.

✍️ Thử thách: nâng câu “Young people sleep too little because of their phones.” lên Band 8 và comment bên dưới. Thầy sẽ chọn vài câu để góp ý nhé!""",
 comment="""💡 Gợi ý một câu Band 8:
“The habit of scrolling through social media late at night is largely to blame for the chronic lack of sleep among young people, which may in turn undermine their concentration at school.”
→ Cơ chế (scrolling late at night) + hedging (largely, may) + hệ quả (undermine their concentration).""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- T5 07/01 – Cụm từ: sống xanh hằng ngày ----------------
post("2027-01-07", "cum-tu-song-xanh-hang-ngay", "phrase", "grape",
 "6 cụm từ đơn giản nói về thói quen sống xanh cho Speaking",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="🌿",
       title="Nói về **sống xanh**\nbằng tiếng Anh\nđơn giản, đúng",
       sub="6 cụm từ dễ dùng khi kể về thói quen bảo vệ môi trường trong Speaking Part 1.",
       tags=["Speaking Part 1", "Environment"]),
  dict(type="vocab", heading="Thói quen **hằng ngày**", items=[
       dict(w="cut down on", pos="(phr v)", vi="giảm bớt (lượng dùng)",
            col=["cut down on plastic", "cut down on waste"],
            ex="I'm trying to **cut down on** plastic bags, so I always carry a cloth one."),
       dict(w="turn off", pos="(phr v)", vi="tắt (đèn, quạt, vòi nước…)",
            col=["turn off the lights", "turn off the tap"],
            ex="My mum always reminds us to **turn off** the lights when we leave a room."),
       dict(w="sort the rubbish", pos="(phrase)", vi="phân loại rác",
            col=["sort the rubbish into …"],
            ex="In my building, we **sort the rubbish** into paper, plastic and food waste."),
  ]),
  dict(type="vocab", heading="Mua sắm & **đồ dùng**", items=[
       dict(w="reusable", pos="(adj)", vi="dùng lại được",
            col=["a reusable water bottle", "reusable bags"],
            ex="I take **a reusable water bottle** to school every day."),
       dict(w="second-hand", pos="(adj)", vi="cũ, đã qua sử dụng",
            col=["second-hand clothes", "buy second-hand"],
            ex="My sister often **buys second-hand clothes** online."),
       dict(w="go green", pos="(phrase)", vi="sống xanh, chuyển sang thân thiện với môi trường",
            col=["go green at home / at school"],
            ex="Our school has decided to **go green** by banning plastic cups."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="cut down on • sort the rubbish • reusable • second-hand",
       qs=["I bought a ______ bike because a new one was too expensive.",
           "We should all ______ single-use cups and straws.",
           "Please bring a ______ bag when you go shopping.",
           "Every evening, my dad helps us ______ before taking it out."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🌿 NÓI VỀ “SỐNG XANH” BẰNG TIẾNG ANH – ĐƠN GIẢN MÀ ĐÚNG

Speaking Part 1 hay hỏi: “Do you do anything to protect the environment?”, “Do you recycle?”. Nhiều bạn chỉ trả lời được “I protect the environment” rồi… im lặng.

6 cụm từ giúp bạn kể cụ thể:
• cut down on plastic / waste – giảm bớt đồ nhựa, rác thải
• turn off the lights / the tap – tắt đèn, khoá vòi nước
• sort the rubbish – phân loại rác
• a reusable water bottle / reusable bags – bình nước, túi dùng lại được
• second-hand clothes / buy second-hand – quần áo cũ, mua đồ cũ
• go green – sống xanh

⚠️ Lỗi hay gặp: “I classify the garbage.” → nói tự nhiên là “I sort the rubbish.” (Anh – Anh) hoặc “I sort the trash.” (Anh – Mỹ).

💡 Mẹo Part 1: trả lời + 1 ví dụ cụ thể từ cuộc sống của bạn. “Yes, I try to. For example, I always carry a reusable water bottle.”

👉 Bạn đang “sống xanh” bằng cách nào? Kể 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. second-hand
2. cut down on
3. reusable
4. sort the rubbish""",
 tags="#IELTSSpeaking #TuVungIELTS"),

# ---------------- T6 08/01 – Tặng PDF ----------------
pdf_post("2027-01-08", "CHOICE"),

# ---------------- T7 09/01 – Bài mẫu Writing Task 2: làm việc tại nhà ----------------
post("2027-01-09", "bai-mau-task2-lam-viec-tai-nha", "writing", "cream",
 "Bài mẫu Writing Task 2 Advantages/Disadvantages: làm việc tại nhà",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🏠",
       title="Làm việc tại nhà:\n**lợi nhiều hơn hại?**\nbài mẫu Task 2",
       sub="Dạng “Do the advantages outweigh…” – đề tự soạn, dàn ý và đoạn thân bài mẫu.",
       tags=["Writing Task 2", "Work"]),
  dict(type="text", heading="Đề bài & dàn ý", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__More and more companies now allow employees to work from home. Do the advantages of this trend outweigh the disadvantages?__",
              "**Quan điểm:** lợi > hại (nêu rõ ngay ở mở bài).",
              "**Body 1 – Hạn chế:** dễ bị cô lập; khó tách bạch công việc và đời sống.",
              "**Body 2 – Lợi ích (mạnh hơn):** bỏ được thời gian đi lại; chủ động lịch làm việc."]),
  dict(type="text", heading="Thân bài 2 – **Lợi ích**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**Nevertheless**, I believe these drawbacks are **outweighed by** the benefits. **First and foremost**, remote work **eliminates the daily commute**, which can **eat up** two hours a day in big cities like Ho Chi Minh City.",
              "**More importantly**, it gives employees **greater control over their schedules**. A parent working from home, for instance, can take their children to school and still **meet deadlines**, something that **a rigid nine-to-five office job** rarely allows."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Advantages/Disadvantages",
       items=[
        dict(t="These drawbacks are outweighed by the benefits.", d="hạn chế không bằng lợi ích – câu chuyển ý sang quan điểm"),
        dict(t="eliminate the daily commute", d="bỏ được việc đi lại hằng ngày"),
        dict(t="eat up (two hours a day)", d="ngốn mất (thời gian)"),
        dict(t="have greater control over one's schedule", d="chủ động hơn về lịch làm việc"),
        dict(t="a rigid nine-to-five job", d="công việc giờ hành chính cứng nhắc"),
       ]),
 ],
 caption="""🏠 BÀI MẪU WRITING TASK 2: LÀM VIỆC TẠI NHÀ – LỢI NHIỀU HƠN HẠI?

Đề (tự soạn): More and more companies now allow employees to work from home. Do the advantages of this trend outweigh the disadvantages?

Cách xử lý dạng “Do the advantages outweigh the disadvantages?”:
• Mở bài: nêu RÕ quan điểm (lợi > hại hoặc ngược lại)
• Body 1: mặt yếu hơn (hạn chế: cô lập, khó tách công việc – đời sống)
• Body 2: mặt mạnh hơn (lợi ích: không phải đi lại, chủ động lịch làm việc)
• Kết bài: nhắc lại quan điểm

Điểm hay của đoạn mẫu:
• Câu chuyển ý thể hiện quan điểm: “I believe these drawbacks are outweighed by the benefits.”
• Ví dụ cụ thể: một phụ huynh vừa đưa con đi học vừa kịp deadline
• Cụm từ đắt: eliminate the daily commute, eat up two hours a day, a rigid nine-to-five job

⚠️ Lỗi hay gặp: viết hai thân bài dài bằng nhau rồi kết luận “both have advantages and disadvantages” → không trả lời câu hỏi, Task Response bị giới hạn.

👉 Thử viết câu chủ đề cho Body 1 (hạn chế) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“Admittedly, working from home can leave employees feeling isolated, as they miss out on the informal conversations that build team spirit. It can also blur the line between work and personal life.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 10/01 – Thử thách sửa lỗi collocation Work ----------------
post("2027-01-10", "thu-thach-sua-loi-collocation-work", "quiz", "ink",
 "Thử thách 8 câu: sửa lỗi collocation chủ đề Work",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="8 câu – 8 lỗi\n**collocation**\nchủ đề Work",
       sub="Mỗi câu có 1 từ “nghe hợp lý” nhưng người bản xứ không nói vậy. Bạn sửa được mấy câu?",
       tags=["Speaking", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Mỗi câu có **1 lỗi** dùng từ",
       qs=["She made a lot of overtime last month to save money.",
           "Many graduates find it hard to get a work after university.",
           "Working long hours can make stress for employees.",
           "My cousin runs a small shop and makes a lot of benefits."]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["Many young people dream of doing their own business.",
           "Teachers have to make a lot of paperwork every day.",
           "She has a big experience in marketing.",
           "He was fired because he often did mistakes in reports."],
       cta="Comment số câu bạn sửa đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 GHI NHỚ", heading="Đừng nói ❌ – hãy nói ✅",
       cols=["❌ Đừng nói", "✅ Hãy nói"],
       rows=[["make overtime", "do / work overtime"],
             ["get a work", "get a job"],
             ["make benefits", "make a profit"],
             ["do your own business", "start / run your own business"],
             ["do mistakes", "make mistakes"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 LỖI COLLOCATION CHỦ ĐỀ WORK

Dịch từng từ từ tiếng Việt sang tiếng Anh là nguyên nhân số 1 gây lỗi collocation: “làm thêm giờ” → “make overtime”, “có lợi nhuận” → “make benefits”…

Luật chơi: mỗi câu có đúng 1 từ dùng sai. Sửa xong, comment số câu bạn làm đúng nhé!

Ghi nhớ nhanh:
• do / work overtime (không “make”)
• get a job – “work” là danh từ không đếm được, không dùng “a work”
• make a profit (không “make benefits”)
• start / run your own business
• do paperwork, make mistakes
• cause stress, have a lot of experience

💡 Mẹo: tra từ điển collocation (ví dụ Oxford Collocations Dictionary) mỗi khi không chắc động từ nào đi với danh từ đó.

👉 Lưu bài lại để ôn trước khi luyện Speaking Part 1 chủ đề Work!""",
 comment="""✅ ĐÁP ÁN
1. made → did / worked (overtime)
2. a work → a job
3. make stress → cause stress
4. benefits → profit (make a lot of profit / make a good profit)
5. doing → starting / running (their own business)
6. make → do (paperwork)
7. a big experience → a lot of experience
8. did mistakes → made mistakes""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T2 11/01 – Ngữ pháp: điều kiện hỗn hợp ----------------
post("2027-01-11", "cau-dieu-kien-hon-hop", "grammar", "navy",
 "Câu điều kiện hỗn hợp: nối quá khứ với hiện tại cho Speaking & Task 2",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="🔁",
       title="If I had studied…,\nI **would be**…\nđiều kiện hỗn hợp",
       sub="Nối quá khứ với hiện tại trong một câu – điểm cộng cho Speaking & Task 2.",
       tags=["Speaking Part 3", "Writing Task 2"]),
  dict(type="compare", pill="① QUÁ KHỨ → KẾT QUẢ HIỆN TẠI",
       heading="Việc **đã xảy ra** để lại kết quả **bây giờ**",
       rows=[
        dict(label="If + had V3, would + V (bây giờ)",
             bad="If I had chosen engineering, I would have been happier now.",
             good="If I had chosen engineering, I **would be** happier now.",
             note="Có “now / today” → vế chính dùng would + V, không dùng would have V3."),
        dict(label="Ví dụ chủ đề Family",
             bad="If my parents didn't support me back then, I wouldn't be a teacher today.",
             good="If my parents **hadn't supported** me back then, I **wouldn't be** a teacher today.",
             note="“back then” là quá khứ → vế If phải là had V3."),
       ]),
  dict(type="compare", pill="② ĐẶC ĐIỂM HIỆN TẠI → VIỆC ĐÃ QUA",
       heading="Điều **luôn đúng** giải thích việc **đã qua**",
       rows=[
        dict(label="If + V2 / were, would have V3",
             bad="If I am more confident, I would have applied for that job.",
             good="If I **were** more confident, I **would have applied** for that job.",
             note="Vế If: tính cách / hoàn cảnh hiện tại; vế chính: việc đã không xảy ra."),
        dict(label="Ví dụ chủ đề Environment",
             bad="If people care more about nature, the river wouldn't have become so polluted.",
             good="If people **cared** more about nature, the river **wouldn't have become** so polluted.",
             note="Một câu hỗn hợp ở phần ví dụ hoặc kết bài là đủ gây ấn tượng."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia động từ trong ngoặc",
       instr="Xác định: vế nào nói về quá khứ, vế nào nói về hiện tại?",
       qs=["If she ______ (take) that job in Singapore, she would be living abroad now.",
           "If he ______ (be) more organised, he wouldn't have missed the deadline.",
           "If I had exercised more as a teenager, I ______ (be) fitter today.",
           "If our town ______ (not have) such strict rules, the forest would have disappeared years ago."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""🔁 CÂU ĐIỀU KIỆN HỖN HỢP – NỐI QUÁ KHỨ VỚI HIỆN TẠI

Ở band 7+, giám khảo muốn thấy bạn dùng linh hoạt nhiều cấu trúc phức. Câu điều kiện hỗn hợp là lựa chọn rất tự nhiên, đặc biệt khi nói về lựa chọn, tiếc nuối hay nguyên nhân – kết quả.

2 kiểu cần nhớ:
① Quá khứ → kết quả hiện tại: If + had V3, would + V
→ If my parents hadn't supported me back then, I wouldn't be a teacher today.
② Đặc điểm hiện tại → việc đã qua: If + V2 / were, would have V3
→ If I were more confident, I would have applied for that job.

⚠️ Lỗi tinh tế: “If I had chosen engineering, I would have been happier now.” → có “now” thì phải là “I would be happier now”.

💡 Dùng trong Speaking Part 2 khi kể về một quyết định quan trọng, hoặc trong Task 2 khi đưa ví dụ – một câu là đủ, đừng lạm dụng.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. had taken (quá khứ → hiện tại)
2. were (đặc điểm hiện tại → việc đã qua)
3. would be (quá khứ → hiện tại)
4. didn't have (đặc điểm luôn đúng → việc đã qua)""",
 tags="#NguPhapIELTS #IELTSWriting"),

# ---------------- T3 12/01 – Từ vựng: Health & fitness ----------------
post("2027-01-12", "tu-vung-health-fitness-co-ban", "vocab", "mint",
 "6 cụm từ chủ đề Health & fitness cơ bản dùng đúng ngay",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="💪",
       title="Chủ đề **Health**\n6 cụm từ cơ bản\ndùng đúng ngay",
       sub="Từ quen nhưng hay dùng sai – nắm chắc để nói & viết chủ đề sức khoẻ trôi chảy.",
       tags=["Speaking Part 1", "Writing Task 2"]),
  dict(type="vocab", heading="Ăn uống & **ngủ nghỉ**", items=[
       dict(w="a balanced diet", pos="(n)", vi="chế độ ăn cân bằng",
            col=["have / follow a balanced diet"],
            ex="To stay healthy, you need **a balanced diet** with plenty of vegetables."),
       dict(w="junk food", pos="(n)", vi="đồ ăn vặt, đồ ăn nhanh kém dinh dưỡng",
            col=["eat too much junk food"],
            ex="Children who **eat too much junk food** often lack important vitamins."),
       dict(w="get enough sleep", pos="(phrase)", vi="ngủ đủ giấc",
            col=["get enough sleep", "get eight hours' sleep"],
            ex="Many students don't **get enough sleep** before exams."),
  ]),
  dict(type="vocab", heading="Tập luyện & **giữ dáng**", items=[
       dict(w="work out", pos="(phr v)", vi="tập thể dục, tập gym",
            col=["work out at the gym", "work out regularly"],
            ex="My brother **works out** at the gym three times a week."),
       dict(w="stay in shape", pos="(phrase)", vi="giữ dáng, giữ thể lực tốt",
            col=["stay in shape", "get in shape"],
            ex="Cycling to school helps me **stay in shape**."),
       dict(w="put on weight", pos="(phrase)", vi="tăng cân",
            col=["put on weight", "lose weight"],
            ex="I **put on weight** during the summer holiday because I hardly moved."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền cụm từ phù hợp",
       instr="a balanced diet • get enough sleep • work out • put on weight",
       qs=["If you don't ______, you can't concentrate in class.",
           "I try to ______ at least three times a week.",
           "Eating late at night can make you ______.",
           "Fruit, vegetables and protein are all part of ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""💪 CHỦ ĐỀ HEALTH: 6 CỤM TỪ CƠ BẢN – DÙNG ĐÚNG NGAY

Đầu năm ai cũng hứa “ăn uống lành mạnh, tập thể dục đều đặn”. Vậy nói điều đó bằng tiếng Anh sao cho đúng?

Ăn uống & ngủ nghỉ:
• have / follow a balanced diet – ăn uống cân bằng
• eat too much junk food – ăn quá nhiều đồ ăn vặt
• get enough sleep – ngủ đủ giấc

Tập luyện & giữ dáng:
• work out – tập thể dục, tập gym
• stay in shape / get in shape – giữ dáng / lấy lại vóc dáng
• put on weight / lose weight – tăng cân / giảm cân

⚠️ Lỗi hay gặp:
• “increase weight” ❌ → “put on weight” ✅
• “I sleep enough” không sai, nhưng “I get enough sleep” tự nhiên hơn
• “work out” (cụm động từ) ≠ “workout” (danh từ): I work out every day / a 30-minute workout

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối nhé!""",
 comment="""✅ ĐÁP ÁN
1. get enough sleep
2. work out
3. put on weight
4. a balanced diet""",
 tags="#TuVungIELTS #IELTSSpeaking"),

# ---------------- T4 13/01 – Lỗi sai: từ chỉ số lượng ----------------
post("2027-01-13", "loi-amount-number-less-fewer", "mistake", "lemon",
 "4 lỗi từ chỉ số lượng: amount/number, less/fewer, few/a few",
 [
  dict(type="cover", pill="LỖI SAI HAY GẶP", emoji="⚖️",
       title="amount hay number?\nless hay **fewer**?\nsai là mất điểm",
       sub="4 lỗi từ chỉ số lượng xuất hiện rất nhiều trong Task 1 và Task 2.",
       tags=["Writing Task 1", "Writing Task 2"]),
  dict(type="compare", heading="Đếm được hay **không đếm được**?",
       rows=[
        dict(label="① number of + N số nhiều  •  amount of + N không đếm được",
             bad="The amount of people who cycle to work has risen.",
             good="The **number** of people who cycle to work has risen.",
             note="people, cars, students → number; water, waste, money → amount."),
        dict(label="② fewer + N đếm được  •  less + N không đếm được",
             bad="Families today have less children than in the past.",
             good="Families today have **fewer** children than in the past.",
             note="fewer cars, fewer jobs; less time, less pollution."),
       ]),
  dict(type="compare", heading="Hai lỗi **tinh tế** hơn",
       rows=[
        dict(label="③ few (rất ít) ≠ a few (một vài)",
             bad="I have few close friends at university, so I'm never lonely.",
             good="I have **a few** close friends at university, so I'm never lonely.",
             note="few = hầu như không có (ý tiêu cực); a few = có một vài (ý tích cực)."),
        dict(label="④ Danh từ không đếm được không thêm -s",
             bad="Modern gyms have many equipments for older people.",
             good="Modern gyms have **a lot of equipment** for older people.",
             note="equipment, advice, research, furniture → không -s, không dùng many."),
       ]),
  dict(type="table", pill="📌 QUY TẮC NHANH", heading="Chọn từ theo loại danh từ",
       cols=["Đếm được (số nhiều)", "Không đếm được"],
       rows=[["many / a large number of", "much / a large amount of"],
             ["fewer / the fewest", "less / the least"],
             ["a few / few", "a little / little"],
             ["people, cars, jobs", "waste, money, advice"]],
       tip="a lot of, plenty of, more, most dùng được cho cả hai loại."),
 ],
 caption="""⚖️ AMOUNT HAY NUMBER? LESS HAY FEWER? – 4 LỖI TỪ CHỈ SỐ LƯỢNG

Task 1 toàn số liệu, Task 2 toàn so sánh “nhiều hơn – ít hơn”, nên lỗi từ chỉ số lượng xuất hiện rất dày. Mỗi lỗi nhỏ, nhưng lặp lại sẽ kéo cả Lexical Resource lẫn Grammatical Accuracy xuống.

4 lỗi cần sửa ngay:
① the number of + N đếm được / the amount of + N không đếm được
→ The number of people who cycle to work has risen.
② fewer + N đếm được / less + N không đếm được
→ Families today have fewer children than in the past.
③ few (rất ít, tiêu cực) ≠ a few (một vài, tích cực)
→ I have a few close friends, so I'm never lonely.
④ Danh từ không đếm được không thêm -s
→ a lot of equipment / advice / research

💡 Mẹo: a lot of, plenty of, more, most dùng được cho cả hai loại – an toàn khi bạn không chắc.

👉 Lưu bài lại và soát phần Task 1 gần nhất của bạn nhé!""",
 comment="""💡 Thử sức nhanh: chọn từ đúng
a) There were (fewer / less) cars on the road during Tết.
b) The (number / amount) of plastic waste has doubled.
c) She gave me some useful (advice / advices).
→ a) fewer  b) amount  c) advice""",
 tags="#LoiSaiIELTS #WritingTask1"),

# ---------------- T5 14/01 – Bài mẫu Speaking Part 2: công việc mơ ước ----------------
post("2027-01-14", "speaking-part2-cong-viec-mo-uoc", "speaking", "grape",
 "Bài mẫu Speaking Part 2: Describe a job you would like to do in the future",
 [
  dict(type="cover", pill="BÀI MẪU SPEAKING", emoji="🚀",
       title="Part 2:\nDescribe a **job**\nyou'd like to do",
       sub="Bài mẫu Band 7.5 tự nhiên + 5 cụm từ nói về nghề nghiệp và ước mơ.",
       tags=["Speaking Part 2", "Work"]),
  dict(type="cue", heading="Đề bài & cách triển khai",
       topic="Describe a job you would like to do in the future.",
       bullets=["what the job is", "what skills it requires", "how you would prepare for it",
                "and explain why you would like to do this job."],
       tip="Ý 3 (chuẩn bị) giúp bạn nói đủ dài: kể kế hoạch cụ thể theo từng bước."),
  dict(type="text", heading="Bài mẫu (rút gọn)", fs=26, label="🎙️ SAMPLE ANSWER",
       paras=["I'd love to become a UX designer – someone who makes apps easier and more enjoyable to use. I first **got hooked on** it when I noticed how confusing my grandma found her banking app.",
              "The job requires creativity and **a good understanding of** how people think, so I'm planning to take a design course at university and **build up a portfolio** by working on small projects for friends.",
              "**What appeals to me most is** that it combines art and technology. Plus, it's a job where you can **make a real difference to** people's daily lives."]),
  dict(type="list", pill="📌 CỤM TỪ ĐÁNG “MƯỢN”", heading="Dùng lại cho nhiều đề Part 2",
       items=[
        dict(t="get hooked on sth", d="mê, “nghiện” cái gì (thân mật)"),
        dict(t="a good understanding of …", d="hiểu rõ về …"),
        dict(t="build up a portfolio", d="xây dựng hồ sơ sản phẩm / năng lực"),
        dict(t="What appeals to me most is …", d="điều cuốn hút tôi nhất là …"),
        dict(t="make a real difference to …", d="tạo ra khác biệt thật sự cho …"),
       ]),
 ],
 caption="""🚀 BÀI MẪU SPEAKING PART 2: DESCRIBE A JOB YOU WOULD LIKE TO DO

Với học sinh, sinh viên, đây là đề Part 2 “dễ mà khó”: dễ vì ai cũng có nghề mơ ước, khó vì nhiều bạn chỉ nói được 30 giây.

Cách triển khai 4 ý:
• Nghề gì → giải thích ngắn nghề đó làm gì (đừng chỉ nói tên nghề)
• Cần kỹ năng gì → 2 kỹ năng là đủ
• Chuẩn bị thế nào → kể kế hoạch theo từng bước (đây là phần giúp bạn nói dài)
• Vì sao thích → lý do cá nhân + ý nghĩa xã hội

5 cụm từ có thể “mượn” cho nhiều đề khác (sở thích, kỹ năng, mục tiêu):
get hooked on • a good understanding of • build up a portfolio • What appeals to me most is… • make a real difference to…

💡 Mẹo: bắt đầu bằng một khoảnh khắc cụ thể (“I first got hooked on it when…”) – câu chuyện thật giúp bạn nói trôi chảy hơn nhiều so với học thuộc.

👉 Nghề mơ ước của bạn là gì? Kể 2–3 câu tiếng Anh dưới bình luận nhé!""",
 comment="""📝 Thử tập nói: dùng ít nhất 2 cụm trong bài để trả lời đề “Describe a skill you would like to learn” (gợi ý: get hooked on, What appeals to me most is…).""",
 tags="#IELTSSpeaking #SpeakingPart2"),

# ---------------- T6 15/01 – Tặng PDF ----------------
pdf_post("2027-01-15", "THESIS"),

# ---------------- T7 16/01 – Bài mẫu Task 1 Pie charts ----------------
post("2027-01-16", "task1-pie-xu-ly-rac-thai", "task1", "sky",
 "Bài mẫu Writing Task 1 Pie charts: cách xử lý rác thải sinh hoạt 2005 và 2025",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 1", emoji="🥧",
       title="Pie charts:\n**Xử lý rác thải**\n2005 vs 2025",
       sub="Viết overview & so sánh tỉ lệ như Band 8 – kèm cụm từ phân số, “gấp … lần”.",
       tags=["Writing Task 1", "Pie chart"]),
  dict(type="table", pill="ĐỀ BÀI – 2 PIE CHARTS", heading="How household waste was treated in a city",
       cols=["Method", "2005", "2025"],
       rows=[["Landfill", "62%", "28%"],
             ["Recycling", "14%", "35%"],
             ["Incineration", "9%", "22%"],
             ["Composting", "5%", "11%"],
             ["Other", "10%", "4%"]],
       tip="Số liệu minh hoạ do IELTS Ngọc Tỉnh tự tạo."),
  dict(type="text", heading="Bài mẫu – Overview & Body 1", fs=26, label="✍️ SAMPLE (trích)",
       paras=["**Overall**, the city **shifted decisively away from** landfill **towards** recycling and incineration, with recycling **overtaking** landfill as the main method by 2025.",
              "In 2005, landfill was by far the most common method, **accounting for over three-fifths of** all household waste (62%). Twenty years later, this proportion **had more than halved** to 28%, **whereas** the share of recycled waste **rose two-and-a-half-fold**, from 14% to 35%."]),
  dict(type="list", pill="📌 CỤM TỪ BAND 8", heading="So sánh tỉ lệ cho pie chart",
       items=[
        dict(t="shift decisively away from A towards B", d="chuyển hẳn từ A sang B"),
        dict(t="account for over three-fifths of …", d="chiếm hơn 3/5 …"),
        dict(t="more than halve (to …)", d="giảm còn chưa đến một nửa"),
        dict(t="rise two-and-a-half-fold", d="tăng gấp 2,5 lần"),
        dict(t="by far the most common …", d="phổ biến nhất, bỏ xa phần còn lại"),
       ]),
 ],
 caption="""🥧 BÀI MẪU WRITING TASK 1 – PIE CHARTS: XỬ LÝ RÁC THẢI 2005 VS 2025

Đề: Hai biểu đồ tròn thể hiện tỉ lệ rác thải sinh hoạt của một thành phố được xử lý bằng 5 cách năm 2005 và 2025. (Số liệu minh hoạ)

Cách viết overview cho 2 pie charts: tìm SỰ DỊCH CHUYỂN lớn nhất.
→ Thành phố chuyển hẳn từ chôn lấp sang tái chế và đốt; tái chế vượt chôn lấp, trở thành cách xử lý chính.

Body 1: so sánh hạng mục giảm mạnh nhất (landfill) với hạng mục tăng mạnh nhất (recycling).

Cụm từ Band 8 nên học:
• shift decisively away from A towards B
• account for over three-fifths of …
• more than halve (to …)
• rise two-and-a-half-fold
• by far the most common …

⚠️ Lỗi hay gặp: viết “Landfill decreased from 62% to 28%” – thứ giảm là TỈ LỆ, không phải landfill. Viết: “The proportion of waste sent to landfill fell from 62% to 28%.”

👉 Thử viết Body 2 (Incineration, Composting, Other) rồi comment bên dưới nhé!""",
 comment="""💡 Gợi ý Body 2:
“Incineration also became considerably more widespread, its share more than doubling from 9% to 22%, while the proportion of composted waste rose from 5% to 11%. By contrast, other methods became even less significant, falling from 10% to just 4%.”""",
 tags="#IELTSWriting #WritingTask1"),

# ---------------- CN 17/01 – Thử thách giới từ ----------------
post("2027-01-17", "thu-thach-gioi-tu-di-kem", "quiz", "ink",
 "Thử thách 8 câu: điền giới từ đi kèm tính từ / động từ",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="Điền giới từ:\n**8 câu cơ bản**\nđúng hết không?",
       sub="Tính từ / động từ + giới từ chủ đề Gia đình & Sức khoẻ – lỗi band 5 rất hay gặp.",
       tags=["Speaking", "Writing"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Điền **1 giới từ** vào chỗ trống",
       qs=["My little brother is afraid ______ the dark.",
           "I'm really proud ______ my parents.",
           "Teenagers often depend ______ their parents for money.",
           "My aunt is married ______ a doctor."]),
  dict(type="quiz", pill="CÂU 5–8", heading="Chủ đề sức khoẻ 🩺",
       qs=["Smoking is harmful ______ your lungs.",
           "My grandma suffers ______ back pain.",
           "Who is responsible ______ cooking in your family?",
           "I look very similar ______ my mother."],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 HỌC THÊM", heading="5 cụm giới từ nên nhớ",
       cols=["Cụm", "Ví dụ"],
       rows=[["good at", "good at cooking"],
             ["worried about", "worried about my exams"],
             ["addicted to", "addicted to online games"],
             ["take care of", "take care of my grandparents"],
             ["get on well with", "get on well with my siblings"]]),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: 8 CÂU ĐIỀN GIỚI TỪ

Giới từ đi kèm tính từ, động từ là thứ không có quy tắc – chỉ có cách học theo CỤM. Sai giới từ là lỗi rất “band 5” trong cả Speaking lẫn Writing.

Luật chơi: điền 1 giới từ vào mỗi chỗ trống, rồi comment số câu bạn làm đúng nhé!

5 cụm học thêm (chủ đề Gia đình & Sức khoẻ):
• good at + V-ing / N
• worried about …
• addicted to …
• take care of …
• get on well with …

⚠️ Lỗi hay gặp: “She is married with a doctor.” → married TO a doctor. “depend of” → depend ON.

💡 Mẹo: khi học tính từ mới, ghi luôn giới từ đi kèm và một câu ví dụ về chính bạn, ví dụ “I'm proud of my little sister.”

👉 Lưu bài lại để ôn nhé!""",
 comment="""✅ ĐÁP ÁN
1. of (afraid of)
2. of (proud of)
3. on (depend on)
4. to (married to)
5. to (harmful to)
6. from (suffer from)
7. for (responsible for)
8. to (similar to)""",
 tags="#NguPhapIELTS #IELTSSpeaking"),

# ---------------- T2 18/01 – Ngữ pháp: bị động trong Task 1 process ----------------
post("2027-01-18", "bi-dong-task1-process", "grammar", "navy",
 "Bị động trong Writing Task 1 Process: 4 quy tắc viết tự nhiên",
 [
  dict(type="cover", pill="NGỮ PHÁP NÂNG BAND", emoji="⚙️",
       title="Process diagram:\n**dùng bị động**\nsao cho tự nhiên",
       sub="4 quy tắc bị động cho Task 1 – ví dụ quy trình tái chế chai thuỷ tinh.",
       tags=["Writing Task 1", "Process"]),
  dict(type="compare", pill="① IS/ARE + V3  •  ② BỎ “BY”",
       heading="Quy trình → **is / are + V3**",
       rows=[
        dict(label="① Quy trình chung → bị động hiện tại đơn",
             bad="First, the used bottles collected and taken to a factory.",
             good="First, the used bottles **are collected** and **taken** to a factory.",
             note="Thiếu “are” là lỗi rất hay gặp; vế sau dùng chung “are” nên chỉ cần V3."),
        dict(label="② Bỏ “by workers / by people” khi không cần",
             bad="The bottles are sorted by workers by colour.",
             good="The bottles **are sorted by colour**.",
             note="Chỉ giữ “by + tác nhân” khi đó là thông tin mới: by hand, by machine."),
       ]),
  dict(type="compare", pill="③ GỘP BƯỚC  •  ④ NỘI ĐỘNG TỪ",
       heading="Mạch lạc hơn, **đừng bị động 100%**",
       rows=[
        dict(label="③ Gộp hai bước: before / after being + V3",
             bad="The glass is crushed. Then the glass is melted.",
             good="The glass is crushed **before being melted** in a furnace.",
             note="Hai câu bị động ngắn → một câu gọn, mạch lạc hơn."),
        dict(label="④ Nội động từ (begin, happen, remain) → chủ động",
             bad="The new bottles are sent to shops, and the cycle is begun again.",
             good="The new bottles are sent to shops, and the cycle **begins** again.",
             note="Động từ không có tân ngữ thì không chia bị động."),
       ]),
  dict(type="quiz", pill="✍️ BÀI TẬP NHỎ", heading="Chia động từ trong ngoặc",
       instr="Bị động hay chủ động?",
       qs=["The used bottles ______ (collect) from homes once a week.",
           "Next, the labels ______ (remove) by machine.",
           "The glass is crushed before ______ (melt) at a very high temperature.",
           "Most of this process ______ (happen) inside a single factory."],
       cta="Comment đáp án – đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⚙️ PROCESS DIAGRAM: DÙNG BỊ ĐỘNG SAO CHO TỰ NHIÊN?

Với dạng Process trong Task 1, câu bị động là “xương sống” của cả bài. Nhưng bị động sai hoặc bị động máy móc từng câu sẽ làm bài vừa mất điểm ngữ pháp vừa đọc rất nặng.

4 quy tắc cần nhớ:
① Quy trình chung → is / are + V3: The used bottles are collected and taken to a factory.
② Bỏ “by workers / by people” – chỉ giữ khi là thông tin mới (by hand, by machine)
③ Gộp hai bước bằng before / after being + V3: The glass is crushed before being melted.
④ Nội động từ (begin, happen, remain, occur) → KHÔNG dùng bị động: the cycle begins again.

⚠️ Lỗi hay gặp nhất: quên “is / are” → “The bottles collected…” (thành câu chủ động sai nghĩa).

💡 Kết hợp từ nối trình tự: First, … / Next, … / Once …, … / Finally, … để bài mạch lạc hơn.

👉 Làm 4 câu ở ảnh cuối rồi comment đáp án nhé!""",
 comment="""✅ ĐÁP ÁN
1. are collected
2. are removed
3. being melted (before + being V3)
4. happens (nội động từ → chủ động)""",
 tags="#NguPhapIELTS #WritingTask1"),

# ---------------- T3 19/01 – Từ vựng: Family & relationships ----------------
post("2027-01-19", "tu-vung-family-band-7", "vocab", "mint",
 "6 cụm từ chủ đề Family Band 7 cho Task 2 và Speaking Part 3",
 [
  dict(type="cover", pill="TỪ VỰNG THEO CHỦ ĐỀ", emoji="👪",
       title="Chủ đề **Family**\n6 cụm từ Band 7\ncho Task 2 & Part 3",
       sub="Bàn về gia đình hiện đại và cách nuôi dạy con – có collocation và câu ví dụ.",
       tags=["Writing Task 2", "Speaking Part 3"]),
  dict(type="vocab", heading="Gia đình **thay đổi**", items=[
       dict(w="nuclear family", pos="(n)", vi="gia đình hạt nhân (bố mẹ và con)",
            col=["the rise of the nuclear family"],
            ex="In cities, **the nuclear family** has largely replaced the three-generation household."),
       dict(w="extended family", pos="(n)", vi="đại gia đình (ông bà, cô chú…)",
            col=["live with your extended family"],
            ex="Living with **extended family** means grandparents can help raise the children."),
       dict(w="generation gap", pos="(n)", vi="khoảng cách thế hệ",
            col=["widen the generation gap"],
            ex="Technology has **widened the generation gap** between teenagers and their grandparents."),
  ]),
  dict(type="vocab", heading="Nuôi dạy **con cái**", items=[
       dict(w="upbringing", pos="(n)", vi="sự nuôi dạy, giáo dưỡng",
            col=["a strict upbringing", "a happy upbringing"],
            ex="A child's **upbringing** shapes their values for life."),
       dict(w="instil", pos="(v)", vi="truyền, gieo (giá trị, thói quen)",
            col=["instil a sense of responsibility in sb"],
            ex="Parents should **instil a sense of responsibility in** their children early."),
       dict(w="overprotective", pos="(adj)", vi="bao bọc quá mức",
            col=["overprotective parents"],
            ex="**Overprotective parents** may stop children from learning to solve problems."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền từ / cụm từ phù hợp",
       instr="extended family • generation gap • upbringing • instil",
       qs=["My grandparents had a very strict ______, so they rarely complain.",
           "Doing chores can ______ good habits in young children.",
           "Many teenagers feel there is a huge ______ between them and their parents.",
           "At Tết, my whole ______ gathers at my grandparents' house."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""👪 CHỦ ĐỀ FAMILY: 6 CỤM TỪ BAND 7 CHO TASK 2 & PART 3

Đề Task 2 và Speaking Part 3 về gia đình thường hỏi: gia đình thay đổi thế nào? Cha mẹ nên nuôi dạy con ra sao? Đây là 6 cụm từ giúp bạn trả lời “ra chất học thuật”.

Gia đình thay đổi:
• the nuclear family – gia đình hạt nhân
• extended family – đại gia đình
• widen the generation gap – làm khoảng cách thế hệ rộng thêm

Nuôi dạy con cái:
• a strict / happy upbringing – sự nuôi dạy nghiêm khắc / hạnh phúc
• instil a sense of responsibility in sb – gieo ý thức trách nhiệm cho ai
• overprotective parents – cha mẹ bao bọc quá mức

⚠️ Lỗi hay gặp: “the way parents raise children” lặp đi lặp lại → thay bằng “upbringing”: “A child's upbringing shapes their values.”

💡 Tết sắp đến – dịp đại gia đình sum họp – thử dùng “extended family” khi kể về Tết trong Speaking nhé!

👉 Lưu bài lại và làm bài tập nhỏ ở ảnh cuối!""",
 comment="""✅ ĐÁP ÁN
1. upbringing
2. instil
3. generation gap
4. extended family""",
 tags="#TuVungIELTS #IELTSWriting"),

# ---------------- T4 20/01 – Cách làm Speaking Part 3: câu hỏi xưa & nay ----------------
post("2027-01-20", "speaking-part3-so-sanh-xua-nay", "skill", "sky",
 "Speaking Part 3: khung 4 bước trả lời câu hỏi “How has … changed?”",
 [
  dict(type="cover", pill="CÁCH LÀM DẠNG BÀI", emoji="🗣️",
       title="Part 3: câu hỏi\n**“xưa và nay”**\ntrả lời sao cho sâu?",
       sub="Khung 4 bước cho dạng “How has … changed?” – ví dụ chủ đề Family.",
       tags=["Speaking Part 3", "Family"]),
  dict(type="list", pill="🧭 KHUNG 4 BƯỚC", heading="Trả lời đủ ý, không lan man",
       items=[
        dict(t="Trả lời thẳng: thay đổi nhiều hay ít", d="Quite dramatically, I'd say. / Not as much as people think."),
        dict(t="NGÀY XƯA: dùng used to / would", d="Families used to … / Children would …"),
        dict(t="BÂY GIỜ: hiện tại đơn / hiện tại hoàn thành", d="These days, … / Over the past 20 years, … has …"),
        dict(t="Nêu LÝ DO hoặc một ví dụ thật", d="This is largely because … / In my family, for example, …"),
       ]),
  dict(type="text", heading="Ví dụ trả lời", fs=26, label="🎙️ How have families in your country changed?",
       paras=["**Quite dramatically, I'd say.** In my grandparents' time, three generations **used to live under one roof**, and the children **would** help out on the family farm.",
              "**These days**, many young couples prefer to live on their own, especially in big cities. **This is largely because** they have more job opportunities and want more privacy.",
              "**In my family, for example**, my uncle moved to Hanoi for work, so the whole family only gets together at Tết."]),
  dict(type="list", pill="⚠️ BẪY CẦN TRÁNH", heading="3 lỗi hay gặp + thử thách",
       items=[
        dict(t="Chỉ nói “bây giờ”, quên “ngày xưa”", d="mất phần so sánh – ý chính của câu hỏi"),
        dict(t="Sai thì: “In the past, families live together.”", d="→ lived / used to live"),
        dict(t="Kể chuyện cá nhân quá dài", d="Part 3 cần ý khái quát; ví dụ cá nhân chỉ 1–2 câu"),
        dict(t="Thử: “How has the way people work changed?”", d="Comment câu trả lời theo khung 4 bước!"),
       ]),
 ],
 caption="""🗣️ SPEAKING PART 3: CÂU HỎI “XƯA VÀ NAY” – TRẢ LỜI SAO CHO SÂU?

“How has … changed?”, “Is … different from the past?” là kiểu câu hỏi rất hay gặp trong Part 3. Nhiều bạn chỉ nói về hiện tại, hoặc ngược lại kể chuyện quá dài.

Khung 4 bước:
1️⃣ Trả lời thẳng: Quite dramatically, I'd say. / Not as much as people think.
2️⃣ Ngày xưa: used to / would + V
3️⃣ Bây giờ: These days… / Over the past 20 years, … has…
4️⃣ Lý do hoặc ví dụ: This is largely because… / In my family, for example, …

Mỗi bước 1–2 câu → câu trả lời khoảng 30–45 giây, đủ sâu mà không lan man.

⚠️ Lỗi hay gặp: dùng hiện tại đơn cho quá khứ – “In the past, families live together.” → lived / used to live.

👉 Thử trả lời câu “How has the way people work changed?” theo khung 4 bước và comment bên dưới nhé!""",
 comment="""💡 Gợi ý trả lời: “Quite a lot, actually. People used to work fixed hours in an office, and most would stay with one company for decades. These days, many people work remotely or freelance, mainly because technology allows them to. My older sister, for example, works for a company in Singapore from her flat in Da Nang.”""",
 tags="#IELTSSpeaking #SpeakingPart3"),

# ---------------- T5 21/01 – Cụm từ: công việc & đồng nghiệp ----------------
post("2027-01-21", "cum-tu-cong-viec-band-8", "phrase", "grape",
 "6 idioms nói về công việc, áp lực và đồng nghiệp cho Speaking",
 [
  dict(type="cover", pill="CỤM TỪ THEO TÌNH HUỐNG", emoji="⏰",
       title="Nói về **công việc**\nnhư người bản xứ\n6 idioms Band 8",
       sub="Dùng đúng sắc thái khi kể về áp lực, đồng nghiệp và việc làm thêm.",
       tags=["Speaking Part 2 & 3", "Work"]),
  dict(type="vocab", heading="Khi **bận & áp lực**", items=[
       dict(w="be snowed under (with sth)", pos="(idiom)", vi="ngập đầu trong công việc",
            col=["snowed under with work / assignments"],
            ex="I've been **snowed under with** assignments since I started my part-time job."),
       dict(w="(work) against the clock", pos="(idiom)", vi="chạy đua với thời gian",
            col=["race / work against the clock"],
            ex="The whole team was **working against the clock** to finish before Tết."),
       dict(w="spread yourself too thin", pos="(idiom)", vi="ôm đồm quá nhiều việc cùng lúc",
            col=["spread yourself too thin"],
            ex="If you take on three jobs at once, you'll **spread yourself too thin**."),
  ]),
  dict(type="vocab", heading="Khi nói về **đồng nghiệp**", items=[
       dict(w="pull your weight", pos="(idiom)", vi="làm tròn phần việc của mình",
            col=["not pull their weight"],
            ex="Group projects are frustrating when one member doesn't **pull their weight**."),
       dict(w="go above and beyond", pos="(idiom)", vi="làm nhiều hơn mức được yêu cầu",
            col=["go above and beyond for customers"],
            ex="My manager always **goes above and beyond** to help new staff settle in."),
       dict(w="get the hang of sth", pos="(idiom)", vi="dần nắm được cách làm",
            col=["get the hang of the job"],
            ex="It took me a few weeks to **get the hang of** making coffee at the café."),
  ]),
  dict(type="quiz", pill="✍️ THỬ NGAY", heading="Điền idiom phù hợp",
       instr="snowed under • pull their weight • get the hang of • against the clock",
       qs=["If team members don't ______, the others end up doing everything.",
           "Sorry I haven't replied – I'm completely ______ at work this week.",
           "New interns usually need a month to ______ the job.",
           "With the deadline tomorrow, we're working ______."],
       cta="Comment đáp án 1–4, đáp án ở bình luận đầu tiên!"),
 ],
 caption="""⏰ NÓI VỀ CÔNG VIỆC NHƯ NGƯỜI BẢN XỨ: 6 IDIOMS BAND 8

Đề Speaking về công việc, việc làm thêm, làm nhóm, người đồng nghiệp… rất hay gặp. Thay vì “I'm very busy” hay “he is lazy”, thử những idioms tự nhiên này:

Khi bận & áp lực:
• be snowed under (with work) – ngập đầu trong công việc
• work against the clock – chạy đua với thời gian
• spread yourself too thin – ôm đồm quá nhiều việc

Khi nói về đồng nghiệp:
• pull your weight – làm tròn phần việc của mình
• go above and beyond – làm nhiều hơn mức được yêu cầu
• get the hang of sth – dần nắm được cách làm

⚠️ Idioms dùng cho Speaking, KHÔNG dùng trong Writing Task 2 (văn phong học thuật). Và đừng nhồi nhét – 1–2 idioms đúng ngữ cảnh trong cả bài nói là đủ tự nhiên.

👉 Kể về 1 lần bạn bị “snowed under” bằng 1 câu tiếng Anh dưới bình luận nhé!""",
 comment="""✅ ĐÁP ÁN
1. pull their weight
2. snowed under
3. get the hang of
4. against the clock""",
 tags="#IELTSSpeaking #Idioms"),

# ---------------- T6 22/01 – Tặng PDF ----------------
pdf_post("2027-01-22", "TABLE"),

# ---------------- T7 23/01 – Bài mẫu Writing Task 2: ở với bố mẹ ----------------
post("2027-01-23", "bai-mau-task2-song-cung-bo-me", "writing", "cream",
 "Bài mẫu Writing Task 2 Positive/Negative: người trẻ sống cùng bố mẹ lâu hơn",
 [
  dict(type="cover", pill="BÀI MẪU WRITING TASK 2", emoji="🏡",
       title="Ở với bố mẹ\nđến năm 30 tuổi:\n**tích cực hay tiêu cực?**",
       sub="Dạng Positive / Negative development – đề tự soạn, mở bài và thân bài mẫu.",
       tags=["Writing Task 2", "Family"]),
  dict(type="text", heading="Đề bài & mở bài", fs=27, label="📝 ĐỀ BÀI (tự soạn)",
       paras=["__In many countries, a growing number of young adults continue to live with their parents until their late twenties or even longer. Is this a positive or negative development?__",
              "**Mở bài mẫu:** It is increasingly common for young people to stay in the family home **well into adulthood**. While this arrangement has certain drawbacks, I believe it is **a largely positive development**."]),
  dict(type="text", heading="Thân bài – **mặt tích cực**", fs=26, label="✍️ SAMPLE (Body 2)",
       paras=["**The most obvious benefit is financial.** With rents **soaring** in major cities, living at home allows young workers to **save up for** a flat of their own much more quickly.",
              "**Equally important is** the emotional support it provides. Adult children can **keep an eye on** their ageing parents, while parents can **lend a hand** with childcare, **strengthening the bonds between generations**."]),
  dict(type="list", pill="📌 CỤM TỪ & CẤU TRÚC", heading="Dùng lại cho đề Positive / Negative",
       items=[
        dict(t="It is increasingly common for sb to …", d="ngày càng phổ biến việc ai đó …"),
        dict(t="well into adulthood", d="đến tận khi đã trưởng thành"),
        dict(t="a largely positive development", d="một xu hướng phần lớn là tích cực"),
        dict(t="Equally important is …", d="đảo cấu trúc để nêu ý thứ hai"),
        dict(t="strengthen the bonds between generations", d="gắn kết các thế hệ"),
       ]),
 ],
 caption="""🏡 BÀI MẪU WRITING TASK 2: Ở VỚI BỐ MẸ ĐẾN 30 TUỔI – TÍCH CỰC HAY TIÊU CỰC?

Đề (tự soạn): In many countries, a growing number of young adults continue to live with their parents until their late twenties or even longer. Is this a positive or negative development?

Cách xử lý dạng Positive / Negative development:
• Mở bài: paraphrase đề + nêu RÕ quan điểm (a largely positive development)
• Body 1: thừa nhận mặt hạn chế (ít tự lập, thiếu không gian riêng)
• Body 2: mặt tích cực – lý do bạn chọn phe này
• Kết bài: khẳng định lại quan điểm

Điểm hay của đoạn mẫu:
• Câu chủ đề ngắn, rõ: “The most obvious benefit is financial.”
• Lợi ích hai chiều: con chăm bố mẹ – bố mẹ giúp trông cháu
• Cụm từ đắt: well into adulthood, keep an eye on, strengthen the bonds between generations

⚠️ Lỗi hay gặp: mở bài viết “This essay will discuss…” mà không nêu quan điểm – dạng bài này BẮT BUỘC phải trả lời positive hay negative.

👉 Thử viết câu chủ đề cho Body 1 (mặt hạn chế) và comment bên dưới nhé!""",
 comment="""💡 Gợi ý câu chủ đề Body 1:
“Admittedly, staying in the family home for too long may delay young people's independence, as they have fewer chances to manage a budget or make decisions for themselves.”""",
 tags="#IELTSWriting #WritingTask2"),

# ---------------- CN 24/01 – Thử thách danh từ hoá ----------------
post("2027-01-24", "thu-thach-danh-tu-hoa", "quiz", "ink",
 "Thử thách 8 câu: danh từ hoá cho câu Writing học thuật hơn",
 [
  dict(type="cover", pill="THỬ THÁCH CUỐI TUẦN", emoji="🎯",
       title="Danh từ hoá:\n**8 câu viết lại**\nkiểu học thuật",
       sub="Biến động từ, tính từ thành danh từ – bí quyết làm câu Writing “học thuật” hơn.",
       tags=["Writing Task 1", "Writing Task 2"]),
  dict(type="quiz", pill="CÂU 1–4", heading="Điền **danh từ** của từ in đậm",
       qs=["Students **compete** fiercely for university places. → There is fierce ______ for university places.",
           "Air quality **improved** significantly. → There was a significant ______ in air quality.",
           "People are becoming more **aware** of mental health. → There is growing ______ of mental health.",
           "The company **expanded** rapidly. → The company's rapid ______ created many jobs."]),
  dict(type="quiz", pill="CÂU 5–8", heading="Khó hơn một chút 🔥",
       qs=["Young people are **reluctant** to marry early. → Young people's ______ to marry early is understandable.",
           "Children **behave** badly when they lack sleep. → Lack of sleep can lead to poor ______.",
           "The council **failed** to protect the forest. → The council's ______ to protect the forest angered locals.",
           "Flexible hours make employees **satisfied**. → Flexible hours increase employee ______."],
       cta="Comment số câu bạn đúng – đáp án ở bình luận đầu tiên!"),
  dict(type="table", pill="📌 ĐUÔI DANH TỪ HAY GẶP", heading="Nhớ đuôi – đoán đúng từ",
       cols=["Đuôi", "Ví dụ"],
       rows=[["-tion / -sion", "pollute → pollution, decide → decision"],
             ["-ment", "develop → development"],
             ["-ness", "happy → happiness"],
             ["-ance / -ence", "depend → dependence"],
             ["-ure", "press → pressure"]],
       tip="Danh từ hoá + tính từ: a sharp rise, a significant improvement."),
 ],
 caption="""🎯 THỬ THÁCH CUỐI TUẦN: DANH TỪ HOÁ – 8 CÂU VIẾT LẠI KIỂU HỌC THUẬT

Văn viết học thuật dùng nhiều CỤM DANH TỪ hơn văn nói. So sánh:
• Air quality improved significantly.
• There was a significant improvement in air quality.
Câu thứ hai trang trọng hơn, dễ gắn thêm tính từ, và rất hợp với cả Task 1 lẫn Task 2.

Luật chơi: điền dạng danh từ của từ in đậm để câu sau giữ nguyên nghĩa câu trước. Comment số câu bạn làm đúng nhé!

Các đuôi danh từ hay gặp:
• -tion / -sion: pollution, decision
• -ment: development
• -ness: happiness
• -ance / -ence: dependence
• -ure: pressure

⚠️ Đừng danh từ hoá MỌI câu – bài viết sẽ nặng nề, khó đọc. Xen kẽ câu chủ động ngắn gọn với cụm danh từ là đẹp nhất.

👉 Lưu bài lại để luyện trước khi viết Task 2!""",
 comment="""✅ ĐÁP ÁN
1. competition
2. improvement
3. awareness
4. expansion
5. reluctance
6. behaviour (Anh – Mỹ: behavior)
7. failure
8. satisfaction""",
 tags="#IELTSWriting #NguPhapIELTS"),
]
