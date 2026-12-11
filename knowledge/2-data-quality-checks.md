# Data quality checks

Audience: Lakant support team. Source: the lakant.io pipeline code (acquire, load, check, save, ship, monitoring, error notifications).

## What the pipeline checks on its own

| Step | Check | Result if it fails |
|---|---|---|
| Acquire | The file's column headers match the expected list for that file type, in the same order | File rejected. The message names unexpected or missing fields, or says the order differs |
| Load | The file can be read | "Could not read file ..." |
| Load (FACI, FTSE) | A constituents file has its valuation file loaded first | Waits: "pending completion of its corresponding Valuation file" |
| Load | Every currency code is known | Error 1031 "Unrecognized currency iso codes" |
| Load | Every return type + currency matches a known index time series | Error 1032 "Unrecognized index time series" |
| Load | Every index code is known | **Silently dropped.** No error is raised |
| Check | Number of constituents (`NB_CONST`) is present and not 0 | ERROR: the values are not delivered. They are kept in an error table for review |
| Check | Change in number of constituents (`NB_CONST_CHG`) is 0 | WARNING: the values are saved and delivered |
| Ship | There is valuation data (and constituents data) to ship | All workflows in the run are set to failed |

## Reference facts

- The constituent weights of an index sum to 100% on every data date. A different total is a data quality issue.

## What to verify first

1. **Status page** (Lakant staff only): find the index time series and data date. Read Integration status and Delivery status.
2. **If Delayed:** check whether the provider file arrived. If no step has started, the file is probably not on the SFTP yet, or it arrived outside the 17:00 to 06:59 UTC window (see page 1).
3. **If Failed:** note the failed step (ACQ, LOD, CON, NOR, CHK, SAV, SRT, PAK, SHP) and its status message.
4. **Job logs** (Lakant staff only): filter on the date and step to read the full error.
5. **If the client says values are missing but status is Completed:** check the Check step's error records for that date, and whether the index code is in the provider file (unknown codes are dropped at load).

## What support does next

- **Automatic client notice:** when a step fails, the system creates a "Data Processing Error Detected" notification with provider, date, file, step and error, and the line "Our team has been notified and is investigating". This only works when the error is tied to a firm. For errors tied to an index or a provider, the code logs "lookup not implemented" and **no client is notified**.
- **Retry:** Lakant staff can re-run failed workflows. The retry runs as a preview first: check the list of workflows it would re-run, then run it for real.
- **Fix the cause first** when the error is a header change (1), unknown currency (1031) or unknown time series (1032): these need a reference data change before a retry helps (see page 3).
- **Open or update a ticket** for the client in the support portal, linked to the affected index (see page 4).

## Not stated in the repos

- Any escalation path, response time target or owner per error type.
- Any check on values themselves (price jumps, stale prices, missing dates). Only the two constituent count checks exist.
- Who reviews the WARNING rows and when.
