# Adobe Master Governance Core Ecosystem

The master workflow checks the Adobe CI indexes and workflow copies, then runs the Core, API, Engine, Database, Provider, Storage, Cloud, Configuration, DNS, Integration, Model, Monitoring, Server and both governance suites offline in Python and PHP.

- [Master workflow](../../../../../../.github/workflows/workflow_adobe_master_governance_core_ecosystem.yml)
- [Backend CI index](../../../../../continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.yml)
- [Provider governance](../adobe_provider_governance_core_ecosystem/README.md)

Cloud checks the Creative Cloud Assets catalog. Server checks documented API routes. DNS inventories hostnames without contacting them. Database checks cover the scaffold. Passing these checks does not verify live Adobe access.

