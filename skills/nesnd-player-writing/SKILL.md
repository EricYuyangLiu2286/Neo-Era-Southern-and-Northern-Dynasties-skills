---
name: nesnd-player-writing
description: 为 NESND／北明世界撰写或修订中英文玩家文本，包括日志、选国界面描述（_lobby）、事件、按钮、进度条、提示和修正名。修复或新内容任务里只要新写、改写玩家看到的文字，也用本技能。按中文作者真迹分档（1/2/3）与 100% Victoria 3 原版母语英文双轨落笔，使用 Victoria 3 动态本地化。不用于列传或脚本验证。
---

# NESND 玩家文字

本技能管玩家在游戏里读到的中英文字：日志、事件、按钮、进度条、提示和修正名。脚本、作用域，以及字段在界面上的位置使用 `nesnd-victoria3` 技能。按第 2 节只读本次需要的文件。

## 1. 硬规则

- **中文玩家文字绝对禁止使用分号“；”。** 作者 2026-11-11 硬性要求，没有例外（引文古籍中的分号也一律改句号“。”）。并列或转折改用句号分句，或用逗号加连词。交稿前逐键检索“；”。英文 `l_english` 可正常使用英文分号 `;`。
- **英文双轨铁律与英式拼写。** MOD 源目录中既有的 `l_english` 均为旧 AI 代理译文，**严禁作为英文文风样本**（仅从中查核专名既定译法）。英文 100% 对标 Victoria 3 原版母语英文（[english-vanilla-benchmarks.md](lookup/english-vanilla-benchmarks.md)），采用英式拼写（作者 2026-11-12 定，核对表见 [fields.md](references/fields.md)）。**严禁遇到古诗、文言奏议或长段落时用 `...` 偷懒截断。**
- **中文按场景分三档，不搞一刀切。** 依文本位置与说话人身份选档（细则见 [voice.md](references/voice.md)，真迹样本见 [author-samples.md](lookup/author-samples.md)）：
  - **档位 `1`（社科史学与短促政报 `1A–1C`）**：中立事件 `.d`、日志 `_reason`、`_lobby`、词条与实务通报；`1C` 仅限汉字文化圈重大易代/宫变事件点名使用史传编年。
  - **档位 `2`（党派檄文与危机演说 `2A–2B`）**：鲜明阵营声讨、路线檄文、革命危机动员与领袖号召，解除禁排比与禁感叹限制。
  - **档位 `3`（世界内 `.f` 与选项台词 `3A–3G`）**：君主诏敕与东亚奏议（`3A`）、华夏奏疏与歌行（`3B`）、街谣民谚（`3C`）、真实引语与报摘（`3D`）、选项台词（`3E`）、军政实务进言（`3F`），以及**仅限 `.f` 风味栏的现场微镜头（`3G`，严禁越界写进 `.d` 正文）**。
  - 无论哪一档，**严禁为仿古而漏字、截词或硬省主语、宾语**。
