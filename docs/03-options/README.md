# 03 · Options: place the break types on the solution spectrum

> **SYNTHETIC.** Built from [`../01-discovery`](../01-discovery/README.md) and
> [`../02-value`](../02-value/README.md). Northbridge Securities and every number are invented.

| | |
|---|---|
| Increment | Start of 1.8 Options trade-off matrix (Day 4, **Try it 1**). Feeds the Day 5 matrix |
| Author | Me (solo, all hats) |
| Status | Draft v1 |
| Markers | **S** = said by a stakeholder · **M** = measured · **A** = assumed by me |

## The spectrum (Day 4 deck)

| Rung | Name | Examples | Buys | Costs |
|---|---|---|---|---|
| 1 | SaaS copilot | Amazon Q-style assistants, vendor copilots | Days to start; someone else patches it | Little control over actions, workflow and data; no custom approval flow |
| 2 | Managed AWS | Bedrock Knowledge Bases, Bedrock Agents | Cited answers with little code | Less control over each step; the vector store has its own running cost |
| 3 | Workflow | Step Functions, Bedrock Flows | A fixed, auditable path; the model does one job per step | Steps must be known in advance |
| 4 | Agent framework | LangGraph or Strands on AgentCore | The model picks the next step and tool | The highest cost, testing and security burden |
| 5 | Custom build | Your own services and code | Full control | You own maintenance, upgrades and on-call |

**Rule:** move right only when the rung on the left cannot meet the success criteria.

---

## Try it 1: place the six break types

Steps from the deck: (1) list the types with their share, (2) mark the input, (3) mark the path,
(4) choose the lowest rung that could work, (5) write one line of reasoning, (6) pick the placement
I am least sure of.

| Break type | Share | Input | Path | First thought (Day 2 tag) | **Lowest rung that could work** | Reason (one line) |
|---|---|---|---|---|---|---|
| SSI mismatch | 28% (S) | **Structured** fields to compare, plus a confirmation PDF and a free-text draft | **Fixed:** look up → compare → draft → approve | Workflow + drafting | **3 · Workflow** (rule compare, one extraction step, one drafting step) | The comparison is a rule, not language (Quiz 3); the model only extracts the PDF fields and drafts the email an analyst approves |
| Missing or wrong allocation | 20% (S) | **Structured:** block quantity vs account splits | **Fixed** | Rule | **3 · Workflow, no model step** | Allocation logic is arithmetic against the booking; a rule is cheaper, faster and exact |
| Price or quantity mismatch | 17% (S) | **Structured:** confirmation values vs booked trade | **Fixed:** tolerance check | Rule + explanation | **3 · Workflow** (rule check, optional small-model explanation) | The tolerance is in the SOP (zero for quantity, 0.01 for price); the model only explains the difference for juniors |
| Unmatched confirmation | 15% (S) | **Structured** status and age; **free-text** counterparty replies | **Fixed:** chase on a schedule | RPA / workflow chase | **3 · Workflow** (templated chase, one classification step for replies) | Repetitive follow-up with known steps; the model only reads the reply and tags what it needs (Quiz 3, option C) |
| Insufficient securities | 11% (S) | **Structured:** position vs quantity due | **Fixed:** alert → human decision | Deterministic alert | **3 · Workflow, no model step** | A position check raises the alert; funding and borrow decisions stay with a person, so there is nothing for a model to do |
| Corporate-action impact | 9% (S) | **Free text:** event notices and SOPs, plus the structured trade | **Search:** which event applies, and what it changes | **Agent** (RAG-heavy) | **2 · Managed knowledge base** (answer only, cited) ⬇ *placed lower* | The analyst needs the right notice and SOP passage with a citation to interpret the entitlement; the person decides and acts, so no tool loop is needed yet |

### Placed lower than I first thought

**Corporate-action impact: from rung 4 (agent) down to rung 2 (managed knowledge base).**
On Day 2 I tagged it as an agent because it reads notices and interprets entitlements. But the
copilot does not have to *act* on these breaks. Juniors are ~2× slower here **(S, ops lead)**
because they cannot find and read the right passage, not because the steps are unknown. A cited
answer meets that need on the cheapest rung. It also avoids every "when not to use an agent"
flag: errors are costly, the volume is small (9%), and it must be auditable.

