"""Canonical identity and discovery taxonomy for 👑 RAJESH KHANDELWAL OFFICIAL 👑.

This registry describes coaching, education, awareness and referral topics.
It does not claim legal, brokerage, clinical, counselling or financial licences.
"""
from copy import deepcopy

DISPLAY_NAME = "👑 RAJESH KHANDELWAL OFFICIAL 👑"
BRAND_ICONS = {"left": "👑", "right": "👑"}
USERNAME = "RAJESHKHANDELWALOFFICIAL"
INSTAGRAM_USERNAME = "RAJESHKHANDELWALOFFICIALS"
DOMAIN_NAME = "rajeshkhandelwalofficial.com"
WEBSITE_URL = "https://rajeshkhandelwalofficial.com/"
GLOBAL_ECOSYSTEM_URL = "https://rajeshkhandelwalofficial.com/global-business-ecosystem/"
WHATSAPP_URL = "https://wa.me/917611967229"
TAGLINE = "🏡 GLOBAL REAL ESTATE COACH 🏡 | ❤️ RELATIONSHIP AND INTIMACY COACH ❤️"
TAGLINE_ICONS = {
    "global_real_estate_coach": {"left": "🏡", "right": "🏡"},
    "relationship_and_intimacy_coach": {"left": "❤️", "right": "❤️"},
}
GEOGRAPHIC_SCOPE = ["BHARAT", "GLOBAL WORLD"]

