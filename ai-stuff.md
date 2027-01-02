---
project: AI Stuff
aliases: [Personal - AI Stuff, AI experiments, AI Stuff project]
keywords: [AI use cases, agent rules, standing instructions, project state, local AI, Claude Code, Codex, consulting board, task sweep]
description: How AI is used across Garrett Moran's work, the use case catalog and its classification, the machine-wide agent rules and cross-project state, and the consulting board and its task sweep.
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
- Owns the consulting board and its task sweep, for the same reason: they cover
  every consulting engagement and belong to none of them.  Owning the mechanism is
  not owning the work that sits in its lanes.
- Does not hold the work of another project.  Material from another project
  reaches this one through that project's handoff document.

## Current state
Updated: 2027-01-02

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
  the rule wrong.  It is canonical in `kgm-agent-rules`, is deployed to
  `C:\Users\garre\.claude\CLAUDE.md`, and carries a Project state section pointing
  at `kgm-project-state`.  No commit is recorded here;  git establishes the current
  revision.  The deployed copy is checked against the canonical one by
  `tools\check-sync.ps1`, which runs from Claude Code or PowerShell and not from a
  chat session.
- `kgm-project-state` was created, committed, and pushed on 28 December 2026.  It
  holds the ground rules for state, the shared glossary, six project files, the
  activity files, and four tools:  the index generator, the freshness check, the
  terms check, and the activity format check.  All six project files are filled in,
  and none is a stub.
- Local AI is not being pursued.  Only 18 of the 134 kept entries are genuinely
  local-viable.
- The weekly AI landscape research task is ongoing and is run by Claude.  It will
  not use local AI.
- No evaluation gate has ever run, because the synthetic test material it needs
  does not exist.
- The four machine-wide rules carried by `claude/github-repo-conventions.md` were
  checked against `standing-instructions.md` on 2027-01-02.  The canonical filename
  and issued-document naming rule is there under "File naming and versions".  The
  push-before-a-Claude-Code-effort rule is chat-side and has an adequate Claude Code
  form under "Session start", which checks for unpushed work and asks before
  proceeding.  The other two are recorded under "Open questions".
- The Aevit tooling knowledge moved here on 28 December 2026 as
  `claude/tooling-knowledge.md`: general technique for memory, laptop files, Word,
  Excel, PDF, connectors, artifacts, scheduled tasks, live documents, and the
  nine-check verification routine.  The Aevit project replaced its originals with
  a pointer the same day, so the move is complete.
- Two lines of Aevit inventory were left behind rather than carried: the list of
  files in that project's memory, and the path of the Eldora markdown extracts
  folder.  Only the first needed rescuing;  `aevit.md` already held the second.
  The examples that illustrate a technique were kept.
- The nine check names stay in the Aevit document as an index, while their
  descriptions and the general method sit here.  A bare list of names is an index
  rather than a second copy, and a live client method should be legible in the
  project that runs it.  The cost is accepted with eyes open: the two sides have
  already drifted once, because check 8 was generalized here from "bidder" to
  "external" while the Aevit index still reads bidder-to-internal comparison.  Both
  are right for their context, and the mapping between the two names is recorded in
  `claude/tooling-knowledge.md`.
- `tools/check_terms.py` was added on 28 December 2026.  It reports acronym-shaped
  terms appearing in two or more project files and absent from `GLOSSARY.md`, with
  a line of context from each file, and it always exits zero.  Its first run
  returned eight candidates, of which five were defined the same day: KGM, MW-AC,
  MW-DC, O&M, and X2D.  Of the remaining three, PCIe was defined on 2027-01-01.
  LLC and PDF stay out as general rather than domain shorthand and are reported at
  every run by design.  The governing decision is the 2027-01-01 entry under
  "Decisions made and their dates".
- The ten cross-project terms were added to `GLOSSARY.md` on 28 December 2026:
  COD, EoR, EPC, ERCOT, FEOC, HVCB, ITC, MPT, OPGW, and SGIA.  The board term lane
  was promoted with them and removed from this file.  Proposal and pass stayed
  here, because `aevit.md` uses proposal only in "request for proposal" and
  `home-lab.md` uses pass only in "Plex Pass", so neither is cross-project.
