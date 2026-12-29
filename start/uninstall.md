---
title: "Uninstall"
description: "Remove Ryoku from a system you added it to, and get your old settings back."
---

This is for Arch, CachyOS, Void and Fedora where you added Ryoku to an [existing system](existing-system.md).

> **Careful** Your Ryoku card and its designs are deleted as soon as the command starts, before the first question. Export a design you want to keep first.

Run it as your normal user, in a terminal outside the Ryoku desktop if you can:

```bash
curl -fsSL https://raw.githubusercontent.com/Ryoku-dev/ryoku/main/ryoku-shell-installer/install.sh | bash -s -- --uninstall
```

After that it asks before each step:

1. Remove the Ryoku packages.
2. Remove Ryoku's package repository.
3. Run your `restore.sh` backups, newest first. They put the settings, services and login screen that were backed up in place again. A few changes stay, such as Ryoku's colours in other apps. What stood in their place until then is kept in a `replaced-` folder beside each backup. If you say no to one, the older ones are skipped too. See [Backup and restore](existing-system.md#backup-and-restore).

Packages such as SDDM and PipeWire stay installed, because you may have had them before.

Add `--dry-run` after `--uninstall` to see the commands without running them.

## Installed from the ISO

There is no old desktop to go back to, and no backup. If you want another system, install it over Ryoku.

## NixOS

This command is not for NixOS. See [Ryoku on NixOS](https://github.com/Ryoku-dev/Ryoku-on-NixOS).
