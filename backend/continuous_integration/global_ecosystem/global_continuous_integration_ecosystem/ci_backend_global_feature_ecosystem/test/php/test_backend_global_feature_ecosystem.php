<?php
$root = null;
foreach ([__DIR__, dirname(__DIR__), dirname(__DIR__, 2), dirname(__DIR__, 3), dirname(__DIR__, 4), dirname(__DIR__, 5), dirname(__DIR__, 6), dirname(__DIR__, 7), dirname(__DIR__, 8)] as $candidate) {
    if (is_dir($candidate . '/backend/global_ecosystem/global_feature_ecosystem')) {
        $root = $candidate;
        break;
    }
}
if ($root === null) {
    fwrite(STDERR, "Repository root not found\n");
    exit(1);
}
$module = $root . '/backend/global_ecosystem/global_feature_ecosystem';
foreach (['README.md', '__init__.py', 'models.py', 'registry.py', 'service.py'] as $file) {
    if (!is_file($module . '/' . $file)) {
        fwrite(STDERR, "Missing feature module file: {$file}\n");
        exit(1);
    }
}
echo "Backend Global Feature Ecosystem contract passed\n";