- The consulting board and its task sweep moved here from the Aevit project on
  28 December 2026.  `claude/consulting-board-sweep-config.md` in this project's
  knowledge was cut back on 28 December 2026 to a record of the board, the
  scheduled tasks, and the backfill coverage.  The sweep's scheduled task prompt is
  the only configuration, because the task cannot read this project's knowledge.
- The board is a published artifact carrying Today, This Week, Next Week, and
  Master lanes, a Waiting On column and view showing the person's name and days
  waited, a Proposed queue for sweep findings, a Done view, a Monday planning
  prompt, a Friday review, a thirty-step undo, and ten color-coded projects.
- Today holds items until they are moved or finished.  The only automatic movement
  on the board is Next Week to This Week at the start of a new week, and a due date
  places a card sooner but never later.
- The sweep stages candidates and writes nothing to the board without explicit
  approval.  It never sends, replies to, labels, moves, or modifies any email,
  meeting note, or file.
- Two sweep coverage gaps are open and neither is closed: Granola from 4 to
  24 November 2026, apart from three meetings on 4 to 6 November, and Slack before
  18 November 2026.
- The ninety-day backfill ran as eleven one-time passes on 24 and 25 November 2026.
  Pass 8, covering 26 October to 24 November, read Sent Items and Inbox only,
  without the all-folder recipient search the earlier passes used.
- The per-source coverage ledger was built on 28 December 2026, inside the sweep's
  task prompt.  Each run reads the previous run's record, writes one record to
  `sweeplog/run-YYYY-MM-DD` covering all four sources with dates rather than prose,
  and reports any gap between the previous run's coverage and its own.
- Of the eleven backfill records `pass-01` to `pass-11`, the first ten each cover
  one source and write the window as free text in three different formats, and
  `pass-11` is a cleanup summary carrying neither a source nor a window.  That is
  why the November Granola gap was visible only to a person reading logs.  Run
  records carry `kind: "run"` and the backfill records carry no `kind` field, so
  the two shapes are not confused.
- Every staged proposal already carried its source, so that half of the metrics
  improvement existed before 28 December 2026 and was not rebuilt.
- Four sweep improvements are identified and none is built: per-pass counts of
  accepted, edited, and rejected proposals, to track drift in the rejection rate;
  one subagent per source returning only candidate commitments, which is what would
  allow a window wider than fourteen days; stale status detection, watching for
  status that outlives its task; and regression checking against a few retained
  past sweeps, for use when the configuration changes.
- A sixth improvement identified at the same time, a second approval gate on the
  Eldora Technical Document Register, is a property of that register rather than of
  the sweep.  It stays with the Aevit project.
- The sweep's scheduled task is bound to the claude.ai project "Work - Aevit" and
  cannot read this project's knowledge.  A scheduled task cannot be moved between
  projects, and recreating it elsewhere would destroy its run history.
- The Aevit project deleted its copy of the configuration document on
  28 December 2026.  The task prompt was edited the same day to stop looking for
  the document and to carry the four points that existed only in it: that OneNote
  is never swept, that Hover Energy is the only Slack workspace, how Granola is
  connected, and the two coverage gaps.  The sweep now depends on nothing outside
  its own prompt.
- That prompt states ownership, the ten project ids, the Garrett Downen rule, the
  fourteen-day window, the four sources, and the staging format in full.  The
  document and the prompt therefore carry the same rules twice, and the prompt is
  the copy that runs.

## Decisions made and their dates
Updated: 2027-01-02

- 2027-01-02.  `claude/github-repo-conventions.md` moves from the Hover Energy
  project to this project, which owns machine-wide repository convention.  The
  document is mostly Hover workbook practice, and the four machine-wide rules it
  carries were already recorded elsewhere, so the move records ownership rather
  than relocating a rule.  Its release routine was corrected the same day to name
  the file being staged instead of using `git add -A`, which the machine-level file
  prohibits in every repository.  The Hover Energy project deleted its copy and
  corrected `hover-energy.md` in commit 40c60cb.
- 2027-01-02.  This project owns the shared governing files and tools in
  `kgm-project-state`:  `AGENTS.md`, `KICKOFF.md`, `CLAUDE.md`, `GLOSSARY.md`, and
  everything under `tools/`.  The ownership covers the repository's shared
  architecture and its maintenance.  Every other project keeps its own project file
  and its own activity files.  `GLOSSARY.md` was already assigned on 2026-12-28;
  this decision covers the rest.  The rule is stated in `AGENTS.md` under "Ground
  rules" and in `KICKOFF.md` section 4.
