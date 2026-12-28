@AGENTS.md

## Claude Code specific

- Run `python tools/make_index.py` and show the `INDEX.md` diff before committing a
  change to any project file.
- `tools/check_freshness.py` runs from this surface, which can see every repository
  under `C:\github`.  A chat session holding only this folder cannot run it.
