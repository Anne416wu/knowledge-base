---
slug: l0/terminal/ghostty
title: Ghostty 配置
tags:
  - 层/L0
  - 家族/终端
  - 类型/配置
---

# Ghostty 配置

> Ghostty 是 macOS 上低延迟、原生 Metal 渲染的终端。它的配置是纯文本，适合纳入 dotfiles 管理；对长时间跑 CLI Agent 的会话，重点是字体、scrollback、padding 和 Shell 集成。

## 安装与配置文件

```bash
brew install --cask ghostty
mkdir -p ~/.config/ghostty
$EDITOR ~/.config/ghostty/config
```

配置文件路径：`~/.config/ghostty/config`。修改后重启 Ghostty，或使用 Ghostty 的配置重载快捷键（以当前版本菜单为准）。

## 最小可用模板

```ini
# ~/.config/ghostty/config
font-family = "JetBrainsMono Nerd Font"
font-size = 14

# 视觉留白，长时间看 Agent 输出更舒服
window-padding-x = 8
window-padding-y = 8
background-opacity = 0.96

# macOS 上让 Option 作为 Alt，便于终端快捷键
macos-option-as-alt = true

# 自动检测 Shell 集成（zsh/bash/fish）
shell-integration = detect
```

## 字体与 CJK

我的实际配置不是最小模板里的 14px，而是：

- `font-family = "JetBrainsMono Nerd Font"`
- `font-size = 16`
- `font-thicken = true`
- 用 `font-codepoint-map` 把中文码点固定到 `PingFang SC`

完整配置、CJK 码点范围和验证步骤见 [字体与 CJK 配置](%E5%AD%97%E4%BD%93%E4%B8%8E%20CJK%20%E9%85%8D%E7%BD%AE.md)。

## 与 Agent 会话相关的取舍

- **字体**：优先 Nerd Font，避免 TUI 图标缺字；字体大小按屏幕调整。
- **scrollback**：长任务会输出大量日志，建议在 Ghostty 设置里确认 scrollback 足够大；具体上限以当前版本配置项为准。
- **Shell 集成**：开启后更容易获得当前目录、命令状态等信息；如果使用 tmux，注意 Shell 集成与 tmux 的嵌套行为。
- **多路复用**：Ghostty 不内置 tmux，需要分屏/持久会话时搭配 tmux 或 Zellij。
- **配置版本化**：把 `~/.config/ghostty/config` 纳入 dotfiles，换机时直接恢复。

## 关系

- **家族**：[L0 环境与基础设施](../index.md)
- **对比**：[终端工具对比与选型](终端工具对比与选型.md)
- **上层**：[Pi 家族](../../10_%E4%BA%A4%E4%BA%92%E5%B1%82-Agent%20%E4%BA%A7%E5%93%81%E4%B8%8E%E5%B7%A5%E5%85%B7/CLI%2BTUI/Pi%20%E5%AE%B6%E6%97%8F.md) · [OpenCode 家族](../../10_%E4%BA%A4%E4%BA%92%E5%B1%82-Agent%20%E4%BA%A7%E5%93%81%E4%B8%8E%E5%B7%A5%E5%85%B7/CLI%2BTUI/OpenCode%20%E5%AE%B6%E6%97%8F.md)
