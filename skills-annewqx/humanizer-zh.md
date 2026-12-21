---
slug: skills/humanizer-zh
title: Humanizer-zh
tags:
  - 类型/Skill分享
  - 来源/常用
  - 场景/写作
---

# Humanizer-zh：去掉 AI 写作痕迹

> 不是“绕过检测”，而是把中文改得更自然：少一点套话、排比和空泛总结。

| 项目 | 说明 |
|---|---|
| 类型 | 常用 Skill（中文改写） |
| 适用 | 博客、邮件、汇报、文档的润色 |
| 触发 | “去一下 AI 味”“改得像人写的” |
| 产出 | 改写后的文本 + 简要修改说明 |

## 解决什么问题

AI 生成的文字经常有一些固定毛病：

- 开头先来一句“在当今快速发展的时代”
- 什么都上升到“重要意义”和“深远影响”
- 三段式排比、破折号解释、否定式对比反复出现
- 结尾一定要“总而言之”，再来一句正确的废话

这些模式单独看不算错，堆在一起就很像模板。Humanizer-zh 会逐类识别，再重写问题片段，保留原意和语气。

## 怎么用

```text
帮我把这段文字去一下 AI 味，保留原意和事实：
<粘贴文本>
```

也可以指定场景：

```text
改成技术博客的语气，别太口语；数字和术语不要动。
```

## 它改什么

| 类型 | 典型问题 |
|---|---|
| 内容 | 夸大意义、模糊归因、提纲式“挑战与展望” |
| 语言 | AI 高频词、系动词回避、否定式排比、三段式 |
| 风格 | 破折号过多、粗体过多、表情符号、弯引号 |
| 交流 | 谄媚语气、知识截止免责声明、协作痕迹 |

## 注意

- 它不是“降 AI 检测率”工具；目标是可读性，不是骗过检测器
- 事实、数字、术语、引用不要为了“自然”而改
- 不要为了像人而加废话；自然不等于啰嗦
- 正式邮件/公文仍应遵守格式规范，可以先用这个 Skill 润色，再用邮件排版流程

## 获取

本机 `~/.agents/skills/Humanizer-zh/`。上游参考：

- [blader/humanizer](https://github.com/blader/humanizer){ target="_blank" rel="noopener" }
- [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop){ target="_blank" rel="noopener" }

GitHub 页面：[skills-annewqx/humanizer-zh.md](https://github.com/Anne416wu/knowledge-base/blob/main/skills-annewqx/humanizer-zh.md){ target="_blank" rel="noopener" }
