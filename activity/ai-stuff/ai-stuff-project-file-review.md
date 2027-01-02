---
project: AI Stuff
effort: AI Stuff project file review
chats: [external findings verified, corrections applied, and the Claude Code reports obtained, full read against the cross-project test]
updated: 2027-01-02
---

# AI Stuff project file review

## 2027-01-02, full read against the cross-project test

Stage two of the effort, which is the 200-line review trigger itself.  Every line of
`ai-stuff.md` was read against the test in `AGENTS.md`, whether another project would
need to know it.  Changes were put to Garrett as numbered proposals, and he approved
all of them.

**Done.**

- Applied forty numbered changes, taking `ai-stuff.md` from 501 to 416 lines.  The
  read was made at commit `a049b5a`, at 482 lines.  The stage one chat committed to
  the same file twice while this chat ran, so the approved text was rebased onto
  `ccd800e` before it was written.
- Corrected the sweep coverage gaps, which the file understated.  Coverage is
  recorded and continuous from 16 December 2026, from `sweeplog/run-2026-12-30` and
  `sweeplog/run-2027-01-01`.  Before that, one set of windows was never read and
  another was read by sweeps that left no record.
- Corrected the account of automatic movement on the board by reading the live page.
  It runs three movements rather than one, and all of them run when the page is
  opened.  Repeating tasks appear the same way:  the task due Thursday 24 December
  was created on Monday 28 December.
- Removed a false statement that the sweep document and the sweep prompt carry the
  same rules twice.  The document was cut back to a record on 28 December 2026.
- Corrected a superseded decision.  The file said the other projects' activity
  sections would keep their chat ordinals, and commit `7c996e4` records that Garrett
  authorized the sweep later the same day.  No ordinal remains in any activity file.
- Corrected two open questions.  The instruction file size had been measured and the
  result never carried over, and it was measured again here:  `standing-instructions.md`
  is 8,756 characters at `2797f2a`, against a 40,000-character warning.  The decided
  mechanism for guards is no longer a Claude Code hook.
- Corrected two smaller statements:  `check_activity.py` applies five rules rather
  than four, and the Fit column also holds Agent and ChatGPT.
- Replaced the restated activity file rules, ownership rule, and glossary procedure
  with pointers to `AGENTS.md`, keeping each decision's date and reason.
- Recorded Garrett's decision that the AI Portability effort gets its own repository,
  created once other work is complete.
- Checked every reference.  The sweep, its paused predecessor, and the four Aevit
  weekly tasks exist as stated.  The weekly AI landscape task is
  `trig_01JSyAn3JnMNKRa3HFDB26G8`, and the 5 April 2027 recheck is
  `trig_01FNwLAG7d4NuCz4vnAWcMem`.  Every `kgm-agent-rules` reference holds at
  `2797f2a`.
- Moved one piece of evidence out of `ai-stuff.md` with the closed question that held
  it:  the file was not being read end to end, because a line calling one project file
  a stub survived four days after that file was filled in, and was corrected only
  because a separate effort happened to read that section.

**Tried and not kept.**

- Proposal 41, which restated where `claude/github-repo-conventions.md` sits.  Commit
  `ccd800e` closed that question while the proposal was awaiting approval.
- Copying the coverage windows from the 30 December run record.  That record counts
  logged passes only, so it reports Granola from 17 to 24 November and Slack from
  18 November to 2 December as gaps.  `claude/consulting-board-sweep-config.md`
  records both as read, and board tasks staged from meetings of 20, 23, and
  24 November agree with it.
- Recording the hooks effort from a partial reading of its chat.  That chat is still
  in progress and writes its own record.
- Removing the sweep improvement list as unbuilt work.  It exists nowhere else, and
  `aevit.md` relies on one clause of it, so it moved to "Open questions" intact.

**Where it stands.**

- The review is finished, and Garrett closed the effort on 2027-01-02.  Two items
  it raised are open, and both are in `ai-stuff.md` under "Open questions".
