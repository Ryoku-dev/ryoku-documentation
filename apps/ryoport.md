---
title: "Ryoport"
description: "Virtual machines, SSH servers, consoles and containers in one window."
stable: "2.2.3"
unstable: "2.2.8"
maker: "Ryoku"
licence: "GPL-3.0-or-later"
source: "[Ryoku-dev/ryoport](https://github.com/Ryoku-dev/ryoport)"
---

Ryoport runs virtual machines on your PC and connects you to other computers. It also shows what your servers and containers are doing.

![Ryoport showing virtual machines as tiles, five running with a view of their screens and three stopped](../images/apps/ryoport.webp)

## Get it

Press `Super + Shift + V`. If nothing opens, go to **Settings**, **Apps**, **Ryoku apps** and press **Install** beside Ryoport. The installers for Arch Linux, CachyOS and Void Linux put it there unless you leave it out.

## The pages

| Page | What is there |
|---|---|
| **Home** | What needs you, what runs and how this PC is doing |
| **Machines** | Virtual machines and graphics card passthrough guests |
| **Servers** | SSH servers, and serial, Telnet, RDP or VNC consoles |
| **Containers** | Docker or Podman containers and compose projects |
| **Activity** | Jobs, alerts and recent events |
| **Settings** | Ryoport and the defaults for new machines |

**Containers** appears only when this PC or a server has them.

## Make a virtual machine

1. Make sure the `quickemu` package is installed. Ryoport tells you what is missing.
2. Press `Ctrl + N` and choose **New machine from the catalogue**, from an ISO file, from a cloud image or from a template.
3. Choose the system and the size, then press **Create and start**.

On the machine's page you can start and stop it, **Take a snapshot** before a risky change, **Clone** it or delete it.

> **Careful** **Delete** removes the machine with its disk and all its snapshots. It cannot be brought back. Ryoport asks you to type the machine's name first.

Only a graphics card passthrough guest also has **Remove, keep the disk**.

## Add a server

1. Open **Servers** and press **Add server**.
2. Type the address. Name, user, port and key or password are optional.
3. Press **Save**.

The entry is written to `~/.ssh/config.d/ryoport`, so `ssh` in a terminal knows the name too. A saved password goes to the system keyring. A server's page shows its load, disks and containers, and lets you run commands and open tunnels.

## Agents

Ryoport notices when an AI agent drives one of your machines. The machine's page says who has control. Press **Take control** to keep the agent out, and **Give back** to let it go on. **Settings** has the line that gives an agent the `ryoport mcp` tools.

## Keys

| Keys | What it does |
|---|---|
| `Super + Shift + V` | Open Ryoport |
| `Ctrl + K` or `/` | Search and commands |
| `Ctrl + 1` to `Ctrl + 6` | Go to a page |
| `Ctrl + N` | New |
| `Up`, `Down`, `Enter` | Move in a list and open |
| `Ctrl + Enter` | Start, open or connect |
| `M` | Menu for the chosen row |
| `?` or `F1` | Show help |
| `Ctrl + R` | Read again |
| `Esc` | Back |

## Settings and files

Virtual machines are in `~/.local/share/ryoku/vms`. Saved consoles and settings are in `~/.config/ryoku/ryoport`.

## Update and remove

`ryoku update` updates Ryoport. In **Settings**, **Apps**, **Ryoku apps** you can **Turn off** or **Remove** it.

## When something is wrong

- **A machine cannot be created.** Read the hint on the page. You may need `quickemu`, `spice-gtk` or `libisoburn`.
- **A server says signing in failed, but Connect works.** Version 2.2.3 has this fault on servers without ZFS.

> **Unstable** Version 2.2.4 fixes the signing-in message, and 2.2.5 stops Hyprland saying Ryoport is not responding while it is on another workspace.

## Who made it

The Ryoku team. The code is under the GNU General Public Licence, version 3 or later.
