---
name: Sync health runbook
description: Thresholds, failure modes, documented sync behaviour and message rules for stale, inconsistent or missing search results from connected sources. Used by the SyncHealth agent.
---

# Sync health runbook

Used by the SyncHealth agent. Covers stale, inconsistent or missing search results from connected sources.

## Failure modes

| Mode | What the customer sees | First thing to check |
|---|---|---|
| Stale | Recent or updated content is not returned; older content is. | Is the indexed version older than the source version, for an example document? |
| Missing | A file exists in the source, or appears in the data source list, and the agent finds nothing. | Is the document in a selected folder, within the size limit, with text? Then: is it indexed at all? |
| Inconsistent | The same question gives different results at different times. | Run the same search several times directly on the data source, outside an agent. Same documents each time: the variation comes from the model or the agent's query. Different documents: the index. |

## Documented sync behaviour (Dust public docs)

- Google Drive: changes reach Dust within a few minutes, deletions included. A first sync of a large drive can take more than a day.
- Confluence: about every 2 hours.
- Notion: new top-level pages are picked up once a day.
- The sync status shown to an admin covers the whole connection, not each document.
- Skipped files (size limit, no text, unsupported type) do not show as errors.
- An existing conversation can reuse earlier results: test in a new conversation.

## Canary thresholds

- Google Drive canary rewritten about every hour by a script: a time (`updated_at_utc`) and a version (`sequence`).
- Lag: 0 when the indexed sequence equals the live sequence; otherwise the time of the check minus the live `updated_at_utc`. Never subtract the two `updated_at_utc` values.
- Status, first match wins:
  - UNKNOWN, tool error: a read failed.
  - UNKNOWN, source stopped: the live canary is more than 2 hours old. The script stopped; the check proves nothing about sync.
  - RED, missing: the canary is not in the index.
  - GREEN: lag under 15 minutes.
  - AMBER: lag from 15 minutes to under 2 hours.
  - RED, stale: lag of 2 hours or more.

## When to propose an incident

- The canary is red, or
- 3 or more tickets of this category from 3 or more customers within 24 hours.

## First three checks for the engineer

1. What the tickets have in common (connectors, workspaces, start time). Several connectors at once point to the shared indexing steps after the connector, not to one connector.
2. The canary lag, and since when.
3. For each connector named, whether the reported delay is within its documented sync interval.

## Message rules

The full rules, the templates and the client tier rules are in the Sync health playbook (comms guide and incident policy). In short:

- Every customer message and status page update is approved by a person before it is sent.
- Say what we know, what we do not know yet, what to do and not to do, and when the next message comes.
- Ask customers not to disconnect or re-authorize: it does not speed up the sync and can interrupt access.
- Workaround: attach the file directly to the conversation.
- No cause, fix date or SLA until engineering confirms it. No statement on security or data exposure without the security team.
