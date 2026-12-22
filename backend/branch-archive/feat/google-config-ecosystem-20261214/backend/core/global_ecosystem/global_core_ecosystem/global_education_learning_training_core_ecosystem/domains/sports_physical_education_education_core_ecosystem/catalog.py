"""Sports and Physical Education CORE taxonomy catalog; metadata only."""
DOMAIN = {
    "domain_id": "sports_physical_education",
    "name": "Sports and Physical Education",
    "description": "physical literacy and movement;team and individual sports;sports science and biomechanics;coaching and athlete development;fitness strength and conditioning;sports management and officiating",
    "layer": "CORE",
    "implementation_status": "CATALOG_ONLY",
    "subdomains": [
        {
            "subdomain_id": "sports_physical_education_01",
            "name": "physical literacy & movement",
            "description": "Structured learning and teaching coverage for physical literacy and movement within Sports and Physical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "sports_physical_education_02",
            "name": "team & individual sports",
            "description": "Structured learning and teaching coverage for team and individual sports within Sports and Physical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "sports_physical_education_03",
            "name": "sports science & biomechanics",
            "description": "Structured learning and teaching coverage for sports science and biomechanics within Sports and Physical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "sports_physical_education_04",
            "name": "coaching & athlete development",
            "description": "Structured learning and teaching coverage for coaching and athlete development within Sports and Physical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "sports_physical_education_05",
            "name": "fitness strength & conditioning",
            "description": "Structured learning and teaching coverage for fitness strength and conditioning within Sports and Physical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
            "learning_outcomes": [
                "FOUNDATIONAL_KNOWLEDGE",
                "APPLIED_PRACTICE",
                "CRITICAL_REFLECTION",
                "ASSESSABLE_EVIDENCE"
            ]
        },
        {
            "subdomain_id": "sports_physical_education_06",
            "name": "sports management & officiating",
            "description": "Structured learning and teaching coverage for sports management and officiating within Sports and Physical Education. Includes foundational concepts, progressive learning outcomes, instructional resources, practice, assessment evidence, inclusion and applicable regional context.",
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
