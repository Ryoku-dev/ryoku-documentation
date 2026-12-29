---
title: "Uninstall"
description: "Remove Ryoku from a system you added it to, and get your old settings back."
---

This is for Arch, CachyOS, Void and Fedora where you added Ryoku to an [existing system](existing-system.md).

> **Careful** It also deletes your Ryoku card and its designs. Copy anything you want to keep first.

Run it as your normal user, in a terminal outside the Ryoku desktop if you can:

```bash
curl -fsSL https://raw.githubusercontent.com/Ryoku-dev/ryoku/main/ryoku-shell-installer/install.sh | bash -s -- --uninstall
```

It asks before each step:

1. Remove the Ryoku packages.
2. Remove Ryoku's package repository.
3. Run your `restore.sh` backups, newest first. They put your old settings, services and login screen back. If you say no to one, the older ones are skipped too.

Packages such as SDDM and PipeWire stay installed, because you may have had them before.

Add `--dry-run` after `--uninstall` to see the commands without running them.

## Installed from the ISO

There is no old desktop to go back to, and no backup. If you want another system, install it over Ryoku.

## NixOS

This command is not for NixOS. See [Ryoku on NixOS](https://github.com/Ryoku-dev/Ryoku-on-NixOS).
