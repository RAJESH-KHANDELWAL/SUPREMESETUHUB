<?php
declare(strict_types=1);

$check = static function (string $scope, string $source, string $target): void {
    $layer = dirname(__DIR__, 4);
    $root = basename($layer) === 'backend' ? dirname($layer) : $layer;
    $routes = require $layer.'/php/global_ecosystem/global_php_ecosystem/php_google_ecosystem/php_google_ecosystem.php';
    $route = $routes[$scope] ?? [];
    if (count($routes) !== 15 || ($route['source'] ?? '') !== $source
        || !str_ends_with($route['check'] ?? '', '/'.$target)
        || $route['workflow'] !== ".github/workflows/workflow_google_{$scope}_ecosystem.yml") {
        throw new RuntimeException("Invalid PHP Google route: $scope");
    }
    foreach (['source', 'check', 'workflow'] as $field) {
        $path = realpath($root.'/'.$route[$field]);
        if (!$path || !str_starts_with($path, $root.DIRECTORY_SEPARATOR) || !is_file($path) || !filesize($path)) {
            throw new RuntimeException("Missing Google $scope $field");
        }
    }
};
if (realpath($_SERVER['SCRIPT_FILENAME'] ?? '') === __FILE__) {
    $files = array_merge(glob(__DIR__.'/test_google_*_ecosystem/test_google_*.php') ?: [],
        glob(__DIR__.'/test_google_core_ecosystem/test_google_*_governance_core_ecosystem/test_google_*.php') ?: []);
    if (count($files) !== 15) {
        throw new RuntimeException('Expected 13 suites and two Core governance tests');
    }
    foreach ($files as $file) {
        $process = proc_open([PHP_BINARY, $file], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, __DIR__);
        if (!is_resource($process) || proc_close($process) !== 0) {
            throw new RuntimeException("Google PHP route test failed: $file");
        }
    }
    echo "Google PHP registry and all 15 routes passed", PHP_EOL;
}
return $check;
