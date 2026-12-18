<?php
declare(strict_types=1);

/** Adobe Core PHP contract test in the central Adobe test tree. */
$repositoryRoot = dirname(__DIR__, 7);
$coreTest = $repositoryRoot . '/backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/test_adobe_core_ecosystem.php';

if (!is_file($coreTest)) {
    fwrite(STDERR, "ADOBE CORE PHP TEST: source contract test is missing.\n");
    exit(2);
}

require $coreTest;
