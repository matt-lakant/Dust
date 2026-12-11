# Data delivery schedule

Audience: Lakant support team. Source: the lakant.io scheduler and delivery status code (version of 2025-08-26).

## When the pipeline runs

The scheduler calls each step every 30 minutes, from 17:00 to 06:59 UTC, every day. Nothing runs from 07:00 to 16:59 UTC.

| Minute past :00 / :30 | Step | Providers |
|---|---|---|
| :00 / :30 | Acquire (pick up files from the provider SFTP) | FACI |
| :04 / :34 | Acquire | SOLA |
| :06 / :36 | Load | FACI |
| :10 / :40 | Load | SOLA |
| :12 / :42 | Consolidate | all |
| :14 / :44 | Normalize | all |
| :16 / :46 | Check (quality checks) | all |
| :18 / :48 | Save | all |
| :20 / :50 | Sort | all |
| :22 / :52 | Pack | all |
| :24 / :54 | Ship (deliver to clients) | all |

- A file that is on the provider SFTP at the start of a cycle can be shipped about 25 minutes later.
- A file that arrives after about 06:30 UTC waits until the 17:00 UTC cycle.
- **FTSE acquire and load are commented out.** FTSE data is not processed by the schedule.

## When data is due

- Each index has its own publication time, stored with the index reference data.
- All times are in UTC, including publication times.
- The delivery deadline for a data date is: that date + the index publication time (UTC).
- The client portal shows the index's publication time on the Key Data view.

## What counts as late

The Delivery status of an index time series for a data date is set as follows:

| Status | Rule |
|---|---|
| Completed | The Ship step finished for valuation (and constituents if the subscription includes them) |
| Failed | The last delivery step for valuation or constituents failed |
| **Delayed** | The deadline has passed and delivery is neither completed nor failed |
| On schedule | Nothing has started on delivery and the deadline has not passed |
| In progress | Delivery started and the deadline has not passed |

- Delayed is shown in orange on the staff status page.
- A delivery that ships after the deadline shows Completed, not Delayed. The status does not keep a record of lateness.

## Not stated in the repos

- The publication time of each index or provider. It is stored in the database only; Lakant staff can list it.
- Any grace period or client SLA. The code has none: late means one second past the deadline.
- The scheduler's comment says "between 19 and 08 o'clock", but the hours are 17:00 to 06:59 UTC. That matches 19:00 to 08:59 Paris time only in summer.
- Whether the scheduler still runs. This page describes the version of 2025-08-26.
