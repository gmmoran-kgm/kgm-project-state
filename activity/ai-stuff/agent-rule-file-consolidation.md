---
project: AI Stuff
effort: Agent rule file consolidation
chats: [Chat 1 - AI experiments]
updated: 2026-12-31
---

# Agent rule file consolidation

## 2026-12-31, Chat 1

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
