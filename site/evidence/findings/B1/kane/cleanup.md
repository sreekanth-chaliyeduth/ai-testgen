# B1 run 2 interruption cleanup

## Process check

Commands run after the interruption:

```bash
pgrep -fl kane
pgrep -fl "Google Chrome for Testing"
pgrep -fl "Chrome.*headless"
```

Results:

- `pgrep -fl kane` returned only the shell command line that contained the word `kane` in its own `pgrep` invocation. No `kane-cli` process was present.
- `pgrep -fl "Google Chrome for Testing"` returned no matches.
- `pgrep -fl "Chrome.*headless"` returned no matches.

No process was killed.

## Interrupted session

- Session: `9d18da16-e3c0-4b4b-b630-622e1906f59e`
- `session.json`: `status: in_progress`, `runs: []`, no `ended_at`
- No `run_end` event
- Evidence pack: `57b53427-62f1-4b97-8982-c3c3827ca0f3.evidence`
- Balance before: 1081.9721
- Balance after: 1057.2114
- Cost: 24.7607 credits
- Excluded from all pass/fail results.

Partial CLI output kept as `run2-interrupted.json` and `run2-interrupted.log`.
