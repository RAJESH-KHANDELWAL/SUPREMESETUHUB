# WiFi Ecosystem CI

Canonical CI entry points validate all five WiFi packages: WiFi, Core, Engine, Config, and Provider.

- Python: `ci_wifi_ecosystem.py [all|wifi|core|engine|config|provider]`
- PHP: `ci_wifi_ecosystem.php [all|wifi|core|engine|config|provider]`
- The backend directory is canonical; repository-root Python/PHP files delegate to it.
- Central regression suites follow the Google layout under `backend/test/global_ecosystem/global_test_ecosystem/test_wifi_ecosystem/`.
- Package-level contract tests remain in each ecosystem's `test/py/` and `test/php/` directories; central suites invoke those contracts.
- These checks validate repository scaffolds and contracts; they do not claim live WiFi hardware, network, or provider integration.
