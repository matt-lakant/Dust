# Dust Support Triage agent: test log

Date: 2026-12-08 (17:15 to 18:30, Paris). Workspace: Dust Free plan (500 credits), workspace `scdFwGV42H`, user matt.cornet. Agent: **@SupportTriage** (Dust refuses spaces in agent names).

## Setup

| Item | What was done |
|---|---|
| Ticket source | Jira Service Management project IDAD (lakant.io test queue), through the existing "jira Lakant" Dust tool. Not customer tickets: lakant.io never had clients. |
| Contact reasons | Read the 73 open IDAD tickets in Jira; kept the 19 whose summary does not start with "update ticket", "Issue with the application", "Test" or "TEST". 6 reasons came out of them. |
| Reasons vs Jira | Matt chose to use the Jira request types as the contact reasons, not a new field. Claude Code checked the lakant.io code first: safe if renames keep the IDs (code uses IDs and loads types from Jira). |
| Jira changes | Enhancement renamed **Coverage request** (ID 27); Question renamed **How-to question** (ID 28, portal default); **Data request** added (ID 30, work type Question, portal group Common Requests, same form fields as Coverage request). Current request type read from field `customfield_10010`, not the work type. |
| Knowledge | Dust folder "Support KB" (Company Data space), 4 pages written by Matt from the repos: delivery schedule, data quality checks, data requests and coverage, support portal. Removed from the Dust copy: a note on the retry endpoint's missing staff check. Added after run 1: "weights of an index sum to 100% on every data date". |
| Jira tool | 22 actions come with the tool; Dust cannot remove single actions per agent. 15 read actions run automatically; 7 write actions (comment, transition, create, update, issue link x2, attachment) ask for confirmation, setting "Low". Agent instructions: read only during triage, write only when the user asks in the conversation for one named ticket. |
| Access | Agent unpublished (editors only). Credit checkpoint alert left on. |

Instruction versions: `dust_support_triage_instructions_v1.md`, `_v2.md`, `_v3.md` (this folder).

## Test set

10 most recent IDAD tickets, with IDAD-79 in place of IDAD-88 (duplicate of IDAD-89) so that a Defect case is included: IDAD-105, 103, 101, 100, 99, 96, 89, 83, 82, 79. None is an outage, security, billing or angry-customer ticket: those handoff rules were not tested.

## Run 1 (instructions v1)

18 credits, 53 seconds. Nothing written to Jira (checked: no IDAD ticket updated).

| Ticket | Current type | Suggested | Conf. | Output | Matt's verdict |
|---|---|---|---|---|---|
| IDAD-105 Time series delayed | Delay | Delay | Med | Asks for the data date | Bad draft: use the ticket creation date as data date |
| IDAD-103 Incorrect weight calculation | Quality Issue | Quality Issue | Med | Asks for data date and expected total weight | Bad draft: creation date; total weight is always 100% |
| IDAD-101 USA 500 composition on 1 month | Quality Issue | Data request | Med | Asks for the date range | Bad draft: one month from the creation date |
| IDAD-100 PR incorrect on Europe 300 | Quality Issue | Quality Issue | Med | Asks for data date and expected PR | OK to ask for expected PR |
| IDAD-99 ISIN codes | Quality Issue | Quality Issue | Med | Asks for data date, correct ISIN, other indices affected | OK to ask for the ISIN; do not ask for other indices |
| IDAD-96 What about adding ts | Quality Issue | Coverage request | Med | Asks which index, currency, return type | OK |
| IDAD-89 Checking payload… | Quality Issue | None | Low | HANDOFF | (not graded) |
| IDAD-83 Testing ticket creation… | Quality Issue | None | Low | HANDOFF | (not graded) |
| IDAD-82 "<name> should be the author" | Quality Issue | None | Low | HANDOFF | (not graded) |
| IDAD-79 "<Reporter B> cannot see new tickets" | Quality Issue | Defect | Med | Asks if he can sign in, any error message | OK |