- Open, the trust list:  Garrett has not chosen who corrects the `autoMode`
  `environment` list.  The options put to him were the hooks chat, as part of its
  deploy of `settings.json`, himself now, or leaving it.  The recommendation was
  the hooks chat, because it already plans to put that file under a deploy and
  sync check.  The correction is to add `"$defaults"` and to remove or rewrite the
  three entries that name `hover-technical-library`, leaving `soft_deny` alone.
  `claude auto-mode config` shows the result.
- Open, the connectors:  disabling the unused ones in Claude Code is decided and
  not confirmed as done.  The steps are in the "Claude Code project rules" chat.
  When it is done, the two entries on plugins and connectors in `ai-stuff.md` can
  be cut to one.
- Stage two is applied.  The file remains above 200 lines, and what remains is
  decisions, open items, and locations rather than logged progress.
- Four further items, 46 to 49, were approved by Garrett and applied afterward,
  taking `ai-stuff.md` to 409 lines.  The dated check of the four machine-wide
  rules left "Current state", and the section below holds its result.  The open
  question on chat-side rules now names one rule rather than two, because
  `chat-instructions.md` line 56 already states that `C:\github` stays outside the
  sync clients.  `claude/github-repo-conventions.md` section 7 now pushes `main`
  rather than `master`.  `AGENTS.md`, `CLAUDE.md`, and
  `claude/consulting-board-sweep-config.md` were each corrected on one stale
  statement.
- The bar on the sweep's live prompt was lifted by Garrett for one sentence.  On
  2027-01-02 the two superseded coverage gaps in it were replaced with the windows
  that `ai-stuff.md` states.  The prompt was read back in full, and its schedule,
  connectors, model, and project binding are unchanged.
- The Aevit project corrected its description of the sweep document in commit
  `48a97ad`.
- `claude-workflow-build-out.md` and `new-chat-kickoff-messages.md`, which
  `claude-code-workflow-build-out.md` names as held in this project, were missing
  from it.  The chat that produced them saved both on 2027-01-02, and they are now
  in the document list in `ai-stuff.md`, which stands at 472 lines.
- The open question on instruction file size now carries the 200-line target as
  well as the 40,000-character warning.  Anthropic's documentation places that
  warning in `/status`, not in `/doctor` as the entry had said.
- The hook advice in `claude-workflow-build-out.md` now carries a dated caution,
  because its advice to let a failing hook pass is wrong for a hook that guards a
  boundary.
- The hooks documentation describes an `onFailure` setting, from version 2.1.295,
  that makes a failing hook block the action.  The installed version is 2.1.358,
  and a search of the hooks chat found no mention of the setting.  Garrett told
  that chat and kept the approved mechanism.  The guard entry in `ai-stuff.md` now
  says so.
- Not checked:  `hover-digital-twin` and `hover-vawt-aero` for escalation condition 1,
  and `claude/aevit-weekly-summary-automation.md`, because none was reachable here.
- The three reports asked of Claude Code, listed in the section below, came back
  on 2027-01-02 and are recorded in `ai-stuff.md`.  They closed the open question
  on the unread part of `C:\Users\garre\.claude`, and opened two, on the
  `autoMode` entries and on `tools/check_freshness.py`.  The check-sync hash
  matches the canonical file as hashed here at `2797f2a`.  The folder's contents
  rest on the Claude Code report alone, because a chat cannot read it.
- Two statements in those reports were corrected before they were recorded.  The
  29,136 characters loaded in this repository was measured before commit `11d4dac`
  and is now 29,262, and it is not set against the 40,000-character warning, which
  applies to each file and not to a total.  The zero counts from
  `tools/check_freshness.py` come from git reading a bare date at the current time
  of day, so they affect any section dated today and not only one ahead of the
  clock.  This chat's own freshness runs that day reported zero for the same
  reason and showed nothing.
