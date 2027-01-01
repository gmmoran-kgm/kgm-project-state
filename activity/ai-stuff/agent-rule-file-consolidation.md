---
project: AI Stuff
effort: Agent rule file consolidation
chats: [rule file consolidation and deployment, machine-level rule file installation]
updated: 2026-12-31
---

# Agent rule file consolidation

## 2026-12-31, rule file consolidation and deployment

Work ran 26 to 27 December 2026 and is complete.  This section was written on
31 December, after `kgm-project-state` existed.  This effort created
`kgm-agent-rules`, which the `escalation-protocol-cross-project-sharing` effort
then built on.

**Done.**

- All fifteen instruction files across the seven repositories compared line by line.
- `claude/agent-rule-file-consistency-review.md` written: the diagnosis plus a full
  deviation inventory quoting every variant verbatim with the file it came from.
- An edit sheet produced quoting every string to remove, with a keep list per file,
  so nothing was replaced unseen.
- The machine-level instruction file revised and deployed to
  `C:\Users\garre\.claude\CLAUDE.md`, gaining six sections: suggestions and
  decisions, acceptance criteria, numbers, writing in documents, file naming and
  versions, and committing.
- Seven repositories edited, hash-verified against the reviewed copies before any
  commit, and committed.  All twenty-two files matched byte for byte.
- `kgm-agent-rules` created, holding `standing-instructions.md` as the canonical
  copy, both repository templates, `tools/deploy.ps1`, `tools/check-sync.ps1`, and
  `tools/new-repo.ps1`.
- `claude/new-repo-setup.md` written so another chat can set up a repository cold.
- `claude/hover-ai-code-handoff.md` brought to version 4.  It had described five
  repositories when eight existed.
- Author identity corrected across all eight repositories, and the one unpushed
  commit carrying the wrong address amended.
- `hover-controls-scenario-db` and `hover-technical-library` renamed from `master`
  to `main`, their GitHub defaults switched, and the remote `master` deleted in
  both.  `init.defaultBranch` set to `main` globally.

**Tried and not kept.**

- The duplication hypothesis, that one standing rule had been copied into seven
  repositories and the copies had drifted.  The evidence refuted it: across all
  seven `AGENTS.md` files only two lines appeared verbatim in three or more
  repositories.  The defect was absence, not divergence.
- The claim that the architecture was missing a level above the repositories.  A
  machine-level file already existed and was well formed, with a precedence rule.
  Its own delegation was what had not been implemented.
- Treating a written procedure as an operating practice.  Wrong twice: the Codex
  cross-check and the workbook fingerprint flow are both documented and neither was
  running.
- Garrett's proposed combined commit and push text, which merged two repositories'
  opposite policies into a rule that asserted GitHub was the only backup while
  forbidding anything from reaching it.
- Syncing `C:\github` to the Synology NAS.  It reversed a deliberate decision, and a
  sync client watching `.git` can capture an index, packfile, or lock mid-write.
  `git bundle` was offered as an alternative and then dropped, correctly, because a
  bundle covers committed history only and adds nothing over GitHub.
- Tagging the documentation commits.  A tag is the version, applied at a release
  point, and a documentation change releases nothing.
- Rewriting the 61 published commits carrying `garrett@kgmconsultants.com`, an
  address that does not exist.  Correcting them would change every affected hash and
  break the tags pointing at them.  A `.mailmap` was offered and not taken.
- Marking `kgm-agent-rules` as a GitHub template repository.  That feature copies the
  whole repository and would put a second copy of the standing instructions into
  every new project.
- Having `new-repo.ps1` commit the copied templates.  That would place unfilled
  placeholders in the first commit of every repository.
- Naming the repository `kgm-claude-backup`.  "Backup" describes it wrongly and
  invites editing the live file and treating the repository as secondary, which is
  the drift the repository exists to prevent.

**Where it stands.**

- Complete and pushed as of 27 December 2026.
- Three levels with an explicit precedence rule, `AGENTS.md` winning on conflict.
- All eight repositories on `main`, all pushed, local and remote at the same commit.
- Three deliberate local restatements were kept rather than removed, each flagged as
  deliberate: the `git add -A` incident record in `hover-digital-twin`, the tolerance
  rule in `hover-vawt-aero`, and item 1 in `hover-technical-library`, which says to
  stop where the global rule only says to report.
- Open: `claude/github-repo-conventions.md` still specifies `git add -A` in its
  release routine, which the machine-level file now prohibits everywhere.  Recorded
  as item 7.9 in the Hover handoff.
- Open: the rest of `C:\Users\garre\.claude` is still uncaptured, meaning
  `settings.json`, the permission lists, hooks, configured MCP servers, output
  styles, and the skills' full text.  A chat session cannot read that folder, so it
  has to come from Claude Code reporting on itself.

