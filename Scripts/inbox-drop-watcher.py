#!/usr/bin/env python3
"""
Drop Zone Watcher
Watches ~/Desktop/DROP HERE/ for new files.
Copies them to the vault's 00-Inbox/Drop/ folder, then tries
to auto-route based on filename keyword rules.
Unmatched files stay in Drop Zone for manual assignment.

Setup:
  1. Create ~/Desktop/DROP HERE/ on your desktop
  2. Update VAULT path below to point to your vault
  3. Customize RULES with your own keyword-to-folder mappings
  4. Run: python3 inbox-drop-watcher.py
  5. (Optional) Set up as a LaunchAgent for auto-start on login
"""

import shutil
import time
import logging
from pathlib import Path
from datetime import datetime

# ── Config ────────────────────────────────────────────────────────────────────
DESKTOP_DROP = Path.home() / "Desktop/DROP HERE"
VAULT        = Path.home() / "path/to/your/vault"  # <-- UPDATE THIS
DROP_ZONE    = VAULT / "00-Inbox/Drop"
LOG_FILE     = VAULT / "Scripts/inbox-drop-watcher.log"
POLL_SECONDS = 5

# ── Routing Rules ─────────────────────────────────────────────────────────────
# Each rule: (list of keyword triggers, destination folder relative to vault)
# Keywords matched against lowercase filename. First match wins.
# Customize these for your vault structure!
RULES = [
    (['resume', 'cv', 'cover letter'],
        '01-Personal/Resume'),

    (['cert', 'certificate', 'certification', 'credential'],
        '06-Atlas/Certifications'),

    (['transcript', 'diploma', 'dd214'],
        '06-Atlas/Important-Documents'),

    (['tax', 'invoice', 'receipt', 'insurance'],
        '06-Atlas/Important-Documents'),

    # Add your own rules here:
    # (['keyword1', 'keyword2'],
    #     'folder/path/relative/to/vault'),
]

# ── Logging ───────────────────────────────────────────────────────────────────
logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format='%(asctime)s  %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
)

def log(msg):
    logging.info(msg)
    print(msg)

# ── Routing ───────────────────────────────────────────────────────────────────
def find_destination(filename: str):
    """Return vault-relative destination Path, or None if no rule matches."""
    name_lower = filename.lower()
    for keywords, dest in RULES:
        if any(kw in name_lower for kw in keywords):
            return VAULT / dest
    return None

def route_file(src: Path):
    """Try to route a file from Drop Zone to its destination."""
    dest_folder = find_destination(src.name)

    if dest_folder is None:
        log(f"  No rule matched '{src.name}' -- stays in Drop Zone")
        return

    dest_folder.mkdir(parents=True, exist_ok=True)
    dest = dest_folder / src.name

    # Avoid overwriting -- append timestamp if collision
    if dest.exists():
        stem = src.stem
        suffix = src.suffix
        ts = datetime.now().strftime('%Y%m%d-%H%M%S')
        dest = dest_folder / f"{stem}_{ts}{suffix}"

    shutil.move(str(src), str(dest))
    log(f"  '{src.name}' -> {dest_folder.relative_to(VAULT)}")

# ── Watcher ───────────────────────────────────────────────────────────────────
def watch():
    DROP_ZONE.mkdir(parents=True, exist_ok=True)
    seen = set()

    log(f"Watching {DESKTOP_DROP}")
    log(f"   Drop Zone: {DROP_ZONE.relative_to(VAULT)}")

    while True:
        try:
            if not DESKTOP_DROP.exists():
                time.sleep(POLL_SECONDS)
                continue

            current = {
                p for p in DESKTOP_DROP.iterdir()
                if p.is_file() and not p.name.startswith('.')
            }

            new_files = current - seen

            for src in sorted(new_files):
                log(f"New file detected: {src.name}")

                # Brief pause -- let the copy finish before we touch it
                time.sleep(1)

                dest = DROP_ZONE / src.name
                if dest.exists():
                    stem = src.stem
                    suffix = src.suffix
                    ts = datetime.now().strftime('%Y%m%d-%H%M%S')
                    dest = DROP_ZONE / f"{stem}_{ts}{suffix}"

                shutil.copy2(str(src), str(dest))
                log(f"  Copied to Drop Zone: {dest.name}")

                route_file(dest)

            seen = current

        except Exception as e:
            log(f"  Error: {e}")

        time.sleep(POLL_SECONDS)

if __name__ == "__main__":
    watch()
