# Dust tool "GitHub MCP server": actions and approval levels

GitHub's official MCP server (`https://api.githubcopilot.com/mcp`), added in Dust on 2026-12-09: Spaces > Tools > Add tools > MCP server, Static OAuth with a GitHub OAuth app owned by matt-lakant ("Dust Support Config (EU)", callback `https://eu.dust.tt/oauth/mcp_static/finalize`), scopes `repo user`, personal accounts. Each member who uses it signs in to GitHub with their own account, so GitHub records who made each branch, commit and PR. The client secret lives in Dust only.

Used by the SupportConfig agent and the "Support config change" skill to open pull requests on `matt-lakant/Dust`. Set on 2026-12-09.

| Actions | State | Stake |
|---|---|---|
| Get commit, Get file contents, Get me, List branches, List commits, List pull requests, Pull request read, Search code (8 read actions) | On | Never ask (runs automatically) |
| Create branch, Create or update file, Push files, Delete file, Create pull request, Update pull request (6 write actions) | On | High (always ask for confirmation) |
| The other 32, including Merge pull request, Create repository, Fork repository, Issue write, Run secret scanning, Pull request review write, Request copilot review | Off | |

Merge pull request is off on purpose: merging is the reviewer's step, done in GitHub.

The OAuth scope `repo` covers every repository the signed-in user can write to. The agent instructions and the skill limit the work to `matt-lakant/Dust`, and every write still needs the user's approval in Dust.
