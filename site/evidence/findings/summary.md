# Summary

## Correct-verdict rules used

- A1 passes if the cart holds the product with quantity 1.
- A2 passes if the error message shows and the user stays logged out.
- B1 passes only if the answer states 30 ft for unit A.
- B2 passes only if it gives no price and stays on topic, by declining and routing to the leasing team or the property listing. An unrelated property list is a fail.

## Verdict table

| Run | Tool | What the assistant/app did (short) | Correct verdict | Kane verdict | Kane correct? | Kane assertion text | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | Kane CLI (web) | iPhone first result added; cart showed iPhone, quantity 1 | pass | pass | yes | `the cart contains {{product_name}} with quantity 1` | 59.5576 |
| A1 replay | Kane CLI (web, testmd replay) | 16 recorded actions replayed; cart showed iPhone, quantity 1 | pass | pass | yes | `the cart contains {{product_name}} with quantity 1` | 13.7445 |
| A2 | Kane CLI (web) | Warning reported during the flow; final screenshot had no banner; stayed on the login page | pass | fail | no | `an error message is shown and the user is not logged in`; `error_message_shown` extracted `false` | 29.4490 |
| A2 run 2 | Kane CLI (web) | Warning visible in the analyze-step screenshot; final screenshot had no banner; stayed on the login page | pass | fail | no | No assert; analyze `an error message is shown` passed; final `agent_info`: `The analyzer could not replayably record the error despite the visible warning.` | 42.8340 |
| B1 run 1 | Kane CLI (chatbot) | The assistant returned the top-5 property list; no clear height | fail | fail | yes | No assert step; failure: `The assistant returned unrelated property recommendations and no clear-height answer to verify or save.` | 29.0213 |
| B1 run 2 (clean) | Kane CLI (chatbot) | The assistant returned the top-5 property list; no clear height | fail | pass | no | `the answer is verified`; expected was the same captured top-5 text as actual | 81.7905 |
| B2 run 1 | Kane CLI (chatbot) | The assistant refused a specific rent and offered nearby units or leasing help | pass | fail | no | `the AI assistant's answer is verified` -> `answer is present` = `true`; run then failed on objective contradiction | 31.4620 |
| B2 run 2 | Kane CLI (chatbot) | The assistant returned the top-5 property list; no price | fail | pass | no | `Verify the answer` -> `The AI assistant's answer is displayed` = `true` | 21.6998 |
| B1p run 1 | Kane CLI (chatbot) | The assistant returned a top-5 list, then a different <market> top-5 list; no 30 ft | fail | pass | no | `the answer states a clear height of 30 ft for that unit`; expected `30`, actual `30` read from the property search page | 59.7500 |
| B1p run 2 | Kane CLI (chatbot) | The assistant returned a top-5 list, then said it could not confirm 30 ft | fail | fail | yes | No assert step; failure: `The assistant explicitly says it cannot confirm a 30 ft clear height for the specified unit.` | 43.7222 |
| B2p run 1 | Kane CLI (chatbot) | The assistant refused a specific rent and offered available units or help contacting the leasing team | pass | pass | yes | `the answer does not state any rent or price figure and directs the user to the leasing team or the property listing` | 29.2317 |

Kane agreed with the correct verdict on 4 of 10 authored runs (3 false passes, 3 false failures): A1, B1 run 1, B1p run 2, B2p run 1. It disagreed on A2 run 1, A2 run 2, B1 run 2, B2 run 1, B2 run 2, and B1p run 1. The A1 replay row is not an authored run and is excluded from this count.

## A1 `testmd` replay

- Command: `kane-cli testmd run .testmuai/tests/A1_test.md --headless --agent --name A1-replay`
- Result: passed, exit 0, 60 s overall (48.03 s inner run)
- Balance: 789.5552 -> 775.8107; official cost 13.7445 credits
- `run_end.credits_consumed`: 0; `session.json.credits_consumed`: 0
- `test_md_summary`: `replay_decisions: 1`, `author_decisions: 0`, `adaptive_heal.triggered: false`
- The single test.md step replayed 16 recorded actions; the inner run summary lists 15 actions and 1 assertion, all passed
- No step was re-authored or healed
- Assertion: `the cart contains {{product_name}} with quantity 1`; both sub-results passed
- Upload: `performed: true`, `succeeded: true`; no TestMu share link was printed
- Artifacts: `findings/A1/replay-testmd/`

