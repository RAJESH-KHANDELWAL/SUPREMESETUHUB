# Global AI Core domain package standard

All canonical domains have matching Python and PHP read-only metadata managers. Domain taxonomy is separate from provider identity and runtime execution. Do not create duplicate providers or placeholder capabilities. Adult-only domains are separated into adult wellness, lawful adult entertainment operations, and safety/moderation. Consent, age assurance, rights and child-safety safeguards are mandatory.


## Per-domain module managers

Each of the 43 domain packages contains `modules/manager.py` and `modules/manager.php`. These read-only managers expose seven CORE module contracts: taxonomy, capabilities, knowledge, workflows, governance, schemas and services. They do not execute provider or runtime operations. The machine-readable module inventory is recorded per domain in `domain_registry.json`.


Every domain package also contains seven physical submodule directories under `modules/`: `taxonomy/`, `capabilities/`, `knowledge/`, `workflows/`, `governance/`, `schemas/` and `services/`. Each submodule contains `manager.py`, `manager.php` and `module.json`. The module managers load and validate their own local catalog and remain read-only; they do not execute inference, provider calls or application workflows.
