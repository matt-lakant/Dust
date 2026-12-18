# Sync health desk (Frame)

A standing Frame with a backend, built once in the Dust conversation "Sync Health Desk Check" and changed there by prompt. The SyncHealth agent does not build it. Dust's GitHub Action does not sync Frames, so this file describes it; it is not a copy of its code.

## What it shows

- **Desk tab** (one screen): sync check (status, source and Dust index versions, lag), incident banner with "Reply to all", affected tickets (organization, tier, connectors, failure mode, what is still missing; Enterprise first), drafts in tabs (one per ticket, status page, service email).
- **Configuration tab**: a diagram of the agent's set-up, the agent table (agent, client tier, model, data source, tools, desk database, skill, knowledge, approval, runs, versioning) and the written note.

## Functions (run on Dust's servers when someone uses the Frame)

| Function | Tools | Writes |
|---|---|---|
| Run check | Google Drive (read), data source listing and read (read), Jira search (read) | the desk database |
| Post to ticket | Jira create comment, behind Dust's approval prompt | one Jira comment |
| Post to all linked tickets | Jira create comment, one per kept ticket, each behind the approval prompt | Jira comments |
| Send service email | Outlook send mail (stake High: always asks), to the client's contacts only | one email per client |
| Save | none | the desk database |

## Database `health`

`health_state`, `contacts` (test aliases), `agent_runs`, `agent_drafts`, and the shared reply tables. The SyncHealth agent writes `agent_runs` and `agent_drafts` from its own conversation with `dsbx db query health --frame <frame file id>` (row inserts only).

## Verified on 2026-12-18

- Another conversation can read the database and write rows; creating a table there is refused ("DDL is forbidden in query mode"). Tables are created from the Frame's own conversation.
- Download offers PDF, PNG and "Source (.zip)": code only, without the database. No import of a Frame was found.
- The Edit button (pencil) changes fixed text only; the code view is read only. Everything else is changed by prompt in the Frame's conversation.
- After a prompt edit, the stored check result once showed "UNKNOWN, tool error" until the next Run check: press Run check after each change.

## Apply by hand

Nothing to apply on merge: this file is reference only.
