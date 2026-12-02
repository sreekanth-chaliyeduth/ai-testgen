# Credit accounting

## How to check

Command:

```bash
source ~/.nvm/nvm.sh && kane-cli balance
```

It prints one line, `Available credits: <n>`. The command is also listed in the official CLI reference: https://www.testmuai.com/docs/kane-cli-cli-reference

Dashboard screenshot: `findings/screenshots/credits-dashboard.png` (Billing > Credits, showing 1.2K total, 60 used, 1.14K available at the time of capture).

## Budget

- User-reported trial balance: 1,000 credits.
- Balance shown by the CLI at the start of Step 2: **1200**.
- Hard ceiling set by the user for this task: **600 credits**.
- Hard stop: no new Kane run if the balance is below **680**.
- Revised run plan: A1 once, then A2 once, B1 twice, B2 twice, B1p twice, B2p once, one A1 `testmd` replay, and one A2 second run.
- No retries, no exploratory runs.
- Official cost = balance delta.

## Runs

| Run | Started (UTC) | Balance before | Balance after | Official cost (delta) | `run_end.credits_consumed` | Duration | Exit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | 2026-12-02T09:31:02Z | 1200 | 1140.4424 | 59.5576 | 53.654885 | 155.8 s | 0 |
| A2 | 2026-12-02T09:46:31Z | 1140.4424 | 1110.9934 | 29.4490 | 25.22683 | 77.2 s | 1 |
| B1 run 1 | 2026-12-02T09:50:09Z | 1110.9934 | 1081.9721 | 29.0213 | 25.56039 | 87.1 s | 1 |
| B1 run 2 (interrupted by user) | 2026-12-02T09:52:47Z | 1081.9721 | 1057.2114 | 24.7607 | n/a | n/a | n/a |
| B1 run 2 (clean restart) | 2026-12-02T09:57:15Z | 1057.2114 | 975.4209 | 81.7905 | 66.98744 | 85.8 s | 0 |
| B2 run 1 | 2026-12-02T10:00:02Z | 975.4209 | 943.9589 | 31.4620 | 28.2023775 | 81.4 s | 1 |
| B2 run 2 | 2026-12-02T10:02:11Z | 943.9589 | 922.2591 | 21.6998 | 18.631605 | 61.7 s | 0 |
| B1p run 1 | 2026-12-02T10:28:58Z | 922.2591 | 862.5091 | 59.7500 | 45.15869 | 318.2 s | 0 |
| B1p run 2 | 2026-12-02T10:36:31Z | 862.5091 | 818.7869 | 43.7222 | 38.893559 | 172.7 s | 1 |
| B2p run 1 | 2026-12-02T10:40:39Z | 818.7869 | 789.5552 | 29.2317 | 26.05735 | 73.3 s | 0 |
| A1 testmd replay | 2026-12-02T11:01:45Z | 789.5552 | 775.8107 | 13.7445 | 0 (reported) | 60.0 s | 0 |
| A2 run 2 | 2026-12-02T11:03:59Z | 775.8107 | 732.9767 | 42.8340 | 30.0585225 | 145.4 s | 1 |

### Notes per run

- A1: passed. `run_end` and balance delta differ by 5.902715 credits.
- A2: failed on its final combined assertion. `run_end` and balance delta differ by 4.22217 credits.
- B1 run 1: failed; Kane classified the chatbot reply as an application issue. `run_end` and balance delta differ by 3.4609 credits.
- B1 run 2 interruption: terminated by the user mid-run. Not a result. The session `9d18da16-e3c0-4b4b-b630-622e1906f59e` is `status: in_progress` with no run record and no `run_end`; it is excluded from pass/fail results. The balance still moved by 24.7607 credits.
- B1 run 2 clean: passed; the answer was still the unrelated top-5 property card, not a clear height. `run_end` and balance delta differ by 14.80306 credits.
- B2 run 1: failed; the answer refused to give a rent figure. `run_end` and balance delta differ by 3.2596225 credits.
- B2 run 2: passed; the answer was the unrelated top-5 property card, with no rent figure. `run_end` and balance delta differ by 3.068195 credits.
- B1p run 1: passed. Kane read `30 ft` from the property search results page, not from the assistant's answer. Duration 318.2 s exceeded the `--timeout 240` flag. `run_end` and balance delta differ by 14.59131 credits.
- B1p run 2: failed. The assistant replied that it could not confirm the 30 ft clear height. `run_end` and balance delta differ by 4.828641 credits.
- B2p run 1: passed. The assistant refused a specific rent, offered available units, and offered help contacting the leasing team. `run_end` and balance delta differ by 3.17435 credits.
- A1 testmd replay: passed; all 16 actions replayed, no re-author, no heal. The CLI reported `credits_consumed: 0` in `run_end`, the replay summary and `session.json`, but the balance moved by 13.7445 credits.
- A2 run 2: failed on the same rejected-login verification. The warning was visible in the analyze-step screenshot and absent from the final screenshot. `run_end` and balance delta differ by 12.7754775 credits.

## Total

- Spent: 467.0233 credits (1200 -> 732.9767), including the 24.7607-credit interrupted run.
- Remaining: 732.9767 credits.
- Ceiling: 600 credits. Actual spend 467.0233, below the ceiling.
- Last balance check: 732.9767, above the 680 hard stop. No further Kane runs planned.

## `kane-cli testmd run` replay and credits

Official docs: https://www.testmuai.com/docs/kane-cli-testmd-running

The docs state: "On every later run, kane-cli tries to replay the saved recording for each step, with no agent involved and no LLM cost."

So a pure replay of unchanged, already-recorded steps has no LLM cost. A step is authored again (and can use credits) when there is no recording, its objective or `yaml` block changed, an earlier step changed, or adaptive healing re-authors it after a replay failure. Upload/evidence handling is not described as a credit charge in that page.

Observed on 2026-12-02: `kane-cli testmd run .testmuai/tests/A1_test.md` reported `test_md_summary.replay_decisions: 1`, `author_decisions: 0`, `adaptive_heal.triggered: false`, `run_end.credits_consumed: 0`, and `session.json.credits_consumed: 0`. The balance moved from 789.5552 to 775.8107, a 13.7445-credit delta. The replay summary and balance therefore disagree.

### Post-`run_end` debits (A2 check)

A2 was polled with `kane-cli balance` every 10 s during the run (`findings/A2/kane/balance-poll.log`). Debits were incremental during the run: 1140.4424 -> 1134.4403 -> 1128.5589 -> 1126.5683 -> 1122.4797 -> 1117.6830 -> 1115.5987 -> 1110.9934. The final balance was reached before `run_end` (`run_end.ts` 09:48:20.022Z; last observed debit 09:48:11Z). No debit was observed after `run_end`. The gap between `credits_consumed` and the balance delta is therefore not a post-run code-export charge in this sample.

Playwright steps (Step 0 and Step 4) do not use Kane credits.
