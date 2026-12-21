---
slug: skills/git-weekly-report
title: Git 项目周报生成
tags:
  - 类型/Skill分享
  - 来源/自建
  - 场景/汇报
---

# Git 项目周报生成

> 从多个仓库的 commit 里提炼功能点，生成一份能在周会上直接讲的周报。

| 项目 | 说明 |
|---|---|
| 类型 | 自建 Skill |
| 适用 | 项目根目录下有多个前后端 Git 仓库 |
| 触发 | “生成项目周报”“周报汇总”“周会材料” |
| 输出 | 5–8 条业务功能点 + 提交统计 |

## 解决什么问题

周会前翻 commit 很费时间：提交是零散的，前后端分开，还混着 merge、格式调整和纯 bug fix。逐条贴进周报，既慢又不像“功能进展”。

这个 Skill 做四件事：

1. 扫描项目目录下的 Git 仓库，不维护死清单
2. 过滤 merge、纯 bug fix、格式调整，只保留功能提交
3. 按业务模块合并，前后端不拆开
4. 用业务语言描述，附提交统计和涉及人员

## 怎么用

在项目根目录发起：

```text
生成项目周报
生成上周项目周报
生成 6 月 1 日到 6 月 5 日的项目周报
```

默认取本周周一到周五。输出结构是“项目名 → 周期 → 功能点 → 提交统计 → 关联 Story”。

## 输出长什么样

```markdown
## 项目名

**周期**: 2026.06.01 - 2026.06.05

### 功能点

1. **功能模块名**：业务功能描述（人员A、人员B）
2. **功能模块名**：业务功能描述（人员C）

### 提交统计

| 仓库 | 提交数 | 主要贡献者 |
|------|--------|-----------|
| 前端 | 62 次 | 人员A、人员B |
| 后端 | 46 次 | 人员C |
```

## 注意

- 它是**项目周报**，不是个人工作台账；个人日报用 `work-ledger`
- 功能点控制在 5–8 条：太少说明粒度太粗，太多说明没有合并
- 人员按提交量排序；跨仓库的同一功能要合并
- 周报给领导看，描述里不要出现类名、方法名、框架名

## 获取

当前为本地自建 Skill，本文是使用说明。核心流程是“扫描仓库 → 过滤提交 → 按模块聚合 → 套输出模板”，可以按这四步复刻；可安装的 Skill 目录尚未单独发布。

GitHub 页面：[skills-annewqx/git-weekly-report.md](https://github.com/Anne416wu/knowledge-base/blob/main/skills-annewqx/git-weekly-report.md){ target="_blank" rel="noopener" } · 发布目录：[skills-annewqx](https://github.com/Anne416wu/knowledge-base/tree/main/skills-annewqx){ target="_blank" rel="noopener" }
