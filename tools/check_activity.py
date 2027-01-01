"""Report activity files that do not meet the format in AGENTS.md.

Four rules govern an activity file, all of them real and none of them previously
checkable.  A person had to read the files to find a breach, which is how nine
slug mismatches went unnoticed until an audit on 1 January 2027.

1.  Front matter carries project, effort, chats, and updated.
2.  The file name and the effort name carry the same substantive words.  A
    conjunction or article may be dropped or kept.  Nothing else may be dropped,
    abbreviated, or expanded, because a session deriving one from the other
    otherwise lands on a name that does not exist and starts a second file for an
    effort that already has one.
3.  Sections run newest first, and the updated field matches the newest section
    date.
4.  Every section carries its three headings:  Done, Tried and not kept, and Where
    it stands.

It reports.  It never gates:  it always exits zero and it writes nothing.

What it cannot do.  It cannot tell whether a section's content is true, whether a
label describes what the chat actually contributed, or whether the chats list holds
one entry per chat, because nothing in a file identifies which chat wrote a section.
Those remain a reader's job.

Usage:
    python tools/check_activity.py
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ACTIVITY = ROOT / "activity"

FIELDS = ("project", "effort", "chats", "updated")
HEADINGS = ("**Done.**", "**Tried and not kept.**", "**Where it stands.**")

# Dropped or kept at the writer's discretion when a slug is derived from an effort
# name.  Every other word has to survive into the slug.
OPTIONAL = {"and", "or", "the", "a", "an", "of", "for", "to", "in", "on"}

SECTION = re.compile(r"^## (\d{4}-\d{2}-\d{2}), (.+)$", re.MULTILINE)


def slugify(name, drop_optional):
    tokens = re.sub(r"[^a-z0-9\- ]", "", name.lower()).split()
    if drop_optional:
        tokens = [t for t in tokens if t not in OPTIONAL]
    return "-".join(tokens)


def check(path):
    """Return a list of problems with one activity file."""
    text = path.read_text(encoding="utf-8")
    problems = []

    front = {}
    for field in FIELDS:
        match = re.search(rf"^{field}:\s*(.*)$", text, re.MULTILINE)
        if match is None or not match.group(1).strip():
            problems.append(f"front matter has no {field}")
        else:
            front[field] = match.group(1).strip()

    if "effort" in front:
        derived = (slugify(front["effort"], False), slugify(front["effort"], True))
        if path.stem not in derived:
            problems.append(
                f"file name and effort name disagree:  effort \"{front['effort']}\" "
                f"derives to {derived[1]}"
            )

    sections = SECTION.findall(text)
    if not sections:
        problems.append("no dated sections")
        return problems

    dates = [date for date, _ in sections]
    if dates != sorted(dates, reverse=True):
        problems.append(f"sections are not newest first:  {', '.join(dates)}")
    if "updated" in front and front["updated"] != dates[0]:
        problems.append(
            f"updated is {front['updated']} and the newest section is {dates[0]}"
        )

    bodies = re.split(r"^## \d{4}-\d{2}-\d{2}, .+$", text, flags=re.MULTILINE)[1:]
    for (date, label), body in zip(sections, bodies):
        missing = [h.strip("*.") for h in HEADINGS if h not in body]
        if missing:
            problems.append(
                f"section {date}, {label} is missing:  {', '.join(missing)}"
            )

    return problems


def main():
    files = sorted(ACTIVITY.rglob("*.md")) if ACTIVITY.is_dir() else []
    if not files:
        print("No activity files found.  Nothing to check.")
        return 0

    reported = 0
    for path in files:
        problems = check(path)
        if problems:
            reported += 1
            print(path.relative_to(ROOT).as_posix())
            for problem in problems:
                print(f"    {problem}")
            print()

    print(f"Checked {len(files)} activity file(s).  {reported} with problems.")
    print()
    print("Report only.  It cannot tell whether a section is true, whether a label")
    print("describes what the chat contributed, or whether the chats list holds one")
    print("entry per chat.  Those remain a reader's job.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
