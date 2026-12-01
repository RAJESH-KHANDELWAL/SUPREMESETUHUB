<?php
declare(strict_types=1);
/** Dedicated CORE metadata manager for Bada Business community course 162. */
final class BadaBusinessCoreCourseCommunity162TheStartupLaunchpadFromIdeaToImpactManager {
    public static function getLinkId(): string { return 'community_162_the_startup_launchpad_from_idea_to_impact'; }
    public static function getCourseId(): int { return 162; }
    public static function getCourseUrl(): string { return 'https://badabusinesscommunity.akamai.net.in/new-courses/162'; }
    public static function status(): array {
        return ['success' => true, 'link_id' => self::getLinkId(), 'course_id' => self::getCourseId(), 'course_url' => self::getCourseUrl(), 'catalogue' => 'BADA_BUSINESS_LINK_REGISTRY', 'mode' => 'READ_ONLY'];
    }
}
