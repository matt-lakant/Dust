# Flow charts

The two flows of the Lakant Support set-up on Dust. Colours: yellow = a person, blue = a Dust agent step (reads run automatically), orange = approval gate (a person approves each write), grey = Jira, GitHub or GitHub Actions.

Guides: [support-triage.md](support-triage.md) and [support-config.md](support-config.md).

## 1. Support triage (SupportTriage agent)

```mermaid
flowchart LR
  A["Customer opens a ticket<br/>in the Jira portal (IDAD)"]:::person --> B["Support agent asks<br/>SupportTriage to triage"]:::person
  B --> C["Reads the tickets and the Support KB,<br/>suggests request type and confidence"]:::agent
  C --> D{"Handoff case?"}
  D -- yes --> E["Handoff note:<br/>reason, suggested routing"]:::agent
  D -- no --> F["Draft reply:<br/>greeting, KB facts only,<br/>facts relied on listed"]:::agent
  E --> G["Support desk app:<br/>review, edit, click<br/>Send reply or Route"]:::person
  F --> G
  G --> H["Approval in Dust"]:::gate
  H -- approved --> I["Jira: reply posted<br/>or ticket routed"]:::system
  H -- declined --> J["Jira unchanged"]:::system

  classDef person fill:#fde68a,stroke:#a16207,color:#111
  classDef agent fill:#bfdbfe,stroke:#1d4ed8,color:#111
  classDef gate fill:#fdba74,stroke:#c2410c,color:#111
  classDef system fill:#e5e7eb,stroke:#4b5563,color:#111
```

Handoff when: low confidence, outage, security, billing, angry customer, or a coverage request naming more than one index.

## 2. Support config change (SupportConfig agent, GitHub review, sync to Dust)

```mermaid
flowchart LR
  A["Team member asks SupportConfig<br/>for a change: KB page,<br/>triage instructions, skill"]:::person --> B["Reads the files on main<br/>and the open pull requests"]:::agent
  B --> C["Shows the exact change:<br/>lines removed and added"]:::agent
  C --> D["Requester checks<br/>the draft, replies go"]:::person
  D --> E["Approvals in Dust:<br/>create branch, commit,<br/>open pull request"]:::gate
  E --> F["GitHub pull request;<br/>KB dry run lists<br/>what the merge changes"]:::system
  F --> G["Reviewer reads the diff<br/>and merges; only a<br/>person can merge"]:::person
  G --> H["GitHub Actions sync to Dust:<br/>agents, skills, KB pages<br/>(deletions included)"]:::system
  H --> I["Dust updated:<br/>SupportTriage, skills,<br/>Support KB"]:::system
  G -.-> M["Not synced, applied by hand:<br/>tool approval levels, triggers,<br/>Support desk app, Jira request types"]

  classDef person fill:#fde68a,stroke:#a16207,color:#111
  classDef agent fill:#bfdbfe,stroke:#1d4ed8,color:#111
  classDef gate fill:#fdba74,stroke:#c2410c,color:#111
  classDef system fill:#e5e7eb,stroke:#4b5563,color:#111
```
