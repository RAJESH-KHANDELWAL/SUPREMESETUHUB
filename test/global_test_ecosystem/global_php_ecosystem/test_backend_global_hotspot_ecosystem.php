<?php
declare(strict_types=1);
$root = dirname(__DIR__, 3);
$base = $root . '/backend/hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem';
$required = [$base . '/README.md', $base . '/manager.py'];
$missing = array_values(array_filter($required, static fn(string $p): bool => !is_file($p)));
if ($missing !== []) { fwrite(STDERR, "Missing Backend Global Hotspot files:\n" . implode("\n", $missing) . "\n"); exit(1); }
$source = file_get_contents($base . '/manager.py');
if ($source === false || !str_contains($source, 'configuration_applied')) { fwrite(STDERR, "Read-only safety marker missing\n"); exit(1); }
echo "Repository Backend Global Hotspot tests: PASS\n";
