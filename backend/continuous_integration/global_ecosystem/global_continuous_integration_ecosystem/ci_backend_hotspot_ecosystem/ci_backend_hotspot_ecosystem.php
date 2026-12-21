<?php
declare(strict_types=1);
$root = dirname(__DIR__, 3);
$required = [
'hotspot/global_ecosystem/global_hotspot_ecosystem/backend_hotspot_ecosystem/README.md',
'hotspot/global_ecosystem/global_hotspot_ecosystem/backend_hotspot_ecosystem/manager.py',
'test/global_test_ecosystem/global_py_ecosystem/test_backend_hotspot_ecosystem.py',
'test/global_test_ecosystem/global_php_ecosystem/test_backend_hotspot_ecosystem.php'];
$missing = array_values(array_filter($required, static fn(string $p): bool => !is_file($root . '/' . $p)));
if ($missing !== []) { fwrite(STDERR, "Missing backend Hotspot files:\n" . implode("\n", $missing) . "\n"); exit(1); }
echo "Backend Hotspot CI: PASS\n";
