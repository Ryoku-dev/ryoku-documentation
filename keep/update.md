---
title: "Update"
description: "Update Ryoku, and the Linux system under it."
---

```bash
ryoku update
```

This updates Ryoku. Where your system supports snapshots, it takes one first. It also runs a health check. You can do the same in **Settings** under **Updates**.

```bash
ryoku update --system
```

This updates Ryoku and the Linux system underneath, including the kernel.

`ryoku status` shows your version and what is waiting. What each version brings is in the [release notes](https://github.com/Ryoku-dev/ryoku/releases).

## If a build is not ready

If a new release is still being built, the update stops and says so. Run `ryoku update --wait` to wait for it, or try later.

## See what happened

The full output is in `~/.local/state/ryoku/update-log.txt`. To watch it live, run `ryoku update -v`.

## NixOS

The same `ryoku update` moves your flake to the newest version and builds it. See [NixOS](../start/nixos.md).

## Other commands

Commands like `sudo pacman -Syu`, `sudo xbps-install -Syu` or `sudo dnf upgrade --refresh` are fine for the base system. But they can also install a newer Ryoku, and then only part of the update happens. The health check does not run, and your desktop can look reset.

Use `ryoku update --system` instead.

If you already ran one and it brought a new Ryoku, run `ryoku update` as your own user before you change any settings.

## After an update

Your own changes in the user files are kept. Ryoku's own files are replaced. See [Your own config](../settings/files.md). If the new version causes trouble, [go back](go-back.md).
