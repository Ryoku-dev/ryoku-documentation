---
title: "Settings"
description: "Open Ryoku Settings, find a setting, undo a change and back up your setup."
---

Press `Super + ,` to open Ryoku Settings. `ryoku-shell settings` does the same.

![Ryoku Settings on the Window style page, with the list of pages on the left](../images/settings/index.webp)

## Find a setting

Start typing in **Search settings**. `/`, `Ctrl + K` and `Ctrl + F` put you in that box. `Ctrl + Tab` and `Ctrl + Shift + Tab` step through the pages. `Escape` goes back.

An **Ask** button at the top of Settings opens a question bubble from Oni Helper, so you can ask about a setting in your own words. Nothing is sent until you send it. Searching also offers **Ask Settings** with what you typed.

Oni Helper comes with [Ryoni](../apps/ryoni.md), which is available on Arch Linux and CachyOS only. If Oni Helper is not installed, **Ask** opens its page in Settings instead.

When the answer would change something, a card first lists each setting with its old and new value, and a warning where one is needed. Nothing changes until you press **Change**; **No** leaves it as it is. **Put back** undoes the change. Some settings, such as sign-in, can be shown but not changed this way.

## Undo a change

A small notice after a change has an **Undo** button. `Ctrl + Z` also undoes the newest change on the page you are on. On most pages, if something else has changed the setting since, **Undo** leaves it alone and says so.

## Back up, restore and start over

Open **System**, **Backup & import**.

- **Export your setup** saves your desktop's look and settings to a folder. Your location, language and displays are not in it.
- **Use a saved setup** takes such a folder, yours or someone else's. It holds a file named `rice.json`. Your setup from before is kept, so **Undo** puts it back.
- **Import a configuration** reads another desktop's config from a folder or a git address. See [Bring your setup](../start/import.md).
- **Reset all settings** puts the desktop and window manager settings back to how Ryoku ships them. Your wallpaper, colours, language, displays and files stay.

## Pages

- [Wallpaper and colours](wallpaper.md): pictures, palettes, light and dark, night light.
- [Styles](styles.md): the four looks of the desktop and its apps.
- [Shortcuts](shortcuts.md): change keys and add your own.
- [Displays](displays.md): resolution, scale and arrangement.
- [Sound](sound.md): outputs, desktop sounds and key sounds.
- [Keyboard, mouse, touchpad](devices.md): layouts, pointer and gestures.
- [Wi-Fi, Bluetooth, VPN](network.md): connections.
- [Apps, language and users](system.md): default apps, language, accounts and sign-in.
- [Card and Card Studio](card.md): your system card.
- [Your own config](files.md): changes that updates keep.

[Every setting](../reference/settings.md) lists every row on every page.
