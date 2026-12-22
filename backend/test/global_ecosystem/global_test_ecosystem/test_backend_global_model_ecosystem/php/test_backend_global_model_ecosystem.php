<?php
declare(strict_types=1);

/** Structural smoke test for MODEL ecosystem CI entry points. */
$root = getcwd();
foreach (['backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_model_ecosystem/ci_backend_global_model_ecosystem.py', 'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_model_ecosystem/ci_backend_global_model_ecosystem.php'] as $relative) {
    $path = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $relative);
    if (!is_file($path)) {
        fwrite(STDERR, "Missing CI entry point: {$relative}\n");
        exit(1);
    }
}
fwrite(STDOUT, "MODEL ecosystem structural test: OK\n");
