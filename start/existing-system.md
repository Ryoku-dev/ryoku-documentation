---
title: "Existing system"
description: "Add Ryoku to the Linux you already have with one command."
---

This works on Arch Linux, CachyOS, Void Linux (glibc with runit) and Fedora 44 or 45. It does not work on Fedora Atomic.

On NixOS, do not run it. Use [Ryoku on NixOS](nixos.md) instead.

The installer changes your desktop settings. It backs them up before it replaces them, except a few that are named under [Backup and restore](#backup-and-restore), and you can put them back.

## Before

Log in as your normal user, not root. That user needs `sudo`.

Update your system and get `curl`.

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
- It backs up the settings that it replaces, and puts a `restore.sh` script in the backup folder.
- If a settings folder that it backs up is a link into a dotfiles folder of yours, a real folder takes the link's place, so Ryoku does not write into your dotfiles there.
- It replaces parts that would clash with Ryoku. On Void that includes the network setup, which becomes NetworkManager.

It never repartitions a disk and does not replace your bootloader.

## Backup and restore

The backup is in `~/.local/state/ryoku/shell-install/`, in a folder named `backup-` and the date.

These folders are moved there: `~/.config/hypr`, `~/.config/quickshell`, `~/.config/xdg-desktop-portal`, `~/.local/share/quickshell-lockscreen` and `~/.local/share/qylock`. The other settings that Ryoku writes over are copied there first, such as those for niri, Umbriel, Sway, kitty, fish, GTK, btop, Neovim and your browser flags.

> **Careful** When you first start the desktop, Ryoku also puts its colours into other apps' settings, and the backup does not hold those. It replaces `cava/config`, `zathura/zathurarc`, `alacritty/colors.toml` and `Sidra/custom.css`, and the colours in `kdeglobals`, all in `~/.config`. On Void the installer also replaces services of your own in `~/.config/service` that are named `dbus`, `pipewire`, `pipewire-pulse` or `wireplumber`. If you made one of these yourself, copy it somewhere else before you install.

To put your old settings back:

```bash
bash ~/.local/state/ryoku/shell-install/backup-<date>/restore.sh
```

`restore.sh` deletes nothing. What stands where a saved file goes back moves to a folder named `replaced-` and the date, inside the backup folder, and the script prints where. If you want something from it, such as a file you made after the install, copy it back from there.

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