- **大段叙事由作者写，代理留 TODO**（作者 2026-12-05）。没有既定设计的新内容，代理只写短字段：各类对象的名字、提示、按钮与选项的效果和条件说明、进度条名与明细行、状态短句、结局条件说明，中英文都写。叙事字段，即日志的 `desc`、`reason`，事件的 `.d`、`.f`，以及其他任何讲故事、讲背景的大段文字，代码照常引用键，中英文 yml 都只写 `TODO`。每个 TODO 在本任务工作台报告目录的 Word 文件（`.docx`）表格里记一行，列为：序号、所属对象（游戏内显示名和代码键）、字段、本地化键与所在 yml、何时出现、剧情要点、中文、英文。剧情要点只写脚本实际做了什么、涉及哪些国家和人群，不替作者拟句子；中文、英文两栏留空。作者填好后，照原文写入中英文 yml。作者原作已有文本的内容不急着写文字，先做代码。
- **日志正文和事件正文只讲故事和背景**（作者 2026-11-28）。按钮、结局和效果留给提示与结局面板，不在正文预告，也不借朝中各派之口复述。不列数目代替叙事。外来征服写出掠夺、征税、废黜和亡国的分量。细则见 [fields.md](references/fields.md)。
- **不编造、守客观边界。** 不替玩法数值编理由，不预设脚本未检查的剧情事实，国家用动态国名，不用公文黑话，非汉字文化圈禁混入中国旧制词。边界规则见 [no-invention.md](references/no-invention.md)。
- **文字里指称游戏对象用文本函数。** 脚本实际作用于的人口职业、利益集团、文化、宗教、法律、建筑、商品、科技、机构和别国，都用函数取名，叙事文字也一样，泛指才写普通词。写法与易错概念使用 `nesnd-game-concepts` 技能（作者 2026-11-16 定）。
- **既有定译与成对对齐。** 不改既有译名和名词；作者的改稿优先。修稿以源目录现文为底本。作者改了成对文字中的一条（如 `_lobby` 与 `_reason`），另一条要按作者的版本对齐立意、语气和事实。**代理旧稿只能取事实，不能照句改写。**
- **玩家显示的三条硬规定**（作者 2026-11-17）：条件写成具名提示，不留“国家有/没有相关变量”；每个按钮和选项的效果栏都要有一句实际结果；每个非隐藏事件都有中英 `flavor`。全文与正反例见 `nesnd-victoria3` 技能的 `references/journal-display.md` §0，交稿前对照自查。
- **格式、路径与编码。** 改稿逐键保留函数、作用域、共用键、数字、格式参数和颜色；双引号值内换行一律写 `\n`（严禁真回车）；两种语言各自保持键唯一、UTF-8 with BOM（`utf-8-sig`）和正确语言头（[dynamic-loc.md](lookup/dynamic-loc.md)）。新键写进同一主题已有的 yml，不为一批新键新建文件（作者 2026-12-08）；本地化文件只在 `localization/simp_chinese/replace/` 与 `localization/english/replace/` 下（作者 2026-11-22）。
- **交稿前连读整批，再跑检查。** 同一批条目连起来读一遍，排查同质标题与重复收尾。然后运行 `python scripts/cliche_check.py --keys <键名正则>`（在源目录运行），命中套式、UI 黑话或英文截断的逐条改，或在交付说明里写明为何保留。
- 不用于人物列传（另用 `beiming-biography`），不做脚本验证（归 `nesnd-victoria3`）。

## 2. 路由表（按分工只读本次需要的文件）

`references/` 是规则与做法，`lookup/` 是样本与函数。

| 任务类型 | 必读 | 按需可选 |
|---|---|---|
| **写代码只填短字段**（标题 / 按钮 / Tooltip / 进度条 / 选项 / 修正名） | [fields.md](references/fields.md)、[dynamic-loc.md](lookup/dynamic-loc.md) | 1.15 界面位置：`nesnd-victoria3` 技能的 `lookup/journal-ui.md` |
| **受命撰写或清洗中文叙事文本**（`_reason` / `_lobby` / `.d` / `.f` / 词条） | [voice.md](references/voice.md)、[no-invention.md](references/no-invention.md)、按本批档位单读 [author-samples.md](lookup/author-samples.md) 对应 `1` / `2` / `3` 档段落 | [fields.md](references/fields.md)；设定：`nesnd-victoria3` 技能的 `lookup/canon/` |
| **英文对译与英文审校** | [fields.md](references/fields.md)（英文与拼写段）、[english-vanilla-benchmarks.md](lookup/english-vanilla-benchmarks.md) | [dynamic-loc.md](lookup/dynamic-loc.md) |
| **动态国名、实时读数、概念、颜色** | [dynamic-loc.md](lookup/dynamic-loc.md) | 作用域与保存对象：`nesnd-victoria3` 技能的 `references/script-safety.md` |
| **南北朝制度与称谓** | `nesnd-victoria3` 技能的 `lookup/canon/north-south-institutions.md` | — |
| **找旧素材** | [退役本地化](resources/unused_localisations/README.md)：按逐键来源辨认作者、代理与原版文字，再核对现行设定和脚本 | — |
