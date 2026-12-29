import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import mermaid from 'astro-mermaid';
import { unified } from '@astrojs/markdown-remark';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import 'katex/contrib/mhchem';
import fs from 'node:fs';

// Sidebar: Branch > Semester > Subject > Unit > Notes and PYQs, built from plans/*.json.
const exists = (id) => ['md', 'mdx'].some((x) => fs.existsSync(`src/content/docs/${id}.${x}`));
const page = (label, id, slug = id) => (exists(id) ? [{ label, slug }] : []);
const formatYear = (s) => String(s ?? '').replace(/\b[a-z]/g, (c) => c.toUpperCase());
const getYearNum = (p) => {
  if (p.year) {
    const m = String(p.year).match(/[1-4]/);
    if (m) return Number(m[0]);
  }
  const sm = String(p.semester ?? '').match(/\d+/);
  return sm ? Math.ceil(Number(sm[0]) / 2) : 1;
};

const yearsNav = {
  label: 'Years',
  items: [
    ...page('1st Year', 'year-1/index', 'year-1'),
    ...page('2nd Year', 'year-2/index', 'year-2'),
    ...page('3rd Year', 'year-3/index', 'year-3'),
    ...page('4th Year', 'year-4/index', 'year-4'),
  ],
};

// One top-level group per subject; Sidebar.astro shows only the current one.
const tree = [];
for (const file of fs.readdirSync('plans').filter((f) => f.endsWith('.json')).sort()) {
  const p = JSON.parse(fs.readFileSync(`plans/${file}`, 'utf8'));
  const yearSlug = `year-${getYearNum(p)}`;
  const isShared = Boolean(p.sharedBranches?.length) || !p.branch;
  const base = isShared
    ? `${yearSlug}/shared/${p.subject}`
    : `${yearSlug}/${p.branch}/${p.semester}/${p.subject}`;
  const branches = [p.branchTitle || p.branch, ...(p.sharedBranches || []).map((b) => b.branchTitle || b.branch)].filter(Boolean);
  const branchLabel = [...new Set(branches)].join(' / ');
  const periodLabel = p.year ? formatYear(p.year) : p.semester;
  const regLabel = p.regulation ? ` · ${p.regulation}` : '';
  tree.push({
    label: `${p.title} (${branchLabel}, ${periodLabel}${regLabel})`,
    items: [
      ...page('Overview', `${base}/index`, base),
      ...p.units.map((u) => ({
        label: u.title,
        items: [
          ...u.topics.map((t) => `${base}/${u.slug}/${t.slug}`).filter(exists),
          ...page('PYQs', `${base}/${u.slug}/pyqs`),
        ],
      })),
      ...page('Question papers', `${base}/pyqs`),
    ],
  });
}

export default defineConfig({
  // Astro 7 defaults to a processor that skips remark/rehype plugins, so select unified.
  markdown: { processor: unified({ remarkPlugins: [remarkMath], rehypePlugins: [rehypeKatex] }) },
  integrations: [
    mermaid({ autoTheme: true, mermaidConfig: { flowchart: { nodeSpacing: 28, rankSpacing: 34 } } }), // must come before starlight
    starlight({
      title: 'Study Notes',
      components: {
        SiteTitle: './src/components/SiteTitle.astro',
        Sidebar: './src/components/Sidebar.astro',
        PageTitle: './src/components/PageTitle.astro',
      },
      expressiveCode: { minSyntaxHighlightingColorContrast: 7, styleOverrides: { borderRadius: '.6rem', borderColor: 'var(--border-subtle)' } },
      customCss: [
        '@fontsource-variable/figtree',
        '@fontsource-variable/bricolage-grotesque',
        'katex/dist/katex.min.css', './src/styles/custom.css'],
      sidebar: [yearsNav, ...tree],
    }),
  ],
});
