# A1 `testmd` replay

## Command

```bash
kane-cli testmd run .testmuai/tests/A1_test.md --headless --agent --name A1-replay
```

Test file: `.testmuai/tests/A1_test.md`

## Result

- Started: 2026-12-02T11:01:45Z
- Ended: 2026-12-02T11:02:58Z
- Overall duration: 60 s (`test_md_done.duration_s`); the inner run lasted 48.03 s
- Exit code: 0
- Result: passed
- Balance: 789.5552 -> 775.8107
- Official cost: 13.7445 credits
- `run_end.credits_consumed`: 0
- `session.json.credits_consumed`: 0
- Screenshot: `run1.png` (final cart state)

## Replay decisions

From `test_md_summary` in `run1.json`:

- `replay_decisions`: 1
- `author_decisions`: 0
- `adaptive_heal.triggered`: false
- `steps`: 1 total, 1 passed, 0 failed, 0 skipped
- `upload.performed`: true, `upload.succeeded`: true
- `commit.committed`: false, reason `readonly_fallback`

The single test.md step replayed 16 recorded actions:

- `step_event` `replay_started`: "replaying 16 actions", `recording_length: 16`
- The inner run summary lists 15 actions and 1 assertion, all `passed`
- Method for every inner step: `action` or `assertion`; no `author`, `heal`, or retry events

No step was re-authored or healed.

## Assertion (from `step-016-assertion.json`)

- Claim: `the cart contains {{product_name}} with quantity 1`
- Verification: `The cart contains {{product_name}} and its quantity is 1.`
- Sub-result 1: `the cart contains {{product_name}}` -> `llm_passed: true`, `deterministic_passed: true`
- Sub-result 2: `the quantity of {{product_name}} in the cart is 1` -> `llm_passed: true`, `deterministic_passed: true`
- Final status: `passed`

## Credits note

The CLI reported 0 credits in `run_end`, `session.json` and the replay summary. The balance delta was 13.7445 credits. No TestMu share link was printed by this replay; the upload summary says it succeeded.
