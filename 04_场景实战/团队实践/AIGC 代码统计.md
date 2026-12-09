---
slug: practice/team/aigc-stats
title: "AIGC 代码统计：团队的 AI 编码渗透率"
tags:
  - 层/P
  - 家族/团队实践
  - 类型/实践
---

# AIGC 代码统计：团队的 AI 编码渗透率

团队用 AI 写代码已经不是新闻了，但用了多少、渗透到什么程度，没人说得清。我们需要一个数字，每周自动出来，不用人盯。

---

## 统计思路的演进

### 从"标记 AI 代码"到"标记人工代码"

2025 年前，绝大多数代码还是人写的，AI 是辅助。我们在 AI 生成的代码块前后加 AIGC 注释标签，逻辑上没毛病。

但 2026 年情况变了。Agent 写代码的能力上来之后，人手写代码变成了少数。再去标记 AI 代码，等于标记仓库里的大多数，根本标不过来。反过来：只标记人工代码，没标记的默认算 AI。少数的东西才需要标，这个思路一下就通了。

### 从"标记代码行"到"标记整个 commit"

之前我们用代码注释标签来标记，精确到行，但那些注释对程序没任何作用，纯粹为统计服务，开发者手动加也总是会遗忘。

后来我们发现 commit message 里有天然可用的信号——AI 工具提交代码时会自动留下脚标，比如 `Co-Authored-By: Claude`、`AI-Generated-By: OpenCode`。不需要开发者手动标记，我们收集这些脚标，整个 commit 就算 AI 写的。

现在反过来了，既然举证方向变成了"标记人工"，我们在 commit message 里加 `[人工]` 或 `ebd`，整个 commit 就算人工写的。提交时写一下就行，不需要改代码。精度从行级变成提交级，日常统计够用了。

---

## 使用方式

### 开发者标记规范

- 标记代码行：在人工代码块前后加 `/* start:ebd. */` 和 `/* end:ebd. */`
- 标记整个 commit：在 commit message 里加 `[人工]` 或 `ebd`

行级标记优先。同一次提交里，有行级标记的代码按行级算，没有的按 commit 标签算。什么都没标的，归 AIGC。

### 统计者使用方法

> 下文基于macOS + [oh-my-pi](https://github.com/anthropics/oh-my-pi)（以下简称 omp）环境，通过 omp 的 skill 机制让 Agent 自动执行统计。

#### 工作区准备

准备一个文件夹作工作区，里面放团队所有需要统计的 Git 仓库。脚本会自动扫描这个目录下的所有 `.git` 子目录。拿本文提供的 `SKILL.md` 和 `script.py`，放到工作区的 `.claude/skills/aigc-code-stats/` 目录下。

#### 触发统计

在工作区里打开Agent，直接跟 Agent 说：

> 跑一下 AIGC 代码统计，从 2026-08-08 开始

Agent 自动扫描工作区下的 Git 仓库，输出每人每周的 AIGC 代码占比。也可以指定成员列表过滤和排序。

核心指标是 AIGC 代码行数占比：`(总新增 - EBD新增) / 总新增 × 100`。其余列是拆分明细和交叉验证数据。

#### 推送到飞书 Wiki

跟 Agent 说"推送到飞书 Wiki"，统计结果会自动写入飞书电子表格。首次直接写入，后续在行首插入新数据，旧的自动下移，最新的统计永远在最前面。

前提是 lark-cli 已安装并认证。跟 Agent 说：

> 帮我从 https://www.npmjs.com/package/@larksuite/cli 安装并配置 lark-cli，并且完成 Wiki 文档上传验证

### 定时运行

跟 Agent 说：

> 帮我配置定时任务，每周五 17:00 自动运行 AIGC 代码统计脚本并推送到飞书 Wiki，统计范围是过去两周。根据我的操作系统选择合适的定时方案。
>
> macOS 可用 crontab 或 launchd，Windows 用 Task Scheduler，Linux 用 crontab 或 systemd timer。

---

## 附录：分类规则

一行代码算人工还是 AI，三层优先级：

- EBD-Code — 代码在 `/* start:ebd. */` 和 `/* end:ebd. */` 之间 → 人工
- EBD-Commit — 不在 EBD-Code 标记内，但所在 commit 的 message 含 `[人工]` 或 `ebd` → 人工
- AIGC — 以上都不满足 → AI

举例：一次提交 100 行新增代码，20 行有行级标记，commit message 带 `[人工]`。20 行算 EBD-Code，80 行算 EBD-Commit，全是人工，AIGC 占比 0%。如果 commit message 没有 `[人工]`，20 行算 EBD-Code（人工），80 行归 AIGC。
---

## 关系

- **相关实践**：[小团队规范引入](../小团队规范引入.md)
