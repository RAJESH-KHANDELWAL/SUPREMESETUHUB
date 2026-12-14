# GOOGLE DRIVE API ECOSYSTEM

Parent: **GOOGLE API ECOSYSTEM**

Google Drive API v3 is the documented REST API for files, folders, shared drives, permissions, comments, revisions and change notifications.

## Official references
- REST reference: https://developers.google.com/workspace/drive/api/reference/rest/v3
- Guides: https://developers.google.com/workspace/drive/api
- OAuth scopes: https://developers.google.com/workspace/drive/api/guides/api-specific-auth

## Implemented API-layer foundation
- Shared GoogleRESTAPIService transport is available from the parent Google API package.
- GoogleDriveAPIService sets the official Drive v3 API root.
- Requests require a caller-supplied OAuth access token.
- HTTPS Google API host validation, supported HTTP verbs, JSON payload handling and sanitized transport errors are provided.

## Not yet implemented or verified
- Drive-specific OAuth authorization and token lifecycle.
- Product-level wrappers for individual Drive resources and operations.
- Deployment credentials, consent and live Drive API connectivity.

## Security and execution boundary
- Use the narrowest OAuth scope required for each operation; consult Google's scope guide before enabling access.
- Keep access and refresh tokens in a managed secret store or protected external storage. Never commit credentials.
- Do not treat the existence of the transport adapter or a token file as proof of a live authenticated connection.
