<?php
/** Structural validator for the Root and Backend Infrastructure layers. */
declare(strict_types=1);
$file = __FILE__;
$dir = __DIR__;
$root = null;
while (true) {
    if (is_dir($dir . '/infrastructure') && is_dir($dir . '/backend/infrastructure')) { $root = $dir; break; }
    $parent = dirname($dir);
    if ($parent === $dir) break;
    $dir = $parent;
}
$layer = basename(dirname(__DIR__));
$checks = ['repository_root_found' => $root !== null];
if ($root !== null) {
    $checks += [
        'root_manager_py' => is_file($root . '/infrastructure/manager.py'),
        'root_manager_php' => is_file($root . '/infrastructure/manager.php'),
        'backend_manager_py' => is_file($root . '/backend/infrastructure/manager.py'),
        'backend_manager_php' => is_file($root . '/backend/infrastructure/manager.php'),
        'root_layer_exists' => is_dir($root . '/infrastructure/' . $layer),
        'backend_layer_exists' => is_dir($root . '/backend/infrastructure/' . $layer),
    ];
}
$ok = !in_array(false, $checks, true);
echo json_encode(['file' => basename($file), 'layer' => $layer, 'checks' => $checks, 'ok' => $ok], JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($ok ? 0 : 1);
