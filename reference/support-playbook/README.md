# Support playbook

How support talks to customers and runs incidents: the comms guide and the incident policy. Used by the SyncHealth agent; written so other support agents can use it too.

- In Dust: folder "Support playbook" in the Company Data space (data source view `dsv_bnZYn0VKfwlbhhM86aqR`), files `comms-guide.md` and `incident-policy.md`.
- The agent reads it through its search tool `support_playbook` (see `agents/agent-sync-health.yaml`).
- Synced on merge by `.github/workflows/sync-knowledge.yml` (step "Sync Support playbook", folder data source `dts_bnZYn0VKfwlbhhM865DR`). Each file becomes one Dust document (`comms-guide.md` becomes `comms_guide_md`); a file removed here is deleted in Dust.
- Kept apart from "Support KB" (product knowledge for SupportTriage): this folder holds how support communicates, not what the product does.

Both documents were written for this test from the take-home answer. Severity levels and client tier rules are proposals, not Dust policy; response times are left as [targets].
