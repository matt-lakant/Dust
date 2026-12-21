# SyncAlert: simulated data and payloads

All data here is simulated. It stands in for Dust's Datadog, which this workspace has no access to.

| File | What | Where it lives in Dust |
|---|---|---|
| `simulated-datadog-logs.csv` | 150 log lines: normal syncs on six connectors, then 64 Google Drive 429 errors across 12 workspaces between 08:42 and 08:57 UTC | Table `datadog_connector_logs` in Company Data > Folders > monitoring_simulated (uploaded by hand; re-upload to change it) |
| `alert-payload.json` | The monitor alert sent from Postman to the webhook | Not stored in Dust; each run attaches the body it received |
| `datadog-webhook-template.json` | The same fields as a Datadog webhook template, with Datadog variables | To set in Datadog > Integrations > Webhooks for a real monitor |

Replacing the table with Datadog's MCP server (logs and monitors) is step 1 of the plan in the review Frame's note.
