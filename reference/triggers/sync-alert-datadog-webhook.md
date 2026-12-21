# Trigger: SyncAlert Datadog webhook (active)

Not synced: Dust's API can only list and read triggers, and a trigger belongs to its creator. Created by hand on 2026-12-20.

## Webhook source

| Field | Value |
|---|---|
| Where | Dust > Webhooks > Add webhook > Custom webhook |
| Name | Datadog connector monitor |
| Description | Datadog monitor alerts on connector sync errors (simulated from Postman for the demo). |
| Secret | Auto-generated (Dust requires a secret; the Postman test was accepted without a signature header) |
| Webhook URL | In Dust, on the webhook source. Never commit it: it works like a password. |

## Trigger

| Field | Value |
|---|---|
| Where | Dust > Automations > Create trigger > Datadog connector monitor |
| Agent | @SyncAlert |
| Status | Running |
| Message | A Datadog monitor alert has arrived (payload attached). Follow your instructions: scope it from the logs, check Statuspage, draft the incident and ask for approval. |
| Include webhook payload | On |
| Model | Agent's own (pinned in `agents/agent-sync-alert.yaml`) |
| Filter expression | None |
| Rate limit | 100 runs per 24 hours (default) |

Runs started by the trigger do not appear in the sidebar's conversation list; open them from the inbox ("auto" label) or by link.

## Test from Postman

1. POST to the webhook URL, Body > raw > JSON, with `reference/sync-alert/alert-payload.json`.
2. A 200 response means Dust received it; the trigger's Usage tab lists the request.
3. Open the new conversation and approve or reject the Statuspage incident.

In production, the same body comes from a Datadog webhook integration on the connector-errors monitor, with the template in `reference/sync-alert/datadog-webhook-template.json` (variable names to check against Datadog's docs).
