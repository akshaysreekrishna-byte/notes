#!/usr/bin/env python3
"""Build overview and PYQ pages from plans/ and pyqs/. Run from the site root. Safe to re-run."""
import glob
import html
import json
import os
import re
import shutil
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


def plan_year_num(plan):
    if plan.get("year"):
        m = re.search(r"[1-4]", str(plan["year"]))
        if m:
            return int(m.group(0))
    sm = re.search(r"\d+", str(plan.get("semester", "")))
    return (int(sm.group(0)) + 1) // 2 if sm else None


def plan_base(plan):
    yr = plan_year_num(plan) or 1
    year_slug = f"year-{yr}"
    is_shared = bool(plan.get("sharedBranches")) or not plan.get("branch")
    if is_shared:
        return f"{year_slug}/shared/{plan['subject']}"
    return f"{year_slug}/{plan['branch']}/{plan['semester']}/{plan['subject']}"


def format_year(s):
    return re.sub(r"(?<![A-Za-z0-9])[a-z]", lambda m: m.group(0).upper(), str(s))


YEARS = [
    (1, "year-1", "1st Year"),
    (2, "year-2", "2nd Year"),
    (3, "year-3", "3rd Year"),
    (4, "year-4", "4th Year"),
]


def nav_cards(items):
    """Render clickable cards as a clean HTML grid for Starlight Markdown pages."""
    lines = ['<div class="nav-grid">']
    for href, title, meta in items:
        lines.append(f'  <a class="nav-card" href="{html.escape(href, quote=True)}"><strong>{html.escape(title)}</strong><span>{html.escape(meta)}</span></a>')
    lines += ["</div>", ""]
    return lines


