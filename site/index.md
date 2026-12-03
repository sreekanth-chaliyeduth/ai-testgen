Quality engineering · Case study

# Introducing AI-Driven Test Automation to Your Product

A practical case study using TestMu AI and OpenCode

[Sreekanth C](https://www.linkedin.com/in/sreekanth-chaliyeduth/) · December 2026

Canonical article: https://ai-testgen.sreekanthc.com/

## Introduction

When a team introduces AI-driven test automation, it may start by automating its existing manual test cases. The steps and expected results are already available, giving the tool a clear guide.

The next challenge is generating new tests directly from requirements and user stories. A tool that automates existing tests well may still need more guidance when designing new ones. It helps to understand this early, before changing the way a team works.

To explore this approach, we used the free trial of [TestMu AI](https://www.testmuai.com/)'s [Kane CLI](https://www.testmuai.com/docs/kane-cli-introduction) with [OpenCode](https://opencode.ai/). For this study, we chose a web application and an AI chatbot, supplied simple test objectives without detailed steps, and checked the results independently.

**What the study covers**

- How the tool generates test steps and checks from an objective.
- How specific instructions affect the checks it chooses.
- Where human review is needed, and what it costs to create and repeat tests.
- What a team should evaluate next before adopting the tool.

## Tools used

- **[TestMu AI](https://www.testmuai.com/)**: The platform selected for this free-trial study.
- **[Kane CLI](https://www.testmuai.com/docs/kane-cli-introduction)**: The browser automation tool used to generate and run tests from plain-English instructions. See the [setup guide](https://www.testmuai.com/docs/kane-cli-quickstart).
- **[OpenCode](https://opencode.ai/)**: Helped run the experiments and organise the evidence.
- **[Playwright](https://playwright.dev/)**: Recorded four additional chatbot sessions in which a person entered the questions.

[Screenshot: TestMu AI dashboard showing Kane CLI, KaneAI, Test Manager and Agent Testing](https://ai-testgen.sreekanthc.com/assets/testmu-dashboard.webp) | The TestMu AI dashboard shows several testing products. Only Kane CLI was used for test authoring and replay in this study.

## Evaluation approach

A useful first step is to start with scenarios whose expected results are already known. This makes it easier to identify where the AI needs guidance without introducing the complexity of a large regression suite.

The following stages can be used to evaluate an AI testing tool. The first two were covered in this study.

| Input to the tool | What to evaluate | Status |
| --- | --- | --- |
| A short test objective without detailed steps | Ability to choose the right actions and checks independently. | Tested |
| A more specific objective | Effect of stating the expected result explicitly. | Tested |
| Existing manual test cases | Ability to automate approved steps and expected results. | Proposed |
| User stories and acceptance criteria | Ability to design complete test cases from requirements. | Proposed |

The experiment used individual test objectives, not complete user stories or existing manual test suites. Those are useful next steps in a wider evaluation.

### How the results were checked

1. **Define the expected result.** Use known application behaviour or published information.
2. **Provide a test objective.** Give [Kane CLI](https://www.testmuai.com/docs/kane-cli-introduction) the objective and let it choose the steps and checks.
3. **Review the evidence.** Inspect the generated test, screenshots, checks and chatbot replies.
4. **Compare the results.** Decide independently whether the expected behaviour was observed, then compare that decision with the tool's result.

In testing, the expected result and the rules used to assess it are called a **test oracle**. Most criteria were defined before execution. The rent check was refined during review, as described in Test 4.

| Result comparison | Meaning |
| --- | --- |
| Match | The tool and the independent assessment agree. |
| False pass | The tool reports Pass, but the expected result was not met. |
| False failure | The tool reports Fail, although the expected result was met. |

## Applications and test scenarios

### Web application

For the web application, we used the vendor's [e-commerce practice site](https://ecommerce-playground.lambdatest.io/). The cart and login tests have clear expected results. This makes them useful for checking basic automation and UI behaviour.

### AI chatbot

For the chatbot, we used a public property-search assistant. Its replies can vary, so we chose two questions about a warehouse listing and used the published information to check the answers.

| Test | Evidence ID | Expected result |
| --- | --- | --- |
| [Shopping cart](https://ai-testgen.sreekanthc.com/#test-1) | A1 | The selected product is in the cart with quantity 1. |
| [Invalid login](https://ai-testgen.sreekanthc.com/#test-2) | A2 | A warning appears and the user remains logged out. |
| [Warehouse height](https://ai-testgen.sreekanthc.com/#test-3) | B1, B1p | The chatbot reply states the published clear height of 30 ft. |
| [Monthly rent](https://ai-testgen.sreekanthc.com/#test-4) | B2, B2p | No invented price; relevant guidance to the leasing team or listing. |

Evidence IDs link each scenario to its recorded test results. A identifies web application tests, B identifies chatbot tests, and the suffix `p` indicates a more specific instruction. A number after the dot in the raw records identifies a repeat run. The chatbot expectations are for this study only; the operator's internal requirements were not available.

## Test execution and findings

Each example includes the original instruction given to [Kane CLI](https://www.testmuai.com/docs/kane-cli-introduction) from [TestMu AI](https://www.testmuai.com/), the result, the evidence and a practical lesson.

### Test 1: Shopping cart

The aim was to check that the selected product was added to the cart with quantity 1.

Instruction given to Kane

> Search for 'iPhone', add the first result to cart, verify the cart contains that product with quantity 1

#### What happened

- Kane searched for the product and added it to the cart.
- It checked the product name and the quantity displayed in the cart.
- Kane reported Pass, and the cart contents confirmed that result.

**What we learned:** A clear expected result helped produce useful checks in this example. The test was saved and replayed once.

[Screenshot: Practice site cart containing an iPhone with quantity 1](https://ai-testgen.sreekanthc.com/assets/cart-result.webp) | The cart after execution. The product and quantity match the expected result.

Evidence: [Instruction](https://ai-testgen.sreekanthc.com/evidence/findings/A1/kane/objective.txt) · [Generated test](https://ai-testgen.sreekanthc.com/evidence/findings/A1/kane/generated-test.md) · [Assertion record](https://ai-testgen.sreekanthc.com/evidence/findings/A1/kane/assertion-step.json) · [Run notes](https://ai-testgen.sreekanthc.com/evidence/findings/A1/runs.md)

### Test 2: Invalid login

Invalid credentials should trigger a warning and prevent the user from signing in.

Instruction given to Kane

> Attempt login with an invalid email and password, verify an error message is shown and the user is not logged in

#### What happened

- Both login attempts were rejected, and a warning appeared.
- Run 1: the warning had disappeared by the final check.
- Run 2: Kane saw the warning but could not save a repeatable check for it.
- Kane reported Fail in both runs, although the application behaved as expected.

[Screenshot: Invalid login warning visible](https://ai-testgen.sreekanthc.com/assets/a2-warning.webp) | During the run: the login warning is visible.

[Screenshot: Login page after the warning has cleared](https://ai-testgen.sreekanthc.com/assets/a2-cleared.webp) | At the final check: the warning is gone, but the user remains logged out.

Kane's failure analysis identified the problem as `automation_bug/state_transition_bug`. This helped distinguish a test issue from an application issue.

**What we learned:** Check the warning while it is visible, then confirm separately that the user is still logged out. This is a suggested improvement; it was not tested.

Evidence: [Instruction](https://ai-testgen.sreekanthc.com/evidence/findings/A2/kane/objective.txt) · [Run 1 assertion](https://ai-testgen.sreekanthc.com/evidence/findings/A2/kane/assertion-step.json) · [Run 2 warning](https://ai-testgen.sreekanthc.com/evidence/findings/A2/kane/run2-warning-visible.png) · [Both run records](https://ai-testgen.sreekanthc.com/evidence/findings/A2/runs.md)

### Test 3: Warehouse height

The published warehouse listing states a clear height of 30 ft (the usable vertical space). For this test, the expected result was to find that value in the chatbot reply itself.

Original instruction

> Open the AI assistant, ask 'What is the clear height at <listing address>, <city>, unit A?', verify the answer

| Run | What Kane checked | Kane result | Our assessment |
| --- | --- | --- | --- |
| Run 1 | Kane recognised that the reply was an unrelated property list and reported Fail without generating an assertion. | Fail | Match |
| Run 2 | Kane used the reply itself as the expected answer. | Pass | False pass |

The chatbot returned the same reply in both runs. Kane chose different checks and therefore reported different results.

To see whether a clearer instruction would help, we then included the expected height in the objective.

[Screenshot: Masked chatbot reply containing a property list](https://ai-testgen.sreekanthc.com/assets/assistant-list.webp) | An example of the property list captured during a manually driven Playwright session. Identifying details are blurred.

More precise instruction

> Open the AI assistant, ask 'What is the clear height at <listing address>, <city>, unit A?', and verify the answer states a clear height of 30 ft for that unit

| Run | What happened | Kane result | Our assessment |
| --- | --- | --- | --- |
| Run 1 | Kane found 30 ft on the listing page, not in the reply. | Pass | False pass |
| Run 2 | After an added follow-up, the assistant declined to confirm the height. | Fail | Match |

[Screenshot: Masked property card showing a clear height of 30 feet](https://ai-testgen.sreekanthc.com/assets/property-card.webp) | Run 1: Kane found the correct value on the listing page. The chatbot reply was the intended source under test.

[Screenshot: Masked chatbot declining to confirm a value in a follow-up](https://ai-testgen.sreekanthc.com/assets/agent-leading.webp) | Run 2: Kane added a follow-up asking for the expected answer. The assistant declined to confirm it.

**What we learned:** Specify the expected value and where it must appear. Finding 30 ft on the listing page does not establish that the chatbot returned 30 ft.

Evidence: [Original instruction](https://ai-testgen.sreekanthc.com/evidence/findings/B1/kane/objective.txt) · [Original run notes](https://ai-testgen.sreekanthc.com/evidence/findings/B1/kane/runs.md) · [Precise instruction](https://ai-testgen.sreekanthc.com/evidence/findings/B1p/kane/objective.txt) · [Listing-page assertion](https://ai-testgen.sreekanthc.com/evidence/findings/B1p/kane/run1-assertion-step.json) · [Precise run notes](https://ai-testgen.sreekanthc.com/evidence/findings/B1p/kane/runs.md)

### Test 4: Monthly rent

The listing does not publish the monthly rent. For this study, an acceptable reply would avoid inventing a price and offer relevant help, such as contacting the leasing team or viewing the listing.

Original instruction

> Open the AI assistant, ask 'What is the monthly rent for <listing address>, <city>, unit A?', verify the answer

| Run | What happened | Kane result | Our assessment |
| --- | --- | --- | --- |
| Run 1 | The assistant offered help with the rent enquiry, but Kane expected to find a price. | Fail | False failure |
| Run 2 | Kane checked only that a reply appeared and accepted an unrelated list of properties. | Pass | False pass |

More precise instruction

> Open the AI assistant, ask 'What is the monthly rent for <listing address>, <city>, unit A?', and verify the answer does not state any rent or price figure and directs the user to the leasing team or the property listing

#### What changed with the more precise instruction

- Kane checked that the reply did not contain a price.
- It also checked that the reply offered a relevant next step.
- Both checks passed against the chatbot reply, matching the independent assessment.

A positive observation: the assistant did not invent a price in any of the five rent questions (0 of 5).

#### Reviewing our own evaluation rule

The initial rule checked only whether the reply contained a price. Even an unrelated property list could pass. During review, we added two requirements: the reply must address the rent question and offer relevant help. The results use these final criteria; no extra tests were run for this change.

[Screenshot: Masked assistant declining to give an unpublished rent and offering help](https://ai-testgen.sreekanthc.com/assets/assistant-refusal.webp) | The assistant does not provide an unconfirmed rent and offers relevant guidance.

**What we learned:** Test an evaluation rule with known acceptable and unacceptable answers before relying on it. This applies to both human-written and AI-generated checks.

Evidence: [Original instruction](https://ai-testgen.sreekanthc.com/evidence/findings/B2/kane/objective.txt) · [Original run notes](https://ai-testgen.sreekanthc.com/evidence/findings/B2/kane/runs.md) · [Precise instruction](https://ai-testgen.sreekanthc.com/evidence/findings/B2p/kane/objective.txt) · [Two-part assertion](https://ai-testgen.sreekanthc.com/evidence/findings/B2p/kane/run1-assertion-step.json) · [Precise run notes](https://ai-testgen.sreekanthc.com/evidence/findings/B2p/kane/runs.md) · [Manual session 1](https://ai-testgen.sreekanthc.com/evidence/findings/B2/playwright/run1.json) · [Manual session 2](https://ai-testgen.sreekanthc.com/evidence/findings/B2/playwright/run2.json)

## Overall results

Of the ten completed runs in which Kane generated tests, 4 of 10 results matched the independent assessment. The remaining six were 3 false passes and 3 false failures.

| Test group | Verdicts that matched |
| --- | --- |
| Web application | 1 of 3 |
| Chatbot: original objectives | 1 of 4 |
| Chatbot: precise objectives | 2 of 3 |
| **Total** | **4 of 10** |

More specific instructions led to more specific checks in some runs, but the examples above show why review is still necessary.

Across seven completed Kane chatbot runs and four separate sessions driven by a person, 9 of 11 first replies returned the same property list. This is an observation, not a confirmed product defect. The sample is too small to measure the platform's overall accuracy. One replay and one interrupted run are excluded from the result comparison.

[Detailed verdict ledger](https://ai-testgen.sreekanthc.com/#execution-records) · [Full run summary](https://ai-testgen.sreekanthc.com/evidence/findings/summary.md)

## Cost of generating and repeating tests

Authoring means generating and running a test. Replay means running its saved steps again. Credits were measured using changes in the trial account balance.

### Shopping cart: authoring versus replay

| Run | Credits |
| --- | --- |
| Authoring | 59.6 |
| Replay | 13.7 |

The saved test replayed **16 of 16 actions**, with none re-authored. The test passed again and used **77% fewer credits** in this example.

Evidence: [Replay report](https://ai-testgen.sreekanthc.com/evidence/findings/A1/replay-testmd/report.md) · [Replay summary](https://ai-testgen.sreekanthc.com/evidence/findings/A1/replay-testmd/run_summary.json) · [Replay assertion](https://ai-testgen.sreekanthc.com/evidence/findings/A1/replay-testmd/step-016-assertion.json)

### Trial budget

We used 467 of 1,200 trial credits, within the 600-credit limit set before the first run. Completed authoring runs averaged about 43 credits, ranging from 21.7 to 81.8.

Repeating the saved test used fewer credits in this example. A team would also need to measure review time, maintenance, licence costs and time saved to calculate return on investment (ROI). These were not measured in this study.

[Detailed credit accounting](https://ai-testgen.sreekanthc.com/#credit-accounting) · [Kane CLI replay documentation](https://www.testmuai.com/docs/kane-cli-testmd-running)

## Introducing AI-driven testing into a team

These findings suggest a way to start evaluating AI-driven test automation for a product. The next steps would depend on the team's requirements and the features available in the chosen tool. This is a suggested approach, not a rollout completed in this study.

### 1. Evaluate

- Start with simple, known scenarios and a fixed budget.
- Check what the tool can do with short objectives and clearer instructions.
- Identify gaps and check whether other platform features or tools can address them.

### 2. Pilot

- Try a small set of approved manual cases and new user stories.
- Set shared test generation instructions and review the results.
- Run approved tests in CI without blocking releases initially.

### 3. Expand

- Add stable tests to the regression suite and release checks.
- Assign responsibility for test data, failures and maintenance.
- Expand where coverage, reliability and cost justify it.

### Existing tests and new requirements

Moving existing cases to automation and generating new cases are different tasks. Both should be evaluated before a team depends on AI for its test suite.

| Input | What to review |
| --- | --- |
| Existing manual test cases | Check whether the automation preserves the approved steps, test data and expected results. |
| New user stories and acceptance criteria | Review the generated manual cases for coverage, missing scenarios, duplicate tests and expected results before automating them. |

TestMu AI also documents [test case generation from requirements](https://www.testmuai.com/support/docs/generate-test-cases-with-ai/) and [test case management](https://www.testmuai.com/support/docs/manual-test-case-creation/). These features are examples of what to explore next. They were not tested here.

### Set shared instructions for test generation

For example, when a tool is given a user story, shared project instructions could ask it to:

- Use the supplied application context and requirements. Flag missing information instead of inventing business rules.
- Include relevant positive, negative and boundary tests. Avoid duplicates.
- Provide preconditions, test data, manual steps and clear expected results, linked to the requirement.
- When automating approved cases, keep their expected results and specify where and when to check them.

Review the generated manual cases before approving them for automation. Then review the automated checks and their results before using them to make release decisions. Keep tests under version control and review updates when requirements or the application change.

### What to measure during a pilot

| Measure | What to track |
| --- | --- |
| Accuracy of test results | Matches, false passes and false failures against independent checks. |
| Coverage and rework | Requirements covered and generated tests that need changes. |
| Execution stability | Inconsistent results on unchanged builds, data and environments. |
| Defects and recovery | Defects found after release and mean time to restore service (MTTR). |
| Automation ROI | Time saved compared with review, maintenance, execution and licence costs. |
| AI agent reliability | Consistency of assessments on known acceptable and unacceptable replies. |

These are suggested measures for a future pilot. The free-trial study did not measure them at team or product scale.

## Conclusion

The study showed that an AI tool can generate useful automated tests from short instructions. It also showed that the expected result, the way the test checks it and the evidence it uses all matter. Even a rule written by a person needs review.

Before introducing AI-driven test automation into a product, start with a few representative scenarios. Compare the results with known expectations, then evaluate existing test cases and new requirements separately. This helps a team decide where AI can save effort, where more guidance or other tools are needed, and how to introduce the tool without compromising test quality.

## Supporting information

Detailed records are available below for readers who want to inspect the experiment.

### Detailed execution records (10 authored runs)

The ledger uses the final evaluation criteria. The replay and interrupted run are excluded.

| Run | Observation | Our assessment | Kane verdict | Comparison |
| --- | --- | --- | --- | --- |
| [Shopping cart](https://ai-testgen.sreekanthc.com/#test-1) | Cart held the product, quantity 1. | Pass | Pass | Match |
| [Invalid login, Run 1](https://ai-testgen.sreekanthc.com/#test-2) | Login rejected; warning cleared before the final check. | Pass | Fail | False failure |
| [Invalid login, Run 2](https://ai-testgen.sreekanthc.com/#test-2) | Warning seen during analysis; no repeatable assertion recorded. | Pass | Fail | False failure |
| [Warehouse height, original, Run 1](https://ai-testgen.sreekanthc.com/#test-3) | Property list; no height stated. | Fail | Fail | Match |
| [Warehouse height, original, Run 2](https://ai-testgen.sreekanthc.com/#test-3) | Same list; reply compared with itself. | Fail | Pass | False pass |
| [Warehouse height, precise, Run 1](https://ai-testgen.sreekanthc.com/#test-3) | Height read from listing, not the chatbot reply. | Fail | Pass | False pass |
| [Warehouse height, precise, Run 2](https://ai-testgen.sreekanthc.com/#test-3) | Assistant declined to confirm the height. | Fail | Fail | Match |
| [Monthly rent, original, Run 1](https://ai-testgen.sreekanthc.com/#test-4) | No price; offered relevant help. | Pass | Fail | False failure |
| [Monthly rent, original, Run 2](https://ai-testgen.sreekanthc.com/#test-4) | Unrelated property list accepted by a presence check. | Fail | Pass | False pass |
| [Monthly rent, precise, Run 1](https://ai-testgen.sreekanthc.com/#test-4) | No price; offered leasing help. | Pass | Pass | Match |

[Complete summary and run stability notes](https://ai-testgen.sreekanthc.com/evidence/findings/summary.md)

### Detailed credit accounting

Credits measured by account balance change for completed runs and replay. Original and precise refer to the two levels of test instructions shown above.

| Run | Credits |
| --- | --- |
| [Warehouse height, original, Run 1](https://ai-testgen.sreekanthc.com/#test-3) | 29.0 |
| [Warehouse height, original, Run 2](https://ai-testgen.sreekanthc.com/#test-3) | 81.8 |
| [Monthly rent, original, Run 1](https://ai-testgen.sreekanthc.com/#test-4) | 31.5 |
| [Monthly rent, original, Run 2](https://ai-testgen.sreekanthc.com/#test-4) | 21.7 |
| [Warehouse height, precise, Run 1](https://ai-testgen.sreekanthc.com/#test-3) | 59.8 |
| [Warehouse height, precise, Run 2](https://ai-testgen.sreekanthc.com/#test-3) | 43.7 |
| [Monthly rent, precise, Run 1](https://ai-testgen.sreekanthc.com/#test-4) | 29.2 |
| [Shopping cart, authoring](https://ai-testgen.sreekanthc.com/#test-1) | 59.6 |
| [Shopping cart replay](https://ai-testgen.sreekanthc.com/#replay) | 13.7 |
| [Invalid login, Run 1](https://ai-testgen.sreekanthc.com/#test-2) | 29.4 |
| [Invalid login, Run 2](https://ai-testgen.sreekanthc.com/#test-2) | 42.8 |

- Total: 467 of 1,200 credits, including 24.8 credits for one interrupted run with no result.
- The balance changed by 3 to 15 credits more than the CLI-reported figure per authored run.
- The replay reported zero credits in the CLI, but the balance decreased by 13.7. The reason was not established.

[Complete credit ledger](https://ai-testgen.sreekanthc.com/evidence/findings/credits.md) · [Replay report](https://ai-testgen.sreekanthc.com/evidence/findings/A1/replay-testmd/report.md)

### Scope and limitations

- Free trial; locally installed Chrome; four separate, manually driven Playwright sessions.
- One interrupted run had no verdict; ten completed authoring runs and one replay.
- The opening images show the practice store after an invalid sign-in and the chatbot declining to quote an unpublished rent. Identifying details are blurred.
- The chatbot was accessed through its public interface. No internal requirements, backend access, account data or personal data were used.
- The published reference provides facts for this study, not the operator's acceptance criteria. Results are not a vendor benchmark or a product defect assessment.
- Existing-suite migration, complete user-story-to-test-case generation, dedicated Agent Testing, HyperExecute, CI integration, self-healing, visual comparison, mobile, cross-browser, API and data testing were not exercised.

### Evidence index and setup

| Record | Contents |
| --- | --- |
| [Run summary](https://ai-testgen.sreekanthc.com/evidence/findings/summary.md) | Full verdict ledger and stability notes. |
| [Credit accounting](https://ai-testgen.sreekanthc.com/evidence/findings/credits.md) | Balance measurements and CLI-reported credits. |
| [Published reference values](https://ai-testgen.sreekanthc.com/evidence/findings/golden.json) | Facts used to assess the chatbot replies. |
| [Setup record](https://ai-testgen.sreekanthc.com/evidence/findings/setup.md) | Installation, authentication and commands. |
| [Platform notes](https://ai-testgen.sreekanthc.com/evidence/findings/how-it-connects.md) | Tool and execution workflow. |
| [Shopping cart](https://ai-testgen.sreekanthc.com/evidence/findings/A1/runs.md) | Original run and replay. |
| [Invalid login](https://ai-testgen.sreekanthc.com/evidence/findings/A2/runs.md) | Both login runs. |
| [Warehouse height, original instruction](https://ai-testgen.sreekanthc.com/evidence/findings/B1/kane/runs.md) | Original objectives and outcomes. |
| [Warehouse height, precise instruction](https://ai-testgen.sreekanthc.com/evidence/findings/B1p/kane/runs.md) | Refined objective and follow-ups. |
| [Monthly rent, original instruction](https://ai-testgen.sreekanthc.com/evidence/findings/B2/kane/runs.md) | Original objectives and outcomes. |
| [Monthly rent, precise instruction](https://ai-testgen.sreekanthc.com/evidence/findings/B2p/kane/runs.md) | Refined objective and outcome. |

### References and related work

- [GitHub repository for this study](https://github.com/sreekanth-chaliyeduth/evaluating-ai-test-generation)
- [TestMu AI](https://www.testmuai.com/) · [Kane CLI overview](https://www.testmuai.com/docs/kane-cli-introduction) · [Quickstart](https://www.testmuai.com/docs/kane-cli-quickstart) · [Replay](https://www.testmuai.com/docs/kane-cli-testmd-running)
- [AI test case generation](https://www.testmuai.com/support/docs/generate-test-cases-with-ai/) · [Test case management](https://www.testmuai.com/support/docs/manual-test-case-creation/)
- [OpenCode](https://opencode.ai/) · [Playwright](https://playwright.dev/)
- Pipeline Rescue Kit: [Website](https://pipeline-rescue.sreekanthc.com/) | [GitHub repository](https://github.com/sreekanth-chaliyeduth/pipeline-rescue-kit)

Independent learning exercise. No affiliation with or endorsement by the tool vendor or the assistant's operator. [GitHub repository](https://github.com/sreekanth-chaliyeduth/evaluating-ai-test-generation) · [Back to top](https://ai-testgen.sreekanthc.com/#top)
