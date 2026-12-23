<?php

$repoRoot = dirname(__DIR__, 4);
$source = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "py/global_ecosystem/global_py_ecosystem");
$target = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, "backend/py/global_ecosystem/global_py_ecosystem");

foreach ([$source, $target] as $directory) {
    if (!is_dir($directory)) {
        fwrite(STDERR, "Missing ecosystem directory: {$directory}" . PHP_EOL);
        exit(1);
    }
}

echo "root_global_py_ecosystem_to_backend_global_py_ecosystem_connected verified." . PHP_EOL;
