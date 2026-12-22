<?php
declare(strict_types=1);
/** Read-only ENGINE metadata manager for Firebase Performance Monitoring. */
$catalogPath = __DIR__ . '/catalog_scope.json';
$data = json_decode(file_get_contents($catalogPath), true, 512, JSON_THROW_ON_ERROR);
printf("%s: %s\n", $data['product']['name'], $data['mapping_status']);