def main():
    problems = []
    by_year = {
        num: {"shared": [], "shared_pyqs": [], "branches": {}}
        for num, _, _ in YEARS
    }

    def ensure_branch(yr, slug, title):
        if yr not in by_year or not slug:
            return
        entry = by_year[yr]["branches"].setdefault(
            slug, {"title": title or slug.upper(), "subjects": [], "sem_pyqs": {}}
        )
        if title and entry["title"] == slug.upper():
            entry["title"] = title

    for plan_path in sorted(glob.glob("plans/*.json")):
        name = pyqlib.plan_name(plan_path)
        plan, papers, found = pyqlib.load(plan_path)
        problems += [f"{name}: {p}" for p in found]
        group_map = pyqlib.groups(papers, problems)
        everything = pyqlib.unique(group_map)
        base = plan_base(plan)
        branches = [plan.get("branchTitle") or plan.get("branch")] + [
            b.get("branchTitle") or b.get("branch", "")
            for b in plan.get("sharedBranches", [])
            if isinstance(b, dict)
        ]
        branch_label = " / ".join(dict.fromkeys(b for b in branches if b))
        period_label = format_year(plan["year"]) if plan.get("year") else plan.get("semester", "")
        reg_label = f" · {plan['regulation']}" if plan.get("regulation") else ""
        unit_titles = {u["slug"]: u["title"] for u in plan["units"]}
        overview = []
        if plan.get("sharedBranches") or plan.get("regulation") or plan.get("year"):
            meta_bits = [f"**Branches:** {branch_label}"]
            if plan.get("year"):
                meta_bits.append(f"**Year:** {period_label}")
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
        write(f"{DOCS}/{base}/index.md", plan["title"], overview)

        yr = plan_year_num(plan)
        if yr in by_year:
            is_shared = bool(plan.get("sharedBranches")) or not plan.get("branch")
            if is_shared:
                by_year[yr]["shared"].append((f"shared/{plan['subject']}/", plan["title"], f"{branch_label}{reg_label}"))
                if papers:
                    by_year[yr]["shared_pyqs"].append((plan["title"], branch_label, reg_label, plan["subject"], papers))
                if plan.get("branch"):
                    ensure_branch(yr, plan["branch"], plan.get("branchTitle"))
                for b in plan.get("sharedBranches", []):
                    if isinstance(b, dict):
                        ensure_branch(yr, b.get("branch"), b.get("branchTitle"))
            else:
                ensure_branch(yr, plan["branch"], plan.get("branchTitle"))
                sem_slug = plan.get("semester", "")
                sem_num = re.search(r"\d+", str(sem_slug))
                sem_title = f"Semester {sem_num.group(0)}" if sem_num else period_label
                by_year[yr]["branches"][plan["branch"]]["subjects"].append(
                    ((sem_slug, sem_title), f"{sem_slug}/{plan['subject']}/", plan["title"], f"{len(plan['units'])} unit(s){reg_label}")
                )
                if papers:
                    by_year[yr]["branches"][plan["branch"]]["sem_pyqs"].setdefault(
                        (sem_slug, sem_title), []
                    ).append((plan["title"], reg_label, plan["subject"], papers))

    home = ["Select your academic year to browse shared subjects and branch-specific notes, or press `Ctrl+K` to search.", "", "## Browse by Year", ""]
    home_cards = []
    for yr, yr_slug, yr_title in YEARS:
        data = by_year[yr]
        shared_count = len(data["shared"])
        branch_count = len(data["branches"])
        bits = []
        if shared_count:
            bits.append(f"{shared_count} shared subject" + ("" if shared_count == 1 else "s"))
        if branch_count:
            bits.append(f"{branch_count} branch" + ("" if branch_count == 1 else "es"))
        meta = " · ".join(bits) if bits else "No subjects added yet"
        home_cards.append((f"{yr_slug}/", yr_title, meta))

        yr_lines = [f"Browse shared subjects and branches for **{yr_title}**.", "", "## Shared Subjects", ""]
        if data["shared"]:
            yr_lines += nav_cards(data["shared"])
        else:
            yr_lines += ["No shared subjects added yet.", ""]

        yr_pyq_page = f"{DOCS}/{yr_slug}/pyqs.md"
        if data["shared_pyqs"]:
            yr_pyq_lines = [f"Question papers for combined/shared subjects in **{yr_title}**.", ""]
            for s_title, b_label, r_label, subj_slug, s_papers in data["shared_pyqs"]:
                yr_pyq_lines += [f"## {s_title} ({b_label}{r_label})", ""]
                yr_pyq_lines += [f"- {p['title']}" for p in sorted(s_papers, key=lambda p: p["date"], reverse=True)]
                yr_pyq_lines += ["", f"[Open the papers](../shared/{subj_slug}/pyqs/)", ""]
            write(yr_pyq_page, f"Shared Question Papers — {yr_title}", yr_pyq_lines)
            yr_lines += [f"[All {yr_title} Shared Question Papers (PYQs)](pyqs/)", ""]
        elif os.path.exists(yr_pyq_page):
            os.remove(yr_pyq_page)

        yr_lines += ["## Branches", ""]
        if data["branches"]:
            branch_cards = []
            for b_slug, b_info in sorted(data["branches"].items(), key=lambda kv: kv[1]["title"].lower()):
                sub_count = len(b_info["subjects"])
                b_meta = f"{sub_count} branch subject" + ("" if sub_count == 1 else "s") if sub_count else "Shared subjects only"
                branch_cards.append((f"{b_slug}/", b_info["title"], b_meta))

                b_lines = [f"Branch-specific subjects for **{b_info['title']}** ({yr_title}).", ""]
                if b_info["subjects"]:
                    by_sem = {}
                    for sem_key, href, title, s_meta in b_info["subjects"]:
                        by_sem.setdefault(sem_key, []).append((href, title, s_meta))
                    for sem_key in sorted(by_sem):
                        sem_slug, sem_title = sem_key
                        b_lines += [f"## {sem_title}", ""]
                        b_lines += nav_cards(by_sem[sem_key])
                        sem_pyq_page = f"{DOCS}/{yr_slug}/{b_slug}/{sem_slug}/pyqs.md"
                        sem_pyqs = b_info["sem_pyqs"].get(sem_key, [])
                        if sem_pyqs:
                            sem_pyq_lines = [f"Question papers for **{b_info['title']} — {sem_title}**.", ""]
                            for s_title, r_label, subj_slug, s_papers in sem_pyqs:
                                suffix = f" ({r_label.lstrip(' · ')})" if r_label else ""
                                sem_pyq_lines += [f"## {s_title}{suffix}", ""]
                                sem_pyq_lines += [f"- {p['title']}" for p in sorted(s_papers, key=lambda p: p["date"], reverse=True)]
                                sem_pyq_lines += ["", f"[Open the papers](../{subj_slug}/pyqs/)", ""]
                            write(sem_pyq_page, f"Question Papers — {b_info['title']} ({sem_title})", sem_pyq_lines)
                            b_lines += [f"[All {sem_title} Question Papers (PYQs)]({sem_slug}/pyqs/)", ""]
                        elif os.path.exists(sem_pyq_page):
                            os.remove(sem_pyq_page)
                else:
                    b_lines += ["No branch-specific subjects added yet.", ""]
                b_lines += [f"[Back to {yr_title}](../)"]
                write(f"{DOCS}/{yr_slug}/{b_slug}/index.md", f"{b_info['title']} — {yr_title}", b_lines)
            yr_lines += nav_cards(branch_cards)
        else:
            yr_lines += ["No branches added yet.", ""]
        write(f"{DOCS}/{yr_slug}/index.md", yr_title, yr_lines)

    home += nav_cards(home_cards)
    write(f"{DOCS}/index.md", "Study Notes", home)
    shutil.rmtree(f"{DOCS}/pyqs", ignore_errors=True)
    for p in problems:
        print("PROBLEM:", p)
    print("Pages built.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())