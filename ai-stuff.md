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
Updated: 2027-01-02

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
- Does not hold the work of another project.  Material from another project is
  read in that project's state file and activity files in `kgm-project-state`, or
  reaches this one in a document Garrett carries across.

## Current state
Updated: 2027-01-02

- The use case catalog is complete.  213 entries were reviewed one at a time: 134
  kept, 79 declined.
- The 134 kept entries were classified on 21 December 2026 on a four-point scale:
  12 working, 4 failing, 42 occasional, and 76 not yet attempted.  The counts are
  historical and have not been re-run.
- Four entries have changed since.  Entries 100, 199, and 204, three of the four
  failing, describe one subsystem, which is what persists across sessions and
  across tools, and it was diagnosed and repaired on 26 and 27 December 2026.
  Entry 202, cross-vendor adversarial review, was classified as not yet attempted,
  and automatic Codex checking of Claude Code runs was turned on for the
  aerodynamic solver work on 22 December 2026.  None of the four has been
  reclassified.
- The three-level instruction file architecture is implemented: machine level in
  `standing-instructions.md`, repository level in each `AGENTS.md`, and a thin
  Claude Code layer in each `CLAUDE.md`.  `AGENTS.md` wins on conflict.
- `standing-instructions.md` is canonical in `kgm-agent-rules` and is deployed to
  the machine level.  Git establishes its current revision.  Whether the deployed
  copy matches is established by `tools\check-sync.ps1`, which runs from Claude
  Code or PowerShell and not from a chat session.  Run on 2027-01-02, it exited 0
  with "OK: deployed file matches this repository", SHA256
  `04234ECEE0D63E7114489E946594F52FCD1ABE72E9A8B3A21459AC51F8693736`.  That is a
  dated result, because the two can separate at any later edit or deploy.
- Claude Code read `C:\Users\garre\.claude` on 2027-01-02.  `settings.json`
  carries model `claude-opus-5-6` at effort `xhigh`, the `codex@openai-codex`
  plugin, and an `autoMode` block of 2 `soft_deny` and 24 `environment` entries.
  It carries no `permissions` block and no `hooks` key, and no project-level or
  managed settings file on the machine adds a permission rule.
- `/doctor` ran in Claude Code on 2027-01-02.  It marked the deployed `CLAUDE.md`
  "Keep" at an estimated 2,189 tokens per session, found nothing in the guidance
  files it read to remove, trim, or move, and found no contradictions.  It also
  recognized that an edit to that file belongs in `kgm-agent-rules`.  At the
  machine level, then, the three-level architecture does not conflict with the
  guidance to trim a large instruction file.  The architecture moved rules up to
  that level on 27 December 2026, on the finding that the defect was absence
  rather than duplication.
- The same run found Claude Code at version 2.1.358, the latest, with background
  updates off, so it goes stale unless `claude update` is run.  It found six
  denied commands, each a different call, so there is nothing to pre-approve.
- Garrett has written no hooks of his own, but hooks do run in Claude Code on this
  machine.  Codex plugin 1.0.6 supplies three: `SessionStart` and `SessionEnd`,
  which run `session-lifecycle-hook.mjs` with a 5-second timeout, and `Stop`,
  which runs `stop-review-gate-hook.mjs` with a 900-second timeout.  The `Stop`
  hook runs a Codex review and can block Claude from stopping.  On 2027-01-02 its
  review gate was off in four of the five workspaces with saved Codex settings and
  on in the one named Desktop, where a stop could wait up to 900 seconds.  That
  comes from the configuration and not from timing data.  Garrett turned it off
  there later that day.
- `kgm-project-state` has held cross-project state since 28 December 2026.  All
  six project files are filled in.  Its contents are listed in its `AGENTS.md`
  under "Structure".
- Local AI is not being pursued.  Only 18 of the 134 kept entries are genuinely
  local-viable.
- The weekly AI landscape research task is ongoing and is run by Claude.  It will
  not use local AI.
- No evaluation gate has ever run, because the synthetic test material it needs
  does not exist.
- This project owns the general tooling knowledge and the nine-check verification
  routine, both held in `claude/tooling-knowledge.md`.  They came from the Aevit
  project on 28 December 2026.
