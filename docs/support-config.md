# SupportConfig: how it works and how to use it

SupportConfig lets anyone on the support team change the Support set-up from Dust: SupportTriage's instructions, the Support KB pages, and the skills. It never changes Dust directly. It opens a pull request on this repository; a reviewer merges it; GitHub Actions push the change to Dust.

Configuration: `agents/agent-support-config.yaml` and the skill `skills/support-config-change/SKILL.md`, which holds the step-by-step procedure.

## How it works

Flow chart: [flows.md](flows.md).

```
Team member asks SupportConfig for a change
  → reads the files on main and the open pull requests                 [reads: automatic]
  → shows the exact change (lines removed / added), waits for "go"
  → creates a branch, commits, opens a pull request                    [3 approval prompts]
  → reads the pull request back, hands over the link: "waiting for review"
  → reviewer reads the diff on GitHub and merges                       [only a person merges]
  → GitHub Actions sync to Dust (agents, skills, KB pages)
  → reviewer checks the run is green and tests the change in Dust
```

### Where each change goes

| Change | File | Applied to Dust on merge by |
|---|---|---|
| SupportTriage instructions, description, model, tools | `agents/agent-support-triage.yaml` | `sync-agents.yml` (Dust's GitHub Action, matched by handle) |
| A skill | `skills/<folder>/SKILL.md` | `sync-skills.yml` (Dust's GitHub Action, matched by name) |
| A KB page: edit, add, delete | `knowledge/<n>-<topic>.md` | `sync-knowledge.yml` (`scripts/sync_knowledge.py`, Dust's document API; a deleted file deletes the page) |
| Tool approval levels, triggers, Support desk app, Jira request types | `reference/...` | Nobody: a Dust or Jira admin applies it by hand after the merge |

Dust's API offers no way to set tool approval levels, to create triggers, or to export Frames, so those stay manual. Deleting an agent or skill file does not archive it in Dust either.

### Safeguards

- **GitHub tool:** GitHub's official MCP server, connected per person with their own GitHub account, so commits show who asked. 14 of its 46 actions are on: 8 reads run automatically; 6 writes (create branch, create or update file, push files, delete file, create or update a pull request) always ask for approval. Merge is off. Details: `reference/tools/github-mcp.md`.
- **Agent and skill rules:** this repository only; never commits to `main`; never merges, approves or closes a pull request; never edits `.github/` or `scripts/`; no secrets, customer names or ticket contents in a file; one request, one branch (`support-config/<date>-<topic>`), one pull request; says "waiting for review", never "done", until the merge and a green sync.
- **Review:** the pull request body says what changes, why, who asked, which sync runs on merge, and how to check it. For KB changes, the "Sync knowledge to Dust" check on the pull request lists the pages the merge would create, update or delete.
- **Branch protection:** not set on `main` (a private repository needs a paid GitHub plan). "Every change goes through a pull request" is a team rule.

## How to use it

First use only: Dust asks you to connect your GitHub account to the "GitHub MCP server" tool. Connect it and authorise the app "Dust Support Config (EU)".

### Ask for a change

1. In Dust, start a conversation with **@SupportConfig**.
2. Say what to change and why, for example:
   - "In KB page 1, the FTSE run now starts at 07:30 UTC. Update the delivery schedule."
   - "SupportTriage should hand off any ticket that mentions a contract renewal."
   - "Remove KB page 4, the portal is retired."
3. Check the draft it shows. Ask for corrections, or reply **go**.
4. Approve the three prompts in Dust: create branch, commit, open pull request. Declining any of them stops the agent ("Not done: approval declined. GitHub unchanged.").
5. Send the pull request link to the reviewer.

It also answers questions without changing anything: "What does SupportTriage do with billing tickets?", "Which pull requests are open?".

### Review and merge

1. Open the pull request on GitHub and read **Files changed**.
2. For a KB change, open the "Sync knowledge to Dust" check: it lists what the merge would change in Dust.
3. Merge. Then open **Actions**: the sync run must be green.
4. Test the change in Dust (for example, triage one ticket the change affects).
5. If the pull request lists manual steps (tool approvals, triggers, Jira), apply them now.

Cost on Dust's Free plan: about 30 credits for a one-line change, from the request to the pull request (test of 2026-12-09).

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| A sync run is red | Open the run's log. Do not re-run before reading it. |
| After a sync, an agent is missing a tool, with no error | The agent file names the tool by a name Dust does not match. Use the tool's custom name in Dust if it has one, else its server name (`github-mcp-server`). Check the agent's export after each new agent. |
| The knowledge sync refuses to run | `knowledge/` is empty: the script refuses rather than delete the whole KB in Dust. |
| SupportConfig cannot read the repository | Your GitHub account is not connected to the tool, or has no access to `matt-lakant/Dust`. |
