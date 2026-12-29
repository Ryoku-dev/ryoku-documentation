---
title: "Ryostore"
description: "The store for desktop looks, and for apps and tools from the package managers on your PC."
maker: "Ryoku"
licence: "GPL-3.0"
source: "[Ryoku-dev/ryostore-app](https://github.com/Ryoku-dev/ryostore-app)"
---

Ryostore is where you get new looks for your desktop: bars, docks, lock screens, colours and whole desktops. It also installs and removes apps and tools from one window.

![Ryostore on its Discover page, with the Tansu desktop shown large and the categories in the sidebar](../images/apps/ryostore.webp)

## Get it

Ryostore is part of Ryoku. Press `Super + Space`, type `Ryostore` and press `Enter`.

## First use

1. The first time, it asks what you want it to offer: desktop looks, apps, and Nix. You can change this later in its **Settings**, where **Run setup** asks again.
2. Choose a category in the sidebar, or press `/` and search.
3. Open an item and press **Get** or **Install**.
4. For a desktop item, press **Apply**. Installing alone does not change your desktop.

![The Ryostore page for the Tansu desktop, with its preview pictures, the Install button, version, size and credits](../images/apps/ryostore-page.webp)

## What is in the sidebar

| Group | Examples |
|---|---|
| **Shells** | **Subshells** (whole desktops), bars, app launchers, docks, widgets |
| **Look** | Rices (saved desktop looks), colour themes, lock screens, fastfetch styles |
| **Panels** | Notifications, wallpaper pickers, power menus, clipboard panels and more |
| **Apps & tools** | Programs from your system, the AUR, Flatpak, Nix and other package managers |
| **Library** | **Installed**, **Updates** and **Downloads** |

Ryoku's own apps, such as Ryotunes and Ryoport, can be installed from here too. The **Ryoku apps** switch in Ryostore's **Settings** turns that on and off.

**Creators** shows who made what.

## Keys

| Keys | What it does |
|---|---|
| `/` or `Ctrl + F` | Search |
| `Ctrl + 1` to `Ctrl + 5` | Discover, Creators, Subshells, Apps & tools, Installed |
| `Ctrl + ,` | Settings |
| `Alt + Left`, `Alt + Right` | Back, forward |
| `Esc` | Close what is open |

## Stable and unstable items

An item starts on the unstable track and moves to stable after it has been tried. Ryostore warns you before you install a version that is still unstable. That version may break your desktop.

## What an item can do

A community item runs on your desktop with the same access to your files as you have. The Store says who made it before you install. Install it only if you trust them. The Store has an automated check for what people send in, but no check makes a stranger's code safe.

## Update and remove items

**Library** > **Updates** lists newer versions, with **Update all**. In **Installed**, press **Remove**. For a rice, Ryogami can put your own look back.

## Share your own look

A rice is your desktop saved as a look. In [Ryogami](ryogami.md), go to **Rices**, save yours and press **Submit to the Store**. Your keys, location, accounts and folders are left out.

To make a widget, bar or whole desktop:

```sh
ryostore new widget rain-clock
ryostore test ryoku-widget-rain-clock
ryostore submit ryoku-widget-rain-clock
```

`submit` opens a pull request on GitHub for you.

## In a terminal

| Command | What it does |
|---|---|
| `ryostore catalog` | Lists what the Store has |
| `ryostore install subshells <id>` | Installs a subshell |
| `ryostore remove <category> <id>` | Removes an item |
| `ryostore sources add <url>` | Adds another person's store |

## Update and remove Ryostore

It updates with `ryoku update`. It is part of the desktop, so you cannot remove it on its own.

## When something is wrong

- **A source did not answer.** Some results are missing. Check your connection and try again.
- **Tools are not listed.** They come through [GlazePKG](glazepkg.md), which ships with Ryoku.
- **An item broke your desktop.** Remove it, or see [go back](../keep/go-back.md).

## Who made it

The Ryoku team, with items by many people. Each item names its makers.
