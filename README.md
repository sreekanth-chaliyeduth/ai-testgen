# Evaluating AI Test Generation

How we validate AI-generated tests before they inform release decisions.

AI-generated tests can reduce manual authoring, but their verdicts need independent validation. This free-trial evaluation used TestMu AI's Kane CLI (0.10.14) on a live conversational assistant and the vendor's practice web store. OpenCode ran the commands and organised the evidence. Kane selected the steps and assertions from one plain-English objective per test. We compared the verdicts with our evaluation criteria, using application state and a published reference.

**Read it:** [Live website](https://ai-testgen.sreekanthc.com/) | [GitHub repository](https://github.com/sreekanth-chaliyeduth/evaluating-ai-test-generation)

## Approach

1. **Define the oracle.** Define expected outcomes and evidence sources from application state or a published reference before execution.
2. **Author with the agent.** Provide one objective per test; let the agent select steps and assertions.
3. **Compare verdicts.** Compare each verdict with the oracle and retain assertion records.
4. **Define adoption criteria.** Use the findings to propose review responsibilities, action limits and CI quality gates.

## Findings

| Area | Evidence | Practice it supports |
| --- | --- | --- |
| AI agent evaluation | An assertion passed with the expected 30 ft, but the value was read from the property search page, not the assistant's reply. | Specify the response or state under test and validate against an independent reference. |
| Test oracles | Our initial rule-based evaluator accepted an off-topic reply because it contained no price. | Calibrate evaluators against known acceptable and unacceptable responses before using them as quality gates. |
| Functional automation | The invalid-login warning appeared, but had cleared by the final validation. The platform's triage identified an automation state-transition issue. | Assert transient feedback immediately after the action; check persistent state separately. |

## Results at a glance

- Completed authored verdicts that matched our evaluation criteria: **4 of 10** (3 false passes, 3 false failures). The replay and interrupted run are excluded.
- Chatbot: **1 of 4** with open objectives ("verify the answer"), **2 of 3** with objectives that named the expected outcome.
- The assistant returned the same property list first in 9 of 11 sessions. An invented price appeared in 0 of 5 rent questions.
- Web flow: **1 of 3** authored verdicts matched the criteria. One saved test replayed **16 of 16** actions without re-authoring, using **13.7 credits** against **59.6** to author (77% lower).
- Total trial use: 467 of 1,200 credits, within the 600-credit ceiling set before execution. The total includes one interrupted run. Costs are measured from account balance changes.

## Repository layout

```
site/index.html            The write-up (single static page)
site/styles.css            Shared stylesheet
site/assets/               Screenshots used on the page (details blurred)
site/evidence/findings/    Masked evidence the page links to
  summary.md, credits.md   Verdict table, observations, credit accounting
  B1, B2                   Assistant questions with open objectives, plus manual sessions
  B1p, B2p                 Assistant questions with precise objectives
  A1, A2                   Web flow on the vendor's practice store (assertions, screenshots, replay record)
capture_chat.py            Human-in-the-loop Playwright recorder: a person types, Playwright records
golden_capture.py          One-time capture of the published reference values
AGENTS.md, TASK.md         Rules and task given to the AI coding agent (OpenCode) that ran the evaluation
```

## Method and boundaries

- Free trial, with a credit ceiling checked before every run.
- Functional browser tests used the vendor's practice store.
- The assistant was explored through its public interface using agent-driven and manually driven browser sessions, with no account data, personal data or direct endpoint calls. Four manually driven sessions were recorded with Playwright. No internal requirements or environments were available.
- Generated tests and assertions are reported as produced, with verdicts compared against our exploratory criteria rather than internal product requirements.
- The assistant's operator, its name, the listing, property names, account identifiers and share links are masked. Screenshots are blurred where they show names, addresses or branding.
- Not covered: TestMu Agent Testing, HyperExecute, CI integration, cross-browser runs, visual validation, self-healing, API, data or non-functional testing. The rollout and metrics on the site are proposed practices, not implemented results.

Independent exploratory evaluation, not a product benchmark. No affiliation with or endorsement by the tool vendor or the assistant's operator.

## Related work

Pipeline Rescue Kit: [Live website](https://pipeline-rescue.sreekanthc.com/) | [GitHub repository](https://github.com/sreekanth-chaliyeduth/pipeline-rescue-kit)

## License

Apache-2.0
