# Google Analytics — ENGINE ecosystem

## Official API references

- Admin API: https://developers.google.com/analytics/devguides/config/admin/v1/rest
- Data API: https://developers.google.com/analytics/devguides/reporting/data/v1/rest

## Resource-level references

- [Google Analytics DataStreams REST resource](https://developers.google.com/analytics/devguides/config/admin/v1/rest/v1beta/properties.dataStreams) — Documents create, delete, get, list and patch operations for property data streams.
- [Google Analytics CustomDimensions REST resource](https://developers.google.com/analytics/devguides/config/admin/v1/rest/v1beta/properties.customDimensions) — Documents create, get, list, patch and archive operations for property custom dimensions.
- [Google Analytics CustomMetrics REST resource](https://developers.google.com/analytics/devguides/config/admin/v1/rest/v1beta/properties.customMetrics) — Documents create, get, list, patch and archive operations for property custom metrics.
- [Google Analytics KeyEvents REST resource](https://developers.google.com/analytics/devguides/config/admin/v1/rest/v1beta/properties.keyEvents) — Documents create, delete, get, list and patch operations for key events; legacy conversionEvents methods are deprecated in favor of KeyEvents.
- [Google Analytics Data API Properties REST resource](https://developers.google.com/analytics/devguides/reporting/data/v1/rest/v1beta/properties) — Documents report, realtime report, pivot report, batch reporting, metadata and dimension/metric compatibility methods.

The Admin API references cover configuration resources; the Data API reference covers reporting and realtime reporting methods. Legacy `conversionEvents` methods are deprecated; use `keyEvents` methods instead.

Alpha/beta availability and method support are version-dependent. Official documentation supports capability mapping only; no ENGINE runtime adapter, OAuth authorization, or live connection is claimed.
