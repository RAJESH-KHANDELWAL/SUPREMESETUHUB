# Adobe ecosystem

`catalog.py` lists 32 product families and shared capability domains. Ten packages expose local capability descriptors.
The product keys stay stable. A descriptor such as `photoshop` lives in `adobe_photoshop_ecosystem/service.py`, while `adobe_express` lives in `adobe_express_ecosystem/service.py`.

`model.py` and `registry.py` define and store metadata. `validators.py` checks workflow input.
For verified source metadata see `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/adobe_official_data_sources.json`.
OAuth and client contracts belong in `backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/`. The catalog makes no network request.

Run `python test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/test_adobe_ecosystem.py core` for the descriptor and Core checks.
