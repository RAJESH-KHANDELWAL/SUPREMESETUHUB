"""Vocational and Technical Education CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "vocational_technical_education",
    "name": "Vocational and Technical Education",
    "description": "industrial training and ITI trades;polytechnic and diploma programmes;manufacturing and production skills;electrical mechanical and civil trades;workshop and laboratory practice;occupational safety and certification",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "vocational_technical_education_01",
            "name": "industrial training & ITI trades",
            "description": "Structured learning and teaching coverage for industrial training and iti trades within Vocational and Technical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "vocational_technical_education_02",
            "name": "polytechnic & diploma programmes",
            "description": "Structured learning and teaching coverage for polytechnic and diploma programmes within Vocational and Technical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "vocational_technical_education_03",
            "name": "manufacturing & production skills",
            "description": "Structured learning and teaching coverage for manufacturing and production skills within Vocational and Technical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "vocational_technical_education_04",
            "name": "electrical mechanical & civil trades",
            "description": "Structured learning and teaching coverage for electrical mechanical and civil trades within Vocational and Technical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "vocational_technical_education_05",
            "name": "workshop & laboratory practice",
            "description": "Structured learning and teaching coverage for workshop and laboratory practice within Vocational and Technical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "vocational_technical_education_06",
            "name": "occupational safety & certification",
            "description": "Structured learning and teaching coverage for occupational safety and certification within Vocational and Technical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
