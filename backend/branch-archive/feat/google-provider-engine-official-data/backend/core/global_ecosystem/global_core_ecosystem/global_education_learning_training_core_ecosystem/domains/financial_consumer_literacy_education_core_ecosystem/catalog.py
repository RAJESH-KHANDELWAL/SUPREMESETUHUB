"""Financial and Consumer Literacy CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "financial_consumer_literacy",
    "name": "Financial and Consumer Literacy",
    "description": "money management and budgeting;saving credit and debt literacy;banking insurance and payments;investment and risk literacy;taxation consumer rights and fraud awareness;financial planning and entrepreneurship basics",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "financial_consumer_literacy_01",
            "name": "money management & budgeting",
            "description": "Structured learning and teaching coverage for money management and budgeting within Financial and Consumer Literacy. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "financial_consumer_literacy_02",
            "name": "saving credit & debt literacy",
            "description": "Structured learning and teaching coverage for saving credit and debt literacy within Financial and Consumer Literacy. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "financial_consumer_literacy_03",
            "name": "banking insurance & payments",
            "description": "Structured learning and teaching coverage for banking insurance and payments within Financial and Consumer Literacy. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "financial_consumer_literacy_04",
            "name": "investment & risk literacy",
            "description": "Structured learning and teaching coverage for investment and risk literacy within Financial and Consumer Literacy. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "financial_consumer_literacy_05",
            "name": "taxation consumer rights & fraud awareness",
            "description": "Structured learning and teaching coverage for taxation consumer rights and fraud awareness within Financial and Consumer Literacy. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "financial_consumer_literacy_06",
            "name": "financial planning & entrepreneurship basics",
            "description": "Structured learning and teaching coverage for financial planning and entrepreneurship basics within Financial and Consumer Literacy. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
