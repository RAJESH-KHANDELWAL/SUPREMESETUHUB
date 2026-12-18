<?php
declare(strict_types=1);

/** Central Adobe PHP test entry point; delegates to the existing Core contract suite. */
$repositoryRoot = dirname(__DIR__, 6);
$coreTest = $repositoryRoot . '/backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/test_adobe_core_ecosystem.php';

if (!is_file($coreTest)) {
    fwrite(STDERR, "ADOBE PHP TEST: Core contract test is missing.\n");
    exit(2);
}

require $coreTest;
