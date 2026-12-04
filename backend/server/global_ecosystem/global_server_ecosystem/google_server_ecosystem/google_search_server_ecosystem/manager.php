<?php
/** Read-only manager for this product's official-source scope. */
$catalogPath = __DIR__ . '/catalog_scope.json';
$data = json_decode(file_get_contents($catalogPath), true, 512, JSON_THROW_ON_ERROR);
printf("%s: %s\\n", $data['product']['name'], $data['mapping_status']);
