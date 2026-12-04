<?php
/** Read-only status manager for Google DATABASE. */
$scope=json_decode(file_get_contents(__DIR__.'/catalog_scope.json'),true);
if(!is_array($scope)){throw new RuntimeException('Invalid catalog_scope.json');}
echo json_encode(['ecosystem'=>'Google','layer'=>$scope['layer'],'status'=>'architecture_scaffold'],JSON_PRETTY_PRINT).PHP_EOL;
