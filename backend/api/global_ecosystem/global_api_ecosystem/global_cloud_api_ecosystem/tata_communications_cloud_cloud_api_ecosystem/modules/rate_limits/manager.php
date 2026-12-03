<?php
/** rate_limits module metadata facade. */
declare(strict_types=1);
function tata_communications_cloud_api_rate_limits_metadata(): array { return json_decode((string) file_get_contents(__DIR__.'/module.json'), true, 512, JSON_THROW_ON_ERROR); }
