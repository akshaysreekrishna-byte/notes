const files = import.meta.glob('../../plans/*.json', { eager: true, import: 'default' });
const formatYear = (s) => String(s ?? '').replace(/\b[a-z]/g, (c) => c.toUpperCase());
const getYearNum = (p) => {
  if (p.year) {
    const m = String(p.year).match(/[1-4]/);
    if (m) return Number(m[0]);
  }
  const sem = p.semester || p.sharedBranches?.find((b) => b?.semester)?.semester || '';
  const sm = String(sem).match(/\d+/);
  return sm ? Math.ceil(Number(sm[0]) / 2) : null;
};

const getBranchList = (p) => {
  const bySlug = new Map();
  const defaultSem = p.semester || '';
  if (p.branch) {
    bySlug.set(p.branch, {
      branch: p.branch,
      branchTitle: p.branchTitle || p.branch.toUpperCase(),
      semester: defaultSem,
    });
  }
  for (const b of p.sharedBranches || []) {
    if (!b?.branch) continue;
    const prev = bySlug.get(b.branch);
    bySlug.set(b.branch, {
      branch: b.branch,
      branchTitle: b.branchTitle || prev?.branchTitle || b.branch.toUpperCase(),
      semester: b.semester || prev?.semester || defaultSem,
    });
  }
  return [...bySlug.values()];
};

export const plans = Object.values(files).map((p) => {
  const yearNum = getYearNum(p);
  const yearSlug = yearNum ? `year-${yearNum}` : 'year-1';
  const isShared = Boolean(p.sharedBranches?.length) || !p.branch;
  const base = isShared
    ? `${yearSlug}/shared/${p.subject}`
    : `${yearSlug}/${p.branch}/${p.semester}/${p.subject}`;
  const branchList = getBranchList(p);
  const branchesLabel = branchList.map((b) => b.branchTitle).join(' / ');
  const periodTitle = p.year
    ? formatYear(p.year)
    : p.semester
      ? `Semester ${p.semester.replace('sem-', '')}`
      : yearNum ? `Year ${yearNum}` : '';
  const shortPeriod = p.year
    ? formatYear(p.year)
    : p.semester
      ? `Sem ${p.semester.replace('sem-', '')}`
      : yearNum ? `Year ${yearNum}` : '';
  return {
    ...p,
    base,
    branchList,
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
