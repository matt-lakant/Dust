# Comms guide: sync and freshness incidents

Used by the SyncHealth agent and by the support engineer on duty. Covers stale, inconsistent or missing search results from connected sources. Written for this test from the take-home answer (sections 1.3 and 2.2); not Dust's internal policy.

## Principles

- Every message says four things: what we know, what we do not know yet, what to do and not to do, when the next message comes.
- A person approves every message before it goes out. The agent drafts, it never sends.
- Restate what the customer reported, with their connectors, so they know we read the ticket.
- Ask only for what is missing. If nothing is missing, say "You do not need to send us anything."
- Give the time of the next message even when there is no news: "I will write again by [time], with or without news."
- Plain English, short sentences. Square brackets for what a person fills in.

## Never write

- A cause, a fix date or an SLA before engineering confirms it.
- "This is not a security issue" or "your data is safe". Security decides that sentence.
- A number of affected customers.
- Internal details: tool names, document ids, queries, error codes, the test document.

## Always include

- "Please do not disconnect or re-authorize your connections. It will not speed up the sync and can interrupt access to your data."
- The workaround: "If you need a document now, attach the file directly to the conversation."
- When testing after a fix: "Please start a new conversation: an existing conversation can reuse earlier results."

## What to ask, by failure mode

| Failure mode | Ask for |
|---|---|
| Stale | One example document title and when it was last updated in the source. |
| Inconsistent | The query and the two times it was run. |
| Missing | The file name and the folder it is in. |

## Templates

**1. Reply to a customer who wrote in** (one per ticket)

> Hello [first name],
>
> You reported that [what they reported, with their connectors].
>
> Other customers are affected, and we are handling this as one incident, with an engineer assigned. [Only once an incident is proposed.]
>
> [The one question from the table above, or: You do not need to send us anything.]
>
> Please do not disconnect or re-authorize your connections. It will not speed up the sync and can interrupt access to your data.
>
> If you need a document now, attach the file directly to the conversation.
>
> I will write again by [time], with or without news.
>
> Dust Support

**2. Proactive service email** (every workspace using the affected connector, before they write in)

> Subject: Outdated or missing search results from [connector]
>
> Hello,
>
> Since [time], some documents added or updated in [connector] may not be returned by your agents, or an older version may be returned. We are investigating.
>
> Your source data is not modified.
>
> If you need a document now, attach the file directly to the conversation. Please do not disconnect or re-authorize your connections: it will not speed up the sync and can interrupt access to your data.
>
> Updates at status.dust.tt. Next update by [time].
>
> Dust Support

**3. Status page**

> Investigating: outdated or missing search results from connected sources
>
> Agents may return an older version of a document, miss a recent one, or give different results for the same question. Source data is not modified. If you need a document now, attach the file directly to the conversation. Next update by [time].

**4. Resolution** (to every linked ticket and every customer who got the proactive email)

> Re-indexing finished at [time]. [Customer-specific line if known.] When you test, please start a new conversation: an existing conversation can reuse earlier results.
>
> You will receive our written review of this incident by [date].
