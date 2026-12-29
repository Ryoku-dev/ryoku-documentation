---
title: "NixOS"
description: "Ryoku on NixOS is a separate port with its own instructions."
---

The NixOS version of Ryoku is [Ryoku on NixOS](https://github.com/Ryoku-dev/Ryoku-on-NixOS), maintained by aethctl and feelyourwarmth. Follow its README to add Ryoku to a NixOS system. Do not run the one-line installer from [Existing system](existing-system.md).

For a fresh install, the NixOS choice is also on [the ISOs](iso.md). It erases the whole disk.

## Updates

Your system follows one branch of the port through the flake in `/etc/nixos`: `main` for stable, `unstable-dev` for unstable.

```bash
ryoku update
```

It moves that flake input, builds the new system and switches to it. If a step fails, it goes back to what you had.

New releases reach NixOS after a port maintainer has merged them, so they can arrive a little later than on other editions.
