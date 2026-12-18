
# Trigger: SyncHealth canary check (definition only, not active)

Not synced: the Dust docs describe creating triggers in the product only (Work &gt; Automations, or Manage triggers in the Agent Builder), and the repo README records that Dust's API can only list and read triggers.

**Status on 2026-12-18: not created.** Decision of 2026-12-18: the Free plan had about 230 credits left for 8 days, and 24 runs a day would use them up in 2 to 3 days. The check runs by hand.

| Field | Value |

|---|---|

| Type | Schedule |

| Agent | @SyncHealth |

| Frequency | Every hour (the documented maximum: "Schedules run at most once per hour") |

| Time zone | UTC |

| Mode | One conversation per run (each run starts a new conversation) |

| Message | Run the canary check and list tickets of the last 7 days. If the status is GREEN and no incident is proposed, reply with one line and do not build the desk. Otherwise build the Sync health desk. |

| Editors | Matt Cornet |

To create it by hand: Dust &gt; Work &gt; Automations &gt; New &gt; Schedule, with the values above. Then update "Status" in this file through a pull request.

Expected cost: not measured. Measure one manual run first and multiply by 24 a day.
