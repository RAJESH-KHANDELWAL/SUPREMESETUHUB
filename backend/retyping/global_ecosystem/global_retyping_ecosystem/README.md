# Global Retyping Ecosystem

## Purpose
Convert user-authorized source material into editable, searchable text and provide assisted manual retyping and cleanup.

## Supported source types
- Images and scanned pages through a configured OCR adapter.
- PDFs and document scans through a configured extraction/OCR adapter.
- Audio and video through configured speech-recognition adapters.
- Manual text entry and retyping.

## Implemented
- `service.py`: owner-scoped SQLite jobs, source metadata, extraction adapter contract, manual text entry, immutable text revisions, page/timestamp segment metadata, confidence validation and revision review status.
- Every new extraction is marked `needs_review`; model confidence is not treated as proof of human verification.
- `manager.py` and package exports provide a stable Python facade.
- `tests/test_retyping_service.py`: fake-adapter tests for OCR result storage, manual entry, provider absence, owner isolation and confidence validation.

## Not yet implemented
- No OCR engine, speech-to-text model or production provider is bundled/configured.
- No actual file upload/storage, PDF parser, audio/video decoder, API routes, UI, export pipeline or background worker.
- `source_ref` is stored as a reference only; this service does not download or dereference it.
- Segment page/timestamp fields are preserved when supplied by a trusted adapter; this service does not infer them.

## Quality and safety
- Never silently guess unreadable words; route all new extracted content for human review.
- Process only user-authorized material. Obtain appropriate permission for recordings and personal data.
- Keep original source assets immutable and store corrections as new revisions.
- Enforce authorization before any adapter accesses a source reference.
- Respect copyright, privacy, retention and applicable data-protection requirements.
