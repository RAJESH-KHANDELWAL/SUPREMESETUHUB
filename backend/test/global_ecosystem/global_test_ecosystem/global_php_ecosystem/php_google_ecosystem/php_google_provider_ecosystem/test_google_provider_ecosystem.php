<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 9);
$manifestPath = $repoRoot . '/backend/global_ecosystem/google_ecosystem/provider_manifest.json';
$manifest = json_decode((string) file_get_contents($manifestPath), true, 512, JSON_THROW_ON_ERROR);

if (($manifest['provider']['id'] ?? null) !== 'google') {
    throw new RuntimeException('Provider manifest must identify Google.');
}
if (($manifest['provider']['canonical_root'] ?? null) !== 'backend/global_ecosystem/google_ecosystem') {
    throw new RuntimeException('Provider canonical root is invalid.');
}
if (($manifest['architecture']['status'] ?? null) !== 'REPOSITORY_DEFINED_NOT_GOOGLE_PUBLISHED') {
    throw new RuntimeException('Architecture publication status must remain explicit.');
}

require_once $repoRoot . '/backend/global_ecosystem/google_ecosystem/manager.php';
$manager = new GoogleEcosystemManager();
$status = $manager->status();
if (($status['provider'] ?? null) !== 'Google' || ($status['live_google_api_discovery_fetched'] ?? true) !== false) {
    throw new RuntimeException('Google provider manager status is invalid or overclaims live discovery.');
}
echo "GOOGLE PROVIDER PHP TESTS: PASS\n";
