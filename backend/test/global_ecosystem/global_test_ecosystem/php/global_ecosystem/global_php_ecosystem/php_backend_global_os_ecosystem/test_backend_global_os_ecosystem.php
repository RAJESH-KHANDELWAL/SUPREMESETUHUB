<?php
declare(strict_types=1);
$slug = basename(__DIR__);
$component = substr($slug, strlen('php_backend_global_'), -strlen('_ecosystem'));
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) { fwrite(STDERR, "Repository root not found.\\n"); exit(2); } $root = $parent; }
$target = $root . '/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/' . $component;
if (!is_dir($target) || !is_file($target . '/__init__.py')) { fwrite(STDERR, "Component directory or __init__.py missing: {$target}\\n"); exit(1); }
$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($target, FilesystemIterator::SKIP_DOTS)); $files = [];
foreach ($iterator as $file) { if ($file->isFile() && strtolower($file->getExtension()) === 'php') $files[] = $file->getPathname(); }
sort($files, SORT_STRING);
foreach ($files as $file) { exec(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $output, $status); if ($status !== 0) { fwrite(STDERR, "PHP syntax error: {$file}\\n" . implode("\\n", $output) . "\\n"); exit($status); } $output = []; }
if ($component === 'os') {
    $managerFile = $target . '/global_ecosystem/global_os_ecosystem/manager.php';
    if (!is_file($managerFile)) { fwrite(STDERR, "Global OS PHP manager missing.\\n"); exit(1); }
    require_once $managerFile;
    $health = (new GlobalOSEcosystemManager())->health();
    if (($health['healthy'] ?? false) !== true) { fwrite(STDERR, "Global OS ecosystem health contract failed.\\n"); exit(1); }
    if (($health['host_probing_enabled'] ?? true) !== false || ($health['provider_operations_enabled'] ?? true) !== false) { fwrite(STDERR, "OS runtime/provider operations must remain disabled.\\n"); exit(1); }
}
echo "PASS: {$component} infrastructure structure, PHP syntax, and applicable health contract.\\n";
