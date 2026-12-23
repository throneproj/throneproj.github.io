+++
title = "Installation"
description = "Install Throne on Windows, macOS or Linux, keep it up to date, or build it from source."
weight = 1
toc = true
+++

Get the files from [Downloads](@/downloads.md). For Android, see [Installation & Upgrade](@/android/installation.md).

## Windows {#windows}

| Your computer | File |
|---|---|
| Any Windows PC, if you are not sure | `Throne-<version>-windows-universal-installer.exe` |
| Windows 7 SP1 or newer, x64 | `Throne-<version>-windows64.zip` (up to 1.4.7, Windows 7 SP1 to 10 1803: `…-windowslegacy64.zip`) |
| Windows on ARM64 | `Throne-<version>-windows-arm64.zip` |
| 32-bit (x86) Windows 7 SP1 or newer | `Throne-<version>-windows32.zip` |

### Installer {#windows-installer}

The universal installer picks the right build for your PC and installs it into `%LOCALAPPDATA%\Throne`, without administrator rights. Your data is kept in its `config` folder. If you install for all users into `Program Files` instead, Throne keeps your data in `%LOCALAPPDATA%\Throne\config` and updates itself only from an administrator account, after a Windows prompt.

To uninstall, remove Throne in the installed apps of Windows. It asks whether to delete your profiles and settings too.

### Portable ZIP {#windows-zip}

Extract the ZIP to a folder you can write to and run `Throne.exe` from the `Throne` folder. Your data is kept in the `config` folder next to it, so you can move or back up the whole folder.

