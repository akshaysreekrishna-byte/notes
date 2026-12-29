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


def dropdown(q, g, name, page_dir, unit_titles=None, answer_q=None):
    target_q = answer_q if answer_q is not None else g["canonical"]
    path = pyqlib.answer_path(name, target_q)
    if os.path.exists(path):
        rel = os.path.relpath("src/assets/pyq-images", page_dir).replace(os.sep, "/")
        answer = open(path, encoding="utf-8").read().strip().replace("@img/", rel + "/")
    else:
        answer = "*Answer not added yet.*"
    return ["<details>", "<summary>", "", label(q, unit_titles, g), "", q["text"].strip(), "", "</summary>", "",
            answer, "", "</details>", ""]


def unit_page_lines(plan_groups, name, page_dir, full_group_map=None):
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
                ans_q = full_group_map[pyqlib.ref(g["canonical"])]["canonical"] if full_group_map else g["canonical"]
                lines += dropdown(g["canonical"], g, name, page_dir, answer_q=ans_q)
    return lines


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
    return (int(sm.group(0)) + 1) // 2 if sm else None


def plan_branches(plan):
    """Return deduplicated list of {branch, branchTitle, semester} dicts for a plan."""
    seen = {}
    default_sem = plan.get("semester") or ""
    if plan.get("branch"):
        slug = plan["branch"]
        seen[slug] = {
            "branch": slug,
            "branchTitle": plan.get("branchTitle") or slug.upper(),
            "semester": default_sem,
        }
    for b in plan.get("sharedBranches", []):
        if not isinstance(b, dict) or not b.get("branch"):
            continue
        slug = b["branch"]
        entry = seen.setdefault(
            slug,
            {
                "branch": slug,
                "branchTitle": b.get("branchTitle") or slug.upper(),
                "semester": b.get("semester") or default_sem,
            },
        )
        if b.get("branchTitle") and entry["branchTitle"] == slug.upper():
            entry["branchTitle"] = b["branchTitle"]
        if b.get("semester"):
            entry["semester"] = b["semester"]
    return list(seen.values())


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
        num: {"subject_count": 0, "branches": {}}
        for num, _, _ in YEARS
    }

    def ensure_branch(yr, slug, title):
        if yr not in by_year or not slug:
            return
        entry = by_year[yr]["branches"].setdefault(
            slug, {"title": title or slug.upper(), "subjects": [], "sem_pyqs": {}, "unsem_pyqs": []}
        )
        if title and entry["title"] == slug.upper():
            entry["title"] = title

    for plan_path in sorted(glob.glob("plans/*.json")):
        name = pyqlib.plan_name(plan_path)
        plan, papers, found = pyqlib.load(plan_path)
        problems += [f"{name}: {p}" for p in found]
        full_group_map = pyqlib.groups(papers, problems)
        everything = pyqlib.unique(full_group_map)
        base = plan_base(plan)
        is_shared = bool(plan.get("sharedBranches")) or not plan.get("branch")
        b_list = plan_branches(plan)
        branch_label = " / ".join(b["branchTitle"] for b in b_list)
        period_label = format_year(plan["year"]) if plan.get("year") else plan.get("semester", "")
        reg_label = f" · {plan['regulation']}" if plan.get("regulation") else ""
        unit_titles = {u["slug"]: u["title"] for u in plan["units"]}

        # For shared plans, partition papers & repeat groups strictly by branch.
        branch_papers = {}
        branch_groups = {}
        branch_unique = {}
        if is_shared:
            for b in b_list:
                bs = b["branch"]
                bp = [p for p in papers if bs in (p.get("branches") or [])]
                branch_papers[bs] = bp
                gm = pyqlib.groups(bp)
                branch_groups[bs] = gm
                branch_unique[bs] = pyqlib.unique(gm)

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
            overview += [f"## {unit['title']}", ""]
            unit_dir = f"{DOCS}/{base}/{slug}"
            if is_shared:
                # Remove any stale unfiltered unit pyqs.md or removed-branch unit pages.
                stale_unit = f"{unit_dir}/pyqs.md"
                if os.path.exists(stale_unit):
                    os.remove(stale_unit)
                valid_unit_pyqs = set()
                unit_by_branch = []
                for b in b_list:
                    bs = b["branch"]
                    bt = b["branchTitle"]
                    of_unit_b = [g for g in branch_unique[bs] if g["unit"] == slug]
                    unit_page_b = f"{unit_dir}/pyqs-{bs}.md"
                    if of_unit_b:
                        valid_unit_pyqs.add(os.path.basename(unit_page_b))
                        unit_by_branch.append((bs, bt, of_unit_b))
                        write(
                            unit_page_b,
                            f"PYQs: {unit['title']} ({bt})",
                            unit_page_lines(of_unit_b, name, os.path.dirname(unit_page_b), full_group_map),
                        )
                    elif os.path.exists(unit_page_b):
                        os.remove(unit_page_b)
                for old in glob.glob(f"{unit_dir}/pyqs-*.md"):
                    if os.path.basename(old) not in valid_unit_pyqs:
                        os.remove(old)

                for t in unit["topics"]:
                    path = find_topic_path(base, slug, t["slug"])
                    if not path:
                        overview.append(f"- {t['title']} (coming soon)")
                        continue
                    overview.append(f"- [{t['title']}]({slug}/{t['slug']}/)")
                    text = BLOCK.sub("\n", open(path, encoding="utf-8").read()).rstrip() + "\n"
                    if unit_by_branch:
                        is_mdx = path.endswith(".mdx")
                        start, end = ("{/* pyqs:start */}", "{/* pyqs:end */}") if is_mdx else ("<!-- pyqs:start -->", "<!-- pyqs:end -->")
                        block = [start, "## Previous year questions from this unit", ""]
                        for bs, bt, of_unit_b in unit_by_branch:
                            listed = sorted(of_unit_b, key=lambda g: (-g["count"], -(g["marks"] or 0)))
                            block += [f"### {bt}", "", "<details>", f"<summary>Show {len(listed)} question(s)</summary>", ""]
                            for g in listed:
                                q = g["canonical"]
                                q_text = mdx_escape(q["text"].strip()) if is_mdx else q["text"].strip()
                                block += [label(q, None, g), "", q_text, ""]
                            block += ["</details>", "", f"[Open the {bt} unit PYQ page with answers](../pyqs-{bs}/)", ""]
                        block.append(end)
                        text += "\n" + "\n".join(block) + "\n"
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(text)
                for bs, bt, _ in unit_by_branch:
                    overview.append(f"- [PYQs for this unit ({bt})]({slug}/pyqs-{bs}/)")
            else:
                of_unit = [g for g in everything if g["unit"] == slug]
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
                unit_page = f"{unit_dir}/pyqs.md"
                if of_unit:
                    overview.append(f"- [PYQs for this unit]({slug}/pyqs/)")
                    write(unit_page, f"PYQs: {unit['title']}", unit_page_lines(of_unit, name, os.path.dirname(unit_page), full_group_map))
                elif os.path.exists(unit_page):
                    os.remove(unit_page)
            overview.append("")

        if is_shared:
            stale_subj = f"{DOCS}/{base}/pyqs.md"
            if os.path.exists(stale_subj):
                os.remove(stale_subj)
            valid_subj_pyqs = set()
            for b in b_list:
                bs = b["branch"]
                bt = b["branchTitle"]
                bp = branch_papers[bs]
                page = f"{DOCS}/{base}/pyqs-{bs}.md"
                if bp:
                    valid_subj_pyqs.add(os.path.basename(page))
                    gm = branch_groups[bs]
                    lines = []
                    for paper in sorted(bp, key=lambda p: p["date"], reverse=True):
                        lines += [f"## {paper['title']}", ""]
                        if paper.get("paperPdf"):
                            lines += [f"[Download original question paper (PDF)]({paper['paperPdf']})", ""]
                        section = None
                        for q in paper["questions"]:
                            if q["section"] and q["section"] != section:
                                section = q["section"]
                                lines += [f"### {section}", ""]
                            ans_q = full_group_map[pyqlib.ref(q)]["canonical"]
                            lines += dropdown(q, gm[pyqlib.ref(q)], name, os.path.dirname(page), unit_titles, answer_q=ans_q)
                    write(page, f"Question papers: {plan['title']} ({bt})", lines)
                    overview.append(f"- [Question papers ({bt})](pyqs-{bs}/)")
                elif os.path.exists(page):
                    os.remove(page)
            for old in glob.glob(f"{DOCS}/{base}/pyqs-*.md"):
                if os.path.basename(old) not in valid_subj_pyqs:
                    os.remove(old)
        elif papers:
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
                    lines += dropdown(q, full_group_map[pyqlib.ref(q)], name, os.path.dirname(page), unit_titles)
            write(page, f"Question papers: {plan['title']}", lines)
            overview.append("[All question papers](pyqs/)")
        write(f"{DOCS}/{base}/index.md", plan["title"], overview)

        yr = plan_year_num(plan)
        if yr in by_year:
            by_year[yr]["subject_count"] += 1
            for b in b_list:
                b_slug = b["branch"]
                ensure_branch(yr, b_slug, b["branchTitle"])
                sem_slug = b.get("semester") or ""
                if sem_slug:
                    sem_num = re.search(r"\d+", str(sem_slug))
                    sem_title = f"Semester {sem_num.group(0)}" if sem_num else period_label
                    sem_key = (sem_slug, sem_title)
                else:
                    sem_key = ("", "Both Semesters")
                href = f"../shared/{plan['subject']}/" if is_shared else f"{sem_slug}/{plan['subject']}/"
                by_year[yr]["branches"][b_slug]["subjects"].append(
                    (sem_key, href, plan["title"], f"{len(plan['units'])} unit(s){reg_label}")
                )
                b_papers = branch_papers[b_slug] if is_shared else papers
                if b_papers:
                    if sem_slug:
                        pyq_href = f"../../shared/{plan['subject']}/pyqs-{b_slug}/" if is_shared else f"../{plan['subject']}/pyqs/"
                        by_year[yr]["branches"][b_slug]["sem_pyqs"].setdefault(
                            sem_key, []
                        ).append((plan["title"], reg_label, pyq_href, b_papers))
                    else:
                        pyq_href = f"../shared/{plan['subject']}/pyqs-{b_slug}/"
                        by_year[yr]["branches"][b_slug]["unsem_pyqs"].append(
                            (plan["title"], reg_label, pyq_href, b_papers)
                        )

    home = ["Select your academic year to browse branches and subjects, or press `Ctrl+K` to search.", "", "## Browse by Year", ""]
    home_cards = []
    for yr, yr_slug, yr_title in YEARS:
        data = by_year[yr]
        branch_count = len(data["branches"])
        subject_count = data["subject_count"]
        bits = []
        if branch_count:
            bits.append(f"{branch_count} branch" + ("" if branch_count == 1 else "es"))
        if subject_count:
            bits.append(f"{subject_count} subject" + ("" if subject_count == 1 else "s"))
        meta = " · ".join(bits) if bits else "No subjects added yet"
        home_cards.append((f"{yr_slug}/", yr_title, meta))

        yr_pyq_page = f"{DOCS}/{yr_slug}/pyqs.md"
        if os.path.exists(yr_pyq_page):
            os.remove(yr_pyq_page)

        yr_lines = [f"Browse branches for **{yr_title}**.", "", "## Branches", ""]
        if data["branches"]:
            branch_cards = []
            for b_slug, b_info in sorted(data["branches"].items(), key=lambda kv: kv[1]["title"].lower()):
                sub_count = len(b_info["subjects"])
                b_meta = f"{sub_count} subject" + ("" if sub_count == 1 else "s") if sub_count else "No subjects added yet"
                branch_cards.append((f"{b_slug}/", b_info["title"], b_meta))

                b_lines = [f"Subjects for **{b_info['title']}** ({yr_title}).", ""]
                if b_info["subjects"]:
                    by_sem = {}
                    for sem_key, href, title, s_meta in b_info["subjects"]:
                        by_sem.setdefault(sem_key, []).append((href, title, s_meta))
                    ordered_sems = sorted(by_sem, key=lambda k: (1 if not k[0] else 0, k[0]))
                    for sem_key in ordered_sems:
                        sem_slug, sem_title = sem_key
                        b_lines += [f"## {sem_title}", ""]
                        cards = sorted(by_sem[sem_key], key=lambda c: c[1].lower())
                        b_lines += nav_cards(cards)
                        if sem_slug:
                            sem_pyq_page = f"{DOCS}/{yr_slug}/{b_slug}/{sem_slug}/pyqs.md"
                            sem_pyqs = b_info["sem_pyqs"].get(sem_key, [])
                            if sem_pyqs:
                                sem_pyq_lines = [f"Question papers for **{b_info['title']} — {sem_title}**.", ""]
                                for s_title, r_label, pyq_href, s_papers in sorted(sem_pyqs, key=lambda x: x[0].lower()):
                                    suffix = f" ({r_label.lstrip(' · ')})" if r_label else ""
                                    sem_pyq_lines += [f"## {s_title}{suffix}", ""]
                                    sem_pyq_lines += [f"- {p['title']}" for p in sorted(s_papers, key=lambda p: p["date"], reverse=True)]
                                    sem_pyq_lines += ["", f"[Open the papers]({pyq_href})", ""]
                                write(sem_pyq_page, f"Question Papers — {b_info['title']} ({sem_title})", sem_pyq_lines)
                                b_lines += [f"[All {sem_title} Question Papers (PYQs)]({sem_slug}/pyqs/)", ""]
                            elif os.path.exists(sem_pyq_page):
                                os.remove(sem_pyq_page)
                        else:
                            for s_title, r_label, pyq_href, _ in sorted(b_info["unsem_pyqs"], key=lambda x: x[0].lower()):
                                suffix = f" ({r_label.lstrip(' · ')})" if r_label else ""
                                b_lines += [f"[{s_title}{suffix} — Question Papers (PYQs)]({pyq_href})", ""]
                else:
                    b_lines += ["No subjects added yet.", ""]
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