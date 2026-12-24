+++
title = "دستورالعمل‌های کاربردی"
description = "راه‌اندازی گام‌به‌گام برای کارهای رایج، با لینک به صفحه‌هایی که هر قابلیت را توضیح می‌دهند."
weight = 80
toc = true
+++

## پروکسی فقط برای سایت‌های مسدود {#proxy-only-blocked-sites}

**چین یا روسیه:** نمایه‌ها را با `مسیریابی` (Routing) ← `دانلود نمایهٔ مسیریابی` (Download routing profile) دانلود کنید، سپس در منوی `مسیریابی` (Routing) یکی از `Proxy China Blocked`، `Proxy Russia Blocked`، `Proxy Antizapret` یا `Proxy Refilter` را انتخاب کنید. [دانلود نمایه‌های آماده](@/guides/routing.fa.md#download-profiles) را ببینید.

**هر کشوری:** در `تنظیمات` (Settings) ← `تنظیمات مسیریابی` (Routing Settings) ← `مسیریابی` (Routing)، روی `جدید` (New) ← `Structured profile` کلیک کنید، `بقیهٔ ترافیک` (Everything else goes to) را روی `مستقیم` (Direct) بگذارید و سایت‌های مسدود را در فهرست `پروکسی` (Proxy) بنویسید، برای نمونه:

```text
ruleset:geosite-youtube
ruleset:geosite-telegram
ruleset:geoip-telegram
suffix:example.com
```

سپس روی `ذخیره` (Save) کلیک کنید و نمایه را از منوی `مسیریابی` (Routing) فعال کنید. اگر سایتی هنوز باز نمی‌شود، دامنه‌های دیگر آن را از [زبانهٔ اتصال‌ها](@/guides/routing.fa.md#connections-tab) اضافه کنید (راست‌کلیک و `پروکسی` (Proxy)). برنامه‌هایی که به نشانی‌های IP وصل می‌شوند، مانند Telegram، به مجموعه‌قوانین `geoip-` خود و `حالت Tun` (Tun mode) هم نیاز دارند. [فهرست‌ها](@/guides/routing.fa.md#simple-rules) را ببینید.

## اشتراک‌گذاری پروکسی با دستگاه‌های دیگر {#share-with-devices}

برای گوشی‌ها، تلویزیون‌ها، کنسول‌ها و رایانه‌های دیگر در شبکهٔ شما:

1. `برنامه` (Program) ← `به دستگاه های دیگر اجازه اتصال دهید` (Allow other devices to connect) را انتخاب کنید و نمایهٔ در حال اجرا را دوباره راه‌اندازی کنید.
2. در دستگاه دیگر، یک پروکسی HTTP یا SOCKS5 با نشانی و پورتی تنظیم کنید که نوار وضعیت پس از `Mixed:` نشان می‌دهد، برای نمونه `192.168.1.20:2080`.

ترافیک آن‌ها از نمایهٔ مسیریابی فعال شما پیروی می‌کند. یک گذرواژه تعیین کنید و به `ThroneCore` اجازهٔ عبور از فایروال بدهید؛ [اشتراک‌گذاری پروکسی با دستگاه‌های دیگر](@/guides/proxy_modes.fa.md#lan-sharing) را ببینید. برای Android، [اشتراک‌گذاری در شبکهٔ محلی](@/android/modes.fa.md#lan-sharing) را ببینید.

## هات‌اسپات موبایل Windows با حالت Tun {#hotspot}

اگر هات‌اسپات موبایل (Mobile Hotspot) یا اشتراک‌گذاری اتصال اینترنت (Internet Connection Sharing) در Windows، آداپتور شبکهٔ معمولی شما را در حالی به اشتراک بگذارد که `حالت Tun` (Tun mode) روشن است، حالت Tun از کار می‌افتد و Throne هشدار «IPv4 forwarding breaks Tun mode» (IPv4 forwarding حالت Tun را مختل می‌کند) را نشان می‌دهد. به‌جای آن، آداپتور Tun خود Throne را به اشتراک بگذارید؛ این راه‌حلی است که کاربران هم در [#1916](https://github.com/throneproj/Throne/issues/1916) گزارش کرده‌اند:

1. `حالت Tun` (Tun mode) را روشن کنید و یک نمایه را آغاز کنید.
2. در Windows، `Settings` → `Mobile hotspot` → `Share my internet connection from` را باز کنید و `throne-tun` را انتخاب کنید؛ این آداپتور فقط تا وقتی `حالت Tun` (Tun mode) روشن است وجود دارد.
3. هات‌اسپات را روشن کنید.

**اگر `throne-tun` در تنظیمات Windows دیده نمی‌شود.** گاهی Windows آداپتور `throne-tun` را «No Internet access» علامت می‌زند و آن را در فهرست نشان نمی‌دهد. در این حالت هات‌اسپات را مستقیم از `throne-tun` آغاز کنید: در حالی که هات‌اسپات موبایل خاموش و `حالت Tun` (Tun mode) روشن است، این دستورها را در Windows PowerShell (`powershell.exe`) اجرا کنید؛ در PowerShell 7 کار نمی‌کنند:

```powershell
[Windows.Networking.Connectivity.NetworkInformation,Windows.Networking.Connectivity,ContentType=WindowsRuntime] | Out-Null
[Windows.Networking.NetworkOperators.NetworkOperatorTetheringManager,Windows.Networking.NetworkOperators,ContentType=WindowsRuntime] | Out-Null

$tunProfile = [Windows.Networking.Connectivity.NetworkInformation]::GetConnectionProfiles() |
    Where-Object { $_.ProfileName -eq "throne-tun" } | Select-Object -First 1
$mgr = [Windows.Networking.NetworkOperators.NetworkOperatorTetheringManager]::CreateFromConnectionProfile($tunProfile)
$mgr.StartTetheringAsync()
```

این روش روی هر دو اتصال Wi-Fi و Ethernet کار می‌کند و IPv4 forwarding را روی آداپتور فیزیکی خاموش نگه می‌دارد. برای توقف هات‌اسپات، `$mgr.StopTetheringAsync()` را در همان پنجرهٔ PowerShell اجرا کنید و وضعیت forwarding را با این دستور بررسی کنید:

```powershell
Get-NetIPInterface -AddressFamily IPv4 | Select-Object InterfaceAlias, Forwarding, ConnectionState
```

- پس از آن هات‌اسپات را از تنظیمات Windows خاموش و روشن نکنید، چون منبع اشتراک‌گذاری دوباره به آداپتور فیزیکی برمی‌گردد.
- اگر `Forwarding` همچنان روی آداپتور فیزیکی (برای نمونه `Wi-Fi` یا `Ethernet`) برابر با `Enabled` است، آن را در یک PowerShell با دسترسی Administrator خاموش کنید: `Set-NetIPInterface -InterfaceAlias "Wi-Fi" -AddressFamily IPv4 -Forwarding Disabled`.

اگر این راه‌حل کار نکرد، هنگام استفاده از `حالت Tun` (Tun mode) هات‌اسپات را خاموش کنید، یا بگذارید دستگاه‌ها از [پورت پروکسی](#share-with-devices) استفاده کنند.

## تماس‌های صوتی و بازی‌ها {#calls-and-games}

تماس‌های صوتی در Discord و Telegram، و بسیاری از بازی‌ها، از UDP استفاده می‌کنند و اغلب پروکسی سیستمی را نادیده می‌گیرند.

- از `حالت Tun` (Tun mode) استفاده کنید تا این ترافیک به Throne برسد.
- از سروری استفاده کنید که پروتکلش UDP را منتقل می‌کند؛ پروکسی HTTP این توانایی را ندارد و برخی سرورها UDP را خاموش می‌کنند. اگر تماس‌ها ناموفق بودند، سرور دیگری را امتحان کنید.
- برای اینکه بازی‌ای مستقیم برود، برنامهٔ آن را در فهرست `مستقیم` (Direct) نمایهٔ مسیریابی‌تان بگذارید، برای نمونه `processName:game.exe`.
- برای بازی‌ها و برنامه‌های نظیربه‌نظیر (peer-to-peer) که مستقیم می‌روند، `L3 bridge bypass` را در [تنظیمات Tun](@/guides/tun_mode.fa.md#settings) روشن کنید.

## Docker، WSL و ماشین‌های مجازی {#docker-wsl-vms}

آن‌ها را به پورت پروکسی Throne ارجاع دهید:

1. `برنامه` (Program) ← `به دستگاه های دیگر اجازه اتصال دهید` (Allow other devices to connect) را روشن کنید.
2. درون مهمان (guest)، پروکسی را روی `http://<address>:2080` تنظیم کنید، با نشانی‌ای از رایانه‌تان که مهمان به آن دسترسی دارد، مانند نشانی نوار وضعیت. این پورت SOCKS5 را هم می‌پذیرد.

بسیاری از ابزارهای خط فرمان در Linux این متغیرها را می‌خوانند:

```bash
export http_proxy=http://192.168.1.10:2080
export https_proxy=http://192.168.1.10:2080
```

اگر به‌جای آن از `حالت Tun` (Tun mode) استفاده می‌کنید و مهمان‌ها اتصالشان را از دست می‌دهند، [حالت Tun](@/guides/tun_mode.fa.md#side-effects-vms) را ببینید.

## VPN سازمانی در کنار Throne {#corporate-vpn}

ترافیک شرکت را به یکی از این روش‌ها از پروکسی دور نگه دارید.

**ترافیک شرکت را مستقیم بفرستید.** دامنه‌ها و شبکه‌های شرکت را به فهرست `مستقیم` (Direct) نمایهٔ مسیریابی خود اضافه کنید:

```text
suffix:corp.example.com
ip:10.20.0.0/16
```

در حالت Tun، محدوده‌های خصوصی مانند `10.0.0.0/8` از قبل بیرون از تونل می‌مانند؛ برای شبکه‌های شرکت در محدوده‌های عمومی، `تنظیمات` (Settings) ← `تنظیمات Tun` (Tun Settings) ← `فعال کردن مسیریابی Tun` (Enable Tun routing) را هم روشن کنید.

**اتصال (bind) به آداپتور VPN**، اگر ترافیک مستقیم از آداپتور اشتباهی خارج می‌شود. با `برنامه` (Program) ← `نمایه جدید` (New profile) یک نمایه از نوع `مستقیم` (Direct) بسازید، برای نمونه `Corporate`، و نام آداپتور VPN را در `Advanced Settings` → `Bind Interface` آن وارد کنید. سپس یک [قانون](@/guides/routing.fa.md#advanced-rules) اضافه کنید که دامنه‌های شرکت را زیر `پسوند دامنه` (Domain suffix) و شبکه‌های آن را زیر `محدودهٔ IP` (IP range) داشته باشد، `[group] Corporate` را زیر `اقدام` (Then) انتخاب کنید و قانون را بالای قوانین دیگرتان بکشید.

**VPN را درون Throne اجرا کنید.** Throne می‌تواند یک نمایهٔ OpenVPN یا OpenConnect را در کنار پروکسی شما و فقط برای شبکه‌هایی که آن نمایه اعلام می‌کند اجرا کند. [تونل تفکیکی](@/advanced/vpn_profiles.fa.md#split-tunnel) را ببینید.

اگر مشکلات فقط در حالت Tun پیش می‌آیند، تا وقتی VPN سازمانی وصل است از حالت پروکسی سیستمی استفاده کنید.

## مسیریابی به‌تفکیک برنامه {#per-app}

در دسکتاپ، قوانین به‌تفکیک برنامه فقط در `حالت Tun` (Tun mode) به‌طور مطمئن کار می‌کنند.

1. `حالت Tun` (Tun mode) را روشن کنید، برنامه را اجرا کنید و بگذارید وصل شود.
2. در زبانهٔ `اتصال‌ها` (Connections)، روی یکی از اتصال‌های آن راست‌کلیک کنید و `پروکسی` (Proxy)، `مستقیم` (Direct)، `Block` یا `Specific profile` را انتخاب کنید.
3. برنامه را تیک بزنید، برای مثال `Process Telegram.exe`، روی `تایید` (OK) کلیک کنید و سپس در اعلان روی `Restart` کلیک کنید.

برای اینکه فقط برخی برنامه‌ها از پروکسی بروند، `بقیهٔ ترافیک` (Everything else goes to) را روی `مستقیم` (Direct) بگذارید و آن‌ها را در فهرست `پروکسی` (Proxy) قرار دهید، برای نمونه `processName:Telegram.exe`. برای اینکه همهٔ برنامه‌ها به‌جز برخی از پروکسی بروند، استثناها را در فهرست `مستقیم` (Direct) قرار دهید. [زبانهٔ اتصال‌ها](@/guides/routing.fa.md#connections-tab) و [فهرست‌ها](@/guides/routing.fa.md#simple-rules) را ببینید.

**Android:** برنامه‌ها را در `تنظیمات` (Settings) ← `TUN / VPN` ← `تانل‌کردن اپلیکیشن‌ها` (Apps VPN mode) انتخاب کنید، یا از فیلد `برنامه‌ها` (Apps) یک قانون مسیریابی استفاده کنید. [پروکسی به‌تفکیک برنامه](@/android/modes.fa.md#per-app-proxy) را ببینید.
