---
title: "Dock"
description: "A row of pinned and open apps along one edge: turn it on, pin apps, move it and change its look."
---

The dock is a row of your pinned and open apps along one edge of the screen. It sits on the edge opposite the bar until you move it. If you see none, it is off.

![The dock at the bottom edge of the screen with five pinned apps](../images/desktop/dock.webp)

## Turn it on or off

1. Open Settings with `Super + ,`.
2. Go to **Appearance**, then **Dock**.
3. Switch **Show the dock**.

## Use it

| Do this | What happens |
|---|---|
| Click an app | Opens it, or goes to its window |
| Middle-click | Opens a new one |
| Right-click | **Open** or **New window**, **Pin** or **Unpin**, **Close** |
| Drag a pinned app | Changes the order |
| Point at an open app | Shows previews of its windows |

The dock gets out of the way of a full screen window. Move the pointer to its edge to bring it back.

## Change it

In Settings, on the **Dock** page, press **Edit** next to **Edit the dock**. This opens the [Stage Editor](stage.md) on the dock, where you can set:

- **Screen edge**: **Auto**, **Bottom**, **Top**, **Left** or **Right**
- **Icon size** and **Edge gap**
- **Automatically hide**, **Show on empty workspaces** and **Magnify on hover**
- for Ryoku's own dock: its shape, **Frosted surface**, **Depth shadow**, **Hover labels**, **Now playing card** and **Window previews**

**Dock design** on the same Settings page switches to a dock from a [subshell](../subshells/index.md). A dock from a subshell has its own options.

## From a terminal

```bash
ryoku-shell dock hide
```

`show` brings it back. `edge left`, `autohide on`, `pin <app>`, `unpin <app>` and `list` also work.
