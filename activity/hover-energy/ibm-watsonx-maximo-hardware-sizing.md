---
project: Hover Energy
effort: IBM watsonx and Maximo hardware sizing
chats: [bare-metal sizing and bill of materials]
updated: 2027-01-01
---

# IBM watsonx and Maximo hardware sizing

## 2027-01-01, bare-metal sizing and bill of materials

Scope, decided by Garrett and not to be reopened: this effort belongs under
`activity/hover-energy/`.

This is the only chat in the effort, so this section is its own.  The sizing
work itself was done in this chat on 23 November 2026, Mountain time.  This
section was written on 1 January 2027 UTC.

**Done.**

- Sized the hardware for one deployment: IBM watsonx in its Data and
  Orchestrate form, plus IBM Maximo Application Suite, on a single Red Hat
  OpenShift cluster.  The site has no existing SAN storage.  The starting point
  was IBM's own two sizing tables, pasted into the chat as an image: a hardware
  requirements summary of 23 nodes, 306.5 vCPU, 1,314 GiB, and 12,155 GB, and a
  GPU node requirement of 6 vCPU, 96 GB, 195 GB, and one of A100, H20, H100,
  H200, or 2 × L40S.

- Stated by Garrett in this chat: one OpenShift cluster for both products, and
  no existing SAN.  He asked Claude to make a reasonable assumption on the
  hypervisor question rather than answer it himself.

- Made five corrections to IBM's sizing tables before sizing anything.
  - Workload demand was confused with node capacity.  IBM's Maximo totals are
    pod requests (19.5 vCPU and 91 GiB for two 16 vCPU, 64 GiB workers; 13 vCPU
    and 55 GiB for a 32 vCPU, 128 GiB database server), while its watsonx totals
    are node capacity.  Provisioned to node capacity, the table needs 338 vCPU
    and 1,424 GiB, not 306.5 and 1,314.
  - The watsonx control plane was missing.  Only Maximo listed control plane
    nodes.  IBM Software Hub specifies three control plane nodes at 4 vCPU and
    16 GB each, which supports up to 24 workers.
  - ODF overhead was missing.  Internal mode ODF needs 30 logical CPU and
    72 GiB across three nodes before any workload, plus 6 CPU and 15 GiB per
    additional device set, and stores every block three times.
  - Maximo on two workers was fragile.  Its demand of 19.5 vCPU exceeds one
    16 vCPU worker, so losing either worker leaves its pods unable to
    reschedule.
  - The single database server, holding both database instances, was a single
    point of failure.

- Settled the configuration: bare-metal OpenShift with ODF internal storage on
  worker NVMe, no hypervisor.  Bare metal was Claude's assumption, made at
  Garrett's request; see "Where it stands."
  - 3 control plane nodes, 1U, one 16-core CPU, 128 GB, also running the
    infrastructure roles (router, monitoring, registry).  They replace IBM's
    three Maximo masters and supply the missing watsonx control plane.
  - 5 general workers, two 32-core sockets (128 logical CPUs) and 512 GB each.
    Three of them carry an additional two 7.68 TB NVMe drives each for ODF,
    giving about 46 TB raw and about 15 TB usable against a need of about
    4.4 TB.
  - 1 GPU worker, with two NVIDIA L40S as the baseline.
  - 2 utility servers running HAProxy and keepalived as the load balancer pair,
    one also serving as the install host.
  - 2 top-of-rack 25 GbE switches with a 100 GbE peer link, and 1 management
    switch at 1 GbE.
  - Totals: 11 servers, 20 rack units, and roughly 9.4 kW (9,350 W estimated
    maximum).
  - Db2 for Maximo runs inside the cluster on ODF, in place of IBM's separate
    database server.

