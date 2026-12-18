# Incident policy: sync and freshness

Used by the SyncHealth agent and by the support engineer on duty. Written for this test from the take-home answer (sections 1.3, 1.4, 2.1, 2.3 and 2.4); not Dust's internal policy. Response times are left as [targets] on purpose.

## When to propose an incident

- The sync check is RED (missing or stale), or
- 3 or more tickets about stale, inconsistent or missing results, from 3 or more customers, within 24 hours.

The agent proposes. A person declares. Severity is set by the person who declares.

## Severity

| Severity | When |
|---|---|
| High | Sync check RED, or 3 or more customers on one connector, or any Enterprise customer blocked on a deadline. |
| Medium | Sync check AMBER with tickets, or 2 customers on one connector. |
| Low | One ticket, sync check GREEN: handle as a single ticket, no incident. |

## Who approves what

| Message | Drafted by | Approved by |
|---|---|---|
| Reply on a ticket | Agent | Support engineer, through the Dust approval prompt |
| Proactive service email | Agent | Incident communications lead |
| Status page | Agent | Incident communications lead |
| Cause, fix date, SLA, credits | Never drafted by the agent | Engineering for cause and fix; customer success and legal for SLA and credits |
| Anything about security or data exposure | Never drafted by the agent | Security team |

## By client tier

The tier comes from the client record (organization on the Jira ticket, tier label). Without a CRM, a client sheet stands in for it.

| | Enterprise | Business |
|---|---|---|
| Ticket order | First, then by created time | After Enterprise, by created time |
| First reply | Personal reply from a named engineer, within [target] | Template reply, within [target] |
| Account owner | Told at once, sees the reply before it goes out, calls the customer | Not called, unless the customer has a deadline |
| Updates | Personal, at each status page update | Status page and the ticket thread |
| After resolution | Call from the account owner, written review | Written review |

Any ticket that mentions a deadline or a security concern goes to a person, whatever the tier.

## Order of work once an incident is declared

1. Status page posted (approved).
2. Proactive service email to every workspace using the affected connector (approved).
3. Each ticket that already came in gets its own reply, Enterprise first, pointing to the status page.
4. Updates at each [interval], with the time of the next one, even without news.
5. Verify the fix on affected workspaces before announcing it.
6. Resolution message to all linked tickets and to everyone who got the proactive email.
7. Written review within 5 business days: timeline, time to detect, cause, why it was not detected, each change with an owner and a date.
