---
title: Screenshots and recording
description: Take and mark up screenshots, record the screen, copy text from a picture and pick a colour.
---

One tool does screenshots and screen recordings. It opens over a frozen picture of the screen with a small bar of choices.

## Open it

| Keys | What they do |
|---|---|
| `Super + Shift + S` or `Print` | Open the capture tool |
| `Shift + Print` | Open it for the whole screen |
| `Super + Shift + C` | Pick a colour from the screen |

On Umbriel, `Shift + Print` opens the same tool as `Print`.

In a script, run `ryoku-cmd-ryoshot`.

## Take a picture

Drag over the part you want. `Space` changes between a region, a window and a whole screen. On niri there is no window choice. `Enter` takes the screen under the pointer.

The bar chooses what happens with what you draw. Press its number to switch.

1. **Shot**: take the picture and mark it up.
2. **Beautify**: put the picture on a background, with padding and a look.
3. **OCR**: copy the text in the region.
4. **Search**: search for the image with Google Lens.
5. **Record**: record the region as video.

You can also wait 1, 3, 5 or 10 seconds before the picture is taken, so you have time to open a menu. `Esc` leaves.

## Mark it up

The toolbar has shapes, arrows, a pen, a highlighter, numbered steps, text, blur, redact, spotlight, zoom and copy text. `?` lists every key.

| Keys | What they do |
|---|---|
| `Enter` | Copy and save |
| `Ctrl + C` | Copy |
| `Ctrl + S` | Save |
| `Ctrl + P` | Pin the picture on the desktop |
| `Ctrl + K` | Send it to a phone paired with KDE Connect |
| `Ctrl + U` | Upload it |
| `Ctrl + Z`, `Ctrl + Shift + Z` | Undo, redo |

> **Careful** **Upload** sends the picture to catbox.moe, a public file site, and copies the link. Anyone with the link can see the picture.

Saved pictures go to the `Screenshots` folder in your Pictures folder.

## Record the screen

Choose **Record** and draw the region. On the bar you can turn on system sound, your microphone, a display of the keys you press, and your webcam.

While it records, a small control stays on screen with pause and stop. You can drag it out of the way.

Recordings go to the `Recordings` folder in your Videos folder.

Without the tool, `ryoku-cmd-record` starts recording the whole screen. Run it again to stop.

```sh
ryoku-cmd-record
```

## Copy text from the screen

Use **OCR**, or search for `OCR Text Grab` in the [launcher](launcher.md). The text goes to the clipboard. It can only read the languages whose text-reading data is installed, and tells you when data is missing.

## Settings

In Ryoku Settings, open **Apps**, then **Screen capture**. There you set the folders, **Copy when saving**, the wait, and for recording the frame rate, quality, size, file type and whether the pointer shows. It also places the key press display.
