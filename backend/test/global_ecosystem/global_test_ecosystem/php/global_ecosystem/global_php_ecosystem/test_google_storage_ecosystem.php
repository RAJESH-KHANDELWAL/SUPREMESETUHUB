<?php
declare(strict_types=1);

/*
 * Storage has no native PHP implementation in this repository.
 * This PHP integration test invokes the canonical Python storage manager
 * and validates the cross-language boundary without claiming a PHP adapter.
 */
$root = dirname(__DIR__, 4);
$python = getenv('PYTHON') ?: 'python';
$code = <<<'PY'
from backend.storage.global_ecosystem.global_storage_ecosystem.manager import GlobalStorageEcosystemManager
manager = GlobalStorageEcosystemManager()
status = manager.status()
health = manager.health()
assert status["success"] is True
assert status["layer"] == "STORAGE"
assert status["ecosystem_id"] == "GLOBAL-STORAGE-ECOSYSTEM"
assert health["registry_available"] is True
assert health["provider_connections_verified"] is False
print("GOOGLE STORAGE PYTHON BRIDGE: PASS")
PY;

$descriptors = [
    0 => ['pipe', 'r'],
    1 => ['pipe', 'w'],
    2 => ['pipe', 'w'],
];
$process = proc_open([$python, '-c', $code], $descriptors, $pipes, $root);
if (!is_resource($process)) {
    throw new RuntimeException('Unable to start Python storage contract test.');
}
fclose($pipes[0]);
$output = stream_get_contents($pipes[1]);
$error = stream_get_contents($pipes[2]);
fclose($pipes[1]);
fclose($pipes[2]);
$exitCode = proc_close($process);
if ($exitCode !== 0) {
    throw new RuntimeException("Storage integration test failed: " . $error . $output);
}
echo "GOOGLE STORAGE PHP INTEGRATION TEST: PASS\n";
