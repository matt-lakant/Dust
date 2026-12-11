# Using the support portal
Last reviewed: 2026-12-09

Audience: Lakant support team. Source: the lakant.io support and sign-in code. It describes what the portal allows, not its screens.

## How it works

- Clients sign in with their Lakant account. Each user belongs to one firm.
- Tickets are stored in Jira Service Management. The portal reads and writes them through the API.

## Creating a ticket

Fields:

| Field | Notes |
|---|---|
| Request type | List from Jira. Default: How-to question |
| Priority | 1 to 5. Default 3 |
| Title, description | Free text |
| Affected data | Lakant IDs with `-V` (valuation) or `-C` (constituents) |
| Effective date | Optional |
| Assignee | Optional. Picked from Lakant staff |

- A ticket can only reference data the firm subscribes to. Otherwise: "Firm does not have access to entity_lakant_id_T".
- The reporter is linked through their Jira account. A user without a Jira account cannot be named as reporter.

## Viewing tickets

- Clients see all tickets raised by anyone in their firm.
- Lakant staff see all tickets.
- From an index time series, the list also shows tickets raised on its parent index.
- Opening a ticket shows its details, status and linked data.
- Updating changes title, description, priority, assignee, status (Jira transition), linked data and effective date. The request type cannot be changed.

## Access problems

| Message | Cause | Fix |
|---|---|---|
| 401 "Invalid authentication credentials" | Session expired or token invalid | Sign out and sign in again |
| 500 "Authentication service error" | The sign-in service did not answer | Retry later |
| 403 "Firm ID not found ..." | The user's account is not linked to a firm | Lakant staff link the account to the firm |
| 400 "Individual ID not found for authenticated user" | The account is not linked to a person in the Lakant database | Lakant staff create or update the person's record |
| 400 "Firm does not have access to ..." | Ticket references data outside the firm's subscriptions | Remove the item, or add the subscription (page 3) |
| JIRA_ERROR_xxx | Jira refused the request | Check that the user exists as a Jira customer |

## Not stated in the repos

- The portal URL and screen layout.
- How a new client user is invited and how passwords are reset.
- Response times per priority.
