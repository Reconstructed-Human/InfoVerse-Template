---
tags: [dashboard, grimoire]
cssclasses: [home-dashboard]
---
# THE BLACK GRIMOIRE

```dataviewjs
const wrap = dv.container.createEl('div');

// ── Header ──────────────────────────────────────────────────
const header = wrap.createEl('div', { cls: 'dash-header' });
header.createEl('div', { cls: 'dash-title', text: 'THE BLACK GRIMOIRE' });
const now = new Date();
const dateStr = now.toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' });
header.createEl('div', { cls: 'dash-header-date', text: dateStr });

// ── Status Bar ───────────────────────────────────────────────
const totalNotes = dv.pages('!"Templates"').length;
const unprocessed = dv.pages('"00-Inbox/Fleeting-Notes"').where(p => p.status === 'unprocessed').length;
const activeProjects = dv.pages('"01-Personal/Projects" OR "02-School/Projects" OR "03-Work/Projects"').where(p => p.dashboard === true && p.status !== 'on-hold').length;

const bar = wrap.createEl('div', { cls: 'dash-status-bar' });
const barStats = [
  { icon: '📝', value: totalNotes, label: 'Notes' },
  { icon: '📥', value: unprocessed, label: 'Inbox' },
  { icon: '🚀', value: activeProjects, label: 'Projects' },
];
for (const s of barStats) {
  const item = bar.createEl('div', { cls: 'status-item' });
  item.createEl('span', { cls: 'status-icon', text: s.icon });
  item.createEl('span', { cls: 'status-value', text: String(s.value) });
  item.createEl('span', { cls: 'status-label', text: s.label });
}

// ── Quote of the Day (ZenQuotes API, cached daily) ──────────
const todayISO = now.getFullYear() + '-' + String(now.getMonth()+1).padStart(2,'0') + '-' + String(now.getDate()).padStart(2,'0');
const cacheKey = 'grimoire-quote-' + todayISO;
let quote = '', author = '';

const cached = localStorage.getItem(cacheKey);
if (cached) {
  try {
    const parsed = JSON.parse(cached);
    quote = parsed.q || '';
    author = parsed.a || '';
  } catch (e) { /* ignore */ }
}

if (!quote) {
  // Optional: filter out quotes matching specific keywords
  // const FILTER = /\b(keyword1|keyword2)\b/i;
  try {
    for (let attempt = 0; attempt < 4; attempt++) {
      const url = attempt === 0 ? 'https://zenquotes.io/api/today' : 'https://zenquotes.io/api/random';
      const resp = await requestUrl({ url: url, throw: false });
      if (resp.status !== 200) continue;
      const data = resp.json;
      if (!Array.isArray(data) || !data[0] || !data[0].q) continue;
      const q = data[0].q, a = data[0].a;
      // if (FILTER.test(q) || FILTER.test(a)) continue;  // uncomment to enable filtering
      quote = q; author = a;
      localStorage.setItem(cacheKey, JSON.stringify({ q: q, a: a }));
      break;
    }
  } catch (e) { /* fall through to local fallback */ }
}

// Fallback: local Quotes.md if the fetch failed
if (!quote) {
  const qFile = app.vault.getAbstractFileByPath('06-Atlas/Quotes.md');
  if (qFile) {
    const qContent = await app.vault.read(qFile);
    const lines = qContent.split('\n')
      .map(l => l.replace(/^[-*]\s+/, '').replace(/^>\s*/, '').trim())
      .filter(l => l && !l.startsWith('#') && !l.startsWith('---') && !l.startsWith('tags:') && l !== '---');
    if (lines.length > 0) {
      const start = new Date(now.getFullYear(), 0, 0);
      const dayOfYear = Math.floor((now - start) / (1000*60*60*24));
      quote = lines[dayOfYear % lines.length];
    }
  }
}

const quoteRow = wrap.createEl('div');
quoteRow.style.cssText = 'display:flex;justify-content:center;margin:8px 0 12px;';
const quoteCard = quoteRow.createEl('div');
quoteCard.style.cssText = 'background:var(--background-secondary);border:0.5px solid var(--background-modifier-border);border-radius:12px;padding:14px 20px;max-width:560px;text-align:center;';
quoteCard.createEl('div', { text: 'Quote of the Day', attr: { style: 'font-size:10px;color:var(--text-muted);letter-spacing:0.08em;text-transform:uppercase;margin-bottom:6px;' } });
quoteCard.createEl('div', {
  text: quote || '(could not fetch — check connection)',
  attr: { style: 'font-size:14px;font-style:italic;color:' + (quote ? 'var(--text-normal)' : 'var(--text-faint)') + ';line-height:1.5;' }
});
if (author) {
  quoteCard.createEl('div', {
    text: '— ' + author,
    attr: { style: 'font-size:11px;color:var(--text-muted);margin-top:8px;' }
  });
}

// ── Domain Cards ─────────────────────────────────────────────
wrap.createEl('div', { cls: 'dash-section-label', text: 'Domains' });

const domains = [
  { icon: '📥', bg: 'rgba(142,142,147,0.15)', color: '#8e8e93', label: 'Inbox', tags: 'Capture · Fleeting', file: '00-Inbox/Inbox Hub' },
  { icon: '👤', bg: 'rgba(52,199,89,0.15)', color: '#34c759', label: 'Personal', tags: 'Projects · Reviews', file: '01-Personal/Personal Hub' },
  { icon: '🎓', bg: 'rgba(88,86,214,0.15)', color: '#5856d6', label: 'School', tags: 'Courses · Notes', file: '02-School/School Hub' },
  { icon: '💼', bg: 'rgba(48,120,210,0.15)', color: '#3078d2', label: 'Work', tags: 'Projects · Contacts', file: '03-Work/Work Hub' },
  { icon: '🍎', bg: 'rgba(255,59,48,0.15)', color: '#ff3b30', label: 'Professional', tags: 'Skills · Growth', file: '04-Professional/Professional Hub' },
  { icon: '📷', bg: 'rgba(52,199,89,0.15)', color: '#30b94d', label: 'Hobbies', tags: 'Projects · Fun', file: '05-Hobbies/Hobbies Hub' },
  { icon: '🗺️', bg: 'rgba(142,142,147,0.15)', color: '#8e8e93', label: 'Atlas', tags: 'Reference · Docs', file: '06-Atlas/Atlas Hub' },
];

const grid = wrap.createEl('div', { cls: 'domain-grid' });
for (const d of domains) {
  const card = grid.createEl('a', { cls: 'domain-card' });
  card.style.position = 'relative';
  const iconWrap = card.createEl('div', { cls: 'domain-icon-wrap' });
  iconWrap.style.background = d.bg;
  iconWrap.createEl('span', { text: d.icon }).style.fontSize = '22px';
  if (d.badge && d.badge > 0) {
    const badge = card.createEl('span', { text: String(d.badge) });
    badge.style.cssText = 'position:absolute;top:-6px;right:-6px;background:#e05050;color:white;border-radius:10px;font-size:10px;font-weight:700;padding:2px 6px;min-width:18px;text-align:center;line-height:14px;';
  }
  const body = card.createEl('div', { cls: 'domain-card-body' });
  body.createEl('div', { cls: 'domain-card-name', text: d.label });
  body.createEl('div', { cls: 'domain-card-tags', text: d.tags });
  card.addEventListener('click', (e) => {
    e.preventDefault();
    app.workspace.openLinkText(d.file, '', false);
  });
}

// ── Quick Actions ────────────────────────────────────────────
const actions = wrap.createEl('div', { cls: 'quick-actions' });

const bdBtn = actions.createEl('a', { cls: 'qa-btn qa-btn-accent' });
bdBtn.createEl('span', { text: 'Brain Dump' });
bdBtn.addEventListener('click', (e) => {
  e.preventDefault();
  app.workspace.openLinkText('00-Inbox/Brain Dump', '', false);
});

const reviewBtn = actions.createEl('a', { cls: 'qa-btn' });
reviewBtn.createEl('span', { text: 'Weekly Review' });
reviewBtn.addEventListener('click', (e) => {
  e.preventDefault();
  app.workspace.openLinkText('01-Personal/Weekly-Reviews/Weekly Reviews Hub', '', false);
});

const searchRow = wrap.createEl('div', { cls: 'quick-actions' });
searchRow.style.marginTop = '8px';
const input = searchRow.createEl('input');
input.setAttribute('placeholder', 'Search vault...');
input.setAttribute('type', 'text');
input.style.cssText = 'flex:1;padding:9px 14px;border-radius:10px;border:1px solid var(--background-modifier-border);background:var(--background-secondary);color:var(--text-normal);font-size:13px;font-family:inherit;';
const searchBtn = searchRow.createEl('button', { text: 'Search' });
searchBtn.style.cssText = 'padding:9px 16px;border-radius:10px;background:var(--background-secondary);border:1px solid var(--background-modifier-border);color:var(--text-normal);cursor:pointer;font-size:13px;font-weight:600;font-family:inherit;';
const runSearch = () => { const q = input.value.trim(); if (q) app.internalPlugins.getPluginById('global-search')?.instance?.openGlobalSearch(q); };
searchBtn.addEventListener('click', runSearch);
input.addEventListener('keydown', (e) => { if (e.key === 'Enter') runSearch(); });

// ── Projects ─────────────────────────────────────────────────
wrap.createEl('div', { cls: 'dash-section-label', text: 'Projects' }).style.marginTop = '20px';

const statusCycle = ['not-started', 'working', 'completed', 'late'];
const statusLabels = { 'not-started': 'Not Started', 'working': 'Working', 'completed': 'Completed', 'late': 'Late' };
const statusColors = {
  'not-started': { bg: 'rgba(142,142,147,0.15)', color: '#8e8e93' },
  'working': { bg: 'rgba(48,120,210,0.15)', color: '#3078d2' },
  'completed': { bg: 'rgba(52,199,89,0.15)', color: '#34c759' },
  'late': { bg: 'rgba(255,59,48,0.15)', color: '#ff3b30' },
};

const projects = dv.pages('"01-Personal/Projects" OR "02-School/Projects" OR "03-Work/Projects"')
  .where(p => p.dashboard === true && !p.file.name.includes('Hub') && p.status !== 'on-hold')
  .sort(p => p.deadline, 'asc');

const table = wrap.createEl('div', { cls: 'projects-table' });

const headerRow = table.createEl('div', { cls: 'project-row project-header' });
headerRow.createEl('span', { text: 'Project' });
headerRow.createEl('span', { text: 'Status' });
headerRow.createEl('span', { text: 'Due Date' });
headerRow.createEl('span', { text: 'Delete' });

for (const p of projects) {
  const row = table.createEl('div', { cls: 'project-row' });

  const nameEl = row.createEl('a', { cls: 'project-name', text: p.file.name });
  nameEl.addEventListener('click', (e) => {
    e.preventDefault();
    app.workspace.openLinkText(p.file.path, '', false);
  });

  const isPastDue = p.deadline && new Date(p.deadline) < new Date(new Date().toDateString());
  const curStatus = isPastDue && p.status !== 'completed'
    ? 'late'
    : (p.status && statusLabels[p.status] ? p.status : 'not-started');
  const sc = statusColors[curStatus];
  const statusBtn = row.createEl('button', { cls: 'project-status-btn', text: statusLabels[curStatus] });
  statusBtn.style.background = sc.bg;
  statusBtn.style.color = sc.color;
  statusBtn.addEventListener('click', async () => {
    const current = statusBtn.dataset.status || curStatus;
    const next = statusCycle[(statusCycle.indexOf(current) + 1) % statusCycle.length];
    const raw = await app.vault.adapter.read(p.file.path);
    const updated = raw.match(/^status:/m)
      ? raw.replace(/^status:.*$/m, `status: ${next}`)
      : raw.replace(/^---/, `---\nstatus: ${next}`);
    await app.vault.adapter.write(p.file.path, updated);
    statusBtn.dataset.status = next;
    statusBtn.textContent = statusLabels[next];
    const nc = statusColors[next];
    statusBtn.style.background = nc.bg;
    statusBtn.style.color = nc.color;
    new Notice(`${p.file.name} → ${statusLabels[next]}`);
  });

  let due = '—';
  if (p.deadline) {
    const d = new Date(p.deadline);
    if (!isNaN(d)) {
      const y = d.getFullYear();
      const mo = String(d.getMonth() + 1).padStart(2, '0');
      const dy = String(d.getDate()).padStart(2, '0');
      due = `${y}-${mo}-${dy}`;
    } else {
      due = String(p.deadline);
    }
  }
  row.createEl('span', { cls: 'project-due', text: due });

  const delBtn = row.createEl('button', { cls: 'project-delete-btn', text: '×' });
  delBtn.addEventListener('click', async () => {
    const file = app.vault.getAbstractFileByPath(p.file.path);
    if (file) await app.vault.delete(file);
    row.remove();
    new Notice(p.file.name + ' deleted');
  });
}
```
