# 中文作者真迹样本库（按 `1A–1C` / `2A–2B` / `3A–3G` 分档）

> 何时读：受命撰写或清洗中文叙事、引语、选项时，按本批指定档位单读对应章节。不必读：只写代码填短字段或只译英文（英文唯一标杆见 `lookup/english-vanilla-benchmarks.md`，本页不含任何旧 MOD 的 AI 英文译文）。

作者原稿的出处见 `nesnd-victoria3` 技能的 `lookup/paths.md`「向谁学」。读作者原作全文：`git show original-20261030:localization/simp_chinese/replace/<文件>`（主要文件：`ce_french_empire_journals_l_simp_chinese.yml`、`ce_cne_events_l_simp_chinese.yml`、`ce_usm_events_l_simp_chinese.yml`）。

---

## 档位 `1` · 社科史学、殖民实务与史传纪事（`1A` / `1B` / `1C`）

### `1A` · 现代社科史学、日志来路、第三地区殖民志、名著百科与外交综述

```yaml
 # [日志正文]（作者原稿 je_ce_unstable_imperium_reason & ce_cne_land_draft_failing_reason）
 je_ce_unstable_imperium_reason: "自1832年拿破仑三世登基以来，好大喜功又思想活跃的第三代波拿巴皇帝在法国内部同时推动多项改革，并在这个过程中激进地对各类“重大工业部门”挥洒税款。似乎只要向工业经济注入足够多的资源，就能让整个法国乃至欧洲自动变成他承诺的“和平且伟大之地”。事实真能如此吗？就算法国真的那么伟大，这个法国中又有没有拿破仑们的位置呢？"
 ce_cne_land_draft_failing_reason: "掌握权力的中华帝国统治集团是以牧氏家族为核心的武勋贵族集团，以及围绕着他们成长起来的一批新派士绅。他们对摧毁了华北秦燕帝国的西秦大革命记忆犹新，因此在一定程度上愿意对社会下层让利以自保。然而，随着时间的推移与势力内部的斗争，理智和恐惧会同时衰退。"

 # （作者原稿 fra_unrest.20.d）
 fra_unrest.20.t: "波旁王室归国"
 fra_unrest.20.d: "自称“拿破仑三世”的路易·波拿巴醉心于他的“工业化”大计。在他浪迹于巴黎上流社会的资本圈子里时，法兰西的农村正在死亡。积功购买田产和农庄的军人因为工业品的冲击而连年亏损，几近破产。\n\n正因如此，乡村中有一种情绪在蔓延，那是一种感到被背叛的情绪。这种情绪在查理十世去世时被有心人利用而达到了一个节点。最终，借查理十世棺椁归葬的契机和保守派、农民抗议的压力，波旁王室的新一代领袖、圣路易的继承者[SCOPE.sCharacter('FRA_ce_bor_leader_scope').GetFullNameNoFormatting]宣布和波拿巴们达成了协定，以放弃“流亡法国王位”为条件回归祖国。\n\n进行了一段时间的准备后，[SCOPE.sCharacter('FRA_ce_bor_leader_scope').GetFullNameNoFormatting]在上星期六抵达巴黎，次日现身圣母院的例行弥撒。尽管提前派驻军警监视和控制，但现场还是引发大批市民围观..."

 # （作者 2026-12-17 原稿 nesnd_yn_food_works_reason，取自源目录现文，不在 tag 里）
 nesnd_yn_food_works: "规模化屯垦地工坊"
 nesnd_yn_food_works_reason: "自西历1817年，远南屯垦地借革命混乱，成功争取自治权以来，中央政府就不断压缩对我们的工业品配给，限制我们和商团的大宗交易。这一方面是为了钳制远南人的经济，防止共和思潮进一步扩散，也是因为战争。\n\n无论如何，这种压力驱使历届远南政府追求工业自给。主要方式就是人为地把松散的殖民地手工业商会、行会用国家资助和组织的方式集中起来。以国家牵头提供土地、商人提供资本购置机器并运营、销售的方式快速催化新型集体工厂。第四代领导人，来自一个商人家庭的民选都督使雷衡有因此制定了名为“大挺进路线”的发展计划。希望能够开启行都司经济的新纪元。"

 # [海外殖民地历史地理与经济价值评述]（作者原稿 YN1_FLAVOR_TEXT）
 YN1_FLAVOR_TEXT: "远南是大明最偏远的行都司，比他更遥远的地方可能是还不入流的昆仑洲（南非）。但远南却也是中国人最早看中的海外仙山。不仅广袤的土地上生长着许多令郎中和学士们兴奋的奇珍异草和新动物，更在过去的二百多年中成长为南明重要的铅、铁矿区。纵使那炎热的内陆沙漠阻滞了定居屯垦的进程，但随着技术进步和中原乱局，远南作为海外乐土的价值必将不断提升。"

 # [虚构学术/文学名著百科词条]（作者原稿 flavorCNE.15.d）
 flavorCNE.15.t: "《北明战国世》出版"
 flavorCNE.15.d: "《[Glossary('glossary_nesnd_beiming_zhanguoshi','北明战国世')]》为北明世界[Glossary('glossary_nesnd_chinese_revolution','中华大革命')]后，中华帝国太祖牧仲棠幼妹牧沐子中晚年所作小说，全书分为五大，十小卷，四百八十回，近二百万字。创作时间长达三十五年。本书中，牧沐子扬弃了章回体小说的格式和对王侯将相的刻板刻画，学习《水浒传》、《聊斋志异》和《西游记》等通俗故事的成功经验，从社会历史的各个阶层、各个人群中塑造人物。用类似近代历史小说的手法了从1408年[Glossary('glossary_nesnd_beiming','北明')]永乐帝暴崩于田猎，直至1835年南北两朝签订《[Glossary('glossary_nesnd_treaty_of_yangzhou','扬州条约')]》划江而治以来，中华大地四百余年的历史。由于本书“承历史之厚重，化小说之灵性”、“既讲述了中国人的英雄气概和成就，又总得使我们晓得旧时代的苦难”、“是任何希望真正了解亚洲现代性成因的必读作”。后世将本书评为“中国五大名著”之一，也是人类历史上最长的小说作品之一。"

 # [阶级利益转移与社会中层心理剖析]（作者原稿 flavorCNE.4.d & 3.d 节选）
 flavorCNE.4.d: "地权革命是经济上的革新，同样也是一项冷酷的政治运动。它要将一整个旧社会窃夺数千年的利益，转移到诞生不过数十年的新贵手中。这一过程不仅仅是金钱赎买就能结束的，必然存在法律机关的追捕、诓骗、来回的争夺、执行者的背叛，甚至是残酷的暴力手段。\n\n这样的过程不仅仅会激怒那些地方乡绅，也会吓到仍处懵懂中的社会中层成员。后者由此就容易被前者纠集，化为前者的马前卒、排头兵了。"
 flavorCNE.3.d: "随着旧宗族和土地不再能锁住农民，无数稚嫩、满是灰土却充满朝气的脸孔源源不断地从郊野涌入城市。他们憧憬新的生活。"

 # [密集文本函数嵌入国际关系与报刊视角陈述]（原版结构参考 je_tsarpoints_button_9_desc）
 je_tsarpoints_button_9_desc: "[ROOT.GetCountry.GetRuler.GetPrimaryRoleTitle][ROOT.GetCountry.GetRuler.GetFirstName]的反动观点，为[ROOT.GetCountry.GetName]赢得了西方报刊眼中“欧洲宪兵”的称号。在[glossary_revolutions_of_1830]期间，[ROOT.GetCountry.GetRuler.GetSheHe]曾向维也纳申请动用俄国军队镇压#b 比利时#!和法国#b 七月王朝#!，却被弗里德里希·威廉国王与梅特涅首相拒绝。[ROOT.GetCountry.GetRuler.GetHerHis|U]的扼制换来的却是波兰血腥的十一月起义，其革命浪潮远及#b 明斯克#!与#b 波多利亚#!。\n\n如今，叛乱与无序在[GetGeographicRegion('geographic_region_europe').GetName]蔓延，[ROOT.GetCountry.GetRuler.GetSheHe]可动用[ROOT.GetCountry.GetRuler.GetHerHis]的[concept_tsarpoints]，再次向那些受困于强加的宪法的正统君主提供武力支持。"
```