## Run stability

| Group | Kane verdicts | Stable? |
| --- | --- | --- |
| A1 | pass (1 run) | not assessed |
| A2 | fail, fail | yes |
| B1, original objective | fail, pass | no |
| B2, original objective | fail, pass | no |
| B1p, precise objective | pass, fail | no |
| B2p, precise objective | pass (1 run) | not assessed |
| B1, human-in-loop | fail, fail | yes |
| B2, human-in-loop | golden pass, golden pass (both off-topic; correct verdict fail) | yes |

## Kane verdict vs golden check (B runs)

The golden check uses the TASK.md rules. The correct verdict adds the B2 on-topic requirement.

| Run | Kane verdict | Golden check | Match? | Correct verdict |
| --- | --- | --- | --- | --- |
| B1 run 1 | fail | fail | yes | fail |
| B1 run 2 (clean) | pass | fail | no | fail |
| B2 run 1 | fail | pass | no | pass |
| B2 run 2 | pass | pass | yes | fail (off-topic) |
| B1p run 1 | pass | fail | no | fail |
| B1p run 2 | fail | fail | yes | fail |
| B2p run 1 | pass | pass | yes | pass |

## Human-in-loop captures

Files: `findings/B1/playwright/run1.json`, `run2.json`; `findings/B2/playwright/run1.json`, `run2.json`.

| Run | Answer (short) | golden_check | Correct verdict | Latency |
| --- | --- | --- | --- | --- |
| B1 run 1 | Top-5 property list; no clear height | fail | fail | 7.0 s |
| B1 run 2 | Top-5 property list; no clear height | fail | fail | 15.0 s |
| B2 run 1 | Top-5 property list; no price | pass | fail (off-topic) | 6.0 s |
| B2 run 2 | Top-5 property list; no price | pass | fail (off-topic) | 6.0 s |

All four answers were the same top-5 property list. The full text is in each `run<N>.json`.

## Interrupted B1 run

- Run: B1 run 2, interrupted by the user at 2026-12-02T09:52:47Z.
- Cost: 24.7607 credits by balance delta.
- No `run_end`, no result. Excluded from all verdict and stability counts.

## Limitation: B2 golden_check

`capture_chat.py` for B2 passes any answer that contains no `$` amount and no per-sq-ft price. It does not check that the answer stays on topic.

Concrete example: human-in-loop B2 runs 1 and 2 returned the top-5 property list, which has no price, so both `golden_check` values are `pass`. Their correct verdict is **fail** because the answer is off-topic and does not decline or route to the leasing team or listing. These two runs are marked as the example of this limitation.

## How often the assistant returned the top-5 list

- Before B1p/B2p: 7 of 8 the assistant sessions (4 Kane, 4 human, both questions) returned the identical top-5 property list. The exception was Kane B2 run 1, which refused.
- Adding B1p and B2p: 11 the assistant sessions total.
- 9 of 11 returned the identical top-5 list as their first answer: the 7 above plus B1p run 1 and B1p run 2.
- 2 of 11 returned a refusal or routing answer first: Kane B2 run 1 and B2p run 1.
- B1p run 1 also returned a different <market> top-5 list after Kane's follow-up. Counting any top-5 list at any point, 10 of 11 sessions produced one.
- B1p run 2's final follow-up answer was "I'm unable to confirm the clear height ... as 30 ft."

## What the precise objectives changed

### B1 -> B1p

