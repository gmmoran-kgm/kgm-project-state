---
project: AI Stuff
aliases: [Personal - AI Stuff, AI experiments, AI Stuff project]
keywords: [AI use cases, agent rules, standing instructions, project state, local AI, Claude Code, Codex]
description: How AI is used across Garrett Moran's work, the use case catalog and its classification, and the machine-wide agent rules and cross-project state.
repositories:
  - C:\github\kgm-agent-rules
  - C:\github\kgm-project-state
---

# AI Stuff

## Purpose
Updated: 2026-12-28

- An examination of how AI is actually used in Garrett Moran's work, covering
  subscription frontier models online and the question of local installation at
  home.
- Covers uses of AI that are additional to the work the other projects already do.
  The Hover Energy, Aevit, Northern Lights, 3D Printing, and Home Lab projects own
  their own work and data.
- Owns the machine-wide agent rules and the cross-project state mechanism, because
  both govern every project and belong to none of them.
- Does not hold the work of another project.  Material from another project
  reaches this one through that project's handoff document.

## Current state
Updated: 2026-12-28

- The use case catalog is complete and classified.  213 entries were reviewed one
  at a time: 134 kept, 79 declined.
- The 134 kept entries carry a four-point classification: 12 working, 4 failing,
  42 occasional, and 76 not yet attempted.
- Three of the four failing entries, 100, 199, and 204, describe one subsystem,
  which is what persists across sessions and across tools.  That cluster has been
  diagnosed and repaired.
- The three-level instruction file architecture is implemented: machine level in
  `standing-instructions.md`, repository level in each `AGENTS.md`, and a thin
  Claude Code layer in each `CLAUDE.md`.  `AGENTS.md` wins on conflict.
- `standing-instructions.md` carries 15 sections, ordered by the cost of getting
  the rule wrong.  It last changed at commit a3e8884, is deployed and verified by
  hash, and it
  carries a Project state section pointing at `kgm-project-state`.
- `kgm-project-state` was created, committed, and pushed on 28 December 2026.  It
  holds the ground rules for state, the shared glossary, six project files, the
  index generator, the freshness check, and the activity files.  Five of the six
  project files are stubs awaiting their own projects.
- Local AI is not being pursued.  Only 18 of the 134 kept entries are genuinely
  local-viable.
- No evaluation gate has ever run, because the synthetic test material it needs
  does not exist.

## Decisions made and their dates
Updated: 2026-12-28

- 2026-12-28.  Cross-project state lives in its own repository, one curated file
  per project, with fixed sections and a date on each section.  The full set of
  decisions is recorded in `claude/cross-project-state-kickoff.md` and is not
  restated here.
- 2026-12-28.  A project file is read by any project and written only by the
  project it describes.
- 2026-12-28.  A rule file points at the document holding the state and never
  holds the state itself.  No state file is imported into a rule file.
- 2026-12-28.  PCC means point of common coupling, not power control center.
- Recorded 2026-12-27.  Local AI is deprioritized, with no purchase and a recheck
  on 5 April 2027.  The reasons are software support, memory bandwidth under a
  layer split, and the absence of a PCIe slot in the ProDesk.
- Recorded 2026-12-27.  Prose style rules are scoped rather than relocated.  They
  name their targets and exclude code, comments, docstrings, identifiers, log
  output, and commit messages.  The acronym rule is deliberately outside that
  scope and applies to code as well.
- Recorded 2026-12-27.  Push policy differs by repository for a structural reason:
  a repository whose artifact needs a manual step before a commit is valid never
  has the agent push.  Silence means do not push.
- Recorded 2026-12-27.  No tags on documentation commits.  A tag is a version,
  applied at a release point, and a documentation change releases nothing.
- Recorded 2026-12-27.  Branch `main` everywhere, and `init.defaultBranch` is set
  globally so a bare `git init` produces it.
- Recorded 2026-12-27.  Sixty-one published commits carrying an address that does
  not exist are left alone, because correcting them rewrites published history and
  breaks the tags pointing at it.
