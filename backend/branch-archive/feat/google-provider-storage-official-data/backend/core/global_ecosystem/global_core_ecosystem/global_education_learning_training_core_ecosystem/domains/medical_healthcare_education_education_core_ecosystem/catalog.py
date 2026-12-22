"""Medical and Healthcare Education CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "medical_healthcare_education",
    "name": "Medical and Healthcare Education",
    "description": "medicine and clinical sciences;dentistry and oral health;nursing and midwifery;pharmacy and pharmacology;allied health and diagnostics;public health AYUSH and health systems",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "medical_healthcare_education_01",
            "name": "medicine & clinical sciences",
            "description": "Structured learning and teaching coverage for medicine and clinical sciences within Medical and Healthcare Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "medical_healthcare_education_02",
            "name": "dentistry & oral health",
            "description": "Structured learning and teaching coverage for dentistry and oral health within Medical and Healthcare Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "medical_healthcare_education_03",
            "name": "nursing & midwifery",
            "description": "Structured learning and teaching coverage for nursing and midwifery within Medical and Healthcare Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "medical_healthcare_education_04",
            "name": "pharmacy & pharmacology",
            "description": "Structured learning and teaching coverage for pharmacy and pharmacology within Medical and Healthcare Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "medical_healthcare_education_05",
            "name": "allied health & diagnostics",
            "description": "Structured learning and teaching coverage for allied health and diagnostics within Medical and Healthcare Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "medical_healthcare_education_06",
            "name": "public health AYUSH & health systems",
            "description": "Structured learning and teaching coverage for public health ayush and health systems within Medical and Healthcare Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