Unlike the installer, a ZIP copy does not open [`throne://` links](@/advanced/deeplinks.md#receive) until you tick `Settings` → `Basic Settings` → `General` → `Links and Files` → `Register throne:// links at startup`.

## macOS {#macos}

| Your Mac | File |
|---|---|
| Apple Silicon, macOS 11 or newer | `Throne-<version>-macos-arm64.zip` |
| Intel, macOS 11 or newer | `Throne-<version>-macos-amd64.zip` (up to 1.4.7, macOS 11 to 14.3: `…-macoslegacy-amd64.zip`) |

Install the ZIP like this, or use [Homebrew](#homebrew), which does it for you:

1. Extract the ZIP and move `Throne.app` to `/Applications` before you open it the first time. From `~/Downloads`, Throne can fail to get the rights it needs for Tun mode.
2. Throne is not signed by Apple, so remove the quarantine flag, or macOS says it "is damaged and can't be opened":

   ```bash
   xattr -d com.apple.quarantine /Applications/Throne.app
   ```

3. Open Throne.

Your data is kept in your user folder, so you can replace `Throne.app` without losing your profiles. Tun mode needs an administrator account; see [Tun Mode](@/guides/tun_mode.md#privileges).

## Linux {#linux}

| File | Use it for |
|---|---|
| [Install script](#linux-script) | Any distribution. Installs the ZIP build to `/opt/Throne`. |
| `Throne-<version>-linux-amd64.zip`, `…-linux-arm64.zip` | A portable copy in a folder of your choice |
| `Throne-<version>-debian-amd64.deb`, `…-debian-arm64.deb` | Debian, Ubuntu, Linux Mint and other Debian-based systems |
| `Throne-<version>-fedora-amd64.rpm`, `…-fedora-arm64.rpm` | Fedora and RHEL-based systems |
| [APT repository](#apt-repository) and [RPM repository](#rpm-repository) | The same packages, kept up to date by your package manager |
| [Build from source](#build-linux) | Throne with the Qt of your system |

The ZIP, the install script, the packages and the repositories include their own copy of Qt and need glibc 2.28 or newer: Debian 10, Ubuntu 20.04, RHEL 8 (and AlmaLinux or Rocky Linux 8), Raspberry Pi OS (64-bit) bullseye or newer. Their Qt includes the input-method plugins for IBus and the compose key, which work under X11, but not the one for fcitx. To use the Qt 6 of your distribution instead, for example for the Qt theme of your desktop or for fcitx, [build Throne from source](#build-linux).

{% alert_warning() %}
Do not start Throne with `sudo` or as root. For Tun mode, Throne gives root rights only to its core and asks for your password through `pkexec`. See [Tun Mode](@/guides/tun_mode.md#privileges).
{% end %}

### Install script {#linux-script}

The script needs Python 3:

```bash
curl -fsSL https://raw.githubusercontent.com/throneproj/Throne/dev/script/install_linux.py | sudo python3
```

Choose `Install` and the branch (`Stable` or `Unstable`), or `Uninstall`. Run the same command again to update or uninstall. Uninstalling keeps your settings in `~/.config/Throne`.

### Portable ZIP {#linux-zip}

```bash
unzip Throne-x.x.x-linux-amd64.zip
cd Throne
./Throne
```

Your data is kept in the `config` folder inside `Throne`.

### Debian and Ubuntu (.deb) {#deb}

```bash
sudo apt install ./Throne-x.x.x-debian-amd64.deb
```

### Fedora and RHEL (.rpm) {#rpm}

```bash
sudo dnf install ./Throne-x.x.x-fedora-amd64.rpm
```

Both packages install Throne to `/opt/Throne` and keep your data in `~/.config/Throne`. `apt` and `dnf` also install the system libraries that Throne needs; the ZIP and the install script use the ones already on your system. To get updates through your package manager, use a repository instead.

### APT repository {#apt-repository}

The signed APT repository has the `.deb` packages of every stable release for amd64 and arm64, for Debian 10, Ubuntu 20.04 or newer.

```bash
sudo install -d -m 0755 /etc/apt/keyrings
sudo curl -fsSLo /etc/apt/keyrings/throne.asc https://throneproj.github.io/Throne/throne.asc
sudo curl -fsSLo /etc/apt/sources.list.d/throne.list https://throneproj.github.io/Throne/apt/throne.list
sudo apt update
sudo apt install throne
```

After that, `sudo apt upgrade` also updates Throne.

### RPM repository {#rpm-repository}

The signed RPM repository has the `.rpm` packages of every stable release for x86_64 and aarch64.

Fedora and RHEL 8 or newer:

```bash
sudo curl -fsSLo /etc/yum.repos.d/throne.repo https://throneproj.github.io/Throne/rpm/throne.repo
sudo dnf install throne --refresh
```

openSUSE and SLES:

```bash
sudo zypper addrepo -fc https://throneproj.github.io/Throne/rpm/throne.repo
sudo zypper install throne
```

The first time, `dnf` and `zypper` ask you to trust the signing key.

{% alert_info() %}
Up to 1.4.6, the repositories had packages that use the Qt of your system. The upgrade to 1.4.7 replaces them with these packages, which include Qt. To keep the Qt of your system, remove the package and the repository, and [build Throne from source](#build-linux).
{% end %}

## Package managers {#package-managers}

{% alert_warning() %}
The WinGet, Scoop and Nix packages, and the AUR packages other than `throne`, are made by the community. They can be older than the latest release and work differently from the official builds. If something fails, test an official build from [Downloads](@/downloads.md) first, and report problems with the package to its maintainer.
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

The official tap gets every stable release. The cask installs `Throne.app` to `/Applications`, removes the quarantine flag and needs macOS 11 or newer. Always use the full name: `brew install --cask throne` does not find Throne.

Update with `brew upgrade --cask throne`; Throne then asks again for the rights it needs for Tun mode. `brew uninstall --zap --cask throne` also deletes your data in `~/Library/Preferences/Throne`.

### Arch Linux (AUR) {#aur}

Install `throne` with an AUR helper, for example `yay -S throne` or `paru -S throne`. The package builds Throne from source, installs it to `/usr/lib/throne` and gets every stable release. Your data is kept in `~/.config/Throne`.

### Nix {#nix}

On NixOS, add this to your configuration:

```nix
programs.throne = {
  enable = true;
  tunMode.enable = true; # optional, needed for Tun mode
};
```

Or install it with `nix-env`. The channel is usually `nixos` on NixOS and `nixpkgs` on other distributions:

```bash
nix-env -iA nixos.throne
```

To try Throne without installing it, run `nix-shell -p throne`.

## Build from source {#build-from-source}

Throne has two parts: the interface (`Throne`, C++ and Qt) and the core (`ThroneCore`, Go). The core must be next to the `Throne` executable.

### Linux, with the Qt of your system {#build-linux}

The `Makefile` in the Throne repository builds both parts against the Qt 6 of your distribution. It needs CMake 3.20 or newer, a C++20 compiler, Qt 6.2 or newer, Go 1.21 or newer, `protoc` and `curl`.

Debian 12, Ubuntu 22.04 or newer and their derivatives:

```bash
sudo apt install build-essential cmake curl git golang-go protobuf-compiler qt6-base-dev qt6-tools-dev qt6-tools-dev-tools qt6-l10n-tools qt6-qpa-plugins qt6-wayland libgl-dev libx11-dev libxcb1-dev
```

Fedora:

```bash
sudo dnf install gcc-c++ cmake curl git golang protobuf-compiler qt6-qtbase-devel qt6-qttools-devel qt6-linguist qt6-qtwayland libX11-devel libxcb-devel mesa-libGL-devel vulkan-headers
```

The Go of Debian 12 and Ubuntu 22.04 is too old: install Go from [go.dev](https://go.dev/dl/) instead of `golang-go`. On Arch Linux, the [`throne` AUR package](#aur) builds Throne this way for you.

Then build and install Throne:

```bash
git clone https://github.com/throneproj/Throne.git
cd Throne
make
sudo make install
```

`make` downloads the Go version Throne needs if yours is older, and the ready-made routing profiles with their rule-sets. With `make RULESETS=0`, Throne downloads those when it needs them. `sudo make install` puts Throne in `/usr/local/lib/throne`, the `throne` command in `/usr/local/bin` and Throne in your application menu. Your data is kept in `~/.config/Throne`. To install to `/usr` instead, run `sudo make install PREFIX=/usr`.

To update, run `git pull`, `make` and `sudo make install` again. Throne then asks again for the rights it needs for Tun mode. `sudo make uninstall`, with the same `PREFIX`, removes Throne and keeps your data.

### By hand {#build-manual}

On macOS and Windows, or to build the two parts the way the release builds do:

| Part | Requirements |
|---|---|
| Interface | CMake 3.20 or newer, a C++20 compiler, Qt 6.2 or newer (Widgets, Network, LinguistTools, and DBus on Linux), X11 and xcb development headers on Linux |
| Core | Go 1.27 or newer, `protoc`, `protoc-gen-go` and `protoc-gen-go-grpc`. CGO: on Linux the Chromium toolchain from cronet-go (for NaïveProxy), on macOS the Xcode command line tools. |

Build the interface. It needs `srslist.h`, the list of rule-set names, in the `build` folder:

```bash
git clone https://github.com/throneproj/Throne.git ~/Throne
cd ~/Throne
mkdir build
cd build
curl -fLso srslist.h https://raw.githubusercontent.com/throneproj/routeprofiles/rule-set/srslist.h
cmake -GNinja -DCMAKE_BUILD_TYPE=Release ..
ninja
```

Then build the core with `script/build_go.sh` and copy it next to the interface. On Linux, set up the cronet-go toolchain in the same terminal first. `build_go.sh` deletes the `DEST` folder before it builds, so give it a folder of its own:

```bash
cd ~/Throne
GOOS=linux GOARCH=amd64 DEST="$PWD/deployment/linux-amd64" ./script/build_go.sh
cp deployment/linux-amd64/ThroneCore build/
```

On macOS, add `-DNKR_PACKAGE_MACOS=1` to `cmake`, build the core with `GOOS=darwin` and copy `ThroneCore` into `Throne.app/Contents/MacOS/`. The exact steps for every platform, including the cronet-go toolchain, the protobuf plugin versions, Windows and the Qt and Go forks for Windows 7 and macOS 11, are in `.github/workflows/build.yml` in the [Throne repository](https://github.com/throneproj/Throne).

## Updating {#updating}

Windows and Linux ZIP copies and installations from the Windows installer update themselves: `Program` → `Check for updates`, then `Update`. An installation for all users needs an administrator account and a Windows prompt for this. If a [headless Throne](@/headless/_index.md) runs from the same installation, stop it first. Update other copies the way you installed them: run the new installer, install the new package, run the install script again, replace `Throne.app` on macOS, or use your package manager. Your profiles and settings stay.

After an update, Throne may ask again for the rights it needs for Tun mode. For beta versions and backups, see [Backup, Updates & Migration](@/guides/backup.md#updating).

## Troubleshooting {#troubleshooting}

If Throne does not start or shows an error after installation, see [Startup and desktop problems](@/help/troubleshooting.md#startup). If your antivirus flags Throne, see the [FAQ](@/help/faq.md#antivirus).
