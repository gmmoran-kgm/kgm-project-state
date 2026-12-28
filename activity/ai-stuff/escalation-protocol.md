---
project: AI Stuff
effort: Escalation protocol and cross-project state
chats: [Chat 1 - escalation protocol and cross-project state]
updated: 2026-12-28
---

# Escalation protocol and cross-project state

## What is being worked on

- Part 4 of the effort: the cross-project state repository.  Parts 1, 2, and 3 are
  finished, committed, deployed, and pushed, and they put the escalation protocol,
  the scope-of-change rules, and the rule placement rule into `kgm-agent-rules`.

## Where it stands

- `kgm-project-state` exists, with its ground rules, the shared glossary, the index
  generator, the freshness check, and six project files.
- `ai-stuff.md` is written from the project's own documents and memory.  The other
  five are stubs, to be written by their own projects.
- The freshness check has been exercised only from a chat session, where every
  repository path reports as not found.  Its git-reading path is untested.

## Next

- The project state section for `standing-instructions.md` is drafted and not yet
  applied.  It is an edit in `kgm-agent-rules`, so it belongs to a Claude Code
  session there, followed by `tools/deploy.ps1`.
- `AGENTS.md` and `CLAUDE.md` in `homelab-mail-automation` are still the unfilled
  templates.
