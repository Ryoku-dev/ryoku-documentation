---
title: Lock screen, idle and sleep
description: Lock the computer, set when it dims, locks and sleeps, choose what the lid does and unlock with a finger.
---

The lock screen covers your work until you unlock it. The sign-in screen at startup wears the same design.

## Lock it

- Press `Super + L`.
- Open [quick settings](quick-settings.md) and use the power buttons.
- In a script, run `ryoku-shell lock`, or `ryoku-shell suspend` to lock and sleep.

To unlock, type your password and press `Enter`.

## When you step away

On a laptop, Ryoku dims the screen, locks, turns the screen off and then sleeps after a while without use.

| After | On battery | Plugged in |
|---|---|---|
| Dim the screen | 2 minutes | 5 minutes |
| Lock | 5 minutes | 10 minutes |
| Screen off | 5 minutes 30 seconds | 11 minutes |
| Sleep | 15 minutes | 30 minutes |

To change the times, open Ryoku Settings, then **System**, then **Power & battery**. **Act when idle** turns all of it off. A time of 0, shown as **Never**, turns that step off.

A computer without a battery does none of this until you turn on **Use on a computer without a battery**.

**Keep awake** in [quick settings](quick-settings.md) stops the computer from going to sleep while it is on.

## Closing the lid

Closing a laptop's lid locks it and puts it to sleep. With an external screen connected and the charger in, it keeps running on the external screen.

**Keep running with the lid closed**, under **Lid** on the same page, makes it lock and stay awake instead. It does this only when plugged in, unless you turn off **Only when plugged in** under the extra options.

> **Careful** A closed laptop that keeps running on battery can overheat in a bag.

## Choose how it looks

In Ryoku Settings, open **Appearance**, then **Lock screen**. You can try a design there before you keep it. [Subshells](../subshells/index.md) can bring their own designs.

If a password prompt gets stuck waiting, turn on **Retry a waiting password prompt**.

## Fingerprint, security key and face

In Ryoku Settings, open **Accounts**, then **Sign-in & security**. Add your fingerprints or security key there, and choose where each is used: at sign-in, on the lock screen, or for `sudo`, the command that runs things as the administrator.

**Unlock with your face** is on the **Lock screen** page. It needs an infrared camera set up with Howdy or FaceLock, and is less secure than a password.
