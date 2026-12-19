# WiFi Ecosystem CI

Canonical CI entry points validate all five WiFi packages: WiFi, Core, Engine, Config, and Provider.

- Python: `ci_wifi_ecosystem.py [all|wifi|core|engine|config|provider]`
- PHP: `ci_wifi_ecosystem.php [all|wifi|core|engine|config|provider]`
- The backend directory is canonical; repository-root Python/PHP files delegate to it.
- Python tests are pytest contract tests in each package's `test/py/` directory.
- PHP tests are contract tests in each package's `test/php/` directory.
- These checks validate repository scaffolds and contracts; they do not claim live WiFi hardware, network, or provider integration.