CONNECTED_KEYWORDS = {
    "real_estate_coaching": [
        "Global Real Estate Coaching", "Real Estate Education", "Property Market Awareness",
        "Real Estate Career Awareness", "Property Decision Support", "Property Research",
        "Real Estate Business Basics", "Real Estate Sales Skills", "Property Client Service",
        "Real Estate Networking", "Property Lead Management", "Real Estate Communication",
    ],
    "property_types": [
        "Residential Property", "Commercial Property", "Industrial Property",
        "Agricultural Land", "Farm Land", "Plots and Land Parcels", "Apartments and Flats",
        "Independent Houses", "Villas", "Builder Floors", "Office Spaces", "Retail Spaces",
        "Warehouses", "Co-working Spaces", "Mixed-use Developments", "Rental Properties",
    ],
    "property_lifecycle": [
        "Property Search", "Property Shortlisting", "Site Visits", "Property Due Diligence",
        "Title and Ownership Record Awareness", "Land-Use Awareness", "Zoning Awareness",
        "Property Valuation Awareness", "Price Comparison", "Negotiation Preparation",
        "Agreement Awareness", "Registration Process Awareness", "Possession Process",
        "Property Maintenance", "Resale Planning", "Rental Lifecycle",
    ],
    "buy_sell_rent": [
        "Buying Property", "Selling Property", "Renting Property", "Leasing Property",
        "Tenant Search", "Landlord Readiness", "Lease Terms Awareness", "Rent Agreement Awareness",
        "Buyer Requirements", "Seller Preparation", "Property Listing", "Property Marketing",
        "Broker and Agent Coordination", "Real Estate Customer Experience",
    ],
    "land_and_development": [
        "Land Investment Awareness", "Land Records", "Land Survey", "Boundary Awareness",
        "Land Conversion Awareness", "Land Use and Zoning", "Plotting and Layouts",
        "Town Planning", "Building Approvals Awareness", "Construction Basics",
        "Infrastructure Development", "Urban Development", "Rural Property",
        "Agricultural Land Awareness", "Development Projects",
    ],
    "property_finance_and_investment_awareness": [
        "Real Estate Investment Education", "Property Budgeting", "Home Loan Awareness",
        "Mortgage Basics", "EMI Planning Awareness", "Rental Yield Basics",
        "Capital Appreciation Concepts", "Cash Flow Concepts", "Investment Risk Awareness",
        "Diversification Education", "Property Holding Costs", "Tax Awareness",
        "Due Diligence Before Investment", "Return Assumption Checks",
    ],
    "real_estate_business_and_professions": [
        "Real Estate Entrepreneurs", "Property Consultants", "Real Estate Agents",
        "Property Brokers", "Developers", "Builders", "Architects", "Civil Engineers",
        "Surveyors", "Valuers", "Property Managers", "Facility Managers",
        "Interior Designers", "Construction Contractors", "Housing Finance Professionals",
        "Legal and Compliance Professionals", "Real Estate Investors",
    ],
    "housing_and_built_environment": [
        "Housing", "Affordable Housing", "Smart Cities", "Urban Planning",
        "Infrastructure", "Sustainable Buildings", "Green Buildings", "Building Safety",
        "Home Improvement", "Interior Planning", "Property Technology", "PropTech",
        "Smart Homes", "Community Development", "Facilities and Asset Management",
    ],
    "real_estate_marketing_and_operations": [
        "Property Branding", "Real Estate Digital Marketing", "Property Photography",
        "Virtual Property Tours", "Property Portals", "Listing Optimization",
        "Lead Generation", "CRM for Real Estate", "Sales Pipeline", "Client Follow-up",
        "Customer Relationship Management", "Referral Networks", "Real Estate Operations",
        "Property Documentation Workflow",
    ],
    "relationship_coaching": [
        "Relationship Coaching", "Couple Communication", "Healthy Relationships",
        "Relationship Awareness", "Emotional Connection", "Mutual Understanding",
        "Trust Building", "Respect and Boundaries", "Conflict Resolution Skills",
        "Relationship Expectations", "Shared Decision-Making", "Relationship Growth",
    ],
    "couples_and_partnerships": [
        "Couples", "Married Couples", "Partners", "Dating Relationships",
        "Long-term Relationships", "Long-distance Relationships", "Newly Married Couples",
        "Pre-marital Relationship Education", "Interpersonal Partnerships",
        "Relationship Compatibility Conversations", "Shared Goals",
    ],
    "communication_and_connection": [
        "Active Listening", "Empathetic Communication", "Honest Conversations",
        "Difficult Conversations", "Nonviolent Communication", "Emotional Availability",
        "Quality Time", "Affection and Appreciation", "Repair Conversations",
        "Misunderstanding Resolution", "Healthy Dialogue", "Connection Building",
    ],
    "family_and_home_life": [
        "Family Relationships", "Family Communication", "Parenting Partnerships",
        "In-law Relationships", "Household Responsibilities", "Family Expectations",
        "Work-life Balance", "Family Decision-Making", "Intergenerational Understanding",
        "Home and Relationship Wellbeing",
    ],
    "intimacy_and_wellbeing_education": [
        "Intimacy Education", "Emotional Intimacy", "Physical Intimacy Awareness",
        "Affection", "Consent", "Personal Boundaries", "Mutual Comfort",
        "Respectful Intimacy Conversations", "Sexual Wellbeing Education",
        "Privacy and Trust", "Healthy Intimacy", "Body Autonomy",
    ],
    "relationship_challenges_and_skills": [
        "Communication Gaps", "Trust Concerns", "Jealousy Management Skills",
        "Conflict Patterns", "Expectations and Assumptions", "Stress and Relationships",
        "Relationship Transitions", "Reconnection", "Apology and Repair",
        "Emotional Regulation Skills", "Decision-Making as a Couple",
    ],
    "personal_and_social_development": [
        "Self-awareness", "Emotional Intelligence", "Empathy", "Self-respect",
        "Confidence", "Personal Boundaries", "Interpersonal Skills",
        "Decision-Making", "Stress Management Skills", "Personal Growth",
        "Social Connection", "Healthy Communication Habits",
    ],
    "people_and_organizations": [
        "Individuals", "Families", "Couples", "Homeowners", "Tenants", "Landlords",
        "Property Buyers", "Property Sellers", "Investors", "Entrepreneurs",
        "Professionals", "Students", "Working Professionals", "Business Owners",
        "Real Estate Teams", "Community Organizations",
    ],
    "digital_tools_and_platforms": [
        "Real Estate Websites", "Property Search Platforms", "Online Property Listings",
        "Digital Documentation", "Maps and GIS", "CRM Systems", "Virtual Tours",
        "Digital Marketing", "Video Communication", "Online Learning",
        "Data Privacy", "Cybersecurity Awareness",
    ],
    "bharat_and_global_markets": [
        "Bharat", "India", "Indian States and Union Territories", "Local Property Markets",
        "Regional Property Markets", "National Housing Market", "Global Real Estate",
        "International Property Markets", "Cross-border Property Awareness",
        "Global Families", "Cross-cultural Relationships", "International Communities",
    ],
    "responsible_practice_and_referrals": [
        "Consumer Awareness", "Transparent Communication", "Document Verification",
        "Independent Legal Review", "Licensed Professional Referral",
        "Registered Real Estate Agent Coordination", "Privacy and Confidentiality",
        "Informed Consent", "Non-discrimination", "Ethical Conduct",
        "Safety and Wellbeing", "Professional Boundaries",
    ],
    "indirect_connections": [
        "Personal Finance Education", "Career Development", "Entrepreneurship",
        "Community Building", "Negotiation Skills", "Leadership",
        "Education and Learning", "Technology Adoption", "Economic Development",
        "Social Wellbeing", "Work-life Balance", "Interpersonal Problem-Solving",
    ],
}

