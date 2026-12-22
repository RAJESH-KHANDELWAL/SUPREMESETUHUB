<?php

$repoRoot = dirname(__DIR__, 5);
$source = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/test/global_ecosystem/global_test_ecosystem/global_php_ecosystem");
$target = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "frontend/test/global_ecosystem/global_test_ecosystem/global_php_ecosystem");

foreach ([$source, $target] as $directory) {
    if (!is_dir($directory)) {
        fwrite(STDERR, "Missing ecosystem directory: {$directory}" . PHP_EOL);
        exit(1);
    }
}

echo "backend_global_php_ecosystem_to_frontend_global_php_ecosystem_connected verified." . PHP_EOL;
