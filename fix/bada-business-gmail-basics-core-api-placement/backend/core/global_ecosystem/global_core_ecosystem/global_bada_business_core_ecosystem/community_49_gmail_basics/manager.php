<?php
declare(strict_types=1);

/** CORE read-only manager for Bada Business Community GMAIL BASICS. */
require_once dirname(__DIR__) . '/manager.php';

function global_bada_business_core_gmail_basics_get_course(): ?array {
    return bada_business_core_get_link('community_49_gmail_basics');
}

function global_bada_business_core_gmail_basics_status(): array {
    $course = global_bada_business_core_gmail_basics_get_course();
    return [
        'success' => $course !== null,
        'ecosystem_id' => 'GLOBAL_BADA_BUSINESS_CORE_ECOSYSTEM',
        'course' => 'GMAIL BASICS',
        'course_id' => 49,
        'link_id' => 'community_49_gmail_basics',
        'url' => $course['url'] ?? null,
        'mode' => 'READ_ONLY_LINK_METADATA',
        'content_downloaded' => false,
        'live_access_verified' => false,
    ];
}
