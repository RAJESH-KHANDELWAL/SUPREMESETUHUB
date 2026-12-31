<?php
declare(strict_types=1);
$component = 'ip_address_management';
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) { fwrite(STDERR, "Repository root not found.\n"); exit(2); } $root = $parent; }
$target = $root . '/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/' . $component;
if (!is_dir($target) || !is_file($target . '/__init__.py')) { fwrite(STDERR, "Component directory or __init__.py missing: {$target}\n"); exit(1); }
$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($target, FilesystemIterator::SKIP_DOTS)); $files = [];
foreach ($iterator as $file) { if ($file->isFile() && strtolower($file->getExtension()) === 'php') $files[] = $file->getPathname(); }
if (!$files || !is_file($target . '/global_ecosystem/global_ip_address_management_ecosystem/manager.php')) {
    fwrite(STDERR, "IP address management PHP manager missing.\n");
    exit(1);
}
sort($files, SORT_STRING);
foreach ($files as $file) { exec(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $output, $status); if ($status !== 0) { fwrite(STDERR, "PHP syntax error: {$file}\n" . implode("\n", $output) . "\n"); exit($status); } $output = []; }
echo "PASS: {$component} infrastructure structure and PHP syntax.\n";
