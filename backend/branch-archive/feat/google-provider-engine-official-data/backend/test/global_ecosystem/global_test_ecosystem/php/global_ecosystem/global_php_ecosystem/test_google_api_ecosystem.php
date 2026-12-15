<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 7);
$assessmentPath = $repoRoot . '/backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/google_cloud_api_assessment.php';
$assessment = require $assessmentPath;
if (!is_array($assessment)) {
    throw new RuntimeException('Google API assessment must return an array.');
}
if (($assessment['api_status'] ?? null) !== 'NOT_ASSESSED') {
    throw new RuntimeException('Unverified API status must remain NOT_ASSESSED.');
}
if (($assessment['live_connection_verified'] ?? null) !== false) {
    throw new RuntimeException('Assessment must not claim a live API connection.');
}
if (!filter_var($assessment['source_url'] ?? '', FILTER_VALIDATE_URL)) {
    throw new RuntimeException('Assessment source URL must be valid.');
}
echo "GOOGLE API PHP TESTS: PASS\\n";
