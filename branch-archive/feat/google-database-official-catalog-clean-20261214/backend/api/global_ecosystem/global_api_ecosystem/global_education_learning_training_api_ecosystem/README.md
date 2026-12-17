# GLOBAL EDUCATION LEARNING TRAINING API ECOSYSTEM

Read-only HTTP discovery layer over the canonical education taxonomy maintained by the sibling CORE ecosystem.

## API surface
- `GET /education-learning-training/status`
- `GET /education-learning-training/domains`
- `GET /education-learning-training/domains/{domain_id}`
- `GET /education-learning-training/subdomains?domain_id=...`
- `GET /education-learning-training/subdomains/{subdomain_id}`
- `GET /education-learning-training/search?q=...`
- `GET /education-learning-training/stages`, `/delivery-modes`, `/assessments`, `/qualifications`, `/institutions`, `/competencies`, `/standards`, `/regions`, `/alphabetical-index`, `/summary`

API does not enroll learners, issue credentials, run examinations, collect fees or store student records. It delegates taxonomy data to CORE and does not call external providers.