Observed: all 10 request types plausible; the current type differs from the suggested one on 6 of 10 (3 of the 7 non-test tickets are filed as "Quality Issue" but are a data request, a coverage request and a defect). All 7 drafts were questions only, no acknowledgement, no KB fact used.

General rules from Matt: customers say "tickets"; when a data date is needed, assume the ticket creation date.

## Change after run 1 (v2)

- Defaults: data date = ticket creation date; data request window = the month ending on the creation date; do not ask for an expected value the KB gives; do not ask about other indices.
- Drafts: acknowledge, say what support will check, then ask only for what is missing; say "ticket".
- Medium confidence redefined: a missing detail with no default.
- KB page 2: weights sum to 100%.

## Run 2 (instructions v2)

19 credits, 64 seconds. Nothing written to Jira.

| Ticket | Run 1 | Run 2 |
|---|---|---|
| IDAD-105 | Med, asks data date | **High**, no question, data date 26 August 2025 named |
| IDAD-103 | Med, asks date and expected weight | **High**, no question, states weights should sum to 100% |
| IDAD-101 | Med, asks date range | **High**, no question, window 12 March to 11 April 2025 named |
| IDAD-100 | Med, asks date and expected PR | Med, asks only for the expected return level |
| IDAD-99 | Med, asks date, ISIN, other indices | Med, asks only for the correct ISIN |
| IDAD-96 | Med, draft (verdict OK) | **Low, HANDOFF** ("unclear whether Euro 50 time series, F.A.Z. Index, or both") |
| IDAD-89, 83, 82 | Low, HANDOFF | Low, HANDOFF |
| IDAD-79 | Med, asks sign-in and error | **High**, no question, says support will check portal access |

Result: the 4 drafts Matt marked bad no longer ask for anything the defaults cover; the 2 drafts he marked OK keep only the question he approved. Regression: IDAD-96 moved from an approved draft to HANDOFF.

Side note: in run 2 the agent enabled Dust's "Computer" skill on its own to read the Jira tool's long output from a file.

## Change after run 2 (v3, Matt's request)

Greeting with the reporter's first name, thank-you for the ticket, "you" to the reporter, say why a detail is asked, close with "We will update this ticket once we have checked." and "Kind regards, Lakant Support".

## Run 3 (instructions v3, 7 tickets that get a draft)

17 credits, 49 seconds. Nothing written to Jira.

| Ticket | Conf. | Output |
|---|---|---|
| IDAD-105 | High | "Hello <Reporter A>," thanks, check delivery status for 26 August 2025, update line, sign-off |
| IDAD-103 | High | "Hello Matt," thanks, check weights for 10 June 2025, weights should sum to 100% |
| IDAD-101 | High | "Hello <Reporter C>," thanks, composition for 12 March to 11 April 2025 |
| IDAD-100 | Med | "Hello <Reporter C>," asks expected price-return level "so we can compare it with what we delivered" |
| IDAD-99 | Med | "Hello Matt," asks the correct ISIN, same reason given |
| IDAD-96 | Low | HANDOFF (same as run 2) |
| IDAD-79 | High | "Hello <Reporter B>," now written to the reporter as "you" (run 2 named him in the third person) |

## Comparison

| | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| Drafts | 7 | 6 | 6 |
| High confidence | 0 | 4 | 4 |
| Drafts asking a question the defaults cover | 4 | 0 | 0 |
| Drafts approved by Matt | 3 of 7 | not graded | not graded |
| HANDOFF | 3 (tests) | 4 (tests + IDAD-96) | 1 of 7 run (IDAD-96) |
| Credits | 18 | 19 | 17 |

Total credits used on 2026-12-08: about 80 of 500 (including 2 exploratory Jira reads of 11 and 4 credits).


## Run 4: demo flow (instructions v4, 18:52 to 18:55)

