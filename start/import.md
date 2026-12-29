---
title: "Bring your setup"
description: "Import your Hyprland or niri settings, and settings for kitty, fish and fastfetch."
---

Ryoku can read an old configuration and carry it over. It shows you the changes first, and you can undo them.

It reads **Hyprland** and **niri** setups. It does not read GNOME or KDE settings.

## Import

1. Open **Settings**, then **Backup & import**.
2. Pick where your old files are: choose a folder, drop it on the page, or give a Git repository address.
3. Look at what was found. Turn off the parts you do not want.
4. If your shortcuts clash with Ryoku's, choose which one wins.
5. Check the list of changes, then apply.

Reading niri files needs niri to be installed.

## What it reads

- **Hyprland and niri**: shortcuts, window rules, input, appearance, startup programs and similar. Lines Ryoku cannot translate are kept in your own config file and listed for you.
- **kitty**, **fish** and **fastfetch**: added on top of Ryoku's own settings for these.
- **Other config folders**: chosen from the start, so untick the ones you do not want. The files of each are joined into one `user.conf` in that app's folder.

## Undo

Press **Undo the import** on the same page, or run:

```bash
ryoku import --undo
```

Every file it touches is saved first in `~/.config/ryoku/import-backups/`.

To move a Ryoku setup to another computer, use **Export** on the same page.
