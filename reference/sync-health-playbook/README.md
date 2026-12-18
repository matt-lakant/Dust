# Sync health playbook

Knowledge of the SyncHealth agent: the comms guide and the incident policy for sync and freshness incidents.

- In Dust: folder "Sync health playbook" in the Company Data space (data source view `dsv_YBECTK90LZs78MROhFKe`), files `sync-health-comms-guide.md` and `sync-health-incident-policy.md`.
- The agent reads it through its search tool `sync_health_playbook` (see `agents/agent-sync-health.yaml`).
- Not synced: `scripts/sync_knowledge.py` covers the "Support KB" folder only. After a change here is merged, a Dust admin uploads the changed file to the folder by hand, replacing the old one.
- Kept apart from "Support KB" so the SupportTriage agent's knowledge does not change.

Both documents were written for this test from the take-home answer. Severity levels and client tier rules are proposals, not Dust policy; response times are left as [targets].
