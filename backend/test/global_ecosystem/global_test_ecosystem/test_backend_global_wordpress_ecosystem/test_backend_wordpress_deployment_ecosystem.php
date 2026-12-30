<?php
declare(strict_types=1);
$root = __DIR__;
while (!is_dir($root . '/.github')) {
    $parent = dirname($root);
    if ($parent === $root) { throw new RuntimeException('Repository root missing'); }
    $root = $parent;
}
require_once $root . '/backend/wordpress/global_ecosystem/global_wordpress_ecosystem/deployment/global_ecosystem/global_deployment_ecosystem/wordpress_deployment.php';
$result = supreme_wordpress_deployment_validate($root);
if ($result['ready'] !== true || count($result['entries']) !== 2 || $result['remote_deployment'] !== false) {
    throw new RuntimeException('Mirror entry validation failed');
}
try {
    supreme_wordpress_deployment_validate($root . '/nonexistent-mirror-test');
    throw new LogicException('Missing mirror was accepted');
} catch (RuntimeException $expected) {
    if ($expected->getMessage() !== 'Mirror root does not exist') { throw $expected; }
}
echo "WordPress deployment validation passed\n";
