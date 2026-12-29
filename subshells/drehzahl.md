---
title: "Drehzahl"
description: "A lock screen with a rev counter around the time."
made: true
stable: "not yet"
unstable: "0.1.1"
maker: "steve"
licence: "MIT"
source: "https://github.com/Ryoku-dev/ryostore/tree/unstable-dev/subshells/drehzahl"
---

> **Unstable** Only people on the unstable track see Drehzahl for now.

![The Drehzahl subshell](../images/subshells/drehzahl.webp)

A lock screen for car wallpapers. A rev counter surrounds a large clock: the needle runs up through the seconds, into the red for the last ten, and drops back at the full minute. Shift lights stand in for the password dots and go from green to yellow to red as you type. The battery is the fuel gauge. Your own wallpaper sits dimmed behind it, and the accent follows your theme. Ryoku itself still checks the password and the fingerprint.

## What it brings

- A lock screen

## Install

Open Ryostore, find Drehzahl and press **Install**. Then choose it in **Settings**, **Desktop**, **Desktop parts**.

In a terminal:

```bash
ryostore install subshells drehzahl
```

## What it can reach

- **Passwords**: You type your login password into its field. It hands it to Ryoku's own lock, which checks it. It stores and sends nothing.

## More

- [Its page in the Store's source](https://github.com/Ryoku-dev/ryostore/blob/unstable-dev/subshells/drehzahl/README.md)
