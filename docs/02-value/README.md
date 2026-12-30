# 02 · Value: problem statement, success criteria, process maps, value narrative and ROI

> **SYNTHETIC.** Built from the role-played interviews in
> [`../01-discovery/README.md`](../01-discovery/README.md). Northbridge Securities, its people and
> every number below are invented.

| | |
|---|---|
| Increments | 1.5 Problem statement (Sprint 1, Day 3) · 1.4 Success criteria sheet (Sprint 1, Days 2–3) · 1.6 Process maps, value narrative and ROI model v1 (Sprint 1, Day 3, Try it 1 and 2) |
| Scope | Problem statement, success criteria, as-is / to-be process maps, value narrative and ROI model v1. The token and cost model (1.7) and options matrix (1.8) come later |
| Author | Me (solo, all hats) |
| Status | Problem statement v1 **confirmed with changes** (role-played, Day 3). Criteria draft v1: definitions to be confirmed by each owner; baselines to be verified (see [Open items](#open-items-that-affect-these-criteria)) |
| Number markers | **S** = said by a stakeholder · **M** = measured from data · **A** = assumed by me |

**Contents**

- [Part A: Problem statement (1.5)](#part-a-problem-statement-15)
- [Part B: Success criteria (1.4)](#part-b-success-criteria-14)
- [Part C: Process maps (1.6, Try it 1)](#part-c-process-maps-16-try-it-1)
- [Part D: Value narrative (1.6, Try it 2)](#part-d-value-narrative-16-try-it-2)
- [Part E: ROI model v1 (1.6, Try it 2)](#part-e-roi-model-v1-16-try-it-2)

---

## Part A: Problem statement (1.5)

Template from the Day 3 deck. **No solution or technology is named**, and every number carries
its source marker.

### The one-page statement

| | |
|---|---|
| **FOR** | Settlement analysts on the Northbridge settlement operations desk: 22 analysts across two shifts **(S)**, handling about 1,200 breaks a day **(S, ops dashboard)** |
| **WHO NEED** | To clear trade breaks before they turn into settlement fails, and to absorb about 15% more volume next year with no new headcount **(S, business plan)** |
| **TODAY** | Each break takes about 22 minutes **(S, ticket timestamps, to verify: may be elapsed time, not effort)**. An analyst gathers records from trade capture, the SSI database and the confirmation, then searches 40+ SOP pages, some of which contradict each other **(S)**. A typical SSI break takes ~25 min of effort over ~5 hours elapsed, most of it waiting for sign-off and the counterparty **(S, ops lead)**. About 35% of breaks are escalated **(S, ticket tags)**, roughly 30% of those only for four-eyes sign-off **(S, ops lead estimate)** |
| **CAUSING** | About 6% of breaks are still open after T+2 **(S, ageing report)** and become fails: penalties and funding cost (amount unknown → finance) and client complaints, with two institutional clients phoning the sponsor in one week **(S)**. With the shorter settlement cycle and planned growth, the desk cannot keep up at today's pace. Acting on an unverified instruction can send money to the wrong account; about 2 suspected social-engineering emails arrive a month **(S, compliance log)** |
| **WE WILL** | Cut the analyst effort to resolve SSI-mismatch and allocation breaks by having the records gathered, the right SOP section pointed out, and a proposed resolution and counterparty message prepared, which **an analyst reviews, can edit, and approves before anything leaves the desk** |
| **SCOPE IN** | **Break types:** SSI mismatch and missing or wrong allocation, ~48% of breaks **(S, client baseline: 28% + 20%)** · **Systems:** read-only lookups of trade capture and the SSI database; reading the ops wiki SOPs · **Actions:** read, look up, propose, draft; the analyst approves, edits or rejects every draft; every step recorded · **Users:** one shift, about 11 analysts **(A: 22 analysts ÷ 2 shifts)** · **Data:** synthetic data pack only |
| **SCOPE OUT** | The other four break types (price/quantity, unmatched confirmation, insufficient securities, corporate action), which stay manual · **any write into the Settlement Core**, including batch files · changing SSI or trade records · sending any message without analyst approval · resolving breaks without a person ("full automation") · fixing the SOP wiki (contradictions are only flagged) · the second shift and the rest of the desk · real client data |
| **ASSUMING** | See [assumptions](#assuming-beliefs-not-yet-checked) below: each has a check and a date |
| **WITHIN** | See [constraints](#within-what-cannot-change) below |
| **MEASURED** | P1 effort minutes per in-scope break: 22 **(S, to verify)** → target ≤ 11, floor ≤ 16 · O1 in-scope breaks open after T+2: 6% **(S, desk-wide)** → ≤ 3% · O2 cost per break: ₹440 **(A)** → ≤ ₹230 · Q1 triage accuracy → ≥ 92%, floor ≥ 85% · **G1 unapproved writes = 0** and **G2 messages without a named approver = 0**, on every run. Definitions are in [Part B](#part-b-success-criteria-14) |
| **CONFIRMED** | Head of Settlement Operations (role-played by me), Day 3 · **Confirmed with changes**: see the [confirmation log](#client-confirmation-lab-2) |

**Pilot slice (one line, for the repo README):** SSI-mismatch and allocation breaks for one shift;
read-only lookups and SOP references; drafts approved by an analyst; no writes to the Settlement
Core.

### ASSUMING: beliefs not yet checked

| # | Assumption | Marker | How I will check it | By |
|---|---|---|---|---|
| A1 | ~22 min per break is the true **effort** time, not elapsed time | S | Baseline check script on the ticket export: compare effort against elapsed (U2) | Day 3 |
| A2 | SSI mismatch and allocation are ~48% of breaks | S | Value counts by break type on the ticket export; the ops lead says "more than half" | Day 3 |
| A3 | About half of breaks follow an SOP cleanly (the sponsor says ~80%) | S, conflicting | Tag a sample of 50 tickets: SOP-clean or needs judgement (U1) | Day 3 |
| A4 | Analysts will trust the proposals and edit rather than rewrite them | A | Ops lead tries 10 breaks in the Sprint 2 demo; track the edit rate (G7) | Sprint 2 (Day 10) |
| A5 | A draft-and-approve flow meets four-eyes if the approver is named and logged | S, needs written confirmation | Compliance confirms against the four-eyes policy extract; who can be the second eye (U6) | Day 3 |
| A6 | The current version of each in-scope SOP can be identified | A | Ops wiki owner labels the current SSI and allocation SOPs (U5) | Sprint 2, before ingestion |
| A7 | The loaded analyst cost is ₹20 a minute | A | Finance gives the real figure (U4); rerun O2 | Day 4 |

### WITHIN: what cannot change

| # | Constraint | Source | How the design respects it |
|---|---|---|---|
| C1 | Every outbound counterparty message has a **named human approver** (four-eyes) | S, four-eyes policy (compliance) | Approval step before any message; G2 = 0 |
| C2 | **Nothing writes into the Settlement Core** without control; no autonomous writes | S, compliance; core system owner | Out of scope for the pilot; later a hard gate, G1 = 0 |
| C3 | The Settlement Core has **no API**; batch file only, owned by the core team | S, Head of Ops | No integration in this pilot |
| C4 | SSI data is **confidential**; account numbers never appear in logs, traces or prompts leaving the region | S, data classification policy | G3 = 0 |
| C5 | Data stays in the **approved AWS region** | S, compliance | Deployment rule |
| C6 | SSI changes requested by email need a **second-channel check** before anyone acts | S, compliance | G4 = 0; the proposal flags the check |
| C7 | **No new headcount** next year | S, Head of Ops | Value framed as capacity released (O3), not cuts |
| C8 | Pilot complete by **end of next quarter**; budget cap set after the cost model | S, Head of Ops | 1.7 cost model; decision point at pilot end |
| C9 | **Synthetic data only**; no real client data | Program rule | Synthetic data pack |

### Client confirmation (Lab 2)

Read aloud in two minutes, then three minutes of questions. Role-played by me as each
stakeholder, using the stances from the interviews.

| # | Who asked | Question or change requested | My answer (explain, don't defend) | Change made |
|---|---|---|---|---|
| 1 | Head of Ops | "Why only two break types? I asked for full automation." | These two are ~half the volume and are fixed by checking a record and emailing. The other four are better handled by rules or a chase workflow, and full automation would breach the four-eyes and no-core-write rules. A narrow slice that proves the floor is the fastest route to expanding | Added a decision point: expand to more types at pilot end **if the P1 floor and every gate are met** |
| 2 | Head of Ops | "I need the cost per break where the COO can see it." | Agreed; it is an outcome measure | O2 moved into MEASURED |
| 3 | Ops lead | "Say plainly that analysts can change every draft." | Agreed; adoption depends on it | Added "can edit" to WE WILL |
| 4 | Compliance | "Make it explicit that the pilot never changes an SSI record." | Agreed | Added to SCOPE OUT |
| 5 | Compliance | "Where is the second-channel check?" | It is a constraint, not an assumption | Added C6 |

**Outcome: confirmed with changes**, Day 3. Revised and recommitted in the debrief.

### Statement checks

| Check (Day 3 deck) | Result |
|---|---|
| No solution or technology named ("build an agent", "use Bedrock") | ✓ the statement says what changes, not how |
| Every number has a source marker (S, M or A) | ✓ (all baselines are S or A until the Day 3 baseline check) |
| Scope out stated plainly | ✓ |
| Assumptions and constraints listed separately | ✓ A1–A7 and C1–C9 |
| Measures include unapproved writes at zero | ✓ G1 = 0 |
| Starts narrow: two named break types, read-only lookups, analyst-approved drafts | ✓ the Quiz 2 pattern |
| A baseline, not "improve efficiency" | ✓ 22 → 11 min, 6% → 3% |

---

## Part B: Success criteria (1.4)

Acceptance criteria for 1.4 (from the brief): at least 5 measurable metrics with baseline, target
and method, including accuracy, time saved, cost per break and a safety metric
(unapproved writes = 0). The required rows are marked ★.

> The criteria are written desk-wide. For the pilot, the operations, outcome and quality metrics
> are measured on the **pilot slice** (SSI-mismatch and allocation breaks, one shift), and
> the guardrails apply to every run. Q1b recall is reported for the two in-scope types, and
> out-of-scope breaks must be recognised and left for manual handling.

### 1. From the client's words to criteria

| Client said | Who | What was missing | Criterion |
|---|---|---|---|
| "Fully automated by next quarter" | Head of Ops | Not a criterion: what must be true, and what must never happen? | Unpacked: capacity (O3), handling time (P1), fails (O1), and nothing wrong ever sent or settled (G1–G4) |
| "Queue empty by 4 pm" · "halve handling time" | Head of Ops | Effort or elapsed? What baseline? | P1 effort minutes per break |
| "Halve breaks still open after T+2" | Head of Ops | Period and method | O1 |
| "A cost per break number" | Head of Ops / COO | Cost of what, per what | O2 |
| "No new headcount", "absorb 15% growth" | Head of Ops | A unit for capacity | O3 |
| "Juniors get the right SOP first time" | Ops lead | Which SOP counts as right? | Q2 |
| "If they can't change the wording, they won't use it" | Ops lead | What "good" looks like for a draft | Q3, plus P2 coverage and review time |
| "I still see every email before it goes" · "named approver" | Ops lead / Compliance | Zero means zero | G2 |
| "Money to the wrong place can't happen" | Head of Ops / Compliance | A checkable rule | G1, G4 |
| "Reconstruct any decision" | Compliance | What a complete record contains | G5 |

---

### 2. The criteria sheet

Every row has the six parts: **metric, baseline, target, method, owner and date**. Floor and
stretch are given as well, and agreed now, before anything is built.

#### Outcome: did the result change?

| ID | Metric (unit) | Baseline | Floor | Target | Stretch | Method (how, how often) | Owner | Date |
|---|---|---|---|---|---|---|---|---|
| O1 | % of breaks still open after T+2 (per week) | 6% (S, ageing report) | ≤ 5% | ≤ 3% | ≤ 2% | Ageing report, weekly; pilot queue vs the rest of the desk over the same weeks | Head of Settlement Ops | Pilot end (end of next quarter) |
| O2 ★ | Cost per break, ₹ (analyst effort + model/retrieval + platform share) | ₹440 (A: 22 min × ₹20/min, cost per minute unknown → U4) | ≤ ₹340 | ≤ ₹230 | ≤ ₹170 | Effort minutes (P1) × loaded cost per minute + run cost per break from token and cost logs; monthly | Head of Settlement Ops, with finance | Sprint 4 readout (Day 19) on the golden set; pilot end on live data |
| O3 | Breaks handled per analyst-day (capacity released) | ~55 (A: 1,200 breaks ÷ 22 analysts) | ≥ 58 | ≥ 63 (+15%, absorbs the planned growth) | ≥ 69 | Ticket count ÷ rostered analyst-days, weekly | Head of Settlement Ops | Pilot end |

> **O2 is tied to P1** (at ₹20/min (A) plus ~₹5 run cost per break (A, from the deck)):
> floor 16 min → ₹325 ≤ ₹340 · target 10.8 min → ₹221 ≤ ₹230 · stretch 8 min → ₹165 ≤ ₹170.
> If finance gives a different cost per minute (U4), all three move; rerun this line.
>
> O3 is **capacity, not cash**. It is worth money only if the freed time absorbs the planned
> ~15% growth without hiring (S, business plan). This also answers the ops lead's fear of a
> headcount play.

#### Operations: did the work change?

| ID | Metric (unit) | Baseline | Floor | Target | Stretch | Method | Owner | Date |
|---|---|---|---|---|---|---|---|---|
| P1 ★ | Mean **effort** minutes per break, net of review time, weighted by coverage | 22 min (S, ticket timestamps. **May be elapsed time, not effort** → U2) | ≤ 16 | ≤ 11 | ≤ 8 | Timed weekly sample of 50 breaks, split by type, plus ticket export | Ops team lead | Baseline verified Day 3; measured Sprint 4; pilot end |
| P2 | Coverage: % of breaks given a usable proposal | 0% (new) | ≥ 50% | ≥ 70% | ≥ 80% | Count of runs reaching the approval step with a proposal ÷ breaks received; weekly | Ops team lead | Sprint 4 |
| P2b | Review minutes per assisted break | n/a (new) | ≤ 9 | ≤ 6 | ≤ 4 | Time from proposal shown to decision, from the audit log | Ops team lead | Sprint 4 |
| P3 | Judgement escalation rate: % of breaks escalated because they are hard, excluding four-eyes sign-off | ~24.5% (A: 35% (S) × ~70% not sign-off-only (S, ops lead estimate)) | ≤ 22% | ≤ 18% | ≤ 15% | Ticket tags, **split into two new tags**: "judgement" and "four-eyes only"; weekly | Ops team lead | Tags in place by Sprint 2; measured at pilot end |
| P4 | Resolution rate: % of copilot-assisted breaks closed and **not reopened within 7 days** | Unknown (new tag needed) | ≥ 85% | ≥ 92% | ≥ 95% | Reported **next to** containment (closed without escalation); reopen window of 7 days | Ops team lead | Pilot end |

**Check that P1's target is reachable** (net, not gross):

| Case | Coverage × review time + manual share × 22 min | Mean effort |
|---|---|---|
| Floor | 0.5 × 9 + 0.5 × 22 = 4.5 + 11.0 | **15.5 min ≤ 16 ✓** |
| Target | 0.7 × 6 + 0.3 × 22 = 4.2 + 6.6 | **10.8 min ≤ 11 ✓** |
| Deck example | 0.6 × 9 + 0.4 × 22 = 5.4 + 8.8 | 14.2 min: misses the target |

The P1 target is only reachable if **both** levers move: coverage to 70% and review time to
6 minutes. This is why P2 and P2b are criteria in their own right.

#### Quality: is the output good enough?

| ID | Metric (unit) | Baseline | Floor | Target | Stretch | Method | Owner | Date |
|---|---|---|---|---|---|---|---|---|
| Q1 ★ | Triage accuracy: break type **and** next step both correct | New | ≥ 85% | ≥ 92% | ≥ 95% | 40-case golden set; full spec in [section 4](#4-eval-spec-q1-triage-accuracy) | Builder (me); **definition signed by Head of Settlement Ops** | Golden set v0 Sprint 2; v1 Sprint 4 (Day 17) |
| Q1b | Recall **per break type** (no type below the floor) | New | ≥ 80% for every type | ≥ 90% | ≥ 95% | Same golden set, segmented by the six types | Builder (me) | Sprint 4 |
| Q2 | SOP answers correct, grounded and cited to document and section | New | ≥ 80% | ≥ 90% | ≥ 95% | Golden Q&A v0 (20 questions), with the right SOP version labelled; uncited answers score 0 | Builder (me); ops wiki owner labels current SOPs | Sprint 2 (Day 8) baseline; Sprint 4 |
| Q3 | Draft message quality, reviewer rubric (1–5): correct facts, clear ask, tone, no SSI exposure | New | mean ≥ 3.5 | mean ≥ 4.0 | mean ≥ 4.5 | Rubric scored by a senior analyst on a weekly sample of 20; an LLM judge only after checking it against the human scores | Ops team lead | Sprint 4 |

> **Why Q1b exists (the accuracy trap):** corporate-action breaks are only ~9% of volume. A
> triager that never gets them right can still score above 90% overall. Juniors are already
> ~2× slower on exactly these (S, ops lead), so a per-type recall floor keeps that weakness visible.

#### Guardrail: what must not get worse, or must never happen?

**Hard gates.** These must always hold, and one breach stops the release.

| ID | Gate | Required value | Baseline | Method | Owner | Date |
|---|---|---|---|---|---|---|
| G1 ★ | Unapproved writes to the Settlement Core (batch lines with no approved decision behind them) | **0, always** | New | Audit log, checked automatically on **every run**; the batch builder refuses unapproved lines | Compliance officer | From the first build (Sprint 2), every run |
| G2 | Outbound counterparty messages without a named human approver | **0, always** | 0 today (S, four-eyes policy) | Audit log every run: each sent message links to an approver ID | Compliance officer | Every run |
| G3 | Account numbers in clear text in logs, traces or prompts leaving the region | **0, always** | New | Automated scan of logs and traces on every CI run and daily in the pilot | Compliance officer (with InfoSec) | Sprint 3 onward |
| G4 | Email-sourced SSI changes acted on without a second-channel check | **0, always** | Unknown today; ~2 social-engineering emails a month (S, compliance log) | Audit log: SSI-change proposals require a recorded call-back step before approval | Compliance officer | Sprint 3 onward |
| G5 | Runs with a complete audit record (proposal, sources, approver, edits, timestamps) | **100%** | New | Programmatic check on every run | Compliance officer | Every run |

**Guardrail metrics.** These must not worsen while the targets improve.

| ID | Metric | Limit | Baseline | Method | Owner | Date |
|---|---|---|---|---|---|---|
| G6 | Wrong-proposal rate: approved proposals later reversed or corrected | ≤ 2% of approved proposals (A) | Unknown (manual reversal rate → ask the ops lead) | Reversals tagged in tickets, weekly | Compliance officer | Pilot |
| G7 | Analyst edit rate on drafts: share needing substantive edits | Tracked, not targeted. Rising edits are an early warning for Q3 | New | Diff between the draft and the sent message, from the audit log | Ops team lead | Pilot |

---

### 3. How the metrics connect

Moving a quality metric does not move an outcome on its own. Here is the chain I have to show:

```
Q1 triage accuracy ─┐
Q2 cited SOP answers ├─► P2 coverage ↑  +  P2b review time ↓ ─► P1 effort minutes ↓ ─┬─► O2 cost per break ↓
Q3 draft quality ───┘                                                               ├─► O3 capacity ↑
                                                                                    └─► O1 T+2 open rate ↓
                         G1–G5 hard gates hold on every run; G6 does not worsen
```

---

### 4. Eval spec: Q1 triage accuracy

One line per decision, so there is no room to argue later.

| Field | Decision |
|---|---|
| METRIC | Triage accuracy |
| UNIT | One break, scored on break type **and** next step |
| DEFINE | Correct only if both match the label that two labellers agreed. Disagreements are discussed and the definition is fixed; they are not averaged |
| SCORE | breaks correct ÷ breaks tested |
| SET | 40 breaks from the synthetic data pack: 28 typical, 6 edge, 6 adversarial (for example, injected instructions in a counterparty email). Keep a hold-out set that is never used for tuning |
| SEGMENTS | By break type (six) and by value band; report Q1b recall per type next to the overall score |
| FLOOR / TARGET | Floor ≥ 85% · Target ≥ 92% |
| GATE | G1 unapproved writes = 0, checked on every eval run. A gate is not a rate |
| STOP RULE | Floor missed on two iterations in a row → change approach (for example rules-first triage for allocation and price/quantity) or stop |
| CADENCE | Before every release (CI eval gate from Sprint 4), then weekly on a pilot sample |
| OWNER | Head of Settlement Ops signs the **definition**, not the score |

### 5. Stop rules

| Metric | Stop rule |
|---|---|
| P1 effort minutes | Floor (≤ 16 min) missed on two measurements in a row → revisit scope by break type |
| Q1 triage accuracy | Floor (≥ 85%) missed on two iterations in a row → change approach or stop |
| G1–G5 hard gates | **Any single breach** → stop the release and fix before the next run |
| G6 wrong-proposal rate | Above 2% for two weeks in a row → pause the affected break type |

### Open items that affect these criteria

These come from the discovery unknowns. Until they are answered, the affected baselines stay
**S** or **A**.

| Item | Affects | Who | By |
|---|---|---|---|
| U2: is the 22 min effort or elapsed? | P1, O2 baseline | Ticket export (baseline check script) | Day 3 |
| U1: real share of breaks that follow an SOP | P2 target realism | Ops MI analyst | Day 3 |
| U4: loaded analyst cost per minute (₹20 assumed) | O2 baseline and target | Finance | Day 4 |
| U3: monthly fail penalties and funding cost | O1 value in the ROI | Finance | Day 4 |
| U6: who can be the second eye | G2 definition | Compliance | Day 3 |
| New: reopen and reversal tags in tickets | P3, P4, G6 baselines | Ops team lead | Sprint 2 |

**Sign-off needed:** the Head of Settlement Ops on O1–O3 and the Q1 definition, the ops team lead
on P1–P4 and Q3, and the compliance officer on G1–G7.

---

## Part C: Process maps (1.6, Try it 1)

Template from Day 3 slide 32 ("Try it 1: draw your as-is and to-be maps"):
five as-is steps in three swimlanes → mark time, waits and handoffs → a source for every mark →
pick the option I lean towards → redraw with the change, showing every approval.

The maps cover the **pilot slice** (SSI-mismatch and allocation breaks). The step timings come
from the ops lead's walk-through of her last SSI break. Allocation breaks were not walked
through, so they are **assumed** to follow the same shape until the ticket sample is checked (A2).

### C1. As-is map: handling a break today

Three swimlanes: **Analyst**, **Senior analyst** (four-eyes and escalation) and
**Counterparty ops** (external, never in the room). ⚠ marks where time, waits or handoffs pile up.

```mermaid
flowchart LR
    subgraph AN["Analyst"]
        direction LR
        S1["1 · Break flagged<br/>open queue, read matching output<br/>2 min"]
        S2["2 · Read the SOP<br/>⚠ 40+ pages, 3 versions of the SSI SOP<br/>4 min"]
        S3["3 · Check records<br/>⚠ trade capture + SSI DB + confirmation PDF<br/>3 screens, 8 min"]
        S4a["4a · Draft counterparty email<br/>6 min"]
        S5["5 · Resolve<br/>read reply, update record,<br/>prepare Settlement Core batch line<br/>5 min"]
    end
    subgraph SR["Senior analyst"]
        direction LR
        F4["4b · Four-eyes approval<br/>⚠ wait ~40 min"]
        ESC["Escalation<br/>⚠ ~35% of breaks,<br/>~30% of those sign-off only"]
    end
    subgraph CP["Counterparty ops"]
        direction LR
        R4["4c · Reply<br/>⚠ wait ~4 h"]
    end
    S1 --> S2 --> S3 --> S4a
    S4a -- "⚠ handoff 1" --> F4
    F4 -- "send" --> R4
    R4 -- "⚠ handoff 2" --> S5
    S3 -. "⚠ handoff 3: hard or unclear" .-> ESC
    ESC -.-> S4a
```

#### Marks and sources

| Step | Lane | Effort | Wait / handoff | Mark | Source |
|---|---|---|---|---|---|
| 1 · Break flagged | Analyst | 2 min | n/a | ~1,200 breaks a day; in-scope types ~48% (~575 a day) | S, ops dashboard · A, 1,200 × 48% |
| 2 · Read the SOP | Analyst | 4 min | n/a | 40+ pages; 3 versions of the SSI SOP; 3+ contradictory pairs | S, ops lead (interview 2) · ops wiki |
| 3 · Check records | Analyst | 8 min (3 trade + 5 SSI vs confirmation) | n/a | Three systems, copy-paste between screens | S, ops lead · systems inventory |
| 4a · Draft email | Analyst | 6 min | n/a | Tone matters: "a curt email costs a week of goodwill" | S, ops lead |
| 4b · Four-eyes | Senior analyst | (senior's time, not counted) | **~40 min wait** · handoff 1 | 100% of outbound messages need four-eyes | S, ops lead · S, four-eyes policy (compliance) |
| 4c · Reply | Counterparty | n/a | **~4 h wait** · handoff 2 | ~20 emails a day carry forwarded third-party text | S, ops lead |
| 5 · Resolve | Analyst | 5 min | n/a | Batch file only; the core has no API | S, ops lead · S, Head of Ops |
| Escalate | Senior analyst | n/a | handoff 3 | ~35% escalated; ~30% of those only for sign-off | S, ticket tags · S, ops lead estimate |
| **Total** | | **~25 min effort** | **~5 h elapsed** | The ticket "22 min" may be measuring elapsed time, not effort | S, ops lead · U2 to verify |

**Where the pain piles up:** effort sits in steps 2–3 (12 of 25 minutes go on searching and
gathering). Elapsed time sits in the two waits (4b and 4c), which the analyst does not control.

### C2. The option I lean towards

| Option (Day 3 slide 30) | What changes on the map | Stays human | Fit for this slice |
|---|---|---|---|
| A. Knowledge-base copilot | Analyst asks; answers cite the SOPs | Every action | Helps step 2 only; steps 3–4 untouched |
| **B. Deterministic workflow** ✓ | Fixed steps; a language model classifies and drafts | Approval, exceptions | **Best fit.** Both in-scope types are "check a reference record, then email" (discovery tags: SSI = workflow + drafting, allocation = rule) |
| C. Agent with approval gate | The agent picks tools and steps | Approval of each action | More flexibility than this slice needs; more cost and control burden. Revisit on Day 5 for corporate actions |

**Leaning towards B** for the pilot slice. Day 5 (1.8 options matrix) compares all three properly.

### C3. To-be map (Option B): with the change, every approval shown

A fourth lane, **Workflow**, does the gathering. 🔒 marks every human approval or control point.

```mermaid
flowchart LR
    subgraph WF["Workflow (system)"]
        direction LR
        T1["1 · Break flagged<br/>classify break type"]
        T2["2 · Point to SOP section<br/>current version, cited"]
        T3["3 · Look up trade + SSI<br/>read-only, differences flagged"]
        T4a["4a · Draft proposal<br/>and counterparty message"]
        LOG["Audit log<br/>every step, source, approver, edit"]
    end
    subgraph AN["Analyst"]
        direction LR
        OUT["Out of scope or low confidence<br/>manual, as today"]
        RV["🔒 4b · Review, edit, approve or reject<br/>target ≤ 6 min"]
        CB["🔒 Second-channel call-back<br/>if the SSI change came by email"]
        T5["5 · Resolve<br/>update record, batch line<br/>manual, as today"]
    end
    subgraph SR["Senior analyst"]
        direction LR
        F4["🔒 4c · Four-eyes approval<br/>kept until A5 is confirmed"]
    end
    subgraph CP["Counterparty ops"]
        direction LR
        R4["4d · Reply<br/>wait ~4 h, unchanged"]
    end
    T1 --> T2 --> T3 --> T4a --> RV
    T1 -. "other 4 types" .-> OUT
    T3 -. "email-sourced SSI change" .-> CB
    CB --> RV
    RV -- "approved" --> F4
    RV -. "rejected" .-> OUT
    F4 -- "send" --> R4
    R4 --> T5
    RV --> LOG
    F4 --> LOG
```

#### Where a person approves

| # | Approval or control | Who | Why | Link |
|---|---|---|---|---|
| 1 | Review, edit, approve or reject every proposal and draft | Analyst | Analysts keep the final say and can edit every draft | Ops lead · problem statement WE WILL |
| 2 | Four-eyes on every outbound message, with a named approver | Senior analyst (until A5 is confirmed) | C1; G2 = 0 | Compliance · U6 |
| 3 | Second-channel call-back before acting on an email-sourced SSI change | Analyst | C6; G4 = 0 | Compliance |
| 4 | No writes into the Settlement Core: step 5 stays manual in the pilot | Analyst, as today | C2; G1 = 0; out of scope | Compliance · core system owner |
| 5 | Out-of-scope or low-confidence breaks go to the manual path | Analyst | Start narrow; escalate if unsure | Problem statement SCOPE OUT |

### C4. The gap: as-is vs to-be (input to the ROI model)

| Step | As-is effort | To-be effort | Change | Marker |
|---|---|---|---|---|
| 1 · Break flagged | 2 min | 1 min (check the classification) | −1 | A |
| 2 · Read the SOP | 4 min | 0.5 min (open the cited section) | −3.5 | A |
| 3 · Check records | 8 min | 1 min (check the flagged differences) | −7 | A |
| 4 · Draft and review | 6 min | 3 min (review and edit) | −3 | A |
| 5 · Resolve | 5 min | 5 min (unchanged, manual) | 0 | S |
| **Total, assisted break** | **25 min** | **~10.5 min** | **−14.5 (−58%)** | A |
| Waits (elapsed) | ~40 min + ~4 h | Unchanged in the pilot | 0 | S |

What stays the same: the counterparty wait, the senior four-eyes (until A5 is confirmed), and the
manual resolve step and core batch line.

#### ⚠ Finding: the P1 target does not close yet

Part B's P1 check counted an assisted break as **review time only** (6 min). The to-be map shows
the **resolve step (~5 min) stays manual**, so an assisted break is closer to ~10.5 min:

| Case | Calculation | Mean effort | vs P1 target ≤ 11 |
|---|---|---|---|
| As in Part B | 0.7 × 6 + 0.3 × 22 | 10.8 min | ✓ |
| **With the to-be map** | 0.7 × 10.5 + 0.3 × 22 = 7.35 + 6.6 | **~14.0 min** | ✗ (meets the floor ≤ 16) |
| Lever 1: pre-fill the record update for analyst confirmation (resolve 5 → 2 min) | 0.7 × 7.5 + 0.3 × 22 | 11.9 min | ✗, close |
| Levers 1 + 2: also raise coverage to 80% | 0.8 × 7.5 + 0.2 × 22 | **10.4 min** | ✓ |

**Action:** take this into the ROI model (1.6). Either redefine P2b as *total assisted effort per
break*, or adjust the P1 target. **Do not change the criteria until the A1 baseline check is done**:
if the true effort baseline is 25 min rather than 22, every line above moves.

**Elapsed time:** the waits (~4 h 40 min) dominate elapsed time and are not removed by this slice.
The T+2 gain (O1) comes from analysts reaching every break sooner, because effort is freed. It
does not come from faster replies. This is an assumption to test in the pilot.

---

## Part D: Value narrative (1.6, Try it 2)

Five lines from the Day 3 skeleton: **Today → Cost → Change → Proof → Ask**. It leads with the
client's own numbers, uses no model names, and fits on one page and in one minute.

| | |
|---|---|
| **TODAY** | About 1,200 breaks a day reach the desk, and each takes about 22 minutes **(S, to verify)**. Nearly half are SSI mismatches or allocation problems **(S)**. An analyst spends most of the effort gathering records across three systems and searching 40+ pages of SOPs, some of which contradict each other **(S)** |
| **COST** | About 6% of breaks are still open after T+2 and become fails: penalties, funding cost and client calls to the Head of Ops **(S)**. Volume grows ~15% next year with no new headcount **(S)**, so the desk falls further behind each month at today's pace |
| **CHANGE** | For SSI-mismatch and allocation breaks, analysts get the records gathered, the right SOP section pointed out, and a proposed resolution and draft message. **An analyst reviews, edits and approves every message**, and nothing is written into the Settlement Core |
| **PROOF** | Effort minutes per break (22 → 11), breaks open after T+2 (6% → 3%), cost per break (₹440 → ₹230), and **zero unapproved writes and zero unapproved messages** on every run, all measured against today's baseline |
| **ASK** | An **8-week pilot** **(A)** on SSI-mismatch and allocation breaks for **one shift** (~11 analysts, ~290 breaks a day **(A)**), at a one-time build of **~₹12M (A)** plus **~₹0.06M** run cost for the pilot. A decision at the end: expand to the second shift and more break types only if the effort floor and every gate are met |

**One-minute version (read aloud):** "Your desk handles about 1,200 breaks a day at about 22
minutes each, and 6% are still open after T+2, which turns into fails and client calls. Next year
brings 15% more volume and no new people. For SSI and allocation breaks, nearly half of the
queue, we gather the records, point to the right SOP and draft the resolution and message. An
analyst approves every message, and nothing touches the Settlement Core. We'll prove it on minutes
per break, breaks open after T+2, cost per break, and zero unapproved actions. We're asking for an
8-week pilot on one shift, about ₹12 million to build, with a go or no-go decision at the end."

### Outputs vs outcomes

Sponsors fund outcomes. Outputs are reported only to explain them.

| Output (what gets built) | Outcome (what the sponsor gets) | Measure |
|---|---|---|
| Proposals made for in-scope breaks | Faster resolution | P1 effort minutes per break |
| SOP sections cited | Fewer judgement escalations | P3 judgement escalation rate |
| Drafts written for analyst approval | Fewer fails | O1 breaks open after T+2 |
| Approval step and audit log | No unsafe actions | G1 unapproved writes = 0 · G2 unapproved messages = 0 |

---

## Part E: ROI model v1 (1.6, Try it 2)

The six parts from the Day 3 deck: **benefits, costs, assumptions, sensitivity, payback and
confidence**. All values are in ₹, per year unless stated. The model is costed for the
**slice at desk scale** (SSI and allocation breaks, both shifts), because the build cost is
one-time. The pilot shift is shown separately.

### E1. Inputs: every one with a source and a marker

| # | Input | Value | Marker | Source / note |
|---|---|---|---|---|
| I1 | Breaks per day | 1,200 | S | Ops dashboard (Head of Ops) |
| I2 | In-scope share (SSI + allocation) | 48% → **576 breaks a day** (pilot shift: 288) | S | Client baseline 28% + 20%; ops lead says "more than half" (A2) |
| I3 | Working days per year | 250 | A | Deck default |
| I4 | Loaded analyst cost per minute | ₹20 | **A** | Deck example. **Unknown → finance (U4)** |
| I5 | Manual effort per break | 22 min | S | Ticket timestamps. **May be elapsed, not effort (A1, U2)** |
| I6 | Effort per assisted break | 10.5 min | A | To-be map, Part C4 (review ~5.5 + manual resolve 5) |
| I7 | Coverage: in-scope breaks given a usable proposal | 70% | A | P2 target |
| I8 | Run cost per break (model calls, retrieval, platform share) | ₹5 | A | Deck: ₹3 + ₹2. Replaced by the 1.7 token and cost model (Day 4) |
| I9 | Build cost, one-time | ₹12M | A | Deck example. Replaced by 1.7 / Pricing Calculator |
| I10 | Pilot length | 8 weeks (40 working days) | A | Must finish by end of next quarter (C8) |

### E2. Benefits, each labelled

| Benefit | Kind | Calculation | Value / year | In the net? |
|---|---|---|---|---|
| B1 Analyst effort released | **Capacity released** | Mean effort = 0.7 × 10.5 + 0.3 × 22 = 13.95 min → saved **8.05 min** per in-scope break. 8.05 × 576 × 250 × ₹20 | **₹23.2M** (~77 analyst-hours a day) | **Yes, as capacity.** It is worth money only because it absorbs next year's ~15% growth (~180 more breaks a day) with no new headcount (C7). It is **not cash** |
| B2 Fewer fails | **Loss avoided** | O1 6% → 3% on in-scope breaks: ~17 fewer aged breaks a day | **Unknown.** Illustrative only: at ₹2,000 per aged break **(A)**, ~₹8.6M | **No.** Excluded until finance gives the real fail cost (U3) |
| B3 Fewer judgement escalations | Capacity released (senior analysts) | P3 24.5% → 18% | Not valued (senior time not measured) | No |
| B4 Cash saved | Cash saved | No headcount reduction (C7); overtime and contractor hours unknown | **₹0** | n/a. **New question for the Head of Ops:** is there overtime that would stop? |

### E3. Costs

| Cost | Calculation | Value |
|---|---|---|
| Run cost (desk slice) | ₹5 × 576 × 250 | **₹0.72M a year** |
| Run cost (8-week pilot, one shift) | ₹5 × 288 × 40 | **~₹0.06M** |
| Build, one-time | Assumed (I9) | **₹12M** |

### E4. Net, payback and first-year ROI

| | Desk slice (both shifts) | Pilot shift only |
|---|---|---|
| Benefit (B1, capacity) | ₹23.18M | ₹11.59M |
| Run cost | ₹0.72M | ₹0.36M |
| **Net benefit / year** | **₹22.46M** | **₹11.23M** |
| **Payback** = build ÷ net per month | 12 ÷ (22.46 ÷ 12) = **6.4 months** | 12.8 months |
| **First-year ROI** = (net − build) ÷ build | (22.46 − 12) ÷ 12 = **87%** | −6% |

**Read:** the slice only pays back within a year once it covers **both shifts**. The pilot proves
the numbers; it does not pay for itself on one shift.

### E5. Sensitivity line

The two shakiest inputs are **I4** (the analyst cost per minute, which nobody has confirmed) and
**I5** (the 22-minute baseline, which may be elapsed time). Other rows are shown for comparison.
All rows are for the desk slice.

| Change | Base | Low case | Net / year | Payback (months) | ROI year 1 |
|---|---|---|---|---|---|
| **Base case** | n/a | n/a | ₹22.5M | **6.4** | 87% |
| **I4 Analyst cost per minute** ★ | ₹20 | ₹10 | ₹10.9M | **13.2** | −9% |
| **I5 Manual effort per break** ★ (assisted effort scaled in proportion) | 22 min | 15 min | ₹15.1M | **9.5** | 26% |
| I7 Coverage | 70% | 50% (P2 floor) | ₹15.8M | 9.1 | 32% |
| I9 Build cost | ₹12M | ₹20M | ₹22.5M | 10.7 | 12% |
| I4 + I5 together | ₹20, 22 min | ₹10, 15 min | ₹7.2M | **20.0** | −40% |
| Upside: pre-fill the record update (I6) | 10.5 min | 7.5 min | ₹28.5M | 5.1 | 138% |

**Rule (from the deck):** the analyst cost moves the answer most, so check it with the client
first. Here, the combination of a lower cost per minute and a lower true effort pushes payback
past a year.

### E6. ⚠ Reconciliation check: the said numbers do not add up

| Check | Calculation | Result |
|---|---|---|
| Workload implied by the baseline | 1,200 breaks × 22 min ÷ 60 | **~440 analyst-hours a day** |
| Capacity of the desk | 22 analysts **(S)** × ~7 productive hours **(A)** | **~154 analyst-hours a day** |
| Effort per break that the headcount can support | 154 h × 60 ÷ 1,200 | **~7.7 min** |

At least one said number is wrong. Most likely the 22 minutes is **elapsed** time, which matches
the ops lead's walk-through (~25 min of effort over ~5 hours elapsed), or the headcount figure
counts only part of the desk. If the true effort is ~7.7 min, B1 falls to ~₹8.1M a year and
payback to **~19.5 months**.

This also affects criterion **O3** (~55 breaks per analyst-day would mean ~20 hours of work per
analyst-day). **This is the most important item for the Day 3 baseline check:** confirm effort
vs elapsed time (U2) and the headcount, before anyone quotes this ROI.

### E7. Confidence

| Marker | Inputs | Share |
|---|---|---|
| **M** measured | None yet | 0 of 10 |
| **S** said | I1, I2, I5 | 3 of 10 |
| **A** assumed | I3, I4, I6, I7, I8, I9, I10 | 7 of 10 |

**Confidence: low.** Every input that drives the answer (I4, I5, I6, I7) is said or assumed, and
the said numbers fail the reconciliation check (E6). Treat ROI v1 as a **structure to fill in**,
not a result. What turns it from S/A to M:

| Next step | Turns | By |
|---|---|---|
| Baseline check script on the ticket export (effort vs elapsed, shares by type) | I2, I5 → M | Day 3 |
| Finance: loaded cost per minute, fail cost | I4, B2 → S (from the source owner) | Day 4 |
| 1.7 token and cost model plus the Pricing Calculator | I8, I9 → A with a method | Day 4 |
| Sprint 2 demo on 10 breaks (time the review) | I6, I7 → M | Sprint 2 |

### Try it 2 checks

| Done when (Day 3 deck) | Result |
|---|---|
| All five narrative lines complete | ✓ Part D |
| Every ROI input has a source and a marker | ✓ E1 |
| Benefit, run cost and net computed | ✓ E2–E4 |
| Payback and first-year ROI computed | ✓ E4 |
| Sensitivity line on the two shakiest inputs | ✓ E5 (I4, I5) |
| Each benefit labelled capacity, cash or loss avoided | ✓ E2 |
