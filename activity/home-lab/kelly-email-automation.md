---
project: Home Lab
effort: Kelly email automation
chats: [morning summary design and container setup, Yahoo inbox cleanup and mark as read]
updated: 2026-12-31
---

# Kelly email automation

Two workstreams for Kelly Moran's mail, both in container 102 (`mail-summary`,
192.168.4.12) on the HP Proxmox host: the Yahoo inbox cleanup, which is built
and running, and the morning email summary, which is in progress.  Current
detail lives in the Claude project document `claude/HomeLab_EmailAutomation.md`
and open items in `claude/HomeLab_ToDo.md`.  No password, application password,
ntfy topic name, or address of Kelly's is recorded here or in any project file.

## 2026-12-31, Yahoo inbox cleanup and mark as read

This chat ran from 21 November to 31 December 2026 and merged the earlier email
cleanup and email summary chats at Garrett's request on 23 November.

**Done.**

- Built the Yahoo inbox cleanup script, `inbox_cleanup.py`, Python standard
  library only, through versions 1.0.0 to 1.5.2.  Installed in container 102 at
  `/opt/inbox-cleanup/`, rules at `/etc/inbox-cleanup/config.toml`, credentials
  read from `/opt/mail-summary/secrets.env` (root only).  Messages are moved to
  Trash, never deleted.  A fake IMAP server test suite passed 43 tests.
- Ran three survey rounds with Kelly's marks on 23 November.  Rules version 6
  protects 89 senders, 17 domains, and 11 subject keywords, and marks 105
  senders and 108 domains as junk.  An exact address rule beats a domain rule.
- Moved about 25,800 junk messages to Trash on 23 November.
- Enabled the nightly systemd timer at 05:30 plus up to 10 minutes on 23
  November.  The first automatic run on 24 November moved 80 messages.
- Marked Kelly's Yahoo Inbox mail as read on 24 November through the export IMAP
  server: 92,278 messages older than one year, then 3,751 messages older than
  three months.  A follow-up count found none left.  About 907 unread messages
  from the last three months were left unread.
- Found three Yahoo limits.  The regular IMAP server shows only the newest 10,000
  messages per folder; the export server shows 100,000, oldest 30 July 2022.  A
  command covers at most 1,000 messages, and a larger request returns partial
  results without an error.  A session moving messages for about 4.5 minutes is
  disconnected.
- Set up ntfy on Kelly's iPhone on 26 November: app installed, notifications
  allowed, subscribed to a private topic on the public ntfy.sh service, and the
  app's own test notification arrived.  The topic name was made with the iPhone
  Passwords strong password generator and is kept in Garrett's Passwords app.
- Updated the Claude project documents `HomeLab_EmailAutomation.md`,
  `HomeLab_ChangeLog.md`, and `HomeLab_ToDo.md` at each milestone.

**Tried and not kept.**

- Server-side search (`SEARCH`) for the cleanup, in version 1.1.0.  It would have
  read only about 1,000 messages without saying so.  Replaced in 1.2.0 by reading
  headers in batches.
- Mark as read using the date search (`SEARCH BEFORE`), in version 1.5.1.  It
  stops at 1,000 matches without an error and reported 928 old unread messages
  when the true figure was 92,278.  Garrett questioned the count.  Replaced in
  1.5.2 by reading each message's flags and date.
- Single cleanup runs of up to 6,000 moves.  Yahoo disconnected one after about
  4.5 minutes.  Runs were limited to 1,000 moves, and the nightly cap is 300.
- Generating the ntfy topic name inside the container with a Python command.
  Garrett was away from home on 26 November, so the name was made on the iPhone
  instead and will be typed into the container.
- A readable topic name.  The first attempt typed the Passwords entry's label,
  which contains spaces, so ntfy refused it.  Only the random name is used.

**Where it stands.**

- The cleanup is complete and runs nightly.  Its follow-ups are open: check the
  nightly runs now and then, decide whether to add a general "promo" junk rule,
  confirm the container 102 hostname survives a restart, and confirm the eero
  reservation for 192.168.4.12.
- Kelly's Trash restore window for the 23 November moves closed about 30
  November.  Whether she restored anything is not recorded.
- Kelly has not yet reported the unread count shown in Yahoo Mail.  About 900
  plus new mail is expected; a much higher figure means unread mail from before
  30 July 2022, which IMAP cannot reach.
- Next step for the summary, Step 1A: type the topic name from Garrett's
  Passwords app into `/opt/mail-summary/ntfy_topic.txt` in container 102.  The
  file should be 21 bytes and readable by root only.  Garrett needs the
  Passwords entry at hand to do it.
- Then Step 1C: send a test push from the container with curl.  Success is HTTP
  200 and a notification on Kelly's phone.
- After that, in order: the whitelist of senders, domains, and subject keywords,
  made with Kelly; Claude Code installed in container 102 and signed in with
  Garrett's subscription; the collect and filter script; the schedule for about
  8:00 AM; and a full test with Kelly.
