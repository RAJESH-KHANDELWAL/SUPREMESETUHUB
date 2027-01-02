# Adobe offline tests

The root launchers delegate to `backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/`. Each suite keeps Python and PHP together in its own folder.
Python uses pytest. PHP runs each suite in an isolated process and returns a failure if any suite fails.

```sh
python test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/test_adobe_ecosystem.py
php test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/test_adobe_ecosystem.php
```

Append `core`, `api`, `engine`, `database`, `provider`, `storage`, `cloud`, `configuration`, `dns`, `integration`, `model`, `monitoring`, `server`, `master_governance_core`, `provider_governance_core` to select one suite.
For example, run `python test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/test_adobe_api_ecosystem/test_adobe_api_ecosystem.py` for API checks alone.
The database checks cover the scaffold. The account, network and storage checks are offline.
