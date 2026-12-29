---
title: Clipboard history
description: Find, star and copy again what you copied before, including pictures and files.
---

The clipboard history keeps what you copy, so you can get an earlier copy back.

![The clipboard history with a copied link chosen on the left and buttons to copy, open, star or delete it on the right](../images/desktop/clipboard.webp)

## Open it

- Press `Super + V`.
- In Ryoku Settings, open **Desktop**, then **Clipboard**, and press **Open**.
- In a script, run `ryoku-shell clipboard`.

## Use it

The newest copy is at the top. Type to search. Choose an entry and press `Enter`: it goes back on the clipboard, and you paste it where you want it.

The entry you select is shown beside the list, with its type, size and the time you copied it. Links, colours, commands, code, files and pictures are each shown as what they are.

| Keys | What they do |
|---|---|
| `Up`, `Down` | Move through the list |
| `Enter` | Copy the entry again |
| `Ctrl + 1` to `Ctrl + 9` | Copy the entry at that place in the list |
| `Ctrl + Enter` | Open a link in the browser |
| `Tab` | Switch between **Recent** and **Starred** |
| `Ctrl + S` | Star an entry, or remove the star |
| `Delete` | Delete the entry |
| `Ctrl + Z` | Undo a delete or a clear, straight afterwards |
| `Ctrl + K` | List all actions |
| `Esc` | Clear the search, then close |

## What is kept

- The history holds up to 100 entries. When it is full, the oldest one goes.
- A single copy over 10 MB is not kept.
- Starred entries stay when you clear the history. Together they can take up to 100 MB.
- A copy that a password manager marks as secret is not kept.

## Find pictures by their text

Ryoku can read the words in pictures you copy, such as screenshots, so a search finds them. It is off at first. Turn it on in Ryoku Settings under **Desktop**, **Clipboard**, with **Find pictures by the text in them**. Each picture takes about 100 MB of memory for a second or two.

You can then also choose **Copy the text in it** for such a picture.

## Clear it

In Ryoku Settings, open **Desktop**, then **Clipboard**.

- **Clear history now** removes everything you have not starred.
- **Clear every week** does the same once a week.
