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

Migration must preserve unique implementation, update registry, manifests, Python/PHP imports, API references and tests before deleting legacy paths. Do not treat these mappings as completed migrations.

Google master governance and provider governance are sibling packages. Keep Google-authored source material separate from locally maintained metadata and internal runtime. No credentials or live connection claims.
