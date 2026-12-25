<?php
declare(strict_types=1);
$root = dirname(__DIR__, 2);
$checks = [is_dir($root . '/frontend'), is_dir($root . '/py')];
echo json_encode(['direction'=>'frontend_to_root','connected'=>!in_array(false,$checks,true)], JSON_PRETTY_PRINT) . PHP_EOL;
exit(in_array(false,$checks,true) ? 1 : 0);
