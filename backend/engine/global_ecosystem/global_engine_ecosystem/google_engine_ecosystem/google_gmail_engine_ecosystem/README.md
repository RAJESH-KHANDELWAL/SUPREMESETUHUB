# Google Gmail — ENGINE ecosystem

Product: **Gmail**

This package records the ENGINE-layer capability map supported by Google's official Gmail API documentation. The repository's ENGINE classification is an internal technical view, not a Google-published taxonomy.

## Verified documentation scope

- List and read mailbox messages and conversation threads.
- Read message attachments.
- Create drafts and send messages.
- Manage labels and message state.
- Manage supported filters and mailbox settings.
- Subscribe to mailbox change notifications through the documented watch flow.

## Official technical evidence

- Gmail API overview: https://developers.google.com/workspace/gmail/api/guides
- Gmail API REST reference: https://developers.google.com/workspace/gmail/api/reference/rest
- Messages REST resource: https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages
- OAuth scopes and verification boundaries: https://developers.google.com/workspace/gmail/api/auth/scopes

## Execution boundary

**Technical mapping:** official documentation found.

**Adapter status:** not verified in this ENGINE package.

**Live connection:** not verified. This mapping does not claim OAuth setup, an implemented Gmail API client, or successful mailbox operations. Gmail authentication and API-client ownership remain in the separate API layer; this change does not modify Google API or Google CORE.

Files: `catalog_scope.json`, `manager.py`, `manager.php`, `test_manager.py`.
