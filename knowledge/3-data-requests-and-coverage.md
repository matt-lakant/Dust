# Data requests and coverage

Audience: Lakant support team. Source: the lakant.io pipeline and administration code, and the scheduler.

## What exists

**Data model**

- Data provider > Index > Index time series.
- An index time series is one version of an index: one currency (for example EUR, USD, JPY, GBP) and one return type (PR price return, TR total return, NTR net total return).
- Each index has a list of constituents.
- Lakant IDs look like `L-FTSE-100-USD-TR`. On tickets, add `-V` for valuation or `-C` for constituents.

**Providers with code in the repo**

| Code | Provider | Scheduled |
|---|---|---|
| FACI | Fair Cost Index | Yes |
| SOLA | Solactive | Yes |
| FTSE | FTSE | **No** (switched off in the scheduler) |

**Subscription types**

- `VAL`: valuation only.
- `VALCONST`: valuation and constituents.

**Where to see coverage**

- Client portal: the index list and status dashboard show only what the client's firm subscribes to.
- Lakant staff: the staff tools list a firm's subscriptions. The full index list is in the database.

## How a new index gets added

The platform has no screen to add an index. Lakant staff add it in this order:

1. **Provider** (only if new): the provider and its file delivery details. A new provider also needs its own acquire and load step in the pipeline and in the schedule.
2. **Index**: the provider's index code, the provider, the file types, and the publication time (used for lateness, see page 1).
3. **Index time series**: one per currency and return type.
4. **File layout**: if the index comes in a new file type, its expected columns. Otherwise Acquire rejects the file.
5. **Subscription** (Lakant staff only): the firm, the Lakant ID, `VAL` or `VALCONST`, and optional start and end dates. It adds or updates, it never deletes.

Until step 2 is done, rows for that index in the provider file are dropped at load without an error.

## How clients ask for data

- The support portal ticket has a request type. The list of request types comes from Jira.

## Not stated in the repos

- A request process: who approves a new index, licence checks with the provider, lead time, pricing.
- Which Jira request type to use for a new data request.
- The full list of indices covered. It is in the database only.
