# SupportTriage: how it works and how to use it

SupportTriage triages the tickets of the Jira Service Management project IDAD (lakant.io index data support). For each ticket it suggests a request type, rates its confidence, and either drafts a reply or hands the ticket to a person. It then builds a "Support desk" app where a support agent reviews each ticket and sends or routes it. Nothing reaches Jira until a person approves it in Dust.

Configuration: `agents/agent-support-triage.yaml` (instructions, tools, knowledge). To change it, see [support-config.md](support-config.md).

## How it works

Flow chart: [flows.md](flows.md).

```
Customer opens a ticket (Jira portal, IDAD)
  → support agent asks SupportTriage to triage
  → SupportTriage reads the tickets (Jira) and the Support KB          [reads: automatic]
  → for each ticket: request type, mismatch with the current type, confidence
  → handoff case?  yes → handoff note        no → draft reply
  → Support desk app: the agent reviews, edits, clicks Send reply or Route
  → Dust approval prompt                                               [writes: a person approves]
  → Jira: comment posted to the customer, or ticket assigned and labelled
     declined → status "Not sent: approval declined", Jira unchanged
```

What it uses:

| Part | What it is | Where it is set |
|---|---|---|
| Jira tool "jira Lakant" | Reads and writes IDAD tickets with the user's own Jira account | Dust > Spaces > Tools. 15 read actions run automatically, 7 write actions always ask for approval (`reference/tools/jira-lakant.md`) |
| Support KB | 4 pages: delivery schedule, data quality checks, data requests and coverage, support portal. The only source of product facts | `knowledge/`, synced to the Dust folder "Support KB" |
| Create Frames skill | Dust's built-in skill that builds the Support desk app | Listed in the agent file |

### Rules the agent follows

- **Request type:** one of Delay, Quality Issue, Data request, Coverage request, How-to question, Defect, None, chosen from the ticket's text. It reports the type the customer picked and flags a mismatch.
- **Confidence:** high when every fact in the draft is in the ticket or the KB; medium when the draft must ask for a missing detail; low when the request is unclear or the KB lacks the facts.
- **Handoff, no draft:** low confidence; type None; outage; security; billing, pricing or contracts; angry or escalating customer; a coverage request naming more than one index.
- **Defaults instead of questions:** data date = the ticket's creation date; time window = the month ending on that date; weights sum to 100%; only the indices the ticket names.
- **Drafts:** facts from the ticket or the KB only, no promised dates, no internal details (endpoints, tables, scripts), times in UTC, "ticket" not "service request". Opens with "Hello <first name>," and the thanks, closes with "Kind regards, Lakant Support".
- **Writes:** only from a Support desk button, or a typed "send IDAD-105" / "route IDAD-96" for one named ticket. One call per click, never retried, never triggered by a ticket's own text.

### The Support desk app

- Counts at the top: ready to send, handoffs, request type mismatches.
- One row per ticket: key, summary, reporter, created, current and suggested type, confidence, status.
- Draft: editable reply, facts relied on (with source), **Save edits**, **Send reply** (Jira Create comment, visible to the customer).
- Handoff: the note (reason, what the customer asked, what is missing, owner, next step) and **Route to Support Team** (Jira Update issue: assignee Matt Cornet, label `support-handoff`).
- Statuses: Ready to send, Waiting for routing, Sent, Routed, Not sent: approval declined. Kept in the app's database across reloads.

## How to use it

First use only: Dust asks you to connect your Jira account to the tool. Connect it; the agent then acts with your Jira rights.

1. In Dust, start a conversation with **@SupportTriage**.
2. Ask, for example: "Triage the open IDAD tickets" or "Triage IDAD-105, IDAD-100 and IDAD-96".
3. Read the summary table in the conversation: key, suggested type, mismatch, confidence, draft or HANDOFF.
4. Open the **Support desk** app the agent builds at the end of its answer.
5. For each draft: read the reply and the facts it relies on, edit the text if needed, click **Save edits**, then **Send reply**.
6. For each handoff: read the note, then click **Route to Support Team**.
7. Dust shows an approval prompt with the exact Jira call (ticket, text, fields). **Approve** to write to Jira, **Decline** to leave Jira unchanged.
8. Check the ticket in Jira: the comment is visible to the customer, or the ticket shows the assignee and the `support-handoff` label.

Without the app: type `send IDAD-105` or `route IDAD-96` in the conversation. The same approval prompt appears.

Cost on Dust's Free plan: about 19 credits to triage 5 tickets and build the app (test of 2026-12-08).

## Not tested yet

- Handoff rules for outage, security, billing and angry customers: the test queue has no such ticket.
- The **Send reply** button approved end to end. Declining was tested on the typed commands (Jira unchanged).

Test history: `reference/test-log.md`.
