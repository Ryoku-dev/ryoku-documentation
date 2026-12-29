# How the docs are written

The pages are plain Markdown. `nav.json` is the list of pages, their order and their short names.
docs.ryoku.dev is made from this repository.

## Truth

- The docs describe the newest **stable** release (`release` in `nav.json`). Look at the code of that
  release, not at an old page, a README or your memory.
- Something that only works on the unstable track gets one paragraph of this form, right where it
  belongs, and nothing else marks it:

  `> **Unstable** Ryofiles can open a file in another app from the right-click menu.`

  At a stable release, search for `**Unstable**`, check each one and turn it into normal text.
- What you cannot check, leave out. Never guess a key, a path, a button name or a default.
- Use the exact words on the button or the menu, in **bold**. Keys look like `Super + K`, commands and paths like `ryoku update`.

## Words

- For somebody who is new to Linux. Short sentences, plain words, British spelling.
- Say what the person does and what happens. Start with the thing they came for.
- No slogans, no "powerful", "seamless", "simply", "just" or "easily", no "whether you are", no
  closing summary, no exclamation marks, no long dashes. Do not praise Ryoku.
- One idea in a paragraph, at most three or four sentences. Steps are a numbered list. A table only for
  real rows and columns.
- Short headings, as people would search for them: "Go back", not "Understanding the rollback process".
- A page has something to say or it does not exist. Join two thin pages.

## Form

- Each page starts with `title` and `description` (one sentence, at most 120 letters) between `---` lines.
  No `#` heading in the text; `##` for sections, `###` inside them.
- Link to other pages by their file: `[Go back](../keep/go-back.md)`. Links to a section: `go-back.md#snapshots`.
- Notes are quotes that start with one bold word: `> **Note**`, `> **Careful**` (something can be lost or
  broken) or `> **Unstable**`.
- Code blocks name their language: `bash`, `toml`, `json`, `qml`. One command in a block when people
  run one at a time. No `$` in front.
- Pictures live in `images/`, are WebP, at most 1600 wide, and have a text that says what is seen.
- No HTML.
- A moved or removed page gets a line in `redirects.json`.

## Made by the script

`python3 tools/make.py` writes the pages and parts of pages that come from the code: the keys, the
commands, every setting, the subshells. They carry `made: true` at the top or stand between
`<!-- made: name -->` and `<!-- /made -->`. Do not edit them by hand. `python3 tools/check.py` looks for
broken links, missing pages and pages that are out of date.
