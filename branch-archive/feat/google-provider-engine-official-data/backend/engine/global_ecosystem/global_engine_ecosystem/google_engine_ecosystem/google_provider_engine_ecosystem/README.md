# Google Provider ENGINE Ecosystem

This package is a read-only, source-attributed view of **Google-owned public technical documentation** relevant to Google's compute, application execution, container, AI/ML and batch-engine services.

## Official-data boundary

- Every record in `official_sources.json` points to a Google-controlled official domain.
- Records describe official documentation/source references only; they are not a repository-derived product census.
- No GitHub, CI, workflow, runner, repository, local-system, deployment, or internal project metadata is provider data.
- The ENGINE label is the SUPREMESETUHUB classification. Google does not publish this repository's CORE/API/ENGINE taxonomy.
- Product/API names, product counts, API versions, capabilities, lifecycle states and live connectivity must not be inferred beyond what each cited Google source explicitly documents.
- This package performs no network access, authentication, provisioning, execution, or live synchronization.

## Files

- `official_sources.json`: curated Google-owned source register.
- `official_engine_services.json`: eight Google service-reference records, each linked to Google-owned technical documentation; this is a curated subset, not a complete Google product census.
- `manager.py` / `manager.php`: offline read-only access and validation.
- `test_provider_engine.py` / `test_provider_engine.php`: contract tests.

The shared Google registry remains the broader provider-level catalogue. This package intentionally maintains a narrow ENGINE-specific source view and does not copy unrelated source records into its own dataset.
