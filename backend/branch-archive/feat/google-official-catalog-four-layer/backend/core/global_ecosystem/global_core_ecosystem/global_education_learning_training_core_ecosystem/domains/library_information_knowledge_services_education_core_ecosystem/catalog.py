"""Library Information and Knowledge Services CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "library_information_knowledge_services",
    "name": "Library Information and Knowledge Services",
    "description": "library services and collection development;archives and records management;information and media literacy;research databases and discovery;knowledge organization and metadata;digital preservation and open access",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "library_information_knowledge_services_01",
            "name": "library services & collection development",
            "description": "Structured learning and teaching coverage for library services and collection development within Library Information and Knowledge Services. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "library_information_knowledge_services_02",
            "name": "archives & records management",
            "description": "Structured learning and teaching coverage for archives and records management within Library Information and Knowledge Services. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "library_information_knowledge_services_03",
            "name": "information & media literacy",
            "description": "Structured learning and teaching coverage for information and media literacy within Library Information and Knowledge Services. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "library_information_knowledge_services_04",
            "name": "research databases & discovery",
            "description": "Structured learning and teaching coverage for research databases and discovery within Library Information and Knowledge Services. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "library_information_knowledge_services_05",
            "name": "knowledge organization & metadata",
            "description": "Structured learning and teaching coverage for knowledge organization and metadata within Library Information and Knowledge Services. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "library_information_knowledge_services_06",
            "name": "digital preservation & open access",
            "description": "Structured learning and teaching coverage for digital preservation and open access within Library Information and Knowledge Services. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
