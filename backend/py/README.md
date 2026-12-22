# Backend Python namespace

This directory is the canonical namespace for new language-organized Python backend packages. Existing Python application modules remain in their current `backend/` locations until imports, deployment entry points, and workflow references can be migrated safely.

Google-specific Python adapters live under `global_ecosystem/global_py_ecosystem/google_py_ecosystem/`. They inspect optional SDK availability without loading credentials or making network calls.