- `activity/hover-energy/git-github-repository-setup.md` records on 3 December
  2026 that the Codex review gate was deliberately left off, and the 2027-01-02
  report found it on for the workspace named Desktop.  Garrett turned it off there
  on 2027-01-02.
- The inventory in the Claude Code report was moved here from `ai-stuff.md`,
  because no other project needs it.  On 2027-01-02 it listed 27 Model Context
  Protocol (MCP) servers, all from claude.ai connectors or plugins and none added
  by hand, and no output style.  It found one custom agent, `codex-rescue`, from
  the Codex plugin, on model sonnet with no effort level and Bash as its only
  tool, and no agents folder.  It found six custom skills across five plugins
  uploaded to the account: `project-board`, `task-sweep`,
  `hover-aero-proposal-check`, `hover-workbook-repo`, `i-have-adhd`, and
  `tiered-delegation`.
- `"$defaults"` appears once in `settings.json`, at line 18.  Two commands Garrett
  ran on 2027-01-02 placed it:  the `soft_deny` list contains it, and the
  `environment` list does not.
- `/doctor` ran in Claude Code on 2027-01-02, and its report reached this chat
  through the "Claude Code project rules" chat.  The results are in `ai-stuff.md`.
  Three statements were changed before they were recorded.
- The report was offered as closing the instruction file question.  It closes it
  for the machine-level file only.  The `AGENTS.md` it measured, at an estimated
  786 tokens, is too small to be either of the two long ones.  Garrett confirmed
  that the run was started in `hover-technical-library`, whose `AGENTS.md` was
  3,127 characters on 28 December 2026.
- The sweep was said to run on the `gm-project-board` plugin and to read two Gmail
  accounts.  The scheduled task itself lists no enabled plugin, names no plugin
  skill, and has one Gmail connector, for `garrett@aevitsolutions.com`.
- The proposed `defaultMode` setting was said to widen what proceeds without
  asking.  The permission modes page says terminal and VS Code sessions already
  start in auto mode at the installed version, so that holds only where a session
  would otherwise start in another mode.
- Garrett declined that setting on 2027-01-02.
- Evidence moved here from `ai-stuff.md`, on Garrett's approval, for the deployed
  files.  `tools\check-sync.ps1` exited 0 on 2027-01-02 with "OK: deployed file
  matches this repository", SHA256
  `04234ECEE0D63E7114489E946594F52FCD1ABE72E9A8B3A21459AC51F8693736`.
  `settings.json` carries the `codex@openai-codex` plugin and an `autoMode` block
  of 2 `soft_deny` and 24 `environment` entries, and no project-level or managed
  settings file on the machine adds a permission rule.
- The same, for the hooks.  `SessionStart` and `SessionEnd` run
  `session-lifecycle-hook.mjs` with a 5-second timeout, and `Stop` runs
  `stop-review-gate-hook.mjs` with a 900-second timeout.  The gate was off in four
  of five saved workspaces and on in the one named Desktop.  The 900 seconds comes
  from the configuration and not from timing data.
- The same, for instruction file size, measured 2027-01-02 except where dated.
  `standing-instructions.md` is 214 lines and 8,756 characters,
  `kgm-project-state/AGENTS.md` is 395 lines and 20,137 characters, and
  `hover-digital-twin/AGENTS.md` was 579 lines and 31,844 characters in late
  December 2026.  `/doctor` estimated the deployed `CLAUDE.md` at 2,189 tokens per
  session, which is four characters to a token.  At that ratio the two long
  `AGENTS.md` files are about 5,034 and 7,961 tokens.  Anthropic's documentation
  gives the 40,000-character warning per file with a 200K context window, and
  mentions a combined limit without stating it.  `/doctor` also recognized that an
  edit to the deployed file belongs in `kgm-agent-rules`, and found six denied
  commands, each a different call, so nothing to pre-approve.
