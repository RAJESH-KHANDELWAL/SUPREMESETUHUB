<?php
declare(strict_types=1);
/** Backend Foundation Ecosystem PHP test entry point. */
$baseTest = dirname(__DIR__, 2) . '/test_backend_foundation.php';
if (!is_file($baseTest)) {
    throw new RuntimeException('Backend Foundation base PHP test is missing.');
}
require_once $baseTest;
echo "BACKEND FOUNDATION ECOSYSTEM PHP TEST: PASS\n";
