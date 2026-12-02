<?php
/** Executable PHP smoke test for GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM. */
declare(strict_types=1);

$root = dirname(__DIR__);
$required = ['category_loader.py', 'service.py', 'schema.py', 'manager.py'];
$missing = [];
foreach ($required as $file) {
    if (!is_file($root . '/' . $file)) {
        $missing[] = $file;
    }
}
if ($missing !== []) {
    fwrite(STDERR, 'Missing API ecosystem files: ' . implode(', ', $missing) . PHP_EOL);
    exit(1);
}
$categoryDirs = [];
foreach (new DirectoryIterator($root) as $entry) {
    if ($entry->isDot() || !$entry->isDir() || $entry->getFilename() === 'test') {
        continue;
    }
    if (is_file($entry->getPathname() . '/manager.py')
        && is_file($entry->getPathname() . '/manager.php')
        && is_file($entry->getPathname() . '/README.md')) {
        $categoryDirs[] = $entry->getPathname();
    }
}
if (count($categoryDirs) !== 36) {
    fwrite(STDERR, 'Expected 36 API category packages; found ' . count($categoryDirs) . PHP_EOL);
    exit(1);
}
echo "API ecosystem PHP smoke test passed (36 categories)." . PHP_EOL;
