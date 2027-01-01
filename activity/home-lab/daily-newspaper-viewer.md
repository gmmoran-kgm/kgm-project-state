---
project: Home Lab
effort: Daily newspaper viewer
chats: [activity file audit and backfill]
updated: 2026-12-31
---

# Daily newspaper viewer

The viewer for the daily personal newspaper, The Garrett Gazette: which device
reads it, how the edition reaches that device, and how it is refreshed.  The
generator runs in the AI Stuff project and is not covered here; where this
project and AI Stuff disagree about how an edition is produced, AI Stuff is
correct.  Detail lives in `claude/HomeLab_NewspaperViewer.md`.  The closeout of
28 December is recorded in `home-lab-state-to-do-review.md`, which is the section
to read for how the effort ended.

## 2026-12-31, activity file audit and backfill

Work ran 23 to 26 December 2026 across two chats, "Personal newspaper on iPhone"
(24 December) and "Newspaper viewer for e-ink" (26 December).  This section was
written on 31 December 2026 from `claude/HomeLab_ChangeLog.md` and
`claude/HomeLab_ToDo.md`, after an audit found the investigation itself had no
activity file even though its closeout did.

**Done.**

- Established what the iPhone path can and cannot do.  An HTML artifact works on
  the iPhone both in the Claude app and as a published address added to the Home
  Screen, but an artifact cannot fetch from outside hosts, so daily content
  requires a scheduled task that either writes to the artifact's database or
  republishes the page.
- Established that the iPad mini 4 cannot install the Claude app, whose minimum
  operating system version is above what that device runs.
- Recorded Garrett's decisions of 23 December: the display path is a Claude
  artifact read on the iPhone; the existing AI Stuff task gains a publishing step
  rather than a second task composing its own edition; the refresh mechanism is
  republishing the HTML rather than an artifact database; no morning
  notification for now; and the Kindle path is paused indefinitely.
- Created the artifact, private to Garrett's account and never shared, and loaded
  the 23 December edition into it by hand.  Rendering was confirmed from a Home
  Screen icon: masthead, dateline, section rules, the agenda box with its
  checkbox squares and reversed badges, the markets table with its row rules, and
  the footer all display as designed, and the markets table fits the phone
  without horizontal overflow.
- Confirmed that the Home Screen icon does not open a standalone page.  The
  address is handed to the Claude app, which shows the artifact inside its own
  viewer with a header bar taking about one tenth of the screen height.
- Applied three template changes to the edition and sent them to the AI Stuff
  project, since each morning's republish overwrites the artifact: the iOS meta
  block, safe-area padding on the sheet, and a media query stacking the dateline
  below 480 pixels.  The dateline change was needed because its three items need
  roughly 435 pixels and a phone offers about 335.
- Confirmed the daily republish runs unattended.  Two automatic runs are on
  record in the artifact's version history, 24 December at 07:14 Mountain and
  25 December at 07:10, each a few minutes after the 07:05 build.
- Confirmed on 25 December that all three template changes are present in the
  generator and now carry explanatory comments there, so they are part of the
  template rather than a patch applied by hand.
- Identified the Kindle from its firmware and serial prefix as a first-generation
  Paperwhite from 2012, and established that the device is cut off: Amazon ended
  support for all Kindles released in 2012 and earlier on 20 May 2026, naming that
  model, because those devices do not support current transport security.  No
  secure address is usable on its browser either, which rules out the artifact.
- Recorded that the device must not be deregistered or factory reset, since
  logins are blocked on the oldest devices and re-registration would fail.
- Ran the design audit that is the finding worth keeping.  Every color, every
  border, and both font stacks in the edition route through a CSS custom
  property, and custom properties reached that browser generation four years
  after it shipped, so each of those declarations would be dropped outright
  rather than degraded.  The Paperwhite would lose the masthead double rule, every
  section and table rule, the agenda box outline, all dotted separators, the
  checkbox squares, the badge, the link underlines, the footer rule, and the
  serif stack.  Black on white survives only because those are browser defaults.
- Recorded the cheap fix should the track ever resume: the palette is four values
  and two font stacks, so a build writing literals in place of the variable
  references restores nearly everything.  That is a find and replace in the
  generator rather than a redesign, and it fits a single generator producing two
  outputs from one edition.
- Recorded the rename of 25 December from The KGM Chronicle to The Garrett
  Gazette, a Garrett decision.  The slug and the address did not change, so the
  Home Screen icon kept working; the icon's label is fixed at creation and never
  updates, so Garrett deleted and re-added the icon himself.
- Recorded why the new name sets better.  The masthead wraps on a phone, and the
  old name broke as two lines with a nine-letter second line, while the new one
  breaks with a seven-letter second line.

**Tried and not kept.**

- The Kindle e-ink path, Garrett's original preference, paused indefinitely
  rather than cancelled.  Section 4 of `claude/HomeLab_NewspaperViewer.md`
  preserves the whole investigation.
- A device probe page built to report, from one photograph, which stylesheet
  features a device supports.  It was never run on any device, because it cannot
  be loaded on the Paperwhite from its address and would have to be served over
  plain local transport.
- A Kindle collector in a new container rather than in container 102, which was
  Claude's recommendation and not a Garrett decision, and is now moot.
- Two statements Claude made and then corrected in the same effort.  A published
  artifact was first called a poor privacy fit, which applies only to a shared
  artifact, since one stays private to the account unless shared.  And part of the
  argument for republishing over a database was that every edition would also
  exist as a mailbox attachment, which ceased to be true once the Kindle track was
  paused.  The conclusion stands; that supporting reason does not.
- A third correction added to the file's corrections list: the iOS meta tags were
  described as necessary to avoid browser chrome, which is not how the path
  resolves, because the Claude app intercepts the address.

**Where it stands.**

- The effort is complete.  Garrett declared The Garrett Gazette done on
  28 December, and the closeout, including what was and was not recorded as
  confirmed, is in `home-lab-state-to-do-review.md`.
- Nothing in this project now watches the generator, which runs in AI Stuff.  A
  generator change that dropped the viewport or safe-area template changes would
  not be caught here, and the 26 December masthead check was the last
  verification of that kind.
- The Kindle path stays paused rather than cancelled.
- One discrepancy is open and was left with Garrett on 29 December: the date of
  the rename differs between `claude/HomeLab_NewspaperViewer.md` and the AI Stuff
  activity file `activity/ai-stuff/garrett-gazette-daily-newspaper.md`.  The
  change log records the rename under 25 December.  Correcting the AI Stuff file
  is that project's to do, not this one's.
