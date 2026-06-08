# InfoVerse — Obsidian Vault Template

A full-featured Obsidian vault starter with a dynamic dashboard, project tracker, daily quote, file drop automation, and a clean domain-based folder structure. No paid plugins required.

![Obsidian](https://img.shields.io/badge/Obsidian-7C3AED?logo=obsidian&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

---

## What You Get

- **"The Black Grimoire" Dashboard** — A single `dataviewjs` homepage with:
  - Live vault stats (note count, inbox items, active projects)
  - Quote of the Day (ZenQuotes API with local fallback)
  - Clickable domain card grid
  - Quick action buttons (Brain Dump, Weekly Review)
  - Integrated search bar
  - Projects table with clickable status cycling and auto-late detection

- **Domain-Based Folder Structure** — 7 top-level folders for life domains (Inbox, Personal, School, Work, Professional, Hobbies, Atlas), each with a hub note

- **Templates** — Templater-ready templates for projects, fleeting notes, contacts, weekly reviews, and AI session logs

- **Desktop Drop Watcher** — Python script that monitors a desktop folder and auto-routes files into your vault based on filename keywords

- **CSS Snippet** — Card-based dashboard styling that works with any Obsidian theme

---

## Quick Start

### 1. Clone or Download

```bash
git clone https://github.com/Reconstructed-Human/InfoVerse-Template.git
```

Or download the ZIP and extract it.

### 2. Open as Vault

Open Obsidian, click "Open folder as vault", and select the `InfoVerse-Template` folder.

### 3. Install Required Plugins

Go to Settings > Community Plugins and install:

| Plugin | Purpose |
|--------|---------|
| **Dataview** | Powers the dashboard and all dynamic queries |
| **Templater** | Template system with prompts and date tokens |
| **Homepage** | Opens the dashboard on startup |

**Optional but recommended:** Buttons, Tasks, Calendar, Periodic Notes, QuickAdd, Tag Wrangler

### 4. Configure Homepage

1. Settings > Homepage
2. Set homepage to `THE BLACK GRIMOIRE`
3. Enable "Refresh Dataview" so stats update on open

### 5. Enable CSS Snippet

1. Settings > Appearance > CSS Snippets
2. Enable `infoverse-cards`

### 6. Customize

- **Rename domains** — Change folder names and update the `domains` array in `THE BLACK GRIMOIRE.md`
- **Add your own domain folders** — Create new folders, add hub notes, and add cards to the dashboard
- **Edit routing rules** — Open `Scripts/inbox-drop-watcher.py` and customize the `RULES` list
- **Add quotes** — Edit `06-Atlas/Quotes.md` for offline fallback quotes
- **Filter quotes** — Uncomment the `FILTER` regex in the dashboard to skip quotes matching specific words

---

## Folder Structure

```
InfoVerse-Template/
  00-Inbox/              # Capture zone
    Brain Dump.md        # Voice/quick capture surface
    Inbox Hub.md         # Hub note
    Fleeting-Notes/      # Short-lived ideas
    Drop/                # File drop zone (auto-routed)
  01-Personal/           # Personal life
    Projects/
    Weekly-Reviews/
    AI-Session-Logs/
    Contacts/
  02-School/             # Academic (rename to your school)
    Projects/
    Course-Notes/
    Contacts/
  03-Work/               # Work life (rename to your org)
    Projects/
    Contacts/
  04-Professional/       # Professional development
  05-Hobbies/            # Creative projects & fun
  06-Atlas/              # Reference layer
    Archive/
    Certifications/
    Important-Documents/
    Quotes.md            # Local quote fallback
  Templates/             # Templater templates
  Scripts/               # Automation scripts
  THE BLACK GRIMOIRE.md  # Dashboard
```

---

## How the Dashboard Works

The entire dashboard is a single `dataviewjs` code block. No iframes, no extra plugins beyond Dataview.

**Components (top to bottom):**

1. **Header** — Vault title + today's date
2. **Status bar** — Live counts from Dataview queries
3. **Quote of the Day** — Fetches from [ZenQuotes](https://zenquotes.io) API, caches in `localStorage` (one API call per day). Falls back to `06-Atlas/Quotes.md` when offline
4. **Domain cards** — Clickable grid, one per folder. Navigates via `app.workspace.openLinkText()`
5. **Quick actions** — Buttons that open specific notes
6. **Search bar** — Hooks into Obsidian's built-in global search
7. **Projects table** — Queries all `Projects/` folders for notes with `dashboard: true`. Status button cycles `not-started -> working -> completed -> late` on click and writes back to frontmatter. Past-due projects auto-show as "late"

---

## Desktop Drop Watcher

A Python script that watches `~/Desktop/DROP HERE/` and auto-routes files into your vault.

### Setup

1. Create the folder: `mkdir ~/Desktop/DROP\ HERE`
2. Edit `Scripts/inbox-drop-watcher.py`:
   - Set `VAULT` to your vault's absolute path
   - Customize `RULES` with your keyword-to-folder mappings
3. Run it: `python3 Scripts/inbox-drop-watcher.py`

### How It Works

- Polls the desktop folder every 5 seconds
- Copies new files to `00-Inbox/Drop/`
- Matches filename against keyword rules (first match wins)
- Routes matched files to the destination folder
- Unmatched files stay in Drop Zone for manual triage
- Handles filename collisions by appending a timestamp

### Running on Login (macOS)

Create `~/Library/LaunchAgents/com.user.inbox-drop-watcher.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.user.inbox-drop-watcher</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>/path/to/your/vault/Scripts/inbox-drop-watcher.py</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
</dict>
</plist>
```

Then load it:
```bash
launchctl load ~/Library/LaunchAgents/com.user.inbox-drop-watcher.plist
```

---

## Project Tracking

To add a project to the dashboard:

1. Create a note in any `Projects/` folder using the Project Template
2. Set `dashboard: true` in the frontmatter
3. Set a `deadline` date
4. The project appears on the dashboard automatically
5. Click the status button to cycle through states

---

## Philosophy

- Every note belongs to a domain
- Every domain has a hub
- The dashboard links to every hub
- You should get from dashboard to any note in 2 clicks
- Capture fast (Brain Dump), process later (Weekly Review)
- Let automation handle filing when possible

---

## Requirements

- [Obsidian](https://obsidian.md) (free)
- [Dataview](https://github.com/blacksmithgu/obsidian-dataview) plugin (free)
- [Templater](https://github.com/SilentVoid13/Templater) plugin (free)
- [Homepage](https://github.com/mirnovov/obsidian-homepage) plugin (free)
- Python 3 (for drop watcher script, optional)

---

## License

MIT — use it, fork it, make it yours.
