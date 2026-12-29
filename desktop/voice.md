---
title: Voice
description: Type by speaking, or give the computer commands with your voice.
---

Voice can do two jobs. **Speech to text** writes what you say into the app in front. **Voice control** runs what you say as a command. It is off until you turn it on.

## Set it up

1. In Ryoku Settings, open **Apps**, then **Voice and agents**.
2. Under **Voice**, install the voice typing engine if it is not there.
3. Under **Engine and model**, download a speech model.
4. Turn on **Use your voice**.
5. Choose **Speech to text** or **Voice control** under **Use your voice for**.

**Check the microphone** records three seconds and says whether your voice comes through well.

## Use it

Press `` Super + ` `` and speak. Press it again, or pause, to finish. A small card shows that it is listening. In a script, `ryoku-shell voice` does the same as the key.

While voice typing is on, a **Voice control** switch in [quick settings](quick-settings.md) changes between the two jobs.

## Speech models

| Model | Languages |
|---|---|
| Parakeet 110M | English. Small and quick, a 135 MB download |
| Parakeet 0.6B | English. More accurate |
| Parakeet Ultra | 25 European languages, found by itself |
| GigaAM v4 | Russian and English, a 255 MB download |
| Whisper Large v3 Turbo | About 100 languages |

The model runs on your computer, so your voice is not sent anywhere. If you choose OpenAI, Groq, xAI or ElevenLabs under **Write speech down with**, each recording goes to that company, and you use your own API key.

## Say punctuation

With **Say punctuation** on, words such as "comma", "period" and "new line" write those marks. "Scratch that" removes what you just said.

## Voice control

| Say | For example |
|---|---|
| Apps and windows | "open Firefox", "workspace 3", "close window" |
| Click something | "show numbers", then "click 3" |
| The web | "search for cats", "go to github.com", "go back" |
| Sound and system | "volume 40", "next song", "lock the screen" |
| Words and keys | "type hello there", "paste", "undo" |

For anything else, Ryoku can hand the task to Ryoni, the agent app, with **Ask Ryoni when Ryoku doesn't know a command**. It can also use a model service to match your words to a command, which sends your words to that service. For a click it also gets the app, the window's title and the names of its buttons, and to find something on the screen it gets a picture. **Understand other ways of saying it with** chooses which service, or **Off** so no model is asked this way. Ryoni is available on Arch Linux and CachyOS only.

**Listen for "Hey computer"** lets you start without a key. The microphone then stays open, and a mark at the top left of the screen says so.

## If it does not work

- Check that **Use your voice** is on and that a model is downloaded.
- Run **Check the microphone**, and choose the right one under **Microphone**.
- If it is slow or fails on the graphics card, set **Runs on** to **CPU**.
