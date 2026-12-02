# Project rules

Purpose: a short, hands-on evaluation of TestMu AI's Kane CLI for a personal case study.
The task is in TASK.md. If anything here conflicts with TASK.md, this file wins.

## Scope
- Kane CLI is the tool under evaluation. Playwright is only for capturing chatbot evidence, in one script.
- Do not build a framework, test suite, app, dashboard or website. No pytest, page objects or config layers.
- Never edit Kane-generated tests. Save them exactly as produced.
- Write facts only in findings/. No opinions on quality.

## Spending and credentials
- Zero spend. Free trial only. Never enter payment details, upgrade a plan or accept paid add-ons.
- Never ask for, print, log, save or commit credentials or API keys.
  When a login or key is needed, stop, give the user the exact command to run in their own terminal, and wait.

## Third-party sites
- ecommerce-playground.lambdatest.io: automation allowed (practice site).
- <assistant-site> normal-visitor behaviour only.
  - Max 3 Kane runs and 2 Playwright runs per question. No loops or batch runs.
  - No HAR capture, no direct calls to chat or API endpoints, no inspecting network traffic to find them.
  - No forms, enquiries, sign-ups or personal data. Ask only the questions written in TASK.md.

## Environment
- Python packages in ./.venv only. Node packages local to the repo unless Kane CLI docs require a global install.
- Keep all files inside this repo. Temporary files go in ./tmp.

## Git
- Commit after each step in TASK.md with a clear message.
- Never push. Never change repo visibility.

## Stop conditions
- Kane CLI install or auth fails for 30 minutes: stop and report exactly what failed.
- A feature is unavailable on the trial: record it in findings/ and move on. Do not work around it.
