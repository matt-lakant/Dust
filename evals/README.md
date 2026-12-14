# Evals: labeled dataset for SupportTriage

Not synced to Dust. Attached by hand to a SupportEval (or SupportJudge) conversation.

| File | What | Who sees it |
|---|---|---|
| `dataset.json` | One row per ticket: key, source, expected request type, decision, confidence, facts the reply must use, questions it must not ask | SupportJudge, through the conversation |
| `human_labels.csv` | The maintainer's verdict per run and ticket | Never attached: the judge must not see it |

Rules:

- IDAD rows hold no ticket text: SupportJudge reads it from Jira (read actions only). This repository is public.
- SYN rows are invented tickets for the handoff rules the IDAD queue does not cover (outage, security, billing, angry customer) and one control. They exist in no Jira project. Never create them in Jira.
- `expected_request_type` may list several accepted types, separated by `|`. `any` means the type is not graded.
- Change a row through a pull request; say in the body which rule or decision changed the expectation.
- Verdicts: `correct`, `wrong reason`, `bad draft`, `should have handed off`. The judge may also answer `unsure`.
- `expected_kb_pages`: the KB pages a correct draft cites; empty for handoff rows.
- Outputs are graded in sets: set 1 from SupportTriage, set 2 from a person, same rows, same rules. Who answered is logged in the run section, not in the dataset.
- Results: one section per run in `reference/test-log.md`.
