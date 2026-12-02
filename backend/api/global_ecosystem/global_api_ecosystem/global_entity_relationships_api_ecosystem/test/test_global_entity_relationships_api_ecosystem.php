<?php
/** Executable PHP smoke test for GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM. */
declare(strict_types=1);

$root = dirname(__DIR__);
foreach (['category_loader.py', 'service.py', 'category_inventory.json'] as $file) {
    if (!is_file($root . '/' . $file)) {
        fwrite(STDERR, 'Missing API root file: ' . $file . PHP_EOL);
        exit(1);
    }
}
$inventory = json_decode((string) file_get_contents($root . '/category_inventory.json'), true);
if (!is_array($inventory) || !isset($inventory['categories']) || count($inventory['categories']) !== 36) {
    fwrite(STDERR, 'API category inventory must contain exactly 36 categories.' . PHP_EOL);
    exit(1);
}
$required = ['manager.py', 'manager.php', '__init__.py', 'README.md', 'model', 'schema', 'service', 'event', 'test'];
foreach ($inventory['categories'] as $item) {
    $relative = $item['directory'] ?? '';
    $dir = $root . '/' . $relative;
    if ($relative === '' || !is_dir($dir)) {
        fwrite(STDERR, 'Invalid or missing category directory: ' . $relative . PHP_EOL);
        exit(1);
    }
    foreach ($required as $entry) {
        $path = $dir . '/' . $entry;
        if (!file_exists($path)) {
            fwrite(STDERR, 'Missing ' . $entry . ' in ' . $relative . PHP_EOL);
            exit(1);
        }
    }
}
echo "API ecosystem PHP smoke test passed (36 categories and singular module folders)." . PHP_EOL;
