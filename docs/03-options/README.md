# 03 · Options: place the break types on the solution spectrum

> **SYNTHETIC.** Built from [`../01-discovery`](../01-discovery/README.md) and
> [`../02-value`](../02-value/README.md). Northbridge Securities and every number are invented.

| | |
|---|---|
| Increment | Start of 1.8 Options trade-off matrix (Day 4, **Try it 1**). Feeds the Day 5 matrix · 1.7 Cost model v1 (tokens + AWS services) for options A, B and C ([below](#17-cost-model-v1-options-a-b-c)) · 1.8 Options trade-off matrix with stakeholder weights, and the recommendation (Day 5, [below](#18-options-trade-off-matrix-day-5)) |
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

---

## 1.7 Cost model v1: options A, B, C

> **Scope: run cost on AWS.** Part 1 covers **model tokens** (input, cache write, cache read,
> reasoning and output) and embedding tokens. Part 2 covers the **AWS services** around the
> models: the vector store, Bedrock Flows node transitions, Bedrock Guardrails, Lambda, API
> Gateway, DynamoDB, CloudWatch, X-Ray, KMS, Secrets Manager, WAF and VPC endpoints. It leaves
> out people, support plans, data transfer to on-premises systems and the one-time build (I9).
> Every number is **A** unless marked otherwise. It replaces **I8** (₹5 a break: ₹3 model +
> ₹2 platform) in
> [02-value E1](../02-value/README.md#e1-inputs-every-one-with-a-source-and-a-marker).

| Option | Bedrock service | Model calls per break |
|---|---|---|
| A. Knowledge-base copilot | **Bedrock Knowledge Bases** (`RetrieveAndGenerate`) | 1 embedding plus 1 generation per analyst question |
| B. Deterministic workflow | **Bedrock Flows** (prompt nodes, KB node, Lambda nodes for lookups and rules) | 1 small-model extract/classify plus 1 drafting call (SSI only) |
| C. Agent with approval | **Bedrock Agents** (action groups plus an attached KB) | 5–9 orchestration calls in a loop |

### Part 1 · Tokens

#### P. Pricing assumptions (USD per 1M tokens)

| Model / item | Used for | Input | Cache write (5-min) | Cache read | Output **and reasoning** |
|---|---|---|---|---|---|
| Claude Sonnet 5.5 | A generation · B drafting · C orchestration · eval judge | $2.00 | $2.50 (1.25×) | $0.10 | $10.00 |
| Claude Haiku 5.5 | B extract/classify (≤100K-token prompts) | $0.10 | $0.125 (1.25×) | $0.01 | $0.50 |
| Titan Text Embeddings V2 | KB ingestion and query embedding (all options) | $0.024 (**M**, Mumbai Price List) | n/a | n/a | n/a |
| FX | | **₹88 = $1** | | | |

- **A: Bedrock prices = Anthropic list prices** for these models. Check them on the
  [Bedrock pricing page](https://aws.amazon.com/bedrock/pricing/) for the chosen Region, and
  for any premium on a Regional or in-geography endpoint if data residency needs one (C4).
- **Reasoning (thinking) tokens are billed as output tokens.** They are listed separately below
  because the effort setting controls them and they are the biggest lever in options A and C.
- **Token sizes come from the synthetic pack, measured (M)** at ~3.5 characters a token for
  JSON-shaped records: a break ticket ≈ **120** tokens (427 characters as JSON), a trade
  ≈ **120**, an SSI row ≈ **110** (masked). Email-sourced breaks are 25% of tickets (M) and
  27% of those carry forwarded text (20 of 75, M). The synthetic descriptions are short (~110
  characters), so real email bodies are **assumed** at 400 tokens (plain) and 1,500 tokens
  (forwarded thread). That is **~174 email tokens per break on average**.
- **SOP corpus:** "40+ pages" (S) ≈ 30K tokens, chunked at ~300 tokens.
- Haiku 5.5's tokenizer counts the same text as ~30% more tokens. That is ignored here because
  the Haiku line is under ₹0.02 per break.

#### A. Knowledge-base copilot (Bedrock Knowledge Bases)

`RetrieveAndGenerate` embeds the question, retrieves the top 5 chunks and sends them with the
KB prompt template to Sonnet 5.5. The KB builds the prompt itself, so **no prompt caching is
assumed** (the template is also short). The analyst asks **~1.5 questions per break (A)**.

| Per question | Tokens | Rate | Cost |
|---|---|---|---|
| Query embedding | 60 | $0.02 | ~$0 |
| Input: KB prompt template | 400 | $2.00 | |
| Input: 5 retrieved chunks × 300 | 1,500 | $2.00 | |
| Input: break context and question | 250 | $2.00 | |
| **Input total** | **2,150** | | $0.0043 |
| Reasoning (effort `low`) | 300 | $10.00 | $0.0030 |
| Output: cited answer | 350 | $10.00 | $0.0035 |
| **Per question** | | | **$0.0108** |
| **Per break (× 1.5)** | 3,225 in · 450 reasoning · 525 out | | **$0.0162 ≈ ₹1.43** |

#### B. Deterministic workflow (Bedrock Flows)

Fixed nodes: **(1)** Haiku 5.5 prompt node extracts and classifies the break (all breaks) →
**(2)** Lambda lookups of trade and SSI, no tokens → **(3)** rule compare, no tokens →
**(4)** KB node retrieves the SOP section (retrieve only, no generation) → **(5)** Sonnet 5.5
prompt node drafts the resolution and counterparty email (**SSI breaks only**; allocation is
handled by a rule and a template, per Try it 1).

**Caching (A):** each prompt node has a static prefix (system prompt, output schema, few-shot
examples), placed first and marked with a cache point. The desk produces ~576 in-scope breaks a
day (~0.6 a minute, with a burst at the 07:30 file), so the 5-minute cache stays warm: **90% hit
rate**, 10% re-writes. Check that the chosen model supports prompt caching in Flows prompt nodes.
If it does not, use the "no cache" column.

| Node | Static prefix (cached) | Dynamic input | Reasoning | Output | Cost per call |
|---|---|---|---|---|---|
| 1 · Extract/classify (Haiku 5.5) | 1,500 → 1,350 read, 150 written | 294 (ticket 120 + email 174) | 150 (`low`) | 150 (JSON) | **$0.0002** |
| 4 · SOP retrieve (KB) | | 60 embedding | | | ~$0 |
| 5 · Draft (Sonnet 5.5) | 2,500 → 2,250 read, 250 written | 1,504 (ticket 120, email 174, trade 120, SSI 110, compare result 80, 3 SOP chunks 900) | 500 (`medium`) | 450 (proposal + email) | **$0.0134** |

| Per break | With cache | No cache |
|---|---|---|
| SSI mismatch (nodes 1 + 5) | $0.0136 ≈ ₹1.19 | $0.0178 ≈ ₹1.57 |
| Allocation (node 1 only) | $0.0002 ≈ ₹0.02 | $0.0003 ≈ ₹0.03 |
| **Pilot-slice mix (58% SSI, 42% allocation, M)** | **$0.0080 ≈ ₹0.70** | **$0.0105 ≈ ₹0.93** |
| Full-desk mix (drafting for SSI, price/qty and unmatched = 60%) | $0.0082 ≈ ₹0.72 | $0.0108 ≈ ₹0.95 |

#### C. Agent with approval (Bedrock Agents)

Each break runs the agent's orchestration loop on Sonnet 5.5. The model reasons, calls an
action group (`get_trade`, `get_ssi`, `search_sop` via the attached KB, `draft_message`), reads
the result and repeats. **Every call re-sends the orchestration prompt and the growing history**,
so input grows with the square of the step count.

| Assumption | Value |
|---|---|
| Static prefix: orchestration template ~1,500 + instructions ~1,000 + action-group and KB schemas ~2,000 | **4,500 tokens** |
| Steps per break: clean break / messy break (mixed type, forwarded thread) | **5 / 9**; messy share **20%** → **5.8 calls on average** |
| Added to history per step: reasoning 350 (`medium`, passed back) + tool call 150 + tool result 250 | 750 tokens |
| Final step output (proposal + email draft) | 450 tokens |
| Pre- and post-processing prompts, agent memory | Off (each would add one model call) |
| Caching | Static prefix 90% hit; within one break, each call reads the previous call's prefix and writes only the new step. Check that the chosen model supports prompt caching in Bedrock Agents |

| Per break (5.8 calls) | Tokens | With cache | No cache |
|---|---|---|---|
| Input (uncached) | 0 / **39,207** | | $0.0784 |
| Cache write | 4,344 | $0.0109 | |
| Cache read | 34,862 | $0.0035 | |
| Reasoning | 2,030 | $0.0203 | $0.0203 |
| Output | 1,170 | $0.0117 | $0.0117 |
| **Per break** | | **$0.0463 ≈ ₹4.08** | **$0.1104 ≈ ₹9.72** |

With caching, **69% of option C's cost is reasoning plus output**. That is set by the number of
steps and the effort level, not the prompt size.

#### Roll-up: token cost at each volume

Volumes from [02-value E1](../02-value/README.md#e1-inputs-every-one-with-a-source-and-a-marker):
pilot = 288 breaks × 40 days = **11,520**; desk slice = 576 × 250 = **144,000 a year**; full desk
(all types) = 1,200 × 250 = **300,000 a year**.

| | ₹ per break | 8-week pilot | Desk slice / year | Full desk / year |
|---|---|---|---|---|
| **A** Knowledge base | ₹1.43 | ₹16K | ₹0.21M | ₹0.43M |
| **B** Flows (cache) | **₹0.70** | **₹8K** | **₹0.10M** | **₹0.22M** |
| B Flows (no cache) | ₹0.93 | ₹11K | ₹0.13M | ₹0.29M |
| **C** Agent (cache) | ₹4.08 | ₹47K | ₹0.59M | ₹1.22M |
| C Agent (no cache) | ₹9.72 | ₹112K | ₹1.40M | ₹2.91M |
| *I8 model share in the ROI model v1* | *₹3.00* | *₹35K* | *₹0.43M* | — |

#### Build and eval cost on the synthetic pack

| Item | Assumption | A | B | C |
|---|---|---|---|---|
| KB ingestion (all options) | 30K SOP tokens + 300 resolution notes (~7.5K) re-indexed 10 times | < $0.01 | < $0.01 | < $0.01 |
| One golden-set run, 300 tickets | Per-break cost above (sequential run, warm cache) | $4.86 | $2.46 | $13.89 |
| LLM judge, 300 cases | Sonnet 5.5: 2,500 in, 300 reasoning, 300 out = $0.011 a case | $3.30 | $3.30 | $3.30 |
| **20 eval runs across Sprints 2–4** | | **$163 ≈ ₹14K** | **$115 ≈ ₹10K** | **$344 ≈ ₹30K** |

Ingestion and evals are a rounding error next to the ₹12M build (I9). Option C will probably
need 3–5 trials per case to average out run-to-run variation, which takes its eval cost to
~₹0.1M.

#### Sensitivity: what moves the token cost

| Change | A | B (cache) | C (cache) |
|---|---|---|---|
| Base | ₹1.43 | ₹0.70 | ₹4.08 |
| Effort `high` (reasoning ×3 on A; ×3 on the B draft node; ×2 on C) | ₹2.22 | ₹1.22 | ₹5.86 |
| Cache hit rate drops to 50% | n/a | ₹0.83 | ₹4.46 |
| Messy share 40% instead of 20% (C: 9-step loops) | — | — | ₹4.63 (no cache ₹11.43) |
| Orchestration on Haiku 5.5 instead of Sonnet 5.5 | — | — | ₹0.22 (quality unknown; eval first) |

### Part 2 · AWS services

Prices are **on-demand, Asia Pacific (Mumbai) `ap-south-1`**, pulled from the AWS Price List API
on 31 Dec 2026 (**M**). The Region is **A**: discovery says only "the approved AWS region" (C5)
and the business is costed in ₹. Free tiers are ignored.

#### S. Service rates used

| Service | Rate (Mumbai) | Used by |
|---|---|---|
| Bedrock Knowledge Bases, Bedrock Agents | **No charge of their own.** You pay for the model, embeddings, vector store and the Lambdas they call | A, B (KB node), C |
| Bedrock Flows | $0.035 per 1,000 node transitions | B |
| Bedrock Guardrails: content filters (incl. prompt attack) | $0.15 per 1,000 text units (1 unit = up to 1,000 characters) | A, B, C |
| Bedrock Guardrails: sensitive information filter (account-number masking, G3) | $0.10 per 1,000 text units | A, B, C |
| Bedrock Guardrails: contextual grounding check | $0.10 per 1,000 text units | A |
| Vector store, option 1: **Amazon S3 Vectors** | $0.066 per GB-month · $0.0027 per 1,000 queries · $0.219 per GB written | KB (all options) |
| Vector store, option 2: **OpenSearch Serverless** | $0.2472 per OCU-hour (indexing and search, each) | KB (all options) |
| AWS Lambda | $0.20 per 1M requests · $0.0000166667 per GB-second | A, B, C |
| API Gateway (REST, for WAF and a private API) | $3.50 per 1M requests | A, B, C |
| DynamoDB on demand (approvals and audit log) | $0.71 per 1M writes · $0.1425 per 1M reads | A, B, C |
| CloudWatch | Logs $0.67 per GB ingested, $0.03 per GB-month stored · $0.10 per alarm · $0.30 per custom metric | A, B, C |
| AWS X-Ray | $5 per 1M traces | A, B, C |
| AWS KMS | $1 per key-month · $0.03 per 10,000 requests | A, B, C |
| Secrets Manager | $0.40 per secret-month | A, B, C |
| AWS WAF | $5 per web ACL-month · $1 per rule-month | A, B, C |
| VPC interface endpoints (data stays in-region, no NAT) | $0.013 per endpoint-hour per AZ · $0.01 per GB processed | A, B, C |
| S3 Standard (SOP sources, invocation logs, audit exports) | $0.025 per GB-month | A, B, C |

#### S1. Variable cost per break: what each option calls

| Assumption | A · Knowledge base | B · Flows | C · Agent |
|---|---|---|---|
| Entry point | Analyst UI → API Gateway → Lambda → `RetrieveAndGenerate` | 07:30 file or email → Lambda → `InvokeFlow` | Lambda → `InvokeAgent` |
| API calls from the approval UI | 4 (open, ask × 1.5, feedback) | 4 (open, review, edit, approve) | 4 |
| Lambda (512 MB) | Waits ~6 s per question for the model: **4.8 GB-s** | 4 lookup and rule nodes × 0.3 s + invoker waits ~10 s (SSI) / 3 s (alloc): **4.5 GB-s** | 4.8 action-group calls × 0.3 s + invoker waits ~35 s (5.8 calls × 6 s): **18.5 GB-s** |
| Flow node transitions | — | SSI 9 nodes, allocation 7 → **8.2** | — |
| Guardrail text units | Per question: input 1 + output 2 (content + sensitive info), grounding 8 (source 6 + answer 2) | SSI: 10 units (classify in 2, draft in 6, draft out 2); allocation: 2 | Input 2 + final answer 2 (Agents apply the guardrail to user input and final response) |
| Vector queries | 1.5 | 0.58 (SSI only) | 1.2 |
| Audit log (DynamoDB) | 9 writes, 5 reads | 12 writes, 8 reads | 15 writes, 10 reads |
| Logs and traces | 20 KB, 4 traces | 25 KB, 5 traces | 170 KB (agent trace is large), 6 traces |

| $ per 1,000 breaks | A | B | C |
|---|---|---|---|
| **Bedrock Guardrails** | **2.33** | **1.67** | **1.00** |
| Bedrock Flows node transitions | — | 0.29 | — |
| Lambda | 0.08 | 0.08 | 0.31 |
| CloudWatch Logs | 0.01 | 0.02 | 0.11 |
| KMS, X-Ray, API Gateway, DynamoDB | 0.07 | 0.09 | 0.10 |
| Vector queries (S3 Vectors) | < 0.01 | < 0.01 | < 0.01 |
| **Services per break** | **$0.0025 ≈ ₹0.22** | **$0.0021 ≈ ₹0.19** | **$0.0015 ≈ ₹0.13** |
| Tokens per break (Part 1, with cache) | ₹1.43 | ₹0.70 | ₹4.08 |
| **Variable per break, tokens + services** | **₹1.65** | **₹0.89** | **₹4.21** |

**Guardrails are 65–94% of the variable service cost.** That cost stays, because G3 (no account
numbers) and the injection cases in the golden set depend on it. Option A also pays for the
grounding check, which is what makes its citations trustworthy.

#### S2. Fixed cost per month: the same for all three options

None of the three Bedrock services charges a fixed fee, so the floor is the same for A, B and C.
**The vector store decides it.**

| Item | Prod | Non-prod (dev/test, also runs the evals) |
|---|---|---|
| VPC interface endpoints: `bedrock-runtime`, `bedrock-agent-runtime`, `logs`, `kms`, `secretsmanager`, `xray` (S3 and DynamoDB use free gateway endpoints) | 6 × 2 AZ = $114 | 6 × 1 AZ = $57 |
| KMS 3 keys, Secrets Manager 3 secrets, 20 alarms, 30 custom metrics, WAF web ACL + 5 rules, S3 50 GB | $26 | ~$15 |
| **Vector store: S3 Vectors** (~125 SOP chunks × 1,024 dims ≈ 0.5 MB) | < $0.10 | < $0.10 |
| *Vector store: OpenSearch Serverless* (min 2 OCU for a redundant collection; 1 OCU non-prod with replicas off, **A: check the current minimum**) | *$361* | *$180* |
| **Total per month, S3 Vectors** | **$140** | **$72** → **$212 ≈ ₹18.7K** |
| *Total per month, OpenSearch Serverless* | *$501* | *$252* → *$754 ≈ ₹66.3K* |

**Recommendation: S3 Vectors.** The SOP corpus is ~30K tokens. Paying for OpenSearch
Serverless's always-on OCUs adds ~₹0.57M a year, over 5× option B's yearly tokens, for a
corpus that fits in a megabyte. Check that it meets the retrieval latency target, and that
S3 Vectors is supported as a Knowledge Bases store in the approved Region.

#### S3. All-in run cost: tokens + AWS services

The pilot carries 2 months of fixed cost (prod + non-prod); the yearly rows carry 12.

| S3 Vectors (recommended) | 8-week pilot (11,520 breaks) | Desk slice / year (144,000) | Full desk / year (300,000) | All-in ₹ per break (desk slice) |
|---|---|---|---|---|
| **A** Knowledge base | ₹0.056M | ₹0.46M | ₹0.72M | ₹3.20 |
| **B** Flows | **₹0.048M** | **₹0.35M** | **₹0.50M** | **₹2.45** |
| **C** Agent | ₹0.086M | ₹0.83M | ₹1.49M | ₹5.77 |
| *I8 in the ROI model v1 (₹5 a break)* | *₹0.06M* | *₹0.72M* | *₹1.50M* | *₹5.00* |

| OpenSearch Serverless (KB quick-create default) | 8-week pilot | Desk slice / year | Full desk / year | All-in ₹ per break (desk slice) |
|---|---|---|---|---|
| A | ₹0.15M | ₹1.03M | ₹1.29M | ₹7.17 |
| B | ₹0.14M | ₹0.92M | ₹1.07M | ₹6.42 |
| C | ₹0.18M | ₹1.40M | ₹2.06M | ₹9.74 |

Eval runs on the synthetic pack add **< ₹1.5K** in services for 20 runs (guardrails ~$0.50 and
flow transitions ~$0.09 a run). The non-prod environment that runs them is already in S2.

#### Where the money goes (desk slice, S3 Vectors, per year)

| | Tokens | Variable services | Fixed services | Total |
|---|---|---|---|---|
| A | ₹0.21M (45%) | ₹0.03M (7%) | ₹0.22M (48%) | ₹0.46M |
| B | ₹0.10M (29%) | ₹0.03M (8%) | ₹0.22M (63%) | ₹0.35M |
| C | ₹0.59M (71%) | ₹0.02M (2%) | ₹0.22M (27%) | ₹0.83M |

### What the cost model says

- **At pilot scale the fixed platform costs more than the model.** For A and B, the endpoints,
  WAF, keys and vector store cost more than the tokens. Plan the pilot budget around the floor
  (₹37K for 2 months with S3 Vectors), not around per-break cost.
- **The vector store is the single largest choice.** OpenSearch Serverless adds ~₹0.57M a year
  and takes **every option above I8's ₹5 a break**. With S3 Vectors, A and B are well under it.
- **B is the cheapest option all-in** (₹2.45 a break, ₹0.35M a year for the desk slice). It is
  about half of I8, so O2 has headroom.
- **C is 2.4× B all-in and just over I8** (₹5.77 a break). Tokens are 71% of it, so caching,
  effort and step count are its levers. Without prompt caching, C reaches ~₹11.4 a break.
- **Cost still does not decide between A and B.** The difference is ~₹0.1M a year, under 0.5%
  of the ₹23.2M capacity benefit (B1). Choose on P1/O1 and the gates.
- **Replace I8 in the ROI model** with **₹2.45 a break (B, all-in)**, or split it: ₹0.89
  variable plus ₹0.22M a year fixed. The fixed part does not grow with volume, so cost per
  break falls as the desk expands (₹1.66 at full desk).
- **To check (U):** Bedrock model prices for the Region, and any Regional or in-geography
  premium; prompt-caching support in Flows prompt nodes and Bedrock Agents; S3 Vectors as a
  KB store in the approved Region, and its latency; the OpenSearch Serverless OCU minimum;
  whether guardrails run on tool results in Bedrock Agents (C's guardrail cost would roughly
  triple, still < ₹0.3 a break); real email lengths; analyst questions per break for A; the C
  step count, measured on the 20 forwarded-text tickets.

---

## 1.8 Options trade-off matrix (Day 5)

The Day 5 criteria are **fit, cost, adoption, feasibility and security**. Each option is scored
1–5 on each criterion, with the evidence for the score. The scores are then weighted four ways,
once for each stakeholder lens, to see whether the choice survives disagreement about what
matters.

**Hard gates come first, before any weighting.** G1–G5 (no unapproved core writes, a named
approver on every outbound message, no account numbers in logs or prompts, a second-channel
check on email SSI changes, a complete audit record) are pass/fail. All three options *can* pass
them, because every option keeps draft-and-approve and none writes to the Settlement Core. The
security score therefore measures **residual risk and the effort to keep the gates green**, not
whether the gates are possible.

### M1. Scoring rubric

| Score | Fit | Cost (all-in ₹ per break, from 1.7 S3) | Adoption | Feasibility | Security |
|---|---|---|---|---|---|
| 5 | Covers lookup, compare and draft for the slice; clearly meets the P1 floor and the O1 target | ≤ ₹2.50 | Analysts keep the final say, can edit, see why; little change to the day | Pilot by end of next quarter with managed parts; easy to test on the golden set | Smallest attack surface; untrusted text cannot trigger actions; audit falls out of the design |
| 4 | Covers most of the work, or more than the slice needs | ₹2.50–3.50 | Useful and trusted, with some change to the day | Achievable with one or two known dependencies | Gates hold with standard controls |
| 3 | Covers part of the work; P1 floor at risk | ₹3.50–5.00 | Useful, but trust has to be earned or the workflow changes noticeably | Achievable with known risks or open dependencies | Gates hold, but need extra controls and testing |
| 2 | Helps one step only | ₹5.00–7.00 | Hard to explain; resistance likely | High testing or integration burden; time box at risk | Untrusted input can influence actions; audit needs extra work |
| 1 | Does not move P1 or O1 | > ₹7.00 | Likely to be resisted or bypassed | Unlikely in the time box | Untrusted input can steer actions; audit hard to reconstruct |

### M2. Scores with evidence

| Criterion | A · Knowledge base | B · Flows workflow | C · Agent |
|---|---|---|---|
| **Fit** | **2.** Helps step 2 only (finding the SOP). Steps 3–4 (gather across three systems, draft, chase) are untouched, and 12 of 25 minutes go on searching *and gathering* (02-value C). Try it 1: 91% of breaks need lookups and drafts, not answers | **5.** Both pilot types are "check a reference record, then email" on a fixed path (rung 3). Covers lookup, compare and draft, so it attacks the gathering minutes behind P1 | **4.** Covers everything, including messy mixed-type breaks and forwarded threads. It is more flexibility than the slice needs, and the per-type view found no break type that needs an agent |
| **Cost** | **4.** ₹3.20 a break all-in, ₹0.46M a year for the slice | **5.** ₹2.45 a break, ₹0.35M a year. Cheapest, about half of I8 | **2.** ₹5.77 a break, ₹0.83M a year, above I8. ~₹11.4 if prompt caching does not work in Agents |
| **Adoption** | **4.** No change to how analysts work, and juniors get cited SOPs ("right SOP first time", ops lead). But it saves little copy-paste, so there is less pull | **4.** Editable drafts ("if they can't change the wording, they won't use it"); same steps every time, so it is easy to explain. Adds a review step to the day | **3.** Different paths for similar breaks are harder to trust and explain. More approval prompts per break. Feeds the "headcount play" fear the ops lead raised |
| **Feasibility** | **5.** Least code: managed KB plus a thin UI. Main risk is U5 (contradictory SOPs need an owner before ingestion), which every option shares | **4.** Flows plus 4 Lambda nodes; needs read-only lookups of trade capture and SSI (mock REST for the pilot) and the U8 queue API. A fixed path is easy to test on the 300-ticket golden set | **2.** Highest testing burden: run-to-run variation means 3–5 trials per eval case (~₹0.1M of evals); prompt caching in Agents unconfirmed; one tool per data source, each with scoped IAM. Tight for "end of next quarter" (C8) |
| **Security** | **5.** Read-only, no tools, no outbound messages. The only untrusted content is the analyst's question. Residual risk: a wrong answer from contradictory SOPs (the contextual grounding check helps) | **4.** The model cannot choose tools, so injected email text (6 adversarial cases, 20 forwarded emails a day) cannot trigger an action; at worst it changes a draft that four-eyes reviews. Audit is per node. Residual risk: the outbound draft (G2, G4) | **2.** The model picks the next tool after reading untrusted email, which is the excessive-agency risk. Guardrails may not cover tool results. The agent trace is large and harder to turn into the audit record Compliance needs ("reconstruct why an email went out") |

### M3. Four weight sets from the stakeholders

Each set is my reading of what the stakeholder said in discovery (**A**, to confirm with each
person on Day 5). Weights are in %.

| Set | Whose view | Fit | Cost | Adoption | Feasibility | Security | Why these weights |
|---|---|---|---|---|---|---|---|
| **W1** | Head of Settlement Ops (sponsor) | **35** | **25** | 10 | 20 | 10 | "Queue empty by 4 pm", "halve handling time" (fit); "the COO wants a cost per break number" (cost); "by next quarter" (feasibility). He leaves security to Compliance |
| **W2** | Ops team lead | 25 | 5 | **40** | 15 | 15 | "If they can't change the wording, they won't use it" and the headcount fear (adoption); "less copy-paste between three screens" (fit); four-eyes on every email (security) |
| **W3** | Compliance officer + InfoSec | 15 | 5 | 10 | 20 | **50** | "That one can't happen"; "if I can't reconstruct why an email went out, it didn't happen"; "Information security will never agree to this" (the ops lead, on InfoSec) |
| **W4** | Neutral baseline (COO readout) | 20 | 20 | 20 | 20 | 20 | No stakeholder bias; checks that the weights are not what produces the result |

### M4. Weighted results

| Set | A · Knowledge base | B · Flows workflow | C · Agent | Winner | Margin |
|---|---|---|---|---|---|
| W1 Sponsor | 3.60 | **4.60** | 2.80 | **B** | +1.00 over A |
| W2 Ops lead | 3.80 | **4.30** | 2.90 | **B** | +0.50 over A |
| W3 Compliance + InfoSec | **4.40** | 4.20 | 2.40 | **A** | +0.20 over B |
| W4 Equal | 4.00 | **4.40** | 2.60 | **B** | +0.40 over A |
| *Mean of W1–W3* | *3.93* | ***4.37*** | *2.70* | ***B*** | *+0.44 over A* |

### M5. How robust is the choice?

- **C never wins, under any weights.** B scores at least as well as C on every criterion
  (fit 5 vs 4, cost 5 vs 2, adoption 4 vs 3, feasibility 4 vs 2, security 4 vs 2). C is
  *dominated*. No stakeholder emphasis can make it the pilot choice; only new evidence that
  changes the scores can.
- **A beats B only when feasibility + security weigh more than 3 × fit + cost** (adoption is a
  tie). Across every weight set in 5% steps, B wins 68%, A 29%, and 3% are ties. A wins only
  when fit has a low weight, which means accepting an option that does not move P1, the primary
  success metric.
- **B stays first even if its fit drops to 4** (for example, P2 coverage lands at 50% instead of
  70%). It still wins W1, W2 and W4, and loses W3 by 0.35.
- **The W3 result is the one to manage.** It says Compliance and InfoSec could prefer the
  answer-only option. The response is to close B's security gap, not to pick A (see R3 below).

---

## 1.8 Recommendation

**Decision: Option B, the deterministic workflow on Bedrock Flows, for the pilot. Keep A's
knowledge base as a component inside it. Defer C.**

| # | Criterion | Recommendation | Evidence | What we do about it |
|---|---|---|---|---|
| **R1** | **Fit** | Build **B** for SSI mismatch and allocation (48% of breaks). Expose the same KB as an **"Ask the SOP" panel**, which gives A's value with no extra platform | B is the only option scoring 5 on fit; A covers step 2 only; the per-type placement puts 91% of breaks on rung 3 | Measure P1 and P2 on the golden set in Sprint 4. If P1 misses the ≤ 16 min floor twice, revisit scope by break type (02-value trigger) |
| **R2** | **Cost** | Budget **₹0.35M a year** for the desk slice (₹2.45 a break, all-in) and **₹48K for the pilot**. Use **S3 Vectors**, not OpenSearch Serverless | 1.7: B is the cheapest all-in; OpenSearch Serverless alone adds ~₹0.57M a year and pushes every option above I8 | Replace I8 with ₹0.89 variable + ₹0.22M a year fixed. Turn on cost-per-break logging from the first run (O2) |
| **R3** | **Security** (the W3 lens) | Make B's security case match A's: **the model chooses no tools**; untrusted email text goes only as data into the extract and draft nodes; guardrails (prompt attack + account-number masking) on both prompt nodes; the call-back step is required for email SSI changes | B already scores 4: injected text cannot trigger actions, only change a draft that four-eyes reviews. The gap to A is the outbound draft | Walk Compliance and InfoSec (Arjun) through the flow diagram and the 6 injection cases **before** Sprint 3. G1–G5 checked on every run; any single breach stops the release |
| **R4** | **Adoption** (the W2 lens) | Every draft editable; every proposal shows its sources (trade, SSI row, SOP section) and the compare result. Frame the pilot as **capacity for the 15% growth**, not headcount | Ops lead: "if they can't change the wording, they won't use it"; the headcount fear | Ops lead tries 10 breaks in the Sprint 2 demo (A4); track the G7 edit rate and P2b review minutes weekly |
| **R5** | **Feasibility** (the W1 lens) | Managed Flows, KB and Guardrails, plus 4 small Lambdas. Use mock read-only APIs for trade capture and SSI in the pilot. Do not build a tool-calling loop | B scores 4 vs C's 2; a fixed path can be tested on the 300-ticket golden set with single runs | Close U5 (SOP owner) before KB ingestion in Sprint 2, and U8 (queue API) by Sprint 2. Both block A and C as well |

### When to revisit C (agent)

C stays on the roadmap for **messy breaks**: mixed types, forwarded threads and corporate
actions. Move it forward only on evidence:

| Trigger | Measured where | Then |
|---|---|---|
| B leaves ≥ 20% of in-scope breaks without a usable proposal because the path does not fit (not because of data gaps) | P2 coverage and the "no proposal" reason in the audit log | Prototype C for that share only, behind B's router |
| Corporate-action breaks: cited answers grounded < 90% (Q2), or analysts still spend most of the time gathering | Golden-set Q&A, timed sample | Rung 3 (fixed lookups) first, then C with an approval gate |
| C's all-in cost falls to ≤ ₹3.50 a break (prompt caching confirmed in Agents, or a smaller orchestration model passes the evals) | 1.7 sensitivity, eval results | Re-score cost (2 → 4). C still needs better feasibility and security scores to beat B |

### What I will confirm on Day 5

1. **The weights:** each stakeholder ranks the five criteria (a 2-minute exercise). Replace the
   **A** weights in M3 and re-run M4.
2. **The W3 result:** take R3 to Compliance and InfoSec and ask directly: *"With these controls,
   is B acceptable for the pilot?"* If not, the fallback is **A for the pilot, with B in
   Sprint 3**. That costs about ₹0.1M a year more and moves P1 less.
3. **Scores to firm up with data:** B's fit (P2 coverage on the golden set) and A's fit (how
   many minutes cited SOP answers really save, from a timed sample of 10 breaks).
