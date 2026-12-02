# Step 1: Kane CLI setup

## Install

- Kane CLI version: `0.10.14`.
- Installed with npm (`@testmuai/kane-cli`) under nvm, as reported by the user. Node/npm are not on the default shell PATH; each shell used `source ~/.nvm/nvm.sh` first.
- A Homebrew install (`brew install LambdaTest/kane/kane-cli`) was started first, then interrupted by the user before it completed. It was not used.
- Google Chrome is already installed at `/Applications/Google Chrome.app`.

## Authentication

- Method: OAuth.
- Profile: `test`.
- Environment: `prod`.
- User shown by `kane-cli whoami`: `<user>`.
- Token state: valid.
- No credentials or access keys were read, printed, or saved.
- Login screenshot: `findings/screenshots/kane-login.png` (TestMu AI dashboard home after OAuth login).

## Test Manager target

From `kane-cli config show`:

- Project: `ai-testgen-in-practice` (`<id>`)
- Folder: `case-study` (`<id>`)
- Model: `v16-alpha`
- Mode: `testing`
- Assertion mode: `dom`
- Default start URL: `https://kaneai-playground.lambdatest.io`

## Credits shown

`kane-cli balance` printed:

```
Available credits: 1200
```

Dashboard screenshot: `findings/screenshots/credits-dashboard.png` (Billing > Credits; 1.2K total, 60 used, 1.14K available at capture time).

Details and per-run accounting are in `findings/credits.md`.

## Friction points

- The binary is `kane-cli`, not `kane`; `kane` is not a command.
- Node and npm were missing from the default shell PATH. nvm has to be sourced in every new shell.
- Every command printed: `Skill update available: not installed → 0.1.4 — run kane-cli install skill`.

## Commands used in this step

```bash
source ~/.nvm/nvm.sh && kane-cli --version
source ~/.nvm/nvm.sh && kane-cli --help
source ~/.nvm/nvm.sh && kane-cli run --help
source ~/.nvm/nvm.sh && kane-cli whoami
source ~/.nvm/nvm.sh && kane-cli balance
source ~/.nvm/nvm.sh && kane-cli config show
```

## Sources read before installing or running

- https://www.testmuai.com/docs/kane-cli-installation
- https://www.testmuai.com/docs/kane-cli-quickstart
- https://www.testmuai.com/docs/kane-cli-cli-reference
- https://www.testmuai.com/docs/kane-cli-authentication
- https://www.testmuai.com/docs/kane-cli-tms-integration
- https://www.testmuai.com/docs/kane-cli-evidence
- https://www.testmuai.com/docs/kane-cli-cicd
- https://www.testmuai.com/kane-cli/llms.txt
