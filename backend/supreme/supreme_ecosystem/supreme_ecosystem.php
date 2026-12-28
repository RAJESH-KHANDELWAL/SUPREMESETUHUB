<?php
/** SUPREME ECOSYSTEM child module bootstrap. */
declare(strict_types=1);

if (!defined('ABSPATH')) { exit; }

require_once dirname(__DIR__, 2) . '/global_ecosystem/bada_business_ecosystem/links/platform_links.php';

if (!function_exists('supreme_ecosystem_get_bada_business_referrals')) {
    function supreme_ecosystem_get_bada_business_referrals(): array
    {
        return bada_business_list_platform_links();
    }
}
