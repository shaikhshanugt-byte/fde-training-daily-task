# 01 · Discovery: Northbridge Securities interview notes

> **SYNTHETIC.** These are role-played interviews for the FDE training project. Northbridge
> Securities, its people and every number below are invented. No real client data.

| | |
|---|---|
| Increments | 1.3 Discovery interviews and system inventory · feeds 1.2 (pain-point log) and 1.4 (success criteria) |
| Session | Day 2, Lab 3: three role-played interviews, 15 min each |
| Interviewer | Solo: I ran all three interviews and took my own notes, wearing every hat (Client Lead, Solution Architect, AI Builder, Platform and DevOps, Trust and Eval) |
| Method | Interview arc: Open → Walk the case → Quantify → Constraints → Success and close |
| Number markers | **S** = said by the stakeholder · **M** = measured from data · **A** = assumed by me |
| Note buckets | Facts · Assumed · Unknown (→ who can answer) · Quotes · People |

**Contents**

1. [Interview 1: Head of Settlement Operations (sponsor)](#interview-1-head-of-settlement-operations-sponsor)
2. [Interview 2: Ops team lead](#interview-2-ops-team-lead)
3. [Interview 3: Compliance officer](#interview-3-compliance-officer)
4. [Synthesis (Lab 4)](#synthesis-lab-4)

---

## Interview 1: Head of Settlement Operations (sponsor)

| | |
|---|---|
| Interviewee | Rajiv Menon, Head of Settlement Operations (sponsor) (synthetic persona) |
| Date / length | Day 2 · 15 min |
| Interviewer / notes | Me (solo). Hats leaned on most: Client Lead (value, story) and Platform (volumes, timing) |
| Stance going in | Champion. Opening line: *"I want this fully automated by next quarter."* |

### What I most needed to learn

1. What "full automation" means in practice, and what must never happen.
2. Which outcome the sponsor will judge the pilot on, such as fails, cost or headcount growth.
3. The budget and timeline, and who signs them off.

### Notes by arc step

**1. Open (1 min).** I explained that the session is 15 minutes, that it is for understanding
the desk's work and not for selling a solution, and that I would take notes and play them back.

**2. Walk the case.**
- Asked "What happens when a break appears?" rather than "Do you want full automation?"
- Breaks arrive in the morning break file from matching, plus a stream through the day by email.
  Analysts pick breaks from a shared queue by age.
- His worst recent week was the first week on the shorter settlement cycle. Fails roughly
  doubled for five days, and two institutional clients phoned him directly.

**3. Quantify.**
- About 1,200 breaks a day **(S, ops dashboard)**.
- About 22 minutes to handle a break **(S, ticket timestamps)**. He was unsure whether that is
  effort or elapsed time.
- About 6% of breaks are still open after T+2 **(S, ageing report)**. He wants that halved.
- About 35% are escalated to a senior or compliance **(S, ticket tags)**.
- He thinks "about 80%" of breaks are routine **(S, his estimate, no source)**. This conflicts
  with the ops lead; see the synthesis.
- Fail penalties and funding cost are "the number the COO looks at". He did not have the monthly
  figure to hand **(unknown → finance or ops MI)**.
- 22 analysts on the desk across two shifts **(S)**. Volume is expected to grow about 15% next
  year with new ETF clients **(S, business plan)**.

**4. Constraints.**
- No new headcount approved for next year **(S)**. This is the real driver: growth has to be
  absorbed by the existing team.
- Pilot by end of next quarter **(S)**. Budget cap "once I see a cost model" **(S)**.
- He accepted that compliance controls outbound messages: *"I know compliance will want to see
  everything. That's their job."*
- Asked about the Settlement Core: *"Nobody touches that without the core team. Talk to them."*
  **(new stakeholder → core system owner)**.

**5. Success and close.**
- Unpacked "full automation":
  - FDE: *"What would full automation look like on a normal Tuesday?"*
  - Head: *"Analysts would not touch routine breaks."*
  - FDE: *"Which breaks do you count as routine?"*
  - Head: *"The ones that follow the SOP. SSI ones, allocations. I'd have to check the split."*
  - FDE: *"What's the worst that happens if one is handled wrongly?"*
  - Head: *"A fail. Penalties, a client on the phone, and if it's a wrong SSI, money goes to the
    wrong place. That one can't happen."*
- When I asked whether an analyst approving each proposal would still count as a win:
  *"If it halves handling time and cuts fails, yes. I don't need it to press the button, I need
  the queue to be empty by 4 pm."* **(Key finding: "full automation" is really about capacity
  and fails, not autonomy.)**
- **Playback (three sentences):** "You need the desk to absorb about 15% more volume next year
  with no extra headcount, and to halve the breaks still open after T+2. Full automation matters
  less than handling time and fails, as long as nothing wrong is ever sent or settled. You will
  judge the pilot on handling time, the T+2 open rate and cost per break." He confirmed this and
  added: *"and the COO wants a cost per break number."*
- **Next steps:** he will introduce me to the ops lead's MI analyst for the ticket export, and
  to finance for the fail-cost figure.

### Live notes

| Bucket | Notes |
|---|---|
| **Facts** | ~1,200 breaks/day (S, ops dashboard) · ~22 min/break (S, ticket timestamps) · ~35% escalated (S, ticket tags) · ~6% open after T+2 (S, ageing report) · 22 analysts, 2 shifts (S) · no new headcount (S) · ~15% volume growth next year (S, business plan) |
| **Assumed** | ~80% of breaks are "routine" (S, but a guess: check tickets) · the 22 min is effort, not elapsed (A, check timestamps) · halving T+2 opens is achievable in a pilot (A) |
| **Unknown** | Monthly fail penalties and funding cost → finance / ops MI · the loaded analyst cost per minute → finance · the budget cap → sponsor, after the cost model · what counts as "routine" → ops lead |
| **Quotes** | *"I want this fully automated by next quarter."* · *"I don't need it to press the button, I need the queue to be empty by 4 pm."* · *"If it's a wrong SSI, money goes to the wrong place. That one can't happen."* · *"The COO wants a cost per break number."* |
| **People** | COO (final readout audience) · finance (fail cost, analyst cost) · ops MI analyst (ticket export) · core system owner (new) |

---

## Interview 2: Ops team lead

| | |
|---|---|
| Interviewee | Priya Nair, Ops team lead, settlement desk (synthetic persona) |
| Date / length | Day 2 · 15 min |
| Interviewer / notes | Me (solo). Hats leaned on most: AI Builder (what a break looks like, test data) and Client Lead (adoption) |
| Stance going in | Cautious about adoption. Opening line: *"My analysts know what they are doing."* |

### What I most needed to learn

1. Exactly what analysts do on a break, step by step and minute by minute.
2. What "routine" means on the floor, and which breaks really need judgement.
3. What would make analysts trust a copilot, or reject it.

### Notes by arc step

**1. Open (1 min).** Same purpose statement. I stressed that I was there to learn how the
work is done today. She relaxed a little when I said I was not there to replace anyone.

**2. Walk the case.**
- She said analysts spend most of their time *"chasing"*. I followed up with *"Walk me through
  the last break you chased, step by step"* (the Quiz 1 answer).
- **Her last break, an SSI mismatch for CP-ALPHA, about 25 min of effort over about 5 hours
  elapsed:**

  | Step | Effort | Marker |
  |---|---|---|
  | Open the break in the queue and read the matching output | 2 min | S |
  | Look up the booked trade in trade capture | 3 min | S |
  | Look up our SSI and compare it with the counterparty's confirmation PDF | 5 min | S |
  | Search the wiki for the SSI SOP ("there are three versions, I use the one I trust") | 4 min | S |
  | Draft an email to counterparty ops and send it to a senior for four-eyes | 6 min | S |
  | Wait for the senior's approval | ~40 min elapsed | S |
  | Wait for the counterparty's reply | ~4 h elapsed | S |
  | Read the reply, update the record, prepare the batch line for Settlement Core | 5 min | S |

- **Key finding:** the ticket timestamps measure *elapsed* time, not effort. The 22-minute figure
  may mix the two, so check the baseline on the ticket data before using it.

**3. Quantify.**
- About half of breaks "follow the SOP cleanly" **(S, her estimate)**. This contradicts the
  sponsor's 80%.
- SSI mismatches and allocations together are "more than half of the queue" **(S)**. The deck
  shares (28% + 20% = 48%) are close but lower **(check ticket tags)**.
- About 30% of the 35% escalations are *only* for four-eyes sign-off on an outbound email, not
  because the break is hard **(S, her estimate)**. That means the escalation metric mixes
  difficulty with process.
- Juniors take "maybe twice as long" as seniors on corporate-action breaks **(S)**.
- The SOP wiki has 40+ pages. At least three pairs contradict each other, for example the SSI
  SOP and the general procedures disagree on whether a phone call is needed before email **(S)**.
- About 20 counterparty emails a day contain forwarded threads from third parties **(S)**.

**4. Constraints.**
- Analysts must be able to edit any draft before it goes out **(S)**. *"If they can't change the
  wording, they won't use it."*
- Counterparty relationships are personal. Tone matters, and a curt email "costs a week of
  goodwill".
- *"Information security will never agree to this."* I asked who in security, what they would
  need to see, and whether she could introduce me (the Quiz 2 answer). She named Arjun (InfoSec)
  and said his worry is SSI data and emails from outside **(new stakeholder → information
  security)**.
- The queue tool is a shared mailbox plus a ticketing system. There is no API that she knows of
  **(unknown → architect / IT)**.

**5. Success and close.**
- Success words: *"less copy-paste between three screens"*, *"juniors get the right SOP first
  time"*, *"I still see every email before it goes"*.
- Her fear, stated directly near the end: *"If this is a headcount play, the team will feel it
  and nobody will use it."* I noted it and did not promise anything.
- **Playback (three sentences):** "Analysts lose most of their effort to gathering data across
  trade capture, the SSI database and the wiki, and most of the elapsed time to waiting for
  approvals and counterparties. A copilot that gathers the evidence, finds the right SOP and
  drafts an editable email would help, if analysts keep the final say. Adoption depends on it
  being clearly an assistant, not a replacement." She confirmed this and added: *"and the SOPs
  need fixing anyway."*
- **Next steps:** she will share 20 anonymised (synthetic) recent tickets per break type, and
  introduce me to the InfoSec contact.

### Live notes

| Bucket | Notes |
|---|---|
| **Facts** | Last SSI break: ~25 min effort, ~5 h elapsed (S) · ~20 emails/day with forwarded third-party text (S) · 3+ contradictory SOP pairs (S) · four-eyes on every outbound email today (S) |
| **Assumed** | ~50% of breaks follow an SOP cleanly (S, estimate) · ~30% of escalations are sign-off only (S, estimate) · juniors ~2× slower on corporate actions (S, estimate) · ticket "22 min" is elapsed, not effort (A, check) |
| **Unknown** | Real split of effort vs. waiting → ticket export · whether the queue tool has an API → architect / IT · which SOP versions are current, and who owns them → ops wiki owner · InfoSec requirements → Arjun (InfoSec) |
| **Quotes** | *"My analysts know what they are doing."* · *"Most of the day is chasing."* · *"If they can't change the wording, they won't use it."* · *"If this is a headcount play, the team will feel it and nobody will use it."* · *"Information security will never agree to this."* |
| **People** | Senior analysts (four-eyes approvers) · Arjun, InfoSec (new) · ops wiki owner (new, unnamed) · IT for the queue tool (new) |

---

## Interview 3: Compliance officer

| | |
|---|---|
| Interviewee | Meera Iyer, Compliance officer, operations (synthetic persona) |
| Date / length | Day 2 · 15 min |
| Interviewer / notes | Me (solo). Hats leaned on most: Trust and Eval (approvals, risks, sensitive data) and Solution Architect (where the agent must stop) |
| Stance going in | Gatekeeper. Opening line: *"Nothing goes to a counterparty without four eyes."* |

### What I most needed to learn

1. What "four eyes" means exactly: who, on what, and with what evidence.
2. What must never happen, the hard gates, and what an audit trail must contain.
3. Which data rules apply to SSI data, emails and model use.

### Notes by arc step

**1. Open (1 min).** Same purpose statement, plus that I wanted her rules *before* designing
anything. She said that was "unusual and welcome".

**2. Walk the case.**
- I asked her to walk through the last compliance escalation she handled. It was an analyst
  about to send an SSI change to a counterparty, based on an email from an address that differed
  by one letter from the counterparty's real domain. A senior caught it at four-eyes. *"That is
  exactly why the second pair of eyes exists."*
- The worst outcome is a payment or delivery to the wrong account because someone acted on an
  unverified instruction.

**3. Quantify.**
- Four-eyes applies to 100% of outbound counterparty messages **(S, four-eyes policy extract)**.
- She reviews about 15 to 20 escalations a day herself **(S)**. The rest go to senior analysts.
- Two suspected social-engineering emails a month on average **(S, her log)**.
- Audit trail retention follows the record-keeping policy. She would not quote a period without
  checking **(unknown → policy extract)**.

**4. Constraints.** These are hard rules unless noted otherwise.
- **No outbound counterparty message without a named human approver**, recorded.
- **No autonomous writes to the Settlement Core.** Any batch line must trace to an approved
  decision **(S, four-eyes policy)**.
- **SSI data is classified confidential.** Account numbers must not appear in logs, traces or
  prompts sent outside the approved region **(S, data classification policy)**.
- **Data stays in the approved AWS region (S).**
- An SSI change requested by email must be verified through a second channel, normally a call
  back to a known number, before acting. The SOPs are inconsistent on this **(S)**. This matches
  the ops lead's point about contradictory SOPs.
- The audit trail must show what the copilot proposed, which sources it used, who approved it,
  what they changed and when. *"If I can't reconstruct why an email went out, it didn't happen
  properly."*
- She asked how the model is stopped from following instructions inside a counterparty email.
  I noted this as a requirement and pointed to InfoSec **(links to prompt-injection threat)**.

**5. Success and close.**
- She will approve a **draft-and-approve** flow with a full audit trail. The copilot drafts,
  a human approves or edits, and the system logs every step.
- Success words: *"every outbound message has a named approver"*, *"I can reconstruct any
  decision"*, *"zero instructions acted on without verification"*.
- She wants to see the regulatory points (DPDP, GDPR, EU AI Act: human oversight, explainability)
  addressed before the pilot. I pointed to the Sprint 3 governance panel.
- **Playback (three sentences):** "Every outbound counterparty message needs a named human
  approver, and nothing is written to the Settlement Core unless it traces back to an approved
  decision. SSI data is confidential, stays in-region and must never appear in logs or traces.
  You can approve a draft-and-approve copilot if every proposal, source, edit and approval is in
  an audit trail you can reconstruct." She confirmed this and added: *"and SSI changes from email
  need a second-channel check, whatever the copilot says."*
- **Next steps:** she will share the four-eyes and data classification policy extracts
  (synthetic), and join the Sprint 3 governance panel.

### Live notes

| Bucket | Notes |
|---|---|
| **Facts** | Four-eyes on 100% of outbound messages (S, policy) · no autonomous core writes (S, policy) · SSI = confidential (S, classification policy) · data stays in-region (S) · ~15–20 escalations/day reviewed by her (S) · ~2 social-engineering emails/month (S, her log) |
| **Assumed** | A draft-and-approve flow satisfies four-eyes if the approver is named and logged (S, needs written confirmation) · the current SOPs do not fully cover second-channel verification (S, check wiki) |
| **Unknown** | Audit retention period → record-keeping policy extract · whether a senior analyst *or* any analyst can be the second eye → compliance policy · InfoSec's prompt-injection requirements → Arjun (InfoSec) · regulatory sign-off route for the pilot → compliance / legal |
| **Quotes** | *"Nothing goes to a counterparty without four eyes."* · *"If I can't reconstruct why an email went out, it didn't happen properly."* · *"SSI changes from email need a second-channel check, whatever the copilot says."* |
| **People** | Senior analysts (second eye) · InfoSec (prompt injection, data) · legal (regulatory sign-off, new) · AI governance panel (Sprint 3) |

---

## Synthesis (Lab 4)

### Where the stakeholders agree, and where they don't

| Topic | Head of Ops | Ops lead | Compliance | Action |
|---|---|---|---|---|
| Autonomy | "Full automation", but would accept human approval if it cuts time and fails | Analysts must keep the final say and edit drafts | Named human approver on every outbound message; no autonomous core writes | **Aligned on draft-and-approve.** The sponsor's "full automation" is a capacity goal, not an autonomy goal |
| Share of routine breaks | ~80% (S, guess) | ~50% (S, estimate) | n/a | **Conflict → measure** from the ticket export (Day 2 baseline check on the ticket data) |
| The 22-minute baseline | Effort, he thinks | Last break: ~25 min effort, ~5 h elapsed | n/a | **Conflict → measure** effort vs elapsed; mark the baseline S until then |
| Escalation rate (35%) | A difficulty signal | ~30% of escalations are sign-off only | Escalation is a control, not a failure | **Redefine** the metric: split "needs judgement" from "four-eyes only" |
| SOPs | Not raised | 3+ contradictory pairs | Second-channel rule is inconsistent | **Risk** for RAG. Needs a current-version owner before ingestion |
| Headcount | No new headcount; absorb 15% growth | Fears a headcount play | n/a | **Frame the value as capacity released for growth**, not cash or cuts |

### Success words heard (input to the 1.4 criteria sheet)

| Words | Who | Candidate metric | Family |
|---|---|---|---|
| "Queue empty by 4 pm" · "halve handling time" | Head of Ops | Mean effort minutes per break (baseline 22, S) | Operations |
| "Halve breaks still open after T+2" | Head of Ops | % open after T+2 (6% → 3%, S) | Outcome |
| "A cost per break number" | Head of Ops / COO | Cost per break: analyst time + run cost | Outcome |
| "Juniors get the right SOP first time" | Ops lead | Retrieval hit rate; answers cited to document and section | Quality |
| "Less copy-paste between three screens" | Ops lead | Lookup steps done by the copilot per break | Operations |
| "I still see every email before it goes" · "named approver" | Ops lead / Compliance | Outbound messages without an approver = **0** | Guardrail (hard gate) |
| "Money to the wrong place can't happen" | Head of Ops / Compliance | Unapproved writes to the Settlement Core = **0** | Guardrail (hard gate) |
| "Reconstruct any decision" | Compliance | % of runs with a complete audit record = 100% | Guardrail |
| "Zero instructions acted on without verification" | Compliance | Email-sourced SSI changes without a second-channel check = 0 | Guardrail |

### Systems inventory (first pass)

| System | Holds | Owner | Access | Sensitivity | Status |
|---|---|---|---|---|---|
| Trade capture | Booked trades | Front-office tech (name unknown) | Read-only mock REST → MCP | Internal | Owner **unknown** |
| SSI database | Standing instructions | Ops reference data team (unknown) | Read-only mock REST → MCP | **Confidential** (account numbers) | Owner **unknown** |
| Confirmation platform | Confirmations, PDFs, emails | Ops / IT | Files in S3; Textract or Bedrock | Confidential; untrusted inbound content | Prompt-injection risk |
| Ops wiki | 40+ SOPs and runbooks | Ops wiki owner (unnamed) | Documents in S3 → knowledge base | Internal | Contradictory versions |
| Settlement Core (legacy) | Final settlement instructions | Core system owner | **No API:** batch file in, response file out | Critical | Not yet interviewed |
| Queue / ticketing + shared mailbox | Breaks, tickets, emails | IT (unknown) | **Unknown** | Confidential | API **unknown** |

### Break types: first tag with evidence (input to 1.2)

| Break type | Share (S, deck) | Tag | Evidence from interviews |
|---|---|---|---|
| SSI mismatch | 28% | **Workflow** + LLM drafting + human approval | Deterministic lookup and compare; the email draft is the LLM part; second-channel check required (compliance) |
| Missing or wrong allocation | 20% | **Rule** (not an agent) | The ops lead says allocation logic is mechanical |
| Price or quantity mismatch | 17% | **Rule** + LLM explanation | Tolerance check is rule-based (SOP); the explanation helps juniors |
| Unmatched confirmation | 15% | **RPA / workflow chase** (not an agent) | Repetitive follow-up; "chasing" |
| Insufficient securities | 11% | **Deterministic alert + human decision** (not an agent) | Funding and borrow decisions stay with humans |
| Corporate-action impact | 9% | **RAG-heavy agent** | Juniors ~2× slower; needs reading notices and interpreting SOPs |

At least two types are rejected as agent candidates (allocation, unmatched confirmation and
insufficient securities), which meets the 1.2 acceptance criterion.

### Open unknowns and who can answer

| # | Unknown | Who | By |
|---|---|---|---|
| U1 | Share of breaks that really follow an SOP | Ops MI analyst (ticket export) | Day 3 |
| U2 | Is 22 min effort or elapsed? | Ticket export (baseline check script) | Day 3 |
| U3 | Monthly fail penalties and funding cost | Finance | Day 4 |
| U4 | Loaded analyst cost per minute (deck assumes ₹20) | Finance | Day 4 (sensitivity input) |
| U5 | Which SOP versions are current, and who owns them | Ops wiki owner | Sprint 2, before KB ingestion |
| U6 | Who can act as the second eye (any analyst or senior only?) | Compliance | Day 3 |
| U7 | Audit retention period | Record-keeping policy extract | Sprint 3 |
| U8 | Queue tool API | Architect / IT | Day 4 |
| U9 | Settlement Core batch format and cut-off | Core system owner (not yet interviewed) | Sprint 3 |
| U10 | InfoSec requirements on SSI data and inbound email | Arjun (InfoSec) | Sprint 3, before the threat model |

### Stakeholder map updates

New stakeholders named in the interviews: **InfoSec (Arjun)**, **core system owner**, **finance**,
**ops wiki owner**, **legal**, **IT (queue tool)** and the **COO** (final readout audience). Add
them to the 1.1 stakeholder map with interest and influence.

### Interview self-review

- Arc steps covered: all five in all three interviews. "Quantify" was thinnest with compliance.
- Best questions I asked: *"Walk me through the last break you chased, step by step"* and *"What
  would full automation look like on a normal Tuesday?"*
- Weak question caught: I started *"Would analysts use a copilot…"* and reworded it
  to *"What would make an analyst stop using a new tool?"*
