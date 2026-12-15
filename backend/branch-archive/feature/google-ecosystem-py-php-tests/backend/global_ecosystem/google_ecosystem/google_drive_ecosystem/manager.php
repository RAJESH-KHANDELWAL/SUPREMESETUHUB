<?php
/** Read-only manager for Google Drive; no live Google API calls. */
$scope=json_decode(file_get_contents(__DIR__.'/catalog_scope.json'),true);
if(!is_array($scope)){throw new RuntimeException('Invalid catalog_scope.json');}
echo json_encode(['ecosystem'=>'Google','product'=>$scope['product'],'status'=>'scaffolded','layers'=>$scope['layer_applicability']],JSON_PRETTY_PRINT).PHP_EOL;
