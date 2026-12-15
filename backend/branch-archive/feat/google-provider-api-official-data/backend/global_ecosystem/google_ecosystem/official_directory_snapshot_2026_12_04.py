"""Google About > Products directory snapshot across all visible filters.

Source: https://about.google/products/
Retrieved: 2026-12-04
The page exposes three overlapping filters: For all, For business, For developers.
The unique count below is exact-name deduplication across those three displayed lists;
it is not a count of every Google service, API, SKU, model, or cloud capability.
"""
SOURCE_URL = "https://about.google/products/"
SOURCE_RETRIEVED = "2026-12-04"

PRODUCTS_BY_FILTER = {
    "for_all": [
        "Android", "Android Auto", "Android TV", "Cars with Google built-in",
        "Chrome", "Chromebook and ChromeOS", "Contacts", "Digital Wellbeing",
        "Files", "Finance", "Find Hub", "Fitbit", "Flights", "Gboard",
        "Gemini", "Gmail", "Google Arts & Culture", "Google Assistant",
        "Google Authenticator", "Google Beam", "Googlebook", "Google Calendar",
        "Google Cast", "Google Chat", "Google Classroom", "Google Docs",
        "Google Drive", "Google Earth", "Google Family Link", "Google Fi Wireless",
        "Google Fit", "Google Fonts", "Google Forms", "Google Home", "Google Keep",
        "Google Maps", "Google Meet", "Google Messages", "Google Nest", "Google News",
        "Google One", "Google Pay", "Google Photos", "Google Play", "Google Play Books",
        "Google Play Games", "Google Play Pass", "Google Play Protect", "Google Sheets",
        "Google Sites", "Google Slides", "Google Tasks", "Google Translate",
        "Google Trends", "Google TV", "Google TV Streamer", "Google Voice",
        "Google Wallet", "Google Workspace", "Lens", "Gemini Notebook", "Pixel",
        "Pixel Buds", "Pixel Tablet", "Pixel Watch", "Scholar", "Search", "Shopping",
        "Street View", "Travel", "Waze", "Wear OS by Google", "YouTube",
        "YouTube Kids", "YouTube Music", "YouTube TV",
    ],
    "for_business": [
        "Android Enterprise", "Blogger", "Business Profile", "Chrome Enterprise",
        "ChromeOS", "Demand Gen", "Google Ads", "Google AdMob", "Google AdSense",
        "Google Ad Manager", "Google Analytics", "Google Assistant", "Google Beam",
        "Google Cloud", "Google Maps Platform", "Google Marketing Platform",
        "Google Search Console", "Google Workspace", "Local Services Ads",
        "Manufacturer Center", "Merchant Center", "Performance Max",
        "Pixel for Business", "Search Ads", "Shopping Ads", "Tag Manager",
        "YouTube Ads",
    ],
    "for_developers": [
        "AI for Developers", "Android", "Cloud Computing", "Firebase", "Flutter",
        "Google AdMob", "Google Ads", "Google Analytics", "Google Cloud",
        "Google for Developers", "Google Identity Platform", "Google Maps Platform",
        "Google Pay", "Google Play", "Google Wallet", "Interactive Media Ads",
        "Search", "TensorFlow", "Web",
    ],
}

UNIQUE_PRODUCT_NAMES = tuple(dict.fromkeys(
    name
    for filter_names in PRODUCTS_BY_FILTER.values()
    for name in filter_names
))

def get_catalog():
    return {
        "source_url": SOURCE_URL,
        "source_retrieved": SOURCE_RETRIEVED,
        "filters": {
            key: {"count": len(names), "products": list(names)}
            for key, names in PRODUCTS_BY_FILTER.items()
        },
        "count": len(UNIQUE_PRODUCT_NAMES),
        "products": list(UNIQUE_PRODUCT_NAMES),
        "deduplication": "exact displayed-name match across the three source filters",
        "coverage_note": (
            "109 unique displayed names across the For all, For business and For developers "
            "filters in the retrieved official directory snapshot; not a Google-wide total."
        ),
    }
