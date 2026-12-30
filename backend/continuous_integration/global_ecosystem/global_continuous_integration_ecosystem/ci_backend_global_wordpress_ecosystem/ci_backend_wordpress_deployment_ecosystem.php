<?php
declare(strict_types=1);
$root = __DIR__;
while (!is_dir($root . '/.github')) {
    $parent = dirname($root);
    if ($parent === $root) { throw new RuntimeException('Repository root missing'); }
    $root = $parent;
}
foreach ([
    'backend/wordpress/global_ecosystem/global_wordpress_ecosystem/deployment/global_ecosystem/global_deployment_ecosystem/wordpress_deployment.php',
    'backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_wordpress_ecosystem/test_backend_wordpress_deployment_ecosystem.php'
] as $file) {
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($root . '/' . $file), $status);
    if ($status !== 0) { exit($status); }
}
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($root . '/backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_wordpress_ecosystem/test_backend_wordpress_deployment_ecosystem.php'), $status);
exit($status);
