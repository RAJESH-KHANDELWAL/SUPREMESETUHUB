# Global Downloader Ecosystem

## Purpose
Provide one central, user-controlled download and export workspace for content the user is authorized to access. It should support permitted sources and formats across supported platforms, not promise that every URL or platform can be downloaded.

## Supported use cases (when technically and legally permitted)
- User-owned or openly licensed photos, images, audio and videos.
- Documents, PDFs and other downloadable files.
- Publicly distributed software, installers, updates and game files from authorized sources.
- User-authorized exports from SUPREMESETUHUB Editor and Agreement.
- Official provider/API downloads and direct file links that permit downloading.

## User workflow
1. Paste a URL or select an authorized connected source.
2. Resolve the source and show only formats/qualities actually available.
3. Let the user choose format, quality and a permitted destination.
4. Add the item to a download queue and show progress.
5. Support pause/resume where the source and transfer protocol allow it.
6. Record completion, failure, retry and download history.

## Responsibilities
- Validate URL scheme and destination; block unsafe local/private-network targets and redirect abuse.
- Use official APIs, documented provider integrations or ordinary permitted file transfers.
- Enforce authentication and user ownership for private connected sources.
- Record source URL/provider, selected format, file size when known, requester and timestamps.
- Verify downloaded content using available size/hash metadata.
- Keep downloaded copies distinct from canonical project/agreement records.
- Provide safe filenames and opaque storage keys; never trust user-supplied filesystem paths.

## Boundaries
- Never bypass DRM, encryption, paywalls, login controls, private-content permissions or platform restrictions.
- A URL being publicly viewable does not automatically grant download or redistribution rights.
- Some movies, games, streaming media and platform content will not be downloadable; show a clear unsupported/permission-required result rather than attempting circumvention.
- Pause/resume and format conversion depend on provider and media-engine support.
- Do not expose credentials, cookies or access tokens in logs or download history.

## Planned interfaces
- resolve_download_source
- list_available_download_options
- create_download_job
- get_download_job_status
- pause_download_job
- resume_download_job
- cancel_download_job
- retry_download_job
- list_download_history
- export_saved_revision

## Implementation status
Architecture specification only. Provider adapters, URL safety controls, queue workers, persistent storage, media conversion and production integrations remain to be implemented and tested.
