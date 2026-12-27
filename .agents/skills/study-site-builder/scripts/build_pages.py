#!/usr/bin/env python3
"""Build overview and PYQ pages from plans/ and pyqs/. Run from the site root. Safe to re-run."""
import glob
import json
import os
import re
import sys

import pyqlib

DOCS = "src/content/docs"
BLOCK = re.compile(
    r"\n*(?:<!-- pyqs:start -->.*?<!-- pyqs:end -->|\{/\*\s*pyqs:start\s*\*/\}.*?\{/\*\s*pyqs:end\s*\*/\})\n*",
    re.S,
)


def find_topic_path(base, unit_slug, topic_slug):
    for ext in ("mdx", "md"):
        p = f"{DOCS}/{base}/{unit_slug}/{topic_slug}.{ext}"
        if os.path.exists(p):
            return p
    return None


def mdx_escape(text):
    """Escape bare '<' and '{' outside inline code and math so MDX parses PYQ text safely."""
    parts = re.split(r"(\$\$.*?\$\$|\$[^$\n]*\$|`[^`\n]*`)", text, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = parts[i].replace("{", r"\{").replace("<", "&lt;")
    return "".join(parts)


def write(path, title, lines):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"---\ntitle: {json.dumps(title)}\n---\n\n" + "\n".join(lines).strip() + "\n")


def date_order(g):
    return max(m["paper"]["date"] for m in g["members"])


def badge(kind, text):
    return f'<span class="pyq-badge {kind}">{text}</span>'


def label(q, unit_titles=None, group=None):
    bits = []
    if q["marks"] is not None:
        size = "long" if q["marks"] >= 8 else "medium" if q["marks"] >= 4 else "short"
        unit = "mark" if q["marks"] == 1 else "marks"
        bits.append(badge(size, f"{q['marks']} {unit}"))
    if unit_titles is not None:
        bits.append(unit_titles.get(q["unit"] or "", "No unit assigned"))
    if group and group["count"] > 1:
        bits.append(badge("hot", f"Asked {group['count']} times") + " " + ", ".join(m["paper"]["title"] for m in group["members"]))
    else:
        bits.append(q["paper"]["title"])
    return f"**Q{q['number']}** · " + " · ".join(bits)


def dropdown(q, g, name, page_dir, unit_titles=None):
    path = pyqlib.answer_path(name, g["canonical"])
    if os.path.exists(path):
        rel = os.path.relpath("src/assets/pyq-images", page_dir).replace(os.sep, "/")
        answer = open(path, encoding="utf-8").read().strip().replace("@img/", rel + "/")
    else:
        answer = "*Answer not added yet.*"
    return ["<details>", "<summary>", "", label(q, unit_titles, g), "", q["text"].strip(), "", "</summary>", "",
            answer, "", "</details>", ""]


def unit_page_lines(plan_groups, name, page_dir):
    """Frequently asked first, then by marks band; newest first inside each."""
    lines = ["Questions are grouped by marks. Click a question to see its answer.", ""]
    ordered = sorted(plan_groups, key=date_order, reverse=True)
    sections = [("Frequently asked", [g for g in ordered if g["count"] > 1])]
    rest = [g for g in ordered if g["count"] == 1]
    for label_, low in pyqlib.BANDS:
        sections.append((label_, [g for g in rest if pyqlib.band(g["marks"]) == label_]))
    sections.append(("Marks not printed", [g for g in rest if g["marks"] is None]))
    for title, items in sections:
        if title == "Frequently asked":
            items = sorted(items, key=lambda g: -g["count"])
        if items:
            lines += [f"## {title}", ""]
            for g in items:
                lines += dropdown(g["canonical"], g, name, page_dir)
    return lines


