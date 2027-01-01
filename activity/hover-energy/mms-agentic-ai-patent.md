---
project: Hover Energy
effort: MMS and agentic AI patent
chats: [nonprovisional draft v12.20 review and hold for counsel]
updated: 2027-01-01
---

# MMS and agentic AI patent

## 2027-01-01, nonprovisional draft v12.20 review and hold for counsel

**Done.**

- Created this file.  The effort had no activity file until now.  The "Agentic AI
  diagram review" chat of 18 December 2026 and, in part, the "Image-based project
  ideas" chat of 14 December 2026 both touched this effort and wrote no section,
  because the file did not exist.  They may add their own sections later.
- Recorded the filing chain.  The U.S. provisional was filed 30 May 2026 under Hover
  reference 899, provisional number 64/078,686.  It names Chris Griffin, Garrett
  Moran, and Samson Bienstock as inventors, and Hover Energy LLC as assignee.
  Garrett earlier said the number was still being checked against the filing
  receipt.  No confirmation was stated in this chat.
- Recorded the October 2026 decision that all current claims stay together in one
  nonprovisional filing, with any trimming decided later if needed.
- Recorded what the claims cover, at the architecture level only.  A deterministic
  MMS owns validation and dispatch.  An agentic AI layer sits above it and proposes
  actions.  The MMS answers each proposal through a disposition loop, and the agentic
  layer uses the result in later planning.  Local controllers keep fast control and
  protection.  The claim language itself is left to counsel and is not held here.
- Recorded two findings that bear on the patent, stated by Garrett from the
  18 December 2026 agentic AI diagram review.
  - The closed-loop learning in the claims outruns the software.  The agentic layer
    does not yet exist as software, so that learning describes where the
    architecture is headed and not current behavior.
  - A caution.  The retry and degradation philosophy of consumer software does not
    transfer to grid assets governed by IEEE 1547.

**Tried and not kept.**

- An eval harness over the controls scenario register, sketched on
  18 December 2026 and then judged mostly churn.  Do not propose it again.  No
  further reason was stated in this chat.
- One piece of that harness was judged to have immediate value and is recorded
  separately: converting closed scenario-register findings into permanent
  regression assertions in `check_integrity.py`.  Whether this has been done is not
  stated and is not recorded.  It is unconfirmed.

**Where it stands.**

- Nonprovisional draft v12.20 is with patent counsel.  Counsel is to direct next
  steps.  No other next step has been stated.
- Potential drafting updates identified in this chat were held at Garrett's
  instruction until counsel directs.  They are not recorded here.
- Open, not decided: whether the MMS logs a disposition record for each agentic
  recommendation, for auditability in FAT and SAT.  This came from the
  18 December 2026 review.  No choice has been stated.
- This file holds no claim text, counsel correspondence, or other material covered
  by privilege or by the Hover nondisclosure agreement, and later sections should
  hold none.
