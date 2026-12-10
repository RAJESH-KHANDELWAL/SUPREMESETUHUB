# Global Government Private Hospital Clinic Nursing Medical Medicine Core Ecosystem

Canonical CORE layer for the global public and private healthcare system: institutional landscape, domain taxonomy, governance relationships, care settings and shared reference concepts.

## Coverage
- Government healthcare: ministries, departments, public-health authorities, public hospitals and community health facilities.
- Private healthcare: private hospitals, clinics, medical practices and independent care institutions.
- Care settings: primary, secondary, tertiary, emergency, outpatient, inpatient, community, long-term and home-based care.
- Workforce domains: doctors, specialists, nurses, midwives, allied health professionals and care teams.
- Medical domains: medicines, pharmacies, vaccines, devices, equipment, laboratories, diagnostics, imaging, blood services, research and medical education.
- System domains: public health, insurance, regulation, accreditation, patient safety, digital health and health records.
- Geography: global jurisdictions and Bharat's States, Union Territories, districts, cities, towns and localities.

## Structure
- `domains/`: canonical public/private healthcare and medical domain taxonomy.
- `tests/`: automated tests for core definitions.
- `manager.py`: stable manifest and validation entry point.

## Architecture boundary
This folder owns healthcare system structure and shared domain definitions. Business delivery, paid services, staffing operations, employment, procurement, facilities management and commercial workflows belong in the paired `global_bada_business_core_ecosystem/global_government_private_hospital_clinic_nursing_medical_medicine_service_work_business_core_ecosystem/` folder.

Do not invent facilities, clinicians, licences, ratings, vacancies, medicine approvals or availability. Store real records only with stable IDs, authoritative/verified source provenance, jurisdiction, retrieval date and verification status. This taxonomy scaffold is not a clinical decision-support system.
