"""Shared helpers for PYQ scripts. Standard library only."""
import json
import os
import re

TYPES = ["definition", "short-note", "explain", "compare", "derive", "numerical", "code", "diagram", "other"]
# (marks, min words, max words): a question uses the row with the largest marks not above its own.
WORDS = [(1, 15, 40), (2, 40, 90), (3, 80, 150), (4, 120, 220), (5, 150, 280), (6, 220, 350),
         (8, 300, 480), (10, 400, 650), (12, 500, 800), (15, 650, 1000)]
BANDS = [("Long answer (8 or more marks)", 8), ("Medium answer (4 to 7 marks)", 4), ("Short answer (1 to 3 marks)", 1)]


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-") or "q"


def natural(s):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", str(s).lower())]


def words_range(marks):
    marks = 5 if marks is None else marks
    row = WORDS[0]
    for r in WORDS:
        if r[0] <= marks:
            row = r
    return row[1], row[2]


def band(marks):
    if marks is None:
        return None
    for label, low in BANDS:
        if marks >= low:
            return label
    return BANDS[-1][0]


def plan_name(plan_path):
    return os.path.basename(plan_path)[: -len(".json")]


def ref(q):
    return f"{q['paper']['id']}:{q['id']}"


def answer_path(name, q):
    return os.path.join("pyqs", "answers", name, f"{q['paper']['id']}__{q['id']}.md")


def load(plan_path):
    """Return (plan, papers, problems). Fills defaults and links each question to its paper."""
    plan = json.load(open(plan_path, encoding="utf-8"))
    path = os.path.join("pyqs", os.path.basename(plan_path))
    papers = json.load(open(path, encoding="utf-8"))["papers"] if os.path.exists(path) else []
    units = {u["slug"] for u in plan["units"]}
    is_shared = bool(plan.get("sharedBranches")) or not plan.get("branch")
    valid_branches = {
        b["branch"]
        for b in plan.get("sharedBranches", [])
        if isinstance(b, dict) and b.get("branch")
    }
    if plan.get("branch"):
        valid_branches.add(plan["branch"])
    problems, seen = [], set()
    for paper in papers:
        paper.setdefault("id", slugify(paper["title"]))
        if not paper.get("date"):
            paper["date"] = ""
            problems.append(f"paper '{paper['title']}' has no date like 2025-05")
        if is_shared:
            pb = paper.get("branches")
            if not isinstance(pb, list) or not pb:
                paper["branches"] = []
                problems.append(f"paper '{paper['title']}' in shared plan needs a non-empty 'branches' list")
            else:
                unknown = [b for b in pb if b not in valid_branches]
                if unknown:
                    problems.append(f"paper '{paper['title']}': unknown branch(es) {', '.join(unknown)}")
        elif not paper.get("branches") and plan.get("branch"):
            paper["branches"] = [plan["branch"]]
        for q in paper["questions"]:
            q["paper"] = paper
            q.setdefault("id", slugify(q["number"]))
            q.setdefault("section", None)
            q.setdefault("marks", None)
            q.setdefault("unit", None)
            q.setdefault("type", "other")
            q.setdefault("same_as", None)
            where = f"{paper['title']} Q{q['number']}"
            if ref(q) in seen:
                problems.append(f"{where}: id '{q['id']}' used twice in the paper")
            seen.add(ref(q))
            if q["unit"] is not None and q["unit"] not in units:
                problems.append(f"{where}: unknown unit {q['unit']}")
            if q["type"] not in TYPES:
                problems.append(f"{where}: type must be one of {', '.join(TYPES)}")
    return plan, papers, problems


def groups(papers, problems=None):
    """Merge repeated questions. The newest paper's copy is the one that gets the answer."""
    qs = [q for p in papers for q in p["questions"]]
    by_ref = {ref(q): q for q in qs}
    parent = {ref(q): ref(q) for q in qs}

    def find(k):
        while parent[k] != k:
            k = parent[k]
        return k

    def union(a, b):
        parent[find(a)] = find(b)

    seen_text = {}
    for q in qs:
        if q["same_as"]:
            if q["same_as"] in by_ref:
                union(ref(q), q["same_as"])
            elif problems is not None:
                problems.append(f"{q['paper']['title']} Q{q['number']}: same_as {q['same_as']} not found")
        key = re.sub(r"[^a-z0-9]+", " ", q["text"].lower()).strip()
        if key in seen_text:
            union(ref(q), seen_text[key])
        else:
            seen_text[key] = ref(q)
    members = {}
    for q in qs:
        members.setdefault(find(ref(q)), []).append(q)
    out = {}
    for m in members.values():
        m = sorted(m, key=lambda q: q["paper"]["date"], reverse=True)
        known = [x["unit"] for x in m if x["unit"]]
        marks = [x["marks"] for x in m if x["marks"] is not None]
        g = {"canonical": m[0], "members": m, "count": len(m),
             "unit": m[0]["unit"] or (known[0] if known else None),
             "marks": m[0]["marks"] if m[0]["marks"] is not None else (max(marks) if marks else None)}
        for x in m:
            out[ref(x)] = g
    return out


def unique(group_map):
    seen, out = set(), []
    for g in group_map.values():
        if id(g) not in seen:
            seen.add(id(g))
            out.append(g)
    return out
