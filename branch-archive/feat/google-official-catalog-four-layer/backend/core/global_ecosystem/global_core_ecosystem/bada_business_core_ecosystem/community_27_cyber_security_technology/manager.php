<?php
declare(strict_types=1);
/** Dedicated CORE metadata manager for Bada Business community course 27. */
final class BadaBusinessCoreCourseCommunity27CyberSecurityTechnologyManager {
    public static function getLinkId(): string { return 'community_27_cyber_security_technology'; }
    public static function getCourseId(): int { return 27; }
    public static function getCourseUrl(): string { return 'https://badabusinesscommunity.akamai.net.in/new-courses/27'; }
    public static function status(): array {
        return ['success' => true, 'link_id' => self::getLinkId(), 'course_id' => self::getCourseId(), 'course_url' => self::getCourseUrl(), 'catalogue' => 'BADA_BUSINESS_LINK_REGISTRY', 'mode' => 'READ_ONLY'];
    }
}
