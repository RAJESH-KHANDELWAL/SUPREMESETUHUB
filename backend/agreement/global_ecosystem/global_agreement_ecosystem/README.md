# Global Agreement Ecosystem

## Purpose
Provide a controlled, multilingual agreement and document lifecycle. The system keeps the editable source, approved revision, exported soft copy and print-ready/hard-copy record traceable.

## What belongs here
- Agreement templates and document categories.
- Parties, roles, version identifiers and lifecycle status.
- Editable agreement text in supported human languages.
- Draft, review, approval, execution and archived states.
- Revision history, timestamps, authorship and change summaries.
- Consent and signature evidence references when an authorized signing process is integrated.
- Export/download history and print-copy metadata.
- Access control, retention rules and audit events.

## Standard workflow
1. Create an agreement from a template or blank document.
2. Select the document language and parties.
3. Edit the text in the Editor ecosystem; save each revision.
4. Review the exact revision and record approval/consent separately.
5. If signing is required, use an authorized signature workflow and retain its evidence.
6. Download the selected revision through Downloader (for example PDF or DOCX).
7. Prepare a print-ready copy; record print/export metadata.
8. Archive the final revision and its audit trail.

## Three distinct records
- **System record:** canonical editable agreement, revisions, access history and audit events.
- **Soft copy:** exported file tied to a specific revision and format.
- **Hard copy:** physical printout; where relevant, record print date and any separately collected wet-ink signatures.

A saved, downloaded or printed document is not automatically signed, accepted or legally enforceable. Legal validity depends on applicable law, the parties, required formalities and reliable consent/signature evidence. Do not display “executed” unless the required execution evidence has been verified.

## Ecosystem relationships
- Editor: authoring and revision.
- Human Language: language, locale and translation support.
- Downloader: file export and print preparation.
- Programming Language: technical implementation metadata only.
- Agreement: lifecycle, parties, approvals, execution evidence references and audit trail.

## Minimum controls
- Role-based access and explicit permission to view/edit/export.
- Immutable revision identifiers; never overwrite a finalized revision.
- Audit events for create, edit, approve, sign, export and archive.
- Encryption and retention/deletion policies for sensitive documents.
- Clear labels for draft, translated, approved, signed and archived copies.

## Implemented interfaces
- `create_agreement`: creates a draft with revision 1.
- `save_revision`: stores immutable JSON revisions while the agreement is editable.
- `submit_for_review` and `record_approval`: enforce draft → review → approved transitions.
- `attach_execution_evidence`: requires an explicit verified evidence reference before recording executed status.
- `archive` and `audit_history`: archive eligible records and expose owner-scoped audit events.

## Remaining implementation
PDF/DOCX export, print preparation, role-based reviewer authorization, cryptographic signature verification, retention automation and production API integration are not yet implemented. The `verified` flag must only be supplied by a trusted signing integration; it is not self-verification.