- The routine is worded differently in its two applications.  The Aevit document
  keeps the nine check names as an index, together with the parts specific to the
  Modal package, and words checks 5 and 8 for a bidder copy.  This project words
  them for an external copy.  Both are right for their context, and
  `claude/tooling-knowledge.md` records the mapping for check 8.
- This project owns the consulting board and its task sweep.  The sweep's
  scheduled task prompt is its only configuration.
- The board has Today, This Week, Next Week, and Master columns, a Waiting On
  column, and a Proposed queue that holds sweep findings until Garrett rules on
  them.  Today holds a card until it is moved or finished.
- Three things on the board move without a click.  Next Week becomes This Week at
  the start of a new week, an approaching due date moves a card to an earlier
  column and never to a later one, and a repeating task that has come due is
  placed in Today.  All three run when the board page is opened, and none runs on
  a clock.
- Sweep coverage is recorded and continuous on all four sources from 16 December
  2026.  Before that date two kinds of gap are open.
- Not read: Granola from 4 to 16 November 2026, apart from three meetings on 4 to
  6 November, and Slack before 18 November 2026.
- Swept without a run record, so coverage cannot be verified: Outlook, Gmail, and
  Granola from 25 November to 15 December 2026, and Slack from 3 to 15 December.
  The run record of 30 December 2026 reports wider windows, because it counts
  logged passes only.
- Outlook has been read from Sent Items and Inbox only in every recorded pass and
  run since 26 October 2026, so a message filed to another folder is not seen.

## Decisions made and their dates
Updated: 2027-01-02

- 2027-01-02.  The AI Portability effort, run with ChatGPT to make this work
  usable by any assistant, gets its own repository.  Its creation is delayed until
  other work is complete, and no date is set.  The effort has no activity file
  yet.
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
- 2027-01-01.  The rule that a chat could read the top of an activity file and
  stop there is replaced, because the newest section is the most recent writing
  and not always the most recent state.  The rule in force is in `AGENTS.md` under
  "Reading an activity file".
- 2027-01-01.  A section that only corrects or verifies the record says so in its
  first line, because the reading rule depends on that line.  An open item left
  unrestated is named by reference.  Both are in `AGENTS.md` under "What goes in
  the body".
- 2027-01-01.  A section heading in an activity file carries the date the section
  was written, not the date of the work.  The ambiguity had already cost
  something: the Home Lab project read a 28 December heading as the date of the
  Garrett Gazette rename, which was 25 December 2026.  The rule is in `AGENTS.md`
  under "What goes in the body".
- 2027-01-01.  `tools/check_activity.py` is added, because three findings that day
  were the same shape, a rule that was real and unwritten so nothing could check
  it.  It reports and never gates.  What it checks is stated in the script.
- 2027-01-01.  Every date written in `kgm-project-state` is UTC, recorded as a
  ground rule in `AGENTS.md`.
- 2027-01-01.  LLC and PDF stay out of `GLOSSARY.md`, being general usage rather
  than domain shorthand.  PCIe is defined, because its expansion is not general
  knowledge and it appears in two project files.  `tools/check_terms.py` will go on
  reporting LLC and PDF at every run, which is the check working as designed;  the
  decision is recorded here so that the judgment is not made again each time.
- 2027-01-01.  The claude.ai chat instruction field is under version control as
  `kgm-agent-rules/chat-instructions.md`, which that repository's `AGENTS.md`
  names as the canonical source.  It has no deploy target.  The account settings
  field is applied by hand, so the two can drift and no script detects it.
  Comparison is by reading the field against the file, and line breaks and the
  two-space convention cannot be compared, because the field is delivered to a
  session reflowed.
- 2027-01-01.  Garrett authorized one pass over every remaining activity file to
  remove chat ordinals, as an exception to the rule that no chat edits another
  chat's section.  It changed heading labels and `chats:` fields only, and it
  reversed the decision earlier that day to leave the other projects' sections
  alone.
- 2026-12-31.  A chat's section in an activity file is labeled by what that chat
  contributed, never by an ordinal, because the same words number a planned
  sequence of chats outside this repository and an ordinal therefore carried two
  meanings.  The rule is in `AGENTS.md` under "How a chat is labeled".
