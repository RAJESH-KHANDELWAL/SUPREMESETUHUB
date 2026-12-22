<?php
declare(strict_types=1);
/** Dedicated CORE metadata manager for Bada Business community course 63. */
final class BadaBusinessCoreCourseCommunity63HowToStartAStartupManager {
    public static function getLinkId(): string { return 'community_63_how_to_start_a_startup'; }
    public static function getCourseId(): int { return 63; }
    public static function getCourseUrl(): string { return 'https://badabusinesscommunity.akamai.net.in/new-courses/63'; }
    public static function status(): array {
        return ['success' => true, 'link_id' => self::getLinkId(), 'course_id' => self::getCourseId(), 'course_url' => self::getCourseUrl(), 'catalogue' => 'BADA_BUSINESS_LINK_REGISTRY', 'mode' => 'READ_ONLY'];
    }
}
