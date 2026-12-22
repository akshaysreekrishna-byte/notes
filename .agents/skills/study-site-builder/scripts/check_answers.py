#!/usr/bin/env python3
"""Check PYQ answer files. Run from the site root.

usage: check_answers.py plans/<file>.json [--only ref[,ref...]]
"""
import os
import re
import sys

import pyqlib


def check(text, marks):
    problems = []
    low, high = pyqlib.words_range(marks)
    body = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    for block in re.findall(r"```mermaid\n(.*?)```", body, re.S):
        if re.search(r'[\[{|][^\]}|"\n]*[()][^\]}|"\n]*[\]}|]', block):
            problems.append('flowchart label with brackets needs double quotes, like A["f(x)"]')
    fences = body.count("```")
    if fences % 2:
        problems.append("unclosed code block")
    prose = re.sub(r"```.*?```", "", body, flags=re.S)
    prose = re.sub(r"\$\$.*?\$\$|\$[^$\n]*\$", " ", prose, flags=re.S)
    prose = re.sub(r"\]\([^)]*\)", "]", prose)
    if re.search(r"^#{1,6} ", prose, re.M):
        problems.append("remove headings; use bold lead-ins instead")
    words = len(re.findall(r"[A-Za-z0-9][\w'’-]*", prose))
    if words < low:
        problems.append(f"{words} words, needs at least {low}")
    if words > high:
        problems.append(f"{words} words, keep it under {high}")
    found = re.search(r"\betc\b|\band so on\b|\bit can be shown\b|\bcan be derived\b", prose, re.I)
    if found:
        problems.append(f"shortcut phrase '{found.group()}'")
    if re.search(r"\\\\(ce|frac|int|sum|times)\b", body):
        problems.append("double backslash before a LaTeX command")
    if re.search(r"\{\{[a-z ]+\}\}", prose, re.I):
        problems.append("unfilled placeholder")
    for m in re.findall(r"\(@img/([^)\s]+)\)", body):
        if not os.path.exists(f"src/assets/pyq-images/{m}"):
            problems.append(f"image file missing: {m}")
    return problems, words


def main(plan_path, only):
    plan, papers, problems = pyqlib.load(plan_path)
    name = pyqlib.plan_name(plan_path)
    groups = pyqlib.groups(papers, problems)
    for p in problems:
        print("PROBLEM:", p)
    failed = checked = 0
    for g in pyqlib.unique(groups):
        q = g["canonical"]
        if only and pyqlib.ref(q) not in only:
            continue
        checked += 1
        path = pyqlib.answer_path(name, q)
        found, words = (["not written yet"], 0) if not os.path.exists(path) else check(open(path, encoding="utf-8").read(), g["marks"])
        failed += bool(found)
        print(f"{'FAIL' if found else 'ok  '} {pyqlib.ref(q)} ({g['marks']} marks, {words} words)")
        for p in found:
            print("       -", p)
    if only and checked == 0:
        print("FAIL no such question ref")
        return 1
    print(f"{checked - failed} of {checked} answers pass")
    return 1 if failed or problems else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    only = None
    if len(args) == 3 and args[1] == "--only":
        args, only = args[:1], set(args[2].split(","))
    if len(args) != 1:
        sys.exit("usage: check_answers.py plans/<file>.json [--only ref[,ref...]]")
    sys.exit(main(args[0], only))
