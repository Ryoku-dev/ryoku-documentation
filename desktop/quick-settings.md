---
title: "Quick settings and notifications"
description: "Wi-Fi, Bluetooth, sound, brightness, session buttons, notifications and Do not disturb."
---

## Open quick settings

Press `Super + Escape`. The panel opens at the top right until you move it. In Orpheus you can also click the network and sound icons on the bar for a smaller set of controls.

![The quick settings panel at the right edge, with switches, volume, system readings and session buttons, on a PC without Wi-Fi and Bluetooth](../images/desktop/quick-settings.webp)

The panel has these blocks:

- **Connections and switches**: Wi-Fi, Bluetooth, wired network, VPN, **Night light**, **Keep awake**, **Do not disturb**, **Microphone**, **Game mode** and, while voice typing is on, **Voice control**.
- **Volume and brightness** sliders.
- **Power mode**: saving power, balanced or performance.
- **System status**: processor, temperature, memory, graphics card, network, disk and battery.
- **Session buttons**: lock, sleep, log out, restart and power off. Hold one to use it.

**Now playing**, with the music controls, is off until you turn it on.

A [subshell](../subshells/index.md) can bring its own panel.

## Change the panel

Open Settings with `Super + ,` and go to **Desktop**, then **Quick settings**. You can:

- hide blocks and single buttons, and change their order
- pick another **Quick settings design**
- set the **Position** and the **Edge gap**

**Restore the panel** puts everything back.

For a script, `ryoku-shell quicksettings` opens it.

## Notifications

Messages from apps appear as pop-ups. In Orpheus, click the bell on the bar to read them again. **Clear all** empties the list.

**Do not disturb** keeps pop-ups away. Turn it on in quick settings, in the bell's card, or with a right-click on the bell.

Open Settings and go to **Desktop**, then **Notifications & pop-ups**:

- **Show notifications on**: all displays or the active one
- **Do Not Disturb**, and **Critical alerts break through** to let urgent ones show anyway
- **Notification design**, with **Send a test notification**
- **Pop-up design** for the volume and brightness pop-ups

## Power menu

`ryoku-shell power` opens a full menu with the session buttons. On the bar, Orpheus can also show a **Power** button, which you add on its **Layout** page.
