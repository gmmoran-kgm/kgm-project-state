---
project: Home Lab
effort: Local AI hardware and the model archive
chats: [activity file audit and backfill]
updated: 2026-12-31
---

# Local AI hardware and the model archive

Whether a language model runs in the lab, on what hardware, and the archive of
open-weights models held against hardware not yet bought.  The reasoning is in
`claude/HomeLab_LocalAI_DecisionRecord.md`, which is the document of truth for
this effort.  Which project owns the AI workstreams is an open question in
`home-lab.md`; this file is placed under Home Lab because every chat behind it
ran in the Home Lab project.

## 2026-12-31, activity file audit and backfill

Work ran 7 November to 29 December 2026.  This section was written on
31 December 2026, from `claude/HomeLab_ChangeLog.md` and
`claude/HomeLab_LocalAI_DecisionRecord.md`, after an audit found the effort had
no activity file.  It draws on seven chats: "Local AI on 2011 MacBook"
(7 November), "Ollama vs AI models" (8 November), "Local AI homelab hardware"
(17 December), "Work laptop as home lab" (21 December), "Mac mini and Mac Studio
deals" (27 December), "Dell OptiPlex 7050 deal" (29 December), and "Qwen4 AI
model on laptop" (29 December).  The last four are purchase evaluations that
turn on the 15 December decision and have no meaning apart from it.

**Done.**

- Cleared the 2011 MacBook Pro for testing on 7 November: Linux Mint 22.3,
  i7-2760QM with AVX, 14 GiB of memory available, 632 GB free, and a SMART short
  self-test passing with 46 reallocated sectors unchanged since October.
- Installed Ollama 0.40.15 with the standard script, service enabled at boot,
  interface on localhost only, inference confirmed CPU-only.
- Recorded an idle thermal baseline of 49 degrees Celsius on the processor
  package with both fans at their 2,001 RPM minimum.
- Ran `llama3.2:1b` and `llama3.2:3b` against four prompts each with the context
  cleared between prompts.  The 1B model fell from 12.5 to 6.9 tokens per second
  and produced fluent answers with factual errors.  The 3B model ran 7.2 to 8.1
  tokens per second on short answers and 3.0 on a 730-token essay, with short
  answers all correct.  Both plateaued at 92 to 94 degrees Celsius.
- Ran a thread-count test on the 3B essay prompt.  The default of eight threads
  gave 4.0 tokens per second with the clock settling at base speed, and four
  threads gave 2.8 tokens per second even at 2,700 to 3,000 MHz.  Heat costs the
  turbo boost but does not fully explain the slowdown on long answers.
- Closed the test on 7 November.  Conclusion agreed with Garrett: the machine is
  not useful as a general-purpose assistant and is usable only for short, narrow
  tasks and for learning.  Ollama and both models stay installed, about 5 GB.
- Established on 15 December that Claude cannot be self-hosted at any price,
  which restated the requirement as the closest open-weights substitute rather
  than a local Claude.
- Priced three architecture options and recorded the memory ladder that bounds
  them, the central observation being that mixture-of-experts architecture is
  what makes a 128 GB unified-memory box worth having: a dense 70B model runs at
  about 4 tokens per second on such a box, while a 120B mixture-of-experts model
  runs at 31 to 38.
- Recorded the 15 December decision by Garrett: no AI hardware purchase now,
  because the market is inflated by the memory shortage, with graphics cards
  roughly 50 percent above list, a used RTX 3090 at an eBay median near $1,617
  against about $750 a year earlier, and DDR5 at roughly four times its 2025
  price.  A price recheck is scheduled for 5 April 2027.
- Recorded Garrett's drivers in his stated order: data privacy and control,
  always-on automation, then long-term cost savings.  Cost is third, so the
  decision is not to be justified on cost grounds.
- Archived four generation models to the 2011 MacBook on 15 December: 49 files
  and 220,412,647,467 bytes covering gpt-oss-20b at 13.79 GB, gpt-oss-120b at
  65.28 GB, Qwen4-35B-A3B UD-Q4_K_XL with its mmproj at 37.14 GB, and
  DeepSeek-V4-Flash-0731 UD-IQ3_XXS at 104.21 GB.  Every file matched the
  Hugging Face manifest byte for byte, licenses and model cards were saved
  alongside the weights, and three llama.cpp b12939 builds were archived with
  them because a new architecture often needs a specific build.
- Added eight retrieval and speech models on 16 December, 2,129 files and
  40,421,887,582 bytes: nomic-embed-text-v1.5, the Qwen3 embedding and reranker
  models at 0.6B and 8B, whisper-large-v3-turbo, Kokoro-82M, and the en_US Piper
  voices.  The reason recorded for the embedders is that a vector store is locked
  to the model that built it, so losing the embedder orphans the index, and
  BGE-M3 had already been paused on Hugging Face on 20 October 2026.
