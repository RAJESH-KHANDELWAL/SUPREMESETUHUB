"""Engineering and Architecture Education CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "engineering_architecture_education",
    "name": "Engineering and Architecture Education",
    "description": "computer and software engineering;electrical electronics and communication;mechanical and manufacturing engineering;civil structural and environmental engineering;architecture and urban design;engineering practice and professional ethics",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "engineering_architecture_education_01",
            "name": "computer & software engineering",
            "description": "Structured learning and teaching coverage for computer and software engineering within Engineering and Architecture Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "engineering_architecture_education_02",
            "name": "electrical electronics & communication",
            "description": "Structured learning and teaching coverage for electrical electronics and communication within Engineering and Architecture Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "engineering_architecture_education_03",
            "name": "mechanical & manufacturing engineering",
            "description": "Structured learning and teaching coverage for mechanical and manufacturing engineering within Engineering and Architecture Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "engineering_architecture_education_04",
            "name": "civil structural & environmental engineering",
            "description": "Structured learning and teaching coverage for civil structural and environmental engineering within Engineering and Architecture Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "engineering_architecture_education_05",
            "name": "architecture & urban design",
            "description": "Structured learning and teaching coverage for architecture and urban design within Engineering and Architecture Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "engineering_architecture_education_06",
            "name": "engineering practice & professional ethics",
            "description": "Structured learning and teaching coverage for engineering practice and professional ethics within Engineering and Architecture Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
