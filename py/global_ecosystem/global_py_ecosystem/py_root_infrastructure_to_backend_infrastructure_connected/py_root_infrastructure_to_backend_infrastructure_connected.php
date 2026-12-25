<?php
declare(strict_types=1);
$root=dirname(__DIR__,5);
$checks=['from_directory'=>is_dir($root.'/backend/infrastructure'),'to_directory'=>is_dir($root.'/backend/infrastructure')];
$ok=!in_array(false,$checks,true);
echo json_encode(['direction'=>'backend_to_backend','checks'=>$checks,'connected'=>$ok],JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($ok?0:1);
