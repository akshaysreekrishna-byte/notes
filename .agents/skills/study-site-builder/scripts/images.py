#!/usr/bin/env python3
"""List image requests in notes pages, or insert the generated files. Run from the site root.

usage: images.py list | apply
"""
import glob
import os
import re
import sys

REQUEST = re.compile(r'<!-- IMAGE id="([a-z0-9-]+)" alt="([^"\]\[]+)" prompt="([^"]+)" -->')


def main(command):
    pending = 0
    for path in sorted(glob.glob("src/content/docs/**/*.md", recursive=True)):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        folder, slug = os.path.dirname(path), os.path.splitext(os.path.basename(path))[0]
        changed = False
        for m in list(REQUEST.finditer(text)):
            name = f"{slug}-{m[1]}"
            found = [x for x in ("png", "jpg", "jpeg", "webp") if os.path.exists(f"{folder}/images/{name}.{x}")]
            if command == "apply" and found:
                text = text.replace(m[0], f"![{m[2]}](./images/{name}.{found[0]})")
                changed = True
                continue
            pending += 1
            os.makedirs(f"{folder}/images", exist_ok=True)
            print(f"SAVE TO: {folder}/images/{name}.png\n  PROMPT: {m[3]}")
        if changed:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
    print(f"{pending} image(s) pending")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("list", "apply"):
        sys.exit("usage: images.py list | apply")
    main(sys.argv[1])
