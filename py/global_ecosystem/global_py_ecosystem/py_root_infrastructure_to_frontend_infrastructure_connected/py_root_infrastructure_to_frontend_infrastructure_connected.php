<?php
declare(strict_types=1);
$root=dirname(__DIR__,3);
$checks=['from_directory'=>is_dir($root.'/frontend/infrastructure'),'to_directory'=>is_dir($root.'/frontend/infrastructure')];
$ok=!in_array(false,$checks,true);
echo json_encode(['direction'=>'frontend_to_frontend','checks'=>$checks,'connected'=>$ok],JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($ok?0:1);
