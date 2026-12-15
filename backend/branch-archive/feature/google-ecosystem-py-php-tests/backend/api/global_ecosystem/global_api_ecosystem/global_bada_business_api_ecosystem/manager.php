<?php
declare(strict_types=1);

/** API manager delegates to CORE; it does not duplicate provider URLs. */
require_once dirname(__DIR__, 4) . '/core/global_ecosystem/global_core_ecosystem/global_bada_business_core_ecosystem/manager.php';

function bada_business_api_get_link_catalog(): array {
    $catalog = bada_business_core_get_link_catalog();
    $catalog['ecosystem_id'] = 'GLOBAL_BADA_BUSINESS_API_ECOSYSTEM';
    $catalog['data_owner'] = 'GLOBAL_BADA_BUSINESS_CORE_ECOSYSTEM';
    return $catalog;
}

function bada_business_api_get_link(string $linkId): ?array {
    return bada_business_core_get_link($linkId);
}
