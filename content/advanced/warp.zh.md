+++
title = "Cloudflare WARP"
description = "免费通过 Cloudflare WARP 连接，无需服务器或配置；也可以把它作为代理之后的额外出口。"
weight = 40
toc = true
+++

WARP 是 Cloudflare 的免费 VPN 服务。Throne 可以通过两种方式使用它：

- **单独使用**，作为你的连接，无需服务器、订阅或配置。参见[无需服务器即可连接](#no-server)。
- **作为额外出口**，加在你的代理之后，让网站看到 Cloudflare 的地址，而不是你的代理服务器的地址。参见[将 WARP 用作额外出口](#exit)。

## 无需服务器即可连接 {#no-server}

Throne 会创建一个免费的 WARP 配置档，然后搜索在你的网络上可用的 Cloudflare 端点，即使在 WARP 被封锁的网络上也是如此。它还会选出能够通过的设置：普通 WireGuard 被封锁时使用垃圾数据包（junk），HTTP/3 被封锁时使用 HTTP/2。

桌面版：

1. 打开 `程序`（Program）→ `新建配置档`（New profile），将 `类型`（Type）设为 `WireGuard`。
2. 点击 `生成 WARP 配置`（Generate WARP config），首次使用时接受 Cloudflare WARP 条款。
3. 点击旁边的 `查找 WARP 端点`（Find WARP endpoint）。出现端点后，点击 `使用此端点`（Use endpoint）；最佳端点已被选中。
4. 填写 `名称`（Name），点击 `确定`，然后使用新配置档[连接](@/get_started/configuration.zh.md#connect)。

Android 版：

1. 在 `配置`（Profiles）界面，点按 `添加服务器配置`（Add profile）→ `手动输入`（Manual settings）→ `WireGuard`。
2. 点按 `生成 WARP 身份`（Generate WARP identity）并接受条款。
3. 点按 `查找 WARP 端点`（Find WARP endpoint）。出现端点后，点按 `使用端点`（Use endpoint）。
4. 点按对勾（`应用`（Apply））并连接。

- 如果搜索没有找到端点，请用同样的方法试试 `MASQUE` 配置档。桌面版上对应的按钮是 `生成 WARP 身份标识`（Generate WARP identity）。
- 如果配置档无法再连接，例如换到另一个网络后，请重新搜索：右键点击它（Android 版点按 ⋮），然后选择 `查找 WARP 端点`。参见[查找可用的端点](#find-endpoint)。
- 如果生成失败，请参阅[如果注册失败](#registration-fails)。
- 请保持 [WARP 出口](#enable)关闭，否则 Throne 会在该配置档之后再添加一个 WARP 跳点。
- 网站看到的是位于你本国的 Cloudflare 地址，因此 WARP 无法打开封锁你所在国家的网站。

## 将 WARP 用作额外出口 {#exit}

你的设备 → 你启动的配置档 → WARP → 互联网。这样网站看到的是 Cloudflare 的地址，而不是你的代理服务器的地址，这对那些封锁 VPN 或数据中心地址的网站很有帮助。

- WARP 适用于你启动的每个配置档，包括代理链和自动选择器，并位于分组的落地代理之后。只有 `自定义 (sing-box 配置)`（Custom (sing-box config)）配置档不经过 WARP。
- WARP 的流量要经由你的代理传输，因此配置档必须能承载它：`WireGuard` 和 `AmneziaWG` 模式需要 UDP，基于 HTTP/3 的 `MASQUE` 也需要。基于 HTTP/2 的 `MASQUE` 只需要 TCP。

## 生成 WARP 配置 {#generate}

1. 打开 `路由`（Routing）→ `网络设置`（Network Settings）→ `WARP` 标签页。
2. 选择 `模式`（Mode）：`WireGuard`、`MASQUE` 或 `AmneziaWG`。
3. 点击 `生成 WARP 配置`（Generate WARP config），首次生成时接受 Cloudflare WARP 服务条款。
4. 按钮上显示“成功!”（Success!）后，点击 `确定`（OK）。

`WireGuard` 和 `MASQUE` 的配置相互独立，在两者之间切换后需要重新生成。`AmneziaWG` 使用 `WireGuard` 的配置。

对于 `MASQUE`，`高级`（Advanced）中默认的 `HTTP 版本`（HTTP Version）使用基于 UDP 的 HTTP/3；`HTTP/2` 基于 TCP 运行，在 UDP 被封锁的网络中也能工作。

### AmneziaWG 模式 {#amneziawg}

当 `WireGuard` 模式因为连接 Cloudflare 的 WireGuard 被封锁而无法连接时，请使用 `AmneziaWG`。它在握手之前发送一些看起来像是连接 `www.cloudflare.com` 的 HTTP/3 (QUIC) 连接的数据包（即签名），以及几个 WARP 能接受的垃圾数据包。WARP 的数据包从你的代理服务器发出，因此起作用的是服务器所在的网络，而不是你的网络。

选择 `AmneziaWG` 时，Throne 会生成签名。之前生成的 WireGuard 配置仍然可用。

### 如果注册失败 {#registration-fails}

Cloudflare 的注册服务器 `api.cloudflareclient.com` 在一些国家被封锁（[#1874](https://github.com/throneproj/Throne/issues/1874)）。请通过你的代理进行注册：

1. 启动一个可用的配置档。
2. 勾选 `设置`（Settings）→ `基本设置`（Basic Settings）→ `通用`（General）→ `更新与下载`（Updates and Downloads）→ `通过代理发送 Throne 自身的请求`（Send Throne's own requests through the proxy）。如果已开启 `系统代理`（System proxy），Throne 已经会这样做。
3. 再次点击 `生成 WARP 配置`。

- “有用代理的请求，但未启动配置档。”（Request with proxy but no profile started.）：请先启动一个配置档。
- 如果开启了 `禁用混合入站`（Disable mixed inbound），该请求还需要 Tun 模式。
- 开启[断网保护（kill switch）](@/advanced/kill_switch.zh.md)后，请在配置档以 Tun 模式运行时生成配置，或者开启 `通过代理发送 Throne 自身的请求` 后再生成。

`高级` → `注册`（Registration）中的 `注册域名`（Registration Domains）按顺序列出要尝试的 Cloudflare API 域名，每行一个。列表为空时使用 `api.cloudflareclient.com`。那里的 `分片 TLS`（Fragment TLS）与 [TLS 分片](@/advanced/presets.zh.md#tls-fragment)作用相同，但仅在注册直接连接时生效，经由正在运行的配置档注册时不生效。

## 开启 WARP {#enable}

勾选 `路由`（Routing）→ `启用 WARP`（Enable WARP）即可开启，取消勾选即可关闭。正在运行的配置档会以新设置重新启动。`网络设置` 的 `WARP` 标签页中也有同样的选项；如果在那里更改，请自行重启正在运行的配置档。

如果当前模式没有配置，或者 `AmneziaWG` 缺少签名，就无法开启 WARP：请先生成配置。要确认 WARP 是否生效，请打开一个显示 IP 地址的网站，它应当显示一个 Cloudflare 的地址。

## 让部分流量绕过出口 {#warp-bypass}

`绕过 WARP`（Bypass WARP）会让流量经过你的配置档，但不经过 WARP 这一跳。请在路由配置档编辑器中设置（`路由` → `编辑当前配置档`（Edit current profile））：

| 目标 | `默认出站`（Default outbound） | 网站填入 |
| --- | --- | --- |
| 大部分流量经过 WARP，部分网站不经过 | `代理`（Proxy） | `绕过 WARP` 列表 |
| 大部分流量不经过 WARP，部分网站经过 | `绕过 WARP` | `代理` 列表 |

规则也可以把流量发送到 `绕过 WARP`（参见[路由](@/guides/routing.zh.md#advanced-rules)）。WARP 关闭时，它与 `代理` 的效果相同。

## 将 WARP 用作普通配置档 {#warp-profiles}

按[无需服务器即可连接](#no-server)创建的 WARP 配置档会直接连接 Cloudflare，也可以作为[代理链](@/advanced/chains.zh.md)中的一个跳点。使用它时请不要勾选 `启用 WARP`（Enable WARP），否则 Throne 会在它之后再添加一个 WARP 跳点。

`网络设置` 中的 `模式` 不会影响它。普通 WireGuard 被封锁时，[查找 WARP 端点](#find-endpoint)会添加垃圾数据包。要让 WireGuard 配置档具备完整的 `AmneziaWG` 模式混淆效果，请勾选 `启用 Amnezia`（Enable Amnezia），点击 `Amnezia 选项`（Amnezia Options），将 `垃圾数据包数量 (Jc)`（Junk Packet Count (Jc)）设为 4、`垃圾数据包最小大小 (Jmin)`（Junk Packet Min Size (Jmin)）设为 40、`垃圾数据包最大大小 (Jmax)`（Junk Packet Max Size (Jmax)）设为 70，并将 H1 到 H4 分别设为 1、2、3 和 4。然后点击 `生成 QUIC 签名`（Generate QUIC signature），输入 `www.cloudflare.com` 并点击 `确定`。

## 查找可用的端点 {#find-endpoint}

当 Cloudflare 的端点在你的网络中被封锁时，WARP 配置档无法连接。要找到一个可用的端点：

1. 右键点击该配置档并选择 `查找 WARP 端点`（Find WARP endpoint），或在其编辑器中点击 `生成 WARP 配置` 或 `生成 WARP 身份标识` 旁边的 `查找 WARP 端点`。
2. 等待 Throne 搜索。它会在找到 5 个可用端点后、连续 10 秒没有找到新端点后，或者运行 90 秒后停止。`停止`（Stop）会提前结束搜索，`重新搜索`（Search again）会从头开始。
3. 选择一个端点并点击 `使用此端点`（Use endpoint）。列表中最好的排在最前：先按 `丢包率`（Loss）（未获应答的握手所占的比例）从低到高排列，再按 `延迟`（Latency）从低到高排列。

每个地址收到的内容都与该配置档实际发送的完全相同，包括它的密钥、垃圾数据包、QUIC 前导包和 TLS 设置。有应答的端点还必须通过真实连接加载 `延迟测试 URL`（Latency Test URL），才会被列出。

`使用此端点` 会设置配置档的服务器地址和端口。如果还要更改其他内容，窗口会先说明：

- 普通 WireGuard 被封锁，但附带垃圾数据包时能够通过：它会勾选 `启用 Amnezia`，并把 `Jc` 设为 4、`Jmin` 设为 40、`Jmax` 设为 70。
- 基于 HTTP/3 的 MASQUE 被封锁，但 HTTP/2 能够通过：它会开启 HTTP/2 回退。
- 配置档从某个 IP 列表获取地址（参见[服务器地址](@/guides/subscriptions.zh.md#server-address)）：它的 `服务器地址`（Server Address）会切换回 `自己的地址`（Own address）。

从编辑器中搜索时，搜索使用编辑器中的设置，更改会在你点击 `确定` 时保存。从右键菜单中搜索时，更改会立即保存；请先关闭该配置档的编辑器。搜索本身不会被保存。

## 经由另一个配置档握手 {#handshake-through}

有些网络只封锁握手，也就是连接的开始阶段。`WireGuard` 或 `MASQUE` 配置档编辑器中的 `握手经由`（Proxy handshake through）会通过另一个配置档发送握手，而流量仍直接发往服务器。桌面版和 Android 版都有此选项，它也可用于 WARP 以外的 WireGuard 服务器。在桌面版上，勾选它并在旁边选择配置档；在 Android 上，点按它即可选择。

- 另一个配置档必须能够传输 UDP。它不能是自动选择器，也不能经由本配置档运行。
- 对于 `MASQUE`，此选项需要 HTTP/3。
- 当本配置档经由另一个配置档连接时（例如在代理链中），此选项不起作用。

## Android 版 {#android}

- 相关设置位于 `设置`（Settings）→ `路由`（Routing）→ `出口方式`（Exit through），其工作方式与桌面版相同，包括 `AmneziaWG`。在那里选择 `Cloudflare WARP` 会开启 WARP，选择 `所选配置`（Selected profile）会关闭 WARP。
- 如果注册被封锁，请先连接，然后开启 `设置` → `订阅`（Subscriptions）→ `使用代理`（Use proxy）。
- 要快速切换 WARP，请打开 `设置` → `路由` → `当前路由配置`（Current routing profile），然后点按 `启用 WARP`（Enable WARP）或 `禁用 WARP`（Disable WARP）。
- WireGuard 和 MASQUE 配置档编辑器中 `生成 WARP 身份`（Generate WARP identity）的下方有 `查找 WARP 端点`（Find WARP endpoint），WARP 配置档的 ⋮ 菜单中也有。从 ⋮ 菜单使用时，更改会立即保存。
