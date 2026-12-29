"""Report terms that more than one project file uses and GLOSSARY.md does not define.

A term belongs in the glossary when more than one project uses it.  Nothing else in
this repository detects that, so a cross-project term stays in one project's own
terms section until a person happens to read two project files and notice.  This
check turns that into a list.

It reports.  It never gates:  it always exits zero and it writes nothing.

What it cannot do, and why the context lines are printed:  it cannot tell whether
two files mean the same thing by a term.  "Proposal" appears in two project files
and means a staged board proposal in one and a request for proposal in the other.
Only a reader can see that.  It also catches only acronym-shaped tokens, so a
lower-case term such as lane, pass, or solidity will never appear here.

Usage:
    python tools/check_terms.py
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GLOSSARY = ROOT / "GLOSSARY.md"

# An acronym-shaped token:  two to eight characters, at least two of them capital
# letters, and capitals at least half of the letters.  This catches ERCOT, O&M,
# HE4.5, and mixed forms such as EoR, while excluding ordinary capitalized words
# and long internal-capital names such as LectricWind.
TOKEN = re.compile(r"\b[A-Za-z][A-Za-z0-9&.\-]{1,7}\b")

# Tokens that match the shape but are not domain terms.  Removing an entry here is
# harmless;  it only means the token is reported as a candidate again.
IGNORE = {"US", "USA", "UK", "EU", "AM", "PM", "OK", "AI", "ID", "TV", "PC"}

FENCE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]*`")


def split_front_matter(text):
    """Return the body, dropping front matter so that keywords are not counted."""
    if not text.startswith("---\n"):
        return text
    end = text.find("\n---\n", 4)
    if end == -1:
        return text
    return text[end + 5:]


def strip_code(text):
    """Drop fenced blocks and inline code, where ids and format strings live."""
    text = FENCE.sub(" ", text)
    return INLINE_CODE.sub(" ", text)


def is_acronym(token):
    letters = [c for c in token if c.isalpha()]
    if not letters:
        return False
    caps = [c for c in letters if c.isupper()]
    return len(caps) >= 2 and len(caps) * 2 >= len(letters)


def project_files():
    for path in sorted(ROOT.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            continue
        if not re.search(r"^project:", text[4:text.find("\n---\n", 4) + 1], re.MULTILINE):
            continue
        yield path, strip_code(split_front_matter(text))


def glossary_terms():
    if not GLOSSARY.exists():
        return set()
    headings = re.findall(r"^##\s+(.+?)\s*$", GLOSSARY.read_text(encoding="utf-8"), re.MULTILINE)
    return {h.strip().lower() for h in headings}


def first_context(body, token):
    """One trimmed line showing the token in use."""
    for line in body.splitlines():
        if re.search(r"\b" + re.escape(token) + r"\b", line):
            line = line.strip().lstrip("-").strip()
            return line if len(line) <= 100 else line[:97].rstrip() + "..."
    return ""


def main():
    defined = glossary_terms()
    seen = {}

    for path, body in project_files():
        for raw in TOKEN.findall(body):
            token = raw.strip(".-")
            if len(token) < 2 or not is_acronym(token):
                continue
            if token.upper() in IGNORE or token.lower() in defined:
                continue
            seen.setdefault(token, {})[path.name] = body

    candidates = {t: files for t, files in seen.items() if len(files) >= 2}

    print("Terms used in more than one project file and not defined in GLOSSARY.md")
    print()

    if not candidates:
        print("None.  Every cross-project acronym in the project files is defined.")
    else:
        for token in sorted(candidates, key=str.lower):
            files = candidates[token]
            print(f"{token}  ({len(files)} project files)")
            for name in sorted(files):
                context = first_context(files[name], token)
                print(f"    {name}: {context}" if context else f"    {name}")
            print()

    print("Report only.  A candidate is not necessarily a glossary term:  two files")
    print("can use one token for different things, and only a reader can tell.")
    print("Lower-case terms are never reported, because this check looks for")
    print("acronym-shaped tokens alone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
