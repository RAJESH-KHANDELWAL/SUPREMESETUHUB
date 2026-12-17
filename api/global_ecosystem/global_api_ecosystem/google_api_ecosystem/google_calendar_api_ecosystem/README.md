# GOOGLE CALENDAR API ECOSYSTEM

Parent: **GOOGLE API ECOSYSTEM**

## Official API contract
Google publishes the Calendar API as a REST API. Its documented resource groups include ACL, CalendarList, Calendars, Channels, Colors, Events, Freebusy and Settings.

Official references:
- Overview: https://developers.google.com/workspace/calendar/api/guides/overview
- API reference: https://developers.google.com/workspace/calendar/api/v3/reference
- OAuth scopes: https://developers.google.com/workspace/calendar/api/auth

## Scope and implementation boundary
- API contract and official documentation are verified; this does not mean a deployment is authorized or connected.
- Select the narrowest OAuth scope required by each operation.
- Credentials and access tokens belong to the host/API layer or managed secret storage; never commit them.
- The ENGINE adapter currently implements only a subset of documented operations and uses injected API service/token-provider dependencies.
- Do not claim live connectivity until a deployment-level authorization and integration test succeeds.

## Status
Official API documentation verified. Live connection not verified.