### The placement I am least sure of

**Corporate-action impact (rung 2).** The path really is a search, because the right notice
depends on the event, the instrument and the dates. If cited answers do not move P1 effort for
these breaks, rung 4 is the next step. What would move it:

| Evidence | Moves it to |
|---|---|
| Analysts still spend most of the time on corporate-action breaks *gathering* data across systems after getting the answer | 3 · Workflow (fixed lookups plus the cited answer) |
| Each break needs a different sequence of lookups that cannot be drawn in advance | 4 · Agent, with an approval gate |
| Golden Q&A shows cited answers are correct and grounded ≥ 90% (Q2) | Stays at 2 |

Corporate actions are out of the pilot scope, so this can be tested after the pilot without
blocking it.

---

## What the placement says

| Rung | Break types | Share of breaks |
|---|---|---|
| 1 · SaaS | None | 0% |
| 2 · Managed AWS | Corporate-action impact | 9% |
| 3 · Workflow, **no model step** | Allocation, insufficient securities | 31% |
| 3 · Workflow, with one model step | SSI mismatch, price or quantity, unmatched confirmation | 60% |
| 4 · Agent | None, on its own | 0% |
| 5 · Custom build | None as a break type; see the cross-cutting parts below | n/a |

- **Every break type can be handled at rung 3 or lower.** On a per-type view, no break type on its
  own needs an agent. The case for option C has to come from somewhere else, for example breaks
  that mix types or messy free-text email threads (~20 a day with forwarded text, **S**). Day 5
  has to test that claim with evidence.
- **31% of breaks need no model at all.** That is the answer to the sponsor's "full automation":
  part of the value comes from plain rules, not AI.
- **Rung 1 (SaaS) is ruled out for the copilot.** It has no custom approval flow (C1, G2), no fit
  for the batch-only Settlement Core (C3), and little control over SSI data handling (C4).
- **The pilot slice is consistent.** SSI mismatch and allocation both sit at rung 3, which
  matches the lean towards option B in [02-value Part C](../02-value/README.md#c2-the-option-i-lean-towards).

### Cross-cutting parts (not break types)

| Part | Rung | Reason |
|---|---|---|
| SOP questions from analysts, any break type | 2 · Managed knowledge base | Quiz 1: answers from the SOPs with citations, no actions |
| Approval step, audit log, redaction of account numbers | 5 · Custom build (thin) | Approval, audit and data rules are where Northbridge's needs differ from product defaults (C1, C4, G1–G5) |
| Settlement Core batch file (later, out of pilot scope) | 5 · Custom build | Quiz 2: the core only accepts batch files and no product fits that (C3) |

"Buy the commodity parts, build only the integration and controls" (Day 4 deck).

---

## The three project options on the spectrum (input to Day 5)

| Option | Rung | Fits these break types | What to test on Day 5 |
|---|---|---|---|
| A. Knowledge-base copilot | 2 · Managed AWS | Corporate-action impact; SOP questions across all types | Does answer-only move P1 and O1 enough, when 91% of breaks need lookups and drafts, not just answers? |
| B. Deterministic workflow | 3 · Workflow | SSI, allocation, price/quantity, unmatched confirmation, insufficient securities (91%) | Does it handle messy breaks well enough: mixed types and forwarded email threads? |
| C. Agent with approval | 4 · Agent on AgentCore | No single type on its own | Is the extra cost and control burden worth it for the messy share? How large is that share (measure it)? |

### Try it 1 checks

| Done when (Day 4 deck) | Result |
|---|---|
| Every break type has a rung and a reason | ✓ all six |
| At least one is placed lower than first thought | ✓ corporate-action impact, 4 → 2 |
| The least-sure placement is named | ✓ corporate-action impact, with what would move it |
| Table committed at `docs/03-options` | Saved here; ready to commit |
