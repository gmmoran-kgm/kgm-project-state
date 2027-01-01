---
project: AI Stuff
effort: AI use case catalog and classification
chats: [catalog build and classification, fuller use of Claude and ChatGPT]
updated: 2026-12-31
---

# AI use case catalog and classification

## 2026-12-31, fuller use of Claude and ChatGPT

Work ran on 19 December 2026, in parallel with the catalog build and classification section.  This section was written on
31 December, after `kgm-project-state` existed.

**Done.**

- `claude/ai-use-cases-100.md` and `claude/ai-use-cases-101-200.md` were deleted.
  Before deleting, every entry number from 1 to 200 was confirmed to survive exactly
  once in `claude/ai-use-cases-200.md`, which held 212 entries at the time of the
  check.  Titles were not compared character by character, and that limit was stated
  rather than glossed.  The merge was also found to have corrected an error the
  companion file carried in its own prose, which cited entry 131 for contract
  obligation extraction where its own table said 123.
- `claude/ai-use-cases-sorted.md` was confirmed to be a derived view of
  `ai-use-cases-200.md` rather than a source, so it was kept rather than treated as
  a fourth overlapping list.
- `claude/hover-ai-code-handoff.md` and `claude/homelab-ai-handoff.md` were written
  into the project from handoff documents produced in the Hover Energy and Home Lab
  projects.  These became the transport that replaced the withdrawn first answer.
  A third handoff, the Consulting project knowledge transfer, was read in this chat
  and not written into the project.
- The account-wide writing rules were found to be only partly in force here.
  Section 2.1 of the consulting transfer states that they apply to every project,
  while the account preferences carried a subset.  The finding was reported together
  with the fix, which is to state them once in a chat outside any project so that
  they save at account level.
- Entry 202, cross-vendor adversarial review, was found to have lapsed on the
  aerodynamic repository: reviews are recorded in eleven commits between 3 and
  7 December 2026 and in none of the 49 commits after them.  Two messages were
  drafted and handed to the Hover DMST chat, one recommending a review over that
  range and one on an open validation question.  That work belongs to Hover Energy
  rather than to this catalog.

**Tried and not kept.**

- The first answer given in this chat, built on stale backfilled account-level
  memory.  It described the Hover Energy, consulting, and Home Lab work wrongly.  It
  proposed putting the solvers under version control, which had been in git since
  early December, and named a retired acceptance case as a regression target.  It
  was withdrawn after an access audit established that a session in this project
  sees only this project, and that the account-level files were October imports,
  three of which carried Garrett's own note that they were stale.  Handoff documents
  are the transport instead.
- Inferring a gap from its absence in a handoff document.  Rejected as a method
  after it produced two wrong findings in one session.
- Connector "gap 5," which claimed that Gmail, Google Drive, Microsoft 365, Slack,
  and Granola were connected and idle.  Withdrawn.  The consulting transfer
  established that scheduled sweeps across Outlook, Gmail, Granola, and Slack have
  run on a Monday, Wednesday, and Friday schedule since 2 December 2026, with a
  ninety-day backfill already executed across eleven passes.
- Entry 198, vision input on physical equipment, proposed against an open question
  on the blade mounting station.  Declined because the rotor is not built.

**Where it stands.**

- The catalog's source documents are settled.  `ai-use-cases-200.md` is the single
  list and `ai-use-cases-sorted.md` is its derived view.  The two halves are gone.
- The question this chat was asked, what else the Claude and ChatGPT subscriptions
  could be doing, narrowed by the end to one group: engineering the agents already
  running.  Evaluation counts per pass, a per-source coverage ledger, one subagent
  per source to widen the sweep window beyond fourteen days, and regression checking
  against retained past sweeps.
- Four of those five were already identified in the consulting record before this
  chat raised them, which is the strongest available argument for reading the
  handoff documents before proposing anything.
- Nothing in that group was started in this chat.
- Of the gaps this chat proposed, two were handed to Hover Energy, one was withdrawn
  as wrong, one was closed by Garrett's decision that the consulting work needs no
  repository because version control there is manual by the nature of the
  engagements, and one was completed as the document cleanup above.

## 2026-12-31, catalog build and classification

Work ran 19 to 27 December 2026.  This section was written on 31 December, after
`kgm-project-state` existed.

**Done.**

- `claude/ai-landscape.md` created as a standing brief: frontier models,
  open-weight models, local hardware, local inference tooling, Home Assistant and
  local voice, local versus cloud economics, and an agent engineering vocabulary
  section mapping twenty terms to their control systems equivalents.
- That brief reconciled against Garrett's own hardware research by adding a second
  price column rather than overwriting the first, plus the memory shortage market
  distortion, the no PCIe slot constraint on the ProDesk, and mixture of experts
  throughput figures.
- A weekly scheduled task created to keep the brief current.
- `claude/ai-use-cases-200.md` built to 213 entries.  Entries 1 to 200 came from
  vendor usage research and community sources across 20 categories.  Entries 201 to
  213 came from Garrett's own handoff records and describe practices already in
  service.
- `claude/ai-use-cases-sorted.md`: the relevance flag split, 165 flagged and 47 not.
- `claude/ai-use-cases-downselected.md`: every one of the 213 entries presented and
  ruled on.  134 kept, 79 declined.
- All 134 kept entries classified one at a time against a four-point scale.  Result:
  12 working, 4 not working, 42 occasional, 76 not yet attempted.
- `claude/ai-experiments-handoff.md` written as the record for the next chat.

**Tried and not kept.**

- The claim that the relevance flag was doing no work, stated at round 2 of the
  down-select.  The second pass refuted it: 75 percent of flagged entries were kept
  against 23 percent of unflagged.  The correction was stated explicitly.
- A five-point scale.  The question card holds four options, so the fifth point,
  separating ready to try from never tried, was deferred to a second pass over the
  76 unattempted entries.  That pass was never run, and at roughly 19 question
  rounds it was parked rather than abandoned.
- Treating a skipped question as unanswered.  Garrett skips when he rejects every
  option offered.  Ten entries were re-asked repeatedly before he corrected this,
  and the rule is now recorded in project memory.
- Reading entry numbers back without their text after several days had passed.  He
  could not follow it and asked for that part of the effort to be restarted with a
  full description of each entry.  Numbers alone do not survive a gap.

**Where it stands.**

- The catalog is complete and classified.  The classification is in
  `ai-use-cases-downselected.md` with a status column on every table.
- Three of the four failing entries, 100, 199, and 204, were one subsystem and were
  addressed in the `agent-rule-file-consolidation` effort.
- Entry 69, patent and invention disclosure drafting, is the fourth failing entry.
  It is untouched and carries the highest external stakes on the list.
- The 42 occasional entries have had no follow-up as a group.  They are probably the
  largest near-term gain, because each is already done rather than new to learn.
- Entry 193, long-horizon unattended runs, is Garrett's stated priority.  It depends
  on entry 201, verifying an agent's report against the files, and entry 196, the
  evaluation gate, which is itself blocked on entry 213, authoring synthetic test
  material.  None of the three has been started.
- The weekly landscape task still devotes four of its five research areas to local
  AI, which Garrett deprioritized.  Re-weighting it was offered and not taken up.
  Its existence was not re-verified on 31 December.
