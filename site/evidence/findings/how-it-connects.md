# How Kane CLI connects

## Browser: local or cloud

- Default: Kane CLI launches the locally installed Google Chrome and drives it over the Chrome DevTools Protocol. `--headless` hides the window. The current config has target `desktop`, window `1920x1080`, and no saved Chrome profile.
- Remote browser for a single run: `--cdp-endpoint <url>` or `--ws-endpoint <url>` connects to an existing browser instead of launching Chrome locally.
- Cloud grid for a suite: `kane-cli testrun run --remote` dispatches `_test.md` tests to HyperExecute. This needs the `remote-execution` plugin and a plan with HyperExecute runners.
- Mobile: local emulator/simulator on macOS Apple Silicon, or real devices in the TestMu AI cloud with `--target android|ios`.

Sources: https://www.testmuai.com/docs/kane-cli-cli-reference, https://www.testmuai.com/docs/kane-cli-cicd

## Where results appear in TestMu AI

- Every session uploads to Test Manager as a test case, with no opt-in.
- This profile uploads to project `ai-testgen-in-practice` (`<id>`), folder `case-study` (`<id>`).
- At session exit Kane CLI prints up to three links:
  - `ShareLink`: viewable without project access; expires after seven days.
  - `TestCase`: signed-in link to the test case in Test Manager.
  - `CodeExport`: `file://` path to generated Playwright code.
- Local copies:
  - Session directory: `~/.testmuai/kaneai/sessions/<session-id>/`
  - Evidence pack: `~/.testmuai/kaneai/sessions/<session-id>/evidence/<execution-id>.evidence`
  - Project store: `.testmuai/evidence/<execution-id>.evidence` when a `run` session is named with `--name`; `testmd run` and `testrun run` always write there.
- The evidence pack is a sealed zip with the test definition, result summary, per-step screenshots (plain and annotated), browser console and network logs, run logs, and failure records.

Sources: https://www.testmuai.com/docs/kane-cli-tms-integration, https://www.testmuai.com/docs/kane-cli-evidence

## Export options

- Playwright code export is on by default. Languages: `python` or `javascript`.
  - Flags: `--code-export`, `--code-language`, `--skip-code-validation` / `--no-skip-code-validation`.
  - Output: `~/.testmuai/kaneai/sessions/<session-id>/code-export/`, and alongside the test case in Test Manager.
- `kane-cli testmd export <path> --language python|javascript` regenerates code from an existing `_test.md`.
- Evidence packs can be viewed locally (`kane-cli evidence serve`), validated (`evidence validate`), or merged (`evidence merge`).
- `testmd` files themselves are markdown tests (`*_test.md`) that can be committed and replayed.

Sources: https://www.testmuai.com/docs/kane-cli-tms-integration, https://www.testmuai.com/docs/kane-cli-evidence, https://www.testmuai.com/docs/kane-cli-cli-reference

## CI options

- Headless, non-interactive run with basic auth from CI secrets:
  `kane-cli run "<objective>" --url <url> --headless --agent --timeout 300 --username "$LT_USERNAME" --access-key "$LT_ACCESS_KEY"`
- Exit codes: `0` passed, `1` failed, `2` error before the run, `3` timeout or cancelled.
- Official GitHub Action: `LambdaTest/kane-cli/integrations/github-action/kane-cli-browser-run@main`. It installs Node, Chrome and Kane CLI, runs one objective or committed `_test.md` files, uploads the evidence pack, writes a job summary, and comments the verdict on a pull request.
- Manual CI recipes are documented for GitHub Actions, GitLab CI, Jenkins, Bitbucket Pipelines and Docker.
- `kane-cli testrun run` runs many `_test.md` files as one execution with one exit code and one evidence pack; `--remote` moves the suite to the grid.
- Evidence packs are archived as CI artifacts; `--name` is needed for a single `run` to copy its pack into `.testmuai/evidence/` inside the workspace.

Source: https://www.testmuai.com/docs/kane-cli-cicd

## Test Manager and Agent Testing availability on the trial

- Test Manager: available. The dashboard screenshot (`findings/screenshots/kane-login.png`) shows the Test Manager tile and "Go to Projects". Kane uploaded every completed run under project `ai-testgen-in-practice`, folder `case-study`, and returned a Test Manager share link for each.
- Agent Testing: available as a dashboard tile with "Try now" (`findings/screenshots/kane-login.png`). It was not used in this task.
- Plan recorded in `session.json` for the runs: `free`.

Sources: https://www.testmuai.com/docs/kane-cli-tms-integration, https://www.testmuai.com/docs/kane-cli-cicd
