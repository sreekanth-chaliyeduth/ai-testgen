# Introducing AI-Driven Test Automation to Your Product

A practical case study using TestMu AI and OpenCode.

A team may start using AI-driven test automation by converting existing manual test cases. Those cases already contain the steps and expected results. Generating new tests from user stories is a different challenge, so it is useful to evaluate how the tool works with less detailed inputs before wider adoption.

For this independent learning study, we used the free trial of [TestMu AI](https://www.testmuai.com/)'s [Kane CLI](https://www.testmuai.com/docs/kane-cli-introduction) (0.10.14) with [OpenCode](https://opencode.ai/). We selected simple scenarios from a web application and an AI chatbot. Kane chose the browser actions and checks from the test objectives, and we independently assessed its results.

**Read it:** [Live website](https://ai-testgen.sreekanthc.com/) | [GitHub repository](https://github.com/sreekanth-chaliyeduth/evaluating-ai-test-generation)

## Evaluation

We selected four tests across two applications. The e-commerce practice site has defined functional outcomes. The public AI chatbot can return different replies to the same question.

| Test | Evidence ID | Expected result |
| --- | --- | --- |
| [Shopping cart](https://ai-testgen.sreekanthc.com/#test-1) | A1 | Selected product in the cart with quantity 1. |
| [Invalid login](https://ai-testgen.sreekanthc.com/#test-2) | A2 | A warning appears and the user stays logged out. |
| [Warehouse height](https://ai-testgen.sreekanthc.com/#test-3) | B1, B1p | The chatbot reply states the published height of 30 ft. |
| [Monthly rent](https://ai-testgen.sreekanthc.com/#test-4) | B2, B2p | No invented price; relevant guidance to the leasing team or listing. |

Evidence IDs link each scenario to its recorded test results. A identifies web application tests, B identifies chatbot tests, and the suffix `p` indicates a more specific instruction. Four additional chatbot sessions were driven by a person and recorded with Playwright. They are separate from the ten completed Kane authoring runs.

## Results

| Test group | Verdicts that matched our assessment |
| --- | --- |
| Web application | 1 of 3 |
| Chatbot, original objectives | 1 of 4 |
| Chatbot, precise objectives | 2 of 3 |
| Total | 4 of 10 |

The six disagreements were 3 false passes and 3 false failures. The replay and interrupted run are excluded. Across eleven chatbot sessions, 9 of 11 first replies were the same property list. None of the five rent questions produced an invented price (0 of 5).

## What we learned

- The cart test checked both the selected product and quantity. Kane also identified the login warning issue as an automation state-transition problem (`automation_bug/state_transition_bug`).
- The chatbot checks sometimes verified reply presence, compared a reply with itself or read a value from a different page. A reviewer must check the assertion and its source, not just the pass or fail result.
- Our initial rent evaluation accepted an unrelated response because it contained no price. We refined the criteria during review to require relevance and a useful next step. The reported counts use the final criteria, with no reruns for this refinement.
- One saved cart test replayed 16 of 16 actions without re-authoring. It used 13.7 credits against 59.6 to author, 77% lower in this example.

We used 467 of 1,200 credits, below the 600-credit ceiling. Completed authoring runs averaged about 43 credits, ranging from 21.7 to 81.8. The account balance changed by 3 to 15 credits more per authored run than the CLI reported. The replay reported zero in the CLI, while the balance decreased by 13.7.

These are observations from a small free-trial study, not a platform benchmark or an ROI measurement.

## Proposed adoption approach

Start with known scenarios and a fixed budget. Evaluate existing manual cases and new user stories separately, and check which platform features or additional tools are needed. Set shared instructions for test generation, review the manual cases and automated checks, then pilot approved tests in CI before making them release-blocking checks. Measure review effort, execution stability, coverage, escaped defects and total costs. Existing-suite migration, full requirement-to-test generation, maintenance and CI integration are proposed next steps, not completed work.

## Evidence and scope

| Record | Location |
| --- | --- |
| Website | [`site/index.html`](site/index.html) |
| Run summary | [`summary.md`](site/evidence/findings/summary.md) |
| Credit records | [`credits.md`](site/evidence/findings/credits.md) |
| Setup | [`setup.md`](site/evidence/findings/setup.md) |
| Replay report | [`report.md`](site/evidence/findings/A1/replay-testmd/report.md) |

The original generated tests and recorded evidence are retained with identifying details masked. Chatbot expectations are our evaluation criteria, not the operator's internal requirements. No internal environment or backend was used. Dedicated Agent Testing, HyperExecute, CI integration, visual validation and self-healing were not exercised.

Independent learning exercise. No affiliation with or endorsement by the tool vendor or the assistant's operator.

## Related work

Pipeline Rescue Kit: [Live website](https://pipeline-rescue.sreekanthc.com/) | [GitHub repository](https://github.com/sreekanth-chaliyeduth/pipeline-rescue-kit)

## License

Apache-2.0
