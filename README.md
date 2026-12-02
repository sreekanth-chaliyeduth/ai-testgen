# Evaluating AI Test Generation

What an AI test generator gets right, what its evidence actually verifies, and where a reviewer adds the most value.

A small, hands-on study with TestMu AI's Kane CLI (0.10.14) on a free trial. Kane authored and ran browser tests from plain-English objectives against a deterministic web flow and a live conversational assistant. Every verdict was checked against ground truth gathered independently.

Why this exists: I wanted to understand AI-assisted test authoring hands-on, with a small budget and no special access. The goal was to learn how these tools behave, where they save effort, and where human review adds the most value. It is an exploration, not a product review or benchmark.

**Read it:** [Live website](https://ai-testgen.sreekanthc.com/) | [GitHub repository](https://github.com/sreekanth-chaliyeduth/evaluating-ai-test-generation)

## Three lessons

| Lesson | What happened | Decision |
| --- | --- | --- |
| A failed check needs triage | The invalid-login warning appeared (captured in the run's analysis screenshot) but had cleared by final validation. Kane's own triage classed it as an automation state-transition issue. | Assert short-lived feedback immediately; check persistent state separately. |
| The evidence source matters | An assertion passed with the expected 30 ft, but the value was read from the property search page, not the assistant's answer. | Constrain where the answer must come from; validate against an independent reference. |
| Check the checker | My own first rule accepted an irrelevant reply because it contained no price. | Calibrate evaluation rules against known good and bad answers before using them as a gate. |

## Results at a glance

- Authored-run verdicts that matched my criteria: **4 of 10** (3 false passes, 3 false failures).
- Agreement on the assistant: **1 of 4** with open objectives ("verify the answer"), **2 of 3** with objectives that named the expected outcome.
- In one pair of runs the assistant's reply was identical, yet Kane chose a different assertion each time and the verdicts differed.
- A reviewed test replayed **16 of 16** recorded actions with none re-authored, at **13.7 credits** against **59.6** to author.
- Total trial use: 467.0 of 1,200 credits, inside a 600-credit ceiling set before the first run.

## Repository layout

```
site/index.html            The write-up (single static page)
site/evidence/findings/    Masked evidence the page links to
  summary.md, credits.md   Verdict table, observations, credit accounting
  A1, A2                   Web flow on the vendor's practice store (assertions, screenshots, replay record)
  B1, B2                   Assistant questions with open objectives, plus manual sessions
  B1p, B2p                 Assistant questions with precise objectives
capture_chat.py            Human-in-the-loop Playwright recorder: a person types, Playwright records
golden_capture.py          One-time capture of the published reference values
AGENTS.md, TASK.md         Rules and task given to the AI coding agent (OpenCode) that ran the study
```

## Method and boundaries

- Free trial only, with a credit ceiling checked before every run.
- Automated web tests ran only on the vendor's practice store.
- The public assistant was used at ordinary visitor volume, with no account data, no personal data and no direct calls to its endpoints. Four sessions were driven by a person typing, with Playwright only recording.
- Generated tests and assertions are reported as produced.
- For publication, the assistant's operator, its name, the listing, property names, account identifiers and share links are masked. Raw logs, traces, videos and run JSON with share links are kept in a private repository.
- Not exercised: TestMu Agent Testing, HyperExecute, CI integration, visual validation, self-healing.

Independent learning exercise. No affiliation with or endorsement by the tool vendor or the assistant's operator.

## Related work

Pipeline Rescue Kit — [Live website](https://pipeline-rescue.sreekanthc.com/) | [GitHub repository](https://github.com/sreekanth-chaliyeduth/pipeline-rescue-kit)

## License

Apache-2.0
