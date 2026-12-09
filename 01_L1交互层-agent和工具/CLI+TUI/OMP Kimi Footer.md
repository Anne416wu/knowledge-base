---
slug: l1/cli-tui/omp-kimi-footer
title: "OMP 状态栏扩展：在 Footer 显示 Kimi 剩余配额"
tags:
  - 层/L1
  - 家族/Pi
  - 类型/配置
---

# OMP 状态栏扩展：在 Footer 显示 Kimi 剩余配额

---

## 背景

日常使用 OMP 对接 Kimi Code API 时，需要实时了解当前的 token 配额剩余情况，避免在对话中途因为配额耗尽而中断。OMP 内置的 `usage` segment 依赖 Anthropic 风格的 API response header，Kimi Code 不返回这类信息，因此默认 footer 不会显示 Kimi 的配额数据。

---

## 效果

Footer 右下角显示 kimi-code 账户的实时配额：

```
╰── ⏱ 5h limit 90% ↻ 1h39m  ·  7 Day 73% ↻ 2d8h
```

- **5h limit** — 短期滑动窗口的剩余百分比 + 重置倒计时
- **7 Day** — 长期总配额的剩余百分比 + 重置倒计时
- 数据每 60 秒自动刷新
- 使用 OMP 已认证的 OAuth token 查询，无需额外登录

---

## 实现方案

### 核心思路

编写 OMP Extension，通过 `ctx.ui.setStatus()` API 将文字写入 footer 的 `status` segment。

数据来源不是调用 Kimi API，而是复用 OMP 的 `omp usage --json -p kimi-code` 命令——它已经封装了 Kimi API 的认证、缓存和限流逻辑。

### 代码

在 `~/.omp/agent/extensions/kimi-balance.ts` 创建扩展：

```typescript
import type { ExtensionAPI } from "@oh-my-pi/pi-coding-agent";
import { execFile } from "child_process";

const EXTENSION_ID = "kimi-balance";
const REFRESH_INTERVAL_MS = 60_000;
const TARGET_PROVIDER = "kimi-code";

interface UsageLimit {
  label: string;
  amount: { usedFraction: number; remainingFraction: number };
  window: { label: string; resetsAt?: number };
}

interface UsageReport {
  provider: string;
  limits: UsageLimit[];
}

interface UsageData {
  reports: UsageReport[];
}

function fetchUsage(): Promise<UsageData> {
  const { promise, resolve, reject } = Promise.withResolvers<UsageData>();
  execFile(
    "omp",
    ["usage", "--json", "-p", TARGET_PROVIDER],
    { timeout: 15_000 },
    (err, stdout) => {
      if (err) { reject(err); return; }
      try { resolve(JSON.parse(stdout)); }
      catch (e) { reject(e); }
    },
  );
  return promise;
}

function formatReset(resetsAt?: number): string {
  if (!resetsAt) return "";
  const diff = resetsAt - Date.now();
  if (diff <= 0) return "";
  const h = Math.floor(diff / 3_600_000);
  const m = Math.floor((diff % 3_600_000) / 60_000);
  if (h > 24) return `${Math.floor(h / 24)}d${h % 24}h`;
  if (h > 0) return `${h}h${m}m`;
  return `${m}m`;
}

function formatStatus(limits: UsageLimit[]): string | undefined {
  if (!limits.length) return undefined;

  const sorted = [...limits].sort((a, b) => {
    const order = (l: UsageLimit) => {
      if (l.window.label.includes("5h")) return 0;
      if (l.window.label.includes("7") && l.window.label.includes("D")) return 1;
      return 2;
    };
    return order(a) - order(b);
  });

  const parts = sorted.map((lim) => {
    const pct = `${Math.round(lim.amount.remainingFraction * 100)}%`;
    const reset = formatReset(lim.window.resetsAt);
    const label = lim.window.label;
    return reset ? `${label} ${pct} ↻ ${reset}` : `${label} ${pct}`;
  });

  return `╰── ⏱ ${parts.join("  ·  ")}`;
}

export default function (pi: ExtensionAPI) {
  let timer: ReturnType<typeof setInterval> | undefined;
  let uiSetStatus: ((id: string, text: string | undefined) => void) | null = null;

  function refresh() {
    if (!uiSetStatus) return;
    void doRefresh();
  }

  async function doRefresh() {
    try {
      const data = await fetchUsage();
      const report = data.reports?.find(
        (r) => r.provider === TARGET_PROVIDER
      );
      const limits = report?.limits ?? [];
      const status = formatStatus(limits);
      uiSetStatus!(EXTENSION_ID, status);
    } catch {
      // Silently fail
    }
  }

  pi.on("session_start", async (_event, ctx) => {
    if (ctx?.ui?.setStatus) {
      uiSetStatus = ctx.ui.setStatus.bind(ctx.ui);
    }
    refresh();
    clearInterval(timer);
    timer = setInterval(() => { refresh(); }, REFRESH_INTERVAL_MS);
    timer?.unref?.();
  });

  pi.on("session_shutdown", async (_event, _ctx) => {
    uiSetStatus = null;
    clearInterval(timer);
  });
}
```

### OMP 配置

在 `~/.omp/agent/config.yml` 中启用 `status` segment：

```yaml
statusLine:
  rightSegments:
    - context_pct
    - token_total
    - cost
    - status
```

`status` segment 是所有扩展写入自定义状态文字的入口，多个扩展文字会自动连接显示。

---

## 关键设计点

- **用 `execFile` 而非 Kimi API** — 规避了 OAuth token 刷新、缓存、错误重试等逻辑，OMP 的内部 `usage` 命令已经处理好这一切
- **`setStatus` 绑定 session_start 的 ctx** — OMP Extension 的 `ctx.ui.setStatus` 只能在 `session_start` 事件中获取引用，timer 回调通过闭包持有这个函数引用
- **销毁清理** — `session_shutdown` 清空引用并停止定时器，避免泄漏
- **Promise.withResolvers** — 需要 Bun 运行时，OMP 基于 Bun 所以没问题

---

## 扩展机制说明

OMP Extension 的核心概念：

- **Extension 文件** — 放在 `~/.omp/agent/extensions/*.ts`，OMP 启动时自动加载
- **事件驱动** — `session_start`、`turn_end`、`session_shutdown` 等生命周期事件
- **`status` segment** — 添加 `status` 到 `rightSegments`，扩展通过 `ctx.ui.setStatus(id, text)` 写入文字
- **无需重新编译** — 直接编辑 .ts 文件，OMP 热加载

其他场景也可以用同一机制：

- 显示当前 Git 分支的 CI 状态
- 显示 VPN 连接状态
- 显示外部服务（如 Jira、飞书）的未读计数

---

## 遇到的问题

- **OMP 的 `usage` segment 不支持 Kimi** — 因为 Kimi Code API 不返回 Anthropic 式的 usage headers，`usage` segment 无法渲染。改用 Extension + `status` segment 替代
- **OMP 没有直接暴露 provider 的 API** — 通过 `session_start` 的 `ctx.model.provider` 字段判断，但这个值在会话内不会跟随模型切换更新，最终选择始终显示
---

## 关系

- **家族**：[Pi 家族](Pi 家族.md)
- **基础**：[OMP](OMP.md)
- **相关实践**：[使用经验沉淀](../../04_场景实战/Pi-OMP/使用经验沉淀.md)