- 2026-12-31.  The model and effort flagging rule is adopted at account level
  rather than in this project, because the work that triggers it lives in the
  Hover Energy and consulting projects while this project is scoped to uses of AI
  additional to theirs.  The wording is in `kgm-agent-rules/chat-instructions.md`.
  `claude/claude-model-and-effort-guide.md` describes the mechanism in its section
  8 and does not carry the wording.
- 2026-12-31.  Obsidian is tabled.  Evaluated for the Hover Engineering
  SharePoint indexing effort and rejected there: it is a viewer rather than an
  indexer, a vault over SharePoint-synced files cuts against keeping
  `C:\github` outside sync clients, and vault summaries of company documents
  sit outside the system of record.  Deferred rather than rejected for the
  genealogy vault, where revisiting it later costs nothing.
- 2026-12-28.  A terms check is added beside the index generator and the freshness
  check, because nothing else detects a cross-project term and ten of them went
  unnoticed for a month.  It reports and never gates.
- 2026-12-28.  `GLOSSARY.md` is owned and written by this project, because the
  rule that a project writes only its own file otherwise left it with no writer.
  The promotion path is in `AGENTS.md` under "Ground rules".
- 2026-12-28.  The verification routine's split stands: the nine check names stay
  in the Aevit document as an index, and their descriptions and the general method
  stay here.  A bare list of names is an index rather than a second copy, and a
  live client method should be legible in the project that runs it.  The drift
  that a split allows has already happened once and is accepted rather than
  designed out.
- 2026-12-28.  The Aevit tooling knowledge moves to this project.  Section 9 and
  the verification routine are general technique and were recorded in an Aevit
  document only because that is where they were learned.  The Modal-specific parts
  of the routine are marked as such rather than removed.
- 2026-12-28.  The coverage ledger lives in the sweep's task prompt.  Each run
  writes one record to `sweeplog/run-YYYY-MM-DD`, stating the coverage of all four
  sources as dates, and reports any gap since the previous run.  The reason is
  that the backfill records wrote their windows as free text, so the November
  Granola gap was visible only to a person reading logs.
- 2026-12-28.  The sweep's task prompt is its only configuration, because a
  scheduled task cannot read another project's knowledge.
  `claude/consulting-board-sweep-config.md` is cut back to a record and keeps its
  name, because `aevit.md` refers to it by name.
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
  layer split, and the absence of a PCIe slot in the ProDesk.  The Home Lab
  project had decided against a hardware purchase on 2026-12-15 on a separate
  ground, market prices, and `home-lab.md` records it.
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
- One rule that governs every repository is missing from
  `kgm-agent-rules/chat-instructions.md` and may belong in it: a chat session
  committing in a connected folder must request file deletion permission first.
  It is recorded in `kgm-project-state/AGENTS.md` and `KICKOFF.md`, which cover
  this repository only, and in section 9 of `claude/github-repo-conventions.md`,
  which covers the Hover repositories.  It is not in `standing-instructions.md`,
  which is correct, because it is a chat-side rule rather than a Claude Code one.
  Adding it desynchronizes `chat-instructions.md` from the account settings field
  until Garrett pastes it across, so it is held.
- Whether two long `AGENTS.md` files should be trimmed is not settled.
  Anthropic's documentation, read 2027-01-02, gives two measures.  The target is
  under 200 lines per file, because a longer one uses more context and is followed
  less reliably.  `/status` warns at 40,000 characters per file with a 200K
  context window, and a separate combined limit exists that the page does not
  state.  Three files are over the line target and none trips the per-file
  warning.  `standing-instructions.md`, which is the deployed `CLAUDE.md`,
  measured 214 lines and 8,756 characters on 2027-01-02, and `/doctor` marked it
  "Keep".  `kgm-project-state/AGENTS.md` measured 395 lines and 20,137 characters
  the same day, and the three files that load in that repository total 29,262.
  `hover-digital-twin/AGENTS.md` measured 579 lines and 31,844 characters in late
  December 2026.
- The `/doctor` run did not cover either long `AGENTS.md`, because it was started
  in `hover-technical-library`.  The file it called "Keep, already lean", at an
  estimated 786 tokens, is that repository's.  At the ratio it used for
  `CLAUDE.md`, which is four characters to a token, `kgm-project-state/AGENTS.md`
  would be about 5,034 tokens and `hover-digital-twin/AGENTS.md` about 7,961.  A
  run started in each of those two repositories would settle the question.
