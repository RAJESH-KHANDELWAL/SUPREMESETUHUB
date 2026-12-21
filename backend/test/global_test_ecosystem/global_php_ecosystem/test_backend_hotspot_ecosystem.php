<?php
declare(strict_types=1);
$root = dirname(__DIR__, 3);
$base = $root . '/hotspot/global_ecosystem/global_hotspot_ecosystem/backend_hotspot_ecosystem';
$required = [$base . '/README.md', $base . '/manager.py'];
$missing = array_values(array_filter($required, static fn(string $p): bool => !is_file($root . '/' . $p)));
if ($missing !== []) { fwrite(STDERR, "Missing Backend Hotspot files:\n" . implode("\n", $missing) . "\n"); exit(1); }
echo "Backend Hotspot tests: PASS\n";
