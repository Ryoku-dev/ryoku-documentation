#!/usr/bin/env python3
"""Check the pages, then check that the made ones are up to date.

    python3 tools/check.py [the arguments of tools/make.py]

--pages-only skips tools/make.py, which needs the source trees.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WORDS = re.compile("\u2014|\u2013|(?i:\\b(seamless\\w*|simply|powerful|easily|effortless\\w*)\\b)")
# Ember's own page says what it does. No sentence names it together with a service or a model.
EMBER = re.compile(r"\bEmber\b")
SERVICES = re.compile(r"\b(TypeSafe|Jev|OpenAI|GPT[\w.-]*|Groq|xAI|Grok|ElevenLabs|OpenRouter|Together AI|Fireworks|Anthropic|Claude|Gemini|Gemma"
                      r"|DeepSeek|Qwen[\w.-]*|Llama[\w.-]*|Mistral|GLM[\w.-]*|Kimi|MiniMax|Whisper|Parakeet|Kokoro)\b", re.I)
NOT_PAGES = {"AGENTS.md", "README.md", "CONTRIBUTING.md"}


def prose(text):
    """The text without code, so examples are not read as links or words."""
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "``", text)


def slug(heading):
    heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading.strip().lower())
    return re.sub(r"[^\w\- ]", "", heading).replace(" ", "-")


def anchors(path):
    seen, out = {}, set()
    text = re.sub(r"^```.*?^```", "", path.read_text(), flags=re.S | re.M)
    for heading in re.findall(r"^#{1,6} +(.+?) *$", text, re.M):
        name = slug(heading.replace("`", ""))
        out.add(f"{name}-{seen[name]}" if name in seen else name)
        seen[name] = seen.get(name, 0) + 1
    return out


def check(root):
    problems = []
    nav = json.loads((root / "nav.json").read_text())
    listed = [name for group in nav["groups"] for name, _ in group["pages"]]
    problems += [f"nav.json: {name}.md does not exist" for name in listed
                 if not (root / f"{name}.md").exists()]

    used = set()
    pages = [p for p in sorted(root.rglob("*.md"))
             if p.relative_to(root).as_posix() not in NOT_PAGES
             and not p.relative_to(root).parts[0].startswith(".")]
    for page in pages:
        name = page.relative_to(root).as_posix()
        text = page.read_text()
        head = re.match(r"---\n(.*?)\n---\n", text, re.S)
        fields = dict(re.findall(r"^(\w+): *(.*)$", head[1], re.M)) if head else {}
        for key in ("title", "description"):
            if not fields.get(key, "").strip("\"' "):
                problems.append(f"{name}: no {key}")
        if len(fields.get("description", "").strip("\"'")) > 120:
            problems.append(f"{name}: description is over 120 letters")
        body = prose(text[head.end():] if head else text)
        body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
        if re.search(r"</?[a-zA-Z][^>\n]*>", body):
            problems.append(f"{name}: raw HTML")
        for sentence in re.split(r"[.;!?]\s|[|\n]", text):
            if EMBER.search(sentence) and SERVICES.search(sentence):
                problems.append(f"{name}: names Ember beside a service or model: {sentence.strip()[:80]}")
        word = WORDS.search(prose(text))
        if word:
            problems.append(f"{name}: do not use {word[0]!r}")
        for target in re.findall(r"\]\(([^)\s]+)\)", body):
            if re.match(r"[a-z]+:", target):
                continue
            path, _, anchor = target.partition("#")
            to = (page.parent / path).resolve() if path else page
            if not to.is_file():
                problems.append(f"{name}: broken link {target}")
                continue
            used.add(to)
            if anchor and anchor not in anchors(to):
                problems.append(f"{name}: no heading for {target}")

    for picture in sorted(root.glob("images/**/*")):
        name = picture.relative_to(root).as_posix()
        if picture.is_dir() or name == "images/made.json":
            continue
        if picture.suffix not in (".webp", ".png", ".jpg", ".jpeg", ".gif"):
            problems.append(f"{name}: not a picture (webp, png, jpg or gif), the site refuses it")
            continue
        if picture.stat().st_size > 400_000:
            problems.append(f"{name}: over 400 KB")
        if picture.resolve() not in used:
            problems.append(f"{name}: no page uses it")

    redirects = root / "redirects.json"
    if redirects.exists():
        data = json.loads(redirects.read_text())
        pairs = data.items() if isinstance(data, dict) else [(r["source"], r["destination"]) for r in data]
        for source, target in pairs:
            if not re.fullmatch(r"(/[a-z0-9_-]+)+", source) or not re.fullmatch(r"(/|(/[a-z0-9_-]+)+)(#[a-z0-9_-]+)?", target):
                problems.append(f"redirects.json: {source} to {target}: only addresses of this site, in small letters")
            source, target = (p.partition("#")[0].strip("/").removesuffix(".md") for p in (source, target))
            if (target and not re.match(r"[a-z]+:", target) and not (root / f"{target}.md").exists()
                    and not (root / target / "index.md").exists()):
                problems.append(f"redirects.json: {target} does not exist")
            if (root / f"{source}.md").exists():
                problems.append(f"redirects.json: {source} is still a page")
    return problems


def main():
    root = Path(__file__).resolve().parent.parent
    args = sys.argv[1:]
    problems = check(root)
    if problems:
        print("\n".join(problems))
    made = 0
    if "--pages-only" not in args:
        made = subprocess.run([sys.executable, root / "tools/make.py", *args, "--check"]).returncode
    sys.exit(1 if problems or made else 0)


if __name__ == "__main__":
    main()
