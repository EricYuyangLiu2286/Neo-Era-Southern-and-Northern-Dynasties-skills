# 文字派工任务书模板

> 何时读：要把任何玩家文字（短字段、提示、说明、事件正文、引文）派给写手或执行代理时。作者 2026-12-31 定：技能里已有的规则和项目实例必须贴进任务书，写手看不到技能文件。
> 教训：12-31 两次返工都出在任务书。一次没贴 no-invention §6／voice §4，写手交出「——一位议员的发言」「——《首都评论报》社论」和「五年内通过」；一次没贴文本函数规则，写手用 `$cotton$` 文本替换，棉花不是商品键，游戏里显示成 cotton。

任务书按下面六节写，缺一节不派。只写「要达到什么」，不写「不许做什么」的长清单；范围按任务定，凡涉及的文件都改，不列文件白名单。

## 一、任务与键

一句话说这批键是什么、给谁看、在哪个界面出现。列出键名和现有值（中英），标明哪些不改。

## 二、脚本事实

每个键附脚本里实际发生的事：触发条件、受众国、选项与后果、前后事件，给文件与行号。写手只能写这里有的事实。机制数字（期限、百分比、点数、等级）只进提示与状态行，不进叙事与引文。

## 三、文本函数规则（原文贴入，不改写）

脚本实际作用于的对象一律用函数取名，不手写，不用 `$键$` 文本替换。泛指才写普通词。写法摘自 nesnd-game-concepts `references/naming.md`：

| 对象 | 写法 | 项目实例 |
|---|---|---|
| 商品 | `[GetGoods('tools').GetName]` | `nesnd_greece` 商机按钮：生产[GetGoods('sulfur').GetName]的商机；棉花种植园产的是织物，写 `[GetGoods('fabric').GetName]`，没有 cotton 这种商品 |
| 建筑 | `[GetBuildingType('building_port').GetName]` | `nesnd_gre_sulfur_room_tt`、鲁尔「扩建[GetBuildingType('building_steel_mills').GetName]」 |
| 文化 | `[GetCulture('korean').GetName]` | `nesnd_gre.501.british`：邀请[GetCulture('british').GetName]居民 |
| 人口职业 | `[GetPopType('laborers').GetName]` | 带图标 |
| 宗教 | `[GetReligion('shiite').GetName]` | |
| 法律 | `[GetLawType('law_monarchy').GetName]` | |
| 科技 | `[GetTechnology('railways').GetName]` | |
| 机构 | `[GetInstitutionType('institution_schools').GetName]` | |
| 州地区 | `[GetStateRegion('STATE_CRETE').GetName]` | `nesnd_gre_crete_reason` |
| 利益集团（随国家变） | 日志、按钮、事件文字里本国用 `[ROOT.GetCountry.GetInterestGroupOfType('ig_devout').GetName]`，存过作用域 `[SCOPE.sCountry('x').GetInterestGroupOfType('ig_landowners').GetName]`；不写 `$ig_x$`，也不写「教士」「小市民」这类通称 | `nesnd_gre_imperial_reform_effect_tt`、`nesnd_premier.1.f`：`[SCOPE.gsInterestGroup('nesnd_premier_pm_ig_scope').GetName]` |
| 国家 | 本国 `[ROOT.GetCountry.GetName]`，存过作用域 `[SCOPE.sCountry('x').GetName]`，开局全局变量 `$nesnd_lobby_name_<tag>$`，尚未成立 `$TAG$` | `$ION$`（伊奥尼亚群岛）、`[ROOT.GetCountry.GetOverlord.GetName]` |
| 人物 | `[SCOPE.sCharacter('x').GetFullName]` | `[SCOPE.sCharacter('nesnd_frm_bismarck').GetFullName]` |
| 概念 | 同一个值里第一次 `[concept_overlord]`，词形不同用 `[Concept('concept_subject','附属国')]`，之后 `#bold 原词#!` | 概念键只用 `concepts_l_*.yml` 里有的 |
| 日志、进度条、修正名 | `#bold $键$#!`，照键名，不手写名字 | `#bold $nesnd_gre_industry_order$#!` |

只调用函数给出的名字，不在函数外拼词形。函数是否存在查用户目录 `logs/data_types/`。

## 四、体裁与文风（按字段贴对应摘录）

- 叙事与引文：贴 `references/no-invention.md` §6 全文、`references/voice.md` §4 对应国家的格式、`references/fields.md` 该字段一行、`lookup/author-samples.md` 对应档位两三条。`.f` 三选一：具名人物现场小景（无落款）、能核出处的真实引语（作者，`#italic 《书名》#!`）、按真实格式的世界内文书（落款只写体裁或机构）。禁止「——某身份」「——编造的报名」。
- 短字段：贴 `lookup/mode-4-ui-short-fields.md` 对应小节的原版实例（键、路径、行号）。
- 通用：中文现代白话，禁止分号「；」；英文英式拼写，对齐原版英文，不逐字直译；各键之间不重复同一句式。

## 五、原版实例

每个字段至少一条原版同类文字，给键、文件、行号和原文。

## 六、输出格式与交付

只输出 yml 行，键名照抄，中文在前英文在后，不加解释。主控收稿后只查三件事：句内重复与跨键重复、脚本事实、文本函数与概念键是否存在。文句不审。交付说明写：命令、模型、耗时、核对结果，回文原样归档为「写手返回-<批>.md」。
