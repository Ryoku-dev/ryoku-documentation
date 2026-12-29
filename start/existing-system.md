---
title: "Existing system"
description: "Add Ryoku to the Linux you already have with one command."
---

This works on Arch Linux, CachyOS, Void Linux (glibc with runit) and Fedora 44 or 45. It does not work on Fedora Atomic.

On NixOS, do not run it. Use [Ryoku on NixOS](nixos.md) instead.

The installer changes your desktop settings and is still being tested on different machines.

> **Careful** It replaces some of your settings files, and its own backup does not hold all of them. Copy your whole `~/.config` first, see [Before](#before).

## Before

Log in as your normal user, not root. That user needs `sudo`.

Make a copy of all your settings:

```bash
cp -a ~/.config ~/config-before-ryoku
```

Then update your system and get `curl`.

On Arch and CachyOS:

```bash
sudo pacman -Syu
sudo pacman -S --needed curl
```

On Void:

```bash
sudo xbps-install -Syu
sudo xbps-install -S curl git
```

On Fedora:

```bash
sudo dnf upgrade --refresh
sudo dnf install curl
```

## Dry run

See the plan first. This changes nothing.

```bash
curl -fsSL https://raw.githubusercontent.com/Ryoku-dev/ryoku/main/ryoku-shell-installer/install.sh | bash -s -- --dry-run
```

## Install

```bash
curl -fsSL https://raw.githubusercontent.com/Ryoku-dev/ryoku/main/ryoku-shell-installer/install.sh | bash
```

The installer has five pages: **Welcome**, **Desktop** (window manager, browser, login shell, file manager), **Apps**, **System** and **Review**. Up and down move. On **Desktop**, left and right change the choice. On **Apps** and **System**, `Space` turns an item on or off. `Enter` goes on, `Esc` goes back and `q` quits. Nothing changes until you confirm on **Review**. Restart when it finishes.

If it stops half way, run the same command again. It can carry on where it stopped.

## Choices on the System page

Only the ones that fit your machine are shown.

| Choice | What it does |
|---|---|
| **System upgrade** | Updates the system first. It cannot be turned off, and it can change which system the boot menu starts by default. On Fedora it only refreshes the package list |
| **NVIDIA proprietary drivers** | Installs NVIDIA's driver. Not offered on Fedora. With Secure Boot on it is held back, unless you sign with `sbctl` |
| **Switch login to SDDM** | Makes SDDM your login screen. Your other desktops stay installed |
| **Ryoku greeter theme** | Gives the login screen the Ryoku look |
| **AZERTY keyboard** | French or Belgian layout, offered when no other layout was found |
| **Switch to NetworkManager** | Replaces your current network service |
| **Remove rival shells** | Uninstalls other desktop shells that would clash |
| **Disable conflicting daemons** | Turns off background services that would clash |
| **Carry over monitor layout** | Keeps your screen positions, scale and rotation |
| **AUR extras** | Builds extra packages from the AUR. Arch and CachyOS |
| **Developer toolchain** | Installs Go, Rust, Node and Python |

On an Omarchy install it can also offer to remove Omarchy's package repository.

## What changes

- It adds Ryoku's signed package repository and installs the desktop and a window manager.
- It sets up a login screen.
- It backs up the most important settings folders and puts a `restore.sh` script in the backup folder. These files in `~/.config` are replaced without a copy: `gtk-3.0/settings.ini`, `gtk-4.0/settings.ini`, `btop/btop.conf`, `chromium-flags.conf`, `chrome-flags.conf`, `pip/pip.conf` and `hyprland-preview-share-picker/config.yaml`. Take your own back from the copy you made.
- It replaces parts that would clash with Ryoku. On Void that includes the network setup, which becomes NetworkManager.

It never repartitions a disk and does not replace your bootloader.

## Backup and restore

The backup is in `~/.local/state/ryoku/shell-install/`, in a folder named `backup-` and the date.

These folders are moved there: `~/.config/hypr`, `~/.config/quickshell`, `~/.config/xdg-desktop-portal`, `~/.local/share/quickshell-lockscreen` and `~/.local/share/qylock`. Settings for niri, Umbriel, Sway, kitty, fish, Neovim, fastfetch, Yazi, Starship and a few others are copied there and then replaced where Ryoku needs to.

> **Careful** `restore.sh` deletes each folder it saved from your home folder and puts the old one back. Everything you changed there since the install is lost, including services in `~/.config/systemd/user`. Copy `~/.config` somewhere else first.

To put your old settings back:

```bash
bash ~/.local/state/ryoku/shell-install/backup-<date>/restore.sh
```

If there is more than one backup, the oldest has the settings from before Ryoku. Run them from newest to oldest. `restore.sh` does not install programs again that the installer removed, such as another desktop shell or PulseAudio.

To remove Ryoku as well, see [Uninstall](uninstall.md). To bring your old settings into Ryoku, see [Bring your setup](import.md).

## Options

Add options after `bash -s --`, as in the dry run above.

| Option | What it does |
|---|---|
| `--dry-run` | Prints every command and runs none |
| `--yes` | Takes the default plan without asking |
| `--compositor <name>` | `hyprland`, `niri` or `umbriel` |
| `--browser <name>` | `firefox`, `chromium`, `zen` or `none` |
| `--shell <name>` | Login shell: `fish`, `zsh` or `bash` |
| `--file-manager <name>` | `nautilus`, `dolphin` or `thunar` |
| `--gaming` | Steam bundle, on CachyOS and Void |
| `--cachyos-layer` | Gaming with CachyOS, on Arch. See [Gaming and kernels](../keep/gaming.md) |
| `--without <list>` | Optional apps to leave out, separated by commas |
| `--uninstall` | Removes Ryoku. See [Uninstall](uninstall.md) |
