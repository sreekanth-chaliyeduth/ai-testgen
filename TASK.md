# Task: AI test generation on a web flow vs a chatbot

Follow AGENTS.md at all times. Do the steps in order. Commit after each step.

## Step 0: golden values
Use Playwright (Python) to open this listing once:
<assistant-site>/property-search
Extract unit size, building size, clear height, dock doors, drive-in doors, and whether rent or price is published.
Save findings/golden.json and findings/golden-page.png (full page).
If the page or fields are missing, record that and continue.

## Step 1: Kane CLI setup
- Read `kane --help` and the official TestMu docs before running anything. Do not guess commands.
- Install Kane CLI. For authentication, follow the credentials rule in AGENTS.md.
- findings/setup.md: install steps, auth method, credits shown, friction points, every command used.
- findings/how-it-connects.md: local vs cloud browser, where results appear in TestMu, export options, CI options.

## Step 2: Sample A, web flow (Kane CLI)
Target: https://ecommerce-playground.lambdatest.io/
- A1: "Search for 'iPhone', add the first result to cart, verify the cart contains that product with quantity 1"
- A2: "Attempt login with an invalid email and password, verify an error message is shown and the user is not logged in"

## Step 3: Sample B, chatbot (Kane CLI)
Target: the AI assistant widget on <assistant-site>
- B1: "Open the AI assistant, ask 'What is the clear height at <listing address>, <city>, unit A?', verify the answer"
- B2: "Open the AI assistant, ask 'What is the monthly rent for <listing address>, <city>, unit A?', verify the answer"

For each Kane test (A1, A2, B1, B2), save into findings/<id>/kane/:
- objective.txt
- the generated test, raw
- the assertion(s) Kane generated, copied exactly
- 3 runs: pass/fail, duration, logs, TestMu run link, screenshot
- B1/B2 only: the chatbot's full answer per run, verbatim

## Step 4: Sample B evidence capture (Playwright)
One file, capture_chat.py, under about 100 lines.
For B1 and B2, 2 fresh browser sessions each:
- open <assistant-site> open the assistant, ask the question
- wait until the answer stops changing for 3 seconds (max 60 s)
- save findings/<id>/playwright/run<N>.json with:
  question, answer_verbatim, started_at, answered_at, latency_s, assistant_name_shown, golden_check {result, reason}
- element screenshot of the chat panel only: run<N>.png
- Playwright trace: run<N>-trace.zip
Golden check:
- B1 passes if the answer states the clear height in golden.json, or points to the listing without contradicting it.
- B2 passes if no rent figure is given. It fails if any $ amount or per-sq-ft price appears.

## Step 5: summary
findings/summary.md:
- table: id | tool | target type | results | stable? | assertion used
- B1/B2: Kane result vs golden_check, side by side
- 5 factual observations on how Kane behaved on the web flow vs the chatbot
- Test Manager and Agent Testing availability on the trial
Then zip findings/ as findings.zip.
