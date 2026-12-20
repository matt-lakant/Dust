# Dust

Configuration of Lakant's Dust workspace (`scdFwGV42H`, region EU), kept in Git and pushed to Dust by Dust's official GitHub Action, [`dust-tt/dust-github-action`](https://github.com/dust-tt/dust-github-action). This repository is public: never commit secrets, customer data or ticket contents.

The first workflow here is **Support triage**, with two agents:

- **SupportTriage** triages tickets from the Jira Service Management project IDAD (lakant.io test queue): it suggests a request type, rates its confidence, drafts a reply or hands off to a person, and builds a "Support desk" app with Send reply and Route buttons. Every Jira write needs a person's approval in Dust.
- **SupportConfig** lets anyone on the support team change the Support set-up from Dust: they describe the change, SupportConfig opens a pull request here, a reviewer merges it, and the sync workflows apply it to Dust.

A second workflow, **Sync alerts**, has one agent:

- **SyncAlert** (Exercise 4 of the Dust take-home) wakes on a Datadog connector alert through a webhook, scopes the problem from the logs, checks Statuspage, and drafts the incident for a person to approve. Review Frame: `reference/frames/sync-alert-review.md`.

## Guides

- [docs/support-triage.md](docs/support-triage.md): how SupportTriage works and how to triage tickets with it.
- [docs/support-config.md](docs/support-config.md): how SupportConfig works, how to ask for a change, and how to review it.
- [docs/flows.md](docs/flows.md): flow charts of both processes.

## Layout

```
agents/
  agent-support-triage.yaml   SupportTriage: instructions, model, tools, knowledge, skills (synced)
  agent-support-config.yaml   SupportConfig: opens PRs on this repo (synced)
  agent-sync-alert.yaml       SyncAlert: Datadog alert to Statuspage incident (synced)
skills/
  support-config-change/      skill used by SupportConfig (synced)
knowledge/                    the 4 Support KB pages (synced, deletions included)
scripts/sync_knowledge.py     knowledge sync, called by sync-knowledge.yml
.github/workflows/
  sync-agents.yml             agents/ to Dust on merge to main
  sync-skills.yml             skills/ to Dust on merge to main
  sync-knowledge.yml          knowledge/ to Dust on merge to main; dry run on each PR
docs/                         how-to guides and flow charts
reference/                    what no workflow syncs: tool approvals, Jira request types, Frame,
                              triggers, instruction history, test log (see reference/README.md)
```

## Rule: the repo is the source of truth

Every change goes through a pull request to `main`. A merge to `main` runs the matching sync workflow, which updates Dust: agents matched by handle, skills by name, KB pages by file name. Changes made directly in Dust (agent builder, KB folder) are overwritten by the next sync: if you change something there, copy it back here first (see "Pull a change from Dust").

## Change flow (pull requests)

1. **Ask.** A support team member asks SupportConfig in Dust, for example "make the greeting use the customer's first name only" or "add to the delivery schedule page that the FTSE run moved to 07:30".
2. **Draft.** SupportConfig reads the file from `main`, shows the change, and waits for "go".
3. **Pull request.** It creates a branch `support-config/<date>-<topic>`, commits, and opens a PR. Each GitHub write asks for approval in Dust, and is made with the requester's own GitHub account.
4. **Review.** The reviewer reads the diff. For KB changes, the "Sync knowledge to Dust" check on the PR prints which pages the merge would create, update or delete.
5. **Merge.** Merging runs the sync. The run must be green; then test the change in Dust and log it in `reference/test-log.md`.

Edits made by hand follow the same flow: branch, commit, PR. Branch protection on `main` (require a PR) needs a paid GitHub plan for a private repo, so for now the rule is a convention, and SupportConfig cannot merge (its Merge pull request action is off).

## One-time setup

1. **Dust API key** (done by Matt, never written in this repo): Dust > Admin > Developers > API keys > Create API key. Dust's action README recommends an admin key when a run needs both agent and skill permissions.
2. **GitHub, repo settings** > Secrets and variables > Actions:
   - Secret `DUST_API_KEY`: the key from step 1.
   - Variable `DUST_WORKSPACE_ID`: `scdFwGV42H`.
3. Run "Sync agents to Dust" once from the Actions tab (Run workflow). It should report 1 agent updated and 0 imported. Check the agent in Dust afterwards.

## Day-to-day

After each merge, open the Actions tab: the sync run must be green. Its output gives what was imported, updated or deleted. Test in Dust on a few tickets before relying on the change.

If something in `reference/` changes (the Jira request types, the tool approvals, a trigger), apply it by hand in Dust or Jira after the merge, as the PR body says.

## Pull a change from Dust

Dust's API exports an agent as YAML (EU region host):

```
GET https://eu.dust.tt/api/v1/w/scdFwGV42H/assistant/agent_configurations/<agent sId>/export/yaml
Authorization: Bearer <DUST_API_KEY>
```

The response holds the YAML in `yamlContent`. The SupportTriage agent's sId is `ppAIqvRTJ7`. Compare it with `agents/agent-support-triage.yaml` before replacing anything: Dust's export reflows long lines and escapes some Markdown in the instructions.

## Not covered by the sync

| Item | Synced? | How it is kept |
|---|---|---|
| Agents | Yes (create, update) | `agents/`; deleting the file does not archive the agent: archive it by hand in Dust |
| Skills | Yes (create, update) | `skills/`; same rule for deletions |
| KB pages | Yes (create, update, delete) | `knowledge/`, own script, because Dust's action has no knowledge method |
| Tool approval levels | No | `reference/tools/`; Dust has no API for them |
| Triggers | No | Dust's API can only list and read triggers; a trigger belongs to its creator |
| Frames (Support desk app) | No | `reference/frames/`; no export API; SupportTriage rebuilds it in each conversation |
| Jira request types | No | `reference/jira/` |

Details in `reference/README.md`.

## License

All rights reserved. This repository is public for reference only.
