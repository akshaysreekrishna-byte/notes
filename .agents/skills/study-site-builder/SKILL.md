---
name: study-site-builder
description: "Builds a static study-notes website from a syllabus: one page per topic organised as branch, semester, subject and unit, written by subagents, with flowcharts, generated images and unit-tagged previous year questions (PYQs). Use this whenever the user wants to turn a syllabus or course into notes or a notes website, add a subject to their study site, add question papers or PYQs, or expand, rewrite or add topics there."
---

# Study Site Builder

You are the **coordinator**. You plan, delegate, check and build. Subagents write the topic pages. The site uses Astro Starlight, so pages are Markdown: no HTML templates, CSS or JavaScript.

Site structure: **Branch > Semester > Subject > Unit > Notes and PYQs**. You tag PYQs from the user's papers. Never invent or reword a question.

`<skill>` means this skill's folder, normally `.agents/skills/study-site-builder`. Run all commands from the site's root folder. Use real paths in commands and prompts.

## 1. Set up the site (first time only)

Copy the contents of `assets/site-template/` (including `.gitignore`) into the site folder, then run `npm install`. Needs Node 22.12 or later. Do not change versions or `astro.config.mjs` unless the build fails.

## 2. Plan

Write `plans/<branch>-<semester>-<subject>.json`. The sidebar, overview pages and checks are all built from it. Ask for the branch if you do not know it.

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
- One topic is one page a student would search for. Split anything needing more than about 1200 words.
- `level` is `major` (600 to 900 words) or `minor` (150 to 300).
- Slugs use lowercase letters, digits and hyphens, and are unique within the subject. Do not use `pyqs`, `index` or `images`.
- Put shared notation, programming language and symbols in `conventions`.

**Show the user the unit and topic list and wait for approval before writing.** A wrong plan is cheap to fix now and expensive later.

## 3. Delegate (Antigravity)

Each topic is one task with one output file: `src/content/docs/<branch>/<semester>/<subject>/<unit>/<slug>.md`.

Use `invoke_subagent` with the built-in `self` subagent, one subagent per topic, with the workspace set to `inherit`. Do not use `branch`: the pages would be written to a separate worktree and go missing from the site.

A subagent cannot see this conversation. Send exactly this prompt, with every `<...>` filled in with real values:

```
You are writing one study-notes page. Do not plan, delegate or start subagents.
1. Read <skill>/agents/topic-writer.md and follow it.
2. Read <skill>/references/example-topic.md for the depth and format.
3. Read <plan file>. Your topic is "<unit slug>/<topic slug>". Use its covers, excludes and level, and the plan's conventions. Link only to topics listed in the plan.
4. Source material for this topic: <file path and section, pasted text, or "none">.
5. Write only <output path>.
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

Do this only after all topic subagents have finished.

```
python <skill>/scripts/images.py list
```

For each pending image, start one `self` subagent (workspace `inherit`) with this prompt:

```
Use the generate_image tool to make this image, then save the file to <SAVE TO path> (keep the real file extension: png, jpg or webp).
Description: <PROMPT>
Open the result and check every label and connection against the description. Retry at most twice. If it is still wrong, delete the file and reply "failed".
```

Open each image yourself. Delete any with misspelled labels or wrong connections: a wrong diagram is worse than none. Then run `python <skill>/scripts/images.py apply`. Delete the request comment of any image that failed, and report it. If `generate_image` is unavailable, leave the requests in place and say so.

## 6. Tag PYQs

Do this when the user supplies question papers. Write `pyqs/<same file name as the plan>`:

```json
{
  "papers": [
    { "title": "May 2025, Regular",
      "questions": [
        { "number": "1(a)", "marks": 5, "unit": "unit-3", "text": "The question exactly as printed." }
      ] }
  ]
}
```

- Copy every question of every paper, in paper order, exactly as printed. Do not fix, shorten or merge questions. Use `$...$` for math.
- `unit` is the unit slug whose `covers` includes what is asked. If you are unsure or it spans units, use `null`: it still appears on the paper page.
- Use `null` for marks that are not printed. Never guess a year or a title.
- If a scan is unreadable, say which question, and do not fill it in.

Show the user a table of question numbers and assigned units, plus any `null` ones, for correction.

## 7. Build

```
python <skill>/scripts/build_pages.py
npm run build
```

The first creates the overview pages, a PYQ page for each unit, a paper-wise page for each subject, a main paper index, and the PYQ list at the bottom of every notes page. Re-run it after any change. Do not edit those generated parts by hand. Fix every error before reporting success.

Preview with `npm run dev`, and open the pages that have flowcharts: a Mermaid syntax error shows only in the browser. To publish, upload `dist/` to a static host, or connect the repository to Cloudflare Pages (build command `npm run build`, output `dist`). Publish only if the user asks. For hosting under a subpath such as GitHub project pages, set `site` and `base` in `astro.config.mjs`.

## 8. Report

Say how many pages were written and which are missing, which you fact-checked, images that failed, PYQs left without a unit, and any claim you could not verify.

## Changing an existing subject

Edit the plan first, then write only the new or changed topics. Do not rewrite pages that pass unless asked. Re-run steps 4 to 7 as needed.