- Unused plugins and connectors load into every Claude Code session.  Over 50
  sessions from 5 December 2026 to 1 January 2027, `/doctor` found nine plugins
  with no use since install and 14 connectors with no use, adding about 12,000
  tokens per session, of which the Granola connector is about 5,500.  The skill
  list is already being shortened to fit its limit, which can make Claude pick the
  wrong skill, so this risks wrong results and not only cost.  Every figure is an
  estimate, and `/context` gives exact ones.
- The "Remove" verdicts in that run cannot be taken at face value, because the
  window covers Claude Code sessions only.  The task sweep reads Granola,
  Microsoft 365, Slack, and one Gmail account, and the Garrett Gazette reads the
  second Gmail account, all as scheduled chat tasks the window does not see.
  `/doctor` applied the same reasoning itself to `hover-aero-proposal-check` and
  `hover-workbook-repo` and marked them "Keep".  The sweep does not depend on the
  `gm-project-board` plugin:  its task lists no enabled plugin and its prompt
  names no plugin skill.  Garrett decided on 2027-01-02 to disable the unused
  connectors in Claude Code, which the report scopes to the project it ran in,
  `hover-technical-library`, and to leave the plugins alone until it is known
  whether a `/plugin` toggle is account-wide.  The disabling is not yet confirmed
  as done.
- `settings.json` is not under version control and has no deploy or sync check.
- The `autoMode` environment entries in `settings.json` were written from a
  `hover-technical-library` session, and the "Source control", "Trusted repo", and
  "Routine" entries all name that repository.  `settings.json` applies to every
  repository, so those three are wrong in every other one.  Auto mode uses these
  entries to decide what proceeds without asking, and nothing detects the fault,
  for the reason in the entry above.  Found 2027-01-02 and not corrected.
  Separately, `settings.json` sets two `autoMode` lists, `environment` and
  `soft_deny`, and `"$defaults"` appears in the file once, so one list replaces
  its built-in entries instead of adding to them.  Which one is not yet known.
  Without it, `environment` loses the built-in trust in the working repository,
  and `soft_deny` loses the built-in rules against destructive actions.
- `tools/check_freshness.py` can report that nothing is behind when something is.
  Run from Claude Code on 2027-01-02, it reported no project file behind, while
  three sections of `hover-energy.md` were dated 2026-12-30 and
  `hover-technical-library` had 49 commits since then and
  `hover-engineering-index` had 19.  Two defects produce that.  The script
  compares commits with the newest section date only, so one edited section hides
  every older one.  It also gives git a bare date, which git reads as that date at
  the current time of day, so a file with any section dated today, or dated ahead
  of the machine clock because dates here are UTC, always counts zero.  Tested on
  `kgm-project-state` at 03:19 UTC that day, the bare date counted 0 commits and
  `2027-01-02T00:00:00Z` counted 24.  The fix is its own effort and has not been
  started.
- The fix to `tools/check_freshness.py` has to settle what each repository's
  commits are compared with.  These are options, and Garrett has not chosen.  The
  first is every section date, which reports section by section.  The second is
  the oldest section date, which is often "Purpose" and seldom moves, so it would
  report commits on most runs.  The third is the project file's own last commit
  date, which is the only one immune to the date defect as the script stands, but
  it would have missed this case, because `hover-energy.md` was last committed on
  2027-01-02 by an edit that left those three sections alone.  Giving git an
  explicit UTC time removes the date defect from the first two as well.
- No guard is enforced yet, as of 31 December 2026.  Garrett approved a change of
  mechanism after a test showed that a failing Claude Code hook permits the action
  and tells the agent nothing.  That is the default behavior:  the hooks
  documentation, read 2027-01-02, describes an `onFailure` setting, from version
  2.1.295, that makes a failing hook block instead.  The approved mechanism
  stands.  Write protection becomes `permissions.deny` rules, and push protection
  becomes a git `pre-push` hook.  Canonical definitions in `kgm-agent-rules`,
  deployed and verified the way the instruction file is, remain the target.  The
  guards, the deploy tooling, and the deploy are not done.  The effort is in
  progress and has no activity file yet.
