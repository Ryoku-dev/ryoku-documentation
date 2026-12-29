---
title: "Windows and workspaces"
description: "Move, resize, float and tab windows, use workspaces, the scratchpad, the overview and more screens."
---

`Super` is the key with the Windows logo. These are the shortcuts as Ryoku ships them. To see yours, press `Super + K` and choose **Keys**.

## Open and close

| Keys | What it does |
|---|---|
| `Super + Return` | Terminal |
| `Super + Q` | Close the window |
| `Super + F` | Full screen, and back |
| `Super + D` | Fill the width of the screen, keeping gaps and bar |
| `Alt + Tab` | Go to the window you used before |

## Focus and move

| Keys | What it does |
|---|---|
| `Super + arrows` | Focus the window in that direction |
| `Super + Shift + arrows` | Move the window |
| `Super + left mouse button` | Drag the window |
| `Super + right mouse button` | Resize the window |

On niri, hold `Super` and drag to move a window, or drag its edge to resize it. On niri and Umbriel, `Super + Home` and `Super + End` jump to the first and last column.

## Resize

| Keys | What it does |
|---|---|
| `Super + Ctrl + arrows` | Narrower, wider, shorter, taller |
| `Super + =` and `Super + -` | Grow or shrink |
| `Super + R` | Hyprland: resize mode, use the arrows and press `Esc` to stop. niri and Umbriel: step through set widths |
| `Super + C` | Centre the window |

## Float and tabs

| Keys | What it does |
|---|---|
| `Super + A` | Float the window, or tile it again |
| `Super + Shift + P` | Keep a floating window on every workspace (not on niri) |
| `Super + T` | Stack windows as tabs, one showing at a time |
| `Super + Shift + [` and `]` | Previous and next tab |
| `Super + [` and `]` | Pull the window into the column or group on that side, or out of its own |

## Workspaces

A workspace is a separate screenful of windows.

| Keys | What it does |
|---|---|
| `Super + 1` to `Super + 0` | Go to workspace 1 to 10 |
| `Super + Alt + 1` to `0` | Take the window there with you |
| `Super + Shift + 1` to `0` | Send the window there and stay |
| `Super + Page Up` or `Page Down` | Previous or next workspace |
| `Super + mouse wheel` | Previous or next workspace |
| `Super + Shift + Page Up` or `Page Down` | Move the window to the previous or next one |

The number pad works like the number row. On niri and Umbriel, `Super + Ctrl + Page Up` and `Page Down` swap workspaces around.

## Scratchpad

The scratchpad holds windows out of the way. niri has none.

- `Super + H` hides the focused window in it. Press it on that window again to bring it back.
- `Super + Alt + H` shows or hides the scratchpad.

## Overview

`Super + Tab` shows all your workspaces.

On Hyprland this is Ryoku's overview:

- Click a workspace to go to it, or a window to focus it.
- Drag a window onto another workspace to move it.
- Point at a window and press the cross to close it.
- Use `Tab` or the arrows and `Return`. `Esc` or a click outside closes it.

Workspaces come in sets of ten, called desktops. `Super + Alt + Tab` opens the overview to step between them.

niri and Umbriel show their own overview. A subshell can also bring its own. See [All subshells](../subshells/index.md).

## More than one screen

| Keys | What it does |
|---|---|
| `Super + Alt + arrows` | Focus the screen in that direction |
| `Super + Alt + Shift + arrows` | Send the window to that screen |
| `Super + Ctrl + Alt + arrows` | Send the whole workspace to that screen |
| `Super + P` | Change which screens are used. See [Displays](../settings/displays.md) |

Set up resolution and position in [Displays](../settings/displays.md).

## Change how windows behave

Open Settings with `Super + ,` and go to **Windows**, then **Window behaviour**. There you find:

- **Tiling layout** (Hyprland and Umbriel)
- **Between windows** and **At the screen edge**, the gaps
- **Which window gets focus**: **Follows the pointer** or **Click to focus**
- **Drag edges to resize** and **Snap floating windows**

To change keys, go to **Windows**, then **Keyboard shortcuts**. See [Shortcuts](../settings/shortcuts.md).
