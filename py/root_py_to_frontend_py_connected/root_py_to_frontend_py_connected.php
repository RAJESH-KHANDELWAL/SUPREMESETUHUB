<?php
declare(strict_types=1);
$root = dirname(__DIR__, 2);
$checks = [is_dir($root), is_dir($root . '/frontend')];
echo json_encode(['direction'=>'root_to_frontend','connected'=>!in_array(false,$checks,true)], JSON_PRETTY_PRINT) . PHP_EOL;
exit(in_array(false,$checks,true) ? 1 : 0);
