"""Science and Mathematics Education CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "science_mathematics_education",
    "name": "Science and Mathematics Education",
    "description": "mathematics and applied mathematics;physics and astronomy;chemistry and materials science;biology and life sciences;earth and space sciences;statistics and scientific methods",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "science_mathematics_education_01",
            "name": "mathematics & applied mathematics",
            "description": "Structured learning and teaching coverage for mathematics and applied mathematics within Science and Mathematics Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "science_mathematics_education_02",
            "name": "physics & astronomy",
            "description": "Structured learning and teaching coverage for physics and astronomy within Science and Mathematics Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "science_mathematics_education_03",
            "name": "chemistry & materials science",
            "description": "Structured learning and teaching coverage for chemistry and materials science within Science and Mathematics Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "science_mathematics_education_04",
            "name": "biology & life sciences",
            "description": "Structured learning and teaching coverage for biology and life sciences within Science and Mathematics Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "science_mathematics_education_05",
            "name": "earth & space sciences",
            "description": "Structured learning and teaching coverage for earth and space sciences within Science and Mathematics Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "science_mathematics_education_06",
            "name": "statistics & scientific methods",
            "description": "Structured learning and teaching coverage for statistics and scientific methods within Science and Mathematics Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
