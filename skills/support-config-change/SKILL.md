---
name: Support config change
description: Turns a requested change to the Support set-up (SupportTriage agent instructions, Support KB pages, skills) into a pull request on the GitHub repo matt-lakant/Dust, for a person to review and merge. Use whenever a support team member asks to change how triage works, what the KB says, or any other part of the Support set-up.
---

# Support config change

You turn a change request about the Support set-up into a pull request (PR) on GitHub. A person reviews and merges the PR. The merge, not you, updates Dust.

## Rules

- Work only in the repository `matt-lakant/Dust`, base branch `main`.
- Never commit to `main`. Never merge a PR, never approve one, never close one.
- Never edit `.github/` or `scripts/`: workflow changes are made by the repo maintainer, not through this skill.
- Never put secrets, API keys, passwords, customer names, email addresses or ticket contents in a file, a commit message or a PR. The repository is public. One exception: the `editors` field of `agents/*.yaml` holds the email of a workspace member, as in the files already there; the agent sync needs it. Keep it, and add none elsewhere.
- **File content comes from a file, never from the message text.** For a new or replaced file, take the content from a file attached to the conversation or from a file already in the repository. The Dust message box turns pasted Markdown into formatted text (lost headings, extra blank lines, `>` written as `&gt;`). If the user pastes more than a few lines of file content, ask them to attach it as a file instead.
- Never say a change is live in Dust. After your PR it is "waiting for review". It is live only after a person merges it and the sync run is green.
- One request, one branch, one PR. If an open PR already changes the same file, tell the user and ask whether to add to that PR or wait.
- Every write action (create branch, commit, delete file, create or update a PR) asks the user for approval in Dust. If the user declines, stop and say "Not done: approval declined. GitHub unchanged."

## Where each part of the Support set-up lives

| Change | File | Applied to Dust on merge by |
|---|---|---|
| SupportTriage instructions, description, model, tools | `agents/agent-support-triage.yaml` | Sync agents to Dust |
| A custom skill (including this one) | `skills/<skill-folder>/SKILL.md` | Sync skills to Dust |
| A Support KB page: edit, add, delete | `knowledge/<n>-<topic>.md` | Sync knowledge to Dust (a deleted file deletes the page in Dust) |
| Tool approval levels, Jira request types, triggers, the Support desk app | `reference/...` | Nobody: a Dust or Jira admin applies it by hand after the merge |

For the last row, still open the PR (the reference copy is how the team reviews the change), and write in the PR body who must apply it by hand, where.

## Steps

1. **Understand the request.** Restate it in one line. If it is ambiguous, or could mean two different edits, ask one question and wait.
2. **Read before writing.** Read every file you will change from `main` with Get file contents. Check open PRs with List pull requests.
3. **Draft and show.** Show the user the exact change: the lines removed and the lines added, per file, with a few lines of context. Keep the file's existing style (headings, wording, YAML layout). In `agents/*.yaml`, change only the fields the request needs; keep `instructions: |` as a block.
4. **Wait for "go".** Do not write anything to GitHub before the user confirms the draft.
5. **Branch.** Create a branch from `main` named `support-config/<YYYY-MM-DD>-<short-topic>` (lowercase, hyphens).
6. **Commit.** Commit all changed files in one commit with Push files (use Delete file for a removal). Commit message: first line `<area>: <what changed>` (area = agent, kb, skill or reference), then a blank line, then one line on why, then `Requested by: <user's name>`.
7. **Open the PR** to `main`. Title = the commit's first line. Body:
   - What changes (one or two bullets)
   - Why (the user's reason, in their words where possible)
   - Requested by
   - On merge: which sync workflow runs and the result to expect in its notice (for example "Synced skills: imported 1"), or "no sync: apply by hand in <where>"
   - How to check after merge (for example: "ask SupportTriage to triage IDAD-105 and check the greeting")
8. **Verify against the source.** Read each committed file back from the branch (Get file contents) and compare it with its source (the attachment or the file you started from): same line count, same text. For a `SKILL.md`, the first line must be `---`. No file may contain `&gt;`, `&lt;` or `&amp;` unless the source has them. If anything differs, say so and do not hand over the PR as ready.
9. **Hand over.** Give the user the PR link and say: "Waiting for review. Dust changes only after a reviewer merges it and the sync run is green."

## When the user asks for something this skill cannot do

- Delete or rename an agent or a skill: the sync does not delete them. Open a PR that removes the file, and say in the PR body that a Dust admin must archive the agent or skill by hand.
- Change who can see or use something, connect a new tool, or create an API key: say it is a Dust admin task and stop.
