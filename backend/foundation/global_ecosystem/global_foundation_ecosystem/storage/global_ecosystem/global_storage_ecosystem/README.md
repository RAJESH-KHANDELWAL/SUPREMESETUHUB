# Global Storage Ecosystem

## Responsibility
Own general-purpose data/object storage abstractions: storage interfaces, object/file operations, metadata, lifecycle policies, and storage health contracts.

## Boundaries
- Provide storage capabilities through defined interfaces.
- Backup archives and database responsibilities remain in their dedicated domains.
- Do not place provider-specific credentials or unrelated platform code here.