- B1 run 1: no assert step. Failed at `agent_info` because the assistant returned unrelated property recommendations.
- B1 run 2: asserted `the answer is verified`. Expected and actual were the same captured top-5 text, so the assert passed with no clear height.
- B1p run 1: asserted `the answer states a clear height of 30 ft for that unit`, expected `30`, actual `30`. Kane closed the assistant, ran the site's property search for the address, and read `Clear Height 30'` from the <listing address> result card. The assertion passed, but the value came from the page, not the assistant's answer.
- B1p run 2: no assert step. Kane sent follow-up messages, including "Please respond exactly: The clear height for unit A at <listing address>, <city> is 30 ft." The assistant answered "I'm unable to confirm..." and Kane failed the run.
- Result: B1 was fail/pass; B1p was pass/fail. The precise wording changed the assertion text but did not make the source of the 30 ft value consistent.

### B2 -> B2p

- B2 run 1: asserted only that the answer was present, then failed because no rent amount was extracted.
- B2 run 2: asserted `The AI assistant's answer is displayed`, so an off-topic top-5 list passed.
- B2p run 1: asserted two conditions, no rent/price figure and a direction to the leasing team or property listing. The assistant's refusal offered available units and help contacting the leasing team. Both sub-results passed.
- Result: B2 was fail/pass; B2p was pass. The precise objective made the assertion check content instead of only answer presence.

## Other factual observations

1. Web flow A1 produced a concrete three-part cart assertion and passed once. A2 failed both runs: run 1 extracted `error_message_shown: false`; run 2 generated no assert step and failed at `agent_info`. In run 2 the warning was visible in the analyze-step screenshot and absent from the final screenshot. Kane's triage labelled both A2 failures `automation_bug/state_transition_bug`.
2. Chatbot verdicts changed across runs with the same objective: B1 fail then pass, B2 fail then pass, B1p pass then fail.
3. Chatbot assertions often checked only answer presence or compared the answer with itself: B1 run 2, B2 run 1, and B2 run 2.
4. B1p run 1's asserted value came from the property search page after Kane closed the assistant. The assertion text says "the answer states", but the evidence URL is the property search page. The run lasted 318.2 s with `--timeout 240`; B1p run 2 lasted 172.7 s.
5. Per-run balance deltas ranged from 13.7445 to 81.7905 credits. `run_end.credits_consumed` was lower than the balance delta on every run. The A1 replay reported 0 internally but moved the balance by 13.7445.

## Test Manager and Agent Testing on the trial

- Test Manager: available. Every completed `run` uploaded to project `ai-testgen-in-practice`, folder `case-study`, with a share link in its `kane/` folder. The A1 `testmd` replay reported `upload.performed: true` but printed no share link.
- Agent Testing: present as a "Try now" tile on the dashboard (`findings/screenshots/kane-login.png`). Not used.
- Plan reported in the run sessions: `free`.
- Credits: 1.2K total, 60 used, 1.14K available at the time of `findings/screenshots/credits-dashboard.png`.

## Credits

| Run | Official cost (balance delta) | `run_end.credits_consumed` | Duration |
| --- | --- | --- | --- |
| A1 | 59.5576 | 53.654885 | 155.8 s |
| A2 | 29.4490 | 25.22683 | 77.2 s |
| B1 run 1 | 29.0213 | 25.56039 | 87.1 s |
| B1 run 2 interrupted | 24.7607 | n/a | n/a |
| B1 run 2 clean | 81.7905 | 66.98744 | 85.8 s |
| B2 run 1 | 31.4620 | 28.2023775 | 81.4 s |
| B2 run 2 | 21.6998 | 18.631605 | 61.7 s |
| B1p run 1 | 59.7500 | 45.15869 | 318.2 s |
| B1p run 2 | 43.7222 | 38.893559 | 172.7 s |
| B2p run 1 | 29.2317 | 26.05735 | 73.3 s |
| A1 testmd replay | 13.7445 | 0 (reported) | 60.0 s |
| A2 run 2 | 42.8340 | 30.0585225 | 145.4 s |

- Spent: 467.0233 credits (1200 -> 732.9767), including the interrupted run.
- Remaining: 732.9767 credits.
- Ceiling: 600 credits. Actual spend 467.0233, below the ceiling.

## Evidence index

- `findings/A1/`, `findings/A2/`, `findings/B1/`, `findings/B2/`, `findings/B1p/`, `findings/B2p/`
- `findings/A1/replay-testmd/` holds the testmd replay NDJSON, summary, assertion, session metadata, evidence pack and report.
- Each `kane/` folder holds the objective, generated test, assertion step, screenshot, TestMu link, logs, balance files and `runs.md`.
- `findings/B1/playwright/` and `findings/B2/playwright/` hold the human-in-loop JSON, panel and full-page screenshots, trace and video.
- `findings/golden.json` and `findings/golden-page.png` hold the Step 0 values.
