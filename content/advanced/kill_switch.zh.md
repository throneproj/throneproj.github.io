+++
title = "Kill Switch（断网保护）"
description = "拦截所有不经过 Throne 的流量（即使没有配置档运行时也是如此），并在断网保护把你锁在网络之外时恢复连接。"
weight = 65
toc = true
+++

开启断网保护（kill switch）后，你的电脑只能通过 Throne 发送流量：通过 Tun 模式、本地代理端口，或者作为 Throne 自身的连接。其他所有流量都会被拦截，即使没有配置档运行时也是如此，因此代理停止或连接中断时，应用无法退回到你的普通连接。

{% alert_warning() %}
开启断网保护之前，请先阅读[被锁在网络之外时](#recovery)。
{% end %}

## 它的作用 {#what-it-does}

| 情况 | 哪些流量能通过 |
| --- | --- |
| 配置档以 Tun 模式运行 | 全部流量，经过 Tun 网卡。 |
| 配置档仅以系统代理运行 | 使用代理的应用。忽略代理的应用会被拦截。 |
| 没有配置档运行 | 只有本地网络和[下文的例外](#allowed)。 |

请将 Tun 模式与断网保护配合使用，这样在配置档运行期间所有应用都能正常工作。Throne 退出或崩溃时，断网保护随之结束：崩溃不会让你断网，但此后它也不再保护你。

## 开启断网保护 {#enable}

1. 打开 `设置`（Settings）→ `基本设置`（Basic Settings）→ `安全`（Security）→ `保护`（Protection）。
2. 勾选 `急停开关`（Kill switch），然后点击 `确定`（OK）。

断网保护需要与 Tun 模式相同的权限，参见[要求](#requirements)。在 Linux 和 macOS 上，开启它会重启 Throne 的核心和正在运行的配置档。在你关闭它之前，它每次都会随 Throne 一起启动。

之后窗口标题会显示 `[Kill switch]`，启动按钮上会出现一个锁：

- **绿色：** 配置档正以 Tun 模式运行。
- **琥珀色：** 没有配置档运行或 Tun 模式已关闭，因此大部分流量会被拦截。
- **红色：** 断网保护出现了问题，参见[无法工作时](#failures)。

要关闭它，取消勾选 `急停开关`（Kill switch），或者右键点击启动按钮 → `禁用急停开关`（Disable kill switch）。

## 始终允许的流量 {#allowed}

- **Throne 的核心：** 到你服务器的连接、被你的规则设为 `direct` 的流量、URL 测试，以及 Throne 自身的 DNS 服务器。[额外核心](@/advanced/chains.zh.md#extra-core)（Extra Core）程序也会被放行。
- **Tun 网卡和环回地址**（`127.0.0.1`、`::1`），应用通过环回地址访问本地代理端口。
- **本地网络：** `10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`、`169.254.0.0/16`、`224.0.0.0/4`、`255.255.255.255`、`fc00::/7`、`fe80::/10` 和 `ff00::/8`。在 `设置`（Settings）→ `Tun 设置`（Tun Settings）中关闭 `私有地址范围绕过`（Private Range Bypass）后，这些范围也会被拦截；修改它的列表不会改变这些范围。
- **网络基础协议：** DHCP、IPv6 邻居发现和路由器发现，以及组播组消息，让你的电脑保留它的地址。
- **[Throne API](@/advanced/api.zh.md) 的回复**，当它在某个网络地址上监听时。

其他程序发往本地地址的 DNS 查询（端口 53 和 853）仍会被拦截，因为路由器会把这些查询转发到隧道之外。在 Linux 上，如果 `/etc/resolv.conf` 中指定了这样的服务器，Throne 会发出警告：在 Tun 模式下，请使用 systemd-resolved（Throne 会把它指向隧道），或者使用你的网络之外的 DNS 服务器。

其他所有流量都会被拦截，包括：

- Throne 自身的请求，例如订阅更新、更新检查和 WARP 注册。它们只有在 Tun 模式下，或者在配置档运行且开启了 `系统代理`（System proxy）或 `设置`（Settings）→ `基本设置`（Basic Settings）→ `通用`（General）→ `更新与下载`（Updates and Downloads）→ `通过代理发送 Throne 自身的请求`（Send Throne's own requests through the proxy）时才能工作。
- 这台电脑为其他设备、容器或虚拟机转发的流量，除非它经过 Tun 网卡或留在本地网络内。
- 其他 VPN 应用。

## 要求 {#requirements}

| 系统 | 断网保护需要什么 |
| --- | --- |
| Windows | 核心拥有管理员权限，参见 [Windows 上的权限](@/guides/tun_mode.zh.md#privileges-windows)，并且 `Base Filtering Engine` 服务正在运行。 |
| Linux | 核心通过 SUID 位以 root 身份运行；只具有能力（`setcap`）是不够的。需要 Linux 5.12 或更高版本，并支持 nftables 和 conntrack 标签（`CONFIG_NFT_CT`、`CONFIG_NF_CONNTRACK_LABELS`）。 |
| macOS | 核心通过 SUID 位以 root 身份运行。`/etc/pf.conf` 必须加载 `com.apple` 锚点，默认情况下就是如此。 |

Throne 会像为 Tun 模式那样设置这些权限，参见 [Tun 模式的权限](@/guides/tun_mode.zh.md#privileges)。

## 无法工作时 {#failures}

当断网保护已开启但无法启动或停止工作时，Throne 会显示“Kill switch is not active”（断网保护未生效）及其原因。缺少权限时点击 `赋予特权`（Grant privileges）（在 Windows 上，如果你的账户无法授予权限，或授予后没有生效，则点击 `以管理员身份重启`（Restart as administrator）），其他问题点击 `重试`（Retry），或者点击 `禁用断网保护`（Disable kill switch）。在此之前，不会拦截任何流量，Throne 也不会启动配置档。

日志和 [Throne API](@/advanced/api.zh.md) 中的 `kill_switch_error` 会以代码形式给出原因：

| 代码 | 含义 |
| --- | --- |
| `privilege` | 缺少权限，参见[要求](#requirements)。 |
| `unsupported` | 系统缺少[要求](#requirements)中的其他条件，例如 Linux 上的 nftables 或以 root 运行的核心。 |
| `config` | 断网保护的设置无效，例如 Tun 地址。 |
| `tampered` | 其他程序反复移除规则或关闭防火墙。 |
| `crash`、`timeout`、`internal` | 守卫进程已停止或未能及时启动。`Retry` 通常有效。 |
| `overridden` | 无界面 Throne 是以 `--no-kill-switch` 启动的。 |

在 Linux 上，在没有 `CAP_SETGID` 的容器或用户命名空间中，断网保护会继续拦截所有流量，Throne 则拒绝启动配置档（窗口标题显示 `[断网保护正在拦截流量]`），直到你点击 `禁用断网保护`（Disable kill switch）。

## 被锁在网络之外时 {#recovery}

Throne 的设置无需互联网连接即可使用，因此可以在设置中或通过启动按钮关闭断网保护。

如果 Throne 没有响应：

1. 退出 Throne，或者在任务管理器中结束它。它的守卫进程会在几秒内移除防火墙规则。
2. 如果流量仍被拦截，请自行结束守卫进程：
   - **Windows：** 在任务管理器 → `详细信息`（Details）中结束所有 `ThroneCore.exe`，或者重启 Windows。
   - **Linux：** 运行 `sudo pkill -f 'ThroneCore --guard'`。
   - **macOS：** 运行 `sudo pkill -f 'ThroneCore --guard'`。如果规则仍然存在，请再次启动 Throne（它的核心会移除这些规则）或者重启 macOS。
3. 启动 Throne，并在做其他任何事情之前先关闭断网保护。

## Android 版 {#android}

在 `设置`（Settings）→ `通用`（General）→ `急停开关`（Kill switch）中开启断网保护。它在 `VPN` 模式和 [`Root`](@/android/modes.zh.md#root) 模式下有效，在 `仅代理`（Proxy only）模式下无效。

它在你下次连接时生效。此后，只要 Throne 未连接，应用就无法上网：启动过程中、启动失败后，以及你停止 Throne 之后。此时会显示通知“急停开关正在拦截流量”（Kill switch is blocking traffic），其中有 `禁用急停开关`（Disable kill switch）按钮。

- 只要 `设置` → `TUN / VPN` → `绕过私有网段`（Bypass private ranges）处于开启状态（默认），本地网络就仍可访问。
- 被[分应用代理](@/android/modes.zh.md#per-app-proxy)排除在 VPN 之外的应用不会被拦截。
- Throne 自己的请求（例如订阅更新）只有在配置档运行时才能成功。
- 当另一个 VPN 应用连接，或你在 Android 设置中断开 VPN 时，断网保护随之结束。
- 手机重启后，或 Android 关闭 Throne 后，在 Throne 重新连接之前，任何流量都不会被拦截。要覆盖这些情况，请同时开启 Android 的“屏蔽未使用 VPN 的所有连接”（Block connections without VPN），参见[始终开启的 VPN](@/android/permissions.zh.md#always-on)。

## 无界面 Throne {#headless}

[无界面 Throne](@/headless/_index.zh.md) 具有相同的断网保护：`thronectl settings set kill_switch=true`。在 Linux 上，它需要一个以 root 身份运行的单元（unit），或者一个带有 SUID 位的核心，参见 [Linux 上的权限](@/headless/installation.zh.md#linux-privileges)。如果断网保护让你无法访问这台电脑，请用 `--no-kill-switch` 启动 Throne 一次，参见[恢复访问](@/headless/recovery.zh.md#recovery)。