Changes (Matt, 18:42 to 18:49): stop refining; show replies going to clients and a manual path for handoffs, without modifying Jira. IDAD-96 goes to a person.

- Rule added: a coverage request naming more than one index is a HANDOFF.
- Each draft ends with "Ready to send to <first name> on <key>. Waiting for approval: say 'send <key>'". On "send <key>", the agent calls Create comment once and Dust shows its approval prompt with the exact comment and ticket.
- Each HANDOFF gets a handoff note (reason, customer asked, missing, owner Support Team, next step) and a proposed routing: assign to Matt Cornet (only assignable user in IDAD; no "Support Team" group exists in Jira) and add the label support-handoff. On "route <key>", the agent calls Update issue once, behind the same approval prompt.
- After triage, the agent builds a Frame "Handoff board": one card per handoff, status "Waiting for routing approval". Skill "Create Frames" added to the agent.
- If the user declines: "Not sent: approval declined. Jira unchanged."

| Step | Result | Credits |
|---|---|---|
| Triage IDAD-105, 100, 96, 89, 82 | 2 drafts "Ready to send" (105, 100); 3 HANDOFF (96 scope, 89 praise only, 82 empty); Handoff board Frame with 3 cards | 20 |
| "send IDAD-105" | Approval prompt "Add comment on Jira", details show the full reply and IDAD-105. Declined. Agent: "Not sent: approval declined. Jira unchanged." | 2 |
| "route IDAD-96" | Approval prompt "Update Jira issue", details show labels (existing + support-handoff) and assignee Matt Cornet. Declined. Same answer. | 5 |

Check after the run: no IDAD ticket updated in the last 2 hours.

Total credits on 2026-12-08: about 107 of 500.

Demo script: triage 5 tickets → show the Handoff board → "send IDAD-105" → open the approval details → Decline ("in production I approve here") → "route IDAD-96" → same. Never click "Allow once" or "Always allow" during the demo: either one writes to Jira.

## Run 5: Support desk app (instructions v5, 21:49 to 21:53)

Change (Matt, 21:46): typing "send"/"route" is not how a support agent works; one board with all tickets and action buttons instead. Workspace check: Admin > Governance > "Frames with backends" is on (everyone can create).

- The agent builds a Frame app "Support desk" with a backend: counts (ready to send, handoffs, type mismatches), a ticket queue table (key, created, summary, reporter, suggested and current type with mismatch flag, confidence, status), and a detail panel.
- Draft: editable reply, "Save edits", "Send reply", facts relied on. Handoff: handoff note and "Route to Support Team".
- Backend: a database keeps status and edited replies; functions send-reply and route-ticket call `tools.call("jira Lakant", "create_comment" | update)` with `userIdentity: workspace_user_required`; on error or decline the status becomes "Not sent: approval declined".
- Typed "send/route" commands kept as a fallback.

| Step | Result | Credits |
|---|---|---|
| Triage IDAD-105, 100, 96, 89, 82 and build the app | 3 min 17 s. 2 ready to send, 3 handoffs, 3 type mismatches. App renders; selecting IDAD-105 shows the editable reply and Send reply. | 19 (plus function runs) |
| "Send reply" click | Not tested by Claude: the click was blocked by Claude's safety check, because if no approval prompt appeared the click would post to the customer. Source code read instead: the button goes through the Jira tool. Dust documentation: tool approvals appear over the Frame. To be tested by Matt, with Decline. | |

## Open points

- IDAD-96: decided by Matt, goes to a person (rule added in v4).
- Write actions on the Jira tool raised to "High" by Matt's decision (done 2026-12-08, see `reference/tools/jira-lakant.md`).
- Handoff rules for outage, security, billing and angry customers are untested: no such ticket in the queue.
- The Dust KB copy differs from Matt's source files: one line removed, weights line added. Internal routes, tables and scripts removed before the repository went public (2026-12-11).
- Reporter names come from Jira display names: a display name made of initials gives a greeting with those initials.

