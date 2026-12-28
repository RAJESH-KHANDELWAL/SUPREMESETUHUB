<?php
declare(strict_types=1);
require_once dirname(__DIR__, 5) . '/backend/php/global_ecosystem/global_php_ecosystem/php_backend_global_engine_ecosystem/php_backend_global_engine_ecosystem.php';
$m = PhpBackendGlobalEngineEcosystem::manifest();
foreach (['name'=>'php_backend_global_engine_ecosystem','layer'=>'global_engine','scope'=>'backend','language'=>'php','ready'=>true] as $key=>$expected) {
    if (($m[$key] ?? null) !== $expected) throw new RuntimeException('Manifest mismatch: '.$key);
}
if (!is_file($m['entry_file']) || !is_dir($m['directory'])) throw new RuntimeException('Invalid manifest paths');
echo "PASS: php_backend_global_engine_ecosystem manifest\n";
