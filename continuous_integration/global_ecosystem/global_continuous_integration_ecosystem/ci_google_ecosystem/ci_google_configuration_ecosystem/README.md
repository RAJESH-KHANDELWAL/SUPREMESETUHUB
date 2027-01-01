# Google Configuration Ecosystem CI

Root Python and PHP entry points delegate to the central Google CI runner using the configuration alias. The runner also accepts `config` for compatibility with repository-root commands. Both names select the same offline configuration tests.

```sh
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_configuration_ecosystem/ci_google_configuration_ecosystem.py
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_configuration_ecosystem/ci_google_configuration_ecosystem.php
```
