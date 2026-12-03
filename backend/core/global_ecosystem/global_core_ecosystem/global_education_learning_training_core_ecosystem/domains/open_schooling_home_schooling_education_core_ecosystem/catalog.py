"""Open Schooling and Home Schooling CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "open_schooling_home_schooling",
    "name": "Open Schooling and Home Schooling",
    "description": "open board curriculum;home education planning;flexible and self-paced study;credit transfer and equivalency;learning portfolios and evidence;family tutor support",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "open_schooling_home_schooling_01",
            "name": "open board curriculum",
            "description": "Structured learning and teaching coverage for open board curriculum within Open Schooling and Home Schooling. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "open_schooling_home_schooling_02",
            "name": "home education planning",
            "description": "Structured learning and teaching coverage for home education planning within Open Schooling and Home Schooling. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "open_schooling_home_schooling_03",
            "name": "flexible & self-paced study",
            "description": "Structured learning and teaching coverage for flexible and self-paced study within Open Schooling and Home Schooling. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "open_schooling_home_schooling_04",
            "name": "credit transfer & equivalency",
            "description": "Structured learning and teaching coverage for credit transfer and equivalency within Open Schooling and Home Schooling. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "open_schooling_home_schooling_05",
            "name": "learning portfolios & evidence",
            "description": "Structured learning and teaching coverage for learning portfolios and evidence within Open Schooling and Home Schooling. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "open_schooling_home_schooling_06",
            "name": "family tutor support",
            "description": "Structured learning and teaching coverage for family tutor support within Open Schooling and Home Schooling. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
