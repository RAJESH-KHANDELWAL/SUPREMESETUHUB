<?php
declare(strict_types=1);
$root = dirname(__DIR__, 7);
$component = 'operating_system';
$base = $root . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/' . $component;
$leaf = $base . '/global_ecosystem/global_operating_system_ecosystem';
$required = [$base . '/__init__.py', $base . '/manager.py', $leaf . '/__init__.py', $leaf . '/manager.py', $leaf . '/manager.php', $leaf . '/README.md'];
foreach ($required as $path) { if (!is_file($path)) { fwrite(STDERR, "FAIL: Missing {$path}\\n"); exit(1); } }
$source = file_get_contents($leaf . '/manager.py');
if ($source === false || strpos($source, 'def get_manager') === false) { fwrite(STDERR, "FAIL: Global manager factory missing\\n"); exit(1); }
echo "PASS: Global OPERATING_SYSTEM Foundation integration structure.\\n";
