---
title: "RyoManager"
description: "The system manager: what runs, what uses the network, what starts at sign-in, your drives and your apps."
stable: "0.6.33"
unstable: "0.6.33"
maker: "Ryoku"
licence: "GPL-3.0"
source: "[Ryoku-dev/ryomanager](https://github.com/Ryoku-dev/ryomanager)"
---

RyoManager shows what your PC is doing and lets you act on it. Use it when the PC is slow, a disk is full or you want to know which program uses the network.

![RyoManager overview with live graphs for processor, memory, graphics and network above the busiest programs](../images/apps/ryomanager.webp)

## Get it

RyoManager is part of Ryoku. Press `Super + Space`, type `RyoManager` and press `Enter`.

## First use

It opens on **Overview**, with graphs and the busiest programs. The sidebar has the other pages. Press `Ctrl + K` to search for a page or a process.

## When the PC is slow

**Performance** shows the processor, memory, disks, network, graphics cards, power and temperatures.

**Processes** lists what runs. Select one to see its details, then use **End task**, **Force stop** or **Suspend**. Save your work first.

**History** keeps readings while RyoManager is open, for 30 days, on your PC only. Select a point on the graph to see what was busy then. **Pause recording** stops it, **Clear history** deletes it and **Export CSV** saves the readings to a file.

## Network connections

**Connections** lists who your programs talk to. Red marks behaviour that honest programs do not have, and gold marks what is worth a look. These are signs, not proof. Select a row to use **Cut connection**, **Block address** (until you restart) or **End program**. **Find out who runs it** sends only that address to a public registry, and only when you press it.

## Services, startup and open files

- **Services** starts, stops and restarts your own services. System services are read only.
- **Startup** adds, edits and removes the apps and variables that start at sign-in. Changes apply at your next sign-in.
- **Open files** shows which process holds a file or folder.

## Storage

**Drives** draws each disk as a map of its volumes. You can create, resize, rename, format, check or delete a volume, and **Safely remove** a drive.

**Folders** measures your home folder or any other folder and lists the largest files. You can move your own files to the Trash and empty it.

> **Careful** Formatting, deleting and erasing destroy data. Back up first. RyoManager asks you to type the name before it erases.

## Apps and tools

**Apps & tools** lists everything installed, from the system packages to Flatpak, the AUR, npm, pip and more. Search, see the space each takes, clear its cache or remove it. Parts of the system have no **Remove** button. For an app that no package manager installed, RyoManager deletes the files itself. It lists them first.

## Power

**Power** switches the power profile and shows battery health. On laptops that support it, you can set a charge limit.

## Keys

| Keys | What it does |
|---|---|
| `Ctrl + K` | Search pages and processes |
| `Ctrl + F` | Filter the list on this page |
| `Alt + 0` to `Alt + 9` | Open a page, from **Overview** to **Power** |
| `Alt + I` | **Apps & tools** |
| `Alt + A` | **About** |
| `Alt + Left` | Back to **Overview** |
| `F5` | Read again |
| `Ctrl + Q` | Close |

## Settings and files

RyoManager follows the style and colours of your desktop. Its history is in `~/.local/state/ryomanager/history.db`.

## In a terminal

`ryoku-manager` gives the same readings as text. Run `ryoku-manager --help` for the list.

## Update and remove

It updates with `ryoku update`, and **About** has **Check for updates**. It is part of the desktop, so you cannot remove it on its own.

## When something is wrong

- **A sensor or value is missing.** Your hardware or your user account does not give it.
- **A program is missing from History.** A sample is taken about every 15 seconds, so very short runs can be missed.
- **Anything else.** See [when something is wrong](../keep/problems.md).

## Who made it

The Ryoku team. Its history and process tools take ideas from [Argus](https://github.com/Ray-lea/Argus).
