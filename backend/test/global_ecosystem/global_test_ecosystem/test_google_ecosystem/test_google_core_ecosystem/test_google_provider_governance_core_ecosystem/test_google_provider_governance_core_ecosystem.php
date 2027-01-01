<?php
declare(strict_types=1);

$check = require dirname(__DIR__, 2).'/test_google_ecosystem.php';
$check('provider_governance_core', 'backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/google_provider_governance_core_ecosystem/README.md', 'ci_google_provider_governance_core_ecosystem.yml');
