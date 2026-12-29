---
title: "Pill Launcher"
description: "One search pill for apps, documents and sums."
made: true
stable: "not yet"
unstable: "0.1.2"
maker: "steve"
licence: "MIT"
source: "https://github.com/Ryoku-dev/ryostore/tree/unstable-dev/subshells/pill-launcher"
---

> **Unstable** Only people on the unstable track see Pill Launcher for now.

![The Pill Launcher subshell](../images/subshells/pill-launcher.webp)

A launcher that starts as one floating search pill. Type and the matches unfold below it while the field stays where it is: apps first, then documents, other files and folders from your home folder. Ctrl+Enter opens the folder a file is in. Arrow down or the small arrow lists every app. It also does sums: type 12.5*4 and press Enter to copy the result. It takes its colors, font and corners from Ryoku and matches Pill Dock and Waage.

## What it brings

- An app launcher

## Install

Open Ryostore, find Pill Launcher and press **Install**. Then choose it in **Settings**, **Desktop**, **Desktop parts**.

In a terminal:

```bash
ryostore install subshells pill-launcher
```

## What it can reach

- **Files**: Looks for file and folder names in your home folder while you type. It skips hidden folders, never reads what is inside a file and keeps no list.
- **Commands**: Runs fd to find files by name, and xdg-open to open the one you pick.
- **Clipboard**: Copies the result of a sum when you press Enter on it. It never reads the clipboard.

## More

- [Its page in the Store's source](https://github.com/Ryoku-dev/ryostore/blob/unstable-dev/subshells/pill-launcher/README.md)
