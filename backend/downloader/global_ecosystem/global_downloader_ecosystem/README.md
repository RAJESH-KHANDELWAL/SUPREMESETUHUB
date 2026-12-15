# Global Downloader Ecosystem

## Purpose
Export user-authorized documents and records into portable files.

## Responsibilities
- Download the selected saved revision, not an ambiguous “latest” copy.
- Support suitable formats such as PDF, DOCX, ODT and plain text as capabilities are implemented.
- Record export format, source revision, requester and timestamp.
- Prepare print-ready output with page size, margins, language/font checks and page numbering.
- Keep downloaded copies distinct from the canonical system record.

## Boundaries
Downloading or printing does not itself constitute approval, signature, acceptance or legal execution.

## Planned interfaces
- prepare_export
- download_revision
- prepare_print_copy
- record_export_event
