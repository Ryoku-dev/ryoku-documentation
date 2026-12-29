---
title: "Hikari"
description: "A game launcher for Steam, Epic, GOG, Amazon and your own games, with a mods page."
stable: "0.10.4"
unstable: "0.10.5"
maker: "dodo986"
licence: "GPL-3.0-or-later"
source: "[Ryoku-dev/hikari](https://github.com/Ryoku-dev/hikari)"
---

Hikari puts your games from several stores in one library and starts them. It can install, update and mend them too.

![Hikari showing a library of installed games as a grid of cover pictures, with the pages listed in the sidebar](../images/apps/hikari.webp)

It is optional. Ryoku never installs it by itself.

## Get it

Go to **Settings**, **Apps**, **Ryoku apps** and press **Install** beside Hikari. This is for Arch Linux and CachyOS.

There is no Void Linux or Fedora package. On those, the [Hikari releases](https://github.com/Ryoku-dev/hikari/releases) have an AppImage that you can run.

## First use

1. Open Hikari from the launcher.
2. Open **Accounts** and press **Log in** for the stores you use. A store may ask you to sign in in your browser and paste back a code.
3. Open **Store** to install a game you own, or press **Add local game** for a program on your disk.
4. Open a game and start it.

Windows games need `umu-launcher` or Wine.

## The pages

| Page | What is there |
|---|---|
| **Now** | Quick launch, updates and what needs you |
| **Library** | Your installed games |
| **Store** | What you own in the stores |
| **Mods** | Mods through the Amethyst Mod Manager |
| **Activity** | Installs, updates and running games |
| **Accounts** | Store and Nexus sign-ins |
| **Settings** | Wine and Proton builds, artwork and logs |

## A game's page

**Verify & repair** checks the files, and **Uninstall** removes the game. You can choose the Wine or Proton build, switch on MangoHud, GameMode and other extras, and install **OptiScaler** for upscaling. **Command & Logs** shows the last run.

## Steam and Heroic

Steam games are read from your Steam library and start through Steam. Games that Heroic installed can be imported. Hikari does not change Heroic's settings.

## Keys

| Keys | What it does |
|---|---|
| `Ctrl + K` or `/` | Search |
| `Alt + 1` to `Alt + 9` | Open a page |
| `F5` | Refresh |
| `Ctrl + Z` | Undo, when a message offers it |
| `Ctrl + Q` | Close the window |

## Settings and files

Settings are in `~/.config/hikari/settings.toml`. Your library and logs are in `~/.local/share/hikari/`.

## Update and remove

`ryoku update` updates Hikari. In **Settings**, **Apps**, **Ryoku apps** you can **Turn off** or **Remove** it.

## When something is wrong

- **A game does not start.** Open the game's **Command & Logs** and read the last run.
- **You want to report it.** Run `hikari report` and copy what it prints. Read it before you post it.

## Who made it

dodo986. Hikari follows the behaviour of Heroic Games Launcher in places, and its `NOTICE` file says what else it builds on.
