---
project: AI Stuff
effort: External AI tooling reviews
chats: [Obsidian toolkit review, skill repository list review, plugin and technique review]
updated: 2026-12-31
---

# External AI tooling reviews

## 2026-12-31, plugin and technique review

Six items were reviewed, all sourced from social media: a four-page PDF titled
"5 Anthropic Engineer Claude Code Techniques" attributed to Studying with Jake;
a twelve-page PDF titled "25 Free Claude Code Plugins Worth Installing" by Louis
Raille, dated 26 December 2026; three Instagram reels, from theaiimpact on eight
new Claude application features, from studyingwithjake on `CLAUDE.md`
anti-patterns, and from rickcodelab on Anthropic's official plugin marketplace;
and a screenshot of an Instagram comment carrying a prompt for building a voice
dictation application.

**Done.**

- Verified three repositories against their GitHub pages rather than against the
  coverage.  `DietrichGebert/ponytail` exists under an MIT license.
  `google/elephant-goldfish-model` exists under Apache-2.0, and its README does
  state that it is not an officially supported Google product, as the guide
  claims.  `anthropics/claude-plugins-official` exists.
- Corrected the plugin guide on the marketplace's composition.  It is larger than
  the "20 from Anthropic" framing, and divides into `/plugins`, which holds
  Anthropic's own, and `/external_plugins`, which holds a long list of third-party
  vendor connectors covering security, databases, cloud platforms, language
  servers, and monitoring.  The twenty listed are a subset.
- Confirmed the `/doctor` claim as current behavior.  Run inside a session it is a
  full checkup rather than an installation check: it flags a `CLAUDE.md` exceeding
  40,000 characters, reports unused plugins and MCP servers, and proposes fixes
  applied on confirmation.  The usage check requires version 2.1.305 or later, and
  the installed version is 2.1.353, so it applies.
- Produced a ranked assessment of what is worth trying, in this order.  First,
  `/doctor` together with the `claude-md-management` plugin, which is also the only
  available route to the unread contents of `C:\Users\garre\.claude`, since a chat
  session cannot read that folder and Claude Code reporting on itself can.  Second,
  `claude-code-setup`, official and read-only, pointed at `hover-vawt-aero` and
  `hover-digital-twin`, which produces the automation inventory currently assembled
  by hand.  Third, `session-report`, because no measured token or cost figure
  exists anywhere in the written record, and it replaces an assertion about Max
  plan headroom with data.  Fourth, cloud sessions, which are catalog entry 193:
  Claude Code on the web requires GitHub-connected repositories and all eight
  already qualify, but a nightly unattended loop should still wait for entries 213,
  196, and 201.  Fifth, the Elephant-Goldfish Model, whose structural idea is a
  reviewer that sees only the draft and the source with no memory of the
  originating conversation, which addresses the recurring finding that a written
  procedure is not an operating one, and which may apply beyond code to system
  requirements documents and the controls scenario register.
- Assessed the voice dictation prompt.  It describes a global hotkey, automatic
  transcription, grammar and punctuation correction preserving the original
  meaning, clipboard insertion, searchable history, and separate storage of the
  raw and the corrected transcript.  It is catalog entry 179, voice-first
  operation, and it is the strongest local-AI candidate to appear in some time,
  because `whisper-large-v3-turbo` already sits in the `ai_models` archive on the
  Synology and the speech models run on hardware already owned.  No new hardware is
  implied and the April 2027 hardware recheck is unaffected.  The recommendation is
  to price Windows voice typing and the commercial dictation tools first, since the
  prompt describes roughly a weekend of work to reach parity with a product costing
  about twenty dollars.
- Recorded the install-surface caution in the same terms the skill repository list review established.
  Plugins execute hooks and tools on the work laptop, which holds Hover material
  under a non-disclosure agreement, so Anthropic's own marketplace and four
  independently maintained third-party repositories are different risk classes.
- Wrote a summary message at Garrett's request for pasting into another Claude
  project.  It exists only in the chat and was not committed.

**Tried and not kept.**

- Technique 2, working through Slack.  Superseded rather than wrong.  Claude in
  Slack was switched to the Claude Tag experience on 3 August 2026, and the current
  Claude Code documentation describes the Slack route as replaced, directing users
  to Projects or cloud sessions.  It also requires a Slack workspace, which the
  consultancy does not have.
- Technique 5, handing code review to three sub-agents.  Weaker than the practice
  already in place.  Three instances of one model agreeing is a consensus filter
  rather than an independence filter, and correlated errors pass through it
  unchanged.  The existing Codex cross-check uses a different vendor and a
  different model and produced 47 valid findings from 52 on a single audit of
  `hover-digital-twin`.  Substituting same-model fan-out would be a regression.
- Ponytail.  Benchmarked on web-application-style tasks, which is a poor fit for
  numerical aerodynamics, Excel workbooks, and requirements documents.  This
  matches the skill repository list review, which also examined it and adopted nothing.
- Agent Reach.  Its own documentation recommends using a secondary account because
  platforms restrict accounts used for automation, which is sufficient reason to
  leave it alone.
- The unslop and frontend-design cluster, which reaches only the `tool/js` front
  end in `hover-digital-twin`, and the `code-review` and `pr-review-toolkit`
  plugins, which are redundant with the Codex practice.
- Using Ponytail's star count as corroboration.  The figure read from the
  repository page was 199.0k on a copy dated 26 November 2026, against the guide's
  claim of approximately 220k on 26 December, and that was initially treated as
  ordinary growth.  The skill repository list review had already found the same repository reported at
  44,190, 124,000, 127,000, and 128,041 across the coverage layer.  The primary
  page and the coverage disagree by a wide margin, so the number carries nothing in
  either direction and should not have been cited as support.
- Installing anything.  Nothing was installed, cloned, or configured.

**Where it stands.**

- Nothing has been adopted.  The five ranked recommendations are open and none has
  been started.
- `/doctor` is the cheapest of them and also closes an existing open question in
  `ai-stuff.md` about the unread contents of `C:\Users\garre\.claude`.
- A contradiction inside the rule set was found and filed in `ai-stuff.md` under
  "Open questions", next to the `git add -A` line: the guidance to slim `CLAUDE.md`
  runs against the three-level instruction architecture completed on 27 December
  2026, which deliberately moved standing rules up to machine level on the finding
  that the defect was absence rather than duplication.  It is a question to measure
  with `/doctor` rather than to argue.
- The dictation application is open, gated on pricing the commercial alternatives
  before any build begins.
- The screening rule from the skill repository list review held, with two gaps worth naming for a later chat.
  Unslop and Agent Reach were not fetched, so the recommendation against them rests
  on their described behavior rather than on inspection.  No check was made of what
  each recommended plugin writes outside the project, which that rule requires
  before calling an install low risk.
- The theaiimpact reel covers consumer Claude application features and does not
  bear on this effort, with the possible exception of Duet.  The rickcodelab reel
  covers the same marketplace ground as the Raille guide.

## 2026-12-31, skill repository list review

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

## 2026-12-31, Obsidian toolkit review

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
