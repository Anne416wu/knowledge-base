---
slug: practice/vaultwarden/autofill
title: "AI 自己闭环：从提示词看一次“多账号自动填充”的落地"
tags:
  - 层/P
  - 家族/AI闭环
  - 类型/案例
---

# AI 自己闭环：从提示词看一次"多账号自动填充"的落地

这次任务的目标很简单：一个测试系统有三个入口（两个内网代理地址 + `localhost:8080`），同一批 10 个测试账号，希望在任何入口点用户名框都能直接列出这 10 个账号。

真正值得记录的，是它怎么被做完的：我全程只给了 10 句左右的自然语言，没有写一行配置，也没有逐步指路；AI 自己做检索、装软件、起服务、改浏览器设置、失败后换路径，直到能登录成功。下面把提示词和它对应的工具动作拆开看。

---

## 提示词与闭环动作

### 1. 给场景，不给方案

> 我日常使用firefox和chrome. 现在有个小困扰. 我是一个开发, 需要对一个系统进行多个不同用户的切换测试, 我们的应用可能存在多个页面的代理地址, 我希望每一个地址在输入用户名的时候都能显示多个预置好的用户名和密码……但是如果我在localhost就需要重新输入, 有没有什么插件提供这种密码管理器

我没有说"装 Bitwarden"，只描述了约束：多地址、多账号、两个浏览器。AI 的动作是 6 次工具调用——`web_search` 4 次查 Bitwarden 与 KeePassXC 的多 URI 支持，`read` 2 次读各自官方文档。产出是一个判断：只有 Bitwarden 的条目模型能"一条记录挂多个 URI"。

### 2. 只问一句取舍

> 哪个口碑好. 我现在感觉 Bitwarden 和KeePassXC这两个里面选择.

它没有凭印象回答，而是 12 次调用（`web_search` 7 + `read` 5）去查审计记录、CVE 历史、Privacy Guides 的推荐口径。这里能看出工具选择的分界：**能引用一手来源的问题，先检索再回答**。

### 3. 一句"你帮我装一下"

> 那你帮我的firefox装一下bitwarden顺便帮我配置一下, firefox装好了chrome同步过去就好了?

这句把任务从"答疑"切到了"执行"。它先用 `bash` 探测本机浏览器与已装扩展，再用 **kimi-cu 直接操作 Firefox 的界面**（`list_apps` → `get_app_state` → `click`）走完 XPI 安装流程——因为扩展安装的确认弹窗没有命令行入口。

### 4. 给一个逃生口

> 你感到实在困难的部分可以要求我手动配置

这句话很关键。它允许 AI 在"卡住"时停下来求援，而不是无限重试或伪造成功。后续遇到 Chrome 商店不可达时，它没有硬啃，而是直接说明并转向下一步。

### 5. 用户自己提出关键约束

> chrome web store是因为网络原因访问不了的, 之后我们再想办法……我看bitwarden需要我创建账号, 密码托管在他们的服务器我有点不放心. 我能托管在自己的电脑上吗

"能托管在自己电脑上吗"是一句提问，AI 据此选了 Vaultwarden（Bitwarden 兼容的自托管服务端），用 `bash` 跑 `docker run`，只绑 `127.0.0.1`，再 `curl` 回读健康检查确认服务真的起来了。

### 6. 报错原样粘贴

> Insecure URL not allowed. All URLs must use HTTPS.

这一句触发了整条链路里最长的一次闭环（15 次调用）：`bash` 8 次把自签 CA、服务器证书、系统信任全做完，**kimi-cu 6 次**进 Firefox 改 `security.enterprise_roots.enabled`。全程没有靠"应该好了"，而是 `curl` 拿到 200、浏览器里真的登录成功才结束——具体拆解见下面两节。

### 7. 数据一次性给全

> 10.x.x.x:8088 与 10.x.x.x:31018 两个内网代理（同一业务路径）、localhost:8080 本地代理，一起配置上 admin … wuqx31 …（10 组账号）

它用 `bw` CLI 批量建条目：主密码走 `BW_PASSWORD` 环境变量避免进 shell history，每个条目挂 3 个 URI 并带匹配规则（内网用 Starts with 到业务路径，localhost 用 Host），建完 `bw sync` 回读条数校验。

### 8. 追加一个运维问题