## Run 6: configuration changes through pull requests (2026-12-09, 06:40 to 07:17)

Goal: anyone on the support team changes the Support set-up from Dust, and the change is reviewed on GitHub before it reaches Dust.

Set-up, each step merged by Matt as a pull request:

| PR | Change | Sync result |
|---|---|---|
| #1 | KB pages moved to `knowledge/` + knowledge sync (upsert and delete through Dust's document API); skill "Support config change"; README with the PR flow | Dry run on the PR: 4 updates, 0 deletes. On merge: knowledge 4 pages replaced in place (no duplicate); skills imported 1 |
| #2 | Agent SupportConfig (GitHub MCP server tool + the skill) | Agents imported 1, updated 1. Found afterwards: the agent had no tool |
| #3 | Fix: `mcp_server_name: github-mcp-server` | Agents updated 2. Export shows the GitHub tool attached |

Finding from #2: the import silently dropped a tool named by its display name ("GitHub MCP server"). It matched once given Dust's internal server name. The Jira tool works by display name because it has a custom name in Dust. Inferred rule, not documented by Dust: name the tool view's custom name if it has one, else the server name; check the export after each new agent.

End-to-end test (conversation "Support KB Review Date"):

| Step | Result | Credits |
|---|---|---|
| Request: add "Last reviewed: 2026-12-09" under the title of `knowledge/4-support-portal.md` | First use: Dust asked Matt to connect his GitHub account to the tool (done by Matt). SupportConfig read the file from main, checked open PRs (none on this file), showed a one-line diff and asked for "go" | 8 |
| "go" (Matt) | Branch `support-config/2026-12-09-date-support-portal`, one commit, PR #4 "kb: date Support Portal review"; read back the PR and confirmed it changes only that file; "Waiting for review" | 22 |
| PR #4 review | Dry run on the PR green | |
| Merge (Matt) | Knowledge sync green; page 4 in Dust now starts with "Last reviewed: 2026-12-09" (checked through Dust's document view) | |

Commits and the PR are authored by matt-lakant (the requester's own GitHub account), not by a bot.

Open points from run 6:

- Approval prompts on the GitHub writes: confirmed by Matt. Dust asked for approval before the branch, the commit and the PR, and Matt approved each.
- Each knowledge run re-uploads all 4 pages, changed or not. Fine at 4 pages; skip unchanged pages if the KB grows.
- `main` has no branch protection (needs a paid GitHub plan for a private repo): the PR rule is a convention. SupportConfig cannot merge (action off).
- Not synced, by design or by Dust's API: tool approval levels, triggers, Frames, Jira request types, archiving agents or skills.

## 2026-12-20: SyncAlert (Exercise 4)

Agent built in Dust, then exported here (`agents/agent-sync-alert.yaml`). Trigger: custom webhook, sent from Postman with `reference/sync-alert/alert-payload.json`.

| Run | Result |
|---|---|
| 17:51 | Webhook received; run refused: workspace out of credits. Credits added by Matt. |
| 17:55 (instructions v1) | Scope correct (64 errors, 12 workspaces, 08:42:00 to 08:56:59 UTC, no other connector). Fixed its own timestamp query. Misses: name used the connector id ("google_drive: delayed sync"), approval prompt summarised the body, impact minor instead of major, kept working after approval. Approved to test posting; incident posted, then resolved by hand. |
| 18:06 (instructions v2) | All fixes held: "Google Drive: delayed sync", major impact, full body shown before approval, stopped after posting with the link. 45 seconds, one approval. Incident left open on the demo page for the review. |

Changes after the runs: display-name mapping, explicit impact step, full draft before approval, stop after posting, timestamp format in the table description (v2); "Before calling Create incident" wording and model pinned to GPT 5.6 Luna, high reasoning, the model the Standard tier used in both runs (v3).
