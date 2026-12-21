---
slug: skills/find-skills
title: 找 Skill
tags:
  - 类型/Skill分享
  - 来源/常用
  - 场景/元技能
---

# 找 Skill：先搜，再写

> 在动手写一个新 Skill 之前，先确认社区里有没有现成的。

| 项目 | 说明 |
|---|---|
| 类型 | 常用 Skill |
| 适用 | 想扩展 Agent 能力，但不知道有没有现成方案 |
| 触发 | “有没有能做 X 的 skill”“帮我找个 skill” |
| 工具 | `npx skills` CLI |

## 解决什么问题

很多需求已经有现成 Skill：React 性能、PR 审查、部署、文档、测试。自己从零写，既慢又容易漏掉边界。

`find-skills` 会先理解需求属于哪个领域，再用关键词搜索，把候选 Skill 的名称、用途、安装命令和来源一起给你。

## 怎么用

直接说需求：

```text
帮我找一个做 React 性能优化的 skill
有没有能审查 PR 的 skill？
我想让 agent 帮我写 changelog，有现成的吗？
```

对应的命令行操作：

```bash
npx skills find react performance
npx skills find pr review
npx skills add <owner/repo@skill> -g -y
```

浏览入口：[skills.sh](https://skills.sh/){ target="_blank" rel="noopener" }

## 什么时候别急着装

- 先看来源和维护状态：个人仓库、长期不更新、权限要求过多的要谨慎
- 一次只装一个，确认触发和输出符合预期再加下一个
- 涉及公司代码、内部数据时，不要装来源不明的 Skill
- 装完先看它的 `SKILL.md`，确认会读写哪些文件、会跑哪些命令

## 和 Skill Creator 的分工

先用 `find-skills` 搜；搜不到、或者现有 Skill 和你的流程差得太远，再用 `skill-creator` 自己写。不要为了“自己写”而重复造轮子，也不要为了“省事”硬套不合适的 Skill。

## 获取

通过 `npx skills` 使用；Skills 市场：[skills.sh](https://skills.sh/){ target="_blank" rel="noopener" }。本机 Skill 目录：`~/.agents/skills/find-skills/`。

GitHub 页面：[skills-annewqx/find-skills.md](https://github.com/Anne416wu/knowledge-base/blob/main/skills-annewqx/find-skills.md){ target="_blank" rel="noopener" }
