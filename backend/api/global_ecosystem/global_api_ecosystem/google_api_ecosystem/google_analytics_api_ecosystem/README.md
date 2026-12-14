# GOOGLE ANALYTICS API ECOSYSTEM

Parent: **GOOGLE API ECOSYSTEM**

Google Analytics 4 Data API and Admin API adapter boundary.

## Implemented scope
- Data API v1beta: property-scoped `runReport`.
- Admin API v1beta: `accounts.list` and `properties.list`.
- Read access uses OAuth scope `https://www.googleapis.com/auth/analytics.readonly`.
- Optional Admin API management operations may require `https://www.googleapis.com/auth/analytics.edit`; they are not implemented by this adapter.
- OAuth access tokens are supplied per request; credentials are not persisted by this package.

## Prerequisites and limitations
- Enable the Google Analytics Data API and Google Analytics Admin API in the relevant Google Cloud project.
- The OAuth principal must have access to the Analytics account/property being queried.
- A property ID is required for reporting; account discovery alone does not prove property access.
- Quotas, data freshness, thresholding, sampling behavior, and metric/dimension compatibility are governed by Google.
- Adapter tests use injected transports and do not make live API calls.

## Status
Official API contracts mapped; limited REST adapter implemented. No live connection is claimed.
