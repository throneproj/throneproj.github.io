+++
title = "FAQ"
description = "Short answers to common questions about Throne desktop."
weight = 10
toc = true
+++

If something does not work, see [Troubleshooting](@/help/troubleshooting.md).

## How is Throne different from Nekoray? {#nekoray}

Throne continues Nekoray, which is no longer developed. It runs on its own sing-box-based core, ThroneCore, which uses Xray only for Xray profiles, and adds features such as the auto selector, Cloudflare WARP, OpenVPN and OpenConnect profiles, backups and an Android app. Throne cannot read Nekoray's configuration; see [Coming from Nekoray / NekoBox](@/help/migrating.md).

## Can I connect without a server or subscription? {#no-server}

Yes, through Cloudflare WARP, for free. Create a WARP profile and let `Find WARP endpoint` pick an endpoint that works on your network. See [Connect without a server](@/advanced/warp.md#no-server).

## A menu item or setting from these docs is missing. Where is it? {#missing-option}

Press `Ctrl+K` and type the name of the setting to find and open it. If the item is missing, your version may be older than the one these docs describe, or the item exists only on other systems. See [Search Settings](@/reference/shortcuts.md#command-palette).

## Is there a portable mode? {#portable}

Yes. The Windows and Linux ZIP builds keep all data in the `config` folder next to the program, so you can copy the whole `Throne` folder to another place or computer. The packages, the Linux install script and the macOS app keep the data in your user profile. See [Command Line, Files & Logs](@/reference/files.md#data-folder).

## Can I use Throne on Android and move my setup there? {#android}

Yes. [Throne for Android](@/android/_index.md) uses the same core and backup format. Create a backup in `Settings` → `Basic Settings` → `Backup`, copy the `.thrbackup` file to the phone and restore it in the app; it also works the other way. See [Backup, Updates & Migration](@/guides/backup.md#desktop-android).

## Can Throne run on a server without a window? {#headless}

Yes. `Throne --headless` runs on a server, a router or in a container, with a systemd service in the Linux packages and a Docker image. You control it with `thronectl` or its [web UI](@/headless/web.md). See [Headless Throne](@/headless/_index.md).

## Can I control Throne from a script or a Stream Deck? {#scripts}

Yes. Turn on `Settings` → `Integration Settings` → `Throne API` and use `thronectl`: for example, `thronectl toggle` on a Stream Deck key connects and disconnects. Without the API, the [global hotkeys](@/reference/shortcuts.md#global-hotkeys) `Start/Stop Profile` and `Toggle Tun mode` work from any app. See [Throne API & thronectl](@/advanced/api.md).

## Why does my antivirus flag Throne? {#antivirus}

These are false positives caused by normal features: the updater replaces program files, Throne writes registry keys on Windows, and Tun mode changes network settings ([#1127](https://github.com/throneproj/Throne/issues/1127)). Download Throne only from the official [downloads page](@/downloads.md) and add the Throne folder as an exception. Antivirus network protection can also block Tun mode without a message; see [Troubleshooting](@/help/troubleshooting.md#tun).

## Is my device ID (HWID) sent to anyone? {#hwid}

Only if you turn it on. `Settings` → `Basic Settings` → `Subscriptions` → `Requests` → `Enable sending HWID, device model, and OS version when updating subscription` is off by default; when it is on, these values go only to subscription requests. Each group can override it with `Send HWID` in its `Advanced` subscription settings. Some providers require it. See [Privacy & Network Requests](@/reference/privacy.md#hwid).

## Is there a kill switch? {#kill-switch}

Yes: `Settings` → `Basic Settings` → `Security` → `Protection` → `Kill switch`. While Throne runs, it blocks all traffic that does not go through Throne, even when no profile runs, and it needs the same rights as Tun mode. See [Kill Switch](@/advanced/kill_switch.md). On Android, set Throne as the always-on VPN and turn on the system option that blocks connections without VPN; see [Permissions & Background](@/android/permissions.md#always-on).

## Why does Tun mode need administrator or root rights? {#tun-admin}

Tun mode creates a virtual network adapter that captures the traffic of the system, and only administrators may do that. System proxy mode needs no special rights. Only the core gets the rights, not the Throne window: on Windows, you grant them once with `Grant privileges` (see [Windows](@/guides/tun_mode.md#privileges-windows)); on Linux and macOS, the core gets root rights (see [Privileges](@/guides/tun_mode.md#privileges)).

## Is the SUID bit really needed on Linux? {#linux-suid}

The core needs root rights for Tun mode, while the Throne window runs as your normal user, so do not start Throne with `sudo`. By default, Throne uses `pkexec` (polkit) to make `ThroneCore` owned by root and set its SUID bit. Instead, you can give the core five capabilities with `setcap`. To stop Throne from asking for rights, turn on `Settings` → `Basic Settings` → `Security` → `Privileges` → `Disable privilege request`. See [Tun Mode](@/guides/tun_mode.md#privileges-linux).

## Why does my internet stop working after Throne was force-closed? {#force-quit}

With `System proxy` on, Throne points your system's proxy setting at its local port while a profile runs, and removes it when the profile stops or Throne exits. If Throne is killed, the setting stays and apps try to use a proxy that no longer runs. To fix it, start Throne, start any profile with `System proxy` ticked, then stop it or quit with `Program` → `Quit`. You can also turn off the proxy in your system's network settings.

## Why does the system proxy turn off when the profile stops? {#system-proxy-off}

Throne sets the system proxy only while a profile runs, so apps never try to use a proxy that is not running. The `System proxy` checkbox stays on, and Throne sets the proxy again when you start a profile. See [System Proxy, Tun Mode & LAN Sharing](@/guides/proxy_modes.md#system-proxy).

## Why does a DNS leak test show my ISP's DNS server? {#dns-leak-test}

Often this is expected. Domains that match your `direct` rules are looked up with `Direct DNS`, usually your ISP's, and in system proxy mode, apps and browsers can look up names without Throne. [DNS leak tests](@/guides/dns.md#leak-tests) lists the expected results and what to change.

## Why did my profile stop, or keep running, after a subscription update? {#profile-after-update}

An update stops the running profile only if you allow it. If the update would remove the running profile, Throne keeps it, unless `Settings` → `Basic Settings` → `Subscriptions` → `When Updating` → `Allow stopping the active profile` is on. If the provider only changed its settings, Throne saves them without reconnecting; start the profile again to use them. See [Subscriptions & Groups](@/guides/subscriptions.md#running-profile).

## Why does my subscription show `Custom` profiles? {#custom-config-import}

Throne splits sing-box and Xray JSON into one profile per server, but keeps complete Xray configs (`Custom Xray Config`), Xray outbounds of protocols other than VLESS (`Custom Xray … Outbound`) and single sing-box outbounds (`Custom … Outbound`) whole. Group outbounds such as `selector` and `urltest` are not imported; use an [auto selector](@/guides/testing.md#auto-selector) instead. See [Protocols & Import Formats](@/reference/protocols.md#import-formats).

## Where do the downloadable routing profiles come from? {#route-profiles-source}

They come from the [throneproj/routeprofiles](https://github.com/throneproj/routeprofiles) repository, which also keeps the list of built-in `geoip-…` and `geosite-…` rule-sets. The rule-set files come from projects such as MetaCubeX meta-rules-dat, Chocolate4U Iran-sing-box-rules and runetfreedom russia-v2ray-rules-dat. See [Routing](@/guides/routing.md#download-profiles).

## Can Throne use the Qt of my system? {#system-qt}

The ZIP, the `.deb` and `.rpm` packages and the repositories include their own Qt, so they run the same on every distribution from Debian 10 and Ubuntu 20.04 on. Their Qt includes the input-method plugins for IBus and the compose key, which work under X11, but not the one for fcitx. Up to 1.4.6 there were also `-system-qt` packages. To use the Qt 6 of your distribution now, for example for the Qt theme of your desktop or for fcitx, [build Throne from source](@/get_started/installation.md#build-linux).

## Which packages are official? {#third-party-packages}

The official ones are the files on the [GitHub releases page](https://github.com/throneproj/Throne/releases), the Linux install script, the APT and RPM repositories, the `throne` package in the AUR and the Homebrew cask `throneproj/tap/throne`. The WinGet, Scoop and Nix packages and other AUR packages such as `throne-bin` are made by the community, and the developers do not support them ([#1182](https://github.com/throneproj/Throne/issues/1182), [#1622](https://github.com/throneproj/Throne/issues/1622)). If a problem happens only with such a package, report it to its maintainer. See [Package managers](@/get_started/installation.md#package-managers).

## Which build do I need for Windows 7, old macOS, an old Linux system or an old processor? {#old-systems}

- **Windows 7 SP1, 8, 8.1 and 10 before 1809:** `windows64.zip` (64-bit; up to 1.4.7: `windowslegacy64.zip`), `windows32.zip` (32-bit), or the universal installer.
- **Intel Macs on macOS 11 to 14.3:** `macos-amd64.zip` (up to 1.4.7: `macoslegacy-amd64.zip`). Older macOS versions are not supported: 1.4.6 is the last version for macOS 10.15.
- **Older Linux distributions** (Debian 10, Ubuntu 20.04, RHEL 8): any Linux build, the install script or the repositories.
- **Processors without SSE4.2:** any Windows or Linux build. None of them need SSE4.2 ([#845](https://github.com/throneproj/Throne/issues/845)).
- **Naive profiles:** they need Windows 10 or newer and fail on Windows 7, 8 and 8.1 with `naive outbound requires Windows 10 or later`. `windows32.zip` does not include Naive; there they fail with `naive outbound is not included in this build`.

The [downloads](@/downloads.md) table lists the minimum system for each file.
