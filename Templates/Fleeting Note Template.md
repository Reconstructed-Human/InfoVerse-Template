---
created: {{date:YYYY-MM-DD HH:mm}}
type: fleeting
status: unprocessed
tags: [fleeting]
---
# Fleeting: {{title}}

```dataviewjs
const f = app.vault.getAbstractFileByPath(dv.current().file.path);
const s = dv.current().status || "unprocessed";
const next = {unprocessed:"working", working:"processed", processed:"unprocessed"};
const cfg = {
  unprocessed: {label:"Unprocessed", bg:"#c0392b18", color:"#c0392b", border:"#c0392b50"},
  working: {label:"Working", bg:"#2980b918", color:"#2980b9", border:"#2980b950"},
  processed: {label:"Processed", bg:"#27ae6018", color:"#27ae60", border:"#27ae6050"}
};
const c = cfg[s] || cfg.unprocessed;
const btn = dv.container.createEl("button", {text: c.label,
  attr:{style:`cursor:pointer;padding:3px 12px;border-radius:5px;font-size:0.82em;font-weight:600;background:${c.bg};color:${c.color};border:1px solid ${c.border};`}
});
btn.addEventListener("click", async ()=>{
  await app.fileManager.processFrontMatter(f, fm=>{fm.status = next[s] || "unprocessed";});
});
```

## The Thought


## Context
*Where were you / what prompted this?*

## Process By
{{date+2d:YYYY-MM-DD}}

---
*Develop into a permanent note or delete.*
