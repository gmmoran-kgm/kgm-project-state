---
project: Aevit
effort: Cross-project state handoff
chats: [Aevit state file, board move, and tooling knowledge move]
updated: 2026-12-28
---

# Cross-project state handoff

## 2026-12-28, Aevit state file, board move, and tooling knowledge move

**Done.**

- Filled in `aevit.md`, which had been a stub since the repository was created.
  Front matter and all seven sections, written from this project's three
  documents, its project memory, account-level memory, Granola meetings from
  1 to 28 December 2026, and the Aevit mailbox from 22 December onward.
- Settled scope with Garrett before writing: the file covers Aevit Solutions
  client work performed through KGM Consultants plus KGM business
  administration, carries no repository, and at that point also owned the
  consulting board.
- Lifted the durable facts from `activity/aevit/modal-power-om-rfp.md`, which was
  not visible on the first directory listing and appeared on a second look.  It
  corrected four things in the draft.  The most consequential was Modal credit
  support, which the draft had recorded as open and which was in fact settled on
  22 December 2026 as a parent company guarantee only.
- Moved the consulting board and its task sweep to the AI Stuff project on
  Garrett's decision.  Reduced the board content in `aevit.md` to a pointer,
  dropped the board from the front matter description and keywords, and deleted
  this project's copy of the configuration document once the AI Stuff copy was
  confirmed.
- Moved the tooling knowledge to the AI Stuff project on Garrett's decision:
  Section 9 of the knowledge transfer document and the general form of the
  verification routine in Section 6.15.  Rescued the memory file inventory into
  `aevit.md` before removing Section 9.  Replaced Section 9 with a pointer, cut
  6.15 to the nine check names plus what is specific to the Modal package,
  corrected Section 2.4 to the numbered round folders actually in use, marked
  Section 9 and 6.15 as carried in the Section 11 list, and fixed two stale lines
  in Section 8.1 and Section 6.12.
- Read the sweep's live scheduled task definition with `list_triggers` rather
  than reasoning about it.  Established that the task is bound to this claude.ai
  project, that its prompt restates the Downen rule, the ten lane ids, the four
  sources, the window, and the staging format inline, and therefore that losing
  the configuration document breaks nothing.
- Ten commits: `0ed8350`, `7580a0e`, `97c3c4d`, `754d117`, `b25f333`, `fc946f8`,
  `431c78f`, `00b011b`, `6895949`, and this one.  `d7e6e5c` on `ai-stuff.md` was
  the AI Stuff project's.

**Tried and not kept.**

- Keeping the Downen section out of the configuration document when it moved.
  The stated reason, that the scheduled task reads the document at run time, was
  wrong twice over: the prompt states the rule inline, and a task bound to this
  project cannot read the AI Stuff project's knowledge at all.  The section
  travelled with the document and `aevit.md` holds the fact.
- Recording the board as owned by this project.  That held for about forty
  minutes before Garrett moved it, because the board covers every consulting
  engagement and so belongs to none of them.
- Leaving a resolved question sitting in "Open questions" as a closed item, which
  two of the AI Stuff project's handoff messages asked for.  Both were moved into
  "Where the work lives" instead, because a closed item in an open-questions
  section is the logged progress that `AGENTS.md` excludes.
- Treating both lines rescued from Section 9 as missing.  The Eldora extracts
  path was already in `aevit.md` and in Section 4.11 of the document, so only the
  memory inventory needed adding.
- Copy-and-paste through the chat as the transport for a document crossing a
  project boundary.  The rendered copy that came back had lost every markdown
  marker and was cut mid-word at its last line.  Writing the document to a file
  and attaching that file to the receiving chat worked, and is the route to use.
- Removing the sixth sweep improvement along with the board.  The second approval
  gate on the Eldora Technical Document Register belongs to this project rather
  than to the sweep, and briefly existed nowhere after the board block was
  stripped out.

**Where it stands.**

- `aevit.md` is filled in and current.  `ai-stuff.md` owns the board, the sweep,
  and the tooling knowledge.  Commit `6895949` is the last of this effort and
  everything before it is pushed.
- Open on this project's side, none of it blocking: the glossary question, being
  ten cross-project terms absent from `GLOSSARY.md` which the `AGENTS.md` write
  rule forbids every session from editing; the project memory line still pointing
  at `4_updated_versions\older_new_versions`; and the Aevit weekly summary Task B
  send reminder, set to Friday at 2:00 pm but last fired on Monday evening.
- The check tracker's current location is unverified, because only this
  repository is attached to a chat session and the Modal folder is out of reach.
- Drift to watch on the tooling split: the AI Stuff copy renamed "bidder copy" to
  "external copy" in checks 5 and 8, while Section 6.15 still reads
  "bidder-to-internal comparison".  Both are correct in context.  A rename on one
  side will not reach the other.
