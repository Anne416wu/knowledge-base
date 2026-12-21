---
slug: skills/email-and-report-writing
name: email-and-report-writing
description: >
  撰写给领导/同事的中文邮件与微信文字汇报，输出可直接复制粘贴的 HTML 文件
  （公文式字体：仿宋_GB2312 三号、行距 1.5、首行缩进 2 字符），自动加粗关键结论、
  标红风险与截止时间；纯文本版仅在明确要求时附带。
  触发："帮我写邮件"、"给领导汇报"、"发给王总"、"起草通知"。
tags:
  - 类型/Skill分享
  - 来源/自建
  - 场景/写作
---

> 本页即 Skill 本体（`SKILL.md`）。安装：把本页内容存为
> `~/.agents/skills/email-and-report-writing/SKILL.md`，新会话即可触发。
> 博客说明：[邮件与汇报撰写](https://anne416wu.github.io/knowledge-base/skills/email-and-report-writing/){ target="_blank" rel="noopener" } · GitHub：[skills-annewqx/email-and-report-writing](https://github.com/Anne416wu/knowledge-base/tree/main/skills-annewqx/email-and-report-writing){ target="_blank" rel="noopener" }

# 邮件与汇报撰写

目标是让领导 30 秒内看懂：**结论是什么、要你做什么、什么时候前**。

## 交付物

默认只生成一个文件（文件名用 `_` 不用空格）：

| 文件 | 用途 |
|---|---|
| `邮件_<主题>.html` | 正式版，浏览器打开后 `Cmd+A` → `Cmd+C` → 粘贴到 Outlook / 企业微信 / 微信 / Gmail |

**只在用户明确要"纯文本版 / 微信文字版 / 手机发"时**，才额外生成 `邮件_<主题>.txt`（去掉缩进与 HTML，保留分节与编号）。理由是浏览器复制时剪贴板同时带 HTML 和纯文本两种 flavor，目标端不支持富文本会自动退回纯文本，无需多产一个文件。

HTML 版的样式已验证可随复制粘贴保真（Chrome/Safari 复制会把计算样式内联进剪贴板 HTML）：仿宋_GB2312、16pt、1.5 倍行距、首行缩进、加粗、标红全部保留。因此**样式必须写在每个元素的 inline `style` 里**，不要用 `<style>` 块、class、flex/grid——粘贴时会被丢弃。

生成后告诉用户三句话：文件在哪、怎么复制、正文一句话结论。

## 工作流

1. **抽要素**：收件人及称谓、目的（汇报/请示/通知/催办/致歉）、关键事实与数字、期望对方做什么、时限、发送渠道（邮件 or 微信）。
   信息缺失就直接按常识假设并在回复里说明假设，不要反问一堆问题卡住产出。
2. **先写结论句**：一句话，含结果 + 影响 + 诉求。这决定全文。
3. **选版式**：对领导正式邮件 → 公文版；微信/内部快沟通 → 轻量版（见"版本"）。
4. **按模板组织结构**（见"结构模板"），再填内容。
5. **生成 HTML 文件**，按下面规范控制排版与强调；用户明确要纯文本版时再加 `.txt`。
6. **自检**（见末节），不过则改。

## 排版规范（公文版，默认）

参考公司内部公文通知格式：正文三号仿宋、行距 1.5、首行缩进 2 字符、一级标题黑体。

| 元素 | inline style |
|---|---|
| 页面 | `<body style="margin:0;padding:24px;background:#f5f5f5">` |
| 容器 | `<div id="mail" style="max-width:680px;margin:0 auto;padding:40px 48px;background:#ffffff;box-sizing:border-box;color:#000;font-family:'仿宋_GB2312','仿宋',FangSong,serif;font-size:16pt;line-height:1.5">` |
| 称谓段（王总，您好：） | `margin:0 0 6pt;text-indent:0`（**顶格**） |
| 正文段 | `margin:0 0 6pt;text-indent:32pt;font-family:'仿宋_GB2312','仿宋',FangSong,serif;font-size:16pt;line-height:1.5` |
| 一级标题（一、二、三、） | `margin:10pt 0 6pt;text-indent:32pt;font-family:黑体,SimHei,sans-serif;font-size:16pt;font-weight:bold;line-height:1.5` |
| 二级（（一）（二）） | `margin:6pt 0 4pt;text-indent:32pt;...;font-weight:normal`（独立成行，不粗） |
| 三级（1、2、） | 正文段样式，`margin:0 0 3pt` |
| 结尾（请领导审阅 / 顺祝商祺） | `margin:18pt 0 6pt;text-indent:0`（**顶格**） |
| 落款（姓名、日期各一行） | `margin:0;text-indent:0;text-align:right` |

缩进只有两种值，别引入第三种：

- **32pt**（= 16pt × 2 字符）：所有正文段和所有层级标题（含「一、」「（一）」「1、」）统一缩进 2 字符，层级靠字体区分——一级黑体加粗，其余仿宋。这是参考邮件的实际做法，不要在标题上省掉缩进，否则正文与标题会左右错位。
- **0**：只有称谓、结尾寒暄、落款顶格。落款另加 `text-align:right`。

用 `32pt` 而不用 `2em`：`em` 会随客户端替换字体后的字号变化，`pt` 固定，Outlook、企业微信、微信里看到的缩进一致。每个 `<p>` 都显式写 `text-indent`，不要靠容器继承——漏写会退回客户端默认缩进，看起来"莫名其妙地缩了一点"。

全篇不用彩色标题、不用背景色块、不用表情符号（微信场景可用 1–2 个，邮件场景禁用）。段落之间靠 `margin-bottom` 分隔（正文 6pt、同级条目 3pt、标题前 10pt），**不要用空行 `<p>&nbsp;</p>`**，空行在客户端里高度不可控。

## 加粗与标红

- `<b>` 加粗：关键结论、关键数字、对方要做的动作。每段最多 1 处，全篇 3–6 处。
- `<span style="color:#C01B1B;font-weight:bold">` 标红：截止时间、风险、需要领导拍板的事项。**全篇 ≤3 处**，再多就没有重点。
- 红色只给"会让人误事"的信息。已经加粗的普通进展不要标红。
- 正式通知类（模仿公司发文）以加粗为主，标红仅用于时限；汇报/请示类可以用 2–3 处红。

## 写作要求

**排版舒服、章节有逻辑**
- 开头 1–2 句是结论，不写"现将有关情况汇报如下"这类空话当正文。
- 分点 3–5 个，编号体系统一（一、/（一）/1、），层级不超过三级。
- 每点 1–3 行；一段只讲一件事；全文控制在 600 字内，一屏半读完。
- 章节顺序按领导关心程度排：结果 → 风险 → 下一步，不按工作时间顺序排。

**表达清晰**
- 短句优先，单句 ≤40 字；少用"有关、相关、进一步、尽快、较为"。
- 数字具体：写"12 月 12 日前"不写"尽快"；写"6400 元"不写"一定额度"；写"98%"不写"大部分"。
- 术语第一次出现时给一句白话解释，或直接换成白话。
- 不用被动句和套话："经研究决定"可删。

**突出重点**
- 一封邮件只有一个核心诉求，开头和结尾各说一次（说法不同）。
- 标题就是事项 + 诉求：`关于 Q4 项目验收的汇报（需 12/12 前签署）`，不要"工作汇报"。
- 需要对方拍板的地方，单独一节写清选项和推荐项。

## 版本

| 版本 | 场景 | 字体 |
|---|---|---|
| 公文版（默认） | 对领导正式邮件、对外通知 | 仿宋_GB2312 16pt，标题黑体 |
| 轻量版 | 微信、内部快速同步、手机阅读 | `-apple-system,'PingFang SC','Microsoft YaHei',sans-serif`，正文 15pt/1.75，标题 16pt 半粗（600），首行不缩进，段落间距 12pt |

轻量版只是换字体与间距字符串，其余规则相同。

## 结构模板

**汇报**
```
称谓 → 结论段（已完成什么 + 影响 + 需对方做什么）
一、进展   （2–3 条，带数字）
二、问题与风险（没说"无"就写"无"，有就给影响 + 应对）
三、下一步 （谁、做什么、何时完成）
结尾（请指示 / 如无异议按此推进）
落款：姓名　日期
```

**请示**
```
称谓 → 背景（2 句，只说与决策相关的）
一、方案（推荐方案在前，写清代价；备选方案一段）
二、需您决策（选项 A/B + 我的建议 + 希望回复时间，标红）
落款
```

**通知**
```
标题 → 称谓 → 事由一句
一、时间安排
二、办理要求（材料、渠道、注意事项）
三、联系方式
落款：部门　日期
```

## 纯文本版（微信，仅在用户要求时生成）

```
王总，您好。

【结论】项目已通过验收，需您 12 月 12 日前签署确认。

【进展】
1、功能开发 100%，缺陷关闭率 98%
2、灰度覆盖 20% 用户，无 P1 问题

【请您确认】是否同意下周全量上线。

李明　12-09
```
规则：每段 ≤3 行、段间空一行、用【】做分节、数字前置、不加 HTML 实体、不用 markdown 的 `**`。

## HTML 骨架

```html
<!doctype html>
<html lang="zh-CN">
<head><meta charset="utf-8"><title>邮件标题</title></head>
<body style="margin:0;padding:24px;background:#f5f5f5">
<div id="mail" style="max-width:680px;margin:0 auto;padding:40px 48px;background:#ffffff;box-sizing:border-box;color:#000;font-family:'仿宋_GB2312','仿宋',FangSong,serif;font-size:16pt;line-height:1.5">

  <p style="margin:0 0 6pt;text-indent:0;font-family:'仿宋_GB2312','仿宋',FangSong,serif;font-size:16pt;line-height:1.5">王总，您好：</p>

  <p style="margin:0 0 6pt;text-indent:32pt;font-family:'仿宋_GB2312','仿宋',FangSong,serif;font-size:16pt;line-height:1.5">项目已<span style="font-weight:bold">通过全部验收</span>，材料已提交，<span style="color:#C01B1B;font-weight:bold">需您在 12 月 12 日前签署确认</span>。</p>

  <p style="margin:10pt 0 6pt;text-indent:32pt;font-family:黑体,SimHei,sans-serif;font-size:16pt;font-weight:bold;line-height:1.5">一、进展</p>

  <p style="margin:0 0 3pt;text-indent:32pt;font-family:'仿宋_GB2312','仿宋',FangSong,serif;font-size:16pt;line-height:1.5">1、功能开发完成率 <span style="font-weight:bold">100%</span>，缺陷关闭率 98%。</p>

  <p style="margin:10pt 0 6pt;text-indent:32pt;font-family:黑体,SimHei,sans-serif;font-size:16pt;font-weight:bold;line-height:1.5">二、需您决策</p>

  <p style="margin:0 0 6pt;text-indent:32pt;font-family:'仿宋_GB2312','仿宋',FangSong,serif;font-size:16pt;line-height:1.5">是否同意下周全量上线；如需延期，请告知时间点。</p>

  <p style="margin:18pt 0 6pt;text-indent:0;font-family:'仿宋_GB2312','仿宋',FangSong,serif;font-size:16pt;line-height:1.5">请领导审阅，如无异议我按上述计划推进。</p>

  <p style="margin:0;text-indent:0;text-align:right;font-family:'仿宋_GB2312','仿宋',FangSong,serif;font-size:16pt;line-height:1.5">李明</p>

  <p style="margin:0;text-indent:0;text-align:right;font-family:'仿宋_GB2312','仿宋',FangSong,serif;font-size:16pt;line-height:1.5">2026 年 12 月 9 日</p>

</div>
</body>
</html>
```

填充时**每个 `<p>` 都带完整 inline style**（复制粘贴时才不会丢缩进和行距），不要依赖容器继承。称呼、结尾、落款 `text-indent:0`，其余全部 `text-indent:32pt`——包括「一、」标题。

## 自检

生成后逐条过，任何一条不过就改：

1. **排版**：第一行称呼是否顶格、落款是否右对齐？所有正文段与各层级标题是否统一缩进 32pt（不能有的缩、有的不缩）？一级标题是否成节？每节是否 1–3 行？层级编号是否统一？有没有空行或超长段落？
2. **清晰**：有没有"尽快/有关/进一步"这类模糊词？每个数字是否具体？每段是否只有一个意思？
3. **重点**：全篇红色是否 ≤3 处且都是时限/风险/待决策？核心诉求是否在开头和结尾各出现一次？标题是否含事项 + 诉求？
4. **体量**：正文是否 ≤600 字？

回复用户时用三行给出：结论句、重点标红项、文件路径。
