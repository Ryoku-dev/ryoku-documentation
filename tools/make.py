#!/usr/bin/env python3
"""Write the pages that come from the code.

    python3 tools/make.py [--ryoku DIR] [--store DIR] [--store-stable DIR] [--check]

--ryoku         Ryoku-dev/ryoku at main          (default ../ryoku)
--store         Ryoku-dev/ryostore at unstable-dev (default ../ryostore)
--store-stable  Ryoku-dev/ryostore at main       (default ../ryostore-stable)

Needs Python 3.11, node (the Settings schema is JavaScript) and ImageMagick
(only when a picture changed). --check writes nothing and exits 1 with the names
of the files that are out of date. Pictures are compared by the sha256 of their
source, recorded in images/made.json.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORE_URL = "https://github.com/Ryoku-dev/ryostore/tree"
SHIPPED_DIR = "ryoku/shell/quickshell/shell/subshells"
SHIPPED_URL = "https://github.com/Ryoku-dev/ryoku/tree/main/" + SHIPPED_DIR

# Stills used instead of preview.webp, with a crop where part of one must go.
# The reason is why the preview was not used.
PICTURES = {
    "arcane": ("preview.webp", "1920x1035+0+45", "top bar shows a temperature"),
    "dynamic-island": ("screenshots/controls.webp", None, "preview shows almost nothing"),
    "glasspane": ("preview.webp", "1920x1035+0+45", "top bar shows a network address"),
    "caelestia": ("screenshots/performance.webp", None, "preview shows no panel"),
    "gokko": ("screenshots/subshell/widgets.png", None, "preview shows weather and a city"),
    "hakuspace": ("screenshots/hikai-2.webp", None, "preview shows no panel"),
    "imi": ("screenshots/subshell/dashboard.webp", "1920x1010+0+66", "preview shows no panel; the cut part greets a person"),
    "internet-angel": ("screenshots/control-panel.webp", "1920x1010+0+0", "preview and taskbar show window titles"),
    "iris": ("screenshots/subshell/launcher.png", None, "preview shows city clocks"),
    "minflair": ("screenshots/convex.webp", None, "preview shows little"),
    "pill-launcher": ("screenshots/all.webp", None, "preview shows file names"),
    "python": ("screenshots/subshell/launcher.png", None, "preview shows no panel"),
    "sparkfrost": ("screenshots/launcher.webp", None, "preview shows a note with a name"),
    "tansu": ("screenshots/subshell/desktop.webp", None, "preview shows a user and PC name"),
    "valentines": ("screenshots/synth-launcher.webp", None, "preview shows a user name and a camera film"),
}

# id: what the upstream project calls itself
UPSTREAM = {
    "caelestia": "the Caelestia shell",
    "chroma": "Chroma Shell",
    "dynamic-island": "quickshell-DynamicIsland",
    "end-4-pc": "end-4-PC",
    "gokko": "MacShell",
    "hakuspace": "HakuSpace",
    "ii-p3drovfx": "ii-p3drovfx",
    "imi": "ii-p3drovfx",
    "iris": "iNiR",
    "lumania": "Lumania Shell",
    "minflair": "Minflair",
    "nomarchy": "Omarchy",
    "oxta": "Ambxst",
    "python": "Serpantinum",
    "qsbar": "Quickshell Rise",
    "ricelin": "Ricelin",
    "tansu": "SekaiPop",
}

# the Store's own text, replaced where it is too long or breaks the writing rules
TEXT = {
    "netscope": {
        "summary": "Desktop widgets for solved puzzle counts and network speed.",
        "description": "Desktop widgets that show information on your wallpaper, such as LeetCode solved counts and download and upload speed.",
    },
}

KINDS = {
    "bar": "A bar",
    "dock": "A dock",
    "launcher": "An app launcher",
    "overview": "A window and workspace overview",
    "clipboard": "A clipboard history",
    "sidebar": "A side panel or control centre",
    "osd": "Volume and brightness pop-ups",
    "notification": "Notification cards",
    "cheatsheet": "A shortcuts sheet",
    "powerMenu": "A power menu",
    "wallpaperPicker": "A wallpaper picker",
    "polkit": "A password prompt",
    "recording": "A recording card",
    "lockscreen": "A lock screen",
    "settings": "Its own settings",
}


def front(fields):
    out = ["---"]
    for key, value in fields:
        if value is True:
            out.append(f"{key}: true")
        else:
            out.append(f"{key}: {json.dumps(value, ensure_ascii=False)}")
    return "\n".join(out + ["---", ""])


def without_service(text):
    """Settings names the service behind Ember in one row. The docs do not: tools/check.py stops it."""
    text = re.sub(r"(Ryoku Ember) runs [^.;]+? as part of your plan", r"\1 does this for you as part of your plan", str(text or ""))
    return text.replace("Ryoku Ember or, with your own key, to ", "Ryoku Ember. With your own key it goes to ")


def cell(text):
    return str(text or "").replace("\u2013", "-").replace("\u2014", ",").replace("|", "\\|").replace("\n", " ").replace("<", "&lt;").strip()


def people(names):
    names = list(names)
    if len(names) < 2:
        return "".join(names)
    if any(" and " in n for n in names):
        return ", with ".join(names)
    return ", ".join(names[:-1]) + " and " + names[-1]


def replace_block(text, name, body):
    pattern = re.compile(rf"(<!-- made: {name} -->\n).*?(<!-- /made -->)", re.S)
    new, count = pattern.subn(lambda m: m[1] + body + m[2], text)
    if count != 1:
        sys.exit(f"make.py: no single made block '{name}'")
    return new


# ---- keys ----

KEY_NAMES = {
    "SUPER": "Super", "SHIFT": "Shift", "CTRL": "Ctrl", "ALT": "Alt",
    "Return": "Enter", "Escape": "Esc", "Prior": "Page Up", "Next": "Page Down",
    "grave": "`", "comma": ",", "period": ".", "minus": "-", "equal": "=",
    "bracketleft": "[", "bracketright": "]",
    "mouse:272": "left mouse button", "mouse:273": "right mouse button",
    "mouse_up": "mouse wheel up", "mouse_down": "mouse wheel down",
    "Print": "Print Screen",
    "XF86AudioRaiseVolume": "Volume up key", "XF86AudioLowerVolume": "Volume down key",
    "XF86AudioMute": "Mute key", "XF86AudioMicMute": "Microphone mute key",
    "XF86AudioPlay": "Play key", "XF86AudioPause": "Pause key",
    "XF86AudioNext": "Next track key", "XF86AudioPrev": "Previous track key",
    "XF86MonBrightnessUp": "Brightness up key", "XF86MonBrightnessDown": "Brightness down key",
    "XF86TouchpadToggle": "Touchpad key", "XF86TouchpadOn": "Touchpad on key",
    "XF86TouchpadOff": "Touchpad off key",
    "{n}": "1 to 0", "KP_{n}": "number pad 1 to 0",
}


def keys_of(chord):
    return " + ".join(KEY_NAMES.get(k, k) for k in chord.split(" + "))


def binds(ryoku):
    wm = ryoku / "ryoku/wm"
    source = (wm / "binds.go").read_text()
    table = source[source.index("var catalogue = "):source.index("func ShippedBinds")]
    rows = []
    for line in table.splitlines():
        if not line.strip().startswith("{ID:"):
            continue
        rows.append(dict(re.findall(r'(\w+): "((?:[^"\\]|\\.)*)"', line)))
    return rows


# what Umbriel does with a shortcut that is not in Ryoku's own table, or differs from it
UMBRIEL = [
    ("Mod+Alt+Escape", "session-quit", "Ends the session and signs you out. Save your work first"),
    ("Mod+R", "window-cycle-primary-extent", "Steps the window through its preset widths"),
    ("Mod+Shift+L", "workspace-set-layout toggle scrolling dwindle master stacking", "Switches the workspace to the next layout"),
    ("Mod+Alt+Tab", "scratchpad-focus-next", "Goes to the next window in the scratchpad"),
    ("Shift+Print", "spawn ryoku-shell screenshot", "Opens the screenshot tool"),
]


def keys_page(ryoku):
    rows = binds(ryoku)
    hypr = (ryoku / "ryoku/wm/hyprland/legend.go").read_text()
    block = re.search(r"var hyprUnhonored = map\[string\]string\{(.*?)\n\}", hypr, re.S)[1]
    missing = {"Hyprland": dict(re.findall(r'"([\w.]+)":\s+"([^"]*)"', block))}
    niri = (ryoku / "ryoku/wm/niri/config_binds.go").read_text()
    missing["niri"] = dict(re.findall(r'^\s*"([\w.]+)":\s+\{reason: "([^"]*)"', niri, re.M))
    renamed = dict(re.findall(r'^\s*"([\w.]+)":\s+\{action: [^\n]*?label: "([^"]*)"', niri, re.M))
    if not rows or not all(missing.values()):
        sys.exit("make.py: could not read the shortcuts")
    out = [front([("title", "Keys"), ("description", "Every shortcut Ryoku ships, by what it is for."), ("made", True)]),
           "\nThese are the shortcuts as Ryoku ships them. `Super` is the key with the Windows logo. "
           "Change them in **Settings**, **Windows**, **Keyboard shortcuts**.\n\n"
           "`Super + K`, then **Keys**, shows the shortcuts that work on your computer, with your own changes. "
           "The notes in the tables are about Hyprland and niri. The end of this page has what is different on Umbriel.\n"]
    category = None
    for row in rows:
        if row["Category"] != category:
            category = row["Category"]
            out.append(f"\n## {category}\n\n| Keys | What it does |\n| --- | --- |\n")
        text = [row["Label"]]
        if row.get("Hint"):
            # Orpheus has no window of its own for Super + ., and the page that opens does not close again
            text.append(row["Hint"].removesuffix("; press again to close"))
        if row["ID"] in renamed:
            text.append(f"On niri: {renamed[row['ID']]}")
        for name, reasons in missing.items():
            if row["ID"] in reasons:
                text.append(f"Not on {name}: {reasons[row['ID']].rstrip('.')}")
        out.append(f"| `{keys_of(row['Chord'])}` | {cell('. '.join(t.rstrip('.') for t in text))} |\n")
    shipped = tomllib.loads((ryoku / "ryoku/wm/umbriel/binds.toml").read_text())["keybinds"]
    out.append("\n## On Umbriel\n\n| Keys | What it does |\n| --- | --- |\n")
    for chord, action, text in UMBRIEL:
        now = shipped.get(chord)
        now = now["action"] if isinstance(now, dict) else now
        if now != action:
            sys.exit(f"make.py: on Umbriel {chord} is {now} now, not {action}")
        out.append(f"| `{keys_of(chord.replace('Mod', 'Super').replace('+', ' + '))}` | {text} |\n")
    return "".join(out)


# ---- settings ----

NODE = r"""
const fs = require("fs"), vm = require("vm"), dir = process.argv[1];
const load = f => {
  const c = {};
  vm.createContext(c);
  vm.runInContext(fs.readFileSync(f, "utf8").replace(/^\.(pragma|import).*$/mg, ""), c);
  return c;
};
const reg = load(dir + "/registry/registry.js");
const index = fs.readFileSync(dir + "/schema/index.js", "utf8");
const files = {};
for (const m of index.matchAll(/^\.import "([\w-]+\.js)" as (\w+)/mg)) files[m[2]] = m[1];
const schemas = {};
for (const m of index.matchAll(/^\s+"(\w+)": (\w+),?$/mg))
  if (files[m[2]]) schemas[m[1]] = load(dir + "/schema/" + files[m[2]]);
