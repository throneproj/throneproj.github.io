+++
title = "Устранение неполадок"
description = "Решения проблем с режимом Tun, DNS, подписками, системным прокси, производительностью и запуском Throne для компьютера."
weight = 20
toc = true
+++

Найдите свою проблему и выполните проверки по порядку. Чтобы найти параметр, названный здесь, нажмите `Ctrl+K` и введите его название. Для Android см. [Устранение неполадок на Android](@/android/troubleshooting.ru.md). Если ничего не помогает, [сообщите об ошибке](@/help/bug_reports.ru.md).

## Первые проверки {#first-checks}

1. Обновите Throne через `Программа` (Program) → `Проверить наличие обновлений` (Check for updates) или, если этот пункт неактивен, скачайте новую версию со [страницы загрузок](@/downloads.ru.md).
2. Просмотрите вкладку `Логи` (Logs) внизу главного окна.
3. Проверьте профиль с помощью `Тест` (Test) → `Тест задержки` (URL test) (`Ctrl+Shift+S`). Если тест не прошел, сначала исправьте сервер или профиль.
4. Если профиль работает с `Системный прокси` (System proxy), но не работает с `Режим TUN` (Tun mode), проблема в настройке Tun.
5. Если сайт идет не по тому маршруту, узнайте, какое правило к нему применяется, через `Маршруты` (Routing) → `Поиск маршрута` (Route lookup); см. [Проверка маршрута](@/guides/routing.ru.md#route-lookup).

## Режим Tun {#tun}

### Режим Tun включен, но ничего не загружается {#tun-no-traffic}

1. Закройте другие VPN-приложения. Они могут перехватывать маршруты.
2. **Windows:** разрешите `ThroneCore.exe` в брандмауэре Windows. Если вы отказали, когда Windows спросила, она продолжит блокировать ядро и больше не спросит ([#1433](https://github.com/throneproj/Throne/issues/1433)).
3. **Windows:** сетевая защита антивирусов, например Avast или ESET, может блокировать адаптер Tun без каких-либо сообщений ([#1687](https://github.com/throneproj/Throne/issues/1687), [#1357](https://github.com/throneproj/Throne/issues/1357)). Добавьте папку Throne в исключения.
4. **Windows:** для проверки выключите `Строгая маршрутизация` (Strict route) в окне `Настройки режима TUN` (Tun Settings). Без него возможны утечки DNS; см. [Защита от утечек DNS в Windows](@/advanced/windows_tun_mode.ru.md#strict-route).
5. **Linux:** отключите DNS over TLS для всей системы в systemd-resolved ([#1146](https://github.com/throneproj/Throne/issues/1146)) и оставьте включенным `Автоматическое перенаправление` (Auto redirect) в окне `Настройки режима TUN`.

### Режим Tun не запускается {#tun-start}

- **Нет прав:** примите запрос Throne на права администратора или root ([FAQ](@/help/faq.ru.md#tun-admin)). В Windows нажмите `Предоставить права` (Grant privileges), подтвердите запрос Windows, затем снова отметьте `Режим TUN`. Если включен параметр `Не запрашивать повышение прав` (Disable privilege request), права нужно выдать самостоятельно.
- **«Ядро не получило права администратора, хотя они были предоставлены»** (Windows): причина указана в логе. Нажмите `Перезапустить от имени администратора` (Restart as administrator), чтобы вместо этого запустить от имени администратора сам Throne; см. [Права для режима Tun в Windows](@/guides/tun_mode.ru.md#privileges-windows).
- **«Строгая маршрутизация недоступна»** (Windows): выключите `Строгая маршрутизация` (Strict route) в окне `Настройки режима TUN` (Tun Settings) и снова запустите профиль.
- **«Некорректное поведение устройства Tun»:** нажмите `Сбросить` (Reset) в сообщении или `Перезапустить ядро` (Restart core) в окне `Настройки режима TUN` и снова запустите профиль. Если не помогает, перезагрузите компьютер.
- **Запуск зависает** (Windows): очистка кэша DNS может зависать из-за очень большого файла HOSTS ([#1906](https://github.com/throneproj/Throne/issues/1906)). Держите его небольшим.
- **«Tun на этом компьютере занят фоновым Throne (PID …); остановите его или используйте thronectl.»** См. [Throne работает в фоновом режиме](#background-throne).

### Режим Tun мешает другим программам {#tun-side-effects}

Пока включен режим Tun, могут перестать работать мобильный хот-спот, виртуальные машины, Docker или рабочий VPN. См. [Режим Tun](@/guides/tun_mode.ru.md#side-effects) и [Рецепты](@/guides/recipes.ru.md).

## DNS {#dns}

### Сайты не открываются, или в логе ошибки DNS {#dns-errors}

1. В `Настройки` (Settings) → `Настройки маршрутизации` (Routing Settings) → `DNS` `Удалённый DNS` (Remote DNS) должен быть доступен через ваш прокси, а `DNS для прямых запросов` (Direct DNS) должен работать без него. Попробуйте один из предустановленных серверов.
2. Если в вашей сети нет IPv6, не выбирайте `ipv6_only` в полях `Стратегия разрешения доменов по умолчанию` (Default Domain Strategy) и `Стратегия разрешения доменов в запросах` (Resolve Domain Strategy) в `Настройки маршрутизации` → `Маршрутизация` (Routing) → `Стратегия доменов` (Domain Strategy) ([#1743](https://github.com/throneproj/Throne/issues/1743)). Оставьте их пустыми или используйте `prefer_ipv4`.

### Тест на утечку показывает DNS моего интернет-провайдера {#dns-leak}

Обычно это ожидаемо; см. [FAQ](@/help/faq.ru.md#dns-leak-test).

## Подписки {#subscriptions}

### Обновление завершается ошибкой {#sub-update-fails}

В логе появляется `Ошибка запроса подписки …: …` (Requesting subscription … error: …) с указанием причины.

- **«Запрос через прокси, но профиль не запущен.»** Когда включен `Отправлять собственные запросы Throne через прокси` (Send Throne's own requests through the proxy) (`Основные настройки` (Basic Settings) → `Общие` (General) → `Обновления и загрузки` (Updates and Downloads)) или `Системный прокси` (System proxy), Throne отправляет собственные запросы через свой прокси. Сначала запустите профиль или выключите оба параметра. Если включен `Отключить mixed inbound` (Disable mixed inbound), выключите `Отправлять собственные запросы Throne через прокси` ([#1689](https://github.com/throneproj/Throne/issues/1689)).
- **Сайт провайдера заблокирован в вашей стране:** запустите работающий профиль, включите `Отправлять собственные запросы Throne через прокси` и обновите подписку снова.
- **Сервер отвечает `403` или не присылает ничего полезного:** многие провайдеры отвечают только знакомым им приложениям. Укажите `User Agent`, который ожидает ваш провайдер: для всех групп — в `Основные настройки` (Basic Settings) → `Подписки` (Subscriptions) → `Запросы` (Requests), для одной группы — в `Группы` (Groups) → `Изменить группу` (Edit group) → `Доп. настройки` (Advanced) → `Запрос` (Request). По умолчанию Throne отправляет `Throne/<version>`.
- **«Device fingerprint required»** (требуется отпечаток устройства) или похожее сообщение: провайдеру нужен ваш [HWID](@/help/faq.ru.md#hwid).

### Обновление не находит профилей {#sub-no-profiles}

В логе написано «В подписке не найдено профилей» (No profiles found in the subscription). Убедитесь, что ссылка — это URL подписки, а не веб-страница и не ссылка для приложения: ссылки `happ://crypt` и `v2raytun://crypt` зашифрованы для этих приложений, и Throne не может их прочитать. Попробуйте также другой `User Agent`.

### Группа не обновляется {#sub-no-update}

- У профилей, добавленных через `Добавить профили в эту группу` (Add profiles to this group), нет URL подписки. Снова вставьте URL через `Ctrl+V` и выберите `Создать новую группу подписки` (Create new subscription group).
- Для автоматических обновлений нужен параметр `Основные настройки` (Basic Settings) → `Подписки` (Subscriptions) → `Автообновление` (Auto Update) → `Включить` (Enable), который по умолчанию выключен; группы с отмеченным `Не обновлять автоматически` (Skip automatic update) пропускаются.

Профили изменились или пропали после обновления? См. [FAQ](@/help/faq.ru.md#profile-after-update) и [Подписки и группы](@/guides/subscriptions.ru.md#problems).

## Системный прокси {#system-proxy}

### Некоторые приложения игнорируют системный прокси {#apps-ignore-proxy}

Терминалы (например, PowerShell), Discord и звонки Telegram обычно его игнорируют ([#370](https://github.com/throneproj/Throne/issues/370), [#1631](https://github.com/throneproj/Throne/issues/1631)). Для таких приложений используйте `Режим TUN` (Tun mode); см. [Какой режим выбрать](@/guides/proxy_modes.ru.md#which-mode). С приложениями из Microsoft Store всё иначе; см. [ниже](#store-apps).

### Приложения из Microsoft Store не подключаются {#store-apps}

Приложения из Microsoft Store (UWP) учитывают системный прокси, но Windows не разрешает им подключаться к `127.0.0.1`, куда он указывает. Поэтому при включенном `Системный прокси` (System proxy) Store и другие UWP-приложения вообще не могут подключиться ([#2205](https://github.com/throneproj/Throne/issues/2205)).

Используйте `Режим TUN` (Tun mode) с выключенным `Системный прокси` (System proxy): режим Tun не проходит через `127.0.0.1`.

Чтобы оставить системный прокси, разрешите этим приложениям подключаться к `127.0.0.1`. Щёлкните правой кнопкой `Windows PowerShell` в меню «Пуск», выберите `Запуск от имени администратора` (Run as administrator) и выполните для одного Store:

```powershell
CheckNetIsolation.exe LoopbackExempt -a -n="Microsoft.WindowsStore_8wekyb3d8bbwe"
```

Или для всех приложений из Store, установленных сейчас; после установки новых выполните команду снова:

```powershell
Get-ChildItem 'HKCU:\Software\Classes\Local Settings\Software\Microsoft\Windows\CurrentVersion\AppContainer\Mappings' | ForEach-Object { CheckNetIsolation.exe LoopbackExempt -a -p="$($_.PSChildName)" }
```

Команда `Get-AppxPackage *Xbox* | Select-Object PackageFamilyName` показывает имя, нужное для другого приложения. `CheckNetIsolation.exe LoopbackExempt -s` выводит список разрешённых приложений, а `-d` вместо `-a` убирает приложение из списка. Разрешённое приложение может подключаться к любой службе на вашем компьютере, а не только к Throne.

### Системный прокси не устанавливается {#proxy-not-set}

1. Запустите профиль. Throne устанавливает системный прокси только на то время, пока запущен профиль.
2. **«Cannot set system proxy when mixed inbound is disabled.»** (нельзя установить системный прокси, когда смешанный входящий порт отключен) Выключите `Отключить mixed inbound` (Disable mixed inbound) в `Основные настройки` (Basic Settings) → `Подключение` (Connection) → `Локальный прокси` (Local Proxy).
3. **Linux:** Throne устанавливает системный прокси только в GNOME и KDE. В других окружениях рабочего стола укажите в системных настройках адрес `Mixed: …` из строки состояния или используйте режим Tun. Не запускайте Throne от имени root ([#864](https://github.com/throneproj/Throne/issues/864)).

### Нет интернета после закрытия Throne {#no-internet-after-exit}

Если Throne был принудительно закрыт, когда был включен `Системный прокси` (System proxy), системный прокси все еще указывает на Throne. См. [FAQ](@/help/faq.ru.md#force-quit).

## Производительность и сбои {#performance}

### Высокая нагрузка на процессор или память {#high-cpu}

1. Держите в сумме меньше примерно 10 000 профилей. После теста задержки удалите нерабочие профили через `Группы` (Groups) → `Очистка` (Clean up) → `Удалить недоступные` (Remove unavailable).
2. Торрент-клиенты при включенном мультиплексировании (Multiplex) могут сильно нагружать процессор ([#1090](https://github.com/throneproj/Throne/issues/1090)). По умолчанию мультиплексирование выключено; если вы его включили, выключите его в профиле или снимите флажки `Вкл. по умолчанию` (Default on, sing-box) и `Мультиплексирование по умолчанию` (Multiplex by default, Xray) в `Настройки` (Settings) → `Предустановленные настройки` (Preset Settings) → `Мультиплексирование` (Multiplex).
3. Снимите флажок `Основные настройки` (Basic Settings) → `Ядро` (Core) → `Статистика` (Statistics) → `Включить статистику подключений` (Enable connection statistics). Вкладка `Подключения` (Connections) тогда остается пустой.
4. **Windows:** `Вкл. TUN-маршрутизацию` (Enable Tun routing) с большими наборами правил может вызывать очень высокую нагрузку на процессор. Выключите этот параметр в окне `Настройки режима TUN` (Tun Settings).

### Сбой Throne или ядра {#crashes}

- **«Ядро слишком часто останавливается, отмена автоматического перезапуска этого профиля».** Ядро постоянно падает, поэтому Throne перестал перезапускать его с вашим профилем.
- **«В прошлый раз Throne не завершил работу корректно»** при следующем запуске: произошёл сбой Throne. Лог этого сеанса сохраняется как `logs/crashed-<date>-<time>.log` в папке конфигурации; в Windows в папке `crashes` также сохраняется отчёт о сбое.
- Чтобы исключить проблему в конфигурации, выйдите из Throne, переименуйте папку `config` и снова запустите Throne; см. [Командная строка, файлы и логи](@/reference/files.ru.md#reset).
- Сообщите о сбое и приложите эти файлы: [Как сообщить об ошибке](@/help/bug_reports.ru.md#logs).

## Проблемы с запуском и рабочим окружением {#startup}

### Throne не запускается {#no-start}

- **«Incompatible processor. This Qt build requires the following features: sse4.2 popcnt»** (несовместимый процессор): обновите Throne. Сборки для Windows и Linux больше не требуют SSE4.2 ([FAQ](@/help/faq.ru.md#old-systems)).
- **Linux: `Could not load the Qt platform plugin "xcb"`**: если Throne [собран с Qt вашей системы](@/get_started/installation.ru.md#build-linux), установите `libxcb-cursor0` (Debian, Ubuntu) или `xcb-util-cursor` (Fedora, RHEL) ([#1096](https://github.com/throneproj/Throne/issues/1096)). Пакеты `.deb` и `.rpm` устанавливают все библиотеки, которые нужны их Qt, поэтому, если ошибка появляется с пакетом, обновите Throne. Если ошибка появляется с ZIP-файлом, запустите Throne из терминала, задав переменную окружения `QT_DEBUG_PLUGINS=1`: в выводе будет указана недостающая библиотека, которую можно установить через менеджер пакетов.
- **macOS: «Throne is damaged and can't be opened»** (Throne повреждён, и его не удаётся открыть): Throne не подписан сертификатом Apple. Переместите `Throne.app` в `/Applications`, снимите флаг карантина в приложении `Терминал` (Terminal) и снова откройте Throne:

  ```bash
  xattr -d com.apple.quarantine /Applications/Throne.app
  ```

В Linux запустите Throne из терминала, чтобы увидеть ошибку: `/opt/Throne/Throne -appdata` для пакетов или `./Throne` в папке копии из ZIP-архива. Не используйте `sudo`: права root нужны только ядру ([FAQ](@/help/faq.ru.md#linux-suid)).

### Нет значка в трее в GNOME {#gnome-tray}

Установите и включите расширение AppIndicator. Если окно скрыто, запустите Throne еще раз, чтобы показать его, или включите `Основные настройки` (Basic Settings) → `Общие` (General) → `Окно` (Window) → `Откл. сворачивание в трей` (Disable tray), чтобы при закрытии окна Throne завершал работу.

### Throne не подключается заново после перезапуска {#reconnect}

Включите `Программа` (Program) → `Запоминать последний профиль` (Remember last profile). При следующем запуске Throne снова запустит профиль, который работал, когда вы выходили, и восстановит `Системный прокси` (System proxy) и `Режим TUN` (Tun mode) в том же состоянии. `Программа` → `Запускать вместе с системой` (Start with system) запускает Throne при входе в систему; в Windows он запускает Throne от имени администратора, только если вы воспользовались запасным вариантом `Перезапустить от имени администратора` (Restart as administrator) ([FAQ](@/help/faq.ru.md#tun-admin)).

### Ссылки `throne://` ничего не делают {#deeplinks}

В Windows и Linux копии из ZIP-архива по умолчанию не регистрируют ссылки `throne://`. Включите `Основные настройки` (Basic Settings) → `Общие` (General) → `Ссылки «throne://» и файлы` (Links and Files) → `Регистрировать обработчик ссылок throne:// при запуске` (Register throne:// links at startup) или нажмите `Установить` (Install) рядом с этим параметром. Другие проверки: [Глубокие ссылки](@/advanced/deeplinks.ru.md#troubleshooting).

### Throne работает в фоновом режиме {#background-throne}

[Headless Throne](@/headless/_index.ru.md), например служба systemd, может работать на том же компьютере, что и окно Throne:

- **«Throne работает в фоновом режиме (PID …). Остановите службу или используйте thronectl.»** (Throne is running in the background (PID …). Stop the service or use thronectl.), и окно не открывается: headless Throne использует ту же папку данных. Остановите его (например, `systemctl --user stop throne`) и снова запустите Throne или управляйте им с помощью [thronectl](@/advanced/api.ru.md).
- **«На этом компьютере работает фоновый Throne (PID …, каталог данных: …)»**: работает headless Throne с другой папкой данных. Окно Throne работает, но без режима Tun.
- **«Tun на этом компьютере занят фоновым Throne (PID …); остановите его или используйте thronectl.»** Пока работает любой headless Throne, окно не может использовать режим Tun, даже если сам headless Throne не использует режим Tun. Остановите headless Throne.
- **«Обновление недоступно, пока из этой установки работает фоновый Throne (PID …); сначала остановите его.»** Остановите его, обновите Throne и снова запустите headless Throne.
- **«Another Throne instance (PID …) is using this data directory»** (этот каталог данных использует другой экземпляр Throne): папку данных занимает другой Throne, но он не отвечает. Завершите его или его процесс и снова запустите Throne.
