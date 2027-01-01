---
project: AI Stuff
effort: Escalation protocol and cross-project sharing
chats: [standing instruction rules and the cross-project design, escalation protocol and cross-project sharing]
updated: 2027-01-01
---

# Escalation protocol and cross-project sharing

## 2027-01-01, date convention and ai-stuff.md status corrected

Corrections only.  This chat did no new work on the effort.

**Done.**

- Recorded that two statements in the section below have been overtaken by later
  work, rather than editing that section.

**Tried and not kept.**

- Nothing.

**Where it stands.**

- Every date written in this repository is UTC.  That is a ground rule in
  `AGENTS.md` and a dated decision in `ai-stuff.md` on 2027-01-01.  A session
  working in Mountain time therefore writes the next day's date after 5 pm, which
  is accepted.  The statement below that the convention is unstated no longer
  holds.
- `ai-stuff.md` is current.  Its newest section date is 2027-01-01, and
  `tools/check_freshness.py` reports zero commits after that date in both
  repositories it names.  The statement below that it is behind no longer holds.

## 2026-12-31, KICKOFF and freshness check follow-on

The same chat, carried on across 28, 30, and 31 December after the section below
was closed.  Not a second chat, so the `chats:` list is unchanged.

**Done.**

- Renamed this file to `escalation-protocol-cross-project-sharing.md` with
  `git mv`, and loosened the slug rule from three or four words to three to five,
  so the worked example no longer broke the rule it illustrates.
- Added the two paste messages and a one-sentence version to `KICKOFF.md`,
  retitled it "Working in kgm-project-state" since it now covers two jobs, and
  gave it a routing paragraph so a chat told only to read it can tell which task
  it has.
- Corrected the stub count in `ai-stuff.md` after a report from the Hover Energy
  project, which does not write that file.
- Covered the full-mount case in `KICKOFF.md`: a project that owns repositories
  under `C:\github` may mount the whole tree, a project that owns none may not,
  and four consequences follow.
- Corrected that bullet the next day after a report from a Northern Lights
  session, and recorded the cause as a dated trap in `AGENTS.md`.
- Changed `tools/check_freshness.py` to look for each repository by its own name
  beside this one where the recorded path does not resolve, so a chat session
  reports on whatever is mounted and prints the path it actually used.
  `AGENTS.md` and `KICKOFF.md` changed in the same commit.
- Identified that `kgm-agent-rules/.gitattributes` pinned `*.md` to LF but not
  `*.template`, which Garrett then fixed.

**Tried and not kept.**

- Claiming the freshness check works under a full mount.  Written on 30 December
  and reversed on 31 December.  The 28 December output was misdiagnosed as the
  repositories being unreachable, when the cause was that a chat session reaches
  the same folders at a different spelling.  Mounting more never helped.
- Leaving the freshness check's prose alone, and dropping the step from
  `KICKOFF.md` altogether.  Both were offered; fixing the script was taken
  instead, because it was the only option that lets a project session see whether
  its file is behind.

**Where it stands.**

- No project file is a stub.  All six are filled in.
- The freshness check has run from Windows, where every repository resolves, and
  from a chat session, where the mounted ones resolve through the fallback.
- `KICKOFF.md` covers both mount cases and routes by task.
- `ai-stuff.md` is behind by the check's own measure: its newest section date is
  28 December, and both repositories it names have moved since.
- Whether a section date is local or UTC is still unstated.  The check prints UTC
  commit dates against local section dates, so after 5 pm Mountain it can show
  tomorrow's date against today's work.
- Four items remain out of scope and are recorded in `ai-stuff.md`: the two
  escalation edits, the hook session, where subagent definitions live, and
  `settings.json` being unversioned.

## 2026-12-28, escalation protocol and cross-project sharing

**Done.**

- Parts 1, 2, and 3: the escalation protocol, the scope-of-change rules, and the
  rule placement rule, in `kgm-agent-rules`, committed, deployed, and pushed.
