---
title: "Files and folders"
description: "Where Ryoku keeps its files, and which ones an update replaces."
---

`~` is your home folder.

## Yours

Updates leave these alone.

| Folder or file | What is in it |
| --- | --- |
| `~/.config/ryoku/` | Your Ryoku settings |
| `~/.config/ryoku/user_edits/` | Your own versions of config files. A file here wins over Ryoku's |
| `~/.config/ryoku/rices/` | Your rices and the ones from Ryostore |
| `~/.config/hypr/user.lua` | Your own Hyprland rules and shortcuts |
| `~/.config/kitty/user.conf` | Your own settings for the kitty terminal |

## Replaced at an update

Ryoku's config files are kept in `/usr/share/ryoku/config` and copied into `~/.config` again at each update. Do not edit them there. At the next update a changed file is moved to `~/.config/ryoku/user_edits` and wins over Ryoku's from then on, so you no longer get Ryoku's changes to it. A change in `~/.config/quickshell` is lost. Use one of the places above instead, see [Your own config](../settings/files.md).

To drop your own version of a file and take Ryoku's:

```bash
ryoku reset <file>
```

## State, cache and logs

| Folder or file | What is in it |
| --- | --- |
| `~/.local/state/ryoku/` | What Ryoku remembers between restarts, such as which subshell parts are in use |
| `~/.cache/ryoku/` | Downloads and previews that can be fetched again, including Ryostore's |
| `~/.local/state/ryoku/surfaces/shell.log` | The shell's log |

The service's messages are in the system journal:

```bash
journalctl --user -u ryoku-shell
```
