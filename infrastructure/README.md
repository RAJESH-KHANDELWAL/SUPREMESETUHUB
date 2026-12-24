# Repository Infrastructure

Root-level Infrastructure contains the six direct connection checks between the repository root, backend, and frontend layers.

## Direct connection layout

| Direction | Folder |
|---|---|
| Backend → Root | `backend_infrastructure_to_root_infrastructure_connected/` |
| Root → Backend | `root_infrastructure_to_backend_infrastructure_connected/` |
| Frontend → Root | `frontend_infrastructure_to_root_infrastructure_connected/` |
| Root → Frontend | `root_infrastructure_to_frontend_infrastructure_connected/` |
| Backend → Frontend | `backend_infrastructure_to_frontend_infrastructure_connected/` |
| Frontend → Backend | `frontend_infrastructure_to_backend_infrastructure_connected/` |

Each connection folder contains a same-named `.py` file and `.php` file.

## Managers

- `manager.py` — Python structural health check for all six connection folders and their 12 files.
- `manager.php` — PHP equivalent of the same structural health check.
- `__init__.py` — Python package marker.

Run from the repository root:

```bash
python infrastructure/manager.py
php infrastructure/manager.php
```

A manager reports `READY` only when all six folders and all twelve connection files exist. These checks validate structure; they do not establish a live network connection between services.

The existing `global_ecosystem/` directory is separate and is not modified by this direct-connection setup.
