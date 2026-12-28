<?php
declare(strict_types=1);
require_once dirname(__DIR__, 5) . '/backend/php/global_ecosystem/global_php_ecosystem/php_backend_engine_database_ecosystem/php_backend_engine_database_ecosystem.php';
$m = PhpBackendEngineDatabaseEcosystem::manifest();
foreach (['name'=>'php_backend_engine_database_ecosystem','layer'=>'engine_database','scope'=>'backend','language'=>'php','ready'=>true] as $key=>$expected) {
    if (($m[$key] ?? null) !== $expected) throw new RuntimeException('Manifest mismatch: '.$key);
}
if (!is_file($m['entry_file']) || !is_dir($m['directory'])) throw new RuntimeException('Invalid manifest paths');
echo "PASS: php_backend_engine_database_ecosystem manifest\n";
