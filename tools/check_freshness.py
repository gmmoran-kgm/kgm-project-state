"""Report where a project file is behind the repositories it names.

For each project file, reads the `repositories` list from its front matter and
the newest `Updated:` date from its sections, then reports each repository's most
recent commit and how many commits were made after that date.

This is a report and not a gate.  It always exits zero.

Each repository is looked for at the path recorded in the front matter.  Where that
path does not resolve, which is every path in a chat session because a chat reaches
the same folders at a different spelling, the repository's own name is looked for
beside this repository instead, and the path actually used is printed.  A
repository that is not reachable either way reports as not found.

Usage:
    python tools/check_freshness.py
"""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_index import ROOT, UPDATED, parse_front_matter, split_front_matter


def git(repo, *args):
    """Run git in repo.  Return stdout stripped, or None on any failure."""
    try:
        done = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True,
            text=True,
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if done.returncode != 0:
        return None
    return done.stdout.strip()


def resolve(repo):
    """Find a repository named in the front matter.

    Returns (path, used) where used is the path actually searched when it is not
    the recorded one, so a wrong match is visible rather than silent.
    """
    recorded = Path(repo)
    try:
        if recorded.is_dir():
            return recorded, None
    except OSError:
        pass
    # The recorded path is a Windows path.  A chat session reaches the same folder
    # under a different root, so fall back to the repository's own name beside this
    # one.  Split on both separators, since a backslash is an ordinary character
    # outside Windows.
    name = repo.replace("\\", "/").rstrip("/").rsplit("/", 1)[-1]
    if name:
        beside = ROOT.parent / name
        try:
            if beside.is_dir():
                return beside, beside
        except OSError:
            pass
    return None, None


def main():
    files = []
    for path in sorted(ROOT.glob("*.md")):
        fm_text, body = split_front_matter(path.read_text(encoding="utf-8"))
        if fm_text is None:
            continue
        fields = parse_front_matter(fm_text)
        if "project" not in fields:
            continue
        dates = UPDATED.findall(body)
        repos = fields.get("repositories") or []
        if isinstance(repos, str):
            repos = [repos]
        files.append((path.name, fields["project"], max(dates) if dates else None, repos))

    if not files:
        print("No project files found in", ROOT)
        return 0

    if git(ROOT, "rev-parse", "--git-dir") is None:
        print("NOTE: git is unavailable or this is not a repository.")
        print("Every repository below will report as unreadable.")
        print()

    for name, project, newest, repos in sorted(files, key=lambda f: f[1].lower()):
        print(f"{project}  ({name})")
        if newest is None:
            print("  no section carries an Updated: line, so nothing can be compared")
            print()
            continue
        print(f"  newest section date: {newest}")
        if not repos:
            print("  no repositories named.  The section date is the only signal.")
            print()
            continue
        for repo in repos:
            print(f"  {repo}")
            p, used = resolve(repo)
            if p is None:
                print("    path not found from here")
                continue
            if used is not None:
                print(f"    found at {used}")
            last = git(p, "log", "-1", "--format=%cI")
            if last is None:
                print("    not a readable git repository")
                continue
            since = git(p, "rev-list", "--count", f"--since={newest}", "HEAD")
            print(f"    last commit {last[:10]}, {since or '?'} commit(s) after {newest}")
        print()

    print("Report only.  A commit after a section date does not mean the section is")
    print("wrong, and a quiet repository does not mean the file is right.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