## 2026-12-22, machine-level rule file installation

Work ran 22 December 2026 and is complete.  This section was written on
31 December, after `kgm-project-state` existed.  It predates the 26 to 27 December
work recorded above, and is placed below it because sections run newest first.

**Done.**

- Confirmed that the claude.ai account-wide Instructions field, reached at Settings
  then Your Claude, does not reach the Claude Code command line interface.  The
  Claude Code documentation lists four instruction scopes, being managed policy,
  user at `~/.claude/CLAUDE.md`, project, and local, plus auto memory.  No
  claude.ai account setting appears among them.  A feature request against the
  Claude Code repository states the same for cloud sessions.  The two
  configurations never load together, so there is no duplication and nothing to
  remove from the claude.ai side.
- Drafted a machine-level instruction file of 117 lines, carrying the account-wide
  Instructions text re-scoped for a coding surface, alongside two path-scoped rules
  files for prose and for workbooks.
- Cut that draft to 31 content lines after Garrett asked whether it was adding real
  value.  The two rules files were dropped at the same point, neither having been
  installed.
- Scanned all six repositories under `C:\github` and found a consistent structure
  already in place: every repository carries an `AGENTS.md` of 3.2 KB to 32 KB plus
  a `CLAUDE.md` of 150 to 487 bytes, the latter opening with an `@AGENTS.md` import
  and then a short Claude Code specific section.  Token accounting confirmed the
  import does not double-load.
- Cut the draft a second time on that evidence, to 25 content lines and 1,503
  bytes, and installed it at `C:\Users\garre\.claude\CLAUDE.md`.  It carries
  pushback and proposal review, a session-start check for uncommitted and unpushed
  work, question-first before making changes, and an instruction to ask for the
  constraints when working in a directory that has no `AGENTS.md`.  It opens by
  stating that `AGENTS.md` is authoritative and that nothing at machine level
  restates a repository rule.
- Confirmed installation with `/context all`, which reported the file under Memory
  files at 561 tokens, and later reported the repository layer as well, being
  `CLAUDE.md` at 97 tokens and `AGENTS.md` at 2.6 KB in
  `hover-controls-scenario-db`.

**Tried and not kept.**

- Two drafted rules that contradicted rules already in the repositories.  "Never
  write project work into a synced folder" is wrong for `hover-engineering-index`,
  whose purpose is indexing a SharePoint-synced tree, and for `hover-vawt-aero`,
  whose run outputs belong in the SharePoint results folders.  "When a file needs a
  dated name, the convention is date, version, descriptor" is forbidden outright in
  `hover-vawt-aero`, which gives `20261203_v18_19_Vortex_model.py` as the example
  not to create.  Both were removed.
- Justifying the trim partly on context cost.  The installed file measured 561
  tokens, which is 0.86 percent of the 64.9 KB then loaded and 0.14 percent of the
  400 KB window, against 35.5 KB for MCP tools, MCP server instructions, and skills
  combined.  The adherence argument for a short instruction file survived; the
  token-cost argument did not.
- Copying `hover-digital-twin/AGENTS.md` into the other five repositories, so that
  they would carry its accumulated lessons.  Raised as a question and declined.  Of
  its 585 lines roughly 40 to 60 are general and the remainder is specific to a
  rooftop screening tool, and its commit discipline contradicts the database
  discipline in `hover-controls-scenario-db` and the Excel recalculation discipline
  in `hover-performance-workbook`.
- Propagating prose conventions to all six `AGENTS.md` files.  Suggested, then
  withdrawn after all six were read: the two repositories that produce documents
  already carry them, and the other four produce code, workbooks, and a database.
- The claim that the filename rule in `hover-vawt-aero` was ambiguous.  On
  re-reading, its Versioning section supplies the other half of the rule, so the
  ambiguity was not there.  Withdrawn.

**Where it stands.**

- Complete.  The machine-level file is installed and no repository file was
  changed.
- Decision: no version numbers or dates in the filenames of files tracked in a
  repository, because the git repository holds one document of truth and the
  version lives in the tag.
- Decision: the repository instruction files are left as they are.
- Decision: repository instruction files are revisited only after a real failure in
  a first Claude Code session in the repository concerned, rather than on a reading
  of them.
- The finding that explains the later effort: as of 22 December, five of the six
  repositories had never run Claude Code or Codex.  Only `hover-digital-twin` had,
  which is why its `AGENTS.md` was an order of magnitude larger than any other.
  The five thin files had been written in anticipation rather than from experience,
  so there was no common ancestor from which copies could have drifted.  That is
  the condition the 26 to 27 December review then measured directly.