def main():
    home, index, problems = ["Pick a subject, or press Ctrl+K to search.", ""], [], []
    for plan_path in sorted(glob.glob("plans/*.json")):
        name = pyqlib.plan_name(plan_path)
        plan, papers, found = pyqlib.load(plan_path)
        problems += [f"{name}: {p}" for p in found]
        group_map = pyqlib.groups(papers, problems)
        everything = pyqlib.unique(group_map)
        base = f"{plan['branch']}/{plan['semester']}/{plan['subject']}"
        branches = [plan.get("branchTitle", plan["branch"])] + [
            b.get("branchTitle") or b.get("branch", "")
            for b in plan.get("sharedBranches", [])
            if isinstance(b, dict)
        ]
        branch_label = " / ".join(dict.fromkeys(b for b in branches if b))
        reg_label = f" · {plan['regulation']}" if plan.get("regulation") else ""
        unit_titles = {u["slug"]: u["title"] for u in plan["units"]}
        overview = []
        if plan.get("sharedBranches") or plan.get("regulation"):
            meta_bits = [f"**Branches:** {branch_label}"]
            if plan.get("regulation"):
                meta_bits.append(f"**Regulation:** {plan['regulation']}")
            overview += [" · ".join(meta_bits), ""]
        for unit in plan["units"]:
            slug = unit["slug"]
            of_unit = [g for g in everything if g["unit"] == slug]
            overview += [f"## {unit['title']}", ""]
            for t in unit["topics"]:
                path = find_topic_path(base, slug, t["slug"])
                if not path:
                    overview.append(f"- {t['title']} (coming soon)")
                    continue
                overview.append(f"- [{t['title']}]({slug}/{t['slug']}/)")
                text = BLOCK.sub("\n", open(path, encoding="utf-8").read()).rstrip() + "\n"
                if of_unit:
                    is_mdx = path.endswith(".mdx")
                    start, end = ("{/* pyqs:start */}", "{/* pyqs:end */}") if is_mdx else ("<!-- pyqs:start -->", "<!-- pyqs:end -->")
                    listed = sorted(of_unit, key=lambda g: (-g["count"], -(g["marks"] or 0)))
                    block = [start, "## Previous year questions from this unit", "",
                             "<details>", f"<summary>Show {len(listed)} question(s)</summary>", ""]
                    for g in listed:
                        q = g["canonical"]
                        q_text = mdx_escape(q["text"].strip()) if is_mdx else q["text"].strip()
                        block += [label(q, None, g), "", q_text, ""]
                    block += ["</details>", "", "[Open the unit PYQ page with answers](../pyqs/)", end]
                    text += "\n" + "\n".join(block) + "\n"
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
            unit_page = f"{DOCS}/{base}/{slug}/pyqs.md"
            if of_unit:
                overview.append(f"- [PYQs for this unit]({slug}/pyqs/)")
                write(unit_page, f"PYQs: {unit['title']}", unit_page_lines(of_unit, name, os.path.dirname(unit_page)))
            elif os.path.exists(unit_page):
                os.remove(unit_page)
            overview.append("")

        if papers:
            page = f"{DOCS}/{base}/pyqs.md"
            lines = []
            for paper in sorted(papers, key=lambda p: p["date"], reverse=True):
                lines += [f"## {paper['title']}", ""]
                if paper.get("paperPdf"):
                    lines += [f"[Download original question paper (PDF)]({paper['paperPdf']})", ""]
                section = None
                for q in paper["questions"]:
                    if q["section"] and q["section"] != section:
                        section = q["section"]
                        lines += [f"### {section}", ""]
                    lines += dropdown(q, group_map[pyqlib.ref(q)], name, os.path.dirname(page), unit_titles)
            write(page, f"Question papers: {plan['title']}", lines)
            overview.append("[All question papers](pyqs/)")
            index += [f"## {plan['title']} ({branch_label}, {plan['semester']}{reg_label})", ""]
            index += [f"- {p['title']}" for p in sorted(papers, key=lambda p: p["date"], reverse=True)]
            index += ["", f"[Open the papers](../{base}/pyqs/)", ""]
        write(f"{DOCS}/{base}/index.md", plan["title"], overview)
        home.append(f"- [{plan['title']}]({base}/) ({branch_label}, {plan['semester']}{reg_label})")

    write(f"{DOCS}/index.md", "Study Notes", home)
    write(f"{DOCS}/pyqs/index.md", "All question papers", index or ["No papers added yet."])
    for p in problems:
        print("PROBLEM:", p)
    print("Pages built.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())