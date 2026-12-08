# 英文对译唯一标杆库：100% Paradox Victoria 3 原版母语文本

> 何时读：将定稿中文翻译为 `l_english` 或审校英文文本时必读。不必读：只写中文草稿或只改中文短字段。
> **核心铁律**：MOD 现有 `l_english` 均为旧 AI 代理产出，**严禁模仿**（仅查核专名既定拼写）。英文行文节奏、词汇密度与时代质感 **100% 对齐以下 Victoria 3 原版母语范本**，同时统一采用英式拼写（`colour`, `honour`, `defence`, `recognise`, `travelled`, `amongst`）。**严禁对中文古诗、文言奏议或长段落做省略号 `...` 截断偷懒！**

---

## 1. 对应档位 `1`（历史政治叙事、外交综述与短促实务 `.d`）

```yaml
 # [带密集动态函数的政局与外交史述评]（Vanilla ip5_02_l_english.yml）
 je_tsarpoints_button_9_desc: "The reactionary outlook of [ROOT.GetCountry.GetRuler.GetPrimaryRoleTitle] [ROOT.GetCountry.GetRuler.GetFirstName] has earned [ROOT.GetCountry.GetName] the moniker of 'Gendarme of Europe' amongst the Western press. During the [glossary_revolutions_of_1830], [ROOT.GetCountry.GetRuler.GetSheHe] petitioned Vienna for the use of Russian forces to crush #b Belgium#! and the French #b July Monarchy#!, only to be refused by King Friedrich Wilhelm and Chancellor Metternich. [ROOT.GetCountry.GetRuler.GetHerHis|U] restraint was rewarded with the bloody November Uprising in Poland, which brought revolution as far as #b Minsk#! and #b Podolia#!.\n\nNow, as mutiny and lawlessness spreads throughout [GetGeographicRegion('geographic_region_europe').GetName], [ROOT.GetCountry.GetRuler.GetSheHe] may employ [ROOT.GetCountry.GetRuler.GetHerHis] [concept_tsarpoints] to once more offer up [ROOT.GetCountry.GetRuler.GetHerHis] forces to those rightful sovereigns who find themselves imprisoned by imposed constitutions."

 # [兴衰沧桑与战略地理评述]（Vanilla sphere_of_influence_persia_l_english.yml）
 persia_resettle_merv_button_desc: "Once seen as the capital of the eastern Islamic world, and sporting a population of near half a million, #bold Merv the Great#! has since fallen on hard times. Following centuries of decline, in the late 18th century Merv would be razed for good by Shah Murad of Bukhara, who broke the dams sustaining the oasis and transplanted tens of thousands of its [SCOPE.sCulture('persian_culture').GetName] inhabitants to [GetStateRegion('STATE_UZBEKIA').GetName].\n\nNow, only sparse ruins remain, with [SCOPE.sCulture('turkmen_culture').GetName] tribes grazing livestock in the decrepit corpse of the old city. Restoring it will not be an easy task, but restore it we shall."

 # [短促精准的实务/技术/事故通报 .d]（Vanilla ep2_03 & content_4）
 japan_events.34.d: "A boat sailing off the coast of [SCOPE.sState('whaling_state').GetName] has spotted two right whales—a mother and a calf. Driven by desperation after a season of poor catches, a whaling group has ventured out to sea despite bad weather conditions. More than 100 people have been reported missing."
 production_tech_events.102.d: "The development of more stable [SCOPE.sGoods('explosives_goods').GetName] has led to an uptick in demand for explosive materials. Our military and industrial sectors have entered a bidding war to secure shares of our production."
```

---

## 2. 对应档位 `2`（激昂质问、国家雄心与远征动员）

```yaml
 # [当庭激愤痛斥与唤醒血脉荣耀]（Vanilla ip2_mughal_l_english.yml）
 mughal.1.f: "'Look at you!' thundered the courtier, exasperated. 'Look at this place! Hundreds of years of power and glory rest here! The blood of Timur courses through your veins! Yet here you sit, meek, and let some agent in Calcutta name your own succession! Are you not an emperor? #bold Great men must do great things!#!'"

 # [执政者宏大集权与历史使命宣告]（Vanilla sphere_of_influence_persia & content_101）
 greater_khorasan_button_desc: "While [SCOPE.GetRootScope.GetCountry.GetAdjective] claims to Greater Khorasan stretch back millennia, in recent centuries our control of the area have ranged from loose to nominal. Nader Shah's eastern campaigns briefly saw the restoration of Persian control to Khorasan, but his achievements proved fleeting and would not outlast his reign.\n\nWhat Nader Shah begun, [ROOT.GetCountry.GetRuler.GetPrimaryRoleTitle] [ROOT.GetCountry.GetRuler.GetFirstName] shall finish, with a grand campaign that will see Persian rule restored in the east for perpetuity. [GetStateRegion('STATE_HERAT').GetName], the Pearl of Khorasan and our key to the east will serve as the lynchpin of this great undertaking."
 expedition_events.501.f: "'Gentlemen, I put before you an incomplete map. Many of you nautically inclined fellows may recognise this delta. It is one of the very cradles of civilization as we know it, yet we know too little. What I propose is simple: we shall strike deep into the heart of Africa and find the secret many others have searched for.'"
```

---

## 3. 对应档位 `3A / 3B`（文言奏议、君主诏敕与古诗/歌行全译标杆）

> **译法准则**：不用生僻难懂的古英语（不用 `thee/thou/hath`），而是采用 **19 世纪维多利亚时代国务文书体与汉学经典译体**：
> - **君主诏敕 (`3A`)**：使用皇家复数 `We / Our / Us`、`Divine Providence`、长从句庄重结构。
> - **东亚文言奏议/先贤典故 (`3A` / `3B`)**：参照下方原版大盐平八郎檄文 `tenpo_events.2.f`（同含“汤武”“孔孟”典故）——用 `Though we do not have the might of Tang and Wu, nor the virtue of Confucius and Mencius... for the sake of the realm... We shall...` 的庄严均衡句式完整译出每一层意思。
> - **古典诗词与叙事歌谣 (`3B` / `3C`)**：参照下方原版波斯诗谣 `persia_events.2.f` / `3.f`——分行排版（`\n`）加 `#italic ...#!`，重意象对仗与节奏重音，不硬凑拙劣尾韵，更严禁截断。

```yaml
 # [君主神权专制诏书]（Vanilla ip5_02_l_english.yml）
 tsarpoints_quote_alexander_iii: "'#italic But in the midst of Our great sorrow, the Voice of God commands Us to stand firmly to the work of Rule, in trust in Divine Providence, with faith in the power and truth of Autocratic authority, which We are called to affirm and to guard for the people’s good against every encroachment upon it.#!'\n\n— Alexander III, #italic Manifesto on Unshakeable Autocracy#!"

 # [东亚汉文檄文/奏议英译标杆（含汤武、孔孟典故）]（Vanilla ep2_02_l_english.yml）
 tenpo_events.2.f: "'Though we do not have the might of Tang and Wu, nor the virtue of Confucius and Mencius, there is no help for it: for the sake of the realm, we have resolved to act—despite the curse it may bring upon our own bloodline.\n\nWe shall punish and execute the various officials who torment and distress the common people, and following that we shall likewise punish and execute the wealthy townsmen of Osaka who have grown fat on extravagance.\n\nThen the gold, silver, and coins they have stored away in hidden vaults, and the rice bales they have concealed in their storehouses and estates, will be distributed and allotted.'\n\n—Ōshio Heihachirō, #italic Excerpts from Manifesto#!"

 # [东方古典诗铭与悲歌英译标杆]（Vanilla sphere_of_influence_persia_l_english.yml）
 persia_events.2.f: "#italic 'Consider this world an ocean,\nAnd Khorasan an oyster within.\nAnd the city of Herat,\nThe pearl in its midst.'#!"
 persia_events.3.f: "In pained rhythmic steps, the chained make their way across the Karakum desert; its great silence broken only by the occasional jeer of their Turkmen captors, and their own plaintive cries;\n\n#italic 'The alaman have taken us,\nPoor, poor Qizilbash!\nAnd carry us, and carry us,\nIn iron and chains, in iron and chains\nTo Gurgench and Bokhara.'#!"
```

---

## 4. 对应档位 `3E / 3F / 3G`（外交公牍进言、干脆选项与 `.f` 现场微镜头）

```yaml
 # [3F 恭谨而强硬的下属外交呈文]（Vanilla sphere_of_influence_persia_l_english.yml）
 persia_events.6.f: "'It is of the opinion of I, your humble servant, and of the other gentlemen present, that should an enemy power attempt an invasion of India from the West, it would do so by way of Persia and therefore Herat. Thus, we urge you to consider the option of demanding an immediate Persian retreat from the city, under the threat of an armed response.'"

 # [3E 干脆利落、带铁血分量的选项台词]（Vanilla sphere_of_influence_persia_l_english.yml）
 persia_events.6.b: "That city is not worth the bones of a single British grenadier."
 persia_events.3.a: "Let us show these raiders Persian steel."
 persia_events.5.a: "Bismillah, unshackle every Persian found."

 # [3G 现场微镜头、克制白描与机锋对白（仅限 .f）]（Vanilla ip5_06 / ip5_02 / ip4_misc_01 / persia）
 cultural_renaissances_events.10.f: "'You are quite mistaken. I am a collector of fairy tales. The supposed social satire that led to these works being confiscated is quite lost on me.'\n\n'And the hectograph?'\n\n'To print more fairy tales. Nothing more.'"
 tsarpoints_events.9.f: "The young priest raised his head, and gazed across the room. The Russophile delegation was an eclectic collection of men of the cloth. Many, no doubt, had their names penned on some Moscow payroll, but there was also no lack of true believers to be found in their midst.\n\nEven then, he estimated, the Russophiles could possibly have been voted down. But a hurried glance over towards the guardhouse, where a man of some Don Cossack Regiment demonstratively sharpened his shashka highlighted the impossibility of the notion. No, the vote would not go his way, but like the martyrs of old he would not compromise on his convictions. Consequences be as they may."
 lusofonia.4.f: "The Ambassador's face twitched as he read the telegram. It was too cold. The fireplace blazed behind its pink marble hearth, but he could no longer feel it.\n\n'Not here,' he said to the empty room. 'Not now. Not like this. It's been far too long...'\n\nThe cold was replaced by something white-hot. He stood up, strode across the room, and flung open the door."
 spain_provisional_government.5.f: "The street was lined with red-and-yellow streamers, yet there was no one to be seen. Francisco pressed his forehead against the dusty window, looking this way and that. The clattering of the press in the other room filled his ears, drowning out his thoughts. All the better, for to capture them and take a solid look would only send him further into the abyss.\n\n'Did they expect a celebration?' he asked. 'Damn them. Those traitors, gravediggers... damn them!'\n\nFar away, a military trumpet sounded, and then the pattering of boots."
 persia_events.5.f: "'Agha, years back, while on assignment, I stood in a Bukharan bazaar observing the sale of a young Persian girl—lost in grief and treated with the grossest brutality by her master.\n\nThen I was powerless. A stranger in their lands, without the means to ransom her. My heart burned, and I became nothing. \"Inshaallah\" I swore, \"a day will come\".'"
```
