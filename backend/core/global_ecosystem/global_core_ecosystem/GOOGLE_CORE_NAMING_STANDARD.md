# GOOGLE CORE NAMING STANDARD

SUPREMESETUHUB-maintained internal migration policy; not Google-authored data.

Canonical folder: `google_<official_product_slug>_core_ecosystem`.
Use the Google prefix once. Preserve official display names. Use one canonical folder per product. Verify official source and lifecycle before claiming capabilities.

| Legacy folder slug | Canonical folder slug |
|---|---|
| google_google_assistant | google_assistant |
| google_google_home | google_home |
| google_google_messages | google_messages |
| google_art_and_culture | google_arts_and_culture |
| google_look_studio | google_looker_studio |
| google_developers | google_for_developers |
| google_wear_os_by_google | google_wear_os |

The directory label Googlebook keeps its full name in `google_googlebook_core_ecosystem`. The second word is the product name.
The stable Core path for [Data Studio](https://docs.cloud.google.com/data-studio/welcome) is `google_looker_studio_core_ecosystem`.
The API and engine use stable identifiers, including `look_studio`, `google_art_and_culture` and `google_developers`. Resolve their paths from the catalogues.

Both governance directories contain only Google reference links. Domain clients use `provider_governance.py` through the work map.
Historical audit reports in `google_core_audit` describe the revisions recorded in each report.
