<?php
declare(strict_types=1);
/** Dedicated CORE metadata manager for Bada Business community course 14. */
final class BadaBusinessCoreCourseCommunity14CourseNamePendingVerificationManager {
    public static function getLinkId(): string { return 'community_14_course_name_pending_verification'; }
    public static function getCourseId(): int { return 14; }
    public static function getCourseUrl(): string { return 'https://badabusinesscommunity.akamai.net.in/new-courses/14'; }
    public static function status(): array {
        return ['success' => true, 'link_id' => self::getLinkId(), 'course_id' => self::getCourseId(), 'course_url' => self::getCourseUrl(), 'catalogue' => 'BADA_BUSINESS_LINK_REGISTRY', 'mode' => 'READ_ONLY'];
    }
}