- 2027-01-01.  A session taking up an existing effort reads the newest section of
  the activity file, then applies two mechanical tests.  A file holding one dated
  section is the whole record.  A newest section whose first line declares it
  non-substantive is a note on the record rather than the record, so the reader
  descends to the newest substantive section and applies the corrections standing
  above it.  Reading goes further only where the task turns on something the newest
  section names without carrying.  Recorded in `AGENTS.md` under "Reading an
  activity file", replacing the rule that a chat could read the top of the file and
  stop there.  "Tried and not kept" is written per section and is never cumulative,
  so the rejected approaches of an effort are found only by reading every section
  that records any.
- 2027-01-01.  A section recording only a correction, a verification, or an
  administrative update says so in its first line, and a section that leaves an
  earlier open item unrestated names the section that holds it rather than copying
  it.  Both are in `AGENTS.md` under "What goes in the body".  The first is what the
  reading rule's second test reads, so the reading rule depends on it.
- 2027-01-01.  A section heading in an activity file carries the date the section
  was written, not the date of the work.  A section describing earlier work states
  the period in its first line.  Recorded in `AGENTS.md` under "What goes in the
  body".  The ambiguity this removes had already cost something: the Garrett
  Gazette rename of 25 December 2026 sat under a 28 December heading, and the Home
  Lab project read the heading as the rename date and reported it across the
  project boundary.
- 2027-01-01.  `tools/check_activity.py` is added beside the index generator, the
  freshness check, and the terms check.  It reports activity files that breach the
  format in `AGENTS.md` on four counts: a missing front matter field, a file name
  and effort name that do not carry the same substantive words, sections out of
  order or an `updated:` field that does not match the newest one, and a section
  missing one of its three headings.  It reports and never gates.  The reason is
  that three findings on 1 January were the same shape, a rule that was real and
  unwritten so nothing could check it, and nine slug mismatches had accumulated
  across two projects before a person read the files and found them.  Its first run
  returned 48 files checked and none with problems.
- 2027-01-01.  Every date written in `kgm-project-state` is UTC, recorded as a
  ground rule in `AGENTS.md`.  This closes the question the escalation effort's
  activity file left open, which was whether a section date was local or UTC.
- 2027-01-01.  LLC and PDF stay out of `GLOSSARY.md`, being general usage rather
  than domain shorthand.  PCIe is defined, because its expansion is not general
  knowledge and it appears in two project files.  `tools/check_terms.py` will go on
  reporting LLC and PDF at every run, which is the check working as designed;  the
  decision is recorded here so that the judgment is not made again each time.
- 2027-01-01.  The claude.ai chat instruction field is under version control as
  `kgm-agent-rules/chat-instructions.md`, which that repository's `AGENTS.md` names
  as the canonical source.  It has no deploy target.  The account settings field is
  applied by hand, so the two can drift and no script detects it;  comparison is by
  reading the field against the file.  Read on 2027-01-02 they matched word for
  word, 1,607 words each, with no differing block.  Line breaks and the two-space
  convention cannot be compared, because the field is delivered to a session
  reflowed.
- 2026-12-31.  A chat's section in an activity file is labeled by what that chat
  contributed, never by an ordinal.  `Chat 1`, `Chat 2`, and every other sequence
  number are barred from a section heading and from the `chats:` list, because the
  same words number a planned sequence of chats outside this repository and an
  ordinal therefore carried two meanings.  `AGENTS.md` gained a "How a chat is
  labeled" subsection, and the eight AI Stuff activity files were rewritten to it.
  The other projects' existing sections keep the old form and are not swept, which
  Garrett settled on 2027-01-01 rather than have five projects rewrite their own
  files.  `AGENTS.md` is the repository's rule file, so it governs new sections in
  every project from here.
- 2026-12-31.  The model and effort flagging rule is adopted at account level
  rather than in this project, because the work that triggers it lives in the
  Hover Energy and consulting projects while this project is scoped to uses of
  AI additional to theirs.  The wording was then held in the account settings field
  alone.  That changed on 2027-01-01, recorded above.  No copy is held in the
  project documents;  `claude/claude-model-and-effort-guide.md` describes the
  mechanism in its section 8 and does not carry the wording.
