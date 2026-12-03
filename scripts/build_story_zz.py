# -*- coding: utf-8 -*-
"""故事图 v2 生成器：导读四格 + 分幕（场景/对白/后果/史源）+ 一线 + 余波 + 读法。
用法：python3 scripts/build_story_zz.py            # 生成 DATA 里全部
      python3 scripts/build_story_zz.py zz012a     # 只生成一张
"""
import os, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """html,body{margin:0;padding:0;background:#F7F4EE;color:#3A322A;
 font-family:"Noto Serif SC","Songti SC","Source Han Serif SC",serif;-webkit-font-smoothing:antialiased}
.page{max-width:880px;margin:0 auto;padding:42px 40px 52px;box-sizing:border-box}
.head{border-bottom:1px solid #DCD5C8;padding-bottom:16px}
.kicker{font-size:11.5px;letter-spacing:.26em;color:#9A4B2A}
h1{font-size:27px;margin:10px 0 6px;letter-spacing:.06em;font-weight:600}
.sub{font-size:13px;color:#7C6D5C;letter-spacing:.04em;line-height:1.7}
.meta{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:#E4DCCD;border:1px solid #E4DCCD;margin:20px 0 26px}
.meta div{background:#FBF8F1;padding:11px 13px}
.meta b{display:block;font-size:10.5px;letter-spacing:.2em;color:#9A4B2A;font-weight:500;margin-bottom:5px}
.meta span{font-size:12.5px;color:#3A322A;line-height:1.6}
.act{position:relative;border:1px solid #E2D9C8;background:#FBF8F1;padding:20px 22px 18px;margin:0 0 18px}
.act:before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:#C9BFAC}
.act-hd{display:flex;align-items:baseline;gap:12px;border-bottom:1px dashed #E2D9C8;padding-bottom:10px;margin-bottom:12px}
.no{font-size:11px;letter-spacing:.16em;color:#9A4B2A;border:1px solid #D9B39C;padding:2px 7px;white-space:nowrap}
.act-hd h2{font-size:15.5px;margin:0;letter-spacing:.04em;font-weight:600;flex:1}
.when{font-size:11.5px;color:#8A7E6D;letter-spacing:.04em;white-space:nowrap}
.scene p{font-size:15px;line-height:1.98;margin:0 0 9px;text-align:justify;text-justify:inter-ideograph}
.dlg{margin:12px 0 4px;padding:0 0 0 14px;border-left:2px solid #C9BFAC}
.dlg .who{display:block;font-size:11.5px;letter-spacing:.1em;color:#9A4B2A;margin-bottom:3px}
.dlg .say{font-size:14.5px;line-height:1.85;color:#41382F;display:block}
.act.has-dlg .dlg{border-left-color:#D9B39C}
.step{margin:12px 0 4px;border:1px solid #E4DCCD;background:#F7F2E8}
.step div{padding:9px 13px;border-bottom:1px solid #EDE6DA;font-size:13.5px;line-height:1.8;color:#4A4038}
.step div:last-child{border-bottom:none}
.step em{font-style:normal;color:#9A4B2A;margin-right:10px;letter-spacing:.08em}
.effect{margin:14px 0 0;padding:9px 13px;background:#F2ECE0;font-size:13px;line-height:1.8;color:#5A4C3D}
.effect b{color:#9A4B2A;font-weight:600;letter-spacing:.08em;margin-right:8px}
.src{margin:11px 0 0;font-size:12px;line-height:1.8;color:#8A7E6D}
.src b{color:#6B6155;font-weight:600;letter-spacing:.08em;margin-right:8px}
.tl{margin:30px 0 26px;padding:0 6px}
.tl-h{font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:14px}
.tl-track{position:relative;display:flex;justify-content:space-between;padding-top:14px}
.tl-track:before{content:"";position:absolute;left:4%;right:4%;top:5px;height:1px;background:#DCD5C8}
.tl-item{position:relative;flex:1;text-align:center;padding:0 4px}
.tl-item:before{content:"";position:absolute;top:-12px;left:50%;transform:translateX(-50%);width:7px;height:7px;border-radius:50%;background:#9A4B2A}
.tl-item em{display:block;font-style:normal;font-size:11px;color:#9A4B2A;letter-spacing:.06em;margin-bottom:4px}
.tl-item span{font-size:12px;line-height:1.65;color:#5A4C3D}
.after{border-top:1px solid #DCD5C8;border-bottom:1px solid #DCD5C8;padding:16px 0;margin:0 0 22px}
.after b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:8px;font-weight:600}
.after p{font-size:14.5px;line-height:1.95;margin:0;text-align:justify}
.howto{background:#FBF8F1;border:1px solid #E2D9C8;padding:16px 20px}
.howto b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:9px;font-weight:600}
.howto ol{margin:0;padding-left:18px}
.howto li{font-size:13.5px;line-height:1.9;color:#4A4038;margin-bottom:5px}
.foot{margin-top:24px;font-size:11.5px;color:#8A7E6D;letter-spacing:.06em;line-height:1.8}
@media (max-width:640px){.page{padding:26px 20px 36px}.meta{grid-template-columns:repeat(2,1fr)}h1{font-size:22px}.tl-track{flex-direction:column;gap:18px;padding-top:0}.tl-track:before{display:none}.tl-item:before{display:none}.tl-item{text-align:left}}"""

