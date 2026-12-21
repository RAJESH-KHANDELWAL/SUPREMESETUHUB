<?php
declare(strict_types=1);
$root = dirname(__DIR__, 4);
$ci = $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_wifi_ecosystem';
$workflow = $root . '/backend/workflow/global_ecosystem/global_workflow_ecosystem/workflow_wifi_ecosystem/workflow_backend_wifi_ecosystem.yml';
$required = [$ci . '/README.md', $ci . '/ci_backend_wifi_ecosystem.py', $ci . '/ci_backend_wifi_ecosystem.php', $workflow];
$missing = array_values(array_filter($required, static fn(string $p): bool => !is_file($p)));
if ($missing !== []) { fwrite(STDERR, "Missing backend WiFi CI files:\n" . implode("\n", $missing) . "\n"); exit(1); }
echo "Backend WiFi CI layout: PASS\n";
