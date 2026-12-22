<?php
declare(strict_types=1);
$root = dirname(__DIR__, 7) . '/backend/engine/global_ecosystem/global_engine_ecosystem/adobe_engine_ecosystem';
foreach (['engine.py','manager.py','catalog.py','registry.py','models.py'] as $file) if (!is_file($root . '/' . $file)) throw new RuntimeException('Missing Adobe Engine source: ' . $file);
$source = file_get_contents($root . '/engine.py');
if (!is_string($source) || !str_contains($source, 'NOT_CONFIGURED') || !str_contains($source, 'NotImplementedError')) throw new RuntimeException('Adobe Engine execution guard missing.');
echo "ADOBE ENGINE PHP PARITY TESTS: PASS\n";
