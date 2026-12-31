---
project: AI Stuff
effort: AI use case catalog and classification
chats: [Chat 1 - AI experiments]
updated: 2026-12-31
---

# AI use case catalog and classification

## 2026-12-31, Chat 1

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