DOC = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>图一 · 故事图 · %(title)s</title>
<style>
%(css)s
</style>
</head>
<body>
<div class="page">
  <div class="head">
    <div class="kicker">图一 · 故事图　ZUOZHUAN</div>
    <h1>%(title)s</h1>
    <div class="sub">%(sub)s</div>
  </div>
%(meta)s
%(acts)s
%(tl)s
<div class="after"><b>余波</b><p>%(after)s</p></div>
<div class="howto"><b>读法</b><ol>%(howto)s</ol></div>
  <div class="foot">%(foot)s</div>
</div>
</body>
</html>
"""


def story(cid, title, sub, meta, acts, tl, after, howto, foot):
    m = "".join('<div><b>%s</b><span>%s</span></div>' % (k, v) for k, v in meta)
    a_html = []
    for i, a in enumerate(acts, 1):
        cls = "act has-dlg" if a.get("dlg") else "act"
        parts = ['<div class="%s">' % cls,
                 '  <div class="act-hd"><span class="no">%02d</span><h2>%s</h2><span class="when">%s</span></div>'
                 % (i, a["h"], a.get("when", ""))]
        parts.append('  <div class="scene">')
        for p in a.get("ps", []):
            parts.append("    <p>%s</p>" % p)
        if a.get("steps"):
            parts.append('    <div class="step">')
            for k, v in a["steps"]:
                parts.append('      <div><em>%s</em>%s</div>' % (k, v))
            parts.append('    </div>')
        for who, say in a.get("dlg", []):
            parts.append('    <div class="dlg"><span class="who">%s</span><span class="say">「%s」</span></div>' % (who, say))
        parts.append("  </div>")
        if a.get("effect"):
            parts.append('  <div class="effect"><b>后果</b>%s</div>' % a["effect"])
        if a.get("src"):
            parts.append('  <div class="src"><b>史源</b>%s</div>' % a["src"])
        parts.append("</div>")
        a_html.append("\n".join(parts))

    t = "".join('<div class="tl-item"><em>%s</em><span>%s</span></div>' % (k, v) for k, v in tl)
    tl_html = ('<div class="tl"><div class="tl-h">一线 · 本年前后</div><div class="tl-track">%s</div></div>' % t) if tl else ""
    h = "".join("<li>%s</li>" % x for x in howto)

    doc = DOC % dict(title=title, css=CSS, sub=sub, meta='<div class="meta">%s</div>' % m,
                     acts="\n".join(a_html), tl=tl_html, after=after, howto=h, foot=foot)
    open(os.path.join(ROOT, "assets/story/%s.html" % cid), "w", encoding="utf-8").write(doc)
    return len(doc)


DATA = {}

# ---------------------------------------------------------------- ZZ012
DATA["zz012a"] = dict(
    title="以璧假许田",
    sub="鲁桓公元年　·　《左传·桓公元年》　·　一个「借」字，替一场换地遮了名",
    meta=[("时", "隐公十一年冬 → 桓公元年三—四月"),
          ("地", "垂 / 越（郑、鲁交界）"),
          ("人", "桓公、郑庄公、公子翚（前事）"),
          ("事", "祊、许田互换，以璧为偿，盟以结之")],
    acts=[dict(h="新君的第一笔不是治丧", when="元年春",
               ps=["隐公死在羽父手里，桓公即位。元年春的第一条记事，是「修好于郑」——不是发丧，不是改元，是先找邻居认个亲。",
                   "鲁国的位子来得不正，郑国是当时最强的邻国。左氏只用四个字记录这件事，不解释，也不必解释。"],
               effect="得位不正的第一反应，是求外部的承认。",
               src="元年春，公即位，修好于郑。（《左传·桓公元年》）"),
          dict(h="郑人开口：请复祀周公", when="元年春",
               ps=["郑国提出一个条件：恢复祭祀周公。周公是鲁国的始祖，郑国助祭泰山的汤沐之邑叫「祊」，鲁国朝见天子的朝宿之邑叫「许田」。",
                   "两块地都在别人家门口，管不着、用不上。换，是双方都合算的事；但「换地」二字不好看，于是双方都想给它换个说法。"],
               effect="祊与许田互换，是两国积年的旧账，本年结清。",
               src="郑人请复祀周公，卒易祊田。公许之。（同上）"),
          dict(h="三月，以璧「假」许田", when="三月",
               ps=["郑伯来了，带着一块玉璧。史书写「以璧假许田」——用璧「借」许田。",
                   "「假」是借。借是要还的，换是不还的。一个字，把一桩产权转移，写成了临时占用；再加一块璧，就是「以礼掩利」。"],
               dlg=[("《公羊传》", "以璧假许田，易之也。曷为谓之假？讳易之也。")],
               effect="讳辞不是骗人，是把不便直说的事写在字缝里。",
               src="三月，郑伯以璧假许田，为周公、祊故也。（同上）"),
          dict(h="四月，盟于越：六个字押上国运", when="四月丁未",
               ps=["盟辞只有六个字：「渝盟无享国。」——背这个盟，就别想再享有国家。",
                   "一次土地交易，被挂在国运上。这不是夸张，是当时最重的担保方式：没有国际法庭，只有神与国。"],
               dlg=[("盟辞", "渝盟无享国。")],
               effect="越是缺乏强制执行力的时代，越要把小事绑在大誓上。",
               src="公及郑伯盟于越，结祊成也。盟曰：「渝盟无享国。」（同上）"),
          dict(h="末行十一个字：目逆而送之", when="本年（叙于篇末）",
               ps=["宋国的华父督在路上遇见孔父之妻，眼睛迎着她来，又送着她去，说：「美而艳。」",
                   "这一句不接上文，独立在末尾。左氏不写他起了什么心，只写他看见了她。"],
               dlg=[("华父督", "美而艳。")],
               effect="下一年：杀孔父、夺其妻、弑殇公。恶的起点，是一次注视。",
               src="宋华父督见孔父之妻于路，目逆而送之，曰：「美而艳。」（同上）")],
    tl=[("隐十一年", "羽父弑隐公，桓公即位"), ("元年春", "修好于郑，请复祀周公"),
        ("三月", "以璧假许田"), ("四月", "盟于越，结祊成"), ("明年", "宋乱：弑君夺妻")],
    after="桓公这一格，把「合法性」拆成两半看：一半在盟誓里，一半在别人的目光里。盟誓能换来承认，目光却换来了刀。同一年里，鲁国用一块璧买下了体面，宋国用一句话埋下了祸。",
    howto=["先看「假」字：它出现在经里，不在传里——讳辞是史官的手笔，不是当事人的说法。",
           "再看盟辞的分量：六个字里有「国」，说明此时的信用只能押在国家身上。",
           "最后看末行：为什么不写在宋国那一年？因为左氏要你先记住这一眼。"],
    foot="本书按：本年无战。一条易田，一条大水，一行目光——最后一行最短，后果最重。　润泽说 道可道之左传 · ZZ012")

# ---------------------------------------------------------------- ZZ013
DATA["zz013a"] = dict(
    title="郜鼎入庙",
    sub="鲁桓公二年　·　《左传·桓公二年》　·　一件赃物，被摆进了祖宗的殿堂",
    meta=[("时", "桓公二年春—夏四月"),
          ("地", "宋（商丘）→ 稷（会盟）→ 鲁大庙"),
          ("人", "华父督、宋殇公、孔父嘉、鲁桓公、臧哀伯"),
          ("事", "弑君—行赂—会盟—纳鼎于庙")],
    acts=[dict(h="宋国：一句话引出的两桩弑", when="二年春",
               ps=["华父督攻孔氏，杀了孔父，夺了他的妻子。殇公发怒，督害怕，索性把国君也杀了。",
                   "左氏引「君子」评：督先有「无君之心」，然后才动手，所以经先书「弑其君」——先定心，再定事。"],
               dlg=[("君子", "督为有无君之心，而后动于恶，故先书弑其君。")],
               effect="史书的顺序，是心的顺序：先有「不把君当君」，才有「杀君」。",
               src="宋督攻孔氏，杀孔父而取其妻。公怒，督惧，遂弑殇公。（《左传·桓公二年》）"),
          dict(h="十年十一战：民不堪命", when="二年春（追叙）",
               ps=["宋殇公在位十年，打了十一仗，民力已尽。孔父嘉做司马，督做大宰。",
                   "督借民怨先放话：「都是司马造成的。」——把制度性的疲惫，推给一个人；人一死，怨就有了出口。"],
               dlg=[("华父督", "司马则然。")],
               effect="找一个替罪的人，比改一套制度容易得多。",
               src="宋殇公立，十年十一战，民不堪命……故因民之不堪命，先宣言曰：「司马则然。」（同上）"),
          dict(h="稷之会：以「成」宋乱", when="三月",
               ps=["鲁、齐、陈、郑会于稷。经书「以成宋乱」——「成」是平，也是「成全」。",
                   "实际是：各国都收了宋国的赂，于是承认了华氏的政权，把公子冯从郑国迎回来立为宋公。"],
               effect="一场「平乱」的会盟，内容是分赃与承认。",
               src="会于稷，以成宋乱，为赂故立华氏也。（同上）"),
          dict(h="夏四月：取鼎，纳于大庙", when="四月戊申",
               ps=["郜国的大鼎，被宋国拿来行赂，转到了鲁国手里。鲁国收下，还把它摆进祖庙。",
                   "左氏只写五个字断之：「非礼也。」不解释，因为下一段有人替它解释。"],
               effect="赃物一旦进入正式的陈列，它就不再是赃物，而是样板。",
               src="夏四月，取郜大鼎于宋。戊申，纳于大庙，非礼也。（同上）"),
          dict(h="臧哀伯：昭德塞违", when="四月",
               ps=["臧哀伯进谏，从「清庙茅屋」讲到「三辰旂旗」，把庙里的每一件器物都读成一句制度：俭、度、数、文、物、声、明。",
                   "他说：君是把百官「照」出来的人。你今天把一件违礼之器摆进庙，就是明示百官可以照做。"],
               dlg=[("臧哀伯", "国家之败，由官邪也；官之失德，宠赂章也。郜鼎在庙，章孰甚焉？"),
                    ("周内史", "臧孙达其有后于鲁乎！君违，不忘谏之以德。")],
               effect="公不听。鲁国的庙里，从此摆着一件来路不正的鼎。",
               src="君人者将昭德塞违，以临照百官……（同上）")],
    tl=[("元年", "宋督杀孔父、弑殇公"), ("三月", "稷之会，以成宋乱"),
        ("四月", "取郜大鼎，纳于大庙"), ("本年", "臧哀伯谏，公不听"), ("此后", "鲁多受赂之讥")],
    after="这一格的分量不在「贪」，在「示范」。臧哀伯全篇不说一句「你不该贪」，只反复说「百官看着」。制度不是被一件坏事毁掉的，是被一件被追认的坏事毁掉的。",
    howto=["数一数臧哀伯列举的七类器物：俭、度、数、文、物、声、明——这是一份「制度清单」。",
           "看他最后一句为什么用问句：「章孰甚焉？」问句比断定更狠，因为它逼你自己回答。",
           "再看「周内史」的评：他不论对错，只论「有后」——一个敢谏的家，会有后。"],
    foot="本书按：一赂一会一谏，皆小，皆记。赂入庙，则百官象之，其又何诛焉。　润泽说 道可道之左传 · ZZ013")

# ---------------------------------------------------------------- ZZ014
DATA["zz014a"] = dict(
    title="成昏于齐",
    sub="鲁桓公三年　·　《左传·桓公三年》　·　一场婚事里的三处失礼，一次相命里的一个「不盟」",
    meta=[("时", "桓公三年春—冬"),
          ("地", "嬴 / 蒲 / 郕 / 欢（皆齐鲁卫之间）"),
          ("人", "鲁桓公、齐僖公、卫宣公、文姜、公子翚"),
          ("事", "成昏—逆女—亲送—来聘；另有曲沃伐翼")],
    acts=[dict(h="会于嬴：婚事定在国境上", when="三年春",
               ps=["桓公与齐侯会于嬴，定下婚事。齐是大国，鲁是新丧之邦，这门亲事对鲁国是稳住位子的一步。",
                   "同一段里，左氏顺手记下曲沃武公伐翼、夜获翼侯——晋国的内战，已经打到国君被擒。"],
               effect="婚事与兵事同年并记：一个国家的喜事，常是另一个国家的丧事。",
               src="会于嬴，成昏于齐也。（《左传·桓公三年》）"),
          dict(h="胥命于蒲：不盟", when="夏",
               ps=["齐侯与卫侯在蒲相见，只「胥命」——彼此申明约言，不歃血、不载书。",
                   "左氏添三个字：「不盟也。」在盟誓泛滥的年代，不盟反而是一种更硬的关系。"],
               dlg=[("《公羊传》", "胥命者何？相命也。何言乎相命？近正也。")],
               effect="关系的轻重，不必与仪式的轻重相称。",
               src="夏，齐侯、卫侯胥命于蒲，不盟也。（同上）"),
          dict(h="公子翚如齐逆女", when="秋",
               ps=["鲁国派公子翚去齐国迎亲。左氏解释：称「公子」，是「修先君之好」——把这次联姻挂在先君的名义上。",
                   "婚事从一开始，就不是两个人的事，是两国先君的事。"],
               effect="婚姻在春秋，是一份用活人签的旧合同。",
               src="秋，公子翚如齐逆女，修先君之好，故曰公子。（同上）"),
          dict(h="齐侯送姜氏于欢：非礼也", when="九月",
               ps=["齐侯亲自送女儿到欢，鲁公到欢迎接。左氏断一句：「非礼也。」",
                   "随即列出送女之节：嫁于敌国，姊妹由上卿送，女儿由下卿送；嫁于天子，诸卿皆行，而君不自送；嫁于小国，上大夫送。"],
               effect="君亲送女，是把自己降为使臣。礼之节，就是身份的边界。",
               src="齐侯送姜氏，非礼也。凡公女嫁于敌国……公不自送。（同上）"),
          dict(h="芮伯之逐：一个母亲的理由", when="本年（附记）",
               ps=["芮伯万的母亲芮姜，厌恶儿子宠人太多，就把他赶出国，出居魏。",
                   "「多宠人」竟足以成为逐君的理由——可见当时「宠」已经是可以动摇国本的东西。"],
               effect="被逐的芮伯，明年被王师与秦师围魏执归。",
               src="芮伯万之母芮姜恶芮伯之多宠人也，故逐之，出居于魏。（同上）")],
    tl=[("春", "会于嬴，成昏于齐"), ("春", "曲沃伐翼，夜获翼侯"), ("夏", "齐卫胥命于蒲，不盟"),
        ("秋", "公子翚逆女"), ("九月", "齐侯送姜氏于欢")],
    after="这一格的「礼」，全是关于位置的：君不该做使臣的事，父亲不该做卿的事，宠人不该多到能赶走国君。位置一乱，事就都不好看。",
    howto=["把「胥命」与「盟」对照看：一个不用血，一个要用血，左氏偏偏说前者「近正」。",
           "数一数送女之节里有几种身份：姊妹、女儿、天子、大国、小国——礼是一张身份表。",
           "留意芮伯一条：它不是闲笔，是「宠」这个字的实证。"],
    foot="本书按：婚事、胥命、晋乱，三事皆「节」的问题：谁该在什么位置做什么事。　润泽说 道可道之左传 · ZZ014")

# ---------------------------------------------------------------- ZZ015
DATA["zz015a"] = dict(
    title="狩于郎",
    sub="鲁桓公四年　·　《左传·桓公四年》　·　一年只记两件事，两个字各挨一刀",
    meta=[("时", "桓公四年春—冬"),
          ("地", "郎（鲁地）/ 芮、魏（今晋陕之间）"),
          ("人", "鲁桓公、周桓王、宰渠伯纠、芮伯万"),
          ("事", "一书时，一书名，一记轻敌")],
    acts=[dict(h="春正月：公狩于郎", when="四年春正月",
               ps=["全年经文只两条，这是第一条。四时之猎各有名：春蒐、夏苗、秋狝、冬狩。此以春正月行冬狩之礼。",
                   "左氏只批三字：「书，时，礼也。」记时令，是合礼的；所以记，是因为它合。"],
               effect="合礼的事也记——史书不只记过失，也记标准。",
               src="四年春正月，公狩于郎。书，时，礼也。（《左传·桓公四年》）"),
          dict(h="夏：宰渠伯纠来聘", when="四年夏",
               ps=["天子派宰渠伯纠来聘。宰是官，渠是氏，伯纠是字。",
                   "左氏批四字：「父在，故名。」古之称人，父在称字，父没称名。此称名，是讥。"],
               effect="一个字，就是一桩失礼。礼不在大典，在称呼之间。",
               src="夏，周宰渠伯纠来聘。父在，故名。（同上）"),
          dict(h="秋：秦师侵芮，败焉", when="四年秋",
               ps=["秦国第一次在《左传》里出兵，打芮国，败了。原因三个字：「小之也」——把对手看小了。",
                   "这是全书对「轻敌」最省的一次判决。"],
               effect="败不在兵少，在心轻。",
               src="秋，秦师侵芮，败焉，小之也。（同上）"),
          dict(h="冬：王师、秦师围魏，执芮伯", when="四年冬",
               ps=["周天子的兵与秦国的兵合围魏国，把出居在魏的芮伯万抓回周。",
                   "去年他被母亲赶走，今年被抓回。一个国君的去留，全在别人的兵锋之下。"],
               effect="芮伯之执，是「逐君」的后续账单。",
               src="冬，王师、秦师围魏，执芮伯以归。（同上）"),
          dict(h="无事之年，正是史法", when="全篇",
               ps=["一年两事，六十余字。经是择要而记，传是补其不记。",
                   "只读经，会以为天下太平；读传，才知秦、芮、魏、周之间兵事未停。"],
               effect="无事之年不是太平的证据，也可能只是「不告」。",
               src="传补二事，皆经所不书。（本书按）")],
    tl=[("春正月", "公狩于郎，书时"), ("夏", "宰渠伯纠来聘，父在故名"),
        ("秋", "秦侵芮，败，小之也"), ("冬", "王师秦师围魏，执芮伯")],
    after="最短的一年，最见史官的手。他不添事，也不省事：该记的时令记，该讥的名讥，经里没有的兵事，传里补上。读者若只读经，就只看到一个安静的世界。",
    howto=["先读「书，时，礼也」五字，看史官如何用三个字给一件事定性。",
           "再读「父在，故名」四字，看礼如何落在称呼上。",
           "最后合读经与传，问一句：这一年真的太平吗？"],
    foot="本书按：史家最难的不是记多，是敢记少；无事之年，最见分寸。　润泽说 道可道之左传 · ZZ015")

# ---------------------------------------------------------------- ZZ016
DATA["zz016a"] = dict(
    title="繻葛之战",
    sub="鲁桓公五年　·　《左传·桓公五年》　·　天子中了一箭，郑伯停在了追与不追之间",
    meta=[("时", "桓公五年秋"),
          ("地", "繻葛（今河南长葛）"),
          ("人", "周桓王、郑庄公、子元、祝聃、祭足"),
          ("事", "王夺郑政—郑不朝—王伐郑—鱼丽之阵—射王中肩")],
    acts=[dict(h="王夺郑伯政，郑伯不朝", when="五年",
               ps=["郑庄公是周之卿士，周桓王夺了他的权。郑国从此不来朝见。",
                   "天子于是以诸侯之师伐郑。这是一场「上级讨下属」的战争，也是一场实力已经倒转的战争。"],
               effect="名分还在天子手里，兵却在郑国手里。",
               src="王夺郑伯政，郑伯不朝。秋，王以诸侯伐郑，郑伯御之。（《左传·桓公五年》）"),
          dict(h="三军对三翼", when="秋",
               ps=["王将中军；虢公林父将右军，蔡、卫属之；周公黑肩将左军，陈属之。",
                   "郑国的子元看得极准：陈国正乱，民无斗心。于是请设左右二拒，专打这两翼。"],
               dlg=[("子元", "陈乱，民莫有斗心。若先犯之，必奔；王卒顾之，必乱；蔡、卫不枝，固将先奔。既而萃于王卒，可以集事。")],
               effect="先打最乱的一翼，用它的溃退去牵动中军。",
               src="郑子元请为左拒，以当蔡人、卫人；为右拒，以当陈人。（同上）"),
          dict(h="鱼丽之陈：先偏后伍", when="秋",
               ps=["曼伯为右拒，祭仲足为左拒，原繁、高渠弥以中军奉公。阵名「鱼丽」：先偏后伍，伍承弥缝。",
                   "车在前，卒在后，卒填车间的缝——这不是花样，是把车战与步卒合成一个整体。",
                   "指挥只有一句：「旝动而鼓。」旗动，鼓进。"],
               effect="中国军事史上最早的合成阵之一，被写进了一部史书。",
               src="为鱼丽之陈，先偏后伍，伍承弥缝。命二拒曰：「旝动而鼓。」（同上）"),
          dict(h="王卒大败，祝聃射王中肩", when="秋",
               ps=["蔡、卫、陈皆奔，王卒乱，郑师合攻，王师大败。祝聃一箭，射中天子的肩膀。",
                   "「王亦能军」——中箭之后，天子还能整军而退。这一句很重要：他不是溃逃，是体面地退。"],
               effect="周室的军事权威，在这一箭上留下实物标记。",
               src="祝聃射王中肩，王亦能军。（同上）"),
          dict(h="请从之：公曰不可", when="战后",
               ps=["祝聃请求追击。郑伯不许，说了一句极清醒的话：「君子不欲多上人，况敢陵天子乎？苟自救也，社稷无陨，多矣。」",
                   "当夜，他又派祭足去慰问天子，并问候天子的左右。"],
               dlg=[("郑庄公", "君子不欲多上人，况敢陵天子乎？苟自救也，社稷无陨，多矣。")],
               effect="射，是被动的自卫；不追，是主动的分寸。分寸在一箭与一追之间。",
               src="夜，郑伯使祭足劳王，且问左右。（同上）")],
    tl=[("战前", "王夺郑政，郑不朝"), ("秋", "王以诸侯伐郑"), ("战", "三翼先破，萃于王卒"),
        ("战后", "射王中肩，王亦能军"), ("夜", "祭足劳王")],
    after="这一格最值得读的不是战术，是收手。郑伯赢了战场，却把胜利停在了「自救」两个字上：不追杀、还慰问。他知道一旦越过那条线，这场胜仗就会变成天下的公敌。",
    howto=["先看子元之计：为什么先打陈？因为「乱」比「弱」更好打。",
           "再看「鱼丽」：先偏后伍、伍承弥缝——车与卒如何互相补缝，这是阵法的最小单位。",
           "最后看「劳王」：一场胜仗之后，胜者做了什么，比胜者赢了什么更能说明他。"],
    foot="本书按：射，是不得已；不追，是留余地。赢的人若不知停，赢就成了输的开始。　润泽说 道可道之左传 · ZZ016")

# ---------------------------------------------------------------- ZZ017
DATA["zz017a"] = dict(
    title="郑忽辞婚",
    sub="鲁桓公六年　·　《左传·桓公六年》　·　「在我而已」——两次推掉大国的婚，一次给儿子起名",
    meta=[("时", "桓公六年"),
          ("地", "齐 / 郑 / 鲁（成、郎）"),
          ("人", "郑太子忽、齐僖公、鲁桓公、申繻、子同"),
          ("事", "救齐—辞婚—再辞婚—子同生—问名")],
    acts=[dict(h="齐大，非吾耦也", when="婚前",
               ps=["齐侯想把文姜嫁给郑太子忽。忽推辞。人间其故。",
                   "他答：人各有耦，齐国太大，不是我的配偶。又引《诗》：自求多福——福气自己求。"],
               dlg=[("郑太子忽", "人各有耦，齐大，非吾耦也。《诗》云：『自求多福。』在我而已，大国何为？"),
                    ("君子", "善自为谋。")],
               effect="知分：不攀。拒绝一段不对等的关系，需要比对等更大的定力。",
               src="公之未昏于齐也，齐侯欲以文姜妻郑太子忽。太子忽辞。（《左传·桓公六年》）"),
          dict(h="救齐：大败戎师", when="六月",
               ps=["北戎伐齐，齐侯向郑乞师。太子忽帅师救齐，六月大败戎师，获二帅大良、少良，甲首三百。",
                   "胜仗打完，齐人馈饩，让鲁国排定次序，把郑排在末。忽自恃有功，怒——这一怒，后来成了郎之师。"],
               effect="功劳与位次不对等，怒就从这里生。",
               src="郑太子忽帅师救齐。六月，大败戎师，获其二帅大良、少良，甲首三百，以献于齐。（同上）"),
          dict(h="再辞：不以师昏", when="战后",
               ps=["齐侯又请婚。忽固辞。人间其故。",
                   "这回的理由更硬：无事于齐，我尚不敢；今奉君命来救急，若受室而归，是以师昏。百姓会怎么说我？"],
               dlg=[("郑太子忽", "今以君命奔齐之急，而受室以归，是以师昏也。民其谓我何？")],
               effect="知耻：不取。功劳不能换成私利。",
               src="及其败戎师也，齐侯又请妻之。固辞。（同上）"),
          dict(h="大阅：简车马", when="秋八月壬午",
               ps=["鲁国大阅，简阅车马。谷梁另生一义，说这是「以观妇人」——讥其非为军事。",
                   "同一件事，左氏记制度，谷梁记讥刺。"],
               effect="三传异读，正是读《春秋》的乐趣：一个字，三种看法。",
               src="秋，大阅，简车马也。（同上）"),
          dict(h="子同生：问名于申繻", when="九月丁卯",
               ps=["鲁桓公的嫡长子出生，以太子之礼举之：接以大牢，卜士负之，士妻食之。",
                   "公问名于申繻。申繻答：名有五——信、义、象、假、类；有六忌——不以国、官、山川、隐疾、畜牲、器币。",
                   "理由是：周人以讳事神，名终将讳之。名占大物，大物就要为人让路。"],
               dlg=[("申繻", "不以国，不以官，不以山川，不以隐疾，不以畜牲，不以器币。……是以大物不可以命。"),
                    ("鲁桓公", "是其生也，与吾同物，命之曰同。")],
               effect="一个名字，就是一桩制度：晋废司徒、宋废司空、鲁废二山。",
               src="公问名于申繻。对曰：名有五……（同上）")],
    tl=[("婚前", "齐侯欲妻忽，忽辞"), ("六月", "救齐，败戎师"), ("战后", "齐再请婚，固辞"),
        ("九月", "子同生，问名"), ("此后", "忽即位，旋即出奔")],
    after="「在我而已」四字，是这一格的主心骨。忽不是不识抬举，他是知道自己是谁：小国之太子，不能靠大国之婚立身；有功于齐，不能拿功劳换妻室。两辞之后，他的位子反而更干净——虽然他的结局并不好，这是另一回事。",
    howto=["把两次辞婚的理由分开看：第一次是「知分」，第二次是「知耻」。",
           "再读申繻的六忌：为什么国名、官名、山川都不能用？因为「讳」会反过来废掉那个东西。",
           "最后合看两事：辞婚与命名，都是「不让外物定义自己」。"],
    foot="本书按：不以婚姻攀大国，不以大物命己名。能辞的人，才有得选。　润泽说 道可道之左传 · ZZ017")

# ---------------------------------------------------------------- ZZ018
DATA["zz018a"] = dict(
    title="诱杀小子侯",
    sub="鲁桓公七年　·　《左传·桓公七年》　·　一年四事，四条界线各松一寸",
    meta=[("时", "桓公七年春—冬"),
          ("地", "咸丘 / 谷、邓 / 盟、向 / 曲沃—翼"),
          ("人", "鲁桓公、谷伯绥、邓侯吾离、曲沃武公、晋小子侯"),
          ("事", "火田—书名见贱—背盟迁民—诱杀晋君")],
    acts=[dict(h="春二月：焚咸丘", when="七年春二月己亥",
               ps=["放火烧山而猎，叫火田。咸丘是鲁地。经文只四字，传不释。",
                   "不释，也是一种释：此事无可辩，记下来就是戒。"],
               effect="猎有猎的界线：非时非礼，则书。",
               src="七年春二月己亥，焚咸丘。（《左传·桓公七年》）"),
          dict(h="夏：谷伯、邓侯来朝，书名见贱", when="七年夏",
               ps=["谷伯绥、邓侯吾离来朝。诸侯来朝，本应称爵；此书名。",
                   "左氏三字：「名，贱之也。」不是因为他们国小，是因为朝而不由礼。"],
               effect="称名与否，是史官手里的褒贬秤。",
               src="七年春，谷伯、邓侯来朝。名，贱之也。（同上）"),
          dict(h="夏秋：盟、向背盟，王迁其民", when="夏—秋",
               ps=["盟、向二邑向郑求成，转头又背。秋，郑、齐、卫伐之；周王把二邑之民迁到郏。",
                   "不是杀其君，是迁其民——迁民，是把这个地方从地图上抹去的方式。"],
               effect="君违约，民迁徙。这是春秋最常见的一种不公。",
               src="盟、向求成于郑，既而背之。秋，郑人、齐人、卫人伐盟、向。王迁盟、向之民于郏。（同上）"),
          dict(h="冬：曲沃伯诱晋小子侯，杀之", when="七年冬",
               ps=["曲沃一系自桓叔封曲沃，至此数十年，弑君者三。这一次用的是「诱」。",
                   "诱而杀之，兵不厌诈的极致，也是同姓相残的实证——战场上的规则，从此不作数。"],
               effect="「诱」字一出，礼崩就从制度层面落到了手段层面。",
               src="冬，曲沃伯诱晋小子侯，杀之。（同上）"),
          dict(h="四条界线，一年各松一寸", when="全篇",
               ps=["火田——猎的界线；书名——名分的界线；背盟迁民——盟的界线；诱杀——战场与同姓的界线。",
                   "左氏一年只用四件事，不置评。四条线并排放着，读者自己看出方向。"],
               effect="规矩不是一下子断的，是一年一件松掉的。",
               src="四事并记，皆礼崩之迹。（本书按）")],
    tl=[("春二月", "焚咸丘：火田非礼"), ("夏", "谷邓来朝，书名见贱"),
        ("夏秋", "盟向背盟，王迁其民"), ("冬", "曲沃伯诱杀小子侯")],
    after="这一格几乎没有一件「大事」，全是小失。但四条小失并排放着，方向就出来了：猎的界线松一寸，名的界线松一寸，盟的界线松一寸，最后连「不诱杀国君」也松了。六十七年后三家分晋，根在这一年冬天的那一个「诱」字上。",
    howto=["四件事各配一问：谁的界线？谁被越？谁承担后果？",
           "注意「名，贱之也」——史官的褒贬不在议论里，在写法里。",
           "注意「王迁其民」——决策者违约，承受者迁徙，这是读《左传》应记住的一种结构。"],
    foot="本书按：一岁四事，一贱一背一诱，皆礼崩之迹。　润泽说 道可道之左传 · ZZ018")


if __name__ == "__main__":
    only = sys.argv[1:] or list(DATA)
    for k in only:
        n = story(k, **DATA[k])
        print("%s  %d bytes" % (k, n))
