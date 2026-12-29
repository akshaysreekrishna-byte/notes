const KEY = 'revised';
const read = () => { try { return new Set(JSON.parse(localStorage.getItem(KEY)) ?? []); } catch { return new Set(); } };
const here = location.pathname;
const button = document.querySelector('[data-revised]');
function paint() {
  const done = read();
  document.querySelectorAll('.sidebar-content a[href]').forEach((a) => a.classList.toggle('revised', done.has(a.pathname)));
  document.querySelectorAll('.sidebar-content details').forEach((d) => {
    const topics = [...d.querySelectorAll('a[href]')].filter((a) => !/\/pyqs(?:-[a-z0-9-]+)?\/$/.test(a.pathname) && !/\/year-[1-4]\/?$/.test(a.pathname));
    const label = d.querySelector('summary .group-label') ?? d.querySelector('summary span');
    if (!label || !topics.length) return;
    label.dataset.name ??= label.textContent.trim();
    label.textContent = `${label.dataset.name} (${topics.filter((a) => done.has(a.pathname)).length}/${topics.length})`;
  });
  if (button) {
    button.setAttribute('aria-pressed', done.has(here));
    button.textContent = done.has(here) ? 'Revised ✓' : 'Mark topic revised';
  }
}
button?.addEventListener('click', () => {
  const done = read();
  done.has(here) ? done.delete(here) : done.add(here);
  try { localStorage.setItem(KEY, JSON.stringify([...done])); } catch {}
  paint();
});
document.querySelector('[data-quick]')?.addEventListener('click', (e) => {
  e.currentTarget.setAttribute('aria-pressed', document.documentElement.classList.toggle('quick'));
});
paint();
document.querySelectorAll('.sl-markdown-content table').forEach((t) => {
  t.classList.toggle('short-col', [...t.rows].every((r) => (r.cells[0]?.textContent.length ?? 0) <= 22));
});
// Click or press Enter on a diagram to enlarge; <dialog> handles Escape and focus
function zoom(target) {
  const pre = target.closest?.('pre.mermaid');
  const svg = pre?.querySelector('svg');
  if (!svg) return;
  const d = document.createElement('dialog');
  d.className = 'zoom';
  d.innerHTML = '<form method="dialog"><button>Close</button></form>';
  d.append(svg.cloneNode(true));
  d.addEventListener('close', () => d.remove());
  document.body.append(d);
  d.showModal();
}
document.addEventListener('click', (e) => zoom(e.target));
document.addEventListener('keydown', (e) => { if (e.key === 'Enter') zoom(e.target); });
document.querySelectorAll('pre.mermaid').forEach((p) => (p.tabIndex = 0));
