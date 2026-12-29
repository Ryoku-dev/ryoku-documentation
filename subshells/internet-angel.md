---
title: "Internet Angel"
description: "NEEDY STREAMER OVERDOSE Windose 20 desktop shell and Ryoku subshell by dodo986."
made: true
stable: "not yet"
unstable: "1.0.0"
maker: "dodo986"
licence: "GPL-3.0-only"
source: "https://github.com/Ryoku-dev/ryostore/tree/unstable-dev/subshells/internet-angel"
---

> **Unstable** Only people on the unstable track see Internet Angel for now.

![The Internet Angel subshell](../images/subshells/internet-angel.webp)

Internet Angel brings NEEDY STREAMER OVERDOSE's Windose 20 desktop to Wayland as a dual-mode Ryoku v2 subshell and standalone Quickshell shell: authentic 2x pixel-grid cyan and pastel-pink window chrome, bottom Windose taskbar with raised START button and DAY clock, Start Menu launcher with calculator, interactive Ame-chan and KAngel webcam companion, JINE chat and notifications with NSO stickers, Task Manager rolling graphs, Control Panel, Display Properties wallpaper picker, Windose Login lock screen, and 6 Stage desktop widgets.

## What it brings

- A bar
- A dock
- An app launcher
- A window and workspace overview
- A side panel or control centre
- Volume and brightness pop-ups
- Notification cards
- A shortcuts sheet
- A power menu
- A wallpaper picker
- A password prompt
- A recording card
- A lock screen
- Its own settings
- Desktop widgets: Windose Webcam (Ame-chan), Windose Task Manager, Windose JINE Chat, Windose Media Player, Windose Calendar & Clock, Pien Cat Desktop Buddy
- A colour scheme

## Install

Open Ryostore, find Internet Angel and press **Install**. Then open **Settings**, **Desktop**, **Subshells** and press **Use** on it.

In a terminal:

```bash
ryostore install subshells internet-angel
```

```bash
ryoku-shell shells apply internet-angel
```

## What it can reach

- **Cache**: Caches generated video wallpaper thumbnails and reads ~/.cache/ryoku/colors.json for wallpaper theming.
- **Commands**: Runs compositor IPC, wpctl, brightnessctl, ryogami, and desktop applications launched from the Start Menu.
- **Files**: Reads user wallpaper folders for Display Properties and ~/.face for the Windose Login avatar.
- **Settings**: Stores Internet Angel preferences under ~/.config/ryoku/subshells/internet-angel/settings.json.
- **Notifications**: Displays desktop notifications as Windose 20 alerts and mirrors them into the JINE window.
- **Screen**: Displays a live recording indicator badge when screen recording is active.

## More

- [Its page in the Store's source](https://github.com/Ryoku-dev/ryostore/blob/unstable-dev/subshells/internet-angel/README.md)
