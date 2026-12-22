"""Humanities and Social Sciences Education CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "humanities_social_sciences_education",
    "name": "Humanities and Social Sciences Education",
    "description": "history archaeology and heritage;geography and regional studies;sociology anthropology and social work;psychology and behavioural sciences;philosophy and ethics;political science and international relations",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "humanities_social_sciences_education_01",
            "name": "history archaeology & heritage",
            "description": "Structured learning and teaching coverage for history archaeology and heritage within Humanities and Social Sciences Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "humanities_social_sciences_education_02",
            "name": "geography & regional studies",
            "description": "Structured learning and teaching coverage for geography and regional studies within Humanities and Social Sciences Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "humanities_social_sciences_education_03",
            "name": "sociology anthropology & social work",
            "description": "Structured learning and teaching coverage for sociology anthropology and social work within Humanities and Social Sciences Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "humanities_social_sciences_education_04",
            "name": "psychology & behavioural sciences",
            "description": "Structured learning and teaching coverage for psychology and behavioural sciences within Humanities and Social Sciences Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "humanities_social_sciences_education_05",
            "name": "philosophy & ethics",
            "description": "Structured learning and teaching coverage for philosophy and ethics within Humanities and Social Sciences Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "humanities_social_sciences_education_06",
            "name": "political science & international relations",
            "description": "Structured learning and teaching coverage for political science and international relations within Humanities and Social Sciences Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
