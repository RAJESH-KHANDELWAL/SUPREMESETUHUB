# Data Studio API (Looker Studio) — ENGINE ecosystem

Official technical reference: https://developers.google.com/data-studio/integrate/api/reference

## Resource-level references

- [Data Studio Assets search method](https://developers.google.com/data-studio/integrate/api/reference/assets/search) — Searches a user's Data Studio assets and returns asset metadata; assetTypes is required.
- [Data Studio Assets delete method](https://developers.google.com/data-studio/integrate/api/reference/assets/delete) — Soft deletes a Data Studio asset.
- [Data Studio Assets undelete method](https://developers.google.com/data-studio/integrate/api/reference/assets/undelete) — Restores a soft-deleted Data Studio asset.
- [Data Studio Assets purge method](https://developers.google.com/data-studio/integrate/api/reference/assets/purge) — Hard-deletes assets; currently supports one asset by name and uses a long-running operation.
- [Data Studio Permissions get method](https://developers.google.com/data-studio/integrate/api/reference/permissions/get) — Reads permissions for an asset.
- [Data Studio Permissions patch method](https://developers.google.com/data-studio/integrate/api/reference/permissions/patch) — Updates asset permissions; OWNER role cannot be updated.
- [Data Studio Permissions addMembers method](https://developers.google.com/data-studio/integrate/api/reference/permissions/addMembers) — Adds members to an asset; members cannot be added to OWNER role.
- [Data Studio Permissions revokeAllPermissions method](https://developers.google.com/data-studio/integrate/api/reference/permissions/revokeAllPermissions) — Removes specified members; owners and the authorized user cannot be removed.

The API exposes asset search, asset soft-delete/restore/purge and asset-permission operations. It does not expose deep report internals. Access requires the documented Data Studio OAuth scopes and sufficient asset/organization permissions.

No product-specific ENGINE runtime adapter, authorization setup, live API connection, or production execution is verified.