URL_DIRECTORY = {
    "bharat_real_estate_and_property": [
        {"name": "Ministry of Housing and Urban Affairs", "url": "https://mohua.gov.in/", "region": "India", "resource_type": "Housing and urban affairs", "verification_status": "official_reference_not_live_checked"},
        {"name": "RERA India", "url": "https://rera.gov.in/", "region": "India", "resource_type": "Real estate regulatory information", "verification_status": "official_reference_not_live_checked"},
        {"name": "DPIIT", "url": "https://dpiit.gov.in/", "region": "India", "resource_type": "Industry and internal trade policy", "verification_status": "official_reference_not_live_checked"},
        {"name": "Department of Land Resources", "url": "https://dolr.gov.in/", "region": "India", "resource_type": "Land resources and records programmes", "verification_status": "official_reference_not_live_checked"},
        {"name": "Digital India Land Records Modernization Programme", "url": "https://dolr.gov.in/programmes/schemes/dilrmp/", "region": "India", "resource_type": "Land records modernization", "verification_status": "official_reference_not_live_checked"},
        {"name": "National Portal of India", "url": "https://www.india.gov.in/", "region": "India", "resource_type": "Government services directory", "verification_status": "official_reference_not_live_checked"},
        {"name": "Rajasthan Government", "url": "https://rajasthan.gov.in/", "region": "India", "resource_type": "State government services", "verification_status": "official_reference_not_live_checked"},
        {"name": "Rajasthan Urban Development and Housing", "url": "https://udh.rajasthan.gov.in/", "region": "Rajasthan, India", "resource_type": "Urban development and housing", "verification_status": "official_reference_not_live_checked"},
        {"name": "Jaipur Development Authority", "url": "https://jda.rajasthan.gov.in/", "region": "Rajasthan, India", "resource_type": "Development authority information", "verification_status": "official_reference_not_live_checked"},
        {"name": "Rajasthan Apna Khata", "url": "https://apnakhata.rajasthan.gov.in/", "region": "Rajasthan, India", "resource_type": "Land record access", "verification_status": "official_reference_not_live_checked"},
        {"name": "Rajasthan Registration and Stamps", "url": "https://epanjiyan.rajasthan.gov.in/", "region": "Rajasthan, India", "resource_type": "Registration and stamp services", "verification_status": "official_reference_not_live_checked"},
    ],
    "global_real_estate_housing_and_data": [
        {"name": "UN-Habitat", "url": "https://unhabitat.org/", "region": "Global", "resource_type": "Housing and sustainable urban development", "verification_status": "official_reference_not_live_checked"},
        {"name": "World Bank Urban Development", "url": "https://www.worldbank.org/en/topic/urbandevelopment", "region": "Global", "resource_type": "Urban development research", "verification_status": "official_reference_not_live_checked"},
        {"name": "World Bank Data", "url": "https://data.worldbank.org/", "region": "Global", "resource_type": "Economic and development datasets", "verification_status": "official_reference_not_live_checked"},
        {"name": "OECD Housing", "url": "https://www.oecd.org/housing/", "region": "Global", "resource_type": "Housing policy and indicators", "verification_status": "official_reference_not_live_checked"},
        {"name": "UN Statistics Division", "url": "https://unstats.un.org/", "region": "Global", "resource_type": "International statistics", "verification_status": "official_reference_not_live_checked"},
        {"name": "International Valuation Standards Council", "url": "https://www.ivsc.org/", "region": "Global", "resource_type": "Valuation standards information", "verification_status": "official_reference_not_live_checked"},
        {"name": "FIABCI", "url": "https://fiabci.org/", "region": "Global", "resource_type": "International real estate network", "verification_status": "official_reference_not_live_checked"},
    ],
    "relationship_family_and_wellbeing_resources": [
        {"name": "World Health Organization", "url": "https://www.who.int/", "region": "Global", "resource_type": "Public health and wellbeing information", "verification_status": "official_reference_not_live_checked"},
        {"name": "WHO Mental Health", "url": "https://www.who.int/health-topics/mental-health", "region": "Global", "resource_type": "Mental health education", "verification_status": "official_reference_not_live_checked"},
        {"name": "UNFPA", "url": "https://www.unfpa.org/", "region": "Global", "resource_type": "Sexual and reproductive health information", "verification_status": "official_reference_not_live_checked"},
        {"name": "UNICEF Parenting", "url": "https://www.unicef.org/parenting", "region": "Global", "resource_type": "Parenting and family resources", "verification_status": "official_reference_not_live_checked"},
        {"name": "Ministry of Women and Child Development", "url": "https://wcd.gov.in/", "region": "India", "resource_type": "Women and child development programmes", "verification_status": "official_reference_not_live_checked"},
        {"name": "Ministry of Health and Family Welfare", "url": "https://mohfw.gov.in/", "region": "India", "resource_type": "Public health information", "verification_status": "official_reference_not_live_checked"},
        {"name": "NIMHANS", "url": "https://nimhans.ac.in/", "region": "India", "resource_type": "Mental health and neuroscience institution", "verification_status": "official_reference_not_live_checked"},
        {"name": "American Association for Marriage and Family Therapy", "url": "https://www.aamft.org/", "region": "Global", "resource_type": "Marriage and family therapy professional information", "verification_status": "official_reference_not_live_checked"},
        {"name": "American Psychological Association", "url": "https://www.apa.org/", "region": "Global", "resource_type": "Psychology education and research", "verification_status": "official_reference_not_live_checked"},
    ],
    "official_platforms_and_learning": [
        {"name": "National Portal of India", "url": "https://www.india.gov.in/", "region": "India", "resource_type": "Government information", "verification_status": "official_reference_not_live_checked"},
        {"name": "Google Maps", "url": "https://maps.google.com/", "region": "Global", "resource_type": "Mapping and location research", "verification_status": "official_reference_not_live_checked"},
        {"name": "LinkedIn", "url": "https://www.linkedin.com/", "region": "Global", "resource_type": "Professional networking", "verification_status": "official_reference_not_live_checked"},
        {"name": "Meta for Developers", "url": "https://developers.facebook.com/", "region": "Global", "resource_type": "Social platform developer resources", "verification_status": "official_reference_not_live_checked"},
        {"name": "YouTube", "url": "https://www.youtube.com/", "region": "Global", "resource_type": "Educational video platform", "verification_status": "official_reference_not_live_checked"},
    ],
}

