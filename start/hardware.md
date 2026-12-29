---
title: "Hardware and Windows"
description: "What Ryoku needs, installing beside Windows, and common hardware trouble."
---

## What you need

| | At least | Better |
|---|---|---|
| Processor | 64-bit x86_64, two cores | Four cores or more |
| Memory | 4 GB | 8 GB, or 16 GB for programming |
| Disk | More than 32 GB | 64 GB or more, on an SSD |
| Graphics | Any card with working OpenGL or Vulkan | A recent one |

See [From ISO](iso.md) for NixOS, which needs more.

## Beside Windows

You need UEFI, a GPT disk and free space: 22 GB plus the size of your swap. The default swap is 16 GB, so plan for about 38 GB. On CachyOS there is no swap by default. The installer makes its own 2 GB boot partition and leaves Windows where it is.

In Windows, before you install:

1. Back up your files.
2. Turn off **Fast Startup** and shut down fully. The installer refuses to go on while Windows is hibernated.
3. If the disk uses BitLocker, suspend it and keep the recovery key at hand.
4. Shrink the Windows partition in **Disk Management** to make free space.

Then boot the stick and choose **Alongside** on the **Disk** page. The text installer can also shrink a partition for you, but doing it in Windows is safer.

Windows is added to the Ryoku boot menu when the installer finds its boot file. If it loops back to the menu, pick **Windows Boot Manager** in your computer's own boot menu (often F12, F9 or Esc).

A big Windows update can put Windows first again. Change the order back in the firmware settings.

## Secure Boot

Turn Secure Boot off in the firmware settings before you install. To turn it on again later, see [Secure Boot](../keep/secure-boot.md).

## The installer sees no disk

Many Intel laptops hide the disk behind a firmware setting called VMD or RST. If this computer only runs Linux, switch the storage mode to AHCI. If it also runs Windows, do not switch it, because Windows may stop starting.

## NVIDIA

The installer picks the driver: NVIDIA's open modules on GTX 16 and RTX cards, the older ones before that. Fedora stays on the free nouveau driver.

If the screen is black or garbled from the stick, pick the **safe graphics** boot entry.

## Wi-Fi

Broadcom cards are handled by the installer. If only 2.4 GHz networks appear after installing, run:

```bash
ryoku doctor
```

It sets the Wi-Fi country from your language settings.

## Other trouble at install

- A wrong clock makes downloads fail with certificate errors. Set the date and time in the firmware settings.
- If the computer starts something else after installing, your firmware may have ignored the new boot entry. Move **Ryoku** or **Limine** to the top in the firmware settings.
