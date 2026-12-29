# 02 · Value: success criteria (draft v1)

> **SYNTHETIC.** Built from the role-played interviews in
> [`../01-discovery/README.md`](../01-discovery/README.md). Northbridge Securities, its people and
> every number below are invented.

| | |
|---|---|
| Increment | 1.4 Success criteria sheet (Sprint 1, Days 2–3) |
| Scope | **Success criteria only.** The problem statement, process maps and ROI model come later |
| Author | Me (solo, all hats) |
| Status | Draft v1. Definitions to be confirmed by each owner; baselines to be verified (see [Open items](#open-items-that-affect-these-criteria)) |
| Baseline markers | **S** = said by a stakeholder · **M** = measured from data · **A** = assumed by me |

Acceptance criteria for 1.4 (from the brief): at least 5 measurable metrics with baseline, target
and method, including accuracy, time saved, cost per break and a safety metric
(unapproved writes = 0). The required rows are marked ★.

---

## 1. From the client's words to criteria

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

## 2. The criteria sheet

Every row has the six parts: **metric, baseline, target, method, owner and date**. Floor and
stretch are given as well, and agreed now, before anything is built.

### Outcome: did the result change?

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

### Operations: did the work change?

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

### Quality: is the output good enough?

| ID | Metric (unit) | Baseline | Floor | Target | Stretch | Method | Owner | Date |
|---|---|---|---|---|---|---|---|---|
| Q1 ★ | Triage accuracy: break type **and** next step both correct | New | ≥ 85% | ≥ 92% | ≥ 95% | 40-case golden set; full spec in [section 4](#4-eval-spec-q1-triage-accuracy) | Builder (me); **definition signed by Head of Settlement Ops** | Golden set v0 Sprint 2; v1 Sprint 4 (Day 17) |
| Q1b | Recall **per break type** (no type below the floor) | New | ≥ 80% for every type | ≥ 90% | ≥ 95% | Same golden set, segmented by the six types | Builder (me) | Sprint 4 |
| Q2 | SOP answers correct, grounded and cited to document and section | New | ≥ 80% | ≥ 90% | ≥ 95% | Golden Q&A v0 (20 questions), with the right SOP version labelled; uncited answers score 0 | Builder (me); ops wiki owner labels current SOPs | Sprint 2 (Day 8) baseline; Sprint 4 |
| Q3 | Draft message quality, reviewer rubric (1–5): correct facts, clear ask, tone, no SSI exposure | New | mean ≥ 3.5 | mean ≥ 4.0 | mean ≥ 4.5 | Rubric scored by a senior analyst on a weekly sample of 20; an LLM judge only after checking it against the human scores | Ops team lead | Sprint 4 |

> **Why Q1b exists (the accuracy trap):** corporate-action breaks are only ~9% of volume. A
> triager that never gets them right can still score above 90% overall. Juniors are already
> ~2× slower on exactly these (S, ops lead), so a per-type recall floor keeps that weakness visible.

### Guardrail: what must not get worse, or must never happen?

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

## 3. How the metrics connect

Moving a quality metric does not move an outcome on its own. Here is the chain I have to show:

```
Q1 triage accuracy ─┐
Q2 cited SOP answers ├─► P2 coverage ↑  +  P2b review time ↓ ─► P1 effort minutes ↓ ─┬─► O2 cost per break ↓
Q3 draft quality ───┘                                                               ├─► O3 capacity ↑
                                                                                    └─► O1 T+2 open rate ↓
                         G1–G5 hard gates hold on every run; G6 does not worsen
```

---

## 4. Eval spec: Q1 triage accuracy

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

## 5. Stop rules

| Metric | Stop rule |
|---|---|
| P1 effort minutes | Floor (≤ 16 min) missed on two measurements in a row → revisit scope by break type |
| Q1 triage accuracy | Floor (≥ 85%) missed on two iterations in a row → change approach or stop |
| G1–G5 hard gates | **Any single breach** → stop the release and fix before the next run |
| G6 wrong-proposal rate | Above 2% for two weeks in a row → pause the affected break type |

## Open items that affect these criteria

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
