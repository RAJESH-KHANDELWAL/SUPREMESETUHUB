"""Qualification and credential descriptors; no issuance or equivalence determination."""
QUALIFICATION_TYPES = [
    {
        "id": "participation",
        "name": "Participation record"
    },
    {
        "id": "completion",
        "name": "Course completion certificate"
    },
    {
        "id": "microcredential",
        "name": "Micro-credential or digital badge"
    },
    {
        "id": "short_certificate",
        "name": "Short certificate"
    },
    {
        "id": "vocational_certificate",
        "name": "Vocational certificate"
    },
    {
        "id": "diploma",
        "name": "Diploma"
    },
    {
        "id": "advanced_diploma",
        "name": "Advanced diploma"
    },
    {
        "id": "associate",
        "name": "Associate or sub-degree qualification"
    },
    {
        "id": "bachelor",
        "name": "Bachelor degree"
    },
    {
        "id": "master",
        "name": "Master degree"
    },
    {
        "id": "doctoral",
        "name": "Doctoral degree"
    },
    {
        "id": "professional_license",
        "name": "Professional licence or registration (authority-controlled)"
    },
    {
        "id": "continuing_credit",
        "name": "Continuing education credit"
    },
    {
        "id": "skills_passport",
        "name": "Skills passport or competency record"
    }
]
def list_qualification_types(): return [dict(x) for x in QUALIFICATION_TYPES]
