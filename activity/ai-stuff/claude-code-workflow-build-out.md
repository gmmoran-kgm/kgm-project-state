---
project: AI Stuff
effort: Claude Code workflow build-out
chats: [workflow build-out and spin-off chat plan]
updated: 2026-12-31
---

# Claude Code workflow build-out

## 2026-12-31, workflow build-out and spin-off chat plan

One chat, run across 26 to 31 December 2026.  Its substantive work was done on 27
and 28 December;  this section was written on 31 December.

**A numbering warning.**  The numbers in this file all refer to one thing: the six
spin-off chats that are this effort's output, numbered 1 through 6.  They are the
deliverable rather than sections of this file, and each is written as "spin-off
chat N" so it cannot be read as a section label.  Sections of this file are
labeled by what they contributed, never by an ordinal, per `AGENTS.md`.  Spin-off
chat 1 has its own activity file at
`activity/ai-stuff/escalation-protocol-cross-project-sharing.md`.

**Done.**

- Reviewed twelve phone screen recordings covering Claude and Claude Code
  developments, all sourced from social media.  No transcripts were available and
  the speech model could not be downloaded, so the captions were recovered by
  extracting frames with `ffmpeg` at three frames per second, running optical
  character recognition over them, and deduplicating the result in Python.
- Verified every repository and product claim against a primary source before
  accepting it.  The advisor tool is deprecated and turns off on 5 January 2027 for
  subscriptions and the Console, and on 20 January 2027 for the Amazon and Google
  cloud routes.  One video misdescribed Claude Code Projects on two counts:
  thread sharing moved behind a creation-time toggle rather than disappearing, and
  threads run in parallel rather than in order.  `karpathy/autoresearch` was
  presented as a general orchestration framework and is a single-GPU training loop
  of roughly 630 lines.
- Read every `CLAUDE.md` and `AGENTS.md` under `C:\github` together with
  `kgm-agent-rules/standing-instructions.md`, then measured the character count of
  all seventeen instruction files.  `hover-digital-twin/AGENTS.md` is 31,844
  characters across 579 lines;  `standing-instructions.md` is 3,361;  every
  `CLAUDE.md` is between 11 and 359.
- Established that `kgm-agent-rules` already was the shared conventions repository
  that this chat had proposed building, and that roughly sixty percent of the
  escalation list drafted here was already in force.  Three gaps remained: no
  escalation protocol, no compaction instructions anywhere (a search for "compact"
  returned nothing across all seventeen instruction files), and no cross-project
  state for the four projects owning no repository.  The first and third became
  spin-off chat 1 and are now closed.
- Produced two deliverables, both held in the AI Stuff project rather than in a
  repository: `claude-workflow-build-out.md`, carrying the corrections and the
  answers behind them, and `new-chat-kickoff-messages.md`, carrying six
  copy-and-paste kickoff messages.
- Scoped the work into six spin-off chats so that each starts with its own reading
  list rather than inheriting this chat's context.
- Revised the four downstream kickoff messages on 28 December, after spin-off
  chat 1 closed, so that each asks for the named repositories it needs rather than
  all of `C:\github`.  Spin-off chat 2 was deliberately left asking for the whole
  tree read-only, because its instruction-file audit spans every repository, with
  an instruction to state that reason when it asks.

**Tried and not kept.**

The four corrections below were issued against this chat's own earlier claims,
after the repositories were read.  They are the reason a repository read is a
prerequisite in every kickoff message rather than a courtesy.

- The three-dimensional vortex free-wake solver was described as undergoing
  numerical stabilization and was proposed as the confirmation step for finalist
  designs.  It is retired, as of 8 December 2026.  Every case reports a power
  coefficient above the Betz limit of 0.593 and a thrust exceeding what its own
  wake can support.
- DU06-W-200 at solidity 0.30 and tip-speed ratio 4.0 was proposed twice as the
  validation anchor and once as the first validation-run case.  It is retired as an
  acceptance case.
- Solidity was used throughout as a range of ten to forty percent.  Solidity is
  N·c/R, and Hover's value is 0.94.  The percentage figures are circumference
  coverage, which is N·c/(2·pi·R) and is never solidity.
- The technical library was described as holding about 150 papers with the reading
  still to do.  It holds 248, and the Phase 3 reading is complete.

The remainder were ruled out or paused rather than corrected.

- **The advisor tool.**  Deprecated, with the dates above.  Not adopted and not
  worth building anything around.
- **The embedding index over the technical library.**  Paused in favor of an index
  table carrying metadata.  A throughput estimate given here, that embedding the
  corpus was an overnight processor job, was withdrawn as stated with more
  confidence than it deserved and revised to a method instead: embed fifty
  documents, time it, and multiply.
