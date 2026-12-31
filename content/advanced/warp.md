+++
title = "Cloudflare WARP"
description = "Connect through Cloudflare WARP for free with no server or config, or add it as an extra exit behind your proxy."
weight = 40
toc = true
+++

WARP is Cloudflare's free VPN service. Throne uses it in two ways:

- **On its own**, as your connection, with no server, subscription or config. See [Connect without a server](#no-server).
- **As an extra exit** after your proxy, so that websites see a Cloudflare address instead of your proxy server's. See [WARP as an extra exit](#exit).

## Connect without a server {#no-server}

Throne makes a free WARP profile, then searches for a Cloudflare endpoint that works on your network, even where WARP is blocked. It also picks the settings that get through: junk packets where plain WireGuard is blocked, and HTTP/2 where HTTP/3 is.

On the desktop:

1. Open `Program` → `New profile` and set `Type` to `WireGuard`.
2. Click `Generate WARP config` and accept the Cloudflare WARP terms the first time.
3. Click `Find WARP endpoint` next to it. When endpoints appear, click `Use endpoint`; the best one is already selected.
4. Enter a `Name`, click `OK`, and [connect](@/get_started/configuration.md#connect) with the new profile.

On Android:

1. On the `Profiles` screen, tap `Add profile` → `Manual settings` → `WireGuard`.
2. Tap `Generate WARP identity` and accept the terms.
3. Tap `Find WARP endpoint`. When endpoints appear, tap `Use endpoint`.
4. Tap the check mark (`Apply`) and connect.

- If the search finds nothing, try a `MASQUE` profile the same way. On the desktop, its button is `Generate WARP identity`.
- When the profile stops connecting, for example on another network, search again: right-click it (on Android, tap ⋮) and choose `Find WARP endpoint`. See [Find a working endpoint](#find-endpoint).
- If generating fails, see [If registration fails](#registration-fails).
- Leave the [WARP exit](#enable) off, or Throne adds a second WARP hop after the profile.
- Websites see a Cloudflare address in your own country, so WARP does not open sites that block your country.

## WARP as an extra exit {#exit}

Your device → the profile you start → WARP → Internet. Websites then see a Cloudflare address instead of your proxy server's, which helps with sites that block VPN or data-center addresses.

- WARP applies to every profile you start, including chains and auto selectors, and comes after a group's landing proxy. Only `Custom (sing-box config)` profiles run without it.
- WARP runs through your proxy, so the profile must carry its traffic: `WireGuard` and `AmneziaWG` modes need UDP, and so does `MASQUE` over HTTP/3. `MASQUE` over HTTP/2 needs only TCP.

## Generate a WARP config {#generate}

1. Open `Routing` → `Network Settings` → `WARP` tab.
2. Choose the `Mode`: `WireGuard`, `MASQUE` or `AmneziaWG`.
3. Click `Generate WARP config` and accept the Cloudflare WARP terms the first time.
4. When the button shows "Success!", click `OK`.

`WireGuard` and `MASQUE` have separate configs, so generate again after switching between them. `AmneziaWG` uses the `WireGuard` config.

For `MASQUE`, the default `HTTP Version` under `Advanced` uses HTTP/3 over UDP; `HTTP/2` runs over TCP and works where UDP is blocked.

### AmneziaWG mode {#amneziawg}

Use `AmneziaWG` when `WireGuard` mode does not connect because WireGuard to Cloudflare is blocked. Before the handshake, it sends packets that look like an HTTP/3 (QUIC) connection to `www.cloudflare.com` (the signature) and a few junk packets, which WARP accepts. WARP's packets leave from your proxy server, so the server's network is what matters, not yours.

Throne creates the signature when you choose `AmneziaWG`. A WireGuard config you generated earlier keeps working.

### If registration fails {#registration-fails}

Cloudflare's registration server, `api.cloudflareclient.com`, is blocked in some countries ([#1874](https://github.com/throneproj/Throne/issues/1874)). Register through your proxy:

1. Start a profile that works.
2. Tick `Settings` → `Basic Settings` → `General` → `Updates and Downloads` → `Send Throne's own requests through the proxy`. With `System proxy` on, Throne already does this.
3. Click `Generate WARP config` again.

- "Request with proxy but no profile started.": start a profile first.
- With `Disable mixed inbound` on, the request also needs Tun mode.
- With the [kill switch](@/advanced/kill_switch.md) on, generate while a profile runs in Tun mode or with `Send Throne's own requests through the proxy` on.

In `Advanced` → `Registration`, `Registration Domains` lists Cloudflare API domains to try in order, one per line. Empty means `api.cloudflareclient.com`. `Fragment TLS` there works like [TLS fragment](@/advanced/presets.md#tls-fragment), but only when the registration connects directly, not through a running profile.

## Turn WARP on {#enable}

Tick `Routing` → `Enable WARP`, and untick it to turn WARP off again. A running profile restarts with the new setting. The `WARP` tab of `Network Settings` has the same option; if you change it there, restart a running profile yourself.

If the current mode has no config, or `AmneziaWG` has no signature, WARP cannot be turned on: generate one first. To check that WARP works, open a website that shows your IP address: it should show a Cloudflare address.

## Skip the exit for some traffic {#warp-bypass}

`Bypass WARP` sends traffic through your profile without the WARP hop. Set it in the routing profile editor (`Routing` → `Edit current profile`):

| Goal | `Default outbound` | Put the sites in |
| --- | --- | --- |
| Most traffic through WARP, some sites without it | `Proxy` | the `Bypass WARP` list |
| Most traffic without WARP, some sites through it | `Bypass WARP` | the `Proxy` list |

Rules can send traffic to `Bypass WARP` too (see [Routing](@/guides/routing.md#advanced-rules)). With WARP off, it works like `Proxy`.

## WARP as a normal profile {#warp-profiles}

A WARP profile, made as in [Connect without a server](#no-server), connects to Cloudflare directly. It can also be a hop in a [chain](@/advanced/chains.md). Keep `Enable WARP` off while you use it, or Throne adds a second WARP hop after it.

The `Mode` in `Network Settings` does not affect it. [Find WARP endpoint](#find-endpoint) adds junk packets when plain WireGuard is blocked. For the full `AmneziaWG` obfuscation on a WireGuard profile, tick `Enable Amnezia`, click `Amnezia Options`, and set `Junk Packet Count (Jc)` to 4, `Junk Packet Min Size (Jmin)` to 40, `Junk Packet Max Size (Jmax)` to 70, and H1 to H4 to 1, 2, 3 and 4. Then click `Generate QUIC signature`, enter `www.cloudflare.com` and click `OK`.

## Find a working endpoint {#find-endpoint}

When Cloudflare's endpoints are blocked on your network, a WARP profile does not connect. To find one that works:

1. Right-click the profile and choose `Find WARP endpoint`, or click `Find WARP endpoint` next to `Generate WARP config` or `Generate WARP identity` in its editor.
2. Wait while Throne searches. It stops after 5 working endpoints, after 10 seconds without a new one, or after 90 seconds. `Stop` ends it early and `Search again` starts over.
3. Select an endpoint and click `Use endpoint`. The list is best first: the least `Loss` (the share of handshakes left unanswered), then the lowest `Latency`.

Each address gets exactly what the profile sends, with its keys, junk packets, QUIC opener and TLS settings. An endpoint that answers must also load the `Latency Test URL` through a real connection before it is listed.

`Use endpoint` sets the profile's server address and port. When it changes more, the window says so beforehand:

- Plain WireGuard is blocked but gets through with junk packets: it ticks `Enable Amnezia` with `Jc` 4, `Jmin` 40 and `Jmax` 70.
- MASQUE over HTTP/3 is blocked but HTTP/2 gets through: it turns on the fallback to HTTP/2.
- The profile takes its address from an IP list (see [Server address](@/guides/subscriptions.md#server-address)): its `Server Address` switches back to `Own address`.

From the editor, the search uses the settings in the editor, and the change is saved when you click `OK`. From the right-click menu, the change is saved at once; close the profile's editor first. The search itself is not saved.

## Handshake through another profile {#handshake-through}

Some networks block only the handshake, the start of a connection. `Proxy handshake through` in the editor of a `WireGuard` or `MASQUE` profile sends it through another profile, while the traffic goes straight to the server. Both apps have it, also for WireGuard servers other than WARP. On the desktop, tick it and choose the profile next to it; on Android, tap it.

- The other profile must carry UDP. It cannot be an auto selector or run through this profile.
- `MASQUE` needs HTTP/3 for it.
- It has no effect while this profile connects through another one, as in a chain.

## Android {#android}

- The settings are in `Settings` → `Routing` → `Exit through` and work as on the desktop, `AmneziaWG` included. There, `Cloudflare WARP` turns WARP on and `Selected profile` turns it off.
- If registration is blocked, connect first and turn on `Settings` → `Subscriptions` → `Use proxy`.
- To switch WARP quickly, open `Settings` → `Routing` → `Current routing profile` and tap `Enable WARP` or `Disable WARP`.
- `Find WARP endpoint` is in the WireGuard and MASQUE profile editors, below `Generate WARP identity`, and in the ⋮ menu of a WARP profile. From the ⋮ menu, the change is saved at once.
