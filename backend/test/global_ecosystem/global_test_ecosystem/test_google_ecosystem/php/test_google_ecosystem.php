<?php
declare(strict_types=1);

/** Offline Python/PHP contract parity tests for the Google Ecosystem. */
$root = dirname(__DIR__, 6);
$managerPath = $root . '/backend/global_ecosystem/google_ecosystem/manager.php';
$clientPath = $root . '/backend/global_ecosystem/google_ecosystem/google_ecosystem.php';
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');

function check(bool $condition, string $message): void
{
    if (!$condition) {
        throw new RuntimeException($message);
    }
}

function runCommand(array $command, string $cwd): string
{
    $pipes = [];
    $process = proc_open($command, [0 => ['pipe', 'r'], 1 => ['pipe', 'w'], 2 => ['pipe', 'w']], $pipes, $cwd);
    if (!is_resource($process)) {
        throw new RuntimeException('Unable to start test command: ' . implode(' ', $command));
    }
    fclose($pipes[0]);
    $stdout = stream_get_contents($pipes[1]);
    $stderr = stream_get_contents($pipes[2]);
    fclose($pipes[1]);
    fclose($pipes[2]);
    $status = proc_close($process);
    if ($status !== 0) {
        throw new RuntimeException('Test command failed (' . $status . '): ' . implode(' ', $command) . "\n" . $stderr);
    }
    return trim($stdout);
}

/** Recursively sort associative maps while preserving list order. */
function canonicalize(mixed $value): mixed
{
    if (!is_array($value)) {
        return $value;
    }
    if (!array_is_list($value)) {
        ksort($value);
    }
    foreach ($value as $key => $item) {
        $value[$key] = canonicalize($item);
    }
    return $value;
}

check(is_file($managerPath), 'Google ecosystem PHP manager must exist.');
check(is_file($clientPath), 'Google ecosystem PHP client must exist.');
require_once $managerPath;
require_once $clientPath;

$manager = new GoogleEcosystemManager();
$status = $manager->status();
$coverageCode = 'import json; from backend.global_ecosystem.google_ecosystem.manager import get_manager; print(json.dumps(get_manager().layer_coverage()))';
$coverage = json_decode(runCommand([$python, '-c', $coverageCode], $root), true, 512, JSON_THROW_ON_ERROR);
check($manager->layerCoverage() === $coverage, 'Google layer coverage must match between Python and PHP.');
$pythonCode = 'import json; from backend.global_ecosystem.google_ecosystem.manager import get_manager; print(json.dumps(get_manager().status()))';
$pythonStatus = json_decode(runCommand([$python, '-c', $pythonCode], $root), true);
check(is_array($pythonStatus), 'Python root manager must return JSON status.');
check(array_keys($status) === array_keys($pythonStatus), 'Root Python/PHP manager status fields must match.');
foreach (['success', 'provider', 'ecosystem', 'root_path', 'existing_product_namespace_count', 'official_source_count', 'official_global_total', 'official_source_sync_available', 'official_source_sync_module', 'live_google_api_discovery_fetched', 'live_google_product_catalog_fetched'] as $key) {
    check(($status[$key] ?? null) === ($pythonStatus[$key] ?? null), 'Root Python/PHP manager mismatch for ' . $key . '.');
}
$pythonSourceIds = array_column($pythonStatus['catalogs'] ?? [], 'source_id');
$phpSourceIds = array_column($status['catalogs'] ?? [], 'source_id');
check($phpSourceIds === $pythonSourceIds, 'Root Python/PHP manager official source IDs must match.');
$allNamespaces = glob($root . '/backend/global_ecosystem/google_ecosystem/google_*_ecosystem', GLOB_ONLYDIR) ?: [];
$layerNames = [
    'google_core_ecosystem',
    'google_api_ecosystem',
    'google_engine_ecosystem',
    'google_storage_ecosystem',
    'google_server_ecosystem',
    'google_database_ecosystem',
    'google_cloud_ecosystem',
];
$governanceNames = ['google_master_governance_ecosystem', 'google_provider_governance_ecosystem'];
check($status['technical_layer_count'] === count($layerNames), 'Layer count mismatch.');
check($status['governance_ecosystem_count'] === count($governanceNames), 'Governance count mismatch.');
check(canonicalize($status['governance']) === canonicalize($pythonStatus['governance']), 'Governance metadata mismatch.');
$products = array_diff(array_map('basename', $allNamespaces), $layerNames, $governanceNames);
check($status['existing_product_namespace_count'] === count($products), 'Product count must exclude layers and governance.');
foreach ($products as $slug) {
    $scope = $manager->productScope($slug);
    check($scope['slug'] === $slug && !empty($scope['official_sources']['reference_url']), 'Invalid reference for ' . $slug);
}
try {
    $manager->productScope('../');
    throw new RuntimeException('Unexpected product namespace accepted');
} catch (InvalidArgumentException $expected) {
    // Only registered product names are accepted.
}
foreach ($layerNames as $name) {
    $directory = $root . '/backend/global_ecosystem/google_ecosystem/' . $name;
    $pythonStatus = json_decode(runCommand([$python, $directory . '/manager.py'], $root), true);
    $phpStatus = json_decode(runCommand([PHP_BINARY, $directory . '/manager.php'], $root), true);
    check(is_array($pythonStatus), $name . ' Python manager must return JSON.');
    check(is_array($phpStatus), $name . ' PHP manager must return JSON.');
    check(canonicalize($phpStatus) === canonicalize($pythonStatus), $name . ' Python/PHP manager status contracts must match.');
}

$rejectedInsecureUrl = false;
try {
    new GoogleEcosystemClient('http://localhost', 'test-token');
} catch (RuntimeException $exception) {
    $rejectedInsecureUrl = str_contains($exception->getMessage(), 'HTTPS');
}
check($rejectedInsecureUrl, 'Google API client must reject non-HTTPS base URLs.');

$rejectedInvalidProductId = false;
try {
    $client = new GoogleEcosystemClient('https://example.test', 'test-token');
    $client->product('../invalid');
} catch (InvalidArgumentException $exception) {
    $rejectedInvalidProductId = true;
}
check($rejectedInvalidProductId, 'Google API client must reject path traversal in product IDs.');

echo "GOOGLE ECOSYSTEM PHP/PYTHON CONTRACT TESTS: PASS\n";