- `/doctor` proposed adding `"permissions": {"defaultMode": "auto"}` to
  `settings.json`, which applies to every project.  It was declined in that
  session and not applied, and Garrett has not ruled on it.  It bears on the
  guards, because that file has no `permissions` block, no version control, and no
  sync check.  It would change less than it appears to:  the documentation, read
  2027-01-02, says a terminal or VS Code session already starts in auto mode from
  version 2.1.283 when no settings file sets a mode.  It also says auto mode by
  default allows a push to the working repository without a prompt, so until the
  guards are deployed a no-push rule is text alone.
- Whether subagent definitions are canonical in `kgm-agent-rules` with a deploy, or
  per repository, is undecided.
- Escalation condition 1, solver assumptions, was decided to move to the repository
  level and has not been done.  Two edits remain, in `hover-digital-twin` and
  `hover-vawt-aero`.
- Four sweep improvements are identified and none is built: per-pass counts of
  accepted, edited, and rejected proposals, to track drift in the rejection rate,
  the source of each proposal being recorded already; one subagent per source
  returning only candidate commitments, which is what would allow a window wider
  than fourteen days; stale status detection, watching for status that outlives
  its task; and regression checking against a few retained past sweeps, for use
  when the configuration changes.  A further one, a second approval gate on the
  Eldora Technical Document Register, belongs to the Aevit project.
- The 76 unattempted entries were never split into ready to try and never tried.
  That split is parked.
- Whether the `@AGENTS.md` import on `kgm-project-state/CLAUDE.md` line 1 resolves
  when that folder is attached to a claude.ai chat is unknown.  It was accepted as
  non-blocking on 1 January 2027, because `KICKOFF.md` now names `AGENTS.md` in its
  routing paragraph, so a session reaches the reading rule by deliberate reading
  either way.

## Where the work lives
Updated: 2027-01-02

- `C:\github\kgm-agent-rules` holds the canonical standing instructions and the
  templates and scripts for starting a new repository.
- `C:\github\kgm-project-state` holds this file and every other project's state.
- `C:\Users\garre\.claude\CLAUDE.md` is the deployed copy of the standing
  instructions.  It is written by `tools/deploy.ps1` and never edited by hand.  A
  chat session cannot reach it.
- The Claude project "Personal - AI Stuff" holds the working documents, all under
  `claude/`: `ai-landscape.md` for the standing landscape brief,
  `ai-use-cases-200.md` for all 213 entries, `ai-use-cases-sorted.md` for the
  flagged split, `ai-use-cases-downselected.md` for the kept list and the
  classification, `agent-rule-file-consistency-review.md` for the rule file
  diagnosis, `activity-file-reading-review.md` for the reading rule,
  `new-repo-setup.md` for the new repository procedure,
  `github-repo-conventions.md` for the Hover repository conventions,
  `claude-model-and-effort-guide.md` for model and effort settings,
  `cross-project-state-kickoff.md` for the state repository decisions,
  `tooling-knowledge.md` for the general tooling technique and the verification
  routine, `claude-workflow-build-out.md` for the December 2026 workflow plan and
  its corrections, `new-chat-kickoff-messages.md` for the six spin-off chat
  messages, and `ai-experiments-handoff.md`, `hover-ai-code-handoff.md`, and
  `homelab-ai-handoff.md` for the December 2026 handoff records.
- The newsletter and Garrett Gazette documents in that project belong to a separate
  effort.
- The consulting board is a published artifact at
  `https://claude.ai/artifact/PT9mobF8jDMco8DwWKfiUF`, artifact slug
  `b5cfcb75-d506-460f-a39d-18c1a29d2fa0`.  It is the document of truth for what
  Garrett owes and when.
- The board's data is laid out as tasks at `tasks/<id>`, proposed items at
  `proposals/<id>`, projects at `meta/state`, repeating tasks at `recurring/<id>`,
  and sweep records in `sweeplog`.  A scheduled run writes
  `sweeplog/run-YYYY-MM-DD`, carrying `kind: "run"` and dated in America/Denver,
  which is the board's convention and not this repository's UTC.  Records
  `pass-01` to `pass-11` are the November 2026 backfill, carry no `kind` field,
  and are history only.
