<?php
declare(strict_types=1);
$target = dirname(__DIR__) . '/ci_backend_global_authentication_ecosystem/ci_backend_global_authentication_ecosystem.php';
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($target), $status);
exit($status);