console.log(JSON.stringify({ categories: reg.categories, pages: reg.pages,
  schemas: Object.fromEntries(Object.entries(schemas).map(([k, s]) =>
    [k, { sections: s.sections || [], rows: s.rows || [] }])) }));
"""


def settings_page(ryoku):
    run = subprocess.run(["node", "-e", NODE, str(ryoku / "ryoku/hub/quickshell")],
                         capture_output=True, text=True, check=True)
    data = json.loads(run.stdout)
    out = [front([("title", "Every setting"), ("description", "Every page of Ryoku Settings and the rows on it."), ("made", True)]),
           "\nOpen Ryoku Settings with `Super + ,`. The headings are the groups and pages in its sidebar. "
           "Some rows only show when your hardware or window manager can use them.\n"]
    for category in data["categories"]:
        out.append(f"\n## {category['label']}\n")
        for page_id in category["pages"]:
            page = data["pages"][page_id]
            out.append(f"\n### {page['title']}\n\n")
            if page.get("handoff"):
                out.append("This entry opens the settings of Ryogami, the wallpaper app.\n")
                continue
            schema = data["schemas"].get(page.get("file"), {"rows": []})
            # credits are not settings, and a row that only states a fact has nothing to change
            rows = [r for r in schema["rows"]
                    if r.get("section") != "credits" and r.get("control") != "fact" and r.get("label")]
            if not rows:
                out.append("What this page shows depends on what you have installed.\n")
                continue
            out.append("| Setting | What it does |\n| --- | --- |\n")
            seen = set()
            for row in rows:
                line = f"| {cell(row['label'])} | {cell(without_service(row.get('detail')))} |\n"
                if line not in seen:
                    seen.add(line)
                    out.append(line)
    return "".join(out)


# ---- commands ----

# commands in a help text that a person never types
INTERNAL = {
    "ryoku": {"materialize", "host", "owner", "vault", "wm"},
    "ryoku-shell": {"daemon", "ipc", "shells sync", "shells commit"},
    "ryogami": {"daemon"},
    "ryostore": {"internal", "warm", "check", "catalog", "settings"},
}


UNLISTED = {"reload", "reset", "snapshots", "debug", "verify", "recovery", "import"}


def command_names(ryoku):
    text = (ryoku / "ryoku/cli/main.go").read_text()
    usage = text[text.index("func usage()"):text.index("func die(")]
    names = {"ryoku": set(re.findall(r"(?:\\n|\\n\\n)  ([a-z][a-z-]+)", usage))}
    names["ryoku"] |= set(re.findall(r'i18n\.T\("  ([a-z][a-z-]+)', usage))
    # the help leaves some commands out and names some that do nothing: the dispatcher decides
    runs = {name for line in re.findall(r"^\tcase (.*):$", text, re.M) for name in re.findall(r'"([a-z][a-z-]*)"', line)}
    names["ryoku"] = (names["ryoku"] | UNLISTED) & runs

    text = (ryoku / "ryoku/shell/ipc/main.go").read_text()
    usage = text[text.index("func usage()"):]
    shell = set()
    for line in re.findall(r'"  ryoku-shell ([^"]*)"', usage):
        first = line.split()[0]
        if first.startswith("<"):
            shell |= set(first.strip("<>").split("|"))
        elif first == "shells":
            shell |= {"shells apply", "shells sync", "shells commit"}
        else:
            shell.add(first)
    names["ryoku-shell"] = shell

    text = (ryoku / "ryoku/shell/ryogami/daemon/main.go").read_text()
    usage = re.search(r'"usage: ryogami \[([^\n]*)\]"\)', text)[1]
    names["ryogami"] = {part.split()[0] for part in usage.split(" | ") if part.split()} & {
        "daemon", "wallpaper", "settings", "depth", "upscale"}

    text = (ryoku / "ryoku/apps/ryostore/backend/main.go").read_text()
    listed = re.search(r'no command; expected ([^"]*)"', text)[1]
    names["ryostore"] = set(re.findall(r"[a-z]+", listed)) - {"or"}
    return names


def check_commands(ryoku):
    """reference/commands.md is written by hand; every command in a help text
    needs a row there and every row needs a command."""
    page = (ROOT / "reference/commands.md").read_text()
    problems = []
    for program, names in command_names(ryoku).items():
        want = names - INTERNAL[program]
        section = re.search(rf"^## {program}\n(.*?)(?=^## |\Z)", page, re.M | re.S)
        rows = set()
        for command in re.findall(rf"^\| `{program} ([^`]+)`", section[1] if section else "", re.M):
            words = command.split()
            rows.add(" ".join(words[:2]) if words[0] == "shells" else words[0])
        problems += [f"reference/commands.md: no row for `{program} {n}`" for n in sorted(want - rows)]
        problems += [f"reference/commands.md: `{program} {n}` is not a command" for n in sorted(rows - want)]
    if problems:
        sys.exit("\n".join(problems))


# ---- subshells ----

def toml(path):
    with path.open("rb") as handle:
        return tomllib.load(handle)


def items(ryoku, store, stable):
    pins = json.loads((store / "stable.json").read_text())["subshells"]
    registry = {}
    for name, repo in (("unstable", store), ("stable", stable)):
        rows = json.loads((repo / "subshells/registry.json").read_text())["subshells"]
        registry[name] = {r["id"]: r for r in rows}
    out = []
    for item_id in sorted(registry["unstable"]):
        pinned = item_id in pins
        track = "stable" if pinned else "unstable"
        folder = (stable if pinned else store) / "subshells" / item_id
        meta = toml(folder / "item.toml")
        newest = toml(store / "subshells" / item_id / "item.toml")["version"]
        out.append({"id": item_id, "meta": meta, "folder": folder, "row": registry[track][item_id],
                    "stable": pins[item_id]["version"] if pinned else "not yet", "unstable": newest,
                    "shipped": False, "repo": "ryostore" if pinned else "ryostore-unstable",
                    "url": f"{STORE_URL}/{'main' if pinned else 'unstable-dev'}/subshells/{item_id}"})
    for folder in sorted((ryoku / SHIPPED_DIR).iterdir()):
        meta = toml(folder / "item.toml")
        out.append({"id": meta["id"], "meta": meta, "folder": folder, "row": None,
                    "stable": meta["version"], "unstable": meta["version"], "shipped": True,
                    "repo": "ryoku", "url": f"{SHIPPED_URL}/{meta['id']}"})
    for item in out:
        item["name"] = item["meta"]["name"]
        for key in ("summary", "description"):
            item[key] = TEXT.get(item["id"], {}).get(key, item["meta"][key]).strip()
        if not item["summary"].endswith("."):
            item["summary"] += "."
        authors = item["meta"].get("authors", [])
        item["maker"] = people([a for a in authors if a != "Ryoku Team"] or authors)
    return out


def brings(item):
    if item["shipped"]:
        parts = ["bar"] + list(item["meta"].get("provides", {}))
        widgets = []
    else:
        parts = list(item["row"].get("parts", {}))
        widgets = [w["label"] for group in (item["row"].get("widgets") or {}).values() for w in group]
    kinds = [p.split("/")[0] for p in parts]
    lines = [f"- {text}" for kind, text in KINDS.items() if kind in kinds]
    if "desktop" in kinds and "bar" not in kinds and not item["meta"].get("shell", {}).get("componentsOnly"):
        lines.insert(0, "- Its own bar and panels, with the whole desktop")
    if widgets:
        names = list(dict.fromkeys(widgets))
        lines.append("- Desktop widgets: " + ", ".join(names) if len(names) <= 12 else
                     f"- {len(names)} desktop widgets, such as " + ", ".join(names[:6]))
    elif "desktopWidgets" in kinds:
        lines.append("- Desktop widgets")
    for kind, one, many in (("preset", "preset", "presets"), ("colorscheme", "colour scheme", "colour schemes")):
        count = kinds.count(kind)
        if count > 1:
            lines.append(f"- {count} {many}")
        elif count == 1 and kind == "colorscheme":
            lines.append(f"- A {one}")
    return lines


def install(item):
    name = item["name"]
    if item["shipped"]:
        return (f"{name} comes with Ryoku. Open **Settings**, **Desktop**, **Subshells** and press **Use** on it, or run:\n\n"
                f"```bash\nryoku-shell shells apply {item['id']}\n```\n")
    part = item["meta"].get("shell", {}).get("componentsOnly")
    then = (f"Then choose it in **Settings**, **Desktop**, **Desktop parts**." if part else
            f"Then open **Settings**, **Desktop**, **Subshells** and press **Use** on it.")
    text = (f"Open Ryostore, find {name} and press **Install**. {then}\n\n"
            f"In a terminal:\n\n```bash\nryostore install subshells {item['id']}\n```\n")
    if not part:
        text += f"\n```bash\nryoku-shell shells apply {item['id']}\n```\n"
    return text


def subshell_page(item, has_picture):
    meta, name = item["meta"], item["name"]
    upstream = meta.get("upstream")
    ported = bool(upstream)
    fields = [("title", name), ("description", item["summary"]), ("made", True),
              ("stable", item["stable"]), ("unstable", item["unstable"]), ("maker", item["maker"])]
    if ported:
        fields.append(("original", f"[{UPSTREAM[item['id']].removeprefix('the ')}]({upstream})"))
    fields += [("licence", meta["license"]), ("source", item["url"])]
    out = [front(fields)]
    if ported:
        porters = meta.get("porters")
        out.append(f"{name} is a port of [{UPSTREAM[item['id']]}]({upstream}) by {item['maker']}. "
                   "If you like it, please support the original."
                   + (f" Ported to Ryoku by {people(porters)}.".replace("Ryoku Team", "the Ryoku Team") if porters else ""))
    if item["shipped"]:
        out.append(f"{name} comes with Ryoku, so you already have it.")
    elif item["stable"] == "not yet":
        out.append(f"> **Unstable** Only people on the unstable track see {name} for now.")
    else:
        out.append("It is in the Store for everybody, on stable and on unstable.")
        if item["unstable"] != item["stable"]:
            out.append(f"> **Unstable** The unstable track has {name} {item['unstable']}; "
                       f"this page describes {item['stable']}.")
    if has_picture:
        out.append(f"![The {name} subshell](../images/subshells/{item['id']}.webp)")
    out.append(item["description"])
    manager = meta.get("requires", {}).get("windowManager")
    if manager:
        out.append(f"> **Note** {name} needs {manager.capitalize() if manager != 'niri' else manager}.")
    lines = brings(item)
    if lines:
        out.append("## What it brings\n\n" + "\n".join(lines))
    out.append("## Install\n\n" + install(item).rstrip())
    access = meta.get("access", {})
    if access:
        out.append("## What it can reach\n\n" + "\n".join(
            f"- **{key.capitalize()}**: {value}" for key, value in access.items()))
    place = "Ryoku's" if "/Ryoku-dev/ryoku/" in item["url"] else "the Store's"
    links = [f"- [Its page in {place} source]({item['url'].replace('/tree/', '/blob/')}/README.md)"]
    if (item["folder"] / "data/KEYBINDINGS.md").exists():
        links.append(f"- [Shortcuts]({item['url'].replace('/tree/', '/blob/')}/data/KEYBINDINGS.md)")
    out.append("## More\n\n" + "\n".join(links))
    return out[0] + "\n" + "\n\n".join(out[1:]) + "\n"


def index_list(found):
    groups = (("Comes with Ryoku", "", lambda i: i["shipped"]),
              ("In the Store, for everybody", "", lambda i: not i["shipped"] and i["stable"] != "not yet"),
              ("In the Store, unstable only", "These are new. People on the [unstable track](../keep/tracks.md) see them.\n\n",
               lambda i: i["stable"] == "not yet"))
    out = "\n"
    for title, lead, belongs in groups:
        rows = [f"- [![{i['name']}](../images/subshells/{i['id']}.webp)]({i['id']}.md) "
                f"**[{i['name']}]({i['id']}.md)** by {i['maker']}. {i['summary']}\n"
                for i in sorted(filter(belongs, found), key=lambda i: i["name"].lower())]
        if rows:
            out += f"## {title}\n\n{lead}{''.join(rows)}\n"
    return out


def single_parts(found):
    """The subshells that bring one kind of part and no more."""
    rows = []
    for item in sorted(found, key=lambda i: i["name"].lower()):
        if item["shipped"]:
            continue
        kinds = {p.split("/")[0] for p in item["row"].get("parts", {})} - {"desktop", "preset", "settings", "colorscheme"}
        if len(kinds) != 1:
            continue
        kind = kinds.pop()
        text = "Desktop widgets" if kind == "desktopWidgets" else KINDS[kind]
        only = " (unstable only)" if item["stable"] == "not yet" else ""
        rows.append(f"| [{item['name']}]({item['id']}.md){only} | {text} |\n")
    return "\n| Subshell | What it gives |\n| --- | --- |\n" + "".join(rows) + "\n"


def picture(item):
    source, crop, _ = PICTURES.get(item["id"], ("preview.webp", None, ""))
    path = item["folder"] / source
    entry = {"source": f"{item['repo']}:subshells/{item['id']}/{source}",
             "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    if item["shipped"]:
        entry["source"] = f"ryoku:{SHIPPED_DIR}/{item['id']}/{source}"
    if crop:
        entry["crop"] = crop
    return path, entry


def render(path, entry, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    crop = ["-crop", entry["crop"], "+repage"] if "crop" in entry else []
    subprocess.run(["magick", f"{path}[0]", *crop, "-resize", "1280x>", "-strip",
                    "-quality", "80", str(target)], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--ryoku", type=Path, default=ROOT.parent / "ryoku")
    parser.add_argument("--store", type=Path, default=ROOT.parent / "ryostore")
    parser.add_argument("--store-stable", type=Path, default=ROOT.parent / "ryostore-stable")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    check_commands(args.ryoku)
    pages = {"reference/keys.md": keys_page(args.ryoku), "reference/settings.md": settings_page(args.ryoku)}

    found = items(args.ryoku, args.store, args.store_stable)
    record = ROOT / "images/made.json"
    old = json.loads(record.read_text()) if record.exists() else {}
    made, changed = {}, []
    for item in found:
        name = f"images/subshells/{item['id']}.webp"
        source, entry = picture(item)
        made[name] = entry
        if old.get(name) != entry or not (ROOT / name).exists():
            changed.append((name, source, entry))
        pages[f"subshells/{item['id']}.md"] = subshell_page(item, True)
    index = (ROOT / "subshells/index.md").read_text()
    pages["subshells/index.md"] = replace_block(index, "subshells", index_list(found))
    parts = (ROOT / "subshells/parts.md").read_text()
    pages["subshells/parts.md"] = replace_block(parts, "single-parts", single_parts(found))
    pages["images/made.json"] = json.dumps(made, indent=2, sort_keys=True) + "\n"

    stale = [n for n, text in pages.items()
             if not (ROOT / n).exists() or (ROOT / n).read_text() != text]
    stale += [name for name, _, _ in changed]
    # a subshell that left the Store takes its page and picture with it
    gone = [p for p in (ROOT / "subshells").glob("*.md")
            if p.read_text().split("\n---")[0].find("\nmade: true") > 0
            and f"subshells/{p.name}" not in pages]
    gone += [p for p in (ROOT / "images/subshells").glob("*.webp")
             if f"images/subshells/{p.name}" not in made]
    stale += [str(p.relative_to(ROOT)) for p in gone]
    if args.check:
        if stale:
            sys.exit("out of date, run tools/make.py:\n" + "\n".join(sorted(stale)))
        return
    for name, source, entry in changed:
        render(source, entry, ROOT / name)
    for name, text in pages.items():
        (ROOT / name).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / name).write_text(text)
    for path in gone:
        path.unlink()


if __name__ == "__main__":
    main()
