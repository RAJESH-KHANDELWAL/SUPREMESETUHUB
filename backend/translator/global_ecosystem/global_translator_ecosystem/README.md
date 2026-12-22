# Global Translator Ecosystem

## Purpose
Translate user-provided text and supported documents between supported human languages while preserving meaning, context and the original source.

## Capabilities
- Provider-adapter-based text translation with explicit source/target language selection.
- Natural, literal, formal, conversational and business translation modes.
- Glossary metadata passed to the configured provider for terminology consistency.
- Source-language detection when the provider returns a detected language.
- Owner-scoped translation history with immutable revisions.
- Translation metadata suitable for side-by-side review and downstream editor integration.

## Quality and safety
- The service does not invent a translation when no provider is configured; it fails closed.
- Provider output is treated as untrusted and must be reviewed for high-impact content.
- Do not claim certified or legally equivalent translation unless a qualified certification workflow verifies it.
- Respect copyright, confidentiality and user permissions.

## Implemented
- `service.py`: provider-agnostic translation orchestration, input/mode/glossary validation, 100,000-character input limit, owner-scoped SQLite history and immutable revisions.
- `manager.py` and package exports: stable Python service facade.
- `tests/test_translator_service.py`: fake-provider tests for storage, revisions, owner isolation, missing-provider failure and invalid modes.

## Not yet implemented
- No production translation provider is configured or bundled.
- No document/PDF/DOCX translation, OCR, subtitle pipeline, automatic language-detection engine, API routes, UI, quality scoring or certification workflow.
- Glossary is passed to the provider; this service does not itself perform linguistic substitutions.
