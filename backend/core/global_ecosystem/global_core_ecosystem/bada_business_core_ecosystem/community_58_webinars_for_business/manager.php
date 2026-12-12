<?php
declare(strict_types=1);
/** Dedicated CORE metadata manager for Bada Business community course 58. */
final class BadaBusinessCoreCourseCommunity58WebinarsForBusinessManager {
    public static function getLinkId(): string { return 'community_58_webinars_for_business'; }
    public static function getCourseId(): int { return 58; }
    public static function getCourseUrl(): string { return 'https://badabusinesscommunity.akamai.net.in/new-courses/58'; }
    public static function status(): array {
        return ['success' => true, 'link_id' => self::getLinkId(), 'course_id' => self::getCourseId(), 'course_url' => self::getCourseUrl(), 'catalogue' => 'BADA_BUSINESS_LINK_REGISTRY', 'mode' => 'READ_ONLY'];
    }
}
