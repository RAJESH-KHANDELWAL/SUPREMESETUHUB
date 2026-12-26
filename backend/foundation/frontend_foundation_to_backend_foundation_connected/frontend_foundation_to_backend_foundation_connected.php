<?php
/** Frontend Foundation to Backend Foundation connection check (php). */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory."/backend/foundation/manager.py") && is_file($directory."/frontend/foundation/manager.py")) {
        $root = $directory;
        break;
    }
    $directory = dirname($directory);
}
if ($root === null) {
    fwrite(STDERR, "Repository root with Backend and Frontend Foundation managers was not found.".PHP_EOL);
    exit(1);
}
$checks = [
    "frontend_foundation_manager_python" => is_file($root."/frontend/foundation/manager.py"),
    "frontend_foundation_manager_php" => is_file($root."/frontend/foundation/manager.php"),
    "backend_foundation_manager_python" => is_file($root."/backend/foundation/manager.py"),
    "backend_foundation_manager_php" => is_file($root."/backend/foundation/manager.php"),
    "frontend_php_category" => is_dir($root."/frontend/php"),
    "backend_php_category" => is_dir($root."/backend/php"),
];
$healthy = !in_array(false, $checks, true);
$report = ["name"=>"FRONTEND_FOUNDATION_TO_BACKEND_FOUNDATION_CONNECTED","area"=>"php","direction"=>"frontend_to_backend","checks"=>$checks,"connected"=>$healthy];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy ? 0 : 1);
