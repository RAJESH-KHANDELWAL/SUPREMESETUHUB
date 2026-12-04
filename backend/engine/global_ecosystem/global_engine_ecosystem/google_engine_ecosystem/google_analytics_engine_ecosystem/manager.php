<?php
/** Read-only official-scope manager. */
$d=json_decode(file_get_contents(__DIR__.'/catalog_scope.json'),true,512,JSON_THROW_ON_ERROR);
printf("%s: %s\\n",$d['product']['name'],$d['mapping_status']);
