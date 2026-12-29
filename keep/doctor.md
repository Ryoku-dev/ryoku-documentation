---
title: "Doctor"
description: "Check your system, repair what can be repaired and make a report."
---

```bash
ryoku doctor
```

It checks your system and repairs what it safely can. It checks each repair again. What it cannot fix, it tells you about. `ryoku update` runs it too.

It looks at things such as the desktop services, portals, sound, keyboard layout, the lock screen, login screen, graphics drivers, Wi-Fi country, disk health and whether your subshell is installed.

You can also use it in **Settings** under **System check**.

## Only look

```bash
ryoku doctor --check
```

This changes nothing and lists every check, including the ones that are fine. To run one check, use `ryoku doctor --only <id>`.

## Ask for help with what is left

- `ryoku doctor --ask` opens a chat with Doctor, the repair bot in [Ryoni](../apps/ryoni.md). Ryoni must be installed. It asks before it repairs anything.
- `ryoku doctor --explain` sends a report to an AI service and prints its advice. It changes nothing. It only works if you have set your own key.

## Make a report

```bash
ryoku debug
```

It prints your system state and recent errors. `ryoku doctor --report` writes the same kind of report to a file. Passwords and keys are left out, but read it before you post it.
