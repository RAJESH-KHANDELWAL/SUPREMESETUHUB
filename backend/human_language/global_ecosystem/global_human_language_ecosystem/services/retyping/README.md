# Global Retyping Ecosystem

## Purpose
Convert user-authorized source material into editable, searchable text and provide assisted manual retyping and cleanup.

## Supported input classes
- Images and scanned pages through OCR.
- Supported PDFs and document scans.
- Supported audio/video through speech-to-text transcription.
- Manual text entry, retyping and formatting reconstruction.

## Capabilities
- Detect language and script where supported.
- Preserve page, paragraph and timestamp references where available.
- Retain source-to-extracted-text traceability.
- Show OCR/transcription confidence and mark uncertain spans.
- Support correction, proofreading, layout cleanup and export to Editor.
- Preserve original files and extraction revisions.

## Quality and safety
- Never silently guess unreadable words; mark uncertain text for review.
- Obtain permission before processing recordings or documents containing personal information.
- Respect copyright, privacy and retention requirements.

## Planned interfaces
- extract_text_from_image
- extract_text_from_pdf
- transcribe_supported_audio
- transcribe_supported_video
- review_extracted_text
- export_editable_text

## Status
Architecture specification only; OCR, speech recognition and production extraction pipelines remain to be implemented.
