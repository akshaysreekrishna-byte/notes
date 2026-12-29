const files = import.meta.glob('../../plans/*.json', { eager: true, import: 'default' });
const formatYear = (s) => String(s ?? '').replace(/\b[a-z]/g, (c) => c.toUpperCase());
const getYearNum = (p) => {
  if (p.year) {
    const m = String(p.year).match(/[1-4]/);
    if (m) return Number(m[0]);
  }
  const sm = String(p.semester ?? '').match(/\d+/);
  return sm ? Math.ceil(Number(sm[0]) / 2) : null;
};

export const plans = Object.values(files).map((p) => {
  const yearNum = getYearNum(p);
  const yearSlug = yearNum ? `year-${yearNum}` : 'year-1';
  const isShared = Boolean(p.sharedBranches?.length) || !p.branch;
  const base = isShared
    ? `${yearSlug}/shared/${p.subject}`
    : `${yearSlug}/${p.branch}/${p.semester}/${p.subject}`;
  const branches = [p.branchTitle || p.branch, ...(p.sharedBranches || []).map((b) => b.branchTitle || b.branch)].filter(Boolean);
  const branchesLabel = [...new Set(branches)].join(' / ');
  const periodTitle = p.year ? formatYear(p.year) : `Semester ${p.semester.replace('sem-', '')}`;
  const shortPeriod = p.year ? formatYear(p.year) : `Sem ${p.semester.replace('sem-', '')}`;
  return {
    ...p,
    base,
    branchesLabel,
    periodTitle,
    yearNum,
    name: `${shortPeriod}: ${p.title}`,
  };
});

export const planFor = (id) => plans.find((p) => id === p.base || id.startsWith(p.base + '/'));

export const branchTitleFor = (slug) => {
  for (const p of plans) {
    if (p.branch === slug && p.branchTitle) return p.branchTitle;
    const shared = (p.sharedBranches || []).find((b) => b.branch === slug);
    if (shared?.branchTitle) return shared.branchTitle;
  }
  return slug.toUpperCase();
};