- **Cross-session messaging.**  Not set up.  The feature exists from version
  2.1.234 on Windows, with `ListAgents` and `SendMessage`, an inbound policy, and a
  peer-isolation setting, but nothing here depends on it yet.
- **The Claude Code project coordinator.**  Examined and not adopted.  An existing
  Claude project cannot be converted, so adopting it would mean starting new ones.
  The first recommendation here named `hover-vawt-aero` and was withdrawn after
  that repository was read: the work there is capability assessment and validation
  judgment rather than a task stream, and it is the one repository whose push
  policy means a coordinator's threads would push.  `hover-digital-twin` replaced
  it as the candidate to assess.  Threads do not inherit a repository's
  `settings.json` hooks, permission rules, or environment, so no hook-based guard
  rail reaches them.
- **Superpowers and Agent Skills.**  Neither installed.  `obra/superpowers` was
  confirmed on the official marketplace and `addyosmani/agent-skills` was
  confirmed and cloned for reading only.  Its structure was measured rather than
  described: twenty-five skills sharing a common section layout, ten commands, and
  five agent personas.  Nothing was adopted from either.
- **Hook-based re-injection after compaction.**  Paused.  A `SessionStart` hook
  with the `compact` matcher is the mechanism, and the gap it would address is
  real, since no instruction file mentions compaction at all.
- **The autoresearch design loop.**  The recommendation to build one was withdrawn
  as premature.  A search loop needs an evaluator that can be trusted inside the
  search space, and the aerodynamic codes do not currently provide one: one solver
  carries a documented bias inside a stated envelope, one is retired, the fast gate
  certifies that output is unchanged rather than correct, and no current acceptance
  case exists.  A loop built on an uncharacterized bias produces confident rankings
  with no ground truth beneath them, presented with the apparatus of a result.
- **RTK.**  Examined and not adopted.  It rewrites Bash commands through a
  `PreToolUse` hook, and the built-in Read, Grep, and Glob tools bypass hooks
  entirely, which is most of the bulk-reading workload it was being considered for.
- **Skepticism about model routing in mods.**  This chat flagged a video's claim
  that a mod can route a request to a cheaper model as unverified.  The mods
  documentation describes it directly.  The claim was correct and the skepticism
  was wrong.
- **The claim that desktop and terminal sessions are separate pools.**  Wrong as
  stated.  Claude's awareness of other sessions excludes command-line ones, but
  sessions move between surfaces through `/desktop`, `claude --desktop --resume`,
  and `/resume` inside the desktop application, and the desktop continues the same
  session rather than a copy.
- **Treating a fresh-context subagent as an independent reviewer.**  A `rule-check`
  subagent was recommended here for checking a proposed change against the
  repository rules.  Its limit was not stated at the time and was added to the
  spin-off chat 2 message afterward: a subagent is the same model as the session
  that spawned it, so running several and taking their agreement is a consensus
  filter rather than an independence filter.  What it buys is a context that has
  not seen the argument producing the change.  It does not replace the Codex
  cross-check, which uses a different vendor's model.

**Where it stands.**

- The effort is not finished, so no project-file milestone has fired and
  `ai-stuff.md` was not touched by this chat.
- Spin-off chat 1, the escalation protocol and cross-project state, is complete as
  of 28 December 2026.  Its record is
  `activity/ai-stuff/escalation-protocol-cross-project-sharing.md`, and this
  repository is its output.
- Spin-off chat 2, hooks and subagents, was started on 28 December 2026.  Its
  current state is not known to this chat and is not recorded here.
- Spin-off chats 3, 4, and 5 have not been started.  Spin-off chat 3 covers moving
  content out of `hover-digital-twin/AGENTS.md` into skills, spin-off chat 4 covers
  the technical library and the engineering index, and spin-off chat 5 covers the
  aerodynamic solver capability assessment.
- Spin-off chat 6, a local dictation application, is optional and off the critical
  path.  It is independent of the other five and may never be started.  The same
  subject is recorded as open and gated on pricing the commercial alternatives in
  `activity/ai-stuff/external-ai-tooling-reviews.md`, which is the effort that owns
  it;  this effort holds only the kickoff message.
- Two findings in this chat were carried into the spin-off chat 2 message and
  belong to the tooling-reviews effort rather than to this one: the behavior of
  `/doctor` and `/doctor prompt-audit`, and the apparent tension between slimming
  `CLAUDE.md` and the three-level instruction architecture.  The measurements above
  resolve the second for these files.  `standing-instructions.md` at 3,361
  characters sits far below the 40,000-character per-file warning, so the tension
  does not apply to it;  `hover-digital-twin/AGENTS.md` at 31,844 characters is the
  only file near it, which corroborates the spin-off chat 3 recommendation independently.
- No recommendation made in this chat has been recorded as a decision.  Every item
  under "Tried and not kept" is either a verified fact, a correction this chat
  issued against itself, or an assessment that was not adopted.
