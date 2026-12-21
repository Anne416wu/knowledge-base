---
slug: l0/terminal/font-cjk
title: 字体与 CJK 配置
tags:
  - 层/L0
  - 家族/终端
  - 类型/配置
---

# 字体与 CJK 配置

> 我的 Ghostty 字体方案：英文和 Nerd Font 图标用 JetBrainsMono Nerd Font，中文固定映射到 PingFang SC，避免 macOS 冷启动时 CJK fallback 状态机把中文字形切到别的字体。

## 结论

| 项 | 值 | 原因 |
|---|---|---|
| 英文字体 | `JetBrainsMono Nerd Font` | 等宽、连字、Nerd Font 图标齐全，TUI 不缺点 |
| 中文字体 | `PingFang SC` | macOS 自带，字形和系统 UI 一致 |
| 字号 | `16` | 长时间看 Agent 输出不累 |
| 字重 | `font-thicken = true` | 让细体在高分屏上更实 |
| CJK 策略 | 固定码点 → PingFang SC | 绕过 Ghostty 冷启动 fallback 回归 |

## 实际配置

```ini
# ~/.config/ghostty/config

# 英文 + Nerd Font 图标
font-family = "JetBrainsMono Nerd Font"
font-size = 16
font-thicken = true

# 固定 CJK 码点 → PingFang SC
# 见 Ghostty #12919/#9410（macOS 26.5 CJK fallback 回归）
font-codepoint-map = U+2E80-U+2EFF=PingFang SC
font-codepoint-map = U+2F00-U+2FDF=PingFang SC
font-codepoint-map = U+3000-U+303F=PingFang SC
font-codepoint-map = U+31C0-U+31EF=PingFang SC
font-codepoint-map = U+3200-U+32FF=PingFang SC
font-codepoint-map = U+3300-U+33FF=PingFang SC
font-codepoint-map = U+3400-U+4DBF=PingFang SC
font-codepoint-map = U+4E00-U+9FFF=PingFang SC
font-codepoint-map = U+F900-U+FAFF=PingFang SC
font-codepoint-map = U+FE30-U+FE4F=PingFang SC
font-codepoint-map = U+FF00-U+FFEF=PingFang SC

# 字号缩放
keybind = cmd+plus=increase_font_size:1
keybind = cmd+minus=decrease_font_size:1
keybind = cmd+zero=reset_font_size
```

## 为什么固定 CJK 码点

Ghostty 在 macOS 上默认走系统字体 fallback。冷启动时，fallback 状态机可能先命中别的中文字体，导致同一段中文在重启后字形变化，甚至出现方框。

固定映射的范围覆盖：

- CJK 部首、笔画、符号与标点
- CJK 统一表意文字及扩展 A
- CJK 兼容表意文字与兼容形式
- 全角字符
- 日文假名等东亚洲字符会落回系统 fallback；如果也需要固定，按同样方式追加码点范围

代价是配置更长，但换来的是一致性：**中文永远走 PingFang SC，英文和图标永远走 JetBrainsMono Nerd Font**。

## 验证

1. 重启 Ghostty，打开一个中文 + Nerd Font 图标的 TUI（如 `omp`、`lazygit`）。
2. 检查中文无方框、图标无缺字。
3. 用 `cmd +` / `cmd -` / `cmd 0` 调字号，确认缩放不破坏 CJK 映射。
4. 改完配置按 `cmd+shift+,` 重载，或重启 Ghostty。

如果图标缺字，先确认系统里装了 JetBrainsMono Nerd Font；如果中文仍是方框，检查 `font-codepoint-map` 是否被后续配置覆盖。

## 关系

- **家族**：[L0 环境与基础设施](../index.md)
- **终端**：[Ghostty 配置](Ghostty%20%E9%85%8D%E7%BD%AE.md) · [终端工具对比与选型](终端工具对比与选型.md)
- **上层**：[Pi 家族](../../10_%E4%BA%A4%E4%BA%92%E5%B1%82-Agent%20%E4%BA%A7%E5%93%81%E4%B8%8E%E5%B7%A5%E5%85%B7/CLI%2BTUI/Pi%20%E5%AE%B6%E6%97%8F.md)
