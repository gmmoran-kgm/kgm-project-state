---
project: AI Stuff
effort: Consulting board and sweep ownership
chats: [board and sweep ownership move]
updated: 2027-01-01
---

# Consulting board and sweep ownership

## 2027-01-01, glossary candidate correction

**Done.**

- Corrected one statement in the section below, which recorded that LLC, PDF, and
  PCIe all remain undefined in `GLOSSARY.md` by choice.  PCIe was defined on
  2027-01-01 in commit 8db8ff9, because its expansion is not general knowledge and
  it appears in two project files.  LLC and PDF do stay out, recorded as a dated
  decision in `ai-stuff.md`, and `tools/check_terms.py` goes on reporting them at
  every run, which is the check working as designed.

**Tried and not kept.**

- Correcting the statement where it stands.  A section records what one chat did at
  the time, so an in-place edit would hide that the judgment moved.

**Where it stands.**

- The section below is accurate apart from that one statement.  Its heading reads
  2026-12-28, which is Mountain time;  the work was 2026-12-29 UTC, as its own
  first line says.  Left as written rather than restated under the UTC ground rule,
  which was adopted after it was written.

## 2026-12-28, board and sweep ownership move

Worked the evening of 28 December and recorded on 31 December from the same chat.
The twelve commits carry git dates of 2026-12-29 because they were made after
5 pm Mountain.

**Done.**

- Took ownership of the consulting board and its task sweep in `ai-stuff.md`,
  after the Aevit project released them the same day.  Twelve commits in all.
- Read the sweep's live scheduled task definition rather than working from the
  briefing.  That is what found the problem the briefing did not know about: the
  task is bound to the claude.ai project "Work - Aevit" and its prompt instructed
  each run to read the configuration document from that project's knowledge, which
  the document had just left.
- Edited the task prompt twice.  First to stop looking for the document and to
  carry the four facts that existed only in it.  Then to add the coverage ledger
  and the gap check.
- Cut `claude/consulting-board-sweep-config.md` back to a record of the board, the
  scheduled tasks, and the backfill coverage, leaving the prompt as the only
  operative configuration.
- Wrote the two-step message that moved the Aevit tooling knowledge, then wrote
  `claude/tooling-knowledge.md` from what the Aevit chat returned.  Two steps
  because project isolation means the content can only cross by Garrett copying it,
  and a deletion instruction sent first would have destroyed it.
- Amended `AGENTS.md` and `KICKOFF.md` to name this project as the owner of
  `GLOSSARY.md`, which no session could previously write, and to state the
  promotion path.  Tightened it afterward to require a paste-ready definition,
  because the first wording said only "flag it" and left the next step vague.
- Added sixteen terms to `GLOSSARY.md`, taking it from thirteen to twenty-nine:
  COD, EoR, EPC, ERCOT, FEOC, HVCB, ITC, MPT, OPGW, SGIA, lane, KGM, MW-AC, MW-DC,
  O&M, and X2D.
- Built `tools/check_terms.py`, which reports acronym-shaped terms used in two or
  more project files and absent from the glossary, with a line of context from
  each.  Its first run returned eight candidates, five of which were real.
- Corrected the briefing's claim that removing the Garrett Downen filter from the
  configuration document would break the sweep on Gmail and Granola.  The task
  prompt states that filter in full, so removing it would have cost detail, not the
  filter.  `aevit.md` carried the same wrong reason and the Aevit project fixed it.

**Tried and not kept.**

- Re-homing the sweep's scheduled task to this project.  `update_trigger` changes a
  task's name, schedule, enabled state, model, and prompt, but cannot move it
  between claude.ai projects.  Deleting and recreating it in an AI Stuff chat would
  re-home it and destroy its run history, which is the thing that was deliberately
  protected when the superseded task was paused rather than deleted.  Editing the
  prompt so the task depends on nothing outside itself was taken instead.  This is
  the finding that closed off the obvious approach;  do not spend time on it again.
- Keeping a copy of the configuration document in the Aevit project so the task
  could still read it.  Two copies with nothing keeping them in step, which is the
  problem that was being removed.
- Per-project `GLOSSARY_<project>.md` files feeding the shared glossary.  Each
  project file already has a terms section serving that purpose, and nothing would
  tell this project that such a file had changed, which is the failure that left ten
  terms outside the glossary for a month.
- Promoting `proposal` and `pass` to the glossary alongside `lane`.  `aevit.md` uses
  proposal only in "request for proposal" and `home-lab.md` uses pass only in "Plex
  Pass", so neither is cross-project.  The check flags both, which is the limit its
  context lines exist to expose.
- Claiming both rescued inventory lines existed nowhere else.  The Eldora extracts
  line was already in `aevit.md` and in Section 4.11 of the knowledge transfer
  document.  Only the memory file list needed rescuing.

**Where it stands.**

- Garrett's decisions from this chat: the Northern Lights lane waits until that
  engagement resumes, the standing-instructions half of the 19 December proposal is
  closed as already satisfied, and the verification routine's split stands with its
  drift accepted rather than designed out.
- The ledger has run once, on 30 December, and wrote `sweeplog/run-2026-12-30`.
  The prediction made in this chat, that a first run would have nothing to compare
  against and would report no gaps, was wrong.  With no prior run record the run
  fell back to the backfill pass logs and reported four real gaps: Granola from
  4 November to 15 December apart from three meetings, Outlook and Gmail from
  25 November to 15 December, and Slack before 16 December.
- That run also surfaced something nobody had asked about.  Board tasks created
  between 2 and 28 December show that sweeps ran in that period without writing any
  run record, so roughly four weeks of coverage cannot be verified at all.  Nothing
  can reconstruct it.  That is the gap the ledger exists to stop recurring.
- The first run using a previous run record as its baseline is Friday 1 January.
- LLC, PDF, and PCIe remain undefined in the glossary by choice, being general
  rather than domain shorthand.  The script's `IGNORE` list can silence them.
- Nothing keeps the two halves of the split verification routine in step, and the
  names have already diverged once.  The mapping between the two names for check 8
  is recorded in `claude/tooling-knowledge.md`.
- The outcome of all of this is in `ai-stuff.md` in detail and is not repeated here.
