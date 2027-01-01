---
project: AI Stuff
effort: External AI tooling reviews
chats: [Chat 1 - external AI tooling reviews, Chat 2 - external AI tooling reviews]
updated: 2026-12-31
---

# External AI tooling reviews

## 2026-12-31, Chat 2

Two social media screenshots were reviewed: a list of ten GitHub repositories
headed "10 free repos for Claude Code, Codex, Antigravity", posted by an account
labeled on its face as an AI-generated profile, and a ranked list of five
self-hosted home lab applications showing Nginx Proxy Manager at number four.

**Done.**

- Verified all ten repositories in the first list as real, in two passes.  The
  first pass confirmed seven: `DietrichGebert/ponytail` (steers an agent toward
  existing code and platform features), `pbakaus/impeccable` and
  `Nutlope/hallmark` (both frontend design skills), `Mapika/taste` (house code
  style), `blader/humanizer` (strips AI writing patterns),
  `mvanhorn/last30days-skill` (recency research across Reddit, X, and the web),
  and `D4Vinci/Scrapling` (Python scraping framework).  The second pass confirmed
  the remaining three: `Graphify-Labs/graphify` (builds a queryable knowledge
  graph over a folder), `morluto/rea` (reverse engineering through a CLI and MCP
  server), and Diagram, most probably `cathrynlavery/diagram-design`.
- Corrected a classification made in this chat before the second pass.  The
  statement that nine of the ten are prompt-only markdown files was wrong.  Three
  are installed software: Scrapling is a Python package, Graphify is a Python
  package that also installs a PreToolUse hook, and REA is a CLI plus an MCP
  server that writes itself into every detected agent configuration.  Six are
  prompt-only.
- Recorded that the single-word labels in the screenshot are not identifiers.
  "Diagram", "Taste", and "REA" each match several repositories.  The intended one
  was inferred from which is prominent in this genre rather than read off the post.
- Established the screening rule for this effort, now supported by two chats.
  Expect a list of real repositories padded with filler and duplicates; verify
  every entry; discount star counts taken from secondary coverage; and check what
  an install writes outside the project before calling it low risk.
- Quantified why the star counts cannot be used.  Across the articles covering
  these same repositories, Ponytail appears at 44,190, 124,000, 127,000, and
  128,041 stars.  Humanizer appears at 6,600, 18,300, 41,000, and 42,893.
  Impeccable appears at roughly 25,000, 28,600, and 63,337.  REA appears at
  490,000 and 512,500, which would place it above any repository on GitHub.  The
  coverage layer around this ecosystem is itself machine-generated.
- Identified the concrete install risk, which is not uniform across the ten.
  Impeccable installs a provider-native hook manifest that runs a script on file
  edits.  Graphify installs a PreToolUse hook.  REA configures itself into Claude
  Code, Codex, Cursor, Gemini CLI, and Windsurf when it detects them.  last30days
  requires an OpenAI key and an xAI key.  None of these is confined to one
  project, which matters for sessions that edit Hover repositories.
- Noted that the published benchmark claims are self-reported by the repository
  authors against their own baselines.  Ponytail's headline figure of 54 percent
  less code rests on twelve tasks at n=4 on Haiku 4.5.

**Tried and not kept.**

- Taking either ranking as information.  Both posts are engagement listicles, and
  the first account is labeled an AI-generated profile in the screenshot itself.
  Neither performed any evaluation, so the ordering carries nothing.
- The first pass's classification of the list as almost entirely prompt-only
  markdown.  Corrected above, and recorded here so that a later chat does not
  repeat it.  The lesson is that verifying seven of ten and inferring the rest
  produced a wrong generalization about the whole list.
- Installing anything.  Nothing was installed and nothing was configured.
- Nginx Proxy Manager as the default reverse proxy for the home lab.  Not
  rejected: the project is real and widely used, and it was the only item in the
  second screenshot that warranted any attention.  Caddy was offered as the
  better default on three grounds: automatic HTTPS, a configuration file instead
  of an administrative database and web interface, and less exposed surface beside
  ports 80 and 443.  That is a suggestion only.  Garrett has stated no choice, and
  the decision belongs to the Home Lab project rather than to this effort.

**Where it stands.**

- Nothing from either list has been adopted.  No repository was cloned, no skill
  installed, no hook written.
- Relevance to the actual Claude Code work is thin.  Four of the ten are frontend
  design or prose style, which do not touch Python solvers, workbooks, or
  requirements documents.  Graphify and REA are the two whose premise maps onto
  that work, and neither has been tried.  Humanizer overlaps with rules already
  enforced through Garrett's own stated preferences, so it would add a second copy
  of a rule that already exists.
- The screening rule above is the durable output of this chat.  It applies to the
  next list of this kind without re-deriving it.
- The reverse proxy choice for the home lab is open and belongs to the Home Lab
  project.  It is recorded here only because it arose in a review that started in
  this effort.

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
