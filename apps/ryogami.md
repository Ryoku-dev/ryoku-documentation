---
title: "Ryogami"
description: "The wallpaper picker: still and moving wallpapers, downloads, folders, favourites and rotation."
stable: "2.1.0"
unstable: "2.1.1"
maker: "Ryoku, started from skwd-wall by liixini"
licence: "GPL-3.0-or-later"
source: "[Ryoku-dev/ryoku](https://github.com/Ryoku-dev/ryoku)"
---

Ryogami is the screen where you choose your wallpaper. It takes pictures, videos and Wallpaper Engine scenes from your own folders or from sites on the internet.

![The wallpaper picker with a sunset over fields chosen, the same picture already on the desktop behind it](../images/apps/ryogami.webp)

## Get it

It is part of Ryoku. Press `Super + W`.

## First use

1. Put pictures in `Pictures/Wallpapers`.
2. Press `Super + W`.
3. Choose one with the pointer or the arrow keys. Your desktop shows it right away. Press `Enter` to keep it, or `Esc` to go back to the one you had.

Press `Super + Shift + W` for a random one at any time.

## Download more

Press `Ctrl + D`, or choose **Downloads**. Still wallpapers and **Live walls** have their own sources.

| Source | What you need |
|---|---|
| Wallhaven | Nothing. A key adds your own account settings |
| Bing Daily | Nothing |
| Unsplash, Pexels | A free key from the site |
| YouTube | `yt-dlp` |
| MoeWalls, MotionBGs | Nothing. They offer moving wallpapers |
| Steam Workshop | A Steam account that owns Wallpaper Engine |

Add keys in the picker's settings, under **Sources**. A search goes to the site you choose.

## Find one in your library

Filter by type, colour, size or favourites, or search by tag. Press `F` on a wallpaper to make it a favourite. Folders inside `Pictures/Wallpapers` can be opened one at a time. Right-click a card to turn it over for **Open folder** and **Delete**.

> **Careful** **Delete** removes the file from your disk.

## Your pictures are made smaller

Ryogami saves space by itself. When a new picture lands in the folder and a WebP copy is clearly smaller, the copy takes its place, at 2K size at most. Your original moves to `~/.local/share/ryogami/trash` and stays there. To leave your files as they are, press `Shift + S`, open **Wallpaper** and turn off **Auto-optimise new images**.

## Screens

With **Choose displays** you set a wallpaper on some screens only. It can also go to one workspace. See [wallpaper and colours](../settings/wallpaper.md).

## Change by itself

Press `Shift + S` for the picker's settings. In **Wallpaper**, under **Automation**, turn on **Rotate automatically** and set the **Interval** in seconds. You choose whether images, videos and scenes are in the pool, or favourites only.

The playlist, schedule, effects and theme editors are not ready yet and say **Coming soon**.

## Colours

Your desktop can take its colours from the wallpaper. Press `C` for the colour panel. More in [wallpaper and colours](../settings/wallpaper.md).

## Rices

A rice is your whole desktop look, saved. Save yours under **Rices**, and **Submit to the Store** to share it in [Ryostore](ryostore.md).

## Keys

| Keys | What it does |
|---|---|
| `Super + W` | Open Ryogami |
| `Super + Shift + W` | Random wallpaper |
| `Enter` | Set the chosen wallpaper |
| `F` | Favourite |
| `Ctrl + D` | Downloads |
| `Ctrl + R` | Start or stop random rotation |
| `Ctrl + Left`, `Ctrl + Right` | Previous or next folder |
| `Alt + Left`, `Alt + Right` | Change the sort order |
| `Shift + S` | Settings |
| `?` | Show all keys |
| `Esc` | Close |

The picker's settings let you change these under **Picker keys**.

## Update and remove

It updates with `ryoku update`. It is part of the desktop and is not removed on its own.

## When something is wrong

- **A source asks for a key.** Add it under **Sources**.
- **YouTube says to install yt-dlp.** Install the `yt-dlp` package.
- **A moving wallpaper slows the PC.** In **Wallpaper**, turn on **Pause on fullscreen** or **Pause when applications are running**.

> **Unstable** Version 2.1.1 handles wallpaper folders on FAT and exFAT drives, such as USB sticks, better.

## Who made it

Started from [skwd-wall](https://github.com/liixini/skwd-wall) by liixini, developed by Ryoku. Its Deck layout comes from [kwepaperpicker](https://github.com/theblack-don/kwepaperpicker) by Black Don. Thank you both.
