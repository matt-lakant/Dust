# Support desk app (Frame)

Built by SupportTriage at the end of each triage (instructions, section "Support desk app"). Dust's GitHub Action does not sync Frames, and the Dust docs describe no Frame export, so the source is copied here by hand.

Structure seen in the Frame code view (run of 2026-12-08, 21:49):

```
Support desk/
  index.tsx            UI: counts, ticket queue, detail panel, Save edits / Send reply / Route to Support Team
  theme.ts
  manifest.json
  direction.md
  databases/           triage database: tickets, status, edited replies
  functions/
    list-tickets.ts
    save-ticket.ts
    send-reply.ts      tools.call("jira Lakant", "create_comment", { issueKey, comment })
    route-ticket.ts    Jira update: assignee Matt Cornet, add label support-handoff
    lib/data.ts        seed data and helpers
```

To keep a copy: open the Frame, switch to the code view (`>_`), and copy each file into this folder with the same path. Not copied yet.
