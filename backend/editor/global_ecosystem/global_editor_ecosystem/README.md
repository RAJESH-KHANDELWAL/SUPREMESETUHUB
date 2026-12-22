# Global Editor Ecosystem

## Purpose
Provide one multilingual editing workspace for documents and creative media. It must support beginners through guided workflows and advanced users through professional controls.

## Editing domains
- Documents: text, tables, structured documents, templates and agreements.
- Images: crop, resize, rotate, layers, annotations and supported image adjustments.
- Audio/video: trim, split, join, reorder scenes, add supported audio/text/overlays, subtitles and transitions.
- Layout and publishing: long-form video, Shorts, Reels, vertical, horizontal and custom aspect ratios/resolutions.

## Project preservation
- Keep original uploaded files read-only unless the user explicitly replaces them.
- Store an editable project/timeline with references to source assets, edits, tracks, effects and export settings.
- Save revisions and autosave checkpoints; support undo/redo, restore and recovery.
- Reopen an old project and edit a selected scene/element without rebuilding the whole output.
- Keep exports separate from editable source projects and preserve the revision used for each export.

## User experience
- Guided beginner mode with plain-language instructions and supported user-interface languages.
- Advanced mode with professional controls where the underlying engine supports them.
- Clear capability reporting: do not show a tool or export option as available unless its required engine/provider is configured.
- Preserve source language, captions and accessibility metadata where possible.

## Ecosystem relationships
- Human Language: interface language, locale, script and Unicode foundation.
- Translator: optional translation/localization of text and subtitles.
- Retyping: OCR/transcription output can be imported as editable content.
- Content Writing and Copywriting: approved drafts can be imported into documents, captions and overlays.
- Downloader: authorized source import and export delivery.
- Agreement: document authoring and immutable revision linkage.

## Safety and reliability
- Validate uploads by type, size and content; store using opaque platform-generated keys.
- Enforce authenticated owner-scoped access for projects, source assets and exports.
- Do not silently overwrite originals or finalized agreement revisions.
- Respect copyright, privacy, platform terms and user permissions.
- Treat media processing as asynchronous jobs with progress, cancellation, retry and failure recovery.

## Planned interfaces
- create_project
- upload_source_asset
- open_project
- save_project_revision
- autosave_checkpoint
- restore_project_revision
- apply_document_edit
- apply_image_operation
- create_video_timeline
- update_timeline_scene
- render_export
- get_render_job_status

## Implementation status
- Implemented: SQLite-backed project metadata, owner-scoped project lookup, immutable JSON revision snapshots, autosave checkpoints, revision listing and restore-as-new-revision (`service.py`).
- Implemented: Python manager facade and unit tests for revision round-trip, owner isolation and input validation.
- Not yet implemented: document/image/video editing engines, media upload/storage adapters, rendering workers, API routes and production UI integration.
- The service stores project/revision metadata only; it does not process or render media files.
