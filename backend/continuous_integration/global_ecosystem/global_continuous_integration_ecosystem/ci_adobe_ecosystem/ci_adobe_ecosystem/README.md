# Adobe Ecosystem — Backend Canonical CI

This directory contains the single execution authority for the implemented Adobe Ecosystem CI suites.

- `ci_adobe_ecosystem.py` runs the Adobe Python regression suite (`all`) or core suite (`core`).
- `ci_adobe_ecosystem.php` lints the implemented Adobe API PHP package and runs the central Adobe PHP contracts.
- Repository-level entry points delegate here; they must not run a second copy inside GitHub Actions.
- Category-specific Adobe CI definitions are maintained in the sibling `ci_adobe_*_ecosystem/` directories.

These checks validate local code and offline contracts. They do not prove live Adobe API access or account entitlements.
