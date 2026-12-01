<?php
declare(strict_types=1);

/**
 * Standalone PHP contract tests.
 * Run: php tests/test_atlassian_core_ecosystem.php
 */
require_once dirname(__DIR__) . '/manager.php';

function expectSame(mixed $expected, mixed $actual, string $message): void
{
    if ($expected !== $actual) {
        throw new RuntimeException($message . ' (expected ' . var_export($expected, true) . ', got ' . var_export($actual, true) . ')');
    }
}

function expectThrows(callable $callback, string $expectedMessagePart): void
{
    try {
        $callback();
    } catch (InvalidArgumentException $exception) {
        if (!str_contains($exception->getMessage(), $expectedMessagePart)) {
            throw new RuntimeException('Unexpected exception: ' . $exception->getMessage());
        }
        return;
    }
    throw new RuntimeException('Expected InvalidArgumentException containing: ' . $expectedMessagePart);
}

$valid = [
    'success' => true,
    'ecosystem_id' => 'ATLASSIAN-CORE-ECOSYSTEM',
    'status' => 'CATALOG_ONLY',
    'data' => ['offering_count' => 27],
    'errors' => [],
    'request_id' => 'test-001',
    'timestamp' => '2026-11-30T00:00:00Z',
];

$normalized = AtlassianCoreManager::normalizeResult($valid);
expectSame(true, $normalized['success'], 'success flag preserved');
expectSame('ATLASSIAN-CORE-ECOSYSTEM', $normalized['ecosystem_id'], 'ecosystem id preserved');
expectSame(27, $normalized['data']['offering_count'], 'data payload preserved');
expectSame([], $normalized['errors'], 'empty errors preserved');
expectSame(false, AtlassianCoreManager::isLiveConnectionVerified($valid), 'live connection defaults to unverified');

$live = $valid;
$live['live_connection_verified'] = true;
expectSame(true, AtlassianCoreManager::isLiveConnectionVerified($live), 'explicit live verification is recognized');

$json = AtlassianCoreManager::normalizeJson(json_encode($valid, JSON_THROW_ON_ERROR));
$decoded = json_decode($json, true, 512, JSON_THROW_ON_ERROR);
expectSame('ATLASSIAN-CORE-ECOSYSTEM', $decoded['ecosystem_id'], 'JSON facade round-trip works');

expectThrows(
    static fn () => AtlassianCoreManager::normalizeResult(['success' => true, 'status' => 'OK']),
    'ecosystem_id'
);
expectThrows(
    static fn () => AtlassianCoreManager::normalizeResult(['success' => 'yes', 'ecosystem_id' => 'ATLASSIAN', 'status' => 'OK']),
    'TYPE_INVALID'
);

echo "PASS: Atlassian Core PHP contract tests (7 assertions groups)\n";
