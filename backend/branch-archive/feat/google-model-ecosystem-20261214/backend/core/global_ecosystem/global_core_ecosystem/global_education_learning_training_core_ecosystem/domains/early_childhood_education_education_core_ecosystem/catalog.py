"""Early Childhood Education CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "early_childhood_education",
    "name": "Early Childhood Education",
    "description": "childcare and play-based learning;early literacy and numeracy;language and communication;social emotional development;motor and sensory development;school readiness and family engagement",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "early_childhood_education_01",
            "name": "childcare & play-based learning",
            "description": "Structured learning and teaching coverage for childcare and play-based learning within Early Childhood Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "early_childhood_education_02",
            "name": "early literacy & numeracy",
            "description": "Structured learning and teaching coverage for early literacy and numeracy within Early Childhood Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "early_childhood_education_03",
            "name": "language & communication",
            "description": "Structured learning and teaching coverage for language and communication within Early Childhood Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "early_childhood_education_04",
            "name": "social emotional development",
            "description": "Structured learning and teaching coverage for social emotional development within Early Childhood Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "early_childhood_education_05",
            "name": "motor & sensory development",
            "description": "Structured learning and teaching coverage for motor and sensory development within Early Childhood Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "early_childhood_education_06",
            "name": "school readiness & family engagement",
            "description": "Structured learning and teaching coverage for school readiness and family engagement within Early Childhood Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
