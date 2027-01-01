---
project: Northern Lights
aliases: [Northern Lights, Work - Northern Lights, Northern Lights Advisory]
keywords: [Independent Engineer, site control, utility-scale solar, project financing, lease review, bring-down review, IE report]
description: Independent Engineer support for the financing of utility-scale solar and solar plus storage projects, covering the site control review method, its workbook, and the Site Control section of the IE report.
repositories: []
---

# Northern Lights

## Purpose
Updated: 2026-12-28

- Garrett acts as Project Manager for Northern Lights Advisory.
- Northern Lights Advisory supports utility-scale solar and solar plus storage
  projects as Independent Engineer, in support of the financial transactions that
  finance those projects.
- Garrett also serves on occasion as a technical expert on wind technology and wind
  turbines.
- Site control review is the project's standing work.  It establishes whether a
  project has obtained sufficient land and access for the facility as configured.
- The project holds the site control review method, the workbook that records it,
  and the Site Control section of the IE report that is written from that workbook.

## Current state
Updated: 2026-12-28

- The site control review procedure is documented at version 0.6, dated
  21 December 2026, and is kept as a Project doc rather than held in conversation.
- The procedure was derived from two complete engagements: the DESRI Cove Mountain,
  Red Horse, and Hunter portfolio, being eighty-eight source documents across five
  facilities, and the DESRI Kawailoa and Power County engagement, being thirty-four
  source documents across two facilities.
- Both engagements are closed.  Deliverables were issued and accepted, and no budget
  remains on either.
- Both were bring-down reviews.  No full review has been performed under this
  contract to date.
- Workbook conventions were confirmed on 21 December 2026 and are recorded as nine
  settled conventions in the procedure.
- Every acreage, rent, term, and price value recorded in the Cove Mountain, Red
  Horse, and Hunter workbook traced correctly to its instrument.  Three content
  errors and one material omission were identified across that portfolio.
- Six findings survive at bring-down depth across both engagements.  They are listed
  in the procedure and are carried forward rather than reopened.
- A new site control engagement is expected and has not started.  The two engagements
  above were reviewed as training in advance of it.
- The rules drafted from those two engagements have not been signed off as a set.

## Decisions made and their dates
Updated: 2026-12-31

- 2026-12-21.  Recording data is not required in the workbook.  Entry numbers, book
  and page, recording dates, and assessor parcel numbers carry no column.
- 2026-12-21.  Execution status is recorded as "Executed" where all signatures are
  present, and "Partially Executed" where at least one signature is present and at
  least one is missing.  The status is applied consistently, whether or not
  performance is evidenced elsewhere.
- 2026-12-21.  One row per instrument.  Rows are not collapsed, and instruments
  sharing a title are distinguished by file name.
- 2026-12-21.  Counterparty and project company names are recorded exactly as each
  instrument states them, and are not normalized.
- 2026-12-21.  Missing data is flagged in the workbook and carried into the IE report
  as an inline bracketed request, rather than omitted or estimated.
- 2026-12-21.  The twenty-one column Cove Mountain workbook layout is the standard
  going forward.  The twenty column Kawailoa variant omitting the ALTA column is not
  used, because it offsets every field from column L onward.
- 2026-12-21.  The Site Control section of the IE report is written from the workbook
  and never runs ahead of it.  Other sections are updated later by others, so the
  report as a whole does run ahead of the workbook.
- 2026-12-21.  The review procedure is documented and kept current as a Project doc
  rather than held only in conversation.
- 2026-12-21.  A living working document carries no date and no version in its file
  name, so the link stays stable, and the version and date are carried in the
  document body.  Dated and versioned file names remain correct for snapshots,
  meaning deliverables issued to a client and periodic SharePoint copies.
- Recorded 2026-12-21.  Title review and ALTA survey review are outside the scope of
  both completed engagements.  The exclusion is engagement-specific, does not carry
  forward by default, and is confirmed in writing at the start of each engagement.
- Recorded 2026-12-21.  Easements, rights of way, and gen-tie corridors are captured
  in the workbook and excluded from the report summary tables and narrative on the
  Cove Mountain, Red Horse, and Hunter portfolio.
- 2026-12-28.  Client and facility names may be recorded in this file.
- 2026-12-31.  A repository for site control tooling is deferred until the next
  engagement produces a script worth keeping.  The review procedure itself stays a
  Project doc rather than moving into a repository, because folder grants are per
  session and a repository-resident procedure would require a grant at the start of
  every work session.