- The board's ten lanes are `hover-lde`, `hover-controls`, `hover-partners`,
  `hover-windtunnel`, `hover-us`, `hover-team`, `aevit-eldora`, `aevit-tresrios`,
  `aevit-modal`, and `kgm-admin`.  Display names carry a middle dot, as in "Aevit
  · Modal Power O&M".  Two ids do not match their display names: `hover-lde` shows
  as "Hover · UK", and `hover-windtunnel` shows as "Hover · Turbine".
- The sweep is scheduled task `trig_01GXaLLwNmuGbJcDSQRMasEX`, created
  2 December 2026, running Monday, Wednesday, and Friday at 5:47 am mountain time
  over a fourteen-day window, and reading Outlook, Gmail, Granola, and Slack.
- It replaced `trig_01ExJp6qbWD6MXeusqJhK9tj`, which is paused rather than deleted
  so that its run history survives, and whose connector list could not take Slack.
- The sweep's only configuration is its own prompt, read and edited in the
  scheduled task itself.  It carries the ownership rule, the ten project ids, the
  window, the four sources, the staging format, and the ledger.
- The task is bound to the claude.ai project "Work - Aevit" and cannot read this
  project's knowledge.  A task cannot be moved between projects, and recreating it
  would destroy its run history.  The binding is technical and does not move
  ownership.
- `claude/consulting-board-sweep-config.md` is a record of the board, the
  scheduled tasks, and the backfill coverage.  A rule written in it takes effect
  nowhere.

## What other projects need to know about this one
Updated: 2027-01-02

- How to read and how to write an activity file are in
  `kgm-project-state/AGENTS.md` under "Reading an activity file" and "What goes in
  the body".  Reading only the newest section can miss both the current state and
  every rejected approach.
- Every repository on this machine is governed by `standing-instructions.md`.
  Where it and a repository's `AGENTS.md` disagree, `AGENTS.md` wins.
- A rule change follows one order: edit the canonical copy, commit, deploy, then
  start a new session.  The deployed copy is never edited by hand, and a change
  takes effect only in a session started after the deploy.
- Which file a new rule belongs in, and whether text alone is enough, is answered
  by `kgm-agent-rules/AGENTS.md` under "Where a new rule goes."
- This project writes the shared governing files and tools in `kgm-project-state`.
  A project that finds one of them wrong reports it, as `AGENTS.md` states under
  "Ground rules".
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
  own.  It never sends, replies to, reacts to, labels, or modifies any email,
  Slack message, meeting note, or file.
- The board is not a complete record of commitments made before 16 December 2026.
  The windows are under "Current state".  OneNote is never swept, and Hover Energy
  is the only Slack workspace swept.
- The board creates two repeating tasks itself, and no sweep proposes them: the
  weekly Aevit summary to Emerald, due every Thursday at 8:00 am, and the
  consulting invoices to Aevit Solutions and Aevit Services, due on the first of
  every month at 8:00 am.  Each appears when the board page is next opened after
  that time, and not before.
- Northern Lights has no lane on the board, so its commitments are not tracked
  there.  A commitment from a Northern Lights meeting reaches the sweep through
  Granola only, and one made by email or in Slack reaches it not at all.
- The Garrett Downen distinction, which the sweep applies on the Gmail and Granola
  sources and states in full in its prompt, is a fact about the people on Eldora
  and Aegis rather than a property of the sweep.  The Aevit project owns it and
  `aevit.md` records it.

## Terms used only in this project
Updated: 2027-01-02

- Entry, or an entry number such as entry 193: one numbered use case in
  `ai-use-cases-200.md`, carried by the same number through the sorted and
  down-selected documents.
- Fit: which tool an entry suits, recorded as Chat, Code, Codex, Claude, ChatGPT,
  or Agent, as defined by the column key in `ai-use-cases-200.md`.
- The four-point scale: the classification applied to each kept entry, reading
  working, failing, occasional, or not yet attempted.  The source document words
  the last three as not working, sometimes, and want to try.
- Proposal, or a staged proposal: a candidate commitment the sweep writes to
  `proposals/<id>` for triage.  It is not a task until Garrett approves it.
- Pass: one of the eleven one-time backfill runs of 24 and 25 November 2026, logged
  at `sweeplog/pass-NN`.  A scheduled run of the sweep is not a pass and is logged
  at `sweeplog/run-YYYY-MM-DD`.
