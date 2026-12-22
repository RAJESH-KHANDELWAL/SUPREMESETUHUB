<?php
/** Filesystem architecture check: backend test package to frontend test package. */
$repositoryRoot = realpath(dirname(__DIR__, 2));
if ($repositoryRoot === false) {
    throw new RuntimeException('Repository root could not be resolved.');
}
$sourceTest = $repositoryRoot . DIRECTORY_SEPARATOR . "backend/test";
$targetTest = $repositoryRoot . DIRECTORY_SEPARATOR . "frontend/test";
foreach ([$sourceTest, $targetTest] as $directory) {
    if (!is_dir($directory)) {
        throw new RuntimeException('Missing test directory: ' . $directory);
    }
    if (!is_file($directory . DIRECTORY_SEPARATOR . '__init__.py')) {
        throw new RuntimeException('Missing test package marker: ' . $directory);
    }
}
echo "backend test -> frontend test: OK" . PHP_EOL;
