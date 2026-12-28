"""Canonical Bada Business official/referral destination registry.

URLs below were supplied by the repository owner. Their presence records
destinations only; it does not assert that every page is currently active,
officially endorsed, or commercially available.
"""

REFERRAL_OWNER = "RAJESH KHANDELWAL"
REFERRAL_CODE = "BIRK076336"

PLATFORM_LINKS = [
    {
        "id": "nice_analysis",
        "description": "Business profiling: product/service, operating state, business age, annual turnover and profit after tax.",
        "details_source": "owner_supplied_page_text",
        "name": "Nice Analysis",
        "url": "https://www.badabusiness.com/nice-analysis?pp_code=BIRK076336",
        "type": "PROGRAM_OR_RESOURCE",
        "source": "user_provided_url",
    },
    {
        "id": "business_breakthrough_seminar",
        "description": "Business seminar; supplied listing: 3 January 2027, 11 AM–2 PM, Bada Business HO Okhla, Paritosh Sharma. Recheck schedule.",
        "details_source": "owner_supplied_page_text",
        "name": "Business Breakthrough Seminar",
        "url": "https://www.badabusiness.com/business-breakthrough-seminar?pp_code=BIRK076336",
        "type": "EVENT_OR_SEMINAR",
        "source": "user_provided_url",
    },
    {
        "id": "idea_to_ipo",
        "description": "Business growth program; supplied event date 9 June 2026 is historical. Recheck current sessions.",
        "details_source": "owner_supplied_page_text",
        "name": "Idea to IPO",
        "url": "https://www.badabusiness.com/ideatoipo/?pp_code=BIRK076336",
        "type": "WEBINAR_OR_PROGRAM",
        "availability": "recheck current sessions",
        "source": "user_provided_url",
    },
    {
        "id": "lfp_digital",
        "description": "Digital business learning program; supplied page lists 52 frameworks, 12 functions and 5 packages.",
        "details_source": "owner_supplied_page_text",
        "name": "LFP Digital",
        "url": "https://www.badabusiness.com/lfp?pp_code=BIRK076336",
        "type": "PROGRAM",
        "source": "existing_repository_link_and_user_provided_url",
    },
    {
        "id": "bb_coach",
        "description": "Ask Dr Vivek Bindra free consulting registration via WhatsApp number.",
        "details_source": "owner_supplied_page_text",
        "name": "Bada Business Coach",
        "url": "https://www.badabusiness.com/bb-coach?pp_code=BIRK076336",
        "type": "COACHING_OR_PROGRAM",
        "source": "user_provided_url",
    },
    {
        "id": "digital_daily_event",
        "description": "Business Ka Booster Workshop free webinar; 11 business blunders and 10 success strategies; registration asks occupation and business goal.",
        "details_source": "owner_supplied_page_text",
        "name": "Digital Daily Event",
        "url": "https://www.badabusiness.com/workshop/digital/daily_event?pp_code=BIRK076336",
        "type": "WORKSHOP_OR_EVENT",
        "source": "user_provided_url",
    },
    {
        "id": "cash_growth_profit",
        "description": "Two-day exclusive session advertised with Dr Vivek Bindra, direct questions, networking and selection of 50 entrepreneurs; 20 business challenges.",
        "details_source": "owner_supplied_page_text",
        "name": "Cash Growth Profit",
        "url": "https://www.badabusiness.com/cash-growth-profit?pp_code=BIRK076336",
        "type": "PROGRAM",
        "source": "existing_repository_link_and_user_provided_url",
    },
    {
        "id": "business_tales",
        "description": "Indian Business Tales brand promotion: carousels, 60-second reels and social media promotion. Advertised reach 42 million followers and 160 countries; 10x growth is not guaranteed.",
        "details_source": "owner_supplied_page_text",
        "name": "Business Tales",
        "url": "https://www.badabusiness.com/business-tales?pp_code=BIRK076336",
        "type": "BUSINESS_CONTENT",
        "source": "user_provided_url",
    },
    {
        "id": "digital_dukan",
        "description": "Owner-branded registration store for Rajesh Khandelwal; categories Events and Ads Chalao DMT; listings include CGP Execution, Idea to IPO offers/upgrades and CGP renewals.",
        "details_source": "owner_supplied_page_text",
        "name": "Digital Dukan",
        "url": "https://www.badabusiness.com/digitaldukan/BIRK076336",
        "type": "DIGITAL_STORE",
        "source": "existing_repository_link",
    },
]


def list_platform_links() -> list[dict[str, str]]:
    """Return a copy of the canonical Bada Business destination records."""
    return [dict(link) for link in PLATFORM_LINKS]
