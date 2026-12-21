---
slug: skills/claude-code-model-switch
name: claude-code-model-switch-guide
description: >
  Claude Code 多模型源快速切换脚本。通过 zsh + jq 只替换 settings.json 的 env 字段，
  保留插件、权限、语言等个人偏好配置。支持 Kimi、MiMo 等供应商，可扩展更多。
  Use when user says "切换 claude 模型", "use-kimi", "use-mimo",
  "claude code 多模型", "模型源切换", or invokes /claude-code-model-switch-guide.
tags:
  - 类型/指南
  - 来源/自建
  - 场景/配置
---

# Claude Code 多模型源快速切换方案

> 博客说明：[Claude Code 多模型源快速切换方案](https://anne416wu.github.io/knowledge-base/skills/claude-code-model-switch/){ target="_blank" rel="noopener" } · GitHub：[skills-annewqx/claude-code-model-switch-guide](https://github.com/Anne416wu/knowledge-base/tree/main/skills-annewqx/claude-code-model-switch-guide){ target="_blank" rel="noopener" }
>
> 这是配置脚本方案，不作为可安装 Skill。

> **注意**：这是一个早期的 zsh 脚本方案，功能上可以被 [cc-switch](https://github.com/ahonn/claude-code-switcher){ target="_blank" rel="noopener" } 等专门的 router 工具替代。如果你需要更完善的模型路由、自动检测、统一配置管理，建议直接使用这些工具。本文档保留作为脚本实现参考。

## 背景

当团队或个人同时使用多家模型供应商（如 Kimi、MiMo、DeepSeek 等）时，Claude Code 的 `settings.json` 需要频繁修改 API Key、Base URL、模型名等环境变量。

最朴素的做法是准备多份完整的 `settings.json` 用 `cp` 覆盖，但弊端很明显：**主配置里的插件、权限、语言等个人偏好不会自动同步到备份文件里**，每次切换后都需要手动维护一致性。

本方案通过 `jq` 精确合并，只替换供应商相关的 `env` 字段，其他配置完全保留。

---

## 方案对比

| 方式 | 原理 | 缺点 | 本方案 |
|------|------|------|--------|
| `cp` 整份覆盖 | `cp settings.kimi.json settings.json` | 插件/权限/语言等个人偏好被旧备份覆盖，需手动同步多份文件 | 只改 `env`，其他配置不动，**无需同步** |
| 环境变量注入 | 在 `.zshrc` 里 `export` | Claude Code 不读 shell 环境变量，无效 | 直接写入 `settings.json` 的 `env` 字段 |

---

## 前置条件

- macOS / Linux + zsh
- 已安装 `jq`：`brew install jq`
- 已初始化过 Claude Code（`~/.claude/settings.json` 存在）

---

## 安装

### 1. 在 `~/.zshrc` 末尾追加

```zsh
# ============================================
# Claude Code 模型源切换
# ============================================

_cc_switch_env() {
  local src=$1 label=$2
  local dst=~/.claude/settings.json
  local tmp
  tmp=$(mktemp) || { echo "无法创建临时文件"; return 1; }
  if jq --slurpfile s "$src" '.env = $s[0].env | del(.model)' "$dst" > "$tmp"; then
    mv "$tmp" "$dst"
    echo "✅ $label — 下次启动 claude 生效；其它配置项全部保留"
  else
    rm -f "$tmp"
    echo "❌ 切换失败，settings.json 未改动"
    return 1
  fi
}

function use-kimi() { _cc_switch_env ~/.claude/settings.kimi.json "Kimi"; }
function use-mimo() { _cc_switch_env ~/.claude/settings.mimo.json "MiMo"; }

# 运行 kimi 时，自动把当前目录名写入 iTerm2 窗口标题
function _kimi_title_hook() {
  local cmd="$1"
  if [[ "$cmd" == kimi* ]]; then
    local dir_name=$(basename "$PWD")
    echo -ne "\e]1;⛵ $dir_name\a"
    echo -ne "\e]2;kimi — $dir_name ($PWD)\a"
  fi
}
autoload -Uz add-zsh-hook
add-zsh-hook preexec _kimi_title_hook
```

执行 `source ~/.zshrc` 生效。

### 2. 创建 `~/.claude/settings.kimi.json`

```json
{
  "env": {
    "ANTHROPIC_AUTH_TOKEN": "sk-kimi-你的Key",
    "ANTHROPIC_BASE_URL": "https://api.kimi.com/coding/",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "kimi-k2.6",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "kimi-k2.6",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "kimi-k2.6",
    "ANTHROPIC_MODEL": "kimi-k2.6"
  },
  "model": "opus[kimi-k2.6]"
}
```

### 3. 创建 `~/.claude/settings.mimo.json`

```json
{
  "env": {
    "ANTHROPIC_AUTH_TOKEN": "tp-你的Key",
    "ANTHROPIC_BASE_URL": "https://token-plan-cn.xiaomimimo.com/anthropic",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "mimo-v2.5",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "mimo-v2.5-pro",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "mimo-v2.5-pro",
    "ANTHROPIC_MODEL": "mimo-v2.5-pro"
  },
  "model": "opus[mimo-v2.5-pro]"
}
```

---

## 用法

```bash
use-kimi    # 切换到 Kimi
use-mimo    # 切换到 MiMo
```

**注意：** 切换后**下次启动 Claude Code 时生效**，当前会话不受影响。重启终端或新开窗口即可。

---

## 核心优势

- **只改 env**：API Key、Base URL、模型名跟着供应商走
- **保留偏好**：插件开关、权限模式、语言设置等个人配置完全不动
- **无需同步**：新增插件或调整偏好时，不需要把改动复制到每份备份文件里
- **原子操作**：用临时文件 + `mv`，即使 `jq` 出错也不会写坏 `settings.json`

---

## 扩展更多供应商

如需接入第三家（如 DeepSeek、GLM），只需两步：

1. 创建 `~/.claude/settings.deepseek.json`
2. 在 `~/.zshrc` 里加一行：

```zsh
function use-deepseek() { _cc_switch_env ~/.claude/settings.deepseek.json "DeepSeek"; }
```

备份文件里永远只需要维护 `env` 和 `model`，其他字段交给主配置统一管理。

---

## 附录：iTerm2 标签标题

如果同时开多个项目的 Claude Code 会话，`_kimi_title_hook` 会自动把当前目录名写到 iTerm2 标签页标题，方便一眼区分：

```
⛵ my-project   ⛵ another-repo
```