- 2026-12-31.  Obsidian is tabled.  Evaluated for the Hover Engineering
  SharePoint indexing effort and rejected there: it is a viewer rather than an
  indexer, a vault over SharePoint-synced files cuts against keeping
  `C:\github` outside sync clients, and vault summaries of company documents
  sit outside the system of record.  Deferred rather than rejected for the
  genealogy vault, where revisiting it later costs nothing.
- 2026-12-28.  A terms check is added beside the index generator and the freshness
  check, because nothing else detects a cross-project term and ten of them went
  unnoticed for a month.  It reports and never gates.
- 2026-12-28.  `GLOSSARY.md` is owned and written by this project.  A project that
  meets a cross-project term records it in its own terms section and flags it for
  promotion;  this project moves it into the glossary and removes it from the
  project file.  `AGENTS.md` and `KICKOFF.md` were amended the same day.
- 2026-12-28.  The verification routine's split stands: the nine check names stay
  in the Aevit document as an index, and their descriptions and the general method
  stay here.  The drift that a split allows is accepted rather than designed out.
- 2026-12-28.  The Aevit tooling knowledge moves to this project.  Section 9 and
  the verification routine are general technique and were recorded in an Aevit
  document only because that is where they were learned.  The Modal-specific parts
  of the routine are marked as such rather than removed.
- 2026-12-28.  The coverage ledger lives in the sweep's task prompt and writes to
  `sweeplog/run-YYYY-MM-DD`, one record per run covering all four sources, with
  `windowStart`, `windowEnd`, and a per-source `coveredFrom` and `coveredTo` as
  dates.  Run records are marked `kind: "run"` to tell them from the eleven
  backfill passes.
- 2026-12-28.  `claude/consulting-board-sweep-config.md` is cut back to a record of
  the board, the scheduled tasks, and the backfill coverage.  The task prompt is the
  only configuration.  The file keeps its name, because `aevit.md` refers to it by
  name.
- 2026-12-28.  The standing-instructions half of the 19 December 2026 proposal is
  closed as already satisfied.  This project has owned `standing-instructions.md`
  since before that proposal was written.
- 2026-12-28.  The sweep's task prompt, not the configuration document, is the
  operative configuration.  The Aevit project deleted its copy of the document,
  and a scheduled task cannot read another project's knowledge, so the prompt was
  edited to depend on nothing outside itself.
- 2026-12-28.  The Northern Lights lane is added to the board when that engagement
  picks back up, and not before.
- 2026-12-28.  The consulting board and its task sweep are owned by this project,
  because they cover every consulting engagement and belong to none of them.  The
  Aevit project released them the same day and now carries a pointer only.
- Recorded 2026-12-02.  The sweep runs Monday, Wednesday, and Friday rather than
  Monday only, at Garrett's request, so that the board stays more current.
- Recorded 2026-12-02.  The superseded sweep task is paused rather than deleted, so
  that its run history survives.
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
Updated: 2027-01-02

- Entry 193, long-horizon tasks running unattended for hours, is the stated
  priority.  It depends on entry 201, verifying an agent's report against the
  files, and on entry 196, the evaluation gate, which in turn depends on entry
  213, authoring synthetic test material.  None of the three has been started.
- The 42 occasional entries are untouched as a group.  Each is something already
  done rather than something new to learn.
- Entry 69, patent and invention disclosure drafting, is the fourth failing entry.
  It is independent of the repaired cluster and has never been examined.
- Two rules that govern every repository sit outside
  `kgm-agent-rules/chat-instructions.md` and may belong in it:  that `C:\github`
  sits outside the sync clients, recorded as a decision here and in
  `claude/new-repo-setup.md`, and that a chat session committing in a connected
  folder must request file deletion permission first, recorded only in
  `kgm-project-state/AGENTS.md` and therefore absent for every other repository.
  Neither is in `standing-instructions.md`, which is correct, because both are
  chat-side rather than Claude Code rules.  Adding either desynchronizes
  `chat-instructions.md` from the account settings field until Garrett pastes it
  across, so both are held.
- The machine-level `CLAUDE.md` carries rules moved up to it on 27 December 2026,
  on the finding that the defect was absence rather than duplication.  Current
  Claude Code guidance, and `/doctor` itself, treat a large instruction file as
  bloat and propose trimming it.  Whether the three-level architecture trips that
  threshold, and which way the conflict resolves, is undecided and has not been
  measured.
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
- The 76 unattempted entries were never split into ready to try and never tried.
  That split is parked.
