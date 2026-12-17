"""Professional and Continuing Education CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "professional_continuing_education",
    "name": "Professional and Continuing Education",
    "description": "continuing professional development;regulated profession learning;executive and leadership education;workplace compliance and ethics;professional renewal and recertification;microlearning and modular programmes",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "professional_continuing_education_01",
            "name": "continuing professional development",
            "description": "Structured learning and teaching coverage for continuing professional development within Professional and Continuing Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "professional_continuing_education_02",
            "name": "regulated profession learning",
            "description": "Structured learning and teaching coverage for regulated profession learning within Professional and Continuing Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "professional_continuing_education_03",
            "name": "executive & leadership education",
            "description": "Structured learning and teaching coverage for executive and leadership education within Professional and Continuing Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "professional_continuing_education_04",
            "name": "workplace compliance & ethics",
            "description": "Structured learning and teaching coverage for workplace compliance and ethics within Professional and Continuing Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "professional_continuing_education_05",
            "name": "professional renewal & recertification",
            "description": "Structured learning and teaching coverage for professional renewal and recertification within Professional and Continuing Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "professional_continuing_education_06",
            "name": "microlearning & modular programmes",
            "description": "Structured learning and teaching coverage for microlearning and modular programmes within Professional and Continuing Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        }
    ]
}
def get_catalog(): return DOMAIN
