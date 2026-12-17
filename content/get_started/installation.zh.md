+++
title = "安装"
description = "在 Windows、macOS 或 Linux 上安装 Throne、保持更新，或从源码构建。"
weight = 1
toc = true
+++

安装文件请从[下载](@/downloads.zh.md)页面获取。Android 版请参阅[安装与升级](@/android/installation.zh.md)。

## Windows {#windows}

| 你的电脑 | 文件 |
|---|---|
| 任意 Windows 电脑（不确定时选这个） | `Throne-<version>-windows-universal-installer.exe` |
| Windows 7 SP1 或更高版本，x64 | `Throne-<version>-windows64.zip`（1.4.7 及更早版本在 Windows 7 SP1 至 Windows 10 1803 上：`…-windowslegacy64.zip`） |
| ARM64 版 Windows | `Throne-<version>-windows-arm64.zip` |
| 32 位（x86）Windows 7 SP1 或更高版本 | `Throne-<version>-windows32.zip` |

### 安装程序 {#windows-installer}

通用安装程序会为你的电脑选择合适的版本，并将其安装到 `%LOCALAPPDATA%\Throne`，不需要管理员权限。你的数据保存在其中的 `config` 文件夹里。如果改为为所有用户安装到 `Program Files`，Throne 会将你的数据保存在 `%LOCALAPPDATA%\Throne\config` 中，并且只有在管理员账户中确认 Windows 的提示后才能自行更新。

要卸载 Throne，请在 Windows 的已安装应用列表中将其删除。卸载程序会询问是否同时删除你的配置档和设置。

### 便携版 ZIP {#windows-zip}

将 ZIP 解压到你可以写入文件的文件夹，然后运行 `Throne` 文件夹中的 `Throne.exe`。你的数据保存在它旁边的 `config` 文件夹中，因此你可以移动或备份整个文件夹。

与安装程序不同，ZIP 版只有在你勾选 `设置`（Settings）→ `基本设置`（Basic Settings）→ `通用`（General）→ `链接和文件`（Links and Files）→ `启动时注册 throne:// 链接`（Register throne:// links at startup）之后才会打开 [`throne://` 链接](@/advanced/deeplinks.zh.md#receive)。

## macOS {#macos}

| 你的 Mac | 文件 |
|---|---|
| Apple Silicon，macOS 11 或更高版本 | `Throne-<version>-macos-arm64.zip` |
| Intel，macOS 11 或更高版本 | `Throne-<version>-macos-amd64.zip`（1.4.7 及更早版本在 macOS 11 至 14.3 上：`…-macoslegacy-amd64.zip`） |