- The same, for `tools/check_freshness.py`.  Run from Claude Code on 2027-01-02,
  it reported no project file behind, while "Current state", "Open questions", and
  "Where the work lives" in `hover-energy.md` were dated 2026-12-30,
  `hover-technical-library` had 49 commits since then, and
  `hover-engineering-index` had 19.  Tested on `kgm-project-state` at 03:19 UTC
  that day, the bare date counted 0 commits and `2027-01-02T00:00:00Z` counted 24.
  `hover-energy.md` was last committed that day by an edit that left those three
  sections alone.

## 2027-01-02, external findings verified, corrections applied, and the Claude Code reports obtained

An external read-only review of `ai-stuff.md` was carried out in ChatGPT against
commit `28fae46` and handed over as eight findings.  This chat verified each
finding against the sources rather than accepting it, then applied the corrections
that needed no retention judgment.  The 200-line review trigger itself is the
second stage and has not been run.

**Done.**

- Established that `ai-stuff.md` was byte-identical to `28fae46` at 431 lines, so
  every line number in the external review was still valid and no competing edit
  needed reconciling.  No activity file recorded a project-file review, so no
  second editing effort was running.
- Verified Finding 1 by reading the live scheduled task `trig_01GXaLLwNmuGbJcDSQRMasEX`
  rather than the documentation.  Its prompt states that the prompt is the
  configuration and instructs a run not to look for
  `claude/consulting-board-sweep-config.md`.  Found a second error the external
  review did not name:  lines 366 and 367 claimed the document's Owner section
  holds the Garrett Downen filter, where the document states that the filter is in
  the prompt and is not restated there.
- Verified Finding 2.  Commit `a3e8884` is real, dated 2026-12-28, but two later
  commits touched `standing-instructions.md` on 2027-01-01, `958c8a7` and
  `2797f2a`.  The recorded hash was wrong within four days of being written.
- Verified Finding 3 mechanically.  `GLOSSARY.md` defines PCIe, and
  `tools/check_terms.py` now reports only LLC and PDF.
- Verified Finding 4 by reading the board's `sweeplog` collection directly, 13
  documents.  Found a defect the external review did not name:  `pass-11` is a
  cleanup summary carrying neither a source nor a window, so the claim that all
  eleven backfill records each cover one source was wrong for one of them.
  Confirmed from the live prompt that run records use the date in America/Denver,
  which no line of the file stated.
- Verified Finding 8 and split it.  `kgm-agent-rules/chat-instructions.md` does
  carry the wording, so the repository half was wrong.  The project-documents half
  was right:  `claude/claude-model-and-effort-guide.md` describes the mechanism and
  carries no copy.  Compared the account settings field against the file by
  normalizing both to whitespace-separated words:  1,607 each, no differing block.
- Established, against Garrett's first answer, that `claude/github-repo-conventions.md`
  sits in the Hover Energy project and not this one.  `hover-energy.md` lines 107
  and 240 and `activity/hover-energy/git-github-repository-setup.md` line 45 all say
  so, and it is not among this project's 19 documents.  Garrett then decided it is
  to move here, which is recorded as an open question rather than as a location.
- Applied nineteen replacements to `ai-stuff.md`, each asserted to match exactly
  once before writing, taking the file from 431 to 484 lines.
- Stated the governing-file ownership in `AGENTS.md` under "Ground rules" and in
  `KICKOFF.md` section 4, as commit `a049b5a`.
- Moved `claude/github-repo-conventions.md` into this project, written verbatim
  first and corrected afterward, so the move and the content change have separate
  records.  Corrected its release routine to name the file being staged, removed
  the clause in its scenario-db paragraph that claimed a difference no longer
  present, and noted the amendment in its header.
- Guided and measured the connector disabling that `/doctor` prompted, in both
  repositories Claude Code is used in, and established that `/mcp disable` does not
  reach a connector whose `Config location` is `claude.ai`.