- Whether the `@AGENTS.md` import on `kgm-project-state/CLAUDE.md` line 1 resolves
  when that folder is attached to a claude.ai chat is unknown.  It was accepted as
  non-blocking on 1 January 2027, because `KICKOFF.md` now names `AGENTS.md` in its
  routing paragraph, so a session reaches the reading rule by deliberate reading
  either way.
- This file is over four hundred lines, well past the two hundred line review trigger
  in `AGENTS.md`, and the review that trigger calls for is only part done.  The
  trigger calls for reading the file for logged progress, not for deleting anything
  still true, and the test applied to every line is whether another project would
  need to know it.  There is evidence the file is not read end to end:  a 2026-12-28
  line stating that one of the six project files was a stub awaiting the Aevit
  project survived until 1 January 2027, four days after `aevit.md` was filled in,
  and was corrected only because a separate effort happened to read that section.
  The review is running as its own effort, recorded in
  `activity/ai-stuff/ai-stuff-project-file-review.md`.  Its first stage, the
  verified factual corrections, was applied on 2027-01-02.  The read of the whole
  file against that test is the second stage and has not been done.

## Where the work lives
Updated: 2027-01-02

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
  `claude-model-and-effort-guide.md` for model and effort settings,
  `cross-project-state-kickoff.md` for the state repository decisions, and
  `github-repo-conventions.md` for the Hover repository conventions, which moved
  here from the Hover Energy project on 2027-01-02.
- `claude/tooling-knowledge.md` in the claude.ai project "Personal - AI Stuff"
  holds the general tooling technique and the verification routine.
- The newsletter and Garrett Gazette documents in that project belong to a separate
  effort.
- The consulting board is a published artifact at
  `https://claude.ai/artifact/PT9mobF8jDMco8DwWKfiUF`, artifact slug
  `b5cfcb75-d506-460f-a39d-18c1a29d2fa0`.  It is the document of truth for what
  Garrett owes and when.
- The board's data is laid out as proposed items at `proposals/<id>`, projects at
  `meta/state`, repeating tasks at `recurring/<id>`, and sweep records in the
  `sweeplog` collection, which holds two shapes.  The eleven backfill records
  `pass-01` to `pass-11` carry no `kind` field:  `pass-01` to `pass-10` each cover
  one source and write the window as free text, and `pass-11` is a cleanup summary
  carrying neither.  A scheduled run writes `sweeplog/run-YYYY-MM-DD`, carrying
  `kind: "run"`, one record per run covering all four sources as dates.  That run
  date is the date in America/Denver, which is the board's convention and not this
  repository's UTC.
- A session looking for the most recent run record queries the `sweeplog`
  collection where `kind` equals `"run"`, ordered by id descending, limited to one.
  The backfill records are excluded by that filter and are history only.
- The board's ten lanes are `hover-lde`, `hover-controls`, `hover-partners`,
  `hover-windtunnel`, `hover-us`, `hover-team`, `aevit-eldora`, `aevit-tresrios`,
  `aevit-modal`, and `kgm-admin`.  Display names carry a middle dot, as in
  "Aevit · Modal Power O&M".
- The sweep is scheduled task `trig_01GXaLLwNmuGbJcDSQRMasEX`, created
  2 December 2026, running Monday, Wednesday, and Friday at 5:47 am mountain time
  over a fourteen-day window, and reading Outlook, Gmail, Granola, and Slack.
- It replaced `trig_01ExJp6qbWD6MXeusqJhK9tj`, which is paused rather than deleted
  so that its run history survives, and whose connector list could not take Slack.
- `claude/consulting-board-sweep-config.md` is a record of the board, the scheduled
  tasks, and the backfill coverage, and is not a configuration.  It sits in the
  claude.ai project "Personal - AI Stuff", having moved there from "Work - Aevit"
  on 28 December 2026.  A rule written in it takes effect nowhere.
- The operative configuration is the scheduled task's own prompt, which carries the
  ownership rule, the ten project ids, the window, the four sources, the staging
  format, and the ledger.  It is read and edited in the scheduled task itself, in
  the claude.ai project "Work - Aevit" to which the task is bound.  The task cannot
  read this project's knowledge, which is why the prompt and not the document is
  the configuration.  This project owns the board and the sweep as a mechanism;  the
  binding is technical and does not move ownership.
