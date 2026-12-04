# Google OS Ecosystem

A source-attributed research inventory of Google operating systems and closely related device platforms.

## Scope and evidence rules

- This is a repository-maintained research catalogue, **not** a Google-published master taxonomy.
- Google-owned first-party documentation is the primary evidence. Each record in `catalog.json` carries official source URLs and a source-confidence note.
- Distinguish a full operating system from an app experience, device form factor, product brand, or developer platform.
- Do not infer country availability, launch dates, support status, OEM adoption, or release numbers when an official source does not state them. Use `unknown` / `not_stated`.
- Record the date the catalogue was reviewed separately from product release dates.
- No live Google API fetch, device discovery, telemetry, or external persistence is performed by this package.

## Current inventory boundaries

| Classification | Included item | Treatment |
|---|---|---|
| Operating system / platform | Android | Core mobile platform; AOSP and Google Android compatibility are distinct |
| Operating system | ChromeOS | Google-built Chromebook operating system |
| Operating system | Wear OS | Wearable operating system |
| Operating system / embedded platform | Android Automotive OS (AAOS) | Android-based OS built into vehicles |
| Device OS platform | Android TV OS | TV device platform; distinguish Google TV experience |
| OS research project | Fuchsia | Google-created open-source OS project; not asserted to be a mass-market Google consumer OS |
| Adjacent projection experience | Android Auto | Not a car OS; projects a phone-powered experience to compatible displays |
| TV product experience | Google TV | Experience/brand running on Android TV OS devices, not a separate OS in this inventory |

## Research dimensions

Each product should be researched across: identity, purpose, user groups, device scope, architecture, kernel/base, release history, update and support lifecycle, security, privacy, accessibility, developer interfaces, compatibility, OEM relationships, distribution, regional availability, India-specific availability, languages/localization, policy/compliance, and official source provenance.

Unknown facts remain unknown until an official source establishes them.

## Files

- `catalog.json`: structured inventory and source URLs.
- `manager.py`: read-only catalogue access and validation helpers.
- `test.py`: standard-library unit tests.
- `official_sources/`: authoritative source register.
- `operating_systems/`: OS-level classification notes.
- `device_platforms/`: device-specific Android platform notes.
- `adjacent_experiences/`: related experiences that are not operating systems.
- `research/`: methodology and known evidence gaps.

## Run tests

From this directory:

```bash
python -m unittest -v test.py
```
