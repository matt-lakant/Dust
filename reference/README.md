# Reference (not synced)

Dust's GitHub Action syncs agents and skills, and `scripts/sync_knowledge.py` syncs the KB pages in `knowledge/`. Everything in this folder is a reference copy: it records what is set up in Dust or Jira, and it must be re-applied by hand when it changes. Update the copy here whenever you change the original.

| Folder | What | Where it lives | How to apply a change |
|---|---|---|---|
| `frames/support-desk/` | The Support desk app (Frame with backend) | Built by the agent in each triage conversation | The agent rebuilds it from its instructions; keep a copy of the source here when it changes |
| `tools/jira-lakant.md` | Approval levels of the Jira tool's actions | Dust: Spaces > Tools > jira Lakant > Tools & stakes | By hand in Dust |
| `tools/github-mcp.md` | Actions on/off and approval levels of the GitHub MCP server tool | Dust: Spaces > Tools > GitHub MCP server > Tools & stakes | By hand in Dust |
| `jira/request-types.md` | The IDAD request types the agent classifies into | Jira Service Management: IDAD > Space settings > Request types | By hand in Jira |
| `instructions-history/` | Instruction versions v1 to v5 written during the test | Superseded by `agents/agent-support-triage.yaml` | Do not edit; history only |
| `triggers/sync-alert-datadog-webhook.md` | SyncAlert's webhook source and trigger | Dust: Webhooks, and Automations > Triggers | By hand in Dust |
| `tools/statuspage.md` | Approval levels of the Statuspage tool | Dust: Spaces > Tools > Statuspage > Tools & stakes | By hand in Dust |
| `sync-alert/` | Simulated Datadog logs and alert payloads for SyncAlert | Dust: Company Data > monitoring_simulated (table) | Re-upload the table by hand |
| `frames/sync-alert-review.md` | The SyncAlert review Frame (Exercise 4) | Dust conversation "SyncAlert Frame Take Home" | By prompt in that conversation |
| `test-log.md` | Test runs, verdicts and changes (2026-12-08) | | History only |

The KB pages moved to `knowledge/` at the repo root on 2026-12-09, now synced. They differ from the original notes on purpose: the "weights sum to 100%" fact was added, and internal routes, tables, scripts and code paths were removed before the repository went public (2026-12-11).
