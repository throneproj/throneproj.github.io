+++
title = "常见问题"
description = "关于 Throne 桌面版常见问题的简短回答。"
weight = 10
toc = true
+++

如果遇到故障，请参阅[故障排除](@/help/troubleshooting.zh.md)。

## Throne 与 Nekoray 有什么不同？ {#nekoray}

Throne 是 Nekoray 的延续，Nekoray 已不再开发。Throne 运行在自己的基于 sing-box 的核心 ThroneCore 上，只有 Xray 配置档才会用到 Xray，并新增了自动选择器、Cloudflare WARP、OpenVPN 和 OpenConnect 配置档、备份以及 Android 应用等功能。Throne 无法读取 Nekoray 的配置；请参阅[从 Nekoray / NekoBox 迁移](@/help/migrating.zh.md)。

## 没有服务器或订阅也能连接吗？ {#no-server}

可以，通过 Cloudflare WARP 免费连接。创建一个 WARP 配置档，让 `查找 WARP 端点`（Find WARP endpoint）选出在你的网络上可用的端点。参见[无需服务器即可连接](@/advanced/warp.zh.md#no-server)。

## 找不到文档中提到的菜单项或设置，它在哪里？ {#missing-option}

按 `Ctrl+K` 并输入设置的名称即可找到并打开它。如果找不到该项，可能是你的版本比本文档描述的版本旧，或者该项只存在于其他系统上。参见[搜索设置](@/reference/shortcuts.zh.md#command-palette)。

## 有便携模式吗？ {#portable}

有。Windows 和 Linux 的 ZIP 版本会将所有数据保存在程序旁边的 `config` 文件夹中，因此你可以把整个 `Throne` 文件夹复制到其他位置或其他电脑。软件包、Linux 安装脚本以及 macOS 应用会将数据保存在你的用户文件夹中。参见[命令行、文件与日志](@/reference/files.zh.md#data-folder)。

## 我可以在 Android 上使用 Throne 并把设置迁移过去吗？ {#android}

可以。[Throne for Android](@/android/_index.zh.md) 使用相同的核心和相同的备份格式。在 `设置` → `基本设置`（Basic Settings）→ `备份`（Backup）中创建备份，将 `.thrbackup` 文件复制到手机，然后在应用中恢复；反过来也可以。参见[备份、更新与迁移](@/guides/backup.zh.md#desktop-android)。

## Throne 能在没有窗口的服务器上运行吗？ {#headless}

可以。`Throne --headless` 可以运行在服务器、路由器或容器中；Linux 软件包包含用于它的 systemd 服务，另外还有 Docker 镜像。你可以用 `thronectl` 或它的 [Web 界面](@/headless/web.zh.md)控制它。参见[无界面 Throne](@/headless/_index.zh.md)。

## 我可以用脚本或 Stream Deck 控制 Throne 吗？ {#scripts}

可以。开启 `设置`（Settings）→ `Integration Settings` → `Throne API`，然后使用 `thronectl`：例如，把 `thronectl toggle` 设在 Stream Deck 的一个按键上即可连接和断开。不使用 API 时，[全局热键](@/reference/shortcuts.zh.md#global-hotkeys) `启动/停止配置档`（Start/Stop Profile）和 `切换 Tun 模式`（Toggle Tun mode）也可以在任何应用中使用。参见 [Throne API 与 thronectl](@/advanced/api.zh.md)。

## 为什么杀毒软件会将 Throne 标记为威胁？ {#antivirus}

这些都是由正常功能引起的误报：更新程序会替换程序文件，Throne 会在 Windows 上写入注册表项，Tun 模式会更改网络设置（[#1127](https://github.com/throneproj/Throne/issues/1127)）。请只从官方[下载页面](@/downloads.zh.md)下载 Throne，并将 Throne 文件夹添加为例外。杀毒软件的网络防护也可能在没有任何提示的情况下阻止 Tun 模式；参见[故障排除](@/help/troubleshooting.zh.md#tun)。

## 我的设备 ID（HWID）会被发送给别人吗？ {#hwid}

只有在你开启时才会。`设置` → `基本设置` → `订阅`（Subscriptions）→ `请求`（Requests）→ `启用在更新订阅时发送硬件ID、设备型号以及 OS 版本`（Enable sending HWID, device model, and OS version when updating subscription）默认关闭；开启后，这些值只会随订阅请求发送。每个分组都可以在其 `高级`（Advanced）订阅设置中通过 `发送硬件标识`（Send HWID）覆盖此设置。有些服务商要求发送这些信息。参见[隐私与网络请求](@/reference/privacy.zh.md#hwid)。

## 有断网保护（kill switch）吗？ {#kill-switch}

有：`设置` → `基本设置` → `安全`（Security）→ `保护`（Protection）→ `急停开关`（Kill switch）。Throne 运行期间，它会拦截所有不经过 Throne 的流量，即使没有配置档运行时也是如此；它需要与 Tun 模式相同的权限。参见 [Kill Switch（断网保护）](@/advanced/kill_switch.zh.md)。在 Android 上，请开启 `设置` → `通用`（General）→ `急停开关`（Kill switch）；参见 [Android 上的断网保护](@/advanced/kill_switch.zh.md#android)。

## 为什么 Tun 模式需要管理员或 root 权限？ {#tun-admin}

Tun 模式会创建一个捕获系统流量的虚拟网卡，而操作系统只允许管理员这样做。系统代理模式不需要特殊权限。只有核心会获得这些权限，Throne 窗口不会：在 Windows 上，你只需通过 `赋予特权`（Grant privileges）授予一次（参见 [Windows](@/guides/tun_mode.zh.md#privileges-windows)）；在 Linux 和 macOS 上，核心会获得 root 权限（参见[权限](@/guides/tun_mode.zh.md#privileges)）。

## Linux 上真的需要 SUID 位吗？ {#linux-suid}

Tun 模式需要核心具有 root 权限，而 Throne 窗口以你的普通用户身份运行，所以不要用 `sudo` 启动 Throne。默认情况下，Throne 会使用 `pkexec`（polkit）将 `ThroneCore` 的所有者改为 root，并设置其 SUID 位。你也可以改用 `setcap` 为核心授予五项能力（capabilities）。要让 Throne 不再请求权限，请开启 `设置` → `基本设置` → `安全` → `权限`（Privileges）→ `禁止权限请求`（Disable privilege request）。参见 [Tun 模式](@/guides/tun_mode.zh.md#privileges-linux)。

## 为什么 Throne 被强制关闭后无法上网？ {#force-quit}

开启 `系统代理`（System proxy）后，Throne 会在配置档运行期间将系统的代理设置指向它的本地端口，并在配置档停止或 Throne 退出时移除该设置。如果 Throne 被强行结束，该设置会保留下来，应用会尝试使用一个已不再运行的代理。解决方法：启动 Throne，在勾选 `系统代理` 的情况下启动任意配置档，然后停止它，或通过 `程序`（Program）→ `退出`（Quit）退出。你也可以在系统的网络设置中关闭代理。

## 为什么配置档停止时系统代理会关闭？ {#system-proxy-off}

Throne 只在配置档运行期间设置系统代理，这样应用就不会尝试使用未运行的代理。`系统代理`（System proxy）复选框会保持勾选，当你启动配置档时，Throne 会再次设置代理。参见[系统代理、Tun 模式与局域网共享](@/guides/proxy_modes.zh.md#system-proxy)。

## 为什么 DNS 泄漏测试显示的是我的运营商（ISP）的 DNS 服务器？ {#dns-leak-test}

这通常是正常的。匹配 `direct` 规则的域名会使用 `直连 DNS`（Direct DNS）解析，它通常就是你的运营商的 DNS；在系统代理模式下，应用和浏览器也可能不经过 Throne 自行解析域名。[DNS 泄漏测试](@/guides/dns.zh.md#leak-tests)列出了预期的结果以及需要修改的内容。

## 为什么订阅更新后我的配置档停止了，或者仍在运行？ {#profile-after-update}

只有在你允许时，更新才会停止正在运行的配置档。如果更新会删除正在运行的配置档，Throne 会保留它，除非开启了 `设置` → `基本设置` → `订阅` → `更新时`（When Updating）→ `允许停止活动配置档`（Allow stopping the active profile）。如果服务商只修改了它的设置，Throne 会保存这些设置但不会重新连接；请重新启动该配置档以使用新设置。参见[订阅与分组](@/guides/subscriptions.zh.md#running-profile)。

## 为什么我的订阅中出现了 `Custom` 配置档？ {#custom-config-import}

Throne 会将 sing-box 和 Xray 的 JSON 拆分为每个服务器一个配置档，但会将完整的 Xray 配置（`Custom Xray Config`）、VLESS 以外协议的 Xray 出站（`Custom Xray … Outbound`）以及单个 sing-box 出站（`Custom … Outbound`）原样保留。`selector` 和 `urltest` 等分组类出站不会被导入；请改用[自动选择器](@/guides/testing.zh.md#auto-selector)。参见[协议与导入格式](@/reference/protocols.zh.md#import-formats)。

## 可下载的路由配置档来自哪里？ {#route-profiles-source}

它们来自 [throneproj/routeprofiles](https://github.com/throneproj/routeprofiles) 仓库，内置规则集 `geoip-…` 和 `geosite-…` 的列表也保存在那里。规则集文件本身来自 MetaCubeX meta-rules-dat、Chocolate4U Iran-sing-box-rules 和 runetfreedom russia-v2ray-rules-dat 等项目。参见[路由](@/guides/routing.zh.md#download-profiles)。

## Throne 能使用系统的 Qt 吗？ {#system-qt}

ZIP 版、`.deb` 和 `.rpm` 软件包以及软件源都自带一份 Qt，因此从 Debian 10 和 Ubuntu 20.04 起，它们在每个发行版上的运行方式都相同。这些版本自带的 Qt 包含 IBus 输入法和 Compose 键的输入法插件，可在 X11 下使用，但不包含 fcitx 插件。1.4.6 及更早的版本还提供 `-system-qt` 软件包。现在如果想使用你的发行版提供的 Qt 6，例如为了使用桌面环境的 Qt 主题或 fcitx，请[从源码构建 Throne](@/get_started/installation.zh.md#build-linux)。

## 哪些软件包是官方的？ {#third-party-packages}

官方的有：[GitHub 发布页面](https://github.com/throneproj/Throne/releases)上的文件、Linux 安装脚本、APT 和 RPM 软件源、AUR 中的 `throne` 软件包以及 Homebrew cask `throneproj/tap/throne`。WinGet、Scoop 和 Nix 软件包，以及 `throne-bin` 等其他 AUR 软件包，由社区制作，开发者不为其提供支持（[#1182](https://github.com/throneproj/Throne/issues/1182)、[#1622](https://github.com/throneproj/Throne/issues/1622)）。如果问题只在这类软件包中出现，请将其报告给软件包的维护者。参见[包管理器](@/get_started/installation.zh.md#package-managers)。

## Windows 7、旧版 macOS、旧版 Linux 或旧处理器需要哪个版本？ {#old-systems}

- **Windows 7 SP1、8、8.1 和 1809 之前的 Windows 10：** `windows64.zip`（64 位；1.4.7 及更早版本：`windowslegacy64.zip`）、`windows32.zip`（32 位）或通用安装程序。
- **运行 macOS 11 至 14.3 的 Intel Mac：** `macos-amd64.zip`（1.4.7 及更早版本：`macoslegacy-amd64.zip`）。更旧的 macOS 版本不受支持：1.4.6 是支持 macOS 10.15 的最后一个版本。
- **旧版 Linux 发行版**（Debian 10、Ubuntu 20.04、RHEL 8）：任意 Linux 版本、安装脚本或软件源。
- **不支持 SSE4.2 的处理器：** 任何 Windows 或 Linux 版本都可以，它们都不需要 SSE4.2（[#845](https://github.com/throneproj/Throne/issues/845)）。
- **Naive 配置档：** 需要 Windows 10 或更高版本，在 Windows 7、8 和 8.1 上会以 `naive outbound requires Windows 10 or later` 失败。`windows32.zip` 不包含 Naive，在其中会以 `naive outbound is not included in this build` 失败。

[下载](@/downloads.zh.md)页面的表格列出了每个文件的最低系统要求。
