---
project: AI Stuff
effort: Escalation protocol and cross-project state
chats: [escalation protocol and cross-project state]
updated: 2026-12-31
---

# Escalation protocol and cross-project state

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

## 2026-12-28, escalation protocol and cross-project state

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