按以下步骤安装 ZIP，或者使用 [Homebrew](#homebrew)，它会替你完成这些步骤：

1. 解压 ZIP，并在首次打开之前将 `Throne.app` 移动到 `/Applications`。如果应用位于 `~/Downloads` 中，Throne 可能无法获得 Tun 模式所需的权限。
2. Throne 没有使用 Apple 证书签名，因此需要移除隔离标记，否则 macOS 会提示“Throne is damaged and can't be opened”（Throne 已损坏，无法打开）：

   ```bash
   xattr -d com.apple.quarantine /Applications/Throne.app
   ```

3. 打开 Throne。

你的数据保存在你的用户文件夹中，因此替换 `Throne.app` 不会丢失配置档。Tun 模式需要管理员账户；参见 [Tun 模式](@/guides/tun_mode.zh.md#privileges)。

## Linux {#linux}

| 文件 | 用途 |
|---|---|
| [安装脚本](#linux-script) | 任意发行版。将 ZIP 版本安装到 `/opt/Throne`。 |
| `Throne-<version>-linux-amd64.zip`、`…-linux-arm64.zip` | 放在你自选文件夹中的便携版 |
| `Throne-<version>-debian-amd64.deb`、`…-debian-arm64.deb` | Debian、Ubuntu、Linux Mint 及其他基于 Debian 的系统 |
| `Throne-<version>-fedora-amd64.rpm`、`…-fedora-arm64.rpm` | Fedora 及基于 RHEL 的系统 |
| [APT 软件源](#apt-repository)和 [RPM 软件源](#rpm-repository) | 与上面相同的软件包，由你的包管理器保持更新 |
| [从源码构建](#build-linux) | 使用系统 Qt 的 Throne |

ZIP 文件、安装脚本、软件包以及软件源都自带一份 Qt，需要 glibc 2.28 或更高版本：Debian 10、Ubuntu 20.04、RHEL 8（以及 AlmaLinux 或 Rocky Linux 8）、Raspberry Pi OS（64 位）bullseye 或更新的系统。这些版本自带的 Qt 包含 IBus 输入法和 Compose 键的输入法插件，可在 X11 下使用，但不包含 fcitx 插件。如果想改用发行版自带的 Qt 6，例如为了使用桌面环境的 Qt 主题或 fcitx，请[从源码构建 Throne](#build-linux)。

{% alert_warning() %}
不要使用 `sudo` 或以 root 身份启动 Throne。为了使用 Tun 模式，Throne 只会为其核心授予 root 权限，并通过 `pkexec` 请求输入你的密码。参见 [Tun 模式](@/guides/tun_mode.zh.md#privileges)。
{% end %}

### 安装脚本 {#linux-script}

该脚本需要 Python 3：

```bash
curl -fsSL https://raw.githubusercontent.com/throneproj/Throne/dev/script/install_linux.py | sudo python3
```

选择 `Install` 和分支（`Stable` 或 `Unstable`），或者选择 `Uninstall`。再次运行同一条命令即可更新或卸载。卸载会保留 `~/.config/Throne` 中的设置。

### 便携版 ZIP {#linux-zip}

```bash
unzip Throne-x.x.x-linux-amd64.zip
cd Throne
./Throne
```

你的数据保存在 `Throne` 中的 `config` 文件夹里。

### Debian 和 Ubuntu（.deb） {#deb}

```bash
sudo apt install ./Throne-x.x.x-debian-amd64.deb
```

### Fedora 和 RHEL（.rpm） {#rpm}

```bash
sudo dnf install ./Throne-x.x.x-fedora-amd64.rpm
```

这两种软件包都会将 Throne 安装到 `/opt/Throne`，并将你的数据保存在 `~/.config/Throne` 中。`apt` 和 `dnf` 还会安装 Throne 所需的系统库；ZIP 版和安装脚本则使用你的系统中已有的库。要通过包管理器获取更新，请改用软件源。

### APT 软件源 {#apt-repository}

经过签名的 APT 软件源提供每一个稳定版的 `.deb` 软件包，适用于 amd64 和 arm64 上的 Debian 10、Ubuntu 20.04 或更高版本。

```bash
sudo install -d -m 0755 /etc/apt/keyrings
sudo curl -fsSLo /etc/apt/keyrings/throne.asc https://throneproj.github.io/Throne/throne.asc
sudo curl -fsSLo /etc/apt/sources.list.d/throne.list https://throneproj.github.io/Throne/apt/throne.list
sudo apt update
sudo apt install throne
```

之后，`sudo apt upgrade` 也会更新 Throne。

### RPM 软件源 {#rpm-repository}

经过签名的 RPM 软件源提供每一个稳定版的 `.rpm` 软件包，适用于 x86_64 和 aarch64。

Fedora 和 RHEL 8 或更高版本：

```bash
sudo curl -fsSLo /etc/yum.repos.d/throne.repo https://throneproj.github.io/Throne/rpm/throne.repo
sudo dnf install throne --refresh
```

openSUSE 和 SLES：

```bash
sudo zypper addrepo -fc https://throneproj.github.io/Throne/rpm/throne.repo
sudo zypper install throne
```

首次使用时，`dnf` 和 `zypper` 会请你确认是否信任签名密钥。

{% alert_info() %}
在 1.4.6 及更早的版本中，软件源提供的是使用系统 Qt 的软件包。升级到 1.4.7 时，它们会被替换为这些自带 Qt 的软件包。如果想继续使用系统的 Qt，请卸载该软件包并删除软件源，然后[从源码构建 Throne](#build-linux)。
{% end %}

## 包管理器 {#package-managers}

{% alert_warning() %}
WinGet、Scoop 和 Nix 软件包，以及除 `throne` 之外的 AUR 软件包，由社区制作。它们可能比最新版本旧，行为也可能与官方版本不同。如果遇到问题，请先测试[下载](@/downloads.zh.md)页面中的官方版本，并将软件包的问题报告给其维护者。
{% end %}

### WinGet {#winget}

```powershell
winget install -e --id Throneproj.Throne
```

### Scoop {#scoop}

```powershell
scoop bucket add extras
scoop install extras/throne
```

### Homebrew {#homebrew}

```bash
brew install --cask throneproj/tap/throne
```

官方 tap 会收录每一个稳定版。该 cask 会将 `Throne.app` 安装到 `/Applications` 并移除隔离标记，需要 macOS 11 或更高版本。请始终使用完整名称：`brew install --cask throne` 找不到 Throne。

使用 `brew upgrade --cask throne` 更新；更新后，Throne 会再次请求 Tun 模式所需的权限。`brew uninstall --zap --cask throne` 还会删除你保存在 `~/Library/Preferences/Throne` 中的数据。

### Arch Linux（AUR） {#aur}

使用 AUR 助手安装 `throne`，例如 `yay -S throne` 或 `paru -S throne`。该软件包会从源码构建 Throne，将其安装到 `/usr/lib/throne`，并随每个稳定版更新。你的数据保存在 `~/.config/Throne` 中。

### Nix {#nix}

在 NixOS 上，将以下内容添加到你的配置中：

```nix
programs.throne = {
  enable = true;
  tunMode.enable = true; # optional, needed for Tun mode
};
```

或者使用 `nix-env` 安装。频道在 NixOS 上通常名为 `nixos`，在其他发行版上通常名为 `nixpkgs`：

```bash
nix-env -iA nixos.throne
```

如果想在不安装的情况下试用 Throne，请运行 `nix-shell -p throne`。

## 从源码构建 {#build-from-source}

Throne 由两部分组成：界面（`Throne`，C++ 和 Qt）和核心（`ThroneCore`，Go）。核心必须放在 `Throne` 可执行文件旁边。

### Linux，使用系统的 Qt {#build-linux}

Throne 仓库中的 `Makefile` 会使用发行版自带的 Qt 6 构建这两部分。它需要 CMake 3.20 或更高版本、C++20 编译器、Qt 6.2 或更高版本、Go 1.21 或更高版本，以及 `protoc` 和 `curl`。

Debian 12、Ubuntu 22.04 或更高版本及其衍生发行版：

```bash
sudo apt install build-essential cmake curl git golang-go protobuf-compiler qt6-base-dev qt6-tools-dev qt6-tools-dev-tools qt6-l10n-tools qt6-qpa-plugins qt6-wayland libgl-dev libx11-dev libxcb1-dev
```

Fedora：

```bash
sudo dnf install gcc-c++ cmake curl git golang protobuf-compiler qt6-qtbase-devel qt6-qttools-devel qt6-linguist qt6-qtwayland libX11-devel libxcb-devel mesa-libGL-devel vulkan-headers
```

Debian 12 和 Ubuntu 22.04 自带的 Go 太旧：请从 [go.dev](https://go.dev/dl/) 安装 Go，以代替 `golang-go`。在 Arch Linux 上，[AUR 中的 `throne` 软件包](#aur)会以这种方式替你构建 Throne。

然后构建并安装 Throne：

```bash
git clone https://github.com/throneproj/Throne.git
cd Throne
make
sudo make install
```

`make` 会在你的 Go 版本较旧时下载 Throne 所需的 Go 版本，并下载现成路由配置档所用的规则集。使用 `make RULESETS=0` 时，Throne 会等到某个现成配置档需要这些规则集时再下载它们。`sudo make install` 会将 Throne 安装到 `/usr/local/lib/throne`，将 `throne` 命令安装到 `/usr/local/bin`，并将 Throne 添加到你的应用程序菜单中。你的数据保存在 `~/.config/Throne` 中。要改为安装到 `/usr`，请运行 `sudo make install PREFIX=/usr`。

要更新，请再次运行 `git pull`、`make` 和 `sudo make install`。之后，Throne 会再次请求 Tun 模式所需的权限。使用相同的 `PREFIX` 运行 `sudo make uninstall` 会卸载 Throne，并保留你的数据。

### 手动构建 {#build-manual}

在 macOS 和 Windows 上，或者想以与官方发布版本相同的方式构建这两部分时：

| 部分 | 要求 |
|---|---|
| 界面 | CMake 3.20 或更高版本、C++20 编译器、Qt 6.2 或更高版本（Widgets、Network、LinguistTools，在 Linux 上还需要 DBus），在 Linux 上还需要 X11 和 xcb 开发头文件 |
| 核心 | Go 1.27 或更高版本，以及 `protoc`、`protoc-gen-go` 和 `protoc-gen-go-grpc`。CGO：Linux 上需要 cronet-go 提供的 Chromium 工具链（用于 NaïveProxy），macOS 上需要 Xcode 命令行工具。 |

构建界面。构建需要 `build` 文件夹中有 `srslist.h`，即规则集名称列表：

```bash
git clone https://github.com/throneproj/Throne.git ~/Throne
cd ~/Throne
mkdir build
cd build
curl -fLso srslist.h https://raw.githubusercontent.com/throneproj/routeprofiles/rule-set/srslist.h
cmake -GNinja -DCMAKE_BUILD_TYPE=Release ..
ninja
```

然后用 `script/build_go.sh` 构建核心，并将其复制到界面旁边。在 Linux 上，请先在同一个终端中准备好 cronet-go 工具链。`build_go.sh` 会在构建前删除 `DEST` 文件夹，因此请为它指定一个单独的文件夹：

```bash
cd ~/Throne
GOOS=linux GOARCH=amd64 DEST="$PWD/deployment/linux-amd64" ./script/build_go.sh
cp deployment/linux-amd64/ThroneCore build/
```

在 macOS 上，请在 `cmake` 命令中添加 `-DNKR_PACKAGE_MACOS=1`，使用 `GOOS=darwin` 构建核心，并将 `ThroneCore` 复制到 `Throne.app/Contents/MacOS/` 中。各平台的具体步骤，包括 cronet-go 工具链、protobuf 插件版本、Windows 以及用于 Windows 7 和 macOS 11 的 Qt 和 Go fork，见 [Throne 仓库](https://github.com/throneproj/Throne)中的 `.github/workflows/build.yml`。

## 更新 {#updating}

Windows 和 Linux 的 ZIP 版以及通过 Windows 安装程序安装的版本可以自行更新：`程序`（Program）→ `检查更新`（Check for updates），然后点击 `更新`（Update）。为所有用户安装的版本需要在管理员账户中确认 Windows 的提示才能更新。如果有[无界面 Throne](@/headless/_index.zh.md) 从同一安装位置运行，请先停止它。其他安装方式请按原来的安装方式更新：运行新的安装程序、安装新的软件包、再次运行安装脚本、在 macOS 上替换 `Throne.app`，或使用你的包管理器。你的配置档和设置会保留。

更新后，Throne 可能会再次请求 Tun 模式所需的权限。有关 Beta 版和备份，请参阅[备份、更新与迁移](@/guides/backup.zh.md#updating)。

## 故障排除 {#troubleshooting}

如果安装后 Throne 无法启动或显示错误，请参阅[启动和桌面问题](@/help/troubleshooting.zh.md#startup)。如果杀毒软件标记了 Throne，请参阅[常见问题](@/help/faq.zh.md#antivirus)。
