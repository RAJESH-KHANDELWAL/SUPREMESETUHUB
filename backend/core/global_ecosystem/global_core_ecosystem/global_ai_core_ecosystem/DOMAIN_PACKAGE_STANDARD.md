# Global AI Core domain package standard

All canonical domains have matching Python and PHP read-only metadata managers. Domain taxonomy is separate from provider identity and runtime execution. Do not create duplicate providers or placeholder capabilities. Adult-only domains are separated into adult wellness, lawful adult entertainment operations, and safety/moderation. Consent, age assurance, rights and child-safety safeguards are mandatory.


## Per-domain module managers

Each of the 43 domain packages contains `modules/manager.py` and `modules/manager.php`. These read-only managers expose seven CORE module contracts: taxonomy, capabilities, knowledge, workflows, governance, schemas and services. They do not execute provider or runtime operations. The machine-readable module inventory is recorded per domain in `domain_registry.json`.
