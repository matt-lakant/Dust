# Dust tool "jira Lakant": approval levels

Workspace tool (Spaces > Tools > jira Lakant), personal credentials (each member signs in to Jira). Set on 2026-12-08.

| Actions | Stake | Meaning |
|---|---|---|
| Create comment, Transition issue, Create issue, Update issue, Create issue link, Delete issue link, Upload attachment (7 write actions) | High | Always ask for confirmation; a user cannot save or skip it |
| Get issue read fields, Get issue, Get projects, Get project, Get project versions, Get transitions, Get issues, Get issues using jql, Get issue types, Get issue create fields, Get connection info, Get issue link types, Get users, Get attachments, Read attachment (15 read actions) | Never ask | Runs automatically |

Dust cannot remove single actions from one agent: all 22 come with the tool. The agent instructions add a second rule: write only when the user clicks a button in the Support desk app or asks for one named ticket.
