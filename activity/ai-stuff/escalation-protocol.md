---
project: AI Stuff
effort: Escalation protocol and cross-project state
chats: [Chat 1 - escalation protocol and cross-project state]
updated: 2026-12-28
---

# Escalation protocol and cross-project state

## 2026-12-28, Chat 1

**Done.**

- Parts 1, 2, and 3: the escalation protocol, the scope-of-change rules, and the
  rule placement rule, in `kgm-agent-rules`, committed, deployed, and pushed.
- Part 4: `kgm-project-state` created, holding its ground rules, the shared
  glossary, `KICKOFF.md`, the index generator, the freshness check, and six
  project files.
- `ai-stuff.md` written in full from that project's own documents and memory.
- `standing-instructions.md` gained a Project state section, placed eighth of
  fifteen, deployed and verified at commit a3e8884.
- `templates/AGENTS.md.template` and `templates/CLAUDE.md.template` rewritten,
  replacing angle-bracket placeholders with TODO markers and correct defaults.

**Tried and not kept.**

- Scoping deletion permission to `C:\github\kgm-project-state` while `C:\github`
  was attached.  A folder inside an attached folder cannot be attached separately.
  Detaching the parent and attaching the child alone works, and is how it is done.
- Having one chat write all six project files.  Dropped in favor of each project
  writing its own, which removes the need for an exception to the writing rule and
  puts the drafting where that project's documents and memory are.
- Copying the rewritten templates into `homelab-mail-automation`.  Its `AGENTS.md`
  is 112 lines of real repository-specific content, not an unfilled template.
- Pointing at the state files from each repository's `AGENTS.md`.  One conditional
  section in `standing-instructions.md` replaces what would have been nine copies.

**Where it stands.**

- All six open items from the Part 4 brief are closed.
- `kgm-project-state` is committed and pushed.
- Five project files are stubs awaiting their own projects.  `KICKOFF.md` is what
  each project reads before starting.
- `check_freshness.py` has never run anywhere it can see the repositories.
- Four items remain out of scope and are recorded in `ai-stuff.md`: the two
  escalation edits, the hook session, where subagent definitions live, and
  `settings.json` being unversioned.
