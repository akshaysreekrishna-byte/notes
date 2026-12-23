# Study Notes

A static study-notes website built with [Astro](https://astro.build/) and [Starlight](https://starlight.astro.build/), organized as **Branch > Semester > Subject > Unit > Notes & PYQs** and managed with the `/study-site-builder` skill (`.agents/skills/study-site-builder/`).

Pages are written in Markdown with support for LaTeX math (KaTeX via `remark-math` and `rehype-katex`), Mermaid diagrams (`astro-mermaid`), generated diagrams/images, and Previous Year Questions (PYQs) with collapsible model answers.

## Current Subjects

- **AIML · Semester 3**
  - **Introduction to Data Science** (`aiml/sem-3/introduction-to-data-science`) — Unit 3: NumPy, pandas, and Linear Algebra (15 topics)
  - **Managerial Economics** (`aiml/sem-3/managerial-economics`) — Unit 2: Consumer Behavior, Demand, Supply, and Equilibrium (8 topics)
- **AIML · Semester 4**
  - **Engineering Mathematics – IV (Numerical Methods)** (`aiml/sem-4/engineering-mathematics-iv`) — Unit 1: Partial Differential Equations (4 topics), Unit 2: Applications of Partial Differential Equations (6 topics)

## Project Structure

```text
.
├── astro.config.mjs                 # Starlight config; generates sidebar from plans/*.json
├── package.json                     # Astro, Starlight, KaTeX, and Mermaid dependencies
├── plans/                           # Subject plans (<branch>-<semester>-<subject>.json)
├── sources/                         # Reference syllabus and lecture notes used by writers
├── pyqs/                            # Question paper JSONs and pyqs/answers/ model answers
├── src/
│   ├── content/docs/
│   │   ├── index.md                 # Generated home page linking all subjects
│   │   ├── pyqs/index.md            # Generated index of all question papers
│   │   └── <branch>/<semester>/<subject>/<unit>/<topic>.md
│   └── styles/custom.css            # Custom Starlight styling
└── .agents/skills/study-site-builder/
    ├── SKILL.md                     # Coordinator workflow for planning, writing, and building
    ├── agents/                      # Subagent instructions (topic-writer, pyq-answerer)
    ├── references/                  # Example topic and PYQ answer formats
    └── scripts/                     # Validation, image, PYQ, and page-generation scripts
```

## Getting Started

**Prerequisites:** Node.js `22.12+` and Python 3 (standard library only for helper scripts).

```bash
npm install
npm run dev
```

Previewing with `npm run dev` is recommended when adding or editing flowcharts, since Mermaid syntax errors only surface in the browser.

To build the static site to `dist/`:

```bash
npm run build
npm run preview
```

## Authoring & Maintenance Workflow

All scripts below should be run from the repository root.

1. **Plan a subject or unit**
   Define or edit `plans/<branch>-<semester>-<subject>.json` with units, topic slugs (unique lowercase letters/digits/hyphens; avoid `pyqs`, `index`, `images`), `level` (`major`: 600–900 words, `minor`: 150–300 words), `covers`, `excludes`, and shared `conventions`. The Starlight sidebar in `astro.config.mjs` is built directly from `plans/*.json`.

2. **Write and validate topic pages**
   Topic pages live at `src/content/docs/<branch>/<semester>/<subject>/<unit>/<slug>.md`. Validate against the plan:
   ```bash
   python .agents/skills/study-site-builder/scripts/check_topics.py plans/<file>.json
   python .agents/skills/study-site-builder/scripts/check_topics.py plans/<file>.json --only <topic-slug>
   ```

3. **Process image requests**
   List pending image placeholders across notes and PYQ answers, save generated assets to the reported paths, and replace placeholders with Markdown image links:
   ```bash
   python .agents/skills/study-site-builder/scripts/images.py list
   python .agents/skills/study-site-builder/scripts/images.py apply
   ```

4. **Tag and answer PYQs**
   Store question paper JSONs in `pyqs/<same-name-as-plan>.json`, list unanswered question batches, and check written answers against mark-based word ranges:
   ```bash
   python .agents/skills/study-site-builder/scripts/pyq_tasks.py plans/<file>.json
   python .agents/skills/study-site-builder/scripts/check_answers.py plans/<file>.json
   python .agents/skills/study-site-builder/scripts/check_answers.py plans/<file>.json --only <ref1>,<ref2>
   ```

5. **Regenerate overview and PYQ pages, then build**
   `build_pages.py` generates `src/content/docs/index.md`, `src/content/docs/pyqs/index.md`, subject overviews, unit/subject PYQ pages, and the `<!-- pyqs:start -->` ... `<!-- pyqs:end -->` blocks on topic pages (do not edit generated sections by hand):
   ```bash
   python .agents/skills/study-site-builder/scripts/build_pages.py
   npm run build
   ```

## Deployment

Upload `dist/` to any static host, or connect the repository to Cloudflare Pages (`npm run build` -> `dist`). If hosting under a subpath (such as GitHub Pages project sites), set `site` and `base` in `astro.config.mjs`.