- Part 4: `kgm-project-state` created and pushed, holding its ground rules, the
  shared glossary, `KICKOFF.md`, the index generator, the freshness check, six
  project files, and this activity file.
- `ai-stuff.md` written in full from that project's own documents and memory.
- `standing-instructions.md` gained a Project state section, placed eighth of
  fifteen, deployed and verified.
- The activity file format settled: one file per work effort, one section per chat,
  newest first, carrying what was done, what was tried and not kept, and where it
  stands.  Activity files do not roll off.
- Six milestones defined for when a project file is updated.  The fifth is that
  finishing a work effort is itself a milestone, which is the only one that fires
  without someone noticing.
- `templates/AGENTS.md.template` and `templates/CLAUDE.md.template` rewritten,
  replacing angle-bracket placeholders with TODO markers and correct defaults.
- `claude/cross-project-state-kickoff.md` reworked from a brief into a record of
  completed work, with its stale counts and hash removed.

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
- Running `check_freshness.py` from the writing session.  It cannot see the
  repositories from there, so the instruction is to run it, report that it could
  not, and hand the command to Garrett.

**Where it stands.**

- Part 4 is complete.  All six open items from its brief are closed.
- `kgm-project-state` is at f129e1a and `kgm-agent-rules` at 15eccc0, both pushed.
- `ai-stuff.md` is complete.  It is not a stub and needs no further work.
- Five project files are stubs awaiting their own projects.  `KICKOFF.md` is what
  each project reads before starting.
- `check_freshness.py` has never run anywhere it can see the repositories.
- `kgm-agent-rules/.gitattributes` pins `*.md` to LF but not `*.template`, so git
  warns that both templates will be converted to CRLF.  One line fixes it.
- Four items remain out of scope and are recorded in `ai-stuff.md`: the two
  escalation edits, the hook session, where subagent definitions live, and
  `settings.json` being unversioned.

## 2026-12-28, standing instruction rules and the cross-project design

Ran earlier on 28 December than the section above, which is why it sits below it.
Its work appears there as one summarizing bullet; this is the record of it.

**Done.**

- Added an Escalation section to `standing-instructions.md`: twelve numbered
  conditions and a required format.  ESCALATE on its own line, then what was
  asked, which numbered condition fired, what was completed before stopping and
  whether it is committed, the options, and what each would cost or risk with the
  least reversible one named.  A recommendation labeled as a recommendation is
  permitted; acting on a choice is not.
- Cut the proposed condition list from seventeen to twelve.  Four were dropped as
  already covered by existing sections, two were folded into the sections they
  extend and left in the list as pointers rather than restated rule text, and one
  was moved to the repository level.
- Added a Work split across agents section: an agent receives file paths rather
  than contents, an agent writes exactly one file at a path given to it, and the
  orchestrator is the only writer of shared state.  Stated conditionally, so it is
  inert in the repositories that never fan out.  A fourth proposed rule, that no
  agent reads another agent's working context, was left out because it states how
  the tool already behaves rather than a rule.
- Added "Where a new rule goes" to `kgm-agent-rules/AGENTS.md`: two independent
  questions rather than one three-way sort.  Where does the text live, and is text
  enough.  Separating them is what allows a rule to be universal text and an
  enforced block at the same time, which a single sort cannot express.
- Added the compaction instruction, "Summarizing this conversation", with eight
  items to preserve.  Two were added to the draft: whether anything is uncommitted
  or unpushed, and which step of a stated order of operations is complete.
- Added "Scope of a change": the smallest change that satisfies the request,
  search for an existing function before writing one, prefer editing a file to
  creating one, no defensive paths for conditions never observed, and no
  restructuring the request did not touch.  The line-count clause was scoped to
  existing files and gained a second trigger for a file the request did not call
  for.
- Reordered `standing-instructions.md` by the cost of getting each rule wrong,
  then by when in a session it applies, with reference material last.  Fourteen
  sections at that point.  Escalation moved from eighth to third, the compaction
  instruction from third to last.  Cross-references were rewritten as plain
  section names, because "above" and "below" break on the next reorder.