- Created the `ai_models` share on the storage device and transferred both
  batches, then verified on 17 December with `sha256sum -c` across all thirteen
  manifests: 2,183 of 2,183 files correct, in about 38 minutes for 260 GB.  That
  pass re-checked the first batch a day after it was written, so the whole
  archive has had one full integrity check.
- Copied the manifests to the work laptop as well, so they exist off the storage
  device.
- Adopted the archive scope rule: download only what current or planned hardware
  can run.  Frontier-class open models at roughly 427 to 476 GB each wait for the
  storage expansion.
- Recorded deliberately that nothing Garrett currently owns can run the archived
  generation models, and that Garrett confirms this is the intent.

**Tried and not kept.**

- A push transfer from the MacBook to the storage device.  Authentication failed
  on every attempt although the same password worked for a plain terminal session
  to the same host, with adaptive multi-factor authentication on the
  administrator group the suspected cause, never established.  Worked around by
  pulling from the storage device instead, which also left the files owned by the
  user account rather than by root.
- Two download mistakes worth keeping.  The `hf download` command takes one value
  per include or exclude flag, so a second pattern after the same flag is read as
  a filename and the run fails.  And the first run pulled three copies of each
  gpt-oss model, 41.3 GB instead of 13.8 GB, until the extra formats were
  excluded.
- Treating the Piper voices as a Hugging Face dataset.  They are published as a
  model repository, and the first attempt failed with "not found".
- A misdiagnosed shortage of disk space on the MacBook, traced to three Timeshift
  snapshots holding 17 GB rather than to the model files.  Timeshift excludes
  home directories, so the weights were never snapshotted.
- Option B, a single 512 GB Mac Studio M5 Ultra from $22,299, rejected on
  15 December.  It reaches the frontier open-weights rung but fails the
  multi-user requirement, because loading 475 GB of weights into 512 GB leaves
  almost nothing for the cache.
- Option C, a four-graphics-card server at $50,000 and up, rejected the same day.
  Measured output on four RTX PRO 6000 cards running GLM-5.3-Flash was 63.7
  tokens per second for a single request, against about 50 to 60 for the current
  subscription.  The spend buys privacy, not speed.
- Four hardware listings evaluated and none bought: a Dell OptiPlex 7050 Micro at
  $250, judged not a deal; a gaming machine at $450, judged roughly fair but in
  conflict with the standing decision; two listings of the same Mac mini M4 Pro,
  neither a real deal; and a Mac Studio M5 Ultra at $12,499.99, about $3,000 over
  Apple's own price with no returns.
- Clustering four Mac minis over Thunderbolt to act as one machine, examined on
  27 December.  It is distributed inference rather than pooled memory, and four
  minis would cost about the same as or more than the single box already priced
  while performing worse.

**Where it stands.**

- The purchase is deferred with a recheck scheduled for 5 April 2027.  The
  working plan is Option A, hybrid: a roughly $3,500 128 GB unified-memory box for
  always-on automation, privacy-critical work in a controlled cloud deployment,
  and coding and hard reasoning left with a frontier model.
- The gate before any spend has not been run.  It is a pay-per-use cloud test of
  a 30B to 70B class model on five to ten representative tasks built from
  redacted or structurally equivalent documents, at a cost of a few dollars.
  Real Hover patent material and KGM client documents must not be sent to a
  third-party interface, because that would undercut the privacy driver the
  purchase exists to serve.  Pass criteria are to be defined per task before the
  run, not judged afterward.
- Four items in the decision record are open besides the gate: pass criteria not
  defined, the multi-user requirement not quantified, whether a controlled cloud
  deployment satisfies the privacy driver not evaluated, and the storage
  expansion still planned rather than bought.
- The idle-power figures in the decision record were calculated at the
  time-of-use off-peak price of about $0.128 per kWh.  On the flat rate at
  multiplier 1.87, about $0.165 per kWh in winter, an always-on box at 100 W
  costs about $145 a year rather than $112, and one at 20 W about $29 rather than
  $22.  Recorded as stated by Garrett and not yet confirmed on a bill.
- The 256 GB Mac Studio tier is an unpriced gap in the decision record, raised on
  27 December and not filled.
- The work laptop is a future asset rather than a change to the decision.  Its
  119.5 GB/s of memory bandwidth and permanent 32 GB ceiling fall below the
  cheapest priced option.  Garrett closed that topic on 21 December with nothing
  to record.
- No language model runs anywhere in the lab today.
