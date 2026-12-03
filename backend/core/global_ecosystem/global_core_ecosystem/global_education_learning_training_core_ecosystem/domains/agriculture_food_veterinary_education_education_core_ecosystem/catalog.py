"""Agriculture Food and Veterinary Education CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "agriculture_food_veterinary_education",
    "name": "Agriculture Food and Veterinary Education",
    "description": "crop and soil sciences;horticulture and plant protection;animal husbandry and dairy;fisheries forestry and natural resources;food science and food safety;veterinary medicine and animal welfare",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "agriculture_food_veterinary_education_01",
            "name": "crop & soil sciences",
            "description": "Structured learning and teaching coverage for crop and soil sciences within Agriculture Food and Veterinary Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "agriculture_food_veterinary_education_02",
            "name": "horticulture & plant protection",
            "description": "Structured learning and teaching coverage for horticulture and plant protection within Agriculture Food and Veterinary Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "agriculture_food_veterinary_education_03",
            "name": "animal husbandry & dairy",
            "description": "Structured learning and teaching coverage for animal husbandry and dairy within Agriculture Food and Veterinary Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "agriculture_food_veterinary_education_04",
            "name": "fisheries forestry & natural resources",
            "description": "Structured learning and teaching coverage for fisheries forestry and natural resources within Agriculture Food and Veterinary Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "agriculture_food_veterinary_education_05",
            "name": "food science & food safety",
            "description": "Structured learning and teaching coverage for food science and food safety within Agriculture Food and Veterinary Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "agriculture_food_veterinary_education_06",
            "name": "veterinary medicine & animal welfare",
            "description": "Structured learning and teaching coverage for veterinary medicine and animal welfare within Agriculture Food and Veterinary Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
