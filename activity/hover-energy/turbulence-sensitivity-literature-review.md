---
project: Hover Energy
effort: Turbulence sensitivity literature review
chats: [small turbine turbulence sensitivity reading list and cross-reference]
updated: 2027-01-01
---

# Turbulence sensitivity literature review

## 2027-01-01, small turbine turbulence sensitivity reading list and cross-reference

This effort is separate from the HE4.5 technical library review.  That effort has
its own activity file at `activity/hover-energy/technical-library-review.md` and
its own repository.  The reading list built here is not yet part of the HE4.5
technical library register, and no paper in it has been entered in that register.
A later chat should not treat the two efforts as one.

This chat ran from 11 October 2026 to 1 January 2027 (UTC).  It is the only chat
in the effort so far.

**Done.**

- The question the review was built to answer: why small wind turbines, both
  vertical axis and horizontal axis, show greater sensitivity to turbulence, gusts,
  and changes in wind speed and wind direction than utility-scale machines, which
  carry more rotor inertia and absorb small perturbations without a loss of
  performance.
- Built an annotated reading list as a Claude Doc.  Each entry carries its link,
  its method, and a summary of its findings.  The first version held 75 entries in
  seven sections: A, size and scale evidence (rotor filtering, inertia, time
  constants); B, small HAWT field measurements of turbulence and power; C, small
  HAWT yaw, direction change, and gust response; D, VAWT performance in unsteady,
  gusty, and turbulent wind; E, VAWT in skewed, oblique, and multidirectional flow;
  F, urban wind resource, gust energy, and IEC 61400-2 adequacy; G, reviews,
  reports, and theses.  A closing section gives observations, gaps, and a
  suggested reading order.
- Cross-referenced the list against a competing literature review that Garrett
  supplied from a different AI tool, `Small_Wind_Turbine_Turbulence_Literature_Review.docx`.
  It held roughly 30 entries, and it stated that its own links and metadata had not
  been independently checked.
    - Overlap with the first version: its entry 02 matched A2 (small versus large
      H-Darrieus CFD), 03 matched G1 (KC, Whale, Urmee review), 05 matched D12
      (Wekesa Savonius study), and 16 matched D15 (VAWT gust configurations).  Its
      entry 24 was cited inside several first-version entries but not listed on its
      own.
    - Ranked high, as filling real gaps: 01 (small wind turbine effectiveness in
      the urban environment, 2018); 29 (NREL Small Wind Research Turbine test
      project, 2005); 07 (yaw modelling of a small turbine, 2002) with an NREL lead
      on tail fin yaw behavior (2023); 06 (turbulence intermittency and rotor loads
      of a small turbine, 2021); 12 to 15 (controlled-turbulence VAWT experiments);
      and 11 (VAWT operational parameters including turbulence intensity and
      Reynolds number, 2018).
    - Ranked medium, as utility-scale benchmarks and counterpoints: 27 and 28
      (NREL load sensitivity and turbulent inflow structures), 31 (shear and veer
      on a megawatt turbine), 08 and 09 (flexible-blade gust and yaw transients,
      dynamic yawing), 04 (turbulence characteristics for distributed wind), the
      NREL design load basis guidance for distributed wind (2024), and the 10 m
      H-type VAWT fatigue study (2024).
    - Ranked low: 10 (lidar gust detection), 25 (micro turbine review), 26 (small
      turbine wake), and 30 (mountain pass).
    - Two topics from that document were judged worth adding: dynamic stall and
      Reynolds number (its entries 17 to 23), and separating scale from
      installation environment, control strategy, and the response metric
      measured.
    - Its scaling argument said rotor angular acceleration scales as R^-2.  This
      chat flagged that statement as true but not the useful quantity, rather than
      as wrong.  The comparison it should rest on is the rotor speed time
      constant, tau = J omega / T, which scales linearly with radius under
      geometric scaling, and closer to R^0.5 when blade mass grows more slowly than
      geometric scaling, as real blades do.
- At Garrett's request, produced a second version of the list.  Each new paper's
  title, year, and link were checked against its publisher or repository page
  before it was added.  Version 2 holds 102 entries: 27 added entries, a new
  Section H on dynamic stall and Reynolds number, a scaling note at the head of
  Section A, a four-mechanism framework in the closing section (rotor inertia,
  blade aerodynamics, spatial averaging, installation environment), and a revised
  top-ten reading order.  Two entries from the competing review could not be
  matched to a real title or DOI, its 07 and its 04; they were replaced by verified
  papers on the same topics (C13 to C15 and F12).  Six lower-value entries were
  left out, and the gaps section of the document lists them.
- Where the document lives:
    - The Claude Doc "Small Wind Turbine Sensitivity to Turbulence, Gusts, and
      Direction Change: Annotated Reading List" at
      https://claude.ai/artifact/4SV4N1JyY5CRgZ7RBZB6W1 (also reached at
      https://claude.ai/code/artifact/1bda4d33-83af-41e7-9b2a-bd0039d14b16).  It is
      the document of truth and holds version 2.  Its heading reads ", v2"; the
      doc's own name in the artifact list does not.
    - Landscape Word and PDF exports, attached to this chat only:
      `Small_Wind_Turbine_Sensitivity_Reading_List.docx` and `.pdf` (version 1,
      75 entries, 10 pages), and
      `Small_Wind_Turbine_Sensitivity_Reading_List_v2.docx` and `.pdf` (version 2,
      102 entries, 15 pages).
    - None of these has been saved to SharePoint, to Garrett's computer, to a
      repository, or to the Work - Hover project documents.

**Tried and not kept.**

- The online export of the Claude Doc would not download for Garrett.  The cause
  was not diagnosed.  The working route was to export the doc's content as
  Markdown, convert it with pandoc to Word, set landscape pages and table column
  widths with python-docx, convert the Word file to PDF with LibreOffice, and attach
  both files directly to the chat.  Version 2 was built the same way.

**Where it stands.**

- Version 2 of the reading list is complete.
- No conclusion from this list feeds the HE4.5 design or the solver validation
  work.  Nothing from it has been adopted, and no decision has been made to adopt
  anything from it.  Entries this chat pointed to as relevant, recorded as
  pointers and not as decisions: F14 (Moore, Brownstein, Ross 2024, design load
  cases for a 10 m H-type VAWT), H2 (Le Fouest and Mulleners 2022, dynamic stall
  regimes and tip speed ratio choice), F3 (Emejeamara and Tomlin 2020, urban
  turbulence carried into a VAWT DMST model), and A18 (Battisti et al. 2018,
  measured inertia of commercial small turbines).
- Decision by Garrett, 1 January 2027 (UTC): the reading list is kept separate from
  the HE4.5 technical library register for now, and will be rolled into that
  register later.  No date or method for the roll-in has been set.
- Open question, not yet answered: a comment left in the Claude Doc asked whether a
  further pass should first retrieve the McIntosh, Babinsky, Bertenyi gust-tracking
  papers and the Wright and Wood small HAWT yaw measurements, or look for more
  direct small-versus-large comparisons.  No decision has been made.
