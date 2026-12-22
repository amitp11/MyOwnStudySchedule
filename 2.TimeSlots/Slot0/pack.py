import re, sys, shutil
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent  # Study folder, where Slot1..Slot4 live
MARGIN = 30  # minutes before/after a slot that still counts as "near"
AUTO_DAYS = {0, 1, 2, 3, 4}  # Mon=0 ... Sun=6

LINE = re.compile(
    r"(\d{1,2})(?::(\d{2}))?\s*(am|pm)?\s*-\s*(\d{1,2})(?::(\d{2}))?\s*(am|pm)?\s+(.+)",
    re.I)

def to_min(h, m, ap):
    h = int(h) % 12
    if ap and ap.lower() == "pm":
        h += 12
    return h * 60 + int(m or 0)

def parse_schedule():
    slots = []
    text = (BASE / "schedule.md").read_text(encoding="utf-8")
    for line in text.splitlines():
        line = re.sub(r"^[\s>\-\*\+\|\d\.\)\[\]xX]*?(?=\d{1,2}\s*(:\d{2})?\s*(am|pm)?\s*-)", "", line, flags=re.I)
        line = line.replace("**", "").replace("__", "").replace("|", " ").replace("`", "").strip()
        m = LINE.match(line)
        if not m:
            continue
        h1, m1, a1, h2, m2, a2, name = m.groups()
        end = to_min(h2, m2, a2)
        start = to_min(h1, m1, a1 or a2)
        if start > end:
            start -= 12 * 60
        slots.append((name.strip(), start, end))
    return slots

def near(slots, now):
    return [s for s in slots if s[1] - MARGIN <= now <= s[2] + MARGIN]

def choose(options):
    for i, s in enumerate(options, 1):
        print(f"  {i}. {s[0]}")
    while True:
        c = input("Which slot? (number): ").strip()
        if c.isdigit() and 1 <= int(c) <= len(options):
            return options[int(c) - 1]

def main():
    slots = parse_schedule()
    if not slots:
        sys.exit("No valid slots found in schedule.txt")
    t = datetime.now()
    now = t.hour * 60 + t.minute
    is_workday = t.weekday() in AUTO_DAYS
    matches = near(slots, now) if is_workday else []

    if len(matches) == 1:
        slot = matches[0]
        print(f"Auto-selected {slot[0]}")
    elif len(matches) > 1:
        print("Between slots, pick one:")
        slot = choose(matches)
    else:
        print("Weekend, pick one:" if not is_workday else "Not near any slot, pick one:")
        slot = choose(slots)

    folder = ROOT / slot[0]
    if not folder.is_dir():
        sys.exit(f"Folder not found: {folder}")

    zip_path = BASE / f"{slot[0]}.zip"
    if zip_path.exists():
        zip_path.unlink()
    shutil.make_archive(str(BASE / slot[0]), "zip", folder)
    print(f"Created {zip_path.name}")

main()
input("Press Enter to close...")