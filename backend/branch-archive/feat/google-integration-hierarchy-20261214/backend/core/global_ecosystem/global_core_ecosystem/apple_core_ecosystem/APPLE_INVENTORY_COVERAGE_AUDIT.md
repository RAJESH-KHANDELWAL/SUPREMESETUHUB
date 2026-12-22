# Apple Inventory Coverage Audit — Baseline Gap Notes

Date: 2026-11-30  
Branch: `apple-core-api-google-parity-20261130-1640`

## Baseline is not exhaustive

Existing Core inventory currently contains 15 categories and 187 records. API inventory contains 43 entries. These are useful baseline indexes, not a proof of complete official coverage. Several family managers are identical generic metadata readers; per-folder presence alone is not substantive offering-specific implementation.

## Core baseline category counts

| Category | Count |
|---|---:|
| Hardware product families | 18 |
| Operating systems and platform software | 7 |
| Developer tools and distribution | 18 |
| Programming languages and developer frameworks | 22 |
| Consumer digital services | 12 |
| Commerce, payments and distribution | 10 |
| Identity, security and privacy | 10 |
| Media, creativity and productivity apps | 42 |
| Health, fitness, home and automotive ecosystem | 8 |
| Education products and programs | 6 |
| Business and enterprise offerings | 10 |
| Support, repair and financial services | 6 |
| AI, silicon and intelligent platform capabilities | 6 |
| Cross-device ecosystem features and connectivity | 10 |
| Advertising and business discovery services | 2 |
| **Total** | **187** |

## Explicit coverage work still required (not assumed missing until source-verified)

### Consumer/store/retail
- Separate Apple Store retail and online purchase operations, retail locations, store appointments, shopping app, purchase options, pickup/delivery, product configuration, trade-in pathways, payment methods, gift cards and region-specific offers.
- Validate accessory, audio, display, storage/configuration and current product model/SKU coverage separately from family-level catalog.

### Software/app catalogue
- Audit first-party app list against official Apple app pages by platform and region; distinguish built-in/system apps from independently downloadable apps and separately licensed pro software.
- Verify creative/pro apps and bundled suites (e.g. Creator Studio) by current status, platform, license, subscription and release lifecycle.
- Inventory first-party apps and services independently; do not treat third-party App Store apps as Apple-owned.

### Business and enterprise
- Audit Apple Business current product surface and predecessor/transition services; Apple Business Manager, device enrollment, managed distribution, custom/unlisted apps, MDM and enterprise identity.
- Confirm enterprise programs, partner programs, training/services, business support, hardware deployment, eligibility and India/global differences.
- API audit: Apple Business API documentation and any documented MDM/enterprise interfaces; avoid creating API entries based on marketing mentions alone.

### Education
- Audit Apple School Manager, Classroom, Schoolwork, Apple Teacher, learning programs, developer academies/foundation programs, school purchasing, deployment and educational eligibility.

### Developer catalogue
- Expand tools and consoles from the official technologies page: App Store Connect, CloudKit Console, Command Line Tools, Core AI Debugger, Feedback Assistant, Game Porting Toolkit, Icon Composer, Maps Tools, Metal Developer Tools, Pass Designer, Push Notifications Console, Reality Composer Pro, SF Symbols, Swift Playground, TestFlight, Transporter, Xcode, Xcode Cloud.
- Audit languages/frameworks, capabilities, systems integration, commerce, privacy/security, media/services, graphics/games/spatial tech, accessibility, networking, deployment and enterprise APIs.
- Item-level API/SDK/framework count must be reconciled against official documentation index and source links; existing 43 family records are a starting subset.
- Apple's App Store India developer page reports over 250,000 APIs/SDKs and services. This is a broad aggregate statement, not a literal folder target or a count of REST endpoints; avoid treating 43 as the complete API universe.

### Services and regional availability
- Independently validate service list, bundles, subscription options, supported devices, India availability, language and current lifecycle.
- Mark availability as evidence-backed per region; no US-page extrapolation to India.

### Health, accessibility, home, spatial, automotive, safety
- Expand capabilities and developer interfaces individually: health/fitness, ResearchKit/CareKit, accessibility, Home/Matter/accessory ecosystem, CarPlay, AR/spatial/visionOS, child safety, privacy/security and safety policies.
- Separate user features, developer capabilities, products and programs to avoid duplicates.

### Support, finance, advertising, content policy
- Audit AppleCare products by region, warranty, service/repair, authorized repair, diagnostics, support channels, trade-in, finance options and current terms.
- Audit Apple Ads, App Store promotion tools and Maps ads only where official documentation confirms products and markets.
- Record adult/sexual-content policy as a policy entry and third-party App Store boundary. Do not invent any first-party Apple adult/pornography service.

## API baseline names (43 families)

App Store Connect API; App Store Server API; Sign in with Apple; APNs; Device Management/MDM; WeatherKit; Apple Maps Server API; MapKit JS; CloudKit; StoreKit; Apple Pay; Core Location; MapKit; HealthKit; HomeKit; Core Bluetooth; Core NFC; Core Motion; EventKit; Contacts; Photos; AVFoundation; Vision; Core ML; Natural Language; Speech; ARKit; Nearby Interaction; Authentication Services; Network; Multipeer Connectivity; RoomPlan; PassKit; Apple Business API; Apple School Manager API; Apple School Manager Roster API; Apple Music API; MusicKit; Apple Music Feed; ShazamKit; Sound Analysis; Foundation Models; App Intents.

This list must be compared to Apple’s current official documentation catalogue, with duplicates/aliases, API types, platform/version requirements, access restrictions and endpoints/symbol coverage tracked separately.

## Manager implementation audit finding

Sample Core managers for iPhone and Mac were identical generic inventory lookup code. Sample API managers for WeatherKit and Maps Server were identical generic status stubs. Generic reusable behavior is acceptable as a shared base, but each leaf should have its own metadata/manager wiring, official source, documented capability/type, and tests verifying it maps to the correct inventory entry. These sample files do not yet demonstrate live API integration (and must not claim it).

## Next gates

1. Build source-linked expanded Core/API inventories, record gaps, aliases, regional status and item evidence.
2. Compare inventories to official Apple product/service/apps/technologies/developer/enterprise/education/support catalogues.
3. Generate/check folder mappings; preserve existing valid packages; add missing directories and offering-specific manager metadata.
4. Ensure each leaf has `manager.py` and `manager.php`; test mapping, source metadata, duplicates, missing files and behavior.
5. Review CI and test results; only then propose merge.


## Latest expansion (2026-11-30)

- Core inventory: 16 categories / 232 offering/domain records (45 added from Apple's official Developer Technologies and Technology Overviews indexes).
- API inventory: 89 API/framework/SDK/tool/service integration records (46 added from official Apple technology indexes; types intentionally distinguish REST, frameworks, protocols, tools, and formats).
- New Core direct family managers: 45 offering/domain families, with both Python and PHP manager files. Inventory-backed shared manager implementation is used; per-offering metadata comes from inventory.
- New API direct family managers: 46 families, with both Python and PHP manager files. Inventory-backed shared manager implementation is used; live API calls are not implemented.
- Current baseline still requires deeper item-by-item official evidence, exact lifecycle/availability, API documentation completeness, endpoint/symbol enumeration where applicable, and duplicate/alias review.
