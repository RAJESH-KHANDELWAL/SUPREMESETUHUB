<?php
declare(strict_types=1);

return (static function (): array {
    $file = __DIR__ . '/google_cloud_core_ecosystem/documentation_reference.json';
    $catalog = json_decode(file_get_contents($file), true, 512, JSON_THROW_ON_ERROR);
    $catalog['count'] = count($catalog['products']);
    return $catalog;
})();
