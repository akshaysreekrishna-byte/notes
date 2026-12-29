#!/usr/bin/env python3
"""Check topic pages against a plan. Run from the site root. Standard library only."""
import json
import os
import posixpath
import re
import sys

LIMITS = {"major": 600, "minor": 150}
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def check_page(text, level, page_url, valid_urls, is_mdx=False):
    problems = []
    front = re.match(r"\A(?:(?:<!--.*?-->|\{/\*.*?\*/\})\s*)?---\n(.*?)\n---\n", text, re.S)
    if not front:
        return ["missing frontmatter"], 0
    for key in ("title", "description"):
        if not re.search(rf"^{key}:\s*\S", front[1], re.M):
            problems.append(f"frontmatter has no {key}")
    body = text[front.end():]
    body = re.sub(r"<!-- pyqs:start -->.*?<!-- pyqs:end -->", "", body, flags=re.S)
    body = re.sub(r"\{/\*\s*pyqs:start\s*\*/\}.*?\{/\*\s*pyqs:end\s*\*/\}", "", body, flags=re.S)
    if is_mdx:
        no_code = re.sub(r"```.*?```|`[^`\n]*`", "", body, flags=re.S)
        if "<!--" in no_code:
            problems.append("HTML comment <!-- ... --> is invalid in .mdx; use {/* ... */}")
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"\{/\*.*?\*/\}", "", body, flags=re.S)
    for block in re.findall(r"```mermaid\n(.*?)```", body, re.S):
        if re.search(r'[\[{|][^\]}|"\n]*[()][^\]}|"\n]*[\]}|]', block):
            problems.append('flowchart label with brackets needs double quotes, like A["f(x)"]')

    in_code, heading, prose = False, None, []
    for line in body.split("\n"):
        s = line.strip()
        if s.startswith("```"):
            if not in_code:
                if s == "```":
                    problems.append("code block without a language")
                if heading:
                    problems.append(f"'{heading}' is not followed by a paragraph")
                    heading = None
            in_code = not in_code
            continue
        if in_code or not s:
            continue
        if is_mdx and re.match(r"import\s+.+\s+from\s+['\"][^'\"]+['\"]\s*;?$", s):
            continue
        if s.startswith("#"):
            if s.startswith("# "):
                problems.append("remove the '#' heading; the title is added automatically")
            heading = s.lstrip("# ")
            continue
        if heading:
            if re.match(r"([-*+] |\d+\. |\||:::|\$\$|<[A-Z])", s):
                problems.append(f"'{heading}' is not followed by a paragraph")
            heading = None
        prose.append(s)
    if in_code:
        problems.append("unclosed code block")

    joined = "\n".join(prose)
    word_text = re.sub(r"</?(?:WorkedExample|QuickCheck|VariableLegend|p|div|span)\b[^>]*>", " ", joined)
    words = len(re.findall(r"[A-Za-z0-9][\w'’-]*", re.sub(r"\]\([^)]*\)", "]", word_text)))
    if words < LIMITS[level]:
        problems.append(f"{words} words, needs {LIMITS[level]}")
    plain = re.sub(r"`[^`]*`", "", joined)
    found = re.search(r"\betc\b|\band so on\b|\bit can be shown\b|\bcan be derived\b", plain, re.I)
    if found:
        problems.append(f"shortcut phrase '{found.group()}'")
    tex_check = re.sub(r"<(?:VariableLegend|QuickCheck)\b[\s\S]*?/>", "", plain) if is_mdx else plain
    if re.search(r"\\\\(ce|frac|int|sum|times)\b", tex_check):
        problems.append("double backslash before a LaTeX command")
    if "{{" in plain and re.search(r"\{\{[a-z ]+\}\}", plain, re.I):
        problems.append("unfilled placeholder")
    for target in re.findall(r"\]\(([^)\s]+)\)", plain):
        if re.match(r"(https?:|mailto:|#|\./images/)", target):
            continue
        url = posixpath.normpath(posixpath.join(page_url, target.split("#")[0]))
        if url not in valid_urls:
            problems.append(f"broken link {target}")
    return problems, words


def plan_year_num(plan):
    if plan.get("year"):
        m = re.search(r"[1-4]", str(plan["year"]))
        if m:
            return int(m.group(0))
    sem = plan.get("semester")
    if not sem:
        for b in plan.get("sharedBranches", []):
            if isinstance(b, dict) and b.get("semester"):
                sem = b["semester"]
                break
    sm = re.search(r"\d+", str(sem or ""))
    return (int(sm.group(0)) + 1) // 2 if sm else 1


def plan_base(plan):
    year_slug = f"year-{plan_year_num(plan)}"
    is_shared = bool(plan.get("sharedBranches")) or not plan.get("branch")
    if is_shared:
        return f"{year_slug}/shared/{plan['subject']}"
    return f"{year_slug}/{plan['branch']}/{plan['semester']}/{plan['subject']}"


def main(plan_path, only=None):
    plan = json.load(open(plan_path, encoding="utf-8"))
    base = plan_base(plan)
    topics = [(u["slug"], t) for u in plan["units"] for t in u["topics"]]
    urls = {f"/{base}/{u}/{t['slug']}" for u, t in topics}
    seen, failed = set(), 0
    for unit, t in topics:
        slug, problems, words = t["slug"], [], 0
        if not SLUG.match(slug) or not SLUG.match(unit):
            problems.append("slugs must be lowercase letters, digits and hyphens")
        if slug in seen:
            problems.append("slug used twice in this subject")
        seen.add(slug)
        if slug in ("pyqs", "index", "images"):
            problems.append(f"'{slug}' is a reserved slug")
        if only and slug != only:
            continue
        md_path = os.path.join("src/content/docs", base, unit, slug + ".md")
        mdx_path = os.path.join("src/content/docs", base, unit, slug + ".mdx")
        has_md, has_mdx = os.path.exists(md_path), os.path.exists(mdx_path)
        path = mdx_path if has_mdx else md_path
        if t.get("level") not in LIMITS:
            problems.append("plan needs level major or minor")
        elif has_md and has_mdx:
            problems.append("both .md and .mdx exist for this slug; keep only one")
        elif not (has_md or has_mdx):
            problems.append("not written yet")
        else:
            found, words = check_page(open(path, encoding="utf-8").read(), t["level"], f"/{base}/{unit}/{slug}", urls, is_mdx=has_mdx)
            problems += found
        failed += bool(problems)
        print(f"{'FAIL' if problems else 'ok  '} {path} ({words} words)")
        for p in problems:
            print("       -", p)
    if only and only not in seen:
        print(f"FAIL {only} is not in the plan")
        return 1
    checked = 1 if only else len(topics)
    print(f"{checked - failed} of {checked} pages pass")
    return 1 if failed else 0


if __name__ == "__main__":
    args = sys.argv[1:]
    only = None
    if len(args) == 3 and args[1] == "--only":
        args, only = args[:1], args[2]
    if len(args) != 1:
        sys.exit("usage: check_topics.py plans/<file>.json [--only topic-slug]")
    sys.exit(main(args[0], only))
