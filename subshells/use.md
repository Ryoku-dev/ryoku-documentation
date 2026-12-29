---
title: "Install and switch"
description: "Get a subshell, switch to it, go back to Orpheus or remove it."
---

## Install one

1. Open Ryostore.
2. Find the subshell and press **Install**.

Installing does not switch your desktop. In a terminal, use the id from the subshell's page:

```bash
ryostore install subshells <id>
```

## Switch

1. Open Ryoku Settings with `Super + ,`.
2. Go to **Desktop**, then **Subshells**.
3. Press **Use** on the one you want.

![The Subshells page in Ryoku Settings with Kairos in use and a Use button on Orpheus](../images/desktop/subshells.webp)

In a terminal:

```bash
ryoku-shell shells apply <id>
```

`Super + .` opens the settings of the subshell in use.

To take only one part and keep the rest of your desktop, see [Parts, bars and rices](parts.md).

## Your settings

Switching selects the subshell's bar and applies its default preset. Your apps and files stay as they are.

A preset can also change your window style, fonts, light or dark mode, colour scheme and wallpaper. Ryoku keeps your own look first, and **Restore my previous look** on the **Subshells** page puts it back.

Some subshells also colour your terminals, GTK and Qt apps, folder icons and window borders while you use them. When you switch away, these return to the desktop's colours.

## Go back to Orpheus

Press **Use** on Orpheus on the **Subshells** page, or run:

```bash
ryoku-shell shells apply orpheus
```

## Remove one

Remove it in Ryostore, under **Library**, or run:

```bash
ryostore remove subshells <id>
```

Parts you chose from other subshells stay.

## When one fails

1. Open Settings with `Super + ,`. It opens even when the shell has stopped answering.
2. Switch to Orpheus.
3. Restart the shell:

```bash
ryoku-shell reload
```

If the desktop is still wrong, run [`ryoku doctor`](../keep/doctor.md). For a fault in the subshell itself, open its README from its page and report it there.
