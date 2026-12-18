# Adobe Ecosystem PHP Tests

The central PHP suite runs one matching PHP contract test for each implemented Adobe layer.

Run from the repository root:

```bash
php backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_ecosystem.php
```

Layer coverage: Core, API, Database, Engine, and Storage. Database and Engine PHP checks verify source/contract parity only; they do not claim a PHP runtime integration where none exists.
