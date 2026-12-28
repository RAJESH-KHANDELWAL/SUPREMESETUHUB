<?php
declare(strict_types=1);
if ($argc !== 2) {
    throw new InvalidArgumentException('Expected one infrastructure domain');
}
require dirname(__DIR__, 5) . '/backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_infrastructure_ecosystem/test_backend_global_infrastructure_domain.php';
