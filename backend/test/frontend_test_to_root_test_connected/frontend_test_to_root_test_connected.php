<?php
/** Filesystem architecture check: frontend test package to root test package. */
$repositoryRoot = realpath(dirname(__DIR__, 3));
if ($repositoryRoot === false) {
    throw new RuntimeException('Repository root could not be resolved.');
}
$sourceTest = $repositoryRoot . DIRECTORY_SEPARATOR . "frontend/test";
$targetTest = $repositoryRoot . DIRECTORY_SEPARATOR . "root/test";
foreach ([$sourceTest, $targetTest] as $directory) {
    if (!is_dir($directory)) {
        throw new RuntimeException('Missing test directory: ' . $directory);
    }
    if (!is_file($directory . DIRECTORY_SEPARATOR . '__init__.py')) {
        throw new RuntimeException('Missing test package marker: ' . $directory);
    }
}
echo "frontend test -> root test: OK" . PHP_EOL;