SOCIAL_PROFILES = {
    "facebook": {"username": USERNAME, "url": "https://www.facebook.com/RAJESHKHANDELWALOFFICIAL", "verification_status": "profile_url_not_account_verified"},
    "instagram": {"username": INSTAGRAM_USERNAME, "url": "https://www.instagram.com/RAJESHKHANDELWALOFFICIALS/", "verification_status": "profile_url_not_account_verified"},
    "whatsapp": {"url": WHATSAPP_URL, "phone_number": "+917611967229", "verification_status": "phone_link_from_user_context"},
    "website": {"domain": DOMAIN_NAME, "url": WEBSITE_URL, "ecosystem_url": GLOBAL_ECOSYSTEM_URL, "verification_status": "domain_from_user_context_live_status_not_checked"},
    "linkedin": {"url": "https://www.linkedin.com/", "verification_status": "profile_url_pending"},
    "youtube": {"url": "https://www.youtube.com/", "verification_status": "channel_url_pending"},
}

IDENTITY = {
    "slug": "rajesh_khandelwal_official",
    "display_name": DISPLAY_NAME,
    "brand_icons": BRAND_ICONS,
    "username": USERNAME,
    "instagram_username": INSTAGRAM_USERNAME,
    "domain_name": DOMAIN_NAME,
    "website_url": WEBSITE_URL,
    "global_ecosystem_url": GLOBAL_ECOSYSTEM_URL,
    "whatsapp_url": WHATSAPP_URL,
    "tagline": TAGLINE,
    "tagline_icons": TAGLINE_ICONS,
    "geographic_scope": GEOGRAPHIC_SCOPE,
    "connected_keywords": CONNECTED_KEYWORDS,
    "url_directory": URL_DIRECTORY,
    "social_profiles": SOCIAL_PROFILES,
    "coverage_note": (
        "Bharat and global discovery taxonomy for real-estate education and "
        "relationship/intimacy coaching. Resource URLs are reference links, "
        "not proof of live availability, endorsement, licence or integration. "
        "Property legal, tax, valuation and investment decisions require qualified "
        "professionals. Relationship coaching is not psychotherapy, medical care "
        "or crisis support; refer clinical or safety concerns to qualified services."
    ),
}

def get_identity() -> dict:
    return deepcopy(IDENTITY)

__all__ = [
    "DISPLAY_NAME", "USERNAME", "INSTAGRAM_USERNAME", "DOMAIN_NAME",
    "TAGLINE", "GEOGRAPHIC_SCOPE", "CONNECTED_KEYWORDS", "URL_DIRECTORY",
    "SOCIAL_PROFILES", "IDENTITY", "get_identity",
]
