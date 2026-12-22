<?php

$directory = __DIR__;
$repoRoot = null;
while ($directory !== dirname($directory)) {
    if (is_dir($directory . DIRECTORY_SEPARATOR . 'test') && is_dir($directory . DIRECTORY_SEPARATOR . 'backend') && is_dir($directory . DIRECTORY_SEPARATOR . 'frontend')) {
        $repoRoot = $directory;
        break;
    }
    $directory = dirname($directory);
}
if ($repoRoot === null) {
    fwrite(STDERR, "Could not locate repository root." . PHP_EOL);
    exit(1);
}
$source = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "frontend/test/global_ecosystem/global_test_ecosystem");
$target = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/test/global_ecosystem/global_test_ecosystem");
foreach ([$source, $target, $source . DIRECTORY_SEPARATOR . 'php', $target . DIRECTORY_SEPARATOR . 'php'] as $path) {
    if (!is_dir($path)) {
        fwrite(STDERR, "Missing PHP test directory: " . $path . PHP_EOL);
        exit(1);
    }
}
echo "PHP test connection directories verified." . PHP_EOL;
