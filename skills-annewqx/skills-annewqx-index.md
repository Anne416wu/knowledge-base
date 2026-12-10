---
slug: skills
title: Skill 分享
tags:
  - 类型/索引
  - 类型/Skill分享
---

# Skill 分享

> 这里放两类 Skill：我自己写的「自建 Skill」，以及长期在用、值得推荐的「常用 Skill」。每张卡片对应一页说明，讲清使用场景、触发方式、产出和注意事项。

---

## 先理解：Skill 是什么

Skill 不是插件，也不是常驻服务。它通常是一份 `SKILL.md`：开头写清什么时候触发，正文写步骤、模板和边界。Agent 只在任务匹配时加载，所以适合把重复流程固化下来，而不是把规则全塞进系统提示词。

判断一个流程值不值得做成 Skill：

- 同样的步骤每周/每天重复
- 有固定的输出格式或检查清单
- 需要把个人经验交给别人复用

---

## 自建 Skill

<div class="grid cards" markdown>

-   **git-weekly-report**

    ---

    扫描多个前后端仓库的 commit，过滤琐碎提交，按业务模块生成周报。

    [查看用法 →](git-weekly-report.md)

-   **email-and-report-writing**

    ---

    给领导/同事写中文邮件和微信汇报，直接产出可粘贴的公文版 HTML 与纯文本。

    [查看用法 →](email-and-report-writing.md)

-   **mkdocs-experience-post**

    ---

    把一次 agent 协作经验从选位置、起草、脱敏、构建做到上线，一次完成。

    [查看用法 →](mkdocs-experience-post.md)

-   **claude-code-setup-personalized**

    ---

    Claude Code 的 settings.json、statusline、Ghostty 与新电脑部署清单。

    [查看用法 →](claude-code-setup-personalized/SKILL.md)

</div>

---

## 常用 Skill

<div class="grid cards" markdown>

-   **Pocock Skill 地图**

    ---

    Matt Pocock 的整套工程 Skill：从需求拷问、PRD、issue 拆分到 TDD 和调试。

    [查看地图 →](pocock-skills.md)

-   **writing-issues**

    ---

    Pocock 原版：功能完成后按模块生成 issue 模板，逐页验收再交给 Agent 修复。

    [查看用法 →](writing-issues/SKILL.md)

-   **skill-creator**

    ---

    创建、改进和评测 Skill。适合把一次流程固化成可重复使用的能力，而不是每次重写提示词。

    [查看用法 →](skill-creator.md)

-   **find-skills**

    ---

    用自然语言搜索现成 Skill，给出安装命令和来源；找不到再考虑自己写。

    [查看用法 →](find-skills.md)

-   **humanizer-zh**

    ---

    去掉中文文本里的 AI 写作痕迹，保留原意，调整节奏和用词。

    [查看用法 →](humanizer-zh.md)

</div>

---

## 按场景选

| 你要做什么 | 先用 |
|---|---|
| 想按 Pocock 的流程做工程 | [Pocock Skill 地图](pocock-skills.md) |
| 功能开发完，要收集问题 | [writing-issues](writing-issues/SKILL.md) |
| 周会前要交项目周报 | [git-weekly-report](git-weekly-report.md) |
| 给领导写邮件、汇报、请示 | [email-and-report-writing](email-and-report-writing.md) |
| 把一次踩坑沉淀成文章 | [mkdocs-experience-post](mkdocs-experience-post.md) |
| 想造一个新 Skill | [skill-creator](skill-creator.md) |
| 不知道有没有现成 Skill | [find-skills](find-skills.md) |
| 文字 AI 味太重 | [humanizer-zh](humanizer-zh.md) |

---

## 怎么安装和触发

不同 Agent 的目录不同，先以 Claude Code 为例：

```bash
mkdir -p ~/.claude/skills/<skill-name>
# 把 SKILL.md 和同目录的模板/脚本放进去
```

本机通用 Skill 放在 `~/.agents/skills/<skill-name>/`；OMP 等兼容 Agent 会从各自的 skills 目录读取。插件市场里的 Skill 优先用插件方式安装。

装好后有两种触发方式：

1. 在对话里直接说触发词，例如“生成本周项目周报”
2. 支持的 Agent 可以直接输入 `/skill-name`

> 不要一次装几十个。先装 1–2 个高频的，确认触发准确、输出稳定，再加下一个。

---

## 分享约定

- 每个 Skill 一张卡片，加一页独立说明，链接固定为 `/skills/<name>/`
- 页面只写可公开的触发词、流程和边界，不写内部系统名、账号、密钥
- 示例统一用占位符；涉及公司数据时先脱敏

---

## 相关入口

- [L2 框架对比总览](../02_L2约束层-技能和规范/L2_框架对比总览.md) — Skill 所处的约束层框架
- [L3 技能速查表](../L3_技能速查表.md) — 原子能力一览
- [知识体系架构](../00-知识体系架构.md) — L0–L3 + 实践面的整体结构
