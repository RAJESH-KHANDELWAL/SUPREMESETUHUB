<?php
declare(strict_types=1);

require_once __DIR__ . '/../../manager.php';

$catalog = global_hotspot_core_ecosystem_catalog();

assert($catalog['ecosystem_id'] === 'core.global_hotspot');
assert($catalog['name'] === 'Global Hotspot Core Ecosystem');
assert($catalog['live_integration_verified'] === false);
assert(in_array('lifecycle', $catalog['capabilities'], true));
