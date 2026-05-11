---
title: Kilo Code
tags:
  - 知识库/L1
  - AI工具/CLI+TUI
  - AI工具/Kilo
aliases:
  - Kilo
  - Kilo Code
date: 2026-05-11
status: active
---

# Kilo Code

> CLI+TUI组 · 基于 OpenCode 的 IDE 增强版 · 500+ 模型
>
> GitHub: 16K+ Stars | 2.3M+ 用户

---

## 核心定位

Kilo Code 是 **OpenCode 的下游增强项目**，Kilo CLI 1.0 直接基于 OpenCode 的 MIT 代码构建，两者共享底层 server 和核心 agent 循环。OpenCode 的改进会上游到 Kilo，但 Kilo 的专有功能不会回流。

**与 OpenCode 的最大差异**：Kilo 主攻 **IDE 集成**（VS Code / JetBrains 原生扩展），而 OpenCode 主攻 **终端原生体验**。

---

## Kilo vs OpenCode 速查

| 维度 | Kilo Code | OpenCode |
|------|-----------|----------|
| GitHub Stars | 16.2K | 116K（7x）|
| 用户量 | 2.3M+ | 2.5M 月活 |
| 终端体验 | 基于 OpenCode | ⭐ 原生 Bubble Tea TUI |
| IDE 支持 | ⭐ VS Code / JetBrains **原生扩展** | Zed / Neovim / Emacs via ACP |
| 模型支持 | 500+（内置市场） | 75+（手动配置）|
| 移动端 | ✅ 跨设备同步 | ❌ 无 |
| Agent 架构 | Orchestrator（自动分解）| Build + Plan（手动切换）|
| 隐私 | 有云端功能 | ⭐ 零留存，纯本地 |
| 团队/企业 | ⭐ SSO / SCIM / 审计日志 | 无 |
| 订阅透传 | ❌ 仅 BYOK / Kilo Pass | ✅ GitHub Copilot / ChatGPT Plus |
| 社区贡献者 | 较少 | 779+ |
| 开源协议 | MIT | MIT |

---

## 核心功能

- **Orchestrator 自动分解**：复杂任务自动拆分子任务，无需手动 Plan/Build 切换
- **500+ 模型内置市场**：一键切换，无需手动配置 provider
- **IDE 原生体验**：VS Code / JetBrains 扩展，非外部进程
- **跨设备同步**：配置、历史、记忆跨设备
- **团队功能**：SSO、SCIM、审计日志、集中计费

---

## 快速上手

```bash
# VS Code 扩展
# 在扩展市场搜索 "Kilo Code" 安装

# JetBrains
# 在 Plugin 市场搜索 "Kilo Code"

# CLI（基于 OpenCode）
npm install -g kilo-code
```

---

## 适用场景

- **VS Code / JetBrains 重度用户**：不想离开 IDE
- **复杂多文件重构**：Orchestrator 自动分解比手动 Plan 更省心
- **团队协作**：需要 SSO、审计、共享配置
- **模型尝鲜**：内置 500+ 模型市场，想快速试用新模型

---

## 不适用场景

- **终端原教旨主义者**：Kilo 的终端体验不如 OpenCode
- **隐私敏感**：有云端同步功能，代码可能经过云端
- **Neovim / Zed / Emacs 用户**：Kilo 无这些编辑器支持

---

> **更新**: 2026-05-11
> **状态**: active
> **相关**: [[OpenCode]] | [[CLI+TUI Agent 选型总览]]
