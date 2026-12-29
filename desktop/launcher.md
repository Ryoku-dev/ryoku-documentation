---
title: "Launcher and search"
description: "Super + Space finds apps, files and sums. Alt + Space searches the web and starts downloads."
---

Ryoku has two search boxes. The launcher, `Super + Space`, is for your own computer. The search bar, `Alt + Space`, is for the web.

![The launcher, opened from the clock, with a list of apps on the left and what Chromium can do on the right](../images/desktop/launcher.webp)

This page describes the launcher that comes with Orpheus, which Ryoku ships as the default. A [subshell](../subshells/index.md) can bring a different one.

## Open an app

1. Press `Super + Space`.
2. Type part of the name.
3. Press `Return`.

With nothing typed it lists your favourites, then the apps you use most. `Esc` clears what you typed, then closes the launcher.

## Tabs and keys

The tabs are **All**, **Apps**, **Windows**, **Files** and **Actions**.

| Keys | What it does |
|---|---|
| `Ctrl + 1` to `Ctrl + 5` | Switch tabs |
| `Up` and `Down` | Move in the list |
| `Alt + 1` to `Alt + 9` | Run that row |
| `Tab` | Go to the actions of the selected result, such as **New window** |
| `Right` or `End` | Accept the suggested app name |
| `Shift + Delete`, twice | In a list of windows, stop the program of the selected one |

> **Careful** Stopping a program this way loses anything it has not saved.

## Prefixes

Type one of these first in the launcher.

| Type | What you get |
|---|---|
| `=` | A sum or a unit conversion. `Return` copies the answer |
| `?` | A web search, with a short answer when there is one |
| `/` | Actions: lock, screenshot, record, night light, keep awake, restart the shell and more |
| `/file`, `/folder` | Files or folders by name |
| `/image`, `/video` | Pictures or videos by name |
| `>` | Search your package managers. `> install name` or `> remove name` opens a terminal to do it |
| `@` | Radio stations. `@stop` stops the radio, `@add` saves a station |

A line that starts with a number is worked out as a sum without the `=`.

After `?` you can pick a site with a short word: `!g` Google, `!ddg` DuckDuckGo, `!yt` YouTube, `!gh` GitHub, `!w` Wikipedia, `!aur` AUR and `!npm` npm. Without one it uses Google.

## Search the web and download

Press `Alt + Space`. You can type a search, a sum or a link.

| Type | What happens |
|---|---|
| `?` | Opens the web view |
| `/` | Opens your downloads in [Kit](kit.md) |
| A link or a magnet link | Press `Return` to download it, or `Ctrl + Return` to choose the format and folder first |

`Ctrl + K` lists what you can do with the selected line. `Ctrl + 2` and `Ctrl + 3` go to the web view and to downloads. Downloads go to your `Downloads` folder.

## Settings

Open Settings with `Super + ,` and go to **Appearance**, then **App launcher**.

- **Launcher style** picks another launcher.
- **Favourites** lists apps first.
- **Hidden apps** leaves apps out. They stay installed.
- **Your own launcher entries** adds a command, a script or a web address.
- **Radio stations** holds the stations for `@`.

Which settings show depends on the launcher you picked.

For a script, `ryoku-shell launcher` opens or closes it.