> 对了, 你现在是不是用docker在我本地启用服务器啊, 如果我电脑重启docker会自动启动的是吧

它没有直接答"会"，而是去读 Docker Desktop 的 `settings-store.json`，发现 `AutoStart: false`，据此指出"容器自启 ≠ Docker 自启"，两个条件缺一不可。

### 9. 让它把自己的过程交出来

> 我想把以上过程分享给别人, 我了解到可以 omp export, 但是里面有一些我的密码之类的重要信息, 我听说有anoymize, 怎么用

先用内置导出 + 匿名化，发现结果把内容整段替换成了占位符，不可读；于是自己写了个转换脚本（`write` 生成，`edit` 三轮加固消毒规则），从会话 JSONL 直接生成可读 Markdown，并在导出后跑了一遍敏感串扫描确认 0 命中。这一步没有任何工具现成可用，是它自己造的。

---

## 展开：TLS 从报错到可用的七步

1. **先探工具链** — `which mkcert / brew / openssl / docker images`：没装 mkcert，但有 openssl 3，于是不引入新依赖。
2. **建本地根 CA** — 有效期 10 年，`CN=Local Vault CA`，私钥 `chmod 600`。
3. **签服务器证书** — CSR 用 `CN=localhost`，再用扩展配置把 SAN 补全：

```bash
openssl req -x509 -newkey rsa:2048 -sha256 -nodes -days 3650 \
  -keyout ca.key -out ca.crt -subj "/CN=Local Vault CA"
openssl req -newkey rsa:2048 -sha256 -nodes -keyout server.key -out server.csr \
  -subj "/CN=localhost"
printf 'subjectAltName=DNS:localhost,IP:127.0.0.1\nbasicConstraints=CA:FALSE\nkeyUsage=digitalSignature,keyEncipherment\nextendedKeyUsage=serverAuth\n' > ext.cnf
openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial \
  -days 3650 -sha256 -extfile ext.cnf -out server.crt
```

- **SAN 是成败点**：现代浏览器不认 CN，`https://localhost:8443` 和 `https://127.0.0.1:8443` 两个名字都要写进 SAN，少一个就报错
- 用独立 CA 签，而不是服务器证书自签：以后换证书、加别的本地服务，都不用重做信任
- 签完顺手 `openssl x509 -noout -ext subjectAltName` 回读一次，确认扩展真的写进去了

4. **系统信任** — `security add-trusted-cert -r trustRoot -k login.keychain-db ca.crt`：只信任这一个根，不是关掉校验、也不是 `curl --insecure` 糊过去。
5. **带 TLS 重启容器** — 加 `ROCKET_TLS` 指向证书与私钥，`DOMAIN=https://localhost:8443`（扩展自己也会校验这个值是不是 https）。
6. **双路验证** — 带 `--cacert ca.crt` 的 `curl .../alive` 证明证书链完整；不带 `--cacert` 的 `curl` 证明系统钥匙串信任生效。两条都通，才算服务端 OK。
7. **浏览器侧** — Chrome 用 `--headless=new --dump-dom` 拉页面，看返回的是 Web Vault 还是证书错误页；Firefox 不读系统钥匙串，必须开 enterprise roots，而这没有命令行入口——于是有了下一节。

---

## kimi-cu：给 AI 一双手

一句话：它是 omp 里的设备层，把 macOS 的辅助功能（AX）树和截图包成工具，AI 通过写 JSON 到 `xd://mcp__kimi_cu_<动作>` 来驱动真实的桌面应用——不是模拟浏览器 DOM，是真的点窗口里的控件。

### 提供什么

- **观察** — `list_apps` / `list_windows` 找窗口；`get_app_state` 取状态（`ax` 树 / 截图 / 两者），`get_window_state` 按窗口 id 抓图
- **操作** — 按索引 `click`、`type_text` 输入、`press_key` 快捷键、`set_value` 直接赋值、`scroll` / `drag`、`paste`、`perform_secondary_action`（右键菜单、展开等）
- **生命周期** — `launch_app`、`activate_window`

### 为什么这一步非它不可

`about:config` 没有稳定 API。`open -a Firefox 'about:config?filter=...'` 只能把页面打开，后面的"接受风险提示 → 定位 pref → 翻转 → 确认值变 true"全是界面操作。用 AX 树做的优势是：每个控件都有索引，`click(index)` 不依赖屏幕坐标，窗口被遮挡或分辨率变化都不影响；每步动作后重新取状态，就能确认到底有没有点中。

