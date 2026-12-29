---
title: "Your own config"
description: "Put your own settings where an update leaves them alone, and go back to Ryoku's."
---

Try Settings first. For what it cannot do, write your own config.

> **Careful** Do not edit Ryoku's own files in `~/.config` directly. At the next update a changed file is moved to `~/.config/ryoku/user_edits`, where it wins over Ryoku's from then on. A change in `~/.config/quickshell` is lost.

## Your file for your compositor

Ryoku reads this file last, so what you write there wins. It is created once and updates never touch it.

| Compositor | File |
| --- | --- |
| Hyprland | `~/.config/hypr/user.lua` |
| niri | `~/.config/niri/user.kdl` |
| Umbriel | `~/.config/umbriel/user.toml` |

Each example opens the terminal `kitty` with `Super + Shift + T`.

Hyprland:

```lua
hl.bind("SUPER + SHIFT + T", hl.dsp.exec_cmd("kitty"))
```

niri:

```kdl
binds {
    Mod+Shift+T { spawn "kitty"; }
}
```

Umbriel:

```toml
[keybinds]
"Mod+Shift+T" = "spawn:kitty"
```

Other files that are yours include `~/.config/kitty/user.conf` and `~/.config/fish/user.fish`.

## Replace a whole Ryoku file

Copy the file to the same path under `~/.config/ryoku/user_edits` and edit it there. For example:

```bash
mkdir -p ~/.config/ryoku/user_edits/hypr/modules
cp ~/.config/hypr/modules/binds.lua ~/.config/ryoku/user_edits/hypr/modules/
```

Your copy now wins at each update, so you do not get Ryoku's later changes to that file.

## Go back to Ryoku's

```bash
ryoku reset hypr/modules/binds.lua
```

Without a file, `ryoku reset` asks and then drops every file under `user_edits`. It does not change your Settings or your `user.lua`, `user.kdl` or `user.toml`.

See [Files and folders](../reference/files.md) for where Ryoku keeps everything.