## Open questions
Updated: 2026-12-28

- The title and ALTA exclusion on the Kawailoa and Power County engagement was
  confirmed from recollection rather than from the engagement letter.  It is to be
  verified against the letter before it is relied on in a deliverable.
- The scope note distinguishing the products of a title search from instruments
  delivered in the site control set itself is a drafting judgment and has not been
  checked against an engagement letter.
- The treatment of state land is not uniform across the Cove Mountain, Red Horse, and
  Hunter portfolio.  Arizona State Land Department rights of way were excluded from
  the report summary tables and Utah School and Institutional Trust Lands
  Administration leases were included.  The treatment is to be settled explicitly on
  future engagements.
- Whether the expected new site control engagement proceeds, and at what depth, is not
  known.  Depth is the first question of an engagement rather than a detail.
- No full review has been performed, so the full-review workbook columns and the rules
  governing easements, options, purchase agreements, licenses, and rights of entry are
  untested in practice.
- No SharePoint path for this project's official company copies is recorded.

## Where the work lives
Updated: 2026-12-31

- The project has no repository.  The front matter repositories list is empty, so
  `tools/check_freshness.py` has nothing to check and the section dates are the only
  freshness signal.
- `claude/SiteControlReviewProcedure.md` in the Claude project "Work - Northern
  Lights" is the document of truth for the review method.  It is a living working
  document, edited in place, and its version and date are carried in its Status line.
- The site control workbook is Garrett's own.  One tab per facility, one row per
  instrument, twenty-one columns, header row at row 2 and data from row 3, with a
  secondary duplicate-resolution table below the main rows where a counterparty folder
  holds several files of one instrument.
- The workbook contains no formulas, data validation, or conditional formatting.  It
  is a recording format rather than a calculating instrument.
- The workbook is the source for the Site Control section of the IE report, and the
  report is the client deliverable.
- Client source documents are delivered in a client document structure organized as
  Project, then Land, then Real Estate, then counterparty, then instrument type, then
  the document.  Shared facility agreements may sit outside the Land folders and are
  located separately.
- The effort record is `activity/northern-lights/site-control-review-training.md`
  in `kgm-project-state`.

## What other projects need to know about this one
Updated: 2026-12-28

- Northern Lights work is client work performed as Independent Engineer.  Deliverables
  are issued to a client and accepted, after which no budget remains to revise them.
- A closed engagement is a training record, not an open action list.  Findings
  recorded against a delivered deliverable are carried forward into the next
  engagement rather than reopened.
- Review depth governs what counts as a finding.  A bring-down review covers the Lease
  Agreements only, and counting every unlogged file as a gap against a bring-down
  overstates the position.
- Capacity is stated in MW-AC for wind facilities and in MW-DC for solar facilities.
  Both turbine capacity and capacity at the point of interconnection are cited where
  they differ.
- A figure is sourced from the instrument rather than from a file name, a text layer,
  or a narrative summary.  File names in client source material misstate dates,
  instrument types, and recording numbers.
- The project holds no repository, so nothing in it is reachable by path from Claude
  Code.  The method and the deliverables live in the Claude project and with the
  client.

## Terms used only in this project
Updated: 2026-12-28

- Independent Engineer, abbreviated IE: the engineer engaged to review a project on
  behalf of lenders or investors in support of a financial transaction.
- Site control: the set of agreements establishing that a project has obtained
  sufficient land and access for the facility as configured, comprising leases,
  purchase and sale agreements, options, assignments, notices of exercise, easements,
  and rights of way.
- Bring-down review: the abbreviated depth under this contract, covering the Lease
  Agreements that establish the operating site, with the ALTA, title and encumbrances,
  easements and rights of way, and public or private land columns left unpopulated.
- Full review: the complete depth, covering easements, rights of way, purchase options
  and agreements, lease options and agreements, and every other instrument
  establishing site control, with all workbook columns completed.
- Counterparty: the landowner, grantor, or granting agency on the other side of a site
  control instrument.  Client source documents are organized by counterparty folder.
- Gross acreage and net acreage: gross acreage is the figure in the legal description,
  and net acreage is the basis on which rent is calculated where a lease so provides.
  The two are equal only where an instrument fixes them as equal.
- ALTA: American Land Title Association, whose survey standard names the workbook's
  ALTA column.  ALTA survey review was out of scope on both completed engagements.
- Bracketed request: the convention for data the IE report requires that the source
  documents do not supply, written inline in the report rather than omitted or
  estimated.
