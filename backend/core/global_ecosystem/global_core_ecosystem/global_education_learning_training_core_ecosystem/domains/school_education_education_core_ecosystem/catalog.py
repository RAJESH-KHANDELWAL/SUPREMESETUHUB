"""School Education CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "school_education",
    "name": "School Education",
    "description": "primary foundational learning;middle school subject learning;secondary academic pathways;senior secondary streams;school leadership and governance;co-curricular and student wellbeing",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "school_education_01",
            "name": "primary foundational learning",
            "description": "Structured learning and teaching coverage for primary foundational learning within School Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "school_education_02",
            "name": "middle school subject learning",
            "description": "Structured learning and teaching coverage for middle school subject learning within School Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "school_education_03",
            "name": "secondary academic pathways",
            "description": "Structured learning and teaching coverage for secondary academic pathways within School Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "school_education_04",
            "name": "senior secondary streams",
            "description": "Structured learning and teaching coverage for senior secondary streams within School Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "school_education_05",
            "name": "school leadership & governance",
            "description": "Structured learning and teaching coverage for school leadership and governance within School Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "school_education_06",
            "name": "co-curricular & student wellbeing",
            "description": "Structured learning and teaching coverage for co-curricular and student wellbeing within School Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
