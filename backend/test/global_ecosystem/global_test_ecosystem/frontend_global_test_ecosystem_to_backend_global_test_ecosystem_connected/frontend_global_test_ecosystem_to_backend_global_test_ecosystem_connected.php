<?php

$repoRoot = dirname(__DIR__, 5);
$source = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "frontend/test/global_ecosystem/global_test_ecosystem");
$target = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/test/global_ecosystem/global_test_ecosystem");
$required = [$source, $target, $source . DIRECTORY_SEPARATOR . 'py', $source . DIRECTORY_SEPARATOR . 'php', $target . DIRECTORY_SEPARATOR . 'py', $target . DIRECTORY_SEPARATOR . 'php'];
foreach ($required as $directory) {
    if (!is_dir($directory)) { fwrite(STDERR, "Missing test ecosystem directory: {$directory}" . PHP_EOL); exit(1); }
}
echo "Frontend-to-backend global test ecosystem connection directories verified." . PHP_EOL;
