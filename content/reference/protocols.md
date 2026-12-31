+++
title = "Protocols & Import Formats"
description = "Profile types, the links and files Throne imports, and how to share a profile."
weight = 10
toc = true
+++

## Profile types {#protocols}

Create a profile with `Program` → `New profile` (`Ctrl+N`), or on Android with `Add profile` → `Manual settings`. You cannot change the type of an existing profile.

| Type | Notes |
|---|---|
| `Auto Selector` | Picks the best working profile of a group and switches automatically, see [Auto Selector](@/guides/testing.md#auto-selector). |
| `Socks` | SOCKS version 5 or 4. |
| `HTTP` | Optionally over TLS (HTTPS). |
| `Shadowsocks` | With the 2022 ciphers and the `obfs-local` and `v2ray-plugin` plugins. |
| `VMess` | |
| `Trojan` | |
| `VLESS` | sing-box implementation, with REALITY. |
| `VLESS (Xray)` | Xray implementation: XHTTP, REALITY, VLESS encryption, Finalmask, the [XDRIVE](@/advanced/xray.md#xdrive) transport and mKCP with [XDNS](@/advanced/dns_tunnels.md#xdns). |
| `Hysteria` | Hysteria 1 and 2 in one type: choose the `Protocol Version`. Supports port hopping and obfuscation. With `Up Mbps` or `Down Mbps` empty, Hysteria 1 uses 10 Mbps up and 50 Mbps down, so set your real line speed. |
| `TUIC` | |
| `Naive` | NaïveProxy over HTTPS or QUIC. On Android: `Naïve`. |
| `TrustTunnel` | `Client Random Key` takes the hex key of the server's `client_random_auth_key` rule, instead of `Client Random`. |
| `AnyTLS` | |
| `Mieru` | |
| `Snell` | Snell version 4, 5 or 6. |
| `Sudoku` | Sudoku version 2. |
| `ShadowTLS` | |
| `WireGuard` | For AmneziaWG, tick `Enable Amnezia` (Android: `Enable AmneziaWG`). `Amnezia Options` → `Generate QUIC signature` makes the handshake look like HTTP/3 to a domain you choose. Can create a Cloudflare WARP account, see [WARP](@/advanced/warp.md#generate). |
| `MASQUE` | HTTP/3 or HTTP/2. Can create a Cloudflare WARP identity. |
| `MASQUE IP` | For MASQUE servers other than Cloudflare WARP that carry IP traffic (CONNECT-IP). |
| `OpenVPN` | Imports `.ovpn` files. See [OpenVPN](@/advanced/vpn_profiles.md#openvpn). |
| `OpenConnect` | AnyConnect, GlobalProtect, Fortinet, F5, Pulse and Juniper (`nc`) servers. See [OpenConnect](@/advanced/vpn_profiles.md#openconnect). |
| `IKEv2` | IPsec servers. Signs in with a pre-shared key, a password or a certificate. See [IKEv2](@/advanced/vpn_profiles.md#ikev2). |
| `SSTP` | VPN over HTTPS, see [SSTP](@/advanced/vpn_profiles.md#sstp). |
| `Tailscale` | Joins your Tailscale network and can use an exit node, see [Tailscale](@/advanced/vpn_profiles.md#tailscale). |
| `NetBird` | Joins your NetBird network and can use an exit node, see [NetBird](@/advanced/vpn_profiles.md#netbird). |
| `SSH` | |
| `DNSTT / VayDNS` | DNS tunnel to a dnstt or VayDNS server, see [DNSTT and VayDNS](@/advanced/dns_tunnels.md#dnstt). |
| `MasterDNS` | DNS tunnel to a MasterDnsVPN or StormDNS server, see [MasterDNS](@/advanced/dns_tunnels.md#masterdns). |
| `Direct` | No proxy. With a bind interface, it sends traffic out through that network adapter. |
| `Custom (sing-box outbound)`, `Custom (sing-box config)` | Your own sing-box JSON: one outbound, or a complete config that runs unchanged. On Android: `Custom config`. See [Custom configs](@/advanced/chains.md#custom-config). |
| `Custom (Xray outbound)`, `Custom (Xray config)` | The same for Xray JSON. |
| `Extra Core` | Desktop only. Runs an external program you choose and connects to its local SOCKS port, see [Extra Core](@/advanced/chains.md#extra-core). |
| `Proxy Chain` | Sends traffic through several profiles in a row. On Android: `Proxy chain`. See [Chains](@/advanced/chains.md#chains). |

`AnyTLS`, `Hysteria`, `MASQUE`, `MASQUE IP`, `ShadowTLS`, `SSTP`, `TrustTunnel` and `TUIC` always use TLS, so their editors have no switch to turn it off.

`Hysteria`, `TUIC` and `MASQUE` over HTTP/3 run over QUIC. Where QUIC is blocked, try the [QUIC opener](@/advanced/presets.md#quic-opener). Where only the handshake of `WireGuard` or `MASQUE` is blocked, send it [through another profile](@/advanced/warp.md#handshake-through).

### Which engine runs a profile {#engines}

Every type runs in sing-box, except `VLESS (Xray)`, `Custom (Xray outbound)` and `Custom (Xray config)`, which run in the Xray engine built into the core (XDNS too, as it is a `VLESS (Xray)` profile), and `Extra Core`, which runs the program you choose. Throne for Android uses the same core.

`Settings` → `Basic Settings` → `Core` → `Xray VLESS Preference` decides whether an imported `vless://` link becomes `VLESS` or `VLESS (Xray)`. Links that need a feature only Xray has, such as VLESS encryption or mKCP (`type=kcp`), always become `VLESS (Xray)`. See [sing-box vs Xray](@/advanced/xray.md#vless-preference).

## Import formats {#import-formats}

### Where to import {#where-to-import}

| Source | Desktop | Android |
|---|---|---|
| Clipboard | `Ctrl+V`, or `Program` → `Paste from clipboard` | `Add profile` → `Import from clipboard` |
| Files | `Program` → `Import from file` (`Ctrl+O`), or drag files onto the main window | `Add profile` → `Import from file` |
| QR codes | `Program` → `Scan QR code` (`Ctrl+Shift+Q`) reads QR codes on your screens. QR images also work as files. | `Add profile` → `Scan QR code` (camera, or `Select image`) |
| Subscriptions | A group of type `Subscription`, see [Subscriptions & Groups](@/guides/subscriptions.md#add-subscription) | The same, in `Groups` |
| Links | `throne://` links, see [Deep Links](@/advanced/deeplinks.md) | `throne://` links and protocol links that you open in other apps |

Imported profiles go into the current group. If the clipboard holds a single `http://` or `https://` URL, Throne asks whether to add it as a subscription group, import it once into the current group, or use it as an HTTP proxy.

### Supported formats {#formats}

Both apps read these formats in pasted text, files, QR codes and subscription responses.

| Format | Result |
|---|---|
| Share links, one per line: `vless://`, `vmess://`, `ss://`, `trojan://`, `socks://`, `socks4://`, `socks4a://`, `socks5://`, `http://`, `https://`, `hysteria://`, `hysteria2://`, `hy2://`, `hysteria2+realm://`, `hy2+realm://`, `tuic://`, `anytls://`, `mieru://`, `mierus://`, `snell://`, `sudoku://`, `tsudoku://`, `tt://` (TrustTunnel), `shadowtls://`, `wg://`, `wireguard://`, `awg://`, `amneziawg://`, `warp://`, `masque://`, `ts://` (Tailscale), `ssh://`, `naive+https://`, `naive+quic://` | One profile per link |
| Throne links: `throne://add/…` and the older `json://…` | One profile of any type |
| AmneziaVPN links: `vpn://…` | The configs inside the link |
| DNS tunnel links: `dnst://`, `slipnet://`, `masterdns://`, `stormdns://` | One `DNSTT / VayDNS` or `MasterDNS` profile per link, see [DNS Tunnels](@/advanced/dns_tunnels.md#import) |
| sing-box JSON: a full config, or an array of outbounds | One profile for each supported outbound, including `dnstt` and `masterdns` |
| sing-box JSON: one outbound object | One `Custom (sing-box outbound)` profile |
| Xray JSON: a config, an array of outbounds, or one outbound | `VLESS (Xray)` for VLESS outbounds, `Custom (Xray outbound)` for the others |
| Xray JSON: an array of complete configs | One `Custom (Xray config)` profile for each config |
| SIP008 JSON (Shadowsocks) | `Shadowsocks` profiles |
| Clash or Mihomo YAML with a `proxies:` list | Profiles for the `socks5`, `http`, `ss`, `vmess`, `vless`, `trojan`, `anytls`, `trusttunnel`, `mieru`, `snell`, `sudoku`, `hysteria`, `hysteria2`, `tuic`, `masque`, `ssh`, `wireguard`, `openvpn` and `tailscale` entries, including AmneziaWG options (`amnezia-wg-option`) |
| WireGuard or AmneziaWG `.conf` file | One `WireGuard` profile, named after a `# Name =` or `# remarks:` comment, or the comment above `[Peer]` |
| OpenVPN `.ovpn` file | One `OpenVPN` profile |
| AnyConnect XML profile, an `openconnect` command line, or a file with a `protocol=` line | `OpenConnect` profiles |
| Any of the above, encoded in Base64 | Decoded first, then imported |

`tt://` covers both kinds of TrustTunnel links: `tt://user:password@server:port?…` and the `tt://?…` deep link (versions 1 and 2) of the TrustTunnel apps. The link must contain the server address, server name, username and password, so a link with only a subscription address is refused. If it lists several server addresses, Throne imports the first and warns about the others.

Entries that are not proxy servers are skipped, such as sing-box `direct`, `block`, `selector` and `urltest` or Xray `freedom` and `blackhole` outbounds. To run a complete sing-box or Xray config, paste it into a `Custom (sing-box config)` or `Custom (Xray config)` profile, see [Full configs](@/advanced/chains.md#full-configs).

Import files over 50 MB (on Android, `.zip` files have no limit) and subscription responses over 64 MB are refused.

### Values that cannot be used {#unusable-values}

These values do not stop the import. Throne leaves the value out, imports the rest of the profile and lists a warning in the [change report](@/guides/subscriptions.md#change-report):

- a `flow` the `VLESS` or `VLESS (Xray)` profile cannot use, for example Vision on a transport without Vision support;
- an invalid XHTTP setting (an invalid XHTTP mode becomes `auto`);
- an invalid REALITY `spx` (spider X);
- an invalid Mieru port or port range.

### Android differences {#android-import}

- A subscription URL can also be a `content://` address of a file on the device.
- `Import from file` also takes a `.zip` file and imports every file in it, for example several WireGuard or OpenVPN configs.
- `clash://install-config?url=…` links open Throne and add the URL as a subscription.
- When you tap a protocol link (`vless://…`) or a `throne://` link in another app, Throne opens and asks before it imports the profile.
- Open an `.ovpn` or `.conf` file in a file manager to import it with Throne.
- The Android share sheet offers Throne for `.ovpn` and `.zip` files and for binary files, such as backups, but not for text. Copy links from chat apps and use `Import from clipboard`; open other files with `Import from file`.
- `Extra Core` profiles cannot be used on Android.

## Share links {#share-links}

### Link types {#link-types}

| Link | Looks like | Who can read it |
|---|---|---|
| Standard link | `vless://…`, `ss://…`, `hysteria2://…` and so on | Throne and most other clients |
| Throne link | `throne://add/…` | Throne desktop and Throne for Android |
| Old Throne link | `json://…` | Throne, for import only |

A **standard link** uses the protocol's usual link format. `Auto Selector`, `Proxy Chain`, the `Custom` types, `Direct`, `Extra Core`, `IKEv2`, `MASQUE`, `NetBird`, `OpenVPN`, `OpenConnect`, `SSTP` and `VLESS (Xray)` with XDRIVE have none, so Throne usually gives the Throne link instead. `DNSTT / VayDNS` and `MasterDNS` give a `dnst://` link, see [DNS Tunnels](@/advanced/dns_tunnels.md#import).

A **Throne link** holds the profile's settings as Base64-encoded JSON. It works for every type, but only Throne can read it, see [Deep Links](@/advanced/deeplinks.md#add). `json://` is its older format, which Throne still imports.

A `Proxy Chain` or `Auto Selector` link stores only the internal numbers of the profiles or group it uses, so it works only in the same Throne installation.

### ECH and certificate pins in links {#ech-links}

Throne reads and writes these TLS parameters in standard links:

| Parameter | Meaning |
|---|---|
| `ech=1` or `ech=true` | Turns ECH on. The core looks up the ECH configuration in DNS. |
| `ech=` a domain, or a domain, `+` and a DNS server URL | Turns ECH on and names the domain to look up, and optionally the DNS server to ask, for example `cloudflare-ech.com+https://1.1.1.1/dns-query`. It fills `ECH Query Name / Resolver`. |
| `ech=` any other value | Turns ECH on with this Base64 ECH configuration. |
| `pcs=` | SHA-256 hashes of the server certificate, in hex and separated by commas. A matching certificate is accepted instead of the usual CA check. It fills `Certificate SHA256`. |

For `VLESS (Xray)` profiles, the `ech` value goes unchanged into `ECH Config List`. Links that Throne creates also keep the older `ech_enabled`, `ech_config` and `ech_server_name` parameters. For what ECH does, see [ECH](@/advanced/presets.md#ech).

### Share on the desktop {#share-desktop}

Right-click a profile and open `Share`:

| Action | What you get |
|---|---|
| `QR code and link` | The standard link and its QR code. Tick `Deep link` for the Throne link. |
| `Copy link` (`Ctrl+C`) | The standard links of the selected profiles, one per line. |
| `Copy deep link` (`Ctrl+Alt+C`) | The Throne links of the selected profiles. |
| `Export config` (`Ctrl+E`) | The core config Throne generates for the profile, in a `sing-box` tab and, for profiles that use Xray, an `Xray` tab. A config for other clients, not a share link. For `WireGuard` profiles, a `WireGuard` or `AmneziaWG` tab holds a config for the app of that name; `Save` writes it to a `.conf` file. |

For the links of a whole group, use `Groups` → `Edit group` → `Copy profile share links` or `Copy profile share links (deep links)`.

### Share on Android {#share-android}

Tap the share button of a profile, or ⋮ → `Share` on double-column cards and `Compact profile rows`:

- `QR code and link` → `Standard` or `Deep link`: a QR code of the standard link or the Throne link
- `Copy link`: the standard link
- `Copy deep link`: the Throne link
- `Export config` → `Export to clipboard` or `Export to file`: the core config Throne generates, not a share link
- `Export WireGuard .conf` or `Export AmneziaWG .conf` → the same two choices: a config file for the WireGuard or AmneziaWG app, only for `WireGuard` profiles

`Standard` and `Copy link` are missing when the type has no standard link, and a chain offers only `Export config`. For the links of a whole group, open `Groups`, tap `More options` on the group and choose `Copy profile share links` or `Copy profile share links (deep links)`.
