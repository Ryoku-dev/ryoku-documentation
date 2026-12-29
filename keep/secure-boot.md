---
title: "Secure Boot"
description: "Turn Secure Boot on for an installed Arch or CachyOS system."
---

The installer stick needs Secure Boot off. An installed Arch or CachyOS system can start with it on afterwards. Void, Fedora, NixOS and installs that share another system's boot partition are not covered.

Ryoku makes keys on your computer and adds them beside Microsoft's, so Windows and graphics cards keep working.

> **Careful** If Windows uses BitLocker, suspend it and save the recovery key first.

## Turn it on

1. Run `systemctl reboot --firmware-setup`.
2. Clear the Secure Boot keys. This is often called Setup Mode. Do not pick "restore factory keys".
3. Start Ryoku and run `ryoku secureboot enable`.
4. Restart and switch Secure Boot on in the firmware.
5. Check with `ryoku secureboot status`.

The installer can prepare this for you on a whole-disk install, with **Prepare Secure Boot**.

## If Ryoku does not start

Turn Secure Boot off in the firmware. In your computer's boot menu pick the disk itself, not **Ryoku**.

## Turn it off

Turn Secure Boot off in the firmware, then run `ryoku secureboot disable`.

## Checksum mismatch for config file

The boot menu changed without being sealed again. Turn Secure Boot off, pick the disk itself in your computer's boot menu, and run:

```bash
ryoku secureboot seal
```

If you did not change anything yourself, look at `/boot/limine.conf` before you seal it.

## Limits

- Snapshots taken before you turned it on start only with Secure Boot off.
- Without disk encryption, someone holding the disk can copy the signing key.
