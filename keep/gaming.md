---
title: "Gaming and kernels"
description: "Steam, the CachyOS gaming layer, kernels and Easy Anti-Cheat."
---

## Steam

The CachyOS and Void installers ask if you want Steam. On Void it comes with the 32-bit graphics libraries. The default is no.

## Gaming with CachyOS, on Arch

It adds the CachyOS kernel, schedulers, tuning, Steam and Proton. Choose it in the installer, or later in Ryostore as **CachyOS Gaming**. It needs a processor with x86-64-v3 and internet.

The Arch kernel stays in the boot menu. From the installer the CachyOS kernel starts by default. From Ryostore, the Arch kernel stays the default until you pick the other one.

If the CachyOS kernel gives trouble, pick the Arch kernel in the boot menu. The menu remembers your choice.

## Kernels on Void

The online installer can also install the CachyOS kernel on Void. The Void kernel stays in the boot menu.

## Games that freeze on another workspace

Turn on **Game mode** in quick settings before you play. If it still freezes, run the game with `gamescope -f -- %command%`.

## Easy Anti-Cheat mode

Games such as Fortnite need a signed kernel. This mode is for Arch and CachyOS. It needs `linux-cachyos`, Ryoku [Secure Boot](secure-boot.md) turned on, TPM 2.0 and an IOMMU.

> **Careful** This adds CachyOS's certificate to your computer's firmware. The firmware keeps trusting it after you turn the mode off. If Windows uses BitLocker, save the recovery key first.

```bash
ryoku secureboot eac enable
```

Restart. The computer tries the new boot once. If it works, run `ryoku secureboot eac confirm`. If you restart without confirming, the old boot menu comes back. `ryoku secureboot eac disable` turns it off. Hibernation and DKMS drivers do not work in this mode.
