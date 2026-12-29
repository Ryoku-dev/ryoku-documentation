---
title: "Stable and unstable"
description: "Follow stable releases, try unstable, or stay on one version."
---

There are two tracks. **Stable** follows named releases. **Unstable** has the newest work before it is released, so things can break.

`ryoku channel` shows which one you are on.

## Try unstable

```bash
ryoku track unstable
```

This downloads the source and builds Ryoku on your computer, in `~/ryoku-arch`. The first build takes a while. After that, `ryoku update` moves to the newest version that passed the tests.

> **Careful** Do not keep your own changes in `~/ryoku-arch`. `ryoku update` resets that folder.

## Go back to stable

```bash
ryoku track stable
```

This returns you to the signed stable packages. Ryoku's apps go back to their stable versions too. An app you turned off stays as it is.

## Stay on one version

```bash
ryoku track <version>
```

Use a release tag from `ryoku rollback`. Your computer then stays on that version until you run `ryoku track stable` again.

## NixOS

There are no two tracks on NixOS. The port has one rolling branch, taken from Ryoku's unstable version after its tests. `ryoku track stable` and `ryoku track unstable` both only run the update there. See [NixOS](../start/nixos.md).
