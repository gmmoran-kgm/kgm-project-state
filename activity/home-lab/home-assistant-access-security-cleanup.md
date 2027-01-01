---
project: Home Lab
effort: Home Assistant access and security cleanup
chats: [activity file audit and backfill]
updated: 2026-12-31
---

# Home Assistant access and security cleanup

Two pieces of work from one review: whether Claude connects to Home Assistant at
all, and the password and network security cleanup that the same review exposed.
The step lists are in the Security section and under the Claude and Home
Assistant item in `claude/HomeLab_ToDo.md`.  No password is recorded in any
project document.

## 2026-12-31, activity file audit and backfill

Work ran 24 November 2026 in one chat, "MCP and Claude with Home Assistant".
This section was written on 31 December 2026 from `claude/HomeLab_ToDo.md`, after
an audit found the effort had no activity file.

**Done.**

- Answered the question the chat opened with and recorded the answer as an item
  rather than as a plan: a connection between Claude and Home Assistant is
  possible through the built-in protocol server integration, and separately
  through a community server.
- Recorded the item at Low priority, flagged as risky, to be taken one step at a
  time and reviewed with Garrett before each step, and stopped at read-only
  unless he decides otherwise.  Garrett is hesitant to open Home Assistant to an
  AI, and that hesitancy is the governing constraint on the item.
- Recorded the prerequisites: a full Home Assistant backup first, and the network
  checks below finished before any remote access path is opened.
- Recorded the never-expose list, which is the part of this item worth keeping:
  the sump pump plug, because Home Assistant must never switch the pump; the Nest
  setpoints; the vehicle and wall connector controls; the locks; and anything
  else where a wrong action could cause damage or cost money.
- Recorded that approval stays on for every Home Assistant tool call, and that no
  tool is set to run without asking.
- Recorded how to disconnect quickly: remove the integration, revoke the token,
  and shut off the remote access path.
- Assessed the security posture from the state file.  Nothing appears exposed to
  the Internet; the inside of the network is weaker.  Flagged: universal plug and
  play on the mesh router, the storage device's remote connection service, the
  flat network, backups held on one device, and two-factor authentication not
  recorded anywhere.
- Established the password position.  Many logins reuse the same passwords, and
  the security list in the iPhone password manager showed 403 recommendations on
  24 November.
- Settled the approach with Garrett.  He keeps both password managers, the iPhone
  one and the Windows one, and keeps them in step by hand.  The iPhone manager is
  the master during the cleanup, with the port to the other one done afterward.
- Recorded the order of work, which is ordered by blast radius rather than by
  convenience: harden the Windows manager first with a new master passphrase and
  an authenticator app, then the compromised password flagged in the list, then
  mail, since mail can reset everything else, then the Apple account, then banks
  and brokerage, then the retailer and mesh router logins, then the accounts that
  control the house.
- Recorded the reason the Windows manager is hardened first: its customer vaults
  were stolen in the 2022 breach, so any password stored in it then is treated as
  possibly exposed.
- Confirmed and recorded the mesh router port forwarding check for the Proxmox
  host and the storage device: no port forwards.  Reported by Garrett on
  11 November and recorded on 15 December.

**Tried and not kept.**

- The automatic password fix feature, which Claude's first set of steps assumed
  had shipped.  It has not.  It was pulled from the current iOS release before
  launch and promised in a later update with no date, and it is absent from the
  version on Garrett's phone, checked on 24 November.  The plan was reordered to a
  manual pass first.  Claude acknowledged that it had given those steps without
  verifying the release status, which is the lesson from this chat.
- The community server that can edit automations, left out of scope unless
  Garrett decides otherwise after the official integration has run safely for a
  while.
- Network segmentation, left in the Ideas section pending the checks above.

**Where it stands.**

- Whether Claude is connected to Home Assistant at all is still an open question.
  The plan stops at read-only unless Garrett states otherwise, and nothing has
  been started.
- The password cleanup has not started.  It remains a High item.
- Four network checks are unstarted and three of them gate any remote access
  path: whether universal plug and play is on at the mesh router, whether the
  storage device's remote connection service is enabled, two-factor
  authentication on the Proxmox, Home Assistant, storage device, and mesh router
  logins, and whether the notification topic names are hard to guess.
- The remote access path for a Claude connection is undecided.  The Claude
  application connects from the Internet, so Home Assistant would need a public
  secure address, and a private mesh network alone does not serve that purpose.
  No port forwarding on the mesh router.
- The flat network stands.  Every device shares one subnet, so one compromised
  device can reach the storage device, Proxmox, and Home Assistant.
