#!/usr/bin/env python3
"""List PYQ answers still to be written, already split into batches. Run from the site root.

usage: pyq_tasks.py plans/<file>.json
"""
import os
import sys

import pyqlib


def main(plan_path):
    plan, papers, problems = pyqlib.load(plan_path)
    name = pyqlib.plan_name(plan_path)
    groups = pyqlib.groups(papers, problems)
    for p in problems:
        print("PROBLEM:", p)
    todo = [g for g in pyqlib.unique(groups) if not os.path.exists(pyqlib.answer_path(name, g["canonical"]))]
    todo.sort(key=lambda g: (g["unit"] or "zz", -(g["marks"] or 0), pyqlib.natural(g["canonical"]["number"])))
    batches, current = [], []
    for g in todo:
        trial = current + [g]
        cap = 2 if any((x["marks"] or 0) >= 10 for x in trial) else 3
        if current and (current[0]["unit"] != g["unit"] or len(trial) > cap):
            batches.append(current)
            current = [g]
        else:
            current = trial
    if current:
        batches.append(current)
    for i, batch in enumerate(batches, 1):
        print(f"\nBATCH {i} (unit: {batch[0]['unit'] or 'none'})")
        for g in batch:
            q = g["canonical"]
            low, high = pyqlib.words_range(g["marks"])
            print(f"  REF: {pyqlib.ref(q)} | marks: {g['marks']} | type: {q['type']} | words: {low}-{high}")
            print(f"  OUT: {pyqlib.answer_path(name, q)}")
            print("  QUESTION: " + q["text"].strip().replace("\n", "\n    "))
    print(f"\n{len(todo)} answer(s) to write in {len(batches)} batch(es)")
    return 1 if problems else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: pyq_tasks.py plans/<file>.json")
    sys.exit(main(sys.argv[1]))
