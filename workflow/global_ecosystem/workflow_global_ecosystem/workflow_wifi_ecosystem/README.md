# WiFi Ecosystem Workflow

Canonical workflow package for the WiFi ecosystem, mirrored across the repository and backend workflow trees.

- Workflow definition: `workflow_wifi_ecosystem.yml`
- CI entry points: `continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_wifi_ecosystem/` and its backend counterpart.
- The active GitHub Actions entry point remains `.github/workflows/workflow_wifi_ecosystem.yml`; these six package copies provide the requested workflow-tree mirrors.
- The workflow validates repository contracts only; it does not claim live WiFi hardware or provider connectivity.