### `1B` · 基层经济、产业技术与海事事故短通报

```yaml
 # （原版结构参考 japan_events.34.d）
 japan_events.34.d: "一艘在[SCOPE.sState('whaling_state').GetName]外海航行的船只发现了两头露脊鲸——一头母鲸和一头幼鲸。由于捕鲸季收获惨淡，一支捕鲸队在恶劣天气下冒险出海。据报道，目前已有超过100人失踪。"

 # （原版结构参考 production_tech_events.102.d）
 production_tech_events.102.d: "更稳定的[SCOPE.sGoods('explosives_goods').GetName]研发成功，导致爆炸物材料需求激增。军方和工业部门为争夺生产份额已陷入竞价战。"
```

### `1C` · 汉字文化圈重大朝代更迭 / 宫变史传编年（仅在重大易代节点点名使用）

```yaml
 # （作者原稿 usm_civilwar.1.d）
 usm_civilwar.1.d: "朱班博战死，陈东阳遇刺，邓明舆投效，郑雕锦西奔。就连气吞万里的牧仲棠，也受限于北朝内忿，无暇南顾。金陵大殿上已无人能与郑吴至尊正面交锋。按照中国数千年以来的历史，易姓革命只是早晚的事。但那些或是守旧或是革新的人们却总以为我们这个时代是超越了历史的。但梦想毕竟难以照进现实。\n\n当是时，恰逢吴主诞辰，南京百官不论出身，俱来杭州朝贺。以至于宁王系的明恭宗朝会上唯有故帅朱班博之子，兵部侍郎朱绛臣仍在。如此三日后，吴国辅郝廷疆与吴臣十人入金陵宫城。次日，明恭宗行效尧舜，禅让于吴。郑莒登基称帝，建号大吴。大赦，改元天演，史称天演帝、吴太宗。明恭宗朱阔彬降为明藩王，迁居福建崇明岛。旬月后，阔彬因会饮无度获罪。阔彬大惧，雇民船逃亡东洲。"
```

