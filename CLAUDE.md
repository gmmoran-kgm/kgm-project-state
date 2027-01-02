@AGENTS.md

## Claude Code specific

- Run `python tools/make_index.py` and show the `INDEX.md` diff before committing a
  change to any project file.
- `tools/check_freshness.py` reports on every repository from this surface, which can
  see all of `C:\github`.  A chat session can run it too, and it reports there only on
  the repositories that session has mounted.
