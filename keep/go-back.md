---
title: "Go back"
description: "Return to an earlier Ryoku version or a snapshot when an update goes wrong."
---

## Go back to an earlier version

```bash
ryoku rollback
```

This lists the releases you can return to, and snapshots where your system has them.

```bash
ryoku rollback --to <version>
```

This moves Ryoku to that version. It does not move the Linux system or the kernel. To follow new releases again, run `ryoku track stable`.

## Snapshots

A snapshot is a saved copy of the whole system. Arch, CachyOS and Void installs from the ISO use them. Other installs can use them if their disk is set up for it. `ryoku snapshots` lists them.

On Arch, CachyOS and Void:

1. Restart and choose **Ryoku Linux**, then **Snapshots**, in the boot menu.
2. Start the snapshot you want.
3. Run `sudo limine-snapper-restore`.
4. Restart.

On Fedora:

1. Restart and hold `Shift` or press `Esc` to show the boot menu.
2. Choose **Ryoku snapshots** and pick one.
3. To keep it, run `sudo ryoku boot-menu restore`, then restart.

A Fedora snapshot forgets its changes, including in your home folder, unless you restore it.

## It goes back by itself

If the desktop does not come up twice after an update to a new release, Ryoku moves back to the previous version by itself. It then stays on that version. Run `ryoku track stable` when the release is fixed, or `ryoku track unstable` if you were on that track.

## When the desktop will not start

Switch to a text console with `Ctrl + Alt + F3`, log in and try `ryoku doctor`, then `ryoku rollback`.

> **Careful** `ryoku recovery` is the last resort, for Arch and CachyOS. It builds the current release again, clears your Ryoku settings and overwrites your configs. It asks first.

```bash
ryoku recovery
```