- Extended Session start to ask whether to push when anything is unpushed, which
  closed an item left open by the 26 December rule file review.
- Added `.gitattributes` pinning `*.md` to LF in `kgm-agent-rules`, so a later
  checkout cannot convert the working copy to CRLF and leave the deployed file
  reporting a mismatch on content that is identical.
- Commits `5c26da3` for the escalation protocol, the fan-out rules, and the
  placement rule; `74ee7a6` for `.gitattributes`; and `3b67df2` for the compaction
  and scope rules and the reorder.  Deployed after the first and the last,
  check-sync clean both times, all three pushed.
- Updated `claude/new-repo-setup.md` in the AI Stuff project to point at "Where a
  new rule goes" rather than restate part of it.
- Corrected the `autoMode.environment` block in
  `C:\Users\garre\.claude\settings.json`, which described the work as
  "hobby/personal technical-library project work" and recorded an inferred
  organization as a finding.  Auto mode weighs risk against that text.
- Designed Part 4 here as eighteen decisions, saved them as
  `claude/cross-project-state-kickoff.md` in the AI Stuff project, and handed them
  to a new chat.  That chat built this repository and wrote both sections above.

**Tried and not kept.**

- The `settings.json` correction was undone by a rollback command run by mistake.
  The recovery line, `Copy-Item settings.json.20261228_114417.bak settings.json
  -Force`, had been written inside a numbered list as the failure branch of step
  seven.  Step seven passed, the rollback was then run in sequence, and the
  "hobby" text came back.  `Compare-Object` against the backup returned nothing,
  which reads as success and was in fact proof that the fix was gone.  The backup
  is why this cost minutes rather than the file.  Recovery commands belong in
  their own block, outside the numbered steps.
- Rebuilding `settings.json` from screenshots, which was offered once the file had
  been edited twice and had two array elements joined onto single lines.  The live
  file was copied into `C:\github` instead, corrected there, and copied back, so
  nothing was reconstructed.  Verified afterward as twenty-five environment
  elements before and after, exactly one changed, and everything outside that
  array identical.
- An absolute "Do not choose" in the ESCALATE format.  Replaced by permitting a
  labeled recommendation, because the standing instructions already require
  challenge and already define the safe form of an opinion.
- A hard two hundred line cap on a project file.  Replaced by a review trigger,
  because a rule most easily satisfied by deleting something still true works
  against the file it is meant to protect.
- Naming activity files after the chat that writes them.  Replaced by naming them
  after the work effort, because a fresh chat is started for each work session, so
  a per-chat file would accumulate near duplicates of one effort and a chat cannot
  reliably read its own title.
- Four of the seventeen proposed escalation conditions, and a condition requiring
  escalation before producing any number bound for a deliverable.  That last one
  fires on ordinary work in two repositories, and a keyword that appears in
  ordinary work stops functioning as a signal for the other conditions.

**Where it stands.**

- Parts 1, 2, and 3 are complete, deployed, and pushed, and take effect in any
  Claude Code session started after the deploy.
- Part 4 was designed and handed off here, not built here.  The sections above
  record what the receiving chat built.
- Escalation condition 1, solver assumptions, was decided to move to the
  repository level and was not done.  Two edits remain:
  `hover-digital-twin/AGENTS.md`, where "Ask before changing a modelling
  assumption" should reference the escalation protocol, and
  `hover-vawt-aero/AGENTS.md`, where reading `CAPABILITY_REGISTER.md` is a reading
  duty and should become a stop.
- No Claude Code hook exists.  `settings.json` carries one `autoMode.soft_deny`
  rule and no `hooks` key.  The hook session was deferred, with canonical
  definitions in `kgm-agent-rules`, deployed and verified the way the instruction
  file already is, as the target.
- Where subagent definitions live is undecided.
- `settings.json` is not under version control and has no deploy or sync check.
  A backup sits at `C:\Users\garre\.claude\settings.json.20261228_114417.bak`.