---

## 档位 `2` · 党派檄文、革命动员与国策演说（`2A` / `2B`）

### `2A` · 意识形态声讨、阵营路线檄文与地缘强权声明

```yaml
 # [反革命神权秩序痛斥民权呓语]（作者原稿 je_ce_bourbon_dynasty_support_reason）
 je_ce_bourbon_dynasty_support_reason: "波拿巴和共和派一样痴迷于“革命”和“民权”的呓语。而这种呓语自诞生之日起带给人类的就只有杀戮、践踏和毁灭。他使君臣反目，使父子相残，使农民和士兵杀害他们的长官，使一国之经济因为罢工和街垒而衰退。基督教文明正在与东方的无神论者进行一场生死竞赛，我们不允许这样的思想继续肆虐。而应该迎接受神圣秩序所命的真王归来！"

 # [激进共和决绝动员]（作者原稿 ce_french_against_dynasty_button_desc）
 ce_french_against_dynasty_button_desc: "要么革命，要么帝制。任何折中都是在麻痹[ROOT.GetCountry.GetAdjective]公民。我们是勇于自立、长于自守的民族，绝不需要威胁我们生活的独治凌驾我上！"

 # [理性宪政蔑视武夫政权蛮横]（作者原稿 je_ce_orleans_dynasty_support_reason）
 je_ce_orleans_dynasty_support_reason: "拿破仑的后裔及其武勋支持者有种天然的蛮横，这种蛮横使其不足以为稳定繁荣的宪政所凭。而当今之寰球乃宪政主义和理性之世界，已非武夫政权所能称霸。更遑论使法兰西领袖西方世界在东西对抗中拔得头筹。"

 # [大国地缘政治利害剖析转强硬遏制声明]（作者原稿 je_ce_block_polish_advance_reason）
 je_ce_block_polish_advance_reason: "1829年的华沙 - 克拉科夫议定书并不符合所有欧洲强权的利益，只不过是欧洲帝国们对东方局势的一次应变。而且随着明国大洲的情况进一步变化，欧洲强权所感受到的东方压力逐渐减弱。而欧洲列强之间的脆弱同盟也随之演变。在这种情况下，我们一定要阻止狼子野心之辈继续纵容波兰这一问题民族在东欧搅扰和平！"
```

### `2B` · 革命危机论述、当庭激愤怒斥与国家使命感召

