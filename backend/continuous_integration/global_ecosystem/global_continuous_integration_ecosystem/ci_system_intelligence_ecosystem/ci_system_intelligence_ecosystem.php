<?php
declare(strict_types=1);

/** Read-only structural and mirror checks for the daily intelligence system. */
function system_intelligence_find_root(?string $start = null): string
{
    $current = realpath($start ?? __DIR__);
    if ($current === false) {
        throw new RuntimeException('Cannot resolve starting directory.');
    }
    while (true) {
        if (is_file($current . '/backend/system/SOP.md')) {
            return $current;
        }
        $parent = dirname($current);
        if ($parent === $current) {
            throw new RuntimeException('Repository root not found.');
        }
        $current = $parent;
    }
}

function system_intelligence_check(): array
{
    $root = system_intelligence_find_root();
    $required = [
        '.github/workflows/system-intelligence-daily.yml',
        'backend/.github/workflows/system-intelligence-daily.yml',
        '.github/workflow/global_ecosystem/global_workflow_ecosystem/workflow_system_intelligence_ecosystem/workflow_system_intelligence_ecosystem.yml',
        'backend/.github/workflow/global_ecosystem/global_workflow_ecosystem/workflow_system_intelligence_ecosystem/workflow_system_intelligence_ecosystem.yml',
        'workflow/global_ecosystem/global_workflow_ecosystem/workflow_system_intelligence_ecosystem/workflow_system_intelligence_ecosystem.yml',
        'backend/workflow/global_ecosystem/global_workflow_ecosystem/workflow_system_intelligence_ecosystem/workflow_system_intelligence_ecosystem.yml',
        'continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_system_intelligence_ecosystem/ci_system_intelligence_ecosystem.py',
        'continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_system_intelligence_ecosystem/ci_system_intelligence_ecosystem.php',
        'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_system_intelligence_ecosystem/ci_system_intelligence_ecosystem.py',
        'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_system_intelligence_ecosystem/ci_system_intelligence_ecosystem.php',
        'test/global_test_ecosystem/test_system_intelligence_ecosystem/py/test_daily_intelligence.py',
        'test/global_test_ecosystem/test_system_intelligence_ecosystem/php/test_daily_intelligence.php',
        'backend/test/global_test_ecosystem/test_system_intelligence_ecosystem/py/test_daily_intelligence.py',
        'backend/test/global_test_ecosystem/test_system_intelligence_ecosystem/php/test_daily_intelligence.php',
        'backend/system/SOP.md',
        'backend/system/MASTER_WORK_LIST.md',
        'backend/system/SYSTEM_WORK_CATALOG.md',
    ];
    $missing = [];
    foreach ($required as $relative) {
        if (!file_exists($root . '/' . $relative)) {
            $missing[] = $relative;
        }
    }
    $pairs = [
        ['continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_system_intelligence_ecosystem/ci_system_intelligence_ecosystem.py', 'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_system_intelligence_ecosystem/ci_system_intelligence_ecosystem.py'],
        ['continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_system_intelligence_ecosystem/ci_system_intelligence_ecosystem.php', 'backend/continuous_integration/global_continuous_integration_ecosystem/ci_system_intelligence_ecosystem/ci_system_intelligence_ecosystem.php'],
        ['.github/workflows/system-intelligence-daily.yml', 'backend/.github/workflows/system-intelligence-daily.yml'],
        ['.github/workflows/system-intelligence-daily.yml', '.github/workflow/global_ecosystem/global_workflow_ecosystem/workflow_system_intelligence_ecosystem/workflow_system_intelligence_ecosystem.yml'],
        ['.github/workflows/system-intelligence-daily.yml', 'backend/.github/workflow/global_ecosystem/global_workflow_ecosystem/workflow_system_intelligence_ecosystem/workflow_system_intelligence_ecosystem.yml'],
        ['.github/workflows/system-intelligence-daily.yml', 'workflow/global_ecosystem/global_workflow_ecosystem/workflow_system_intelligence_ecosystem/workflow_system_intelligence_ecosystem.yml'],
        ['.github/workflows/system-intelligence-daily.yml', 'backend/workflow/global_ecosystem/global_workflow_ecosystem/workflow_system_intelligence_ecosystem/workflow_system_intelligence_ecosystem.yml'],
    ];
    $mismatches = [];
    foreach ($pairs as [$left, $right]) {
        $a = $root . '/' . $left;
        $b = $root . '/' . $right;
        if (is_file($a) && is_file($b) && hash_file('sha256', $a) !== hash_file('sha256', $b)) {
            $mismatches[] = $left . ' != ' . $right;
        }
    }
    return ['root' => $root, 'missing' => $missing, 'mismatches' => $mismatches, 'php_version' => PHP_VERSION];
}

function system_intelligence_run(): int
{
    $result = system_intelligence_check();
    echo "SUPREMESETUHUB PHP structural checks\n";
    echo "PHP: " . $result['php_version'] . "\n";
    echo "Missing paths: " . count($result['missing']) . "\n";
    foreach ($result['missing'] as $path) {
        echo "MISSING: {$path}\n";
    }
    echo "Mirror mismatches: " . count($result['mismatches']) . "\n";
    foreach ($result['mismatches'] as $path) {
        echo "MISMATCH: {$path}\n";
    }
    return ($result['missing'] === [] && $result['mismatches'] === []) ? 0 : 1;
}

$script = realpath($_SERVER['SCRIPT_FILENAME'] ?? '');
if ($script !== false && $script === realpath(__FILE__)) {
    exit(system_intelligence_run());
}
