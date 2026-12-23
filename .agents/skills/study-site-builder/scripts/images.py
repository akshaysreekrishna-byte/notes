#!/usr/bin/env python3
"""List image requests in notes pages and PYQ answers, or insert the generated files.
Run from the site root.

usage: images.py list | apply
"""
import glob
import os
import re
import sys

REQUEST = re.compile(r'(?:<!--|\{/\*)\s*IMAGE id="([a-z0-9-]+)" alt="([^"\]\[]+)" prompt="([^"]+)"\s*(?:-->|\*/\})')
EXTS = ("png", "jpg", "jpeg", "webp")


def main(command):
    pending = 0
    notes = sorted(
        glob.glob("src/content/docs/**/*.md", recursive=True)
        + glob.glob("src/content/docs/**/*.mdx", recursive=True)
    )
    answers = sorted(glob.glob("pyqs/answers/*/*.md"))
    for path in notes + answers:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        stem = os.path.splitext(os.path.basename(path))[0]
        if path.startswith("pyqs"):
            plan = os.path.basename(os.path.dirname(path))
            folder, link = f"src/assets/pyq-images/{plan}", f"@img/{plan}"
        else:
            folder, link = f"{os.path.dirname(path)}/images", "./images"
        changed = False
        for m in list(REQUEST.finditer(text)):
            name = f"{stem}-{m[1]}"
            found = [x for x in EXTS if os.path.exists(f"{folder}/{name}.{x}")]
            if command == "apply" and found:
                text = text.replace(m[0], f"![{m[2]}]({link}/{name}.{found[0]})")
                changed = True
                continue
            pending += 1
            os.makedirs(folder, exist_ok=True)
            print(f"SAVE TO: {folder}/{name}.png\n  PROMPT: {m[3]}")
        if changed:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
    print(f"{pending} image(s) pending")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("list", "apply"):
        sys.exit("usage: images.py list | apply")
    main(sys.argv[1])
