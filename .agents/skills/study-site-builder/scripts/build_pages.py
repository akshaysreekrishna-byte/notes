#!/usr/bin/env python3
"""Build overview and PYQ pages from plans/ and pyqs/. Run from the site root. Safe to re-run."""
import glob
import json
import os
import re
import sys

DOCS = "src/content/docs"
BLOCK = re.compile(r"\n*<!-- pyqs:start -->.*?<!-- pyqs:end -->\n*", re.S)


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write(path, title, lines):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"---\ntitle: {json.dumps(title)}\n---\n\n" + "\n".join(lines).strip() + "\n")


def question(q):
    marks = f" *({q['marks']} marks)*" if q.get("marks") else ""
    return [f"**Q{q['number']}.**{marks}", "", q["text"].strip(), ""]


def by_paper(papers, keep, level="##"):
    lines = []
    for paper in papers:
        chosen = [q for q in paper["questions"] if keep(q)]
        if chosen:
            lines += [f"{level} {paper['title']}", ""]
            for q in chosen:
                lines += question(q)
    return lines


def main():
    home, index, problems = ["Pick a subject, or press Ctrl+K to search.", ""], [], []
    for plan_path in sorted(glob.glob("plans/*.json")):
        plan = load(plan_path)
        base = f"{plan['branch']}/{plan['semester']}/{plan['subject']}"
        pyq_path = os.path.join("pyqs", os.path.basename(plan_path))
        papers = load(pyq_path)["papers"] if os.path.exists(pyq_path) else []
        units = {u["slug"] for u in plan["units"]}
        for paper in papers:
            for q in paper["questions"]:
                if q.get("unit") is not None and q["unit"] not in units:
                    problems.append(f"{pyq_path}: Q{q['number']} of {paper['title']} has unknown unit {q['unit']}")

        overview = []
        for unit in plan["units"]:
            slug = unit["slug"]
            of_unit = [q for p in papers for q in p["questions"] if q.get("unit") == slug]
            overview += [f"## {unit['title']}", ""]
            for t in unit["topics"]:
                path = f"{DOCS}/{base}/{slug}/{t['slug']}.md"
                if not os.path.exists(path):
                    overview.append(f"- {t['title']} (coming soon)")
                    continue
                overview.append(f"- [{t['title']}]({slug}/{t['slug']}/)")
                with open(path, encoding="utf-8") as f:
                    text = BLOCK.sub("\n", f.read()).rstrip() + "\n"
                if of_unit:
                    block = ["<!-- pyqs:start -->", "## Previous year questions from this unit", "",
                             "<details>", f"<summary>Show {len(of_unit)} question(s)</summary>", ""]
                    block += by_paper(papers, lambda q: q.get("unit") == slug, "###")
                    block += ["</details>", "", "[Open the unit PYQ page](../pyqs/)", "<!-- pyqs:end -->"]
                    text += "\n" + "\n".join(block) + "\n"
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
            unit_page = f"{DOCS}/{base}/{slug}/pyqs.md"
            if of_unit:
                overview.append(f"- [PYQs for this unit]({slug}/pyqs/)")
                write(unit_page, f"PYQs: {unit['title']}", by_paper(papers, lambda q: q.get("unit") == slug))
            elif os.path.exists(unit_page):
                os.remove(unit_page)
            overview.append("")

        if papers:
            lines = by_paper(papers, lambda q: True)
            write(f"{DOCS}/{base}/pyqs.md", f"Question papers: {plan['title']}", lines)
            overview.append("[All question papers](pyqs/)")
            index += [f"## {plan['title']} ({plan['branchTitle']}, {plan['semester']})", ""]
            index += [f"- {p['title']}" for p in papers]
            index += ["", f"[Open the papers](../{base}/pyqs/)", ""]
        write(f"{DOCS}/{base}/index.md", plan["title"], overview)
        home.append(f"- [{plan['title']}]({base}/) ({plan['branchTitle']}, {plan['semester']})")

    write(f"{DOCS}/index.md", "Study Notes", home)
    write(f"{DOCS}/pyqs/index.md", "All question papers", index or ["No papers added yet."])
    for p in problems:
        print("PROBLEM:", p)
    print("Pages built.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
