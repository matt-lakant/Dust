# Jira Service Management IDAD: request types

Service desk 1, project IDAD ("Index Data Aggregration & Distribution - DEV"). Changed on 2026-12-08 so that request types are the contact reasons the agent classifies into. The lakant.io code uses request type IDs and loads the list from Jira, so renames keep working (checked with Claude Code before the change).

| ID | Request type | Work type | Portal group | Use when the customer... |
|---|---|---|---|---|
| 20 | Delay | Delay | Common Requests | reports an expected file, level or time series is late or missing |
| 22 | Quality Issue | Quality Issue | Common Requests | reports a delivered value that looks wrong |
| 30 | Data request (added) | Question | Common Requests | asks for data on an index already covered |
| 27 | Coverage request (renamed from Enhancement) | Enhancement Request | Common Requests | asks for a new index, time series, currency or return type |
| 28 | How-to question (renamed from Question; portal default) | Question | Common Requests | asks how to use the support portal |
| 29 | Defect | Defect | Common Requests | reports that the portal or application does not work |
| 7 | Emailed request | [System] Service request | Hidden from portal | |
| 25 | Exception | Exception | Hidden from portal | |
| 26 | System Error | System Error | Hidden from portal | |

Data request has the same form fields as Coverage request: Title (required), Description, Priority, Labels, Effective Date, Attachment, Assignee (hidden, default Unassigned).

The agent reads the request type from field `customfield_10010` ("Request Type"), not from the work type, because Data request and How-to question share the work type Question.
