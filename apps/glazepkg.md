---
title: "GlazePKG"
description: "One tool, called gpk, for every package manager on your PC: search, install, remove and update."
stable: "0.7.0"
unstable: "0.7.1"
maker: "neur0map"
licence: "GPL-3.0"
source: "[neur0map/glazepkg](https://github.com/neur0map/glazepkg)"
---

A package manager is the tool that installs programs. A Linux PC often has several, such as pacman, Flatpak and npm, and `gpk` handles all of them in the same way.

![GlazePKG in a terminal showing the list of installed packages, with tabs for each package manager and the keys along the bottom](../images/apps/glazepkg.webp)

## Get it

It comes with Ryoku. Open a terminal with `Super + Return` and type `gpk`.

## First use

1. Type `gpk` and wait for the first scan. It lists what is installed.
2. Move with the arrow keys. Press `Tab` to go to the next package manager.
3. Press `/` to search the list, and `Enter` to see one package.

## Install and remove

Press `i`, type a name and wait for results from all your managers. Press `i` on a result to install it.

To remove a package, open it and press `x`. A box shows the exact command first. A system manager asks for your password.

## Update

Open a package and press `u` to update it. `U` updates everything from the manager whose tab is open. In a terminal, `gpk -Syu` updates everything.

## Orphans and clean-up

An orphan is a package that was installed for another one and is no longer needed. `gpk autoremove` removes them. `gpk -Sc` clears downloaded files.

## Undo and back up

- `gpk undo` reverses the last thing you did with a `gpk` command. It does not know what you removed in the `gpk` window.
- `gpk hold <name>` keeps a package at its version during updates.
- `gpk export -o pkgs.json` saves your list, and `gpk import pkgs.json` installs it on another PC.

## Keys

| Keys | What it does |
|---|---|
| `Up`, `Down` or `j`, `k` | Move |
| `Tab`, `Shift + Tab` | Next or previous manager |
| `/` | Search the list |
| `Enter` | Package details |
| `i` | Search and install |
| `m`, then `Space` | Select several |
| `u`, `x` | Update, remove |
| `U` | Update all of this manager |
| `f` | Filter by size or updates |
| `s`, `d` | Take a snapshot of the list, compare with the last one |
| `e` | Save the list to a file |
| `t` | Choose a theme |
| `r` | Scan again |
| `?` | Help |
| `q` | Quit |

## In a terminal

| Command | What it does |
|---|---|
| `gpk firefox` | Search and pick what to install |
| `gpk -S <name>` | Install |
| `gpk -R <name>` | Remove |
| `gpk -Ss <name>` | Search all managers |
| `gpk why <name>` | What depends on it |

## Settings and files

Settings are in `~/.config/glazepkg/config.toml`. Snapshots of your package list are in `~/.local/share/glazepkg/snapshots`.

## Update and remove GlazePKG

It updates with `ryoku update`. Ryoku needs it, so do not remove it. [Ryostore](ryostore.md) and [RyoManager](ryomanager.md) use it too.

## When something is wrong

- **One manager keeps failing.** Skip it with `skip = ["pnpm"]` under `[managers]` in the settings file, using its name.
- **The list looks old.** The scan is kept for a while. Press `r`.

## Who made it

neur0map.