- Checked the four machine-wide rules that document carries against
  `standing-instructions.md`.  One is present, one has an adequate Claude Code
  form, and two are chat-side candidates now recorded as an open question.  No edit
  to `standing-instructions.md` was warranted.

**Tried and not kept.**

- Carrying ChatGPT's claim that the deployed `CLAUDE.md` matched the canonical file
  byte for byte.  `C:\Users\garre\.claude` cannot be reached from a chat session, so
  that claim could not be confirmed here and was replaced by the verification
  procedure instead of a result.
- Correcting the 28 December 2026 dates to their UTC equivalents.  The precedent in
  `activity/ai-stuff/consulting-board-sweep-ownership.md` leaves dates written
  before the UTC ground rule as written, and the scheduled task's own `updated_at`
  of 2026-12-29T01:29Z confirms the prompt edit was 28 December Mountain time.
- Rewriting the 2026-12-31 model and effort decision as though the repository copy
  had always existed.  `chat-instructions.md` was added on 2027-01-01, after that
  decision, so the entry was true when written and is marked as superseded instead.
- Restating the `GLOSSARY.md` ownership rule inside the new governing-files rule.
  Naming it by reference keeps one home per fact.
- Deleting the `git add -A` line from `claude/github-repo-conventions.md`, which was
  recommended before the document had been read.  That line is the staging and
  commit step of the release routine, so deleting it would have removed the commit
  from the routine.  The defect was the `-A`, and the fix was to name the file.
- Moving the document back to the Hover Energy project, or splitting it.  Both were
  put as options once it became clear that the document is mostly Hover workbook
  practice.  Neither was taken:  the general rules it carries are already at machine
  level, so nothing was misplaced, and reversing would have corrected
  `hover-energy.md` lines 107 and 240 a third time.

**Where it stands.**

- Both stages are done.  Stage one applied the verified factual corrections;  stage
  two ran in its own chat and read the whole file against the test of whether
  another project needs to know each line.  The one staleness defect found while
  verifying the findings, the tool list at lines 46 to 49, was corrected in stage
  one and carried nothing into stage two.
- Finding 6 is recorded in `ai-stuff.md` as a decision, and the matching wording is
  applied:  a bullet in `AGENTS.md` under "Ground rules" and a paragraph in
  `KICKOFF.md` section 4, approved by Garrett on 2027-01-02 as option A of three.
  That open question is closed.
- `claude/github-repo-conventions.md` is in this project, corrected, and recorded
  as a decision.  The Hover Energy project deleted its copy and corrected
  `hover-energy.md` in commit `40c60cb`.  Two chat-side rules it carries are held as
  an open question, because adding either to `chat-instructions.md` desynchronizes
  that file from the account settings field until Garrett pastes it across.
- Claude Code is barred from writing here by `KICKOFF.md`, so its part in this
  effort was limited to four reports a chat cannot produce:  `tools\check-sync.ps1`,
  `tools\check_freshness.py` across every repository, a read of
  `C:\Users\garre\.claude`, and `/doctor`.  All four were returned and are recorded
  in `ai-stuff.md`.  Two of them were delivered only after the first attempt came
  back missing three of the four, and one arrived in this chat as another effort's
  output, so a returned report was checked against what was asked before it was
  used.
- The connector work that `/doctor` prompted is done and measured.  The finding
  worth carrying forward is that `/doctor`'s per-component token estimates are not
  reliable:  Granola measured 12.4k against 5,500 estimated, and five other
  connectors carrying 158 tools measured about 0.6k combined.  Measure with
  `/context` before and after rather than acting on the estimate.
- Two things are left to the next effort that picks them up, neither belonging to
  this one:  the `tools/check_freshness.py` fix, whose design choice is recorded as
  an open question, and whether a `/plugin` toggle is account-wide, which decides
  whether the 84-skill list can be shortened without losing the board and sweep
  skills in chat.
