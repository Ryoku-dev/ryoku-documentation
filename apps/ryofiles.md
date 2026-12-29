---
title: "Ryofiles"
description: "Ryoku's file manager, drawn in your desktop's style."
stable: "0.36.1.r521"
unstable: "0.36.1.r521"
maker: "Ryoku, started by Clem"
licence: "GPL-3.0-only"
source: "[Ryoku-dev/ryofiles](https://github.com/Ryoku-dev/ryofiles)"
---

Ryofiles is Ryoku's file manager. It takes its look and colours from your desktop. You browse, search, unpack and tidy your files in one window.

![Ryofiles showing a folder of coast photos, with a large preview of a path through trees and its details on the right](../images/apps/ryofiles.webp)

> **Careful** Ryofiles is still young and has had no outside security review. Keep backups of files you care about.

## Get it

It does not come installed. Open **Settings**, **Apps**, **Ryoku apps** and press **Install** next to **Ryofiles (experimental)**. There are packages for Arch Linux, CachyOS, Void Linux and Fedora.

## First use

1. Open **Ryofiles** from the launcher.
2. Home shows the folder you were in last, what fills your disk, old downloads and what changed lately.
3. Open a folder. Double-click a file, or press `Return`, to open it.
4. Press `Space` to look at a picture or read a text beside your files.

![Ryofiles Home showing the last folder as large photos, what fills the disk, the files changed today and the folders in the home folder](../images/apps/ryofiles-home.webp)

To make it your file manager, open **Settings**, **Apps**, **Default apps** and choose it under **File manager**.

## Views and tabs

There are four views: **Tiles**, **List**, **By day** and **Details**. Sort by name, type, size, date, owner or permissions.

`Ctrl + T` opens a new tab. `F3` puts a second folder beside the first, and `F6` moves between the two.

## Find things

Start typing in the bar at the foot, labelled **Find, go to, or ask**. It reads plain English words as filters, such as `photos this week` or `videos over 100 MB`. **Search filters** narrows by text inside files, size, type and date.

Press **Keep** to keep a search under a name.

## Ask

The **Ask** button beside the views takes a job in your own words, such as finding a file you can only describe, renaming files or sorting a folder. When nothing has the name you typed, the bar offers **Ask** too. Before anything changes, you see the plan and say yes or no.

Ask needs [Oni Helper](oni-helper.md), where you also choose the model. Oni Helper comes with Ryoni, so this works on Arch Linux and CachyOS only.

To find words inside your documents, turn on **Look inside documents** in Ryofiles settings, under **Ask**. It is off until you allow it. See [what is sent](../account/privacy.md#ask).

## Right-click

A file or folder has **Open**, **Rename**, **Copy**, **Cut**, **Keep on the Shelf**, **Compress**, **Recipes**, **Move to Trash** and **Properties**. A folder also has **Open in New Tab**, **Open Beside** and **What Fills It**. A file also has **Open With**, and a picture **Set as Wallpaper**.

## Archives

Press `Space` on a zip, tar, 7z or rar file to look inside. You can take out one file or all of it. **Extract** and **Compress** are in the right-click menu. Compress makes a `.zip` or `.tar.gz`.

## Shelf

The shelf holds files from several folders. Select files and press `Ctrl + B`, go where you want them, then press **Copy here** or **Move here**.

## Recipes

A recipe is a few steps for the files you choose: rename, make smaller, copy, move, pack, unpack or trash. It shows what will happen before it runs, and you can keep it under a name.

## What fills the disk

Press `Ctrl + M` to see how large each file and folder is. **Copies** finds large files you have twice.

## Git folders

In a folder kept with Git, files carry a mark when they changed. **Show Changes** lets you read the differences and commit the files you tick.

## Drives and network folders

Plugged-in drives are in the sidebar, with **Mount**, **Unmount** and **Eject**. **Network** opens the `/mnt` folder.

## Delete and undo

`Delete` moves files to the Trash. A file is only removed for good from inside the Trash, after a question. `Ctrl + Z` undoes the last supported action.

When a name is taken, you choose **Skip**, **Keep Both** or **Replace**. **Replace** puts the old file in the Trash.

## Keys

`Ctrl + /` shows the full list in the app.

| Keys | Does |
| --- | --- |
| `Alt + Left`, `Alt + Right` | Back, forward |
| `Backspace` | Parent folder |
| `Ctrl + L` | Type a path |
| `Ctrl + F` | Search |
| `Ctrl + T`, `Ctrl + W` | New tab, close tab |
| `Ctrl + 1` to `Ctrl + 4` | Tiles, List, By day, Details |
| `F9` | Expand or close the side bar |
| `Ctrl + H` | Show or hide hidden files |
| `Ctrl + I` | Show or hide the details panel |
| `Ctrl + Shift + N` | New folder |
| `F2` | Rename one or many |
| `Space` | Look at a file |
| `Alt + Enter` | Properties |
| `Ctrl + ,` | Ryofiles settings |

## Settings and files

`Ctrl + ,` opens Ryofiles settings: the view, thumbnails, shortcuts and **Ask**. Your view is saved in `~/.config/ryofiles/view.json`, and kept searches, recipes and workspaces in `~/.config/ryofiles/kept.json`.

## Update and remove

`ryoku update` updates it with everything else. The app's own updater is off for this copy. To remove it, press **Remove** in **Settings**, **Apps**, **Ryoku apps**.

## When something is wrong

- A preview is wrong or old: in Ryofiles settings, under **Thumbnails**, use **Refresh file preview** or **Clear thumbnail cache**.
- A file is missing: press `Ctrl + H` to show hidden files.
- Something else: see [Get help](../keep/help.md).

## Who made it

Started by [Clem](https://github.com/clem612/ryofiles), developed by Ryoku. Thank you, Clem.
