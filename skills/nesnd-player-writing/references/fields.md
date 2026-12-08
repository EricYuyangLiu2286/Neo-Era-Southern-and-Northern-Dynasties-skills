# 按字段落笔、写后结构核对与英式拼写

> 何时读：编写或修改任何 UI 短字段（日志名、状态行、进度条、按钮、条件与效果提示、修正名、事件标题与选项）、按字段核对叙事边界，或撰写/核对英文时。不必读：只查中文叙事样本（读 `lookup/author-samples.md`）。短字段语感与原版按钮冷却/一次性机制实核直接读 `lookup/mode-4-ui-short-fields.md`；字段在 1.15 界面中的位置与条面尺寸见 `nesnd-victoria3` 技能的 `lookup/journal-ui.md`。

## 1. 按玩家看到文字的时点落笔

标题点明具体冲突或意象。事件正文写已经发生的事：谁提出什么、凭什么能做到、谁承担代价。风味段可用有出处的引文、世界内文书或现场微镜头（`3G`）；人物判断与旁白分开。选项写实际行动，效果提示告知成本、时长、条件与风险，不在风味段堆变量。

| 字段 | 写法 |
|---|---|
| 日志 `_reason` | 只讲故事和背景：这个国家怎样走到今天、谁对它做过什么、局势现在怎样（作者 2026-11-28）。按钮、结局和效果由按钮提示与结局面板显示，正文不预告，借朝中各派之口把几条出路及其得失讲一遍也算预告。不拿数目清单代替叙事。写外来征服和殖民统治要写出掠夺、征税、废黜君主、吞并国土的分量；被并入他国就是亡国，不写成平等结盟或商议并购。不写规则、条件与读数。 |
| 选国描述 `_lobby` | 选国界面悬停「特有日志条目」时显示（原版样例 `je_warlord_china_lobby`、`je_consolidate_afghanistan_lobby`）。两三句，写这个国家开局时身处的历史与困境，不复述日志规则和胜负条件。没有国家作用域，国名用 `$nesnd_lobby_name_<tag>$`（全局变量在源目录 `common/history/global/nesnd_lobby_names.txt` 设置，新国家照样补一行）。 |
| 事件 `.t`、`.d`、`.f` | 标题简洁点题。正文分清提案、答复与已经发生的结果。引文可以用有出处的诗文、文书或现场侧写（`3G` 仅限 `.f`，严禁写进 `.d`）；拟作台词须归于场中人物，署名的引文须有依据。 |
| 选项、按钮及 `_desc` | 以作决定者的口吻表明选择、理由或条款。按钮名用短功能词，不写句子；按钮说明和悬停只写条款与效果，不加动机描写。外交和公款事项写明对象、权限、用途。多枚按钮共用一键，逐一代入联络、暂停、恢复等实际操作核对。短字段实例及 1.15 原版按钮冷却与一次性写法见 `lookup/mode-4-ui-short-fields.md`。 |
| 进度条条面（顶层 `desc`） | 顶层 `desc` 只放单行短指标名和读数；长句规则与满条后果放进状态行，或用 `#tooltippable` 挂在条面悬停。周期条目的 `desc` 显示为“+1.00从〈条目〉开始每月”，写成短句。实例见 `lookup/mode-4-ui-short-fields.md` §3。 |
| 条件、效果、状态行 | 写明读数、门槛、期限和生效时点。原生条件已有清楚提示时避免重复。状态行只报告脚本已经检查的条件。结案行说明具体终止或完成了哪项事务。修正名宜短。实例见 `lookup/mode-4-ui-short-fields.md` §2、§5、§6。 |

**条款与剧透。** 合邦来文要保留王公所得年金以及对土地与人民管辖权的移交，两项都是签约依据。提案用“请求”“拟”“若获准”交代条件，获准、失地或失败的实际结果留在答复与结案。持续显示的日志还须适用于政策或政体改变后的局面。

## 2. 写后结构核对清单

短字段（日志名、状态行、进度条、按钮、条件与效果提示、修正名、事件标题与选项）的语感直接读取 `lookup/mode-4-ui-short-fields.md` 中的原版与作者原作真迹。写完或改完一批键值后，逐项执行以下三项结构核对：

- [ ] **`scripted_progress_bars` 顶层 `desc` 只放短指标名和读数**（依据：`nesnd-victoria3` 技能 `lookup/journal-ui.md` 第 13 行，原版 `gui/journal_entry.gui` 把顶层 `desc` 画在单行条面上）。
- [ ] **改任何日志、按钮、修正、进度条的名字时，全源目录检索旧名，引用处改为 `$对应键名$`**。
- [ ] **每个选项名、按钮名与脚本 `effect` 的实际方向一致**（回查 `events/`、`common/scripted_buttons/`）。

## 3. 英文与英式拼写（British English）

- **唯一文风标杆**：英文 100% 对标 Victoria 3 原版母语文本（叙事见 `lookup/english-vanilla-benchmarks.md`，短字段见 `lookup/mode-4-ui-short-fields.md` 的原版英文列）。MOD 现有 `l_english` 均为旧 AI 代理翻译，严禁模仿其句式与语感（仅查核专名定译）。
- **行文与法权词**：写清行动者与请求；主权归属用 `sovereignty`，自治权用 `autonomy`，管辖权用 `jurisdiction`。叙事中玩家本国政府自称用 `we / our`，不写 `the government`。英文事件标题用标题式大写，介词、冠词、连词小写。
- **内嵌引号与严禁截断**：英文内嵌引语优先用单引号 `'...'`。**严禁遇到中文古诗、文言奏议或长段落时用 `...` 截断偷懒**，必须按 `lookup/english-vanilla-benchmarks.md` 第 3 节完整译出。
- **英式拼写核对表**（作者 2026-11-12 定；除逐字引用美国文献原文外一律遵守）：
  - `-our`：`colour`、`honour`、`favour`、`labour`、`neighbour`、`rumour`
  - `-re`：`centre`、`theatre`、`metre`
  - `-ce`（名词）：`defence`、`offence`、`licence`（动词 `practise`、`license`）
  - `-ise`：`organise`、`recognise`、`modernise`、`industrialise`、`mobilise`、`stabilise`
  - 双写 `l` 与其他：`travelled`、`traveller`、`cancelled`、`counsellor`、`fulfil`、`enrol`、`programme`、`plough`、`towards`、`amongst` / `among`、`grey`
