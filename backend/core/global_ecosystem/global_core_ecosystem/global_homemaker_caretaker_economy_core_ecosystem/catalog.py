"""Evidence-backed taxonomy for the global homemaker and care economy.

This is a conceptual catalogue, not a directory of verified providers or a
claim that unpaid household work is commercial employment.
Sources: ILO care economy portal; ILO 2018 care-work report; UN SDG 5.4.1.
"""
from copy import deepcopy

ECOSYSTEM_ID = "GLOBAL-HOMEMAKER-CARETAKER-ECONOMY-CORE-ECOSYSTEM"
SOURCES = (
    {"id":"ILO_CARE_ECONOMY", "title":"Care economy", "publisher":"International Labour Organization", "url":"https://www.ilo.org/topics/care-economy", "accessed_on":"2026-11-29"},
    {"id":"ILO_CARE_WORK_2018", "title":"Care work and care jobs for the future of decent work", "publisher":"International Labour Organization", "url":"https://www.ilo.org/publications/major-publications/care-work-and-care-jobs-future-decent-work", "published_on":"2018-06-28"},
    {"id":"UN_SDG_5_4_1", "title":"Indicator 5.4.1: unpaid domestic and care work", "publisher":"United Nations Statistics Division", "url":"https://millenniumindicators.un.org/wiki/spaces/SDGeHandbook/pages/35291793/Indicator%2B5.4.1"},
)
CARE_TYPES = (
    {"id":"DIRECT_CARE","name":"Direct and relational care","activities":["childcare and supervision","support for older persons","disability support and daily-living assistance","companionship and emotional support","personal-care assistance"],"requires_individual_assessment":True},
    {"id":"INDIRECT_CARE","name":"Indirect care and household support","activities":["meal planning and food preparation","cleaning and household upkeep","laundry and clothing care","household coordination and scheduling","shopping and household supplies"],"requires_individual_assessment":False},
    {"id":"CARE_COORDINATION","name":"Care coordination","activities":["care-plan coordination","appointment and referral coordination","family caregiver coordination","care documentation and handover"],"requires_individual_assessment":True},
)
RECIPIENT_GROUPS = ("children","adolescents_and_youth","adults","older_persons","persons_with_disabilities","people_with_temporary_support_needs","caregivers")
WORK_ARRANGEMENTS = ("unpaid","paid_employee","self_employed","contracted_service","volunteer","public_service","cooperative_or_social_solidarity")
FOUNDATIONAL_PRINCIPLES = (
    "dignity_and_autonomy","informed_consent","privacy_and_confidentiality",
    "safeguarding_and_non_discrimination","shared_responsibility_and_gender_equality",
    "decent_work_and_fair_compensation","accessibility_and_cultural_respect",
    "caregiver_wellbeing_and_respite","evidence_and_provenance",
)
CATALOG = {"ecosystem_id":ECOSYSTEM_ID,"name":"Global Homemaker Caretaker Economy Core Ecosystem","scope":"Foundational concepts, taxonomy, knowledge and standards for paid and unpaid direct and indirect care.","care_types":CARE_TYPES,"recipient_groups":RECIPIENT_GROUPS,"work_arrangements":WORK_ARRANGEMENTS,"principles":FOUNDATIONAL_PRINCIPLES,"sources":SOURCES,"live_provider_data":False}

def get_catalog():
    """Return an isolated copy so callers cannot mutate canonical definitions."""
    return deepcopy(CATALOG)

def list_care_types():
    return deepcopy(list(CARE_TYPES))
