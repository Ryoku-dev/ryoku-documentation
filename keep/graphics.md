---
title: "Graphics cards"
description: "Laptops with two graphics cards, NVIDIA drivers and black screens."
---

The installer picks the driver: AMD and Intel use the free drivers. NVIDIA uses its open modules on GTX 16 and RTX cards and older drivers before that. Fedora stays on the free nouveau driver.

## Two graphics cards

On a laptop, the built-in graphics draws the desktop by default to save battery. In **Settings**, **Graphics**, **Graphics mode** offers:

- **Hybrid**: the built-in card draws the desktop and the large one is used when needed.
- **Performance**: the large card draws the desktop. The built-in screen must be wired to it, or a monitor plugged into it when you log in. With only the monitor, the built-in screen can stay dark.
- **Passthrough**: the large card is kept for a virtual machine.

A change takes effect after you log out.

## Screen wiring

Some laptops can wire the built-in screen to either card. **Display wired to** changes it. It takes effect after a restart. Wired to the large card, that card can never sleep and the battery drains faster.

## Black screen with NVIDIA

Start with `nomodeset` once, then run `ryoku doctor`. See [Common problems](problems.md#black-screen-after-login).

## Games close or stay black on Intel and NVIDIA laptops

Set the game's Steam launch options to run it inside gamescope, with your screen size:

```bash
gamescope -W 1920 -H 1080 -w 1920 -h 1080 -f -- %command%
```
