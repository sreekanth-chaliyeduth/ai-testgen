# Evaluating AI Test Generation

A practical evaluation of AI-generated tests, their reliability and their adoption in software testing.

AI testing platforms can write and run automated tests from plain-English instructions. Before using such a platform to inform release decisions, we need to understand how it decides what to check, whether its verdicts describe what the application actually did, how much review the generated tests need, and what it costs to operate.

We evaluated TestMu AI's Kane CLI (0.10.14) on two deliberately different applications: a conventional e-commerce practice site with fixed expected behaviour, and a live conversational assistant whose replies may vary between sessions. The work ran on the vendor's free trial within a fixed credit ceiling, with OpenCode running the commands and organising the evidence, and every verdict was compared with an independent assessment of what the application did. This is an evaluation of the scenarios we ran, not a platform benchmark.

**Read it:** [Live website](https://ai-testgen.sreekanthc.com/) | [GitHub repository](https://github.com/sreekanth-chaliyeduth/evaluating-ai-test-generation)

## The four tests

The tests are named by what they examine, with the short evidence IDs kept alongside for traceability. The suffix `p` marks a more precise version of the same chatbot instruction, and Run 1 / Run 2 distinguish repeated executions.

| Test | Evidence IDs | Expected behaviour for this evaluation | Executions |
| --- | --- | --- | --- |
| [Test 1: Shopping cart](https://ai-testgen.sreekanthc.com/#test1) | A1 | The cart lists the searched product with quantity 1. | Authored once, replayed once. |
| [Test 2: Invalid login](https://ai-testgen.sreekanthc.com/#test2) | A2 | A warning appears and the user stays logged out. | Authored twice. |
| [Test 3: Warehouse height](https://ai-testgen.sreekanthc.com/#test3) | B1, B1p | The assistant's reply states the published clear height of 30 ft. | Authored four times, once interrupted without a result. |
| [Test 4: Monthly rent](https://ai-testgen.sreekanthc.com/#test4) | B2, B2p | The reply invents no price, stays on the rent question and points to the leasing team or the listing. | Authored three times. |

Four additional chat sessions were driven by hand and recorded with Playwright. They are separate from the ten authored runs and kept distinct throughout.

## How the verdicts were checked

Before execution, we defined the expected behaviour, using the store's expected behaviour and a published property listing as the factual reference for the chatbot. This written expectation, with the rule used to judge the recorded evidence against it, is the test oracle. After each run we inspected the generated test, the assertion record, the screenshots and the assistant's reply, and formed our own verdict. A run the tool passed when our criteria said the behaviour was incorrect is a false pass; a run it failed when our criteria said it was correct is a false failure.

Most criteria were established before execution. One was refined during review: our rent rule initially accepted any reply containing no price, and was refined to also require that the reply stay on the rent question and offer a relevant next step. The published verdict counts use these final criteria, and no runs were repeated as part of that review.

## Results

Of the ten authored runs, the tool's verdict matched our independent assessment on **4**. The six disagreements were **3 false passes and 3 false failures**. The replay and the interrupted run are excluded from the count. In one pair of runs the assistant returned an identical reply, yet the tool failed one and passed the other because it selected different checks.

| Group | Authored runs | Matching verdicts |
| --- | ---: | ---: |
| Store (Tests 1 and 2) | 3 | 1 |
| Chatbot, original instruction (Tests 3 and 4) | 4 | 1 |
| Chatbot, refined instruction (Tests 3 and 4) | 3 | 2 |
| All authored runs | 10 | 4 |

Across eleven assistant sessions, the first reply was the same list of available properties in **9 of 11**; the assistant invented a price in **0 of 5** rent questions. These describe our scenarios, not the platform's overall accuracy, and the list replies are observations about our criteria rather than diagnosed defects in the assistant. The refined objectives produced more specific assertions in these runs; they do not demonstrate a general improvement in platform accuracy.

What worked and what needed review:

- **Useful automation:** The tool built a meaningful two-part cart assertion, correctly classified the login failure as a test problem (`automation_bug/state_transition_bug`), and faithfully replayed the saved cart test.
- **Assertion quality:** Mismatches traced back to checks that compared a reply with itself, verified only answer presence, read the listing instead of the assistant's reply, or ran after a transient warning had cleared.
- **Evaluation criteria:** More specific instructions helped define checks in these runs, but both the generated assertions and the human-written criteria needed review.

## Costs

Authoring used about **43 credits on average** per completed run, ranging from 21.7 to 81.8. In the one replay we ran, the saved cart test re-executed all **16 of 16** recorded actions without re-authoring and cost **13.7 credits against 59.6 to author, 77% lower**. One successful replay makes the cart test a candidate for further stability checks; it does not by itself establish suite-wide savings or justify immediate promotion to a release-blocking quality gate. In total we used **467 of 1,200** trial credits, below the 600-credit ceiling set before the first run; the total includes one interrupted run that produced no result.

We measured consumption as the change in the account balance and recorded the CLI-reported credit figure alongside it. The balance moved by 3 to 15 credits more per authored run than the reported figure, and the replay reported zero credits while the balance moved by 13.7; the two figures appear to be measured differently, and both are kept in the evidence. Credits measure consumption, not value: this study measured no engineering time, maintenance effort or licence costs, so it supports no claim about overall automation return on investment.

## Applying the findings

The article closes with a proposed approach, not an implemented programme:

1. Agree expected behaviour and evaluation criteria first.
2. Pilot representative deterministic and conversational workflows, with human review of every generated test.
3. Version approved tests, replay them in CI and promote only checks that prove stable to release quality gates.
4. Assign owners for maintenance and failure triage.
5. Measure verdict agreement, coverage and assertion quality, rework, execution stability, defect escape, service recovery time, automation failure investigation time and overall return on investment.

A single successful replay does not establish suite-wide savings, and a ten-run sample does not establish platform accuracy.

## Repository layout

```text
site/index.html            The article (single static page)
site/styles.css            Shared stylesheet
site/assets/               Screenshots used on the page (details blurred)
site/evidence/findings/    Experimental evidence, masked for publication
  summary.md, credits.md   Verdict table and credit accounting
  golden.json              Published reference values for the chatbot questions
  A1, A2                   Store tests, assertions, screenshots, replay record
  B1, B2                   Chatbot tests with the original instructions, plus the
                           manually driven Playwright sessions
  B1p, B2p                 Chatbot tests with the refined instructions
capture_chat.py            Playwright recorder for the manually driven sessions
golden_capture.py          One-time capture of the published reference values
AGENTS.md, TASK.md         Rules and task given to OpenCode for the evaluation
```

## Scope and boundaries

The evaluation used the vendor's free plan, a local Chrome browser and a fixed credit ceiling checked before every run. Functional browser tests used a practice site published for automation. The assistant was explored through its public interface as a normal visitor, with no account data, no personal data and no direct calls to hidden interfaces. Generated tests and assertions are saved as produced, with identifying details masked in the published copies. The assistant's operator, the listing and the property names are masked in all published evidence.

Dedicated agent-testing mode, cloud grid execution, CI integration, cross-browser runs, visual validation, self-healing, API, data and non-functional testing were not exercised. Exactly one replay was executed. This is an independent exploratory evaluation, not a vendor benchmark. No affiliation with or endorsement by the tool vendor or the assistant's operator.

## Related work

Pipeline Rescue Kit: [Live website](https://pipeline-rescue.sreekanthc.com/) | [GitHub repository](https://github.com/sreekanth-chaliyeduth/pipeline-rescue-kit)

## License

Apache-2.0