```yaml
 # [革命低谷期的严峻形势判断与钢铁纪律号召]（真实文献标杆：列宁苏维埃讲话）
 SOV_lenin_speech_sample: "现在，我国革命生活中最困难最艰苦的时期已经到来了。我们面临的任务是坚定不移地竭尽一切力量去进行新的创造性的工作，因为只有钢铁般的坚韧精神和劳动纪律，才能帮助在自己宏伟的革命工作中暂时还孤立无援的俄国革命无产阶级等待解救时刻的到来，等待国际无产阶级来援助我们。——列宁，在莫斯科工人、农民和红军代表苏维埃的讲话"

 # [战败覆灭之际的悲愤政治自白]（作者原稿 usm_civilwar.4.d5）
 usm_civilwar.4.d5: "我们的战线在一场又一场失败中崩溃了。南府的大兵已经掠过我们的领土，夷平了我们的都城。十万人的军队，在不断地抵抗中还是丧尽。[Glossary('glossary_nesnd_beiming_zhanguoshi','北明战国')]四百有余年。那时候的一个大国要灭亡，其势也不过如此。而何况我们是死于自己的忠义之中呢！我们能够自责的，也只是自己过于无能罢了。"

 # [朝臣痛斥傀儡君主丧权辱国、唤醒先祖荣耀]（原版参考 mughal.1.f）
 mughal.1.f: "“看看你！”一位朝臣愤怒地喊道，“看看这里！几百年的权力与荣耀都在此延续！帖木儿的血脉流淌在你的体内！然而你却在这里坐着，顺从地让加尔各答的代理人决定你的继承问题！你难道不是皇帝吗？#bold 伟人应当做伟大的事情！#!”"

 # [宏大探险/国家集权使命感召]（原版参考 expedition_events.501.f）
 expedition_events.501.f: "“先生们，我放在你们面前的是一张不完整的地图。你们中的许多人可能会认出这个三角洲。它是我们所知文明的摇篮之一，但我们知道的太少了。我的打算很简单：我们将深入非洲的心脏，找到其他人曾努力追寻的秘密。”"
```

---

## 档位 `3` · 世界内引语（`.f`）与选项台词（`3A`～`3G`）

> `3G` 的使用边界见 `SKILL.md` §1。

### `3A` · 君主诏敕、神权宣言与东亚仿古奏议

```yaml
 # [欧洲神权王室加冕誓词与专制宣言]（作者原稿 fra_unrest.23.f & 原版 tsarpoints_quote_alexander_iii）
 fra_unrest.23.f: "“神意召叫朕归此圣土，以承法兰西国王之重任。在以如一之天平衡量众多君主与邦国的主的祭坛之前，朕承诺忠于这片土地的宪章、神圣秩序与基督教文明，并再度庄严宣誓致力维护之。”"
 tsarpoints_quote_alexander_iii: "#italic 但在我们巨大的悲痛之中，上帝之声命令我们坚定地承担统治之责，信赖天意，信仰专制权威的力量与真理——我们被召唤去确认并守护这一权威，以造福人民，抵御一切对其的侵犯。#!\n\n——亚历山大三世，#italic 《论不可动摇的专制宣言》#!"

 # [东亚幕府/藩国继统变法奏议（浅近雅正文言）]（作者原稿 flavorJAP_ce.2.f）
 flavorJAP_ce.2.f: "“炎暑方炽，先公大渐，遂至薨逝，举国臣民莫不哀恸。然国势之危，不容久溺于悲。今新公继统，宜振纪纲，讲武备，开学术，察万国之形势，择其长而用之，以富国强兵、再造幕府。此非为一姓之私计，实为日本万世之大策也。”"
```

### `3B` · 华夏政论奏疏、明清思想文献与叙事古诗/歌行

