+++
title = "VPN 配置档"
description = "设置 OpenVPN、OpenConnect、IKEv2、SSTP、Tailscale 和 NetBird 配置档，使用一次性验证码登录，并让工作 VPN 与代理同时运行。"
weight = 50
toc = true
+++

Throne 可以连接 OpenVPN、IKEv2 和 SSTP 服务器以及 Cisco AnyConnect 和兼容的 VPN（OpenConnect），还可以加入 Tailscale 和 NetBird 网络。这些 VPN 客户端已经内置，无需另行安装。Throne for Android 有相同的配置档类型，参见 [Android 版](#android)。

## OpenVPN {#openvpn}

通过 `程序`（Program）→ `从文件导入`（Import from file）（`Ctrl+O`）导入 `.ovpn` 文件，或将文件拖到主窗口上。

- 只支持 `dev tun` 的客户端配置。TAP 配置和服务器端配置会被拒绝。
- 不支持 PKCS#12 证书包。请将 CA、证书和密钥导出为 PEM 格式，再分别粘贴到 `CA 证书`（CA Certificate）、`客户端证书`（Client Certificate）和 `客户端钥匙`（Client Key）中。
- 如果该文件从单独的文件读取登录信息（`auth-user-pass`），请在配置档中填写 `用户名`（Username）和 `密码`（Password）。
- Throne 无法使用的选项会列在日志中。

## OpenConnect {#openconnect}

`类型`（Flavor）用于选择服务器类型：留空或 `anyconnect`（Cisco AnyConnect 及兼容服务器）、`gp`（Palo Alto GlobalProtect）、`fortinet`、`f5`（F5 BIG-IP）、`pulse`（Pulse Connect Secure）或 `nc`（Juniper Network Connect）。

Throne 可以从文件、剪贴板或订阅导入 AnyConnect XML 配置文件（每台服务器一个配置档）、`openconnect` 命令行（例如 `openconnect --protocol=gp --user=alice vpn.example.com`），以及包含 `protocol=` 行的配置文件。

`认证组`（Auth Group）用于预先选择组、认证域或网关。部分 GlobalProtect、F5 和 Fortinet 门户需要在 `服务器路径`（Server Path）中填写其 URL 的路径部分。

## IKEv2 {#ikev2}

通过 `程序`（Program）→ `新建配置档`（New profile）→ `类型`（Type）`IKEv2` 创建配置档，并填写 VPN 服务商提供的设置。

- **`方法`**（Method）是登录方式：`预共享密钥`（Pre-shared key）、`用户名和密码 (EAP-MSCHAPv2)`（Username and password (EAP-MSCHAPv2)）、`证书`（Certificate）或 `EAP-TLS`。
- **`远程 ID`**（Remote ID）是服务器必须出示的身份标识。留空时，服务器的证书必须与地址相符。
- **`CA 证书`**（CA Certificate）是签发服务器证书的 CA，使用 PEM 格式。留空时使用系统自带的 CA。
- **`传输`**（Transport）默认为 `UDP`。如果你的网络封锁了它，请尝试 `UDP 封装`（UDP encapsulation）或 `TCP`。端口留空时，`UDP` 使用 500，其他两种使用 4500。

## SSTP {#sstp}

SSTP 通过 HTTPS 运行，因此在其他 VPN 类型被封锁的地方往往仍然可用。创建配置档时将 `类型` 设为 `SSTP`，并填写服务器地址、`用户名`（Username）和 `密码`（Password）。如果服务器使用 EAP-TLS，请设置 `客户端证书`（Client Certificate）和 `客户端钥匙`（Client Key）来代替密码。

## 共有的选项 {#vpn-options}

- **`仅路由通告的网络`**（Only route advertised network，默认开启，SSTP 默认关闭）：只有发往 VPN 服务器所通告网络的流量才会进入隧道，到达该配置档的其他流量会被阻止。如果 VPN 需要承载所有流量，请关闭此项。带有 `redirect-gateway` 的 `.ovpn` 文件在导入时会关闭此项。
- **`隧道 DNS`**（Tunnel DNS，NetBird 也有）：`优先`（Prefer，默认）只通过 VPN 的 DNS 服务器解析服务器声明的域名（即其 split DNS 域名）。`严格`（Strict）还把所有远程 DNS 查询都发给它们，因此它们无法解析的域名将解析失败。`无`（None）忽略它们。

## 登录 {#sign-in}

Throne 使用已保存的 `用户名` 和 `密码` 登录。当服务器要求提供更多信息时，会打开 `VPN 认证`（VPN Authentication）窗口：

- **问题或表单**，例如第二个密码：填写后点击 `提交`（Submit）。
- **登录页面：** 点击 `浏览器中打开`（Open in browser），在浏览器中完成登录，然后关闭该窗口。
- **没有密钥的 Tailscale 或 NetBird：** 点击 `浏览器中打开`（Open in browser）并登录，之后窗口会自动关闭。如果代码在此之前过期，请点击 `获取新代码`（Get a new code）。
- **只能在浏览器内完成的单点登录（SSO）** 目前尚不支持。请使用用户名和密码；对于 OpenConnect，也可以在配置档的 `高级`（Advanced）设置中填写会话 `Cookie`。

如果服务器拒绝了已保存的登录凭据，Throne 会请你输入仅用于本次会话的凭据。`运行时统计`（Runtime Stats）标签页显示每个 VPN 连接的状态。

## OTP 管理器 {#otp-manager}

许多工作 VPN 要求输入身份验证器应用生成的一次性验证码。Throne 内置了自己的身份验证器：`工具`（Tools）→ `OTP 管理器`（OTP Manager）。

- **添加条目**：`导入`（Import）→ `来自链接或文本`（From link or text）（`otpauth://` 链接、Google Authenticator 导出的 `otpauth-migration://`、JSON 或 Base32 密钥）、`手动添加`（Add manually）、`来自剪贴板`（From clipboard）或 `来自 QR 图像文件`（From QR image file）。`扫描二维码`（Scan QR code）会在屏幕上查找二维码。
- **复制验证码**：点击条目，或使用托盘菜单中的 `OTP 代码`（OTP codes）。
- `删除`（Delete）会永久移除条目。

OTP 条目会包含在[备份](@/guides/backup.zh.md#backup-restore)中（`OTP 条目`（OTP entries）），请妥善保管备份文件。

### 在 VPN 配置档中使用验证码 {#bind-otp}

1. 打开 OpenVPN 或 OpenConnect 配置档，在 `OTP` 中选择对应条目。
2. 如果服务器要求把验证码作为密码的一部分，请在验证码所在的位置写上 `{otp}`，例如 `MyPassword{otp}`。对于 OpenConnect，`{otp}` 在软件令牌和表单字段中同样有效。
3. 点击 `确定`（OK）。

此后 Throne 每次连接时都会填入新的验证码，并自动回应服务器的验证码提示。对于 OpenVPN 静态质询，请在 `静态质询`（Static Challenge）中填写质询文本。

## 分离隧道：让工作 VPN 与代理并行 {#split-tunnel}

路由配置档可以在你运行的配置档之外，同时启动本页上任意类型的 VPN 配置档。发往 VPN 所通告网络的流量经由 VPN 传输，其余流量按路由配置档处理。

1. 打开 `路由`（Routing）→ `网络设置`（Network Settings）→ `路由`（Routing），选中你正在使用的路由配置档，点击 `编辑`（Edit）。
2. 在 `端点`（Endpoints）标签页中选择该 VPN 配置档，点击 `添加`（Add），然后点击 `保存`（Save）。拥有 VPN 配置档后，该标签页才会出现。
3. 确认该路由配置档处于启用状态，然后启动你平时使用的配置档，VPN 会随之启动。

每个端点都会在 `规则`（Rules）标签页中添加一行带有 `端点`（Endpoint）标记的规则。它只能移动：位于它上方的规则会先被检查。

- 用作端点的配置档不能同时是你启动的配置档，也不能是其中的跳点。
- 端点可以是出口为 VPN 配置档的代理链。`允许路由到内部跳点`（Allow routing to inner hops）还会路由到代理链内部的此类跳点。
- 端点中的跳点不能运行在 Xray 上，也不能是额外核心或完整配置类配置档。

完整示例请参见[常用方案](@/guides/recipes.zh.md#corporate-vpn)。

## Tailscale {#tailscale}

Tailscale 配置档会加入你的 tailnet，让你可以访问自己的 Tailscale 设备，或将其中一台用作出口节点。通过 `程序` → `新建配置档`（New profile）→ `类型`（Type）`Tailscale` 创建：

| 字段 | 作用 |
| --- | --- |
| `认证钥匙`（Auth key） | 用于登录你的 tailnet 的密钥，在 Tailscale 管理控制台中创建。留空时在浏览器中[登录](#sign-in)。 |
| `控制 URL`（Control URL） | 仅在使用自建控制服务器时才需更改。 |
| `主机名`（Hostname） | 此设备在 tailnet 中的名称。 |
| `出口节点`（Exit node） | 用于发送互联网流量的 tailnet 设备。`出口节点允许LAN访问`（Exit node allow LAN access）可保留对本地网络的访问。 |
| `接受路由`（Accept routes） | 使用其他设备通告的子网路由。 |
| `通告出口节点`（Advertise exit node）、`通告路由`（Advertise routes） | 将这台电脑作为出口节点提供出去，或提供子网（以逗号分隔）。 |
| `Ephemeral (短暂)` | 该设备离线后会被 tailnet 移除。 |
| `全局 DNS`（Global DNS） | Tailscale 的 DNS 是否也使用 tailnet 的全局域名服务器。 |

Throne 把登录状态保存在 `tailscale` 文件夹中，把收到的 Taildrop 文件保存在 `Taildrop` 文件夹中，两者都位于[数据文件夹](@/reference/files.zh.md#data-folder)中。来自 Throne 1.4.1 或更早版本的配置档需要再登录一次。

tailnet 名称（位于 `ts.net` 下）使用 Tailscale 的 DNS 解析，其他域名使用你平常的 DNS 设置。URL 测试和自动选择器会跳过 Tailscale 配置档。

## NetBird {#netbird}

NetBird 配置档会加入你的 NetBird 网络，让你可以访问自己的 NetBird 设备，或使用出口节点。通过 `程序` → `新建配置档`（New profile）→ `类型`（Type）`NetBird` 创建：

| 字段 | 作用 |
| --- | --- |
| `设置密钥`（Setup key） | 用于添加此设备的密钥，在 NetBird 控制台中创建。留空时在浏览器中[登录](#sign-in)。 |
| `管理服务器 URL`（Management URL） | 仅在使用自建服务器时才需更改。 |
| `出口节点`（Exit node） | 互联网流量经由哪里发送：网络 ID，或某台设备的名称或地址。留空时使用服务器指定的出口节点。 |
| `预共享密钥`（Pre-shared key） | 仅用于设有预共享密钥的网络。它在每台设备上都相同。 |

Throne 把登录状态保存在[数据文件夹](@/reference/files.zh.md#data-folder)的 `netbird` 文件夹中。URL 测试和自动选择器会跳过 NetBird 配置档。

## Android 版 {#android}

以上所有类型在 Android 上都可以使用，并支持相同的导入格式。通过 `添加服务器配置`（Add profile）→ `手动输入`（Manual settings）创建配置档。不同之处：

- **登录。** 当服务器要求的信息超出已保存的登录凭据时，会打开 `需要登录`（Sign-in required）窗口。如果 Throne 的界面已关闭，请点按它的通知。
- **一次性验证码。** 没有 OTP 管理器，请自行输入验证码。`{otp}` 不起作用，桌面版备份中的 OTP 条目也不会被恢复。
- **分离隧道。** 在路由配置档编辑器的 `端点`（Endpoints）卡片中点按 `添加端点`（Add endpoint）。
- **Taildrop。** 收到的文件保存在 Throne 的私有存储空间中，你无法打开它们。
