---
project: Home Lab
effort: Synology backup verification and cleanup
chats: [activity file audit and backfill]
updated: 2026-12-31
---

# Synology backup verification and cleanup

Verifying that the Synology Drive Client backup of the work laptop is complete,
and deleting the manually copied `G_WORK_*` folders that the backup already
held.  Current detail lives in `claude/HomeLab_State.md` and open items in the
Storage and backups section of `claude/HomeLab_ToDo.md`.

## 2026-12-31, activity file audit and backfill

Work ran 16 and 17 December 2026 in one chat, "Synology Drive backup
verification".  This section was written on 31 December 2026 from
`claude/HomeLab_ChangeLog.md` and `claude/HomeLab_ToDo.md`, after an audit found
the effort had no activity file.

**Done.**

- Settled the scope with Garrett: four folders in his home share on the storage
  device, being `G_WORK_Hover`, `G_WORK_KGMConsultants`,
  `G_WORK_NorthernLightsAdvisory`, and `G_WORK_AevitSolutions`.  `G_WORK_Boeing`,
  `G_WORK_Vestas`, `G_WORK_Envision`, and `G_WORK_Radia` were excluded by Garrett
  and were never touched.
- Settled the rule with Garrett: delete a manual copy where the backup holds the
  same file at an equal or newer date.  Older snapshot copies do not matter, and
  the working versions live on the laptop.
- Chose the method for a reason that matters.  The manual copies are organized
  differently from the backup, so path matching would have produced false
  mismatches.  Both sides were inventoried, indexed by file size, and only the
  size-colliding subset was hashed with SHA-256, then matched on content.
- Inventoried 168,515 backup files and 90,474 manual-copy files, then hashed
  252,007 files and 196 GiB on the storage device in about 100 minutes, roughly
  42 files per second.  Every candidate hashed successfully, so no file was
  reported unique merely because it could not be read.
- Established the result before deleting anything: 88,955 of the 90,474 files,
  98.3 percent, were byte-identical to a file already in the backup.  Of the
  1,519 that were not, 1,055 appeared in the backup under no filename at all, 429
  shared a filename with a newer backup copy, and only 35 files totalling 6 MB
  were newer in the manual copy than in the backup, those being 5 compiled Python
  caches, 26 generated extracts, and 4 duplicate copies of one lease document.
- Deleted 89,384 files and 94 GB on 17 December, being the 88,955 identical files
  plus the 429 that the backup held at a newer date under Garrett's rule, and
  kept the remaining 1,090.  Volume 1 went from 760 GB free at 80 percent to
  854 GB free at 77 percent.
- Verified afterward: all 1,090 intended survivors present, all 89,384 targeted
  files gone, no errors.  `G_WORK_KGMConsultants` is now empty, since all 249 of
  its files qualified.
- Accounted for the discrepancy in the survivor count.  1,172 files remain
  against 1,090 expected; the 82 extra are operating system noise files that the
  inventory excluded and that were therefore never on a deletion list.
- Settled the question that actually mattered, which is whether Drive Client was
  silently skipping large files.  It is not.  The 3.19 GB of spreadsheets in the
  stale group are about two dozen workbooks near 135 MB each, and every backup
  counterpart dates a month ahead of its manual copy, so the backup leads rather
  than lags.
- Found, while checking whether anything synchronizes the home share, that
  Synology Drive is holding 333.4 GB of file versions, almost all of it the
  laptop backup share at three retained versions.
- Kept the evidence on the storage device under Garrett's home folder, with the
  three read-only comparison scripts at the home share root.

**Tried and not kept.**

- Two false alarms that Claude raised and then withdrew: that the OneDrive folder
  was missing from the backup, and that the Aevit and Northern Lights material
  was not backed up.  Both were wrong.  The remote-device listing tool caps at
  2,000 entries and depth 5, and the OneDrive folder was hidden from it.
- Running the heavy comparison from the session shell.  Calls there cap at about
  180 seconds, which is not enough for a large inventory or hash pass, and a
  timed-out search piped to a counter prints zero rather than failing.  The
  hashing was run on the storage device instead, by Garrett over a terminal
  session, which is also how he prefers to run commands.

**Where it stands.**

- The cleanup is finished and verified.  Four items came out of it and remain
  open.
- The 333.4 GB of Synology Drive file versions needs a decision.  It is more than
  three times what this cleanup reclaimed, and it is the same mechanism that
  filled the volume on 30 September 2026 at 32 retained versions.  It is not free
  space: those versions are the point-in-time recovery on the primary laptop
  backup, so the choice is not a disk-space question alone.
- The Drive Client backup task's file filters have still never been read.  This
  is the one part of whether everything selected is actually backed up that has
  not been checked, and a filter skips files silently with no error.  The
  comparison proved that 135 MB files are carried, so no low size cap is in
  force, but the setting itself is unread.
- Empty directory skeletons remain in the four folders, with Northern Lights
  holding 4,990 directories for 367 files and Aevit 1,661 for 682.  Clearing them
  takes two or three passes, and indexing metadata directories will block some.
- Secure shell on the storage device was enabled for this work and should have
  been turned off afterward.  It is recorded as unverified since 17 December.
- Garrett is handling the 3.3 GB in the home share recycle bin, and the
  `G_WORK_Radia` material, himself.