- Checked the resulting worker utilization against demand of 356 CPU and
  1,367 GiB (watsonx 256 and 1,024; Maximo 32 and 128; Db2 32 and 128; ODF 36
  and 87), with 4 CPU and 22 GiB reserved per worker: about 57 percent CPU and
  56 percent RAM in normal operation, and about 72 percent CPU and 70 percent
  RAM with one worker down, under an 80 percent planning ceiling.

- Produced a bill of materials workbook with five sheets: BOM (20 line items
  with specification, rack units, and power), Cost summary, Cost inputs,
  Capacity, and Assumptions.  It exists in two copies.
  - A claude.ai Sheets artifact, "watsonx and Maximo OpenShift Hardware BOM,"
    at https://claude.ai/artifact/A4MWbMt92PNxHaQdqkWJoh.  It is private to
    Garrett unless he has shared it.
  - An Excel copy, `watsonx_Maximo_OpenShift_Hardware_BOM.xlsx`, delivered as a
    download in this chat.  It is a separate copy, so edits to one do not reach
    the other.
  - Neither copy is in a repository or on SharePoint.  Whether Garrett saved
    the Excel copy anywhere is not known.

- Cost figures, estimated 23 November 2026: roughly $835,905 before
  contingency and $961,291 after 15 percent contingency.  Software
  subscriptions over a three-year term are roughly $456,600, of which OpenShift
  bare-metal subscriptions are $451,800 for six worker nodes and are the
  largest single item; the other $4,800 is RHEL for the utility servers.  These
  are estimates built from November 2026 market data, not quoted prices, and
  IBM licensing terms were flagged as needing confirmation, because IBM watsonx
  and Maximo licenses may include OpenShift entitlements that remove most of
  the subscription line.  Do not reuse these figures as quotes.

**Tried and not kept.**

- A virtualized design on five hypervisor hosts plus a GPU host, built on the
  assumption of an existing virtualization platform.  Set aside because the
  site has none, and bare metal avoids hypervisor licensing, lets ODF use the
  NVMe drives directly, and puts the GPU in a worker without passthrough.  Its
  cost is three extra small servers for the control plane.
- Separate OpenShift clusters for watsonx and Maximo.  Set aside when Garrett
  stated one cluster, which also removes a second control plane.
- Two dedicated Maximo workers as in IBM's table.  Set aside because in a shared
  cluster Maximo pods reschedule onto any of the five workers.
- A conservative count of one vCPU per physical core.  Offered as an
  alternative that would roughly double the core count; not carried into the
  design.

**Where it stands.**

- Whether this sizing has been acted on, shelved, or is awaiting an IBM quote is
  unknown.  Garrett has not said.
- High availability, not decided.  The design carries Db2 on ODF as its
  baseline, which restarts Db2 on another worker within minutes with no data
  loss.  Db2 HADR is an option at about 32 CPU and 128 GiB more, which the
  cluster can absorb.  Db2 on ODF as the baseline was Claude's recommendation,
  not a stated choice.  No choice between the two has been stated.
- GPU, not decided.  Two L40S is the baseline; an H100 or H200 is the alternate
  for heavier inference.  No choice has been stated.
- Bare-metal OpenShift is an assumption Claude made at Garrett's request, not a
  decision he has stated.  It has not been revisited.
- Open for IBM or Red Hat to confirm, none confirmed:
  - whether IBM supports consolidating its 16 watsonx workers and 2 Maximo
    workers onto 5 large workers, including pod density per node;
  - whether IBM's 3,600 GB of shared storage is usable or raw capacity;
  - whether the 400 GB per worker in IBM's table is local disk only;
  - whether in-cluster Db2 fits the Maximo deployment plan;
  - what OpenShift entitlements come with the IBM licenses, and whether control
    plane nodes need subscriptions.  The workbook counts six subscriptions, not
    nine, on the assumption that they do not.
- Per-unit power figures in the workbook are planning estimates, to be replaced
  by vendor configurator figures.
- Site-level disaster recovery is out of scope.  No decision has been made on
  whether a second site is needed.