```yaml
 # [凝练四六言政论奏疏与帝王谕批]（作者原稿 flavorCNE.2.f & 3.f）
 flavorCNE.2.f: "民众之利益构建帝国，无能维护者虽强亦亡。 \n——牧仲棠《巡海河谕臣十句》"
 flavorCNE.3.f: "各尽所能，自由意志。国抒民愿，众建帝国。 \n——查万方《众人授权为帝命疏》"

 # [明清激进政论原典摘引]（作者选本 usm_civilwar.8.f）
 usm_civilwar.8.f: "上古圣人与龙蛇虎豹争而胜之，尧舜与洪水争而胜之，汤武与桀纣争而胜之，盖龙蛇虎豹洪水虽毒，不若心之神也。桀纣虽暴，不若心之强也。\n——《潜书》唐甄"

 # [跨文化叙事七言歌行 + 具名虚构通俗演义篇目出处]（作者原稿 usm_civilwar.2.f & flavorCNE.15.f）
 usm_civilwar.2.f: "哀哉普世穆斯林，王者不出大地分。此起彼落英雄陨，横行无忌暴君多。破碎山河鞑靼马，荼毒生灵不信者。命数无常星如流，万姓同心盼大国。\n——《[Glossary('glossary_nesnd_near_western_wars','近西战争')]史通俗演义·土耳其酒徒阿里对吴国商人的歌唱》"
 flavorCNE.15.f: "燕明倾颓日月尽，诸候作乐春秋吟，霸主分国东风紧，逐鹿大将堆骸骨，襄阳梦华花落屏。\n——《[Glossary('glossary_nesnd_beiming_zhanguoshi','北明战国事')]》开篇词"
```

### `3C` · 街头歌谣、民谚与市井连珠呼喊

```yaml
 fra_unrest.13.f: "“小小拿破仑，治国靠佞臣。岛夷非正主，依旧让民权！”"
 flavorCNE.4.f: "天杀尤无奈，地卷不能逃。岁末小积蓄，官人何忍收？"
 fra_unrest.8.f: "“屋倒会管，水臭会管，太热会管，太冷会管，传染病会管，黑中介会管，欺行霸市也会管！陛下也是我们的人啊！”"
```

### `3D` · 真实名著引语、报刊头版节选与街头群体对峙

```yaml
 fra_unrest.2.f: "“...法律庄严地平等禁止富人和穷人睡桥洞、乞讨、偷面包...”——《红百合》阿纳托尔·法朗士"
 fra_unrest.3.f: "“民族的存在，是每日的公民投票。”——《什么是民族？》欧内斯特·勒南"
 fra_unrest.12.f: "无冕之王已经去世了，但几乎没有人准备像以前那样哭泣。成千上万的人呼吁流亡国外的国王的遗体回到法国安葬。“传统，”他们说。另外成千上万的人发誓要焚烧尸体。“霍乱，”他们说。"
 fra_unrest.10.f: "#bold [SCOPE.sCharacter('partisan_character').GetFullNameNoFormatting]：“我一片赤诚之心，朝向[SCOPE.sCharacter('partisan_character').GetCustom('french_dynasty_name')]。但就近日来各个大学发表的统计数据来看，我们社会上的很多现象实在不能说是合乎情理...”#!\n\n[SCOPE.sCharacter('partisan_character').GetFullNameNoFormatting]，作为一名多产的君主派人士和[SCOPE.sCharacter('partisan_character').GetInterestGroup.GetNameNoFormatting]政治人物，长期以来发表的文字和宣讲都以呼吁和解而著称，极少表达自己对实际政策的批判。[SCOPE.sState('capital_scope').GetCityHubName]的人们对[SCOPE.sCharacter('partisan_character').GetLastNameNoFormatting]今天早上的宣言，既有持支持态度的，也有发表诽谤之声的。（下接第二页）"
```

### `3E` · 事件选项台词（立国/共和口号 · 史传浩叹 · 朝堂决断 · 当权者冷幽默）

```yaml
 # 立国与共和热血口号（作者原稿）
 usm_civilwar.2.3: "愿死国广大之光夏，不生奉裂土之帝王！国人万岁！共和万岁！"
 ce_culture_event.1.1: "万族共合，大国堪成！"
 fra_unrest.23.1: "圣路易的继承人万岁！"

 # 旁观者/幕府人物史传式浩叹（作者原稿）
 usm_civilwar.2.4: "以下臣凌迫上主，乃是战国乱世的开端。郑家的豪气终于也凋零了啊。"

 # 朝堂拍板决断（作者原稿）
 flavorCNE.2.1: "承认营产权，准设特许军州。"
 flavorCNE.13.2: "南方未定，西秦扰攘。当立长君！"
 flavorCNE.4.1: "胡言乱语，正不必忧心。"
 flavorCNE.4.2: "风头正盛，需暂避锋芒。"

 # 当权者傲慢与黑色幽默（作者原稿）
 fra_unrest.16.1: "有人要被畏罪自杀了。"
 fra_unrest.13.2: "他们骂小拿破仑跟我[SCOPE.sCharacter('ruler_of_france_character').GetFullNameNoFormatting]有什么关系？"
 flavorCNE.5.2: "彼等有何能耐？翻天了不成？"
```

