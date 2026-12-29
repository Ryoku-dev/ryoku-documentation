---
title: "Compositors"
description: "Hyprland, niri and Umbriel: how each places windows, what differs, and how to switch."
---

A compositor, also called a window manager, is the program that draws your windows and places them on the screen. Ryoku runs on three: Hyprland, niri and Umbriel. The bar, the launcher, Settings and the lock screen are Ryoku's own and stay the same on all three.

Which ones you can have depends on your [edition](../start/editions.md). Void Linux has niri and Umbriel. Arch Linux, CachyOS and Fedora have all three.

## How windows are placed

- **Hyprland** splits the screen. Each new window halves the focused one, so windows get smaller as you open more.
- **niri** puts windows side by side in a long row of columns. The row scrolls to keep the focused window in view, so windows keep their size.
- **Umbriel** starts with the same scrolling columns, and can use other layouts.

## What differs

| | Hyprland | niri | Umbriel |
|---|---|---|---|
| Layouts | Split, main and stack, scrolling | Scrolling only | Scrolling, split, main and stack, stacking |
| A different layout on each display | Yes | No | No |
| Overview | Ryoku's own | niri's own | Umbriel's own |
| Scratchpad for hidden windows | Yes | No | Yes |
| Pin a window on every workspace | Yes | No | Yes |
| Workspaces | Numbered | Added and removed as you use them | Added and removed as you use them |
| Change the order of workspaces | No | Yes | Yes |
| Resize keys | A resize mode with the arrows | Steps through set widths | Steps through set widths |
| Mirror a display | Yes | No | No |
| HDR | Yes | No | Yes |
| Variable refresh rate | Yes | Yes | No |
| Hyprland plugins and Hyprdrive | Yes | No | No |

`Super + K`, then **Keys**, shows the shortcuts that work on the compositor you are running, with your own changes. See also [Keys](../reference/keys.md).

## Switch

1. Open Settings with `Super + ,`.
2. Go to **Windows**, then **Window manager**.
3. On the one you want, press **Switch**, or **Install** if it is not on the computer yet.
4. Read what carries over. Choose **Keep it** or **Remove it** for the one you leave, then confirm.
5. Log out and log in again. If the login screen shows another session, pick the new one there.

Until you log out, nothing changes. **Stay on** next to the running one cancels the switch.

In a terminal, with `hyprland`, `niri` or `umbriel` as the name:

```bash
ryoku wm use niri
```

`ryoku wm status` says which one is running.

On Umbriel, **Windows**, **Window manager** also lists its visual effects under **Screen and window effects**, where you can install, update and set them. An effect you downloaded can be removed while you are not using it.

For glass, open **Appearance**, **Window style** on Umbriel. **Glass behind windows** and **Glass behind the bar** choose the effect, and **Glass look** sets how strongly it blurs, bends and tints.

## Your settings

Your Ryoku settings and shortcuts are kept in one place and carry over. A setting the new compositor has no equivalent for stays saved and works again when you switch back. The **What this one cannot do** list on the same page names them.

Lines you wrote yourself in a compositor's own config file are not translated to another compositor. See [Your own config](../settings/files.md).
