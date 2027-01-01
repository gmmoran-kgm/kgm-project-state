---
project: AI Stuff
effort: Garrett Gazette daily newspaper
chats: [newsletter sources and the Gazette rename]
updated: 2026-12-28
---

# Garrett Gazette daily newspaper

## 2026-12-28, newsletter sources and the Gazette rename

**Done.**

- The paper was renamed from The KGM Chronicle to The Garrett Gazette.  Six
  strings changed across two surfaces: four in the template, being the `title`
  element, the masthead heading, the `apple-mobile-web-app-title` tag, and the
  stylesheet comment header, plus the masthead instruction in step 8 of the
  scheduled task prompt.  The artifact slug and address did not change.
- Three project documents and the daily output filename were renamed to match:
  `claude/garrett-gazette-template.html`, `claude/garrett-gazette-feeds.py`, and
  `claude/garrett-gazette-markets.py`.
- The feed set grew from 12 to 27 working feeds.  Each feed was confirmed by
  shell curl to return HTTP 200 and to parse to dated items before being added,
  and the full set was re-run after every addition.
- The section structure was restructured from six sections to eleven.  Politics
  gained a section of its own, having accumulated six sources with nowhere to
  route them.
- A look-ahead block was added to the Day Ahead section: a third agenda block,
  last in that section, carrying only tomorrow's meetings that start before
  08:00, labeled with the day name so an early start tomorrow cannot be read as
  one today.  Tentative meetings are excluded at Garrett's direction, and
  all-day events are excluded because they register as midnight starts and would
  otherwise qualify every day.
- A date-parsing defect was found and fixed before it shipped.  Deutsche Welle
  publishes RSS 1.0 and carries `dc:date` alone, with no `pubDate` on any of its
  128 items.  The script's date regular expression recognized `pubDate`,
  `updated`, and `published` only, so the feed would have reported as reachable
  while contributing nothing.  Adding `dc:date` returned 20 items.
- Four holdings were removed from the market series at Garrett's direction:
  Enphase, First Solar, NextEra, and Tesla.
- A publishing step was added to the task prompt, so that the finished edition
  is published to the existing artifact rather than only delivered into the
  conversation.
- The feed count was removed from the task prompt, so that later feed additions
  require no prompt edit.
- The register's spam-filter instruction was corrected.  It specified a filter
  with To set to the base address, but the project's own 23 December testing
  showed `to:` matching 29 plus-addressed threads and no New York Times threads,
  while `deliveredto:` matched all 27 including every New York Times one.
  `deliveredto:` is the only operator that catches Outlook-redirected mail.  The
  corrected filter has been created.
- A one-month review task was created for 26 January 2027, covering the three
  decisions Garrett held.
- Two false claims in `claude/ai-use-cases-downselected.md` were corrected in
  place.  Entry 24 asserted that this effort reuses the Kelly Moran mail
  architecture, and entry 91 stated three scheduled tasks where there are five.

**Tried and not kept.**

- Solar Industry Magazine, recommended and then withdrawn within the hour.  The
  domain is parked and serves 114 bytes of JavaScript redirecting to a lander,
  and the publisher sunset the brand in 2025 along with North American Windpower.
  The recommendation came from an aggregator listing 779 days old.  Solar Power
  World replaced it.  The rule recorded in the register is to resolve the domain
  before recommending a feed.
- Three Texas Athletics feeds, added and removed the same hour.  All three return
  HTTP 403, including one path that had succeeded twice, and three-second spacing
  made no difference.  They are preserved as commented-out lines carrying their
  URLs and an instruction not to disguise the user agent.  A retest is held to
  26 January 2027.
- Vox, Popular Mechanics, and Deutsche Welle, closed as blocked and then
  reopened.  WebFetch reported the target as the source of the block in all three
  cases, while shell curl returned HTTP 200 from all three with the host allowed.
  One newsletter signup was wasted on the wrong verdict.  A host is confirmed to
  refuse only when curl refuses it, and `robots_disallowed` leaves a row
  undetermined rather than closed, because WebFetch honors robots.txt and curl
  does not.
- National Geographic, evaluated as a source and left out at Garrett's direction.
- The weekly AI landscape brief as an AI/Tech source.  Proposed by that chat,
  reviewed, and declined by Garrett on 28 December 2026.  No change had been made
  to the feeds, the template, or the task prompt, so nothing required rolling
  back.
- A routing rule sending component and consumer hardware pricing to AI/Tech while
  electricity, interconnection, and load growth stay in Work.  Described to the
  AI landscape chat as going into the prompt, and never implemented.  Garrett has
  not decided whether to add it.
- Standards bodies as a source category, closed as out of scope.
- Five publications skipped for access reasons.  Recharge, Bloomberg, Interesting
  Engineering, and the Austin American-Statesman require paid subscriptions, and
  Latitude Media rejects Gmail addresses.
- WindEurope and RE+, both attempted and not completed.  The WindEurope
  newsletter page returns a bad gateway error, and the RE+ newsletter cannot be
  reached.

**Where it stands.**

- The Gazette publishes daily at 07:05 Mountain under scheduled task
  `trig_018Ws8crx89rLRsAMWm8pxU7`, running `claude-opus-5` with approvals set to
  automatic.  Each edition is published to the existing private artifact and read
  on the iPhone.
- Twenty-seven feeds, every one verified reachable, across eleven sections.  The
  final full run scanned 1,115 items with no exceptions.
- `claude/garrett-gazette-template.html` is the single source of truth for the
  design.  Feeds are defined in `claude/garrett-gazette-feeds.py` and the market
  series in `claude/garrett-gazette-markets.py`.
  `claude/newsletter-subscription-register.md` carries the source register, the
  section table, and the rules learned.
- Outstanding from Garrett: the Guardian verification code, and public-signup
  checks for Eye on the Market and Fidelity Viewpoints.
- Held to the 26 January 2027 review under `trig_01Vn2wzMSaXmoZPXemhvqEjT`: New
  York Times Breaking News, four redundant subscriptions, and the Texas Athletics
  retest.
- Trials awaiting a first edition: OffshoreWind.biz, reNEWS, DOE WETO, SEIA,
  EMerge Alliance, Heatmap, Daily Camera, Al Jazeera, Vox, and All3DP.  The
  Rundown AI has been running since 25 December 2026, and Windpower Monthly is in
  a three-week teaser test.
- Parked at Garrett's direction: the drop ledger, and the mixed UTC and Mountain
  date problem in the signup checklist.
- The viewer is built in the Home Lab project and does not key off the output
  filename.  A file delivered into a Claude conversation cannot be fetched by a
  script on the home network, so the Kindle path requires a Gmail attachment
  collected over IMAP.  That path is paused indefinitely.
- The `apple-mobile-web-app-*` tags are inert on claude.ai, which hands the page
  to the Claude app's own viewer.  `viewport-fit=cover` is a live dependency,
  because `env(safe-area-inset-*)` returns its zero fallback without it.
