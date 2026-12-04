# GOOGLE STORAGE — VERSIONED OFFICIAL CATALOG SNAPSHOTS

STORAGE retains caller-supplied, source-attributed Google catalog batches using the existing application-owned LocalJSONStore through an injected store interface. It stores catalogue metadata and provenance, not Google user files or Google Cloud object data.

Each snapshot envelope records its ID, schema version, capture timestamp, source references, counts, canonical payload SHA-256 and payload. Reads verify the checksum before returning a snapshot.

The LocalJSONStore is application-owned local storage, not Google Drive or Google Cloud Storage. Production deployments must configure encryption, access controls, backups, retention, durability and disaster recovery separately. This package does not fetch Google or connect to Google-hosted storage products.
