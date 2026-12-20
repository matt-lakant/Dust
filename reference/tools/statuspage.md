# Dust tool "Statuspage": approval levels

Workspace tool (Spaces > Tools > Statuspage), added on 2026-12-20 with an organization API key from the demo Statuspage account (key kept in Dust, never in this repo). Page: "Dust demo status" (free plan, public).

| Actions | Stake | Meaning |
|---|---|---|
| Create incident, Update incident | High | Always ask for confirmation; notifications go to page subscribers |
| List pages, List components, List incidents, Get incident | Never ask | Runs automatically |

Components on the demo page: Google Drive, Slack, Notion, Confluence, GitHub and SharePoint connectors (the connectors named in the Exercise 1 tickets). SyncAlert finds the component named "<display name> connector".
