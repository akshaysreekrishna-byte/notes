const files = import.meta.glob('../../plans/*.json', { eager: true, import: 'default' });
export const plans = Object.values(files).map((p) => {
  const branches = [p.branchTitle, ...(p.sharedBranches || []).map((b) => b.branchTitle || b.branch)].filter(Boolean);
  const branchesLabel = [...new Set(branches)].join(' / ');
  return {
    ...p,
    base: `${p.branch}/${p.semester}/${p.subject}`,
    branchesLabel,
    name: `Sem ${p.semester.replace('sem-', '')}: ${p.title}`,
  };
});
export const planFor = (id) => plans.find((p) => id === p.base || id.startsWith(p.base + '/'));
