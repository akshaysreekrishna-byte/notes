const files = import.meta.glob('../../plans/*.json', { eager: true, import: 'default' });
export const plans = Object.values(files).map((p) => ({ ...p, base: `${p.branch}/${p.semester}/${p.subject}`,
  name: `Sem ${p.semester.replace('sem-', '')}: ${p.title}` }));
export const planFor = (id) => plans.find((p) => id === p.base || id.startsWith(p.base + '/'));