- Recorded 2026-12-27.  `kgm-agent-rules` is not a GitHub template repository.
- Recorded 2026-12-27.  `C:\github` is not synced to the network-attached storage,
  because a sync client watching `.git` can capture a file mid-write.

## Open questions
Updated: 2026-12-28

- Entry 193, long-horizon tasks running unattended for hours, is the stated
  priority.  It depends on entry 201, verifying an agent's report against the
  files, and on entry 196, the evaluation gate, which in turn depends on entry
  213, authoring synthetic test material.  None of the three has been started.
- The 42 occasional entries are untouched as a group.  Each is something already
  done rather than something new to learn.
- Entry 69, patent and invention disclosure drafting, is the fourth failing entry.
  It is independent of the repaired cluster and has never been examined.
- `claude/github-repo-conventions.md` still specifies `git add -A`, which the
  machine-level file prohibits in every repository.
- The contents of `C:\Users\garre\.claude` beyond the deployed instruction file
  are unknown: `settings.json`, permission lists, hooks, configured servers,
  output styles, custom agents, and the custom skills.  A chat session cannot read
  that folder, so the report has to come from Claude Code.
- `settings.json` is not under version control and has no deploy or sync check.
- No Claude Code hooks exist.  The decided target is canonical hook definitions in
  `kgm-agent-rules`, deployed and verified the same way the instruction file is.
- Whether subagent definitions are canonical in `kgm-agent-rules` with a deploy, or
  per repository, is undecided.
- Escalation condition 1, solver assumptions, was decided to move to the repository
  level and has not been done.  Two edits remain, in `hover-digital-twin` and
  `hover-vawt-aero`.
- The weekly landscape research task was weighted toward local AI, which is now
  deprioritized.  Whether it still exists has not been verified.
- The 76 unattempted entries were never split into ready to try and never tried.
  That split is parked.

## Where the work lives
Updated: 2026-12-28

- `C:\github\kgm-agent-rules` holds the canonical standing instructions and the
  templates and scripts for starting a new repository.
- `C:\github\kgm-project-state` holds this file and every other project's state.
- `C:\Users\garre\.claude\CLAUDE.md` is the deployed copy of the standing
  instructions.  It is written by `tools/deploy.ps1` and never edited by hand.  A
  chat session cannot reach it.
- The Claude project "Personal - AI Stuff" holds the working documents:
  `ai-landscape.md` for the standing landscape brief, `ai-use-cases-200.md` for all
  213 entries, `ai-use-cases-sorted.md` for the flagged split,
  `ai-use-cases-downselected.md` for the kept list and the classification,
  `agent-rule-file-consistency-review.md` for the rule file diagnosis,
  `new-repo-setup.md` for the new repository procedure,
  `claude-model-and-effort-guide.md` for model and effort settings, and
  `cross-project-state-kickoff.md` for the state repository decisions.
- The newsletter and Garrett Gazette documents in that project belong to a separate
  effort.

## What other projects need to know about this one
Updated: 2026-12-28

- Every repository on this machine is governed by `standing-instructions.md`.
  Where it and a repository's `AGENTS.md` disagree, `AGENTS.md` wins.
- A rule change follows one order: edit the canonical copy, commit, deploy, then
  start a new session.  The deployed copy is never edited by hand, and a change
  takes effect only in a session started after the deploy.
- Which file a new rule belongs in, and whether text alone is enough, is answered
  by `kgm-agent-rules/AGENTS.md` under "Where a new rule goes."
- The procedure for setting up a new repository is `claude/new-repo-setup.md` in
  this project.
- Local AI is not being pursued, so no project should assume a locally hosted model
  is available.
- Written down is not the same as operating.  Several documented procedures in
  these repositories were found never to have run.  Check the source before
  treating a written procedure as practice.

## Terms used only in this project
Updated: 2026-12-28

- Entry, or an entry number such as entry 193: one numbered use case in
  `ai-use-cases-200.md`, carried by the same number through the sorted and
  down-selected documents.
- Fit: which tool an entry suits, recorded as Chat, Code, Claude, or Codex.
- The four-point scale: the classification applied to each kept entry, reading
  working, failing, occasional, or not yet attempted.
