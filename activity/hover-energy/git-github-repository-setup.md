---
project: Hover Energy
effort: Git and GitHub repository setup
chats: [repository migration and codex cross-check, hover energy project handoff]
updated: 2027-01-01
---

# Git and GitHub repository setup

## 2027-01-01, repository migration and codex cross-check

This file did not exist until now, so the other chat that touched this effort,
"Hover Energy project handoff" of 20 December 2026, wrote no section of its own.
That chat touched the effort only in part, and a chat never writes another chat's
section.

Scope, decided by Garrett and not to be reopened: this effort stays under
`activity/hover-energy/` even though the machine-wide repository rules belong to
the AI Stuff project.

**Done.**

- 3 December 2026.  Hover code moved out of its SharePoint working folders into
  git and GitHub.  The working copies live under `C:\github\`, deliberately
  outside OneDrive, SharePoint, and Synology sync, because a sync client and git
  both write continuously to `.git` and the result is index corruption.  The
  repositories are private on the `gmmoran-kgm` GitHub account, which is the KGM
  Consultants account, because Hover Energy has no GitHub organization available.
  Hover Energy owns the work product regardless of which account hosts the
  repository.  Commits are authored as garrett.moran@kgmconsultants.com.

- 3 December 2026.  Codex was added alongside Claude Code as a second reviewer,
  through OpenAI's `codex-plugin-cc` plugin installed in Claude Code at user
  scope.  The division is that Claude Code develops and edits, and Codex reviews
  what Claude Code has produced before it is committed, by `/codex:review` for a
  standard review of the uncommitted working tree and
  `/codex:adversarial-review` for a review that challenges design choices.  The
  value is that a second vendor's model does not share the first one's blind
  spots.  Codex reviews run in a read-only sandbox and cannot modify files.  The
  review gate is deliberately left off, because it reviews every response and
  consumes usage quickly.  Codex usage draws on the ChatGPT plan rather than the
  Claude plan.

- 18 December 2026.  Standing repository conventions were agreed and recorded in
  `claude/github-repo-conventions.md` in the Hover Energy project documents.
  They apply to every Hover repository rather than to one.  Inside a repository a
  tracked file carries one canonical filename with no date and no version in it,
  for example `Hover_Performance_Curves.xlsx`.  The version is carried in the git
  tag.  Date-prefixed snapshots exist only on SharePoint and OneDrive, exported
  at release points, and those remain the official company copies.

- 21 December 2026.  General rule set for every Hover repository: the repository
  holds the document of truth, and SharePoint holds time-specific snapshots.  The
  flow runs one direction only, out of the repository to SharePoint.  Nothing
  flows back, and a SharePoint copy is never edited and returned.

**Tried and not kept.**

- The dated-filename manual versioning scheme is retired, and is replaced by the
  git tag.  Under that scheme each revision was saved as a new file carrying its
  own date and version, such as `20261202_v18_18_Vortex_model.py`, with
  hand-generated `.diff` files between consecutive versions.  It is not used
  inside a repository for three reasons.  Git sees each dated filename as an
  unrelated new file rather than a change to the previous one, which makes
  `git diff` and `git blame` useless across the series.  Every revision is stored
  twice.  And the dated name answers a question, namely which copy is which, that
  git already answers.  The convention survives outside a repository, where a
  folder listing is the only record, which is why SharePoint and OneDrive
  snapshots keep it.

**Where it stands.**

- The roster is seven Hover repositories, all on branch `main`, with commits
  authored as garrett.moran@kgmconsultants.com.  Verified against the working
  copies on 1 January 2027.

  | Repository | What it holds |
  |---|---|
  | `hover-vawt-aero` | The DMST solver and the retired 3D vortex free-wake solver for the HE4.5 three-bladed H-rotor, with their diagnostics and airfoil polars |
  | `hover-digital-twin` | The rooftop wind and solar screening tool for sales and marketing: the sitepack pipeline and the browser tool |
  | `hover-performance-workbook` | The HE4.5 turbine performance and AEP workbook, canonical file `Hover_Performance_Curves.xlsx` |
  | `hover-microgrid-risk-register` | The integrated microgrid risk register, canonical file `Hover_Microgrid_Risk_Register.xlsx` |
  | `hover-controls-scenario-db` | The MMS controls scenario register: the toolkit code, its guides, and `mms_register.db`, which has been the document of truth since 21 December 2026.  The exported workbook is derived from the database and is not tracked |
  | `hover-engineering-index` | The scripts that index, deduplicate, extract from, and summarize the Hover Engineering SharePoint tree, with their register and summaries |
  | `hover-technical-library` | The HE4.5 technical library of 248 papers read whole, with their records, figure and table lists, and summaries |

  Three further repositories under `C:\github` belong to other projects and are
  not part of this roster: `homelab-mail-automation`, `kgm-agent-rules`, and
  `kgm-project-state`.

- `hover-performance-workbook` is the reference implementation of the
  conventions.  Where the written conventions in
  `claude/github-repo-conventions.md` and that repository disagree, the
  repository wins, and the document is corrected to match it.

- Two SharePoint locations are retired and must not be worked in.

  The old scenario register working folder under `25. Controls` is retired as of
  21 December 2026.  An edit made there would change a stale database rather than
  the document of truth, which is now `mms_register.db` in
  `hover-controls-scenario-db`.  Released workbooks are exported from the
  repository to `25. Controls\1 - Past Workbooks\` and are snapshots, not working
  copies.

  `C:\Users\garre\Hover Energy\Hover - Engineering\08. Python Modeling Tools` is
  retired as a working folder as of 3 December 2026.  It now keeps run outputs
  and the original dated snapshots only.  The snapshots are kept deliberately
  rather than deleted, because their SharePoint and OneDrive timestamps are
  better evidence of when the pre-migration work happened than the replayed git
  commit dates are.

- The repositories table at the end of `claude/github-repo-conventions.md` lists
  five of the seven repositories.  `hover-engineering-index` and
  `hover-technical-library` are not in it.  No decision has been made on whether
  that document is updated.
