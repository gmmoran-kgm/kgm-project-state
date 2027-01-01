---
project: Home Lab
effort: Mail automation version control
chats: [activity file audit and backfill]
updated: 2026-12-31
---

# Mail automation version control

Putting the container 102 mail automation source under version control in the
private repository `gmmoran-kgm/homelab-mail-automation`, cloned at
`C:\github\homelab-mail-automation`.  The repository's own `AGENTS.md` carries
the ground rules, the deployment steps, and the push policy.  The operational
state of the jobs themselves is a separate effort, recorded in
`kelly-email-automation.md`.

## 2026-12-31, activity file audit and backfill

Work ran 28 December 2026 in one chat, "Github repo for home lab".  This section
was written on 31 December 2026 from `claude/HomeLab_ChangeLog.md` and
`claude/HomeLab_ToDo.md`, after an audit found the effort had no activity file.

**Done.**

- Settled the scope before anything was built, which is the part worth keeping.
  The mail automation code is the only body of hand-written source in the lab
  carrying a real revision history, so it is the only repository created.
- Created the private repository and cloned it from the `kgm-agent-rules`
  templates, holding the source for both container 102 jobs: the Yahoo inbox
  cleanup, which is running, and the morning email summary, which is not built.
  Credentials, rules data, run reports, and anything naming a correspondent stay
  in the container and are not tracked.
- Added the commit hook `tools/check-no-secrets.sh`, which refuses any file named
  `secrets.env`, `*.env`, `ntfy_topic.txt`, `config.toml`, or `*.csv`, and
  refuses tracked content holding an application password assignment, a topic
  address, or a personal mail address.  It reports file and line only, never the
  matched text.  Tested against planted examples of all five categories before
  use.
- Imported six archived script versions from the zip files, one commit per
  version, each with an annotated tag and an author date taken from the archive
  timestamp: v1.1.0, v1.2.0, v1.3.0, v1.4.0, v1.5.1, and v1.5.2.  Verified
  afterward that six tags sit on six distinct commits, that the version string
  inside each script matches its own tag, and that the remote tags resolve to the
  same six commits.
- Established that versions 1.0.0 and 1.5.0 do not exist.  A search of the whole
  user profile found six zip files, not eight, and the claim of v1.0.0 through
  v1.5.2 in `claude/HomeLab_EmailAutomation.md` was corrected.
- Found that the v1.3.0 and v1.4.0 archives each contain a populated
  `config.toml`, 9,992 and 12,613 bytes, holding Kelly's protected and junk
  sender lists, which explained an unexplained size jump in those two archives.
  Both were excluded by name at import, the import script refuses to write that
  filename, and the file is confirmed absent from the whole repository history.
- Corrected the 24 November record against the archived files rather than against
  the change log: `markread` and the host option arrived in v1.5.1, not v1.5.2.
  What v1.5.2 added is the time limit option together with the replacement of the
  date-search routine by one that fetches identifier, flags, and internal date
  over sequence ranges.
- Recorded the push policy in the repository's own `AGENTS.md`: never push,
  Garrett pushes.  A credential committed locally can be amended out of history,
  while one already pushed has to be treated as exposed, and the application
  passwords at stake are Kelly's.
- Approved by Garrett: a one-line exception in the secret check for the
  placeholder topic address.
- Kept the one-off import script at `C:\github\import-homelab-mail-history.ps1`,
  alongside the two existing migration scripts.

**Tried and not kept.**

- Two defects in the first import attempt, recorded because the second is the
  more serious.  The commit date was written in a form PowerShell treats as an
  interpolated string, so git received a type name instead of a date and refused
  every commit.  Nothing checked the exit code, so the script created all six
  tags anyway and reported success.  The six tags had been pushed against the
  wrong commit and had to be deleted locally and on the remote before the
  corrected run.  The script now aborts on any non-zero exit, creates a tag only
  after its commit succeeds, and verifies that the six tags resolve to six
  distinct commits before reporting success.
- A repository for the Claude project documents, rejected.  A Git working copy
  would become a second place recording current state, which is the failure the
  three-document split exists to prevent.
- A repository for the Home Assistant configuration, rejected for now.  Nearly
  all of that work is user interface helpers held in `.storage`, so a repository
  of the configuration directory would capture the automations and miss the whole
  time-of-use and heating and cooling sensor chain.  Migrating those helpers into
  YAML packages is the prerequisite and is its own piece of work.
- Repositories for the three-dimensional printing files and the model binaries,
  rejected as binary content with no revision history worth keeping.
- Claude running the commits.  Deletion permission is granted per connected root
  and cannot be scoped to a subfolder, and only the whole of `C:\github` is
  grantable, so Claude wrote the scripts and Garrett ran every commit.

**Where it stands.**

- The repository is canonical and container 102 is a deployed copy, so the source
  is edited in the repository and deployed, never edited in the container.  That
  is a decision of 28 December.
- The live files in container 102 have not been imported, because Garrett was
  away from the local network.  Until they are, the repository and the container
  are not proven identical.  Three commands on the Proxmox host shell pull the
  script and the two unit files; `config.toml` and `secrets.env` are never
  pulled.
- The archived unit files predate 23 November, when the service was switched to
  apply its changes and the timer was enabled, so what is in the repository is
  not what is running.
- The example configuration file needs reconciling against the live schema.  The
  newest archived copy is from v1.4.0 and may lag rules version 6.
- The repository has never been pushed by Claude and is not to be.
