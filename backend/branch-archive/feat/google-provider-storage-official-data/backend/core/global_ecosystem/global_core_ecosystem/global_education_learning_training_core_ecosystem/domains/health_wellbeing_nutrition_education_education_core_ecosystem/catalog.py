"""Health Wellbeing and Nutrition Education CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "health_wellbeing_nutrition_education",
    "name": "Health Wellbeing and Nutrition Education",
    "description": "health literacy and preventive care;mental health and psychosocial wellbeing;nutrition food literacy and hygiene;physical activity and healthy lifestyles;sexual and reproductive health education;first aid and public health awareness",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "health_wellbeing_nutrition_education_01",
            "name": "health literacy & preventive care",
            "description": "Structured learning and teaching coverage for health literacy and preventive care within Health Wellbeing and Nutrition Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "health_wellbeing_nutrition_education_02",
            "name": "mental health & psychosocial wellbeing",
            "description": "Structured learning and teaching coverage for mental health and psychosocial wellbeing within Health Wellbeing and Nutrition Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "health_wellbeing_nutrition_education_03",
            "name": "nutrition food literacy & hygiene",
            "description": "Structured learning and teaching coverage for nutrition food literacy and hygiene within Health Wellbeing and Nutrition Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "health_wellbeing_nutrition_education_04",
            "name": "physical activity & healthy lifestyles",
            "description": "Structured learning and teaching coverage for physical activity and healthy lifestyles within Health Wellbeing and Nutrition Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "health_wellbeing_nutrition_education_05",
            "name": "sexual & reproductive health education",
            "description": "Structured learning and teaching coverage for sexual and reproductive health education within Health Wellbeing and Nutrition Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "health_wellbeing_nutrition_education_06",
            "name": "first aid & public health awareness",
            "description": "Structured learning and teaching coverage for first aid and public health awareness within Health Wellbeing and Nutrition Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
