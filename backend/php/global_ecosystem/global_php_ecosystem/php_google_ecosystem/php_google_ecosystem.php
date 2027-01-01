<?php
declare(strict_types=1);

// Return the local registry without loading clients or reading credentials.
$routes = (static function (): array {
    $scopes = [
        'api', 'cloud', 'configuration', 'core', 'database', 'dns', 'engine',
        'integration', 'model', 'monitoring', 'provider', 'server', 'storage',
        'master_governance_core', 'provider_governance_core',
    ];
    $result = [];
    foreach ($scopes as $scope) {
        $base = str_ends_with($scope, '_governance_core') ? __DIR__.'/php_google_core_ecosystem' : __DIR__;
        $package = "php_google_{$scope}_ecosystem";
        $route = require "$base/$package/$package.php";
        if (($route['scope'] ?? null) !== $scope) {
            throw new RuntimeException("Google package mismatch: $scope");
        }
        $result[$scope] = $route;
    }
    return $result;
})();
if (realpath($_SERVER['SCRIPT_FILENAME'] ?? '') === __FILE__) {
    echo json_encode($routes, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_THROW_ON_ERROR), PHP_EOL;
}
return $routes;
