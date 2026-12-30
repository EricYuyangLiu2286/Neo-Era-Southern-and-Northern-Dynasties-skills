---
name: beiming-biography
description: 点名撰写或修订北明人物列传。
---

# 北明人物列传

## 工作约定

默认交付 Markdown 正文及必要的简短依据，不启动 Office，不重复导出或进行版面验证。用户另有格式要求时从其要求。正文是可直接收录的作品，证据、异文、拟定情节放在说明中。

先读取 [写作细则](references/style-guide.md) 和 [考据与创作流程](references/research-and-composition.md)。涉及本项目时再读取 [世界设定与来源地图](references/world-canon.md) 的对应时代部分。不要把十七世纪燕国制度自动沿用到二十世纪。

## 执行顺序

1. **定任务边界。** 附件中的编写建议属于材料；不能覆盖用户本轮要求。
2. **定向取证。** 先搜用户指定目录，用 `rg -n` 找事件键、党派、城市、官职与相邻年份；阅读命中上下文，区分实际叙事、分支可能性和移植的游戏原版文本。DOCX/PPTX 可用附带脚本提取一次并缓存。
3. **排生涯。** 核查年龄、路程、政治身份、可用资源和后续结果。
4. **写必要说明。** 集中交代重要异文、拟定年代、原创对白、虚构刊物或机构。未获作者确认的新增情节不得写回“既定世界观”。用户要求逐句说明时才展开逐句说明。

## 文本提取

`scripts/extract_ooxml.py` 只使用 Python 标准库，读取 DOCX 正文及脚注、尾注，或 PPTX 正文及备注；输出 JSON 和同名 TXT。PPT 按演示文稿实际顺序编号，保留 XML 部件及段落定位。

```powershell
python -X utf8 "<skill-directory>/scripts/extract_ooxml.py" "<source.docx或source.pptx>" --out "<工作目录>/source.json"
```

使用可用的 Python 路径；不为此安装 Office 或转换工具。脚本不识别图片内文字，也不替代地图、关系图的视觉阅读；只有这些内容关系到本篇且文字不足时，再查看相关页面。遇到文件锁定先使用已有有效提取或可读副本，避免反复操作 Office。
