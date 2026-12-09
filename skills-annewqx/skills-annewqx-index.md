---
slug: skills
---

# skills-annewqx 工具集

> GitHub: [skills-annewqx](https://github.com/Anne416wu/knowledge-base/tree/main/skills-annewqx)

本目录存放个人构建的 Claude Code 技能。

---

## 工程类

### [writing-issues](writing-issues/SKILL.md)

功能开发完成后的**问题整理模板**生成工具。

当一次功能开发完成，本 skill 生成按模块分类的 issues 模板，用户逐页记录发现的问题，然后批量反馈给 Agent 进行后续修复。使用 superpowers 的分支开发流程时，它填补了 "开发完成 → 问题归集" 这一环。

**相关资源**：


- [superpowers.md](../02_L2约束层-技能和规范/superpowers.md) — 行为规范框架，本技能为个人增强了该流程

- [Matt Pocock Skills.md](../02_L2约束层-技能和规范/Matt%20Pocock%20Skills.md#4-to-issues拆成垂直切片) — Matt 的 to-issues 技能用于把prd转换为github上的issues，本技能用途在于生成本地的issues列表文件

---

## 配置类

### [claude-code-setup-personalized](claude-code-setup-personalized/SKILL.md)

Claude Code 完整个性化配置方案。包含 `settings.json`、`statusline-command.sh`、Ghostty 终端配置、新电脑部署清单。

### [claude-code-model-switch-guide](claude-code-model-switch-guide/SKILL.md)

zsh + `jq` 的模型源切换脚本。通过 `use-kimi`、`use-mimo` 等命令只替换 `settings.json` 的 `env` 字段，保留插件、权限、语言等个人偏好。功能上可被 [cc-switch](https://github.com/ahonn/claude-code-switcher) 等 router 工具替代。
