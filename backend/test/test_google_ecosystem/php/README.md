# Google Ecosystem PHP Tests

Run the standalone PHP contract checks from the repository root:

```bash
php backend/test/test_google_ecosystem/php/test_google_ecosystem.php
php backend/test/test_google_ecosystem/php/test_google_ecosystem_category_parity.php
php -l backend/global_ecosystem/google_ecosystem/manager.php
```

These tests are offline and do not require Google credentials or network access.

The category parity check validates all 13 Google CI categories and confirms that each category has matching Python and PHP entry points in both the repository-level and backend canonical CI trees.
