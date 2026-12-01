<?php
declare(strict_types=1);

/** Product-level Bada Business CORE manager; catalogue metadata only. */
require_once dirname(__DIR__) . '/manager.php';

final class BadaBusinessProductCoreManager
{
    public static function getProduct(): array
    {
        return [
            'provider' => 'bada_business',
            'product_id' => 'bada_business',
            'product_name' => 'Bada Business',
            'category' => 'BUSINESS_EDUCATION_AND_COACHING',
            'core_folder' => 'bada_business_core_ecosystem',
            'api_folder' => 'bada_business_api_ecosystem',
            'registration_status' => 'CATALOG_REGISTERED',
            'live_connection_verified' => false,
        ];
    }

    public static function status(): array
    {
        $catalog = bada_business_core_get_link_catalog();
        return ['success' => true, 'link_count' => $catalog['link_count'] ?? 0,
            'catalog_status' => $catalog['status'] ?? null] + self::getProduct();
    }

    public static function capabilities(): array
    {
        return [
            'success' => true,
            'product_id' => 'bada_business',
            'declared' => ['read_link_catalog'],
            'note' => 'Catalogue capabilities only; no authenticated provider operations are implemented.',
        ];
    }
}
