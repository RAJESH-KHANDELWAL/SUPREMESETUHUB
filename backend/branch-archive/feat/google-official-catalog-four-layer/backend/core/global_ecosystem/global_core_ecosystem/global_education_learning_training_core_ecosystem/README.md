# GLOBAL EDUCATION LEARNING TRAINING CORE ECOSYSTEM

Canonical, vendor-neutral education and lifelong-learning taxonomy. CORE is the source of truth for classification metadata; API is the read-only discovery interface.

## Coverage
- 50 canonical domains and 300 curated subdomains
- Early childhood, school, open schooling, higher education, research, vocational, professional and lifelong learning
- All major academic, technical, professional, creative, civic, health, environmental and community learning areas
- Learning lifecycle stages, delivery modes, assessment types, qualification descriptors, institution types and cross-domain competencies
- Bharat and global jurisdiction overlays, plus an A-Z discovery index

## Architecture
- `domain_catalog.py`: canonical domain identifiers and descriptions
- `subdomain_catalog.py`: domain-linked subdomain hierarchy
- `taxonomy_service.py`: cross-catalog search, counts and integrity summary
- `learning_stages.py`: lifecycle stages
- `delivery_modes.py`: learning and participation modes
- `assessment_catalog.py`: assessment methods
- `qualification_catalog.py`: qualification and credential descriptors
- `institution_catalog.py`: institution and provider types
- `competency_catalog.py`: transferable and domain competencies
- `standards_catalog.py`: Bharat and international reference frameworks
- `alphabetical_index.py`: A-Z discovery terms
- `region_catalog.py`: Bharat and global jurisdiction overlays
- `service.py`, `manager.py`, `orchestrator.py`: read-only operations and dependency metadata

## Governance boundary
Framework names are mapping references, not claims of recognition, accreditation, regulatory approval or equivalence. Credential issuance, enrollment, examination execution, fee collection and student-record processing remain outside this metadata-only ecosystem. The backend 2468 master catalog is not modified.