### `3F` · 下属外交 / 军政实务进言

```yaml
 # [下位外交官/幕僚呈递地缘防务建言]（原版参考 persia_events.6.f）
 persia_events.6.f: "“我，您卑微的仆人，以及在场的其他先生们认为，如果有敌对势力试图从西方入侵印度，那么它们将会通过波斯，因此也会通过赫拉特。因此，我们敦促考虑这样一个选择，即以武力威胁作为后盾，要求波斯立即从该城市撤军。”"
```

### `3G` · 原版式现场侧写与机锋对白

> 原样摘自 Victoria 3 原版中文（`game/localization/simp_chinese/`）。

```yaml
 # [面对警察盘问的冷幽默地下革命者]（原版 cultural_renaissances_events.10.f）
 cultural_renaissances_events.10.f: "“您完全误会了。我是个收集童话的人。那些什么社会讽刺，害得这些书被没收的东西，我压根没看出来。”\n\n“那这张胶版呢？”\n\n“印更多童话。就这么回事。”"

 # [议会刺刀威胁下的沉默侧写]（原版 tsarpoints_events.9.f）
 tsarpoints_events.9.f: "年轻的牧师抬起头，目光扫过整个房间。亲俄派代表团形形色色，尽是些教士。许多人无疑已被列入了莫斯科的某份薪水册中，但其中也不乏真正的虔信者。\n\n即便如此，他估量着，亲俄派也许还是可以被投票否决的。但当他匆匆瞥向岗哨——那里，一名顿河哥萨克团的士兵故意当众磨着自己的恰希克刀——这让他意识到这个想法根本不切实际。不，投票结果不会如他所愿，但他愿如古代殉道者一般，绝不在信念上妥协。后果如何，悉听尊便。"

 # [大罢工冲击殖民官僚的荒诞对白]（原版 india_non_cooperation.3.f）
 india_non_cooperation.3.f: "职员气喘吁吁地冲进执法官办公室，“先——先生！”他结结巴巴说道，“他们都停止工作了，先生！”\n\n老执法官皱起眉头，“谁停止工作了？”\n\n“所有人，先生，[SCOPE.sState('hartal_state').GetNameNoFormatting]的所有人！”\n\n“我的天！这是#italic 允许#!的吗？”"

 # [外交官读紧急电报时的心理温度骤变]（原版 lusofonia.4.f）
 lusofonia.4.f: "大使读着电报，脸微微抽动了一下。屋里太冷了。壁炉在粉色大理石炉膛后熊熊燃烧，但他已感受不到暖意。\n\n“别在这儿，”他对空荡荡的房间说道，“别是现在。别是这种方式。已经过去太久了……”\n\n某种炽热的感觉取代了寒意。他站起身，大步穿过房间，猛地推开了门。"

 # [革命者识破政客篡夺果实 / 起义失败听窗外军靴声]（原版 spain_provisional_government.11.f & 5.f）
 spain_provisional_government.11.f: "“真是有趣啊，”抄写员说道，“#italic [SCOPE.sCountry('spain_scope').GetRuler.GetLastNameNoFormatting]先生#!似乎想要成为加里波第。”\n\n他焦躁的手指与缓慢而谨慎的语调形成鲜明对比。那双手在纸角上反复折叠，发出细微的沙沙声。\n\n对弗朗西斯科而言，这一切再合理不过。他知道他的同志也明白。“他们想篡夺我们的事业。他们把伊比利亚视作新的德国，或新的意大利。他们知道我们渴望一个自由的伊比利亚，却不懂‘自由’为何物，于是这词在他们的视野中渐渐消失。他们终将明白，对人民而言，这个词的意义远不止多出一块土地。”"
 spain_provisional_government.5.f: "街道上挂满了红黄相间的彩带，但却一个人影都没有。弗朗西斯科把额头贴在满是灰尘的窗玻璃上，左顾右盼。另一间房里印刷机的噼啪声淹没了他的思绪。越是想清楚，越是深陷无底的黑暗。\n\n“他们还指望会有人庆祝吗？”他问道。“该死的，他们这些叛徒，这些掘墓人……该死！”\n\n远处响起了军号声，随之而来的是整齐的军靴脚步声。"

 # [日常婚俗对话折射城乡与部族法权冲突]（原版 lands_of_anarchy.1.f）
 lands_of_anarchy.1.f: "“……再说，要这么多彩礼可不太符合传统，也很失礼。要是她坚持我侄子就不娶了。”\n\n“艾拉德，我的老朋友，你什么时候按照城里人的习惯来评判我们的婚约了？我这辈子可没听到过有谢赫限制新娘向新郎讨要彩礼。”\n\n看到自己的尝试失败了，艾拉德长老重新考虑了他的选择。"
```