- The Garrett Downen filter is stated in full in that prompt.  The fact itself is
  owned by the Aevit project and is recorded in `aevit.md`, which is the source for
  the client-specific facts and ownership rules the sweep applies.
- `claude/aevit-weekly-summary-automation.md` and the four weekly summary tasks
  stay with the Aevit project.  They draft the weekly Emerald update from the Aevit
  mailbox and are client work rather than a cross-project mechanism.

## What other projects need to know about this one
Updated: 2027-01-02

- An activity file is read by the rule in `kgm-project-state/AGENTS.md` under
  "Reading an activity file".  The newest section is the most recent writing and is
  not always the most recent state, because a chat that only corrects the record
  still writes a full dated section at the top.  "Tried and not kept" is written per
  section and is never cumulative, so a session reading only the newest section can
  conclude that nothing has been rejected when a great deal has.
- When writing an activity section, a section recording only a correction, a
  verification, or an administrative update says so in its first line, and a section
  that leaves an earlier open item unrestated names the section that holds it.  Both
  are in `AGENTS.md` under "What goes in the body".
- Every repository on this machine is governed by `standing-instructions.md`.
  Where it and a repository's `AGENTS.md` disagree, `AGENTS.md` wins.
- A rule change follows one order: edit the canonical copy, commit, deploy, then
  start a new session.  The deployed copy is never edited by hand, and a change
  takes effect only in a session started after the deploy.
- Which file a new rule belongs in, and whether text alone is enough, is answered
  by `kgm-agent-rules/AGENTS.md` under "Where a new rule goes."
- The shared governing files and tools in `kgm-project-state` are written only by
  this project:  `AGENTS.md`, `KICKOFF.md`, `CLAUDE.md`, `GLOSSARY.md`, and
  everything under `tools/`.  A project that finds one of them wrong reports the
  finding and leaves the file alone, as it would for another project's state file.
- The procedure for setting up a new repository is `claude/new-repo-setup.md` in
  this project.
- Local AI is not being pursued, so no project should assume a locally hosted model
  is available.
- Written down is not the same as operating.  Several documented procedures in
  these repositories were found never to have run.  Check the source before
  treating a written procedure as practice.
- The consulting board holds consulting work only.  Home Lab tasks never go on it.
- Each consulting engagement's commitments are tracked in that engagement's lanes
  on the board, so a project reading this file can see where its own items sit.
  The lane list is under "Where the work lives."
- The sweep stages candidates for approval and writes nothing to the board on its
  own.  It modifies nothing in any mailbox, meeting note, or file it reads.
- The board is not a complete record across the two open coverage windows recorded
  under "Current state."  A commitment made in a Granola meeting between 4 and
  24 November 2026, or in Slack before 18 November 2026, may never have reached it.
- The board creates two repeating tasks itself, and no sweep proposes them: the
  weekly Aevit summary to Emerald every Thursday at 8:00 am, and the consulting
  invoices to Aevit Solutions and Aevit Services on the first of every month at
  8:00 am.
- Northern Lights has no lane on the board, so its commitments are not tracked
  there.  A commitment from a Northern Lights meeting reaches the sweep through
  Granola only, and one made by email or in Slack reaches it not at all.
- The Garrett Downen distinction, which the sweep applies on the Gmail and Granola
  sources, is a fact about the people on Eldora and Aegis rather than a property of
  the sweep.  The Aevit project owns it and `aevit.md` records it.

## Terms used only in this project
Updated: 2027-01-02

- Entry, or an entry number such as entry 193: one numbered use case in
  `ai-use-cases-200.md`, carried by the same number through the sorted and
  down-selected documents.
- Fit: which tool an entry suits, recorded as Chat, Code, Claude, or Codex.
- The four-point scale: the classification applied to each kept entry, reading
  working, failing, occasional, or not yet attempted.
- Proposal, or a staged proposal: a candidate commitment the sweep writes to
  `proposals/<id>` for triage.  It is not a task until Garrett approves it.
- Pass: one of the eleven one-time backfill runs of 24 and 25 November 2026, logged
  at `sweeplog/pass-NN`.  A scheduled run of the sweep is not a pass and is logged
  at `sweeplog/run-YYYY-MM-DD`.