这次的实际序列：

- `list_windows` 确认 Firefox 在跑、目标页已加载
- `get_app_state(mode=ax)` 读到 about:config 的风险提示页，拿到按钮索引
- `click` 接受提示 → 再取状态，确认进入设置列表
- 点搜索框、`type_text` 输入 `security.enterprise_roots.enabled`，取状态确认列表只剩一行
- 翻转后取状态复核当前值

### 两个边界

- **持久化不靠点** — 界面改了立即生效，但仍往 profile 的 `user.js` 追加 `user_pref("security.enterprise_roots.enabled", true);`，保证重启后还在。UI 负责"立刻生效"，文件负责"长期有效"
- **AX 树可能不全** — 不暴露 AX 的应用（部分 Electron / 自绘界面）只能退回截图 + 坐标，此时索引失效、每步都要重新取状态；这也是它每次动作后都回读的原因

工程细节：事件默认优先后台投递，不抢焦点，所以自动化跑的时候你还能用别的窗口。

---

## 闭环里实际用到的工具

按"解决什么问题"分：

- **`web_search` + `read`** — 事实来源。选型、审计记录、镜像文档、扩展对 HTTPS 的硬性要求，都先查后说，避免凭印象给结论。
- **`bash`** — 所有能用命令验证的环节：环境探测、`docker run`、`openssl` 签证书、`curl` 健康检查、`sqlite` 计数、`bw` CLI 批量建条目、读 JSON 配置。
- **kimi-cu（图形界面自动化）** — 没有命令行的部分：安装扩展时的弹窗、`about:config` 改项、浏览器证书信任页、扩展的服务器地址与内联菜单开关。这类操作用 UI 自动化做，比教用户点 8 步更可靠。
- **`write` + `edit`** — 造工具：把"导出可读对话"这种一次性需求写成脚本，再按扫描结果迭代消毒规则。

一个共同点：**每个动作都留了可回读的证据**。不是"我配好了"，而是 `curl` 返回 200、`select count(*)` 返回 10、扩展里能登录、重启后数据还在。

---

## 另外两个"自闭环"的瞬间

### 数据丢失 → 用 SQL 证明 → 换存储方式

第一次用宿主机目录挂载数据，写入 10 条后重启，数据库里 `ciphers` 表 0 行。它没有猜，直接进容器查 SQLite 计数确认丢写，改成 Docker named volume 后同样重启复测，计数为 10 才收工。写 SQLite 到 macOS 的 bind mount 上会丢事务——这个坑是被证据逼出来的，不是被文档提醒的。

### Chrome 走不通 → 换路径而不是重试

商店打不开是网络限制，不是配置错。它保留了 Firefox 这条已跑通的路径，说明 Chrome 需要等网络条件，而不是假装解决。

---

## 提示词方面值得复用的四点

- **给约束和验收标准，不给实现路径** — "每个地址都要能列出多个账号"比"装个密码管理器"约束更强，选项更开放。
- **报错原样粘贴**，别转述 — `Insecure URL not allowed` 这七个词直接决定了后面整条 TLS 链路。
- **留逃生口** — "实在困难可以要求我手动"能防止 AI 在死路上消耗，也降低它编造成功的概率。
- **要求证据而非结论** — 重启后还在吗、用 CLI 查过吗、真的能登录吗；这三问是这次没有返工的原因。

---

## 结果

三个入口，10 个账号，点开用户名框直接下拉选择，自动填充；服务只监听本机回环，数据在本机 Docker 卷里，开机自启已确认。整个落地过程约 80 次工具调用，我手动介入的只有几处：确认安装扩展、粘贴账号清单、提供主库口令。

---

## 附录

`vaultwarden-multi-account-autofill-appendix.md` 是完整会话记录：每轮的调用链、命令、输出都在里面（账号密码、内网地址、公司域名已脱敏）。想看某一步到底执行了什么，直接搜关键词比看结论快。
---

## 关系

- **上层索引**：[实践索引](../../index.md)
- **附录**：[vaultwarden-multi-account-autofill-appendix](vaultwarden-multi-account-autofill-appendix.md)
