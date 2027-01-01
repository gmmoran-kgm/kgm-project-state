---
project: AI Stuff
effort: Model and effort selection
chats: [Chat 1 - model and effort selection]
updated: 2026-12-31
---

# Model and effort selection

## 2026-12-31, Chat 1

Work done on 21 and 22 December 2026.  This section written on 31 December.

**Done.**

- Wrote `claude/claude-model-and-effort-guide.md` into the AI Stuff project as a
  companion to `ai-landscape.md`.  The landscape brief keeps the cross-vendor price
  table and the open-weight and local-hardware picture; the new guide covers Claude
  selection only, so the two do not overlap.  Every figure in it was verified
  against Anthropic documentation on 21 December and the sources are listed in the
  document.
- Delivered a dated copy for download as
  `20261221_v1_0_ClaudeModelAndEffortGuide.md`.
- Made two corrections against Anthropic's own documentation.  First, Opus 5
  remains selectable although it is no longer one of the four current models, and
  at $5 and $25 per million tokens it now costs more than Opus 5.5 at $4 and $20,
  so no cost argument supports staying on it.  Second, the fifth effort level is
  named "Extra high", shown as `xhigh` on the application programming interface,
  and not "Extra".
- Established that model and effort are selected before a prompt is submitted, so
  by the time the prompt is read the selection has been made and the tokens
  committed.  Any recommendation Claude offers in its reply is therefore
  retrospective, and it was itself produced at the setting in question.  A model
  running at a low effort level is also the model least likely to notice that the
  level was wrong.
- Recorded the available partial mechanisms.  The Auto model router picks a model
  and effort level from a new chat's first message, but it has been an Enterprise
  beta since 14 December 2026 and does not cover Claude Code, so it is unavailable
  on a personal plan.  Claude Code model and effort control, including per-subagent
  overrides, is the closest automatic equivalent and adds no round trip.
- Proposed a structural test for where Fable beats Opus, in place of Anthropic's
  own circular guidance to move to Fable when Opus at higher effort falls short.
  Fable earns its place when three conditions hold together: the problem has many
  simultaneously binding constraints, a locally plausible answer can still be
  globally wrong, and the answer cannot be checked cheaply.  Strip any one
  condition and Opus 5.5 at High or Extra high is the correct choice.  A problem
  that is merely long is an Extra high question rather than a Fable question.
- Applied that test to this project's work.  Patent claim construction, scenario
  register completeness, standards cross-mapping, and bankability assessment
  satisfy all three conditions.  Solver validity questions do not, because the
  binding constraint there is physics validation against tunnel data rather than
  reasoning depth.  Document drafting and bounded code review also fail the test.
- Recorded three selection traps in the guide: the default effort level differs by
  model, so moving from Opus 5 to Opus 5.5 without adjusting it silently drops one
  level; levels are not calibrated identically across models, so a level does not
  name a fixed quantity of reasoning; and setting a level to the one already marked
  Default changes nothing.
- Established Garrett's stated position for this effort: he runs Opus 5.5 at High
  on the Max plan and has not come close to his included usage, so usage is not his
  binding constraint, and he agrees that his risk is under-powering a hard problem
  rather than overspending.

**Tried and not kept.**

- Instruction text to make Claude flag a mismatched model or effort level.  Three
  drafts were written and none was kept.  The first flagged overspending, which was
  wrong once Garrett stated that usage is not his constraint.  The second was
  revised to flag under-powering instead, but still hardcoded model versions, the
  plan name, and the claim that usage limits are not binding, all of which go stale
  while saved instructions are applied indefinitely and cold.  The third removed the
  version numbers, made the placement of the flag conditional on whether the
  recommendation is to stop and rerun, and moved the text from account scope to
  project scope, on the grounds that the account spans genealogy, creative writing,
  and personal admin where such a flag is noise.
- **No instruction text was added to any settings in this chat.**  Nothing was
  changed at the account level or the project level.  An attempt to offer the
  account-level edit as a one-click proposal returned no card, so the text was
  handed over to paste manually instead, and it was not pasted.
- Recommending a manual triage turn, in which a prompt is first sent to a cheaper
  model at low effort to classify rather than answer.  It works, but it adds a full
  round trip and for most requests the overhead exceeds what the correct setting
  would have saved.  Set aside except before a long agentic session or a batch
  operation.
- Treating Max effort as a working setting.  Anthropic's documentation records that
  Max adds significant cost for relatively small gains and can cause overthinking,
  and the guidance for Fable is to reserve it for measuring the ceiling.  The
  position taken instead is that Max is a diagnostic instrument: run it once to
  establish whether a correct answer is reachable, then find the lowest level that
  reproduces it.

**Where it stands.**

- `claude/claude-model-and-effort-guide.md` is in the AI Stuff project and is the
  document of truth for this effort.  It carries nine sections, an open questions
  list, its sources, and a change log.
- The guide still lacks two things.  It does not carry the Max-plan Fable detail,
  namely that on Max and Ultra plans and premium Team seats Fable counts toward plan
  usage limits up to 50 percent of the weekly limit and drains that pool faster than
  other models, which is the case that applies to Garrett.  It also does not carry
  the Fable selection test described above, nor the paired comparison proposed for
  validating it.
- The guide's own open questions list is partly stale as a result.  It still asks
  which plan is active, which Garrett has since answered as Max.
- The paired comparison was proposed and not run: the same prompt to Opus 5.5 at
  Extra high and to Fable 5.2 at High, in two fresh chats in the same project, on a
  problem from the patent or scenario register work whose correct answer is already
  known, compared on whether the constraint interactions were caught.  Fable at Max
  was excluded deliberately.
- Whether the Claude Code session default should move from Sonnet 5.5 to Opus 5.5
  is open.  It is currently used for both bounded edits and multi-file work, and
  Sonnet 5.5 is defensible only for the first.
- One question was raised and left unresolved: whether the drafted instruction text
  contained British English.  A scan of the three instruction drafts and the guide,
  3,488 words, against the common British and American spelling pairs returned zero
  hits, and the word list used was not exhaustive.  Garrett closed the effort before
  identifying a specific word.
- Garrett closed this effort on 31 December 2026.  Nothing is in progress.
