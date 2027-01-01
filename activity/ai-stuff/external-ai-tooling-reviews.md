---
project: AI Stuff
effort: External AI tooling reviews
chats: [Chat 1 - external AI tooling reviews]
updated: 2026-12-31
---

# External AI tooling reviews

## 2026-12-31, Chat 1

Reviews of AI tooling encountered outside the work itself, typically from social
media, assessed for whether it is real and whether it earns a place in the
existing stack.  This chat covered one item: an Obsidian toolkit list.

**Done.**

- Reviewed a social media comment listing seven GitHub repositories presented as
  an Obsidian and Claude Code toolkit.  All seven were fetched and confirmed to
  exist, which is a better rate than this genre of post usually achieves.
- Classified the list.  Two are AI-relevant: `obsidianmd/obsidian-skills`
  (official, 56.8k stars, Agent Skills for Obsidian formats) and
  `Ar9av/obsidian-wiki` (third party, 3.6k stars, agent memory framework that
  writes into a vault).  Two are vault and Zettelkasten templates with no AI
  content: `kepano/kepano-obsidian` and `groepl/Obsidian-Templates`.  Three are
  padding: `obsidianmd/obsidian-releases` is a registry Obsidian reads
  automatically and is never cloned, and `kepano/defuddle` is the library behind
  `obsidianmd/obsidian-clipper`, so those two are one tool counted twice.
- Mapped `obsidian-skills` against the genealogy markdown vault.  Three of its
  seven skills apply: `obsidian-markdown` for wikilinks and properties,
  `obsidian-bases` for filterable views over per-person frontmatter, and `knap`
  for batch-generating person stubs from CSV record exports.  The remaining four
  (`obsidian-cli`, `obsidian-headless`, `json-canvas`, `defuddle`) do not.
- Evaluated Obsidian against the Hover Engineering SharePoint indexing effort and
  recommended against it.

**Tried and not kept.**

- Obsidian for the SharePoint indexing effort.  Rejected on three grounds.  First,
  Obsidian is a reading and linking interface over a folder of markdown; it does
  not index, read, or summarize, so it sits outside the pipeline rather than in
  it, and the output is markdown either way.  Second, a vault over
  SharePoint-synced files contradicts the standing arrangement that `C:\github`
  stays outside OneDrive, SharePoint, and Synology sync with flow one direction
  only; Obsidian's own guidance warns that a third-party sync service alongside it
  produces duplicate or corrupted files, and OneDrive for Business often does not
  flag conflicts in non-Office files at all, so it fails quietly.  Third,
  summaries of company engineering documents in a personal vault are a copy
  outside the system of record, with no revision history and no fingerprint.
- Obsidian for the genealogy vault.  Deferred rather than rejected.  A vault is
  only a folder, so pointing Obsidian at an existing markdown repository later
  costs nothing, which makes deferring free.
- Treating the social media list as a unit.  Taking it at face value would have
  put five unnecessary repositories into consideration.

**Where it stands.**

- Obsidian is tabled.  Nothing installed, nothing configured, nothing committed
  beyond this file.
- `obsidian-skills` and `obsidian-wiki` are the only two items from that list
  worth revisiting.  `obsidian-skills` installs as a Claude Code plugin via
  `claude plugin marketplace add obsidianmd/obsidian-skills` then
  `claude plugin install obsidian@obsidian-skills`, which affects every Claude
  Code session rather than one vault.  That breadth is itself a reason to wait.
- If Obsidian is revisited for genealogy, the frontmatter property names have to
  be fixed before an agent writes person files.  Inconsistent keys break Bases
  views, and the per-person files already exist.
- One question was raised and deliberately not pursued here: how staleness is
  detected when a SharePoint snapshot is superseded and a generated summary
  silently stops matching it.  That belongs to the Hover SharePoint indexing
  effort, not to this one.
