+++
title = "Рецепты"
description = "Пошаговые настройки для типичных задач со ссылками на страницы, где описаны нужные функции."
weight = 80
toc = true
+++

## Прокси только для заблокированных сайтов {#proxy-only-blocked-sites}

**Китай или Россия:** скачайте профили через `Маршруты` (Routing) → `Скачать профиль маршрутизации` (Download routing profile), затем выберите в меню `Маршруты` профиль `Proxy China Blocked`, `Proxy Russia Blocked`, `Proxy Antizapret` или `Proxy Refilter`. См. [Скачивание готовых профилей](@/guides/routing.ru.md#download-profiles).

**Любая страна:** в `Настройки` (Settings) → `Настройки маршрутизации` (Routing Settings) → `Маршрутизация` (Routing) нажмите `Создать` (New) → `Структурированный профиль` (Structured profile), установите для `Остальной трафик` (Everything else goes to) значение `Напрямую` (Direct) и впишите заблокированные сайты в список `Прокси` (Proxy), например:

```text
ruleset:geosite-youtube
ruleset:geosite-telegram
ruleset:geoip-telegram
suffix:example.com
```

Затем нажмите `Сохранить` (Save) и включите профиль в меню `Маршруты` (Routing). Если сайт все равно не открывается, добавьте его остальные домены на [вкладке «Подключения»](@/guides/routing.ru.md#connections-tab) (правый щелчок → `Прокси` (Proxy)). Приложениям, которые подключаются к IP-адресам, например Telegram, нужны также их набор правил `geoip-` и `Режим TUN` (Tun mode). См. [Списки](@/guides/routing.ru.md#simple-rules).

## Общий доступ к прокси для других устройств {#share-with-devices}

Для телефонов, телевизоров, приставок и других компьютеров в вашей сети:

1. Выберите `Программа` (Program) → `Разрешить подключаться другим устройствам` (Allow other devices to connect) и перезапустите работающий профиль.
2. На другом устройстве укажите HTTP- или SOCKS5-прокси с адресом и портом, которые строка состояния показывает после `Mixed:`, например `192.168.1.20:2080`.

Их трафик подчиняется вашему активному профилю маршрутизации. Задайте пароль и разрешите `ThroneCore` в брандмауэре, см. [Общий доступ к прокси для других устройств](@/guides/proxy_modes.ru.md#lan-sharing). Для Android см. [Доступ из локальной сети](@/android/modes.ru.md#lan-sharing).

## Мобильный хот-спот Windows в режиме Tun {#hotspot}

Если мобильный хот-спот Windows или общий доступ к подключению к Интернету (Internet Connection Sharing) раздает ваш обычный сетевой адаптер, пока включен `Режим TUN` (Tun mode), режим Tun перестает работать, а Throne предупреждает «Пересылка IPv4 нарушает работу режима Tun» (IPv4 forwarding breaks Tun mode). Раздавайте вместо этого Tun-адаптер Throne — этот обходной путь описали и пользователи в [#1916](https://github.com/throneproj/Throne/issues/1916):

1. Включите `Режим TUN` (Tun mode) и запустите профиль.
2. В Windows откройте `Параметры` (Settings) → `Мобильный хот-спот` (Mobile hotspot) → `Совместное использование интернет-соединения` (Share my internet connection from) и выберите `throne-tun`. Этот адаптер существует, только пока включён `Режим TUN`.
3. Включите хот-спот.

**Если `throne-tun` отсутствует в параметрах Windows.** Иногда Windows помечает `throne-tun` как «No Internet access» и не показывает его в списке. В этом случае запустите хот-спот напрямую от `throne-tun`: при выключенном мобильном хот-споте и включённом `Режим TUN` выполните эти команды в Windows PowerShell (`powershell.exe`), в PowerShell 7 они не работают:

```powershell
[Windows.Networking.Connectivity.NetworkInformation,Windows.Networking.Connectivity,ContentType=WindowsRuntime] | Out-Null
[Windows.Networking.NetworkOperators.NetworkOperatorTetheringManager,Windows.Networking.NetworkOperators,ContentType=WindowsRuntime] | Out-Null

$tunProfile = [Windows.Networking.Connectivity.NetworkInformation]::GetConnectionProfiles() |
    Where-Object { $_.ProfileName -eq "throne-tun" } | Select-Object -First 1
$mgr = [Windows.Networking.NetworkOperators.NetworkOperatorTetheringManager]::CreateFromConnectionProfile($tunProfile)
$mgr.StartTetheringAsync()
```

Этот способ работает как через Wi-Fi, так и через Ethernet и оставляет пересылку IPv4 выключенной на физическом адаптере. Чтобы остановить хот-спот, выполните `$mgr.StopTetheringAsync()` в том же окне PowerShell, а проверить состояние пересылки можно командой:

```powershell
Get-NetIPInterface -AddressFamily IPv4 | Select-Object InterfaceAlias, Forwarding, ConnectionState
```

- Не переключайте потом мобильный хот-спот в параметрах Windows — это вернёт источник раздачи на физический адаптер.
- Если на физическом адаптере (например, `Wi-Fi` или `Ethernet`) для `Forwarding` всё ещё указано `Enabled`, отключите пересылку в PowerShell от имени администратора: `Set-NetIPInterface -InterfaceAlias "Wi-Fi" -AddressFamily IPv4 -Forwarding Disabled`.

Если это не помогает, выключайте хот-спот, пока используете `Режим TUN` (Tun mode), или подключайте устройства через [порт прокси](#share-with-devices).

## Голосовые звонки и игры {#calls-and-games}

Голосовые звонки в Discord и Telegram, а также многие игры используют UDP и часто игнорируют системный прокси.

- Используйте `Режим TUN` (Tun mode), чтобы этот трафик доходил до Throne.
- Используйте сервер, протокол которого передаёт UDP: HTTP-прокси этого не умеет, а на некоторых серверах UDP отключён. Если звонки не работают, попробуйте другой сервер.
- Чтобы игра шла напрямую, добавьте ее программу в список `Напрямую` (Direct) своего профиля маршрутизации, например `processName:game.exe`.
- Для игр и P2P-приложений, которые идут напрямую, включите `Обход через L3-мост` (L3 bridge bypass) в [настройках режима Tun](@/guides/tun_mode.ru.md#settings).

## Docker, WSL и виртуальные машины {#docker-wsl-vms}

Укажите им порт прокси Throne:

1. Включите `Программа` (Program) → `Разрешить подключаться другим устройствам` (Allow other devices to connect).
2. В гостевой системе укажите прокси `http://<address>:2080` с адресом вашего компьютера, доступным из гостевой системы, например тем, что показан в строке состояния. Тот же порт принимает и SOCKS5.

Многие консольные утилиты в Linux читают эти переменные:

```bash
export http_proxy=http://192.168.1.10:2080
export https_proxy=http://192.168.1.10:2080
```

Если вместо этого вы используете `Режим TUN` (Tun mode) и гостевые системы теряют подключение, см. [Режим Tun](@/guides/tun_mode.ru.md#side-effects-vms).

## Корпоративный VPN параллельно с Throne {#corporate-vpn}

Не пускайте трафик компании в прокси одним из этих способов.

**Направьте трафик компании напрямую.** Добавьте домены и сети компании в список `Напрямую` (Direct) своего профиля маршрутизации:

```text
suffix:corp.example.com
ip:10.20.0.0/16
```

В режиме Tun частные диапазоны, например `10.0.0.0/8`, и так не попадают в туннель; для корпоративных сетей в публичных диапазонах включите также `Настройки` (Settings) → `Настройки режима TUN` (Tun Settings) → `Вкл. TUN-маршрутизацию` (Enable Tun routing).

**Привяжите соединения к адаптеру VPN**, если прямой трафик уходит не через тот адаптер. Через `Программа` (Program) → `Новый профиль` (New profile) создайте профиль типа `Напрямую` (Direct), например `Корпоративный`, и введите имя адаптера VPN в его `Доп. настройки` (Advanced Settings) → `Bind Interface`. Затем добавьте [правило](@/guides/routing.ru.md#advanced-rules) с доменами компании в условии `Суффикс домена` (Domain suffix) и ее сетями в условии `Диапазон IP` (IP range), выберите `[group] Корпоративный` в разделе `Действие` (Then) и перетащите правило выше остальных правил.

**Запустите VPN внутри Throne.** Throne может запускать профиль OpenVPN или OpenConnect рядом с вашим прокси только для тех сетей, которые этот профиль объявляет. См. [раздельное туннелирование](@/advanced/vpn_profiles.ru.md#split-tunnel).

Если проблемы возникают только в режиме Tun, используйте режим системного прокси, пока подключен корпоративный VPN.

## Маршрутизация по приложениям {#per-app}

На компьютере правила для приложений надежно работают, только когда включен `Режим TUN` (Tun mode).

1. Включите `Режим TUN` (Tun mode), запустите программу и дайте ей подключиться.
2. На вкладке `Подключения` (Connections) щелкните правой кнопкой мыши одно из ее соединений и выберите `Прокси` (Proxy), `Напрямую` (Direct), `Блокировать` (Block) или `Другой профиль` (Specific profile).
3. Отметьте программу, например `Процесс Telegram.exe`, нажмите `OK`, затем `Перезапустить` (Restart) в уведомлении.

Чтобы через прокси шли только некоторые программы, установите для `Остальной трафик` (Everything else goes to) значение `Напрямую` (Direct) и добавьте их в список `Прокси` (Proxy), например `processName:Telegram.exe`. Чтобы через прокси шли все программы, кроме некоторых, добавьте исключения в список `Напрямую` (Direct). См. [Вкладка «Подключения»](@/guides/routing.ru.md#connections-tab) и [Списки](@/guides/routing.ru.md#simple-rules).

**Android:** выберите приложения в `Настройки` (Settings) → `TUN / VPN` → `Режим VPN для приложений` (Apps VPN mode) или используйте поле `Приложения` (Apps) в правиле маршрутизации. См. [Прокси для отдельных приложений](@/android/modes.ru.md#per-app-proxy).
