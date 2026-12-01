<?php
declare(strict_types=1);

/** API-facing metadata facade; delegates provider-link ownership to CORE. */
require_once dirname(__DIR__, 5) . '/core/global_ecosystem/global_core_ecosystem/global_bada_business_core_ecosystem/community_49_gmail_basics/manager.php';

function global_bada_business_api_gmail_basics_get_course(): ?array {
    return global_bada_business_core_gmail_basics_get_course();
}

function global_bada_business_api_gmail_basics_status(): array {
    $course = global_bada_business_api_gmail_basics_get_course();
    return [
        'success' => $course !== null,
        'ecosystem_id' => 'GLOBAL_BADA_BUSINESS_API_ECOSYSTEM',
        'data_owner' => 'GLOBAL_BADA_BUSINESS_CORE_ECOSYSTEM',
        'course' => 'GMAIL BASICS',
        'course_id' => 49,
        'link_id' => 'community_49_gmail_basics',
        'url' => $course['url'] ?? null,
        'api_status' => 'NOT_VERIFIED',
        'api_calls_performed' => 0,
    ];
}
