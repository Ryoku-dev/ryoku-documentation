---
title: "Plugins"
description: "Add widgets made by other people to your desktop, and remove them."
---

A plugin is a small add-on, such as a widget on the bar or a pop-out panel.

> **Careful** A plugin is not sandboxed. It runs inside your shell with your permissions, so it can read and change what you can. Only install plugins you trust.

## Add one

Give the command a git address or a folder that holds a plugin:

```bash
ryoku plugin add <git-url or folder>
```

Ryoku warns you and asks before it copies anything. It then scans the files and refuses the plugin if the scan finds something that blocks it. A clean scan does not prove a plugin is safe.

Add `--bar` to put it on the bar at once.

## Place and change them

Open Settings with `Super + ,` and go to **Apps**, then **Desktop add-ons**. There you can turn a plugin off without removing it, choose where it shows and change its own settings.

## Remove one

Press **Remove** on its page in **Desktop add-ons**, or run:

```bash
ryoku plugin remove <id>
```

To write your own, see [A plugin](../make/plugin.md).
