---
name: study-site-builder
description: "Builds a static study-notes website from a syllabus: one page per topic organised as branch, semester, subject and unit, written by subagents, with flowcharts, generated images, and previous year questions (PYQs) that are tagged by unit and answered by subagents. Use this whenever the user wants to turn a syllabus or course into notes or a notes website, add a subject to their study site, add question papers or PYQs, answer PYQs, or expand, rewrite or add topics there."
---

# Study Site Builder

You are the **coordinator**. You plan, delegate, check and build. Subagents write the topic pages. The site uses Astro Starlight, so pages are Markdown (`.md`) or MDX (`.mdx` when using the site's built-in interactive components): authors do not write raw HTML templates, CSS or JavaScript.

Site structure: **Home (Years 1–4) > Year (Branches) > Branch (All subjects for that branch, including linked common subjects) > Subject > Unit > Notes and PYQs** (the top bar has a subject switcher and the sidebar shows only the current subject with unit revision progress). You tag PYQs from the user's papers, and subagents answer them. Never invent or reword a question. Answers appear only on the PYQ pages, never in the notes.

`<skill>` means this skill's folder, normally `.agents/skills/study-site-builder`. Run all commands from the site's root folder. Use real paths in commands and prompts.

## 1. Set up the site (first time only)

Copy the contents of `assets/site-template/` (including `.gitignore`) into the site folder, then run `npm install`. Needs Node 22.12 or later. Do not change versions or `astro.config.mjs` unless the build fails. The template includes Starlight overrides (`SiteTitle`, `Sidebar`, `PageTitle`), `src/lib/plans.js`, `src/scripts/study.js`, `src/styles/custom.css`, and MDX study components (`WorkedExample`, `QuickCheck`, `VariableLegend`).

## 2. Plan

Write `plans/<branch>-<semester>-<subject>.json` (or `plans/shared-<year-slug>-<subject>.json` for shared subjects divided by year). The sidebar, overview pages and checks are all built from it. Ask for the branch if you do not know it.

```json
{
  "branch": "cse",
  "branchTitle": "Computer Science",
  "semester": "sem-3",
  "subject": "operating-systems",
  "title": "Operating Systems",
  "conventions": "Code in C. Processes are P1, P2, P3.",
  "units": [
    { "slug": "unit-3", "title": "Unit 3: Concurrency",
      "topics": [
        { "slug": "deadlock", "title": "Deadlock", "level": "major",
          "covers": ["definition", "four conditions", "lock ordering"],
          "excludes": ["Banker's algorithm (see bankers-algorithm)"] }
      ] }
  ]
}
```

- Every syllabus item appears in exactly one topic's `covers`. This stops gaps and repeats between subagents that cannot see each other's work.
- **Cross-branch sharing (written once, linked per branch):** If two or more branches (e.g., AIML and CSE) share the **exact same syllabus** for a subject, write the notes only **once** under `src/content/docs/year-<n>/shared/<subject>/` and link the same notes inside each matching branch page — **never duplicate notes files across branches** and **never display a separate "Shared Subjects" section at the year level**. Save the plan as `plans/shared-<year-slug>-<subject>.json` (e.g. `plans/shared-2nd-year-managerial-economics.json` or `plans/shared-sem-3-data-structures.json`), omit `branch`, and list every branch that takes it in `"sharedBranches"` (plus optional `"regulation": "CBCS"`).
  - **Confirm branches and per-branch semesters before planning:** Do **not** assume all branches take a common subject or take it in the same semester (and do not infer branch membership from PYQ paper titles alone). Ask the user for the exact list of branches and each branch's semester.
  - If all sharing branches take it in the same semester, add a top-level `"semester": "sem-3"`.
  - If different branches take it in different semesters, set `"semester"` on each `sharedBranches` entry (e.g. `[{"branch": "aiml", "branchTitle": "AIML", "semester": "sem-3"}, {"branch": "cse", "branchTitle": "CSE", "semester": "sem-4"}]`, as in `managerial-economics`).
  - If a subject genuinely spans the year without a fixed semester, set `"year": "2nd year"` and omit `"semester"` — it will appear under `Both Semesters` on every listed branch page.
  - If the syllabus differs between branches, create a separate `plans/<branch>-<semester>-<subject>.json` and write its notes under `src/content/docs/year-<n>/<branch>/<semester>/<subject>/`.
- One topic is one page a student would search for. Split anything needing more than about 1200 words.
- `level` is `major` (600 to 900 words) or `minor` (150 to 300).
- Slugs use lowercase letters, digits and hyphens, and are unique within the subject. Do not use `pyqs`, `index` or `images`.
- Put shared notation, programming language and symbols in `conventions`.

**Show the user the unit and topic list and wait for approval before writing.** A wrong plan is cheap to fix now and expensive later.

## 3. Delegate (Antigravity)

Each topic is one task with one output file: `src/content/docs/year-<n>/shared/<subject>/<unit>/<slug>.md` for shared subjects or `src/content/docs/year-<n>/<branch>/<semester>/<subject>/<unit>/<slug>.md` for branch-specific subjects (use `.mdx` when the page uses `WorkedExample`, `QuickCheck`, or `VariableLegend`; never keep both `.md` and `.mdx` for the same slug).

Use `invoke_subagent` with the built-in `self` subagent, one subagent per topic, with the workspace set to `inherit`. Do not use `branch`: the pages would be written to a separate worktree and go missing from the site.

A subagent cannot see this conversation. Send exactly this prompt, with every `<...>` filled in with real values:

```
You are writing one study-notes page. Do not plan, delegate or start subagents.
1. Read <skill>/agents/topic-writer.md and follow it.
2. Read <skill>/references/example-topic.md for the depth and format.
3. Read <plan file>. Your topic is "<unit slug>/<topic slug>". Use its covers, excludes and level, and the plan's conventions. Link only to topics listed in the plan.
4. Source material for this topic: <file path and section, pasted text, or "none">.
5. Write only <output path> (use .mdx instead of .md if importing MDX components from src/components/).
6. Run: python <skill>/scripts/check_topics.py <plan file> --only <topic slug>
   Fix what it reports, at most twice.
7. Reply with one line: path, word count, and anything you could not verify.
```

If the user pasted source material into the chat, first save it to `sources/<subject>.md` so subagents can read it.

Start ONE subagent. Read its page, and fix the plan or instructions if needed. Then run the rest in batches of 3, waiting for each batch to finish. If a batch hits a rate or quota limit, continue one at a time.

**If `invoke_subagent` is not available**, tell the user, then follow steps 1 to 7 yourself for one topic at a time.

Progress lives on disk: a topic is done when its file passes the check. To resume, run the check and delegate only what fails.

## 4. Check

```
python <skill>/scripts/check_topics.py plans/<file>.json
```

Send each failing page to a new subagent with the same prompt plus the exact problem lines. After two failed retries, leave it and report it.

The script cannot judge truth. Read at least one major page per unit and check its facts, calculations and code.

## 5. Images

Do this after all topic subagents have finished, and again after the PYQ answers (step 7). The script finds requests in both notes and answers.

```
python <skill>/scripts/images.py list
```

For each pending image, start one `self` subagent (workspace `inherit`) with this prompt:

```
Use the generate_image tool to make this image, then save the file to <SAVE TO path> (keep the real file extension: png, jpg or webp).
Description: <PROMPT>
Open the result and check every label and connection against the description. Retry at most twice. If it is still wrong, delete the file and reply "failed".
```

Open each image yourself. Delete any with misspelled labels or wrong connections: a wrong diagram is worse than none. Then run `python <skill>/scripts/images.py apply`. Delete the request comment (`<!-- IMAGE ... -->` in `.md`, `{/* IMAGE ... */}` in `.mdx`) of any image that failed, and report it. If `generate_image` is unavailable, leave the requests in place and say so.

## 6. Tag PYQs

Do this when the user supplies question papers. Write `pyqs/<same file name as the plan>`:

```json
{
  "papers": [
    { "id": "2025-may-regular", "title": "May 2025, Regular", "date": "2025-05",
      "branches": ["cse"],
      "questions": [
        { "id": "1-a", "number": "1(a)", "section": "Part A", "marks": 5,
          "unit": "unit-3", "type": "explain", "same_as": null,
          "text": "The question exactly as printed." }
      ] }
  ]
}
```

- **Shared-subject papers are filtered per branch:** For any shared plan (`plans/shared-*.json`), every paper **must** have a non-empty `"branches"` list of branch slugs from that plan's `sharedBranches` (e.g. `["cse"]` or `["aiml", "cse"]` for a combined paper). `build_pages.py` creates `pyqs-<branch>.md` and `<unit>/pyqs-<branch>.md` **only** for branches that actually have papers — if a subject is shared by two branches and only one branch has PYQs, the other branch gets no PYQ pages or links for that subject. Answers are still written only once in `pyqs/answers/<plan>/`. For single-branch plans, `"branches"` is optional and defaults to the plan's `branch`.

- Copy every question of every paper, in printed order, exactly as printed. Do not fix, shorten or merge questions. Use `$...$` for math. Sub-parts, (a) and (b), are separate questions with their own `id`, unless they cannot be answered separately.
- `id` is the question number in lowercase letters, digits and hyphens, unique within the paper. `date` is `YYYY-MM`. Never guess a date or a title: ask.
- `unit` is the unit slug whose `covers` includes what is asked. If you are unsure or it spans units, use `null`.
- `marks` is a number, or `null` if not printed.
- `type` is one of: `definition`, `short-note`, `explain`, `compare`, `derive`, `numerical`, `code`, `diagram`, `other`. It sets the answer style.
- `section` is the printed part heading, such as "Part A", or `null`.
- `same_as` is `"<paper id>:<question id>"` when this is the same question as one in another paper, worded differently. Identical wording is detected automatically.
- If a scan is unreadable, say which question, and do not fill it in.

Show the user a table of question numbers, units, marks and types, plus any `null` units, for correction.

## 7. Answer PYQs

Run:

```
python <skill>/scripts/pyq_tasks.py plans/<file>.json
```

It lists the answers still to write, already split into batches of 2 or 3 questions from the same unit. A batch has at most 2 questions if one carries 10 or more marks. Repeated questions are answered once.

For each batch, start one `self` subagent (workspace `inherit`) with this prompt, with every `<...>` filled in from the script's output:

```
You are writing model answers to previous year questions. Do not plan, delegate or start subagents.
1. Read <skill>/agents/pyq-answerer.md and follow it.
2. Read <skill>/references/example-answers.md for the required length and shape.
3. Read <plan file>. The questions belong to the unit "<unit slug>": read its notes pages in src/content/docs/year-<n>/shared/<subject>/<unit slug>/ (or src/content/docs/year-<n>/<branch>/<semester>/<subject>/<unit slug>/).
4. Write one answer file per question:
   <REF> | <marks> marks | type <type> | <low>-<high> words | write to <OUT path>
   Question: <full question text>
   (repeat for each question in the batch)
5. Run: python <skill>/scripts/check_answers.py <plan file> --only <ref1>,<ref2>
   Fix what it reports, at most twice.
6. Reply with one line per question: ref, word count, anything you could not verify or the notes did not cover.
```

Start ONE batch, read its answers yourself, and fix the instructions if needed. Then run the rest 3 batches at a time, waiting for each group to finish. Continue one at a time if you hit a rate or quota limit. If `invoke_subagent` is not available, tell the user and write the answers yourself, one batch at a time.

Then run `python <skill>/scripts/check_answers.py plans/<file>.json`. Send each failing answer to a new subagent with the same prompt plus the exact problem lines. After two failed retries, leave it and report it. The script cannot judge correctness: read at least one answer of each mark size and check it against the notes, and run a dedicated math/code verification check on `derive`, `numerical`, and `code` answers. Then run step 5 (images) again.

### How the PYQ pages are arranged

`build_pages.py` applies these rules. Do not reorder by hand: change the JSON instead.

| Page | Rule |
|---|---|
| Unit PYQ page | Sections in this order: **Frequently asked** (asked in two or more papers, most often first), **Long answer** (8 or more marks), **Medium answer** (4 to 7), **Short answer** (1 to 3), **Marks not printed**. Inside a section, the newest paper first |
| Paper page (one per subject) | Papers newest first by `date`. Questions in printed order, with the printed section headings |
| Notes page | A plain list of the unit's questions without answers: most often asked first, then most marks first. It ends with a link to the unit PYQ page |
| Each question | Collapsed, showing the number, marks, paper (or the papers it appeared in) and the question. Clicking opens the answer. On the paper page, the unit's name is also shown |
| Repeats | Shown once, with all the papers listed, and answered once |

Answer length follows the marks: 1 mark 15 to 40 words; 2 marks 40 to 90; 3 marks 80 to 150; 4 to 5 marks 120 to 280; 6 to 8 marks 220 to 480; 10 to 12 marks 400 to 800; 15 marks 650 to 1000. A question with marks between two rows uses the lower row. `check_answers.py` enforces this.

## 8. Build

```
python <skill>/scripts/build_pages.py
npm run build
```

The first creates the home page (`1st Year`–`4th Year`), year pages (branches only), branch pages (all subjects for that branch, grouped by semester or `Both Semesters`, linking common subjects to their single shared notes folder + semester PYQ index), subject overview pages, unit/subject PYQ pages, and the PYQ list at the bottom of every notes page (`.md` and `.mdx`). Re-run it after any change. Do not edit those generated parts by hand. Fix every error before reporting success.

Preview with `npm run dev`, and open pages with flowcharts: a Mermaid syntax error shows only in the browser. To publish, upload `dist/` to a static host, or connect the repository to Cloudflare Pages (build command `npm run build`, output `dist`). Publish only if the user asks. For hosting under a subpath such as GitHub project pages, set `site` and `base` in `astro.config.mjs`.

## 9. Report

Say how many pages were written and which are missing, which you fact-checked, images that failed, PYQs left without a unit, answers that failed or were not covered by the notes, and any claim you could not verify.

## Changing an existing subject

Edit the plan first, then write only the new or changed topics. Do not rewrite pages that pass unless asked. Re-run steps 4 to 7 as needed. If you remove a branch from `plans/` (or move a shared subject to a different semester) and that branch folder has no remaining subjects, delete the stale `src/content/docs/year-<n>/<branch>/` directory (or stale `sem-<k>/pyqs.md`) before re-running `build_pages.py` and `npm run build`.
