---
title: "Sound"
description: "Choose where sound plays, set desktop and key sounds, and recover audio that stopped."
---

## Outputs and inputs

In the bar's audio panel you choose the output device and the microphone, set their volume and set the volume of each app. [Quick settings](../desktop/quick-settings.md) has a volume slider too.

## Sound stopped

Press `Super + Shift + A` to restart the sound system. If there is still no sound, run `ryoku doctor`.

## Desktop sounds

Open Settings, **Desktop**, **Sounds**. **Desktop sounds** turns all of Ryoku's own sounds on or off: notifications, charger and battery, screenshots, volume ticks and voice typing. Apps and music are not affected.

Each sound has its own switch. You can listen to it and choose your own file. USB connect and remove sounds start switched off.

**Volume key step** sets how far each press of the volume keys moves the volume.

## Key sounds

The same page can play a switch sound on every key press.

1. Under **Key sounds**, turn on **Play a sound on every key press**.
2. Pick a **Sound profile** and set the volume.

**Key release sound** adds a softer sound when you let go. **Find more sound profiles** and **Your sound profiles** add more packs.

## Equaliser

There is a ten-band equaliser on the current output, run from a terminal:

```bash
ryoku-eq preset Bass
```

The presets are `Flat`, `Bass`, `Treble`, `Vocal`, `Pop`, `Rock`, `Jazz` and `Classic`. `ryoku-eq on` and `ryoku-eq off` switch it.