---

## 作者认可的文风实例（不要照抄）

> 不是作者手写，是写手交稿后作者点名认可的，各条写明日期和原话。只当实例看，不照抄：别的事件各写各的冲突，不套它的结构、物件和句子。

```yaml
 # [冲突事件：属地民众抗议汉化政策]（源目录现文 nesnd_nanyang.23；作者 2026-12-24：「这个事件写的非常好。就是我要的冲突事件的效果。」）
 nesnd_nanyang.23.t:0 "[SCOPE.sCulture('nesnd_ny_protest_culture').GetName]人群抗议汉化政策"
 nesnd_nanyang.23.d:0 "[SCOPE.sState('nesnd_ny_protest_state').GetName]的[SCOPE.sCulture('nesnd_ny_protest_culture').GetName]人群因[SCOPE.sCountry('nesnd_ny_protest_overlord').GetName]近期推行的汉化政策发起了抗议。他们发现自己的孩子被迫开始改变平时所说的话，周围的公文也变成了[SCOPE.sCountry('nesnd_ny_protest_overlord').GetGovernment.GetName]的文字，这极大地增加了他们日常生活的不便，同时也让许多因循守旧或是热爱本族文化的人十分愤怒。"
 nesnd_nanyang.23.f:0 "[SCOPE.sState('nesnd_ny_protest_state').GetName]的街头浓烟滚滚，贴满新公文的告示牌被整块拽倒砸碎，撕扯下来的纸页在火堆里烧得噼啪作响。愤怒的[SCOPE.sCulture('nesnd_ny_protest_culture').GetName]人冲垮了路口的木栅栏，同持棍阻拦的守卫激烈扭打，飞掷的石块接连砸在地方公署的门窗上。\n\n“满街的公文全换成了[SCOPE.sCountry('nesnd_ny_protest_overlord').GetName]的字，现在连我们的孩子开口说句家里话都不许！”有人踩在掀翻的木牌上，挥着折断的木棍嘶声怒吼，“他们还指望我们低头认命吗？把这些硬塞过来的东西全烧干净！”\n\n前排的守卫被汹涌的人潮逼退回门内，随之而来的是擂鼓般的撞门声与震耳的呐喊。"
```

---

## 界面短字段真迹（简表；完整 121 条原版 + 原作双语实例见 `lookup/mode-4-ui-short-fields.md`）

| 键 | 作者原文 | 注 |
|---|---|---|
| `fra_unrest.4.t` / `flavorCNE.4.t` | `异梦同床` / `“万民书”` | 成语点题 / 点出文书 |
| `ce_french_support_dynasty_button_desc` | `波拿巴的道路是[ROOT.GetCountry.GetAdjective]民族团结和繁荣的唯一办法。` | 阵营按钮 |
| `ce_french_freeze_republican_movement_with_institution_2_desc` | `面包和马戏永远不过时。` | 政治讽刺 |
| `ce_french_republican_hit_economy_desc` | `正义的事业总不缺支持者。` | 阵营口号 |
| `ce_french_stability_increase_50_tt` | `稳定度变化：#g +50#!` | 数值提示 |
| `ce_republican_power_20` | `共和呼声进度达到#g 20%#!进度` | 进度条件 |
| `push_land_reform_forward_15` | `#BOLD 地权革命#![concept_journal_entry]的进度#bold 增长15点#!` | 进度变化 |
| `FRA_ce_french_internal_victory` / `ce_lose_the_monarchist_way` | `拿破仑繁荣` / `君主主义下水道` | 修正名 |
