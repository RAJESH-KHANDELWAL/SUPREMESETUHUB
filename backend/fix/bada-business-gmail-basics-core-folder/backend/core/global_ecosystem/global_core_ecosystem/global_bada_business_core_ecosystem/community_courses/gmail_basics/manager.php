<?php
declare(strict_types=1);

/** Read-only manager for the Bada Business GMAIL BASICS course link. */
function bada_business_gmail_basics_get_course(): ?array {
    $registryPath = dirname(__DIR__, 6) . '/global_ecosystem/global_bada_business_ecosystem/links/bada_business_link_registry.json';
    if (!is_file($registryPath)) {
        throw new RuntimeException('Bada Business link registry not found.');
    }
    $raw = file_get_contents($registryPath);
    if ($raw === false) {
        throw new RuntimeException('Unable to read Bada Business link registry.');
    }
    $registry = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
    foreach (($registry['groups'] ?? []) as $group) {
        foreach (($group['links'] ?? []) as $link) {
            if (($link['id'] ?? null) === 'community_49_gmail_basics') {
                return $link;
            }
        }
    }
    return null;
}

function bada_business_gmail_basics_status(): array {
    $course = bada_business_gmail_basics_get_course();
    return [
        'success' => $course !== null,
        'course' => 'GMAIL BASICS',
        'course_id' => 49,
        'link_id' => 'community_49_gmail_basics',
        'mode' => 'READ_ONLY_LINK_METADATA',
        'url' => $course['url'] ?? null,
        'content_downloaded' => false,
        'live_access_verified' => false,
    ];
}
