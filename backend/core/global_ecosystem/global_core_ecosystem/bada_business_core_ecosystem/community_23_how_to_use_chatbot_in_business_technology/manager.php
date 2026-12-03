<?php
declare(strict_types=1);
/** Dedicated CORE metadata manager for Bada Business community course 23. */
final class BadaBusinessCoreCourseCommunity23HowToUseChatbotInBusinessTechnologyManager {
    public static function getLinkId(): string { return 'community_23_how_to_use_chatbot_in_business_technology'; }
    public static function getCourseId(): int { return 23; }
    public static function getCourseUrl(): string { return 'https://badabusinesscommunity.akamai.net.in/new-courses/23'; }
    public static function status(): array {
        return ['success' => true, 'link_id' => self::getLinkId(), 'course_id' => self::getCourseId(), 'course_url' => self::getCourseUrl(), 'catalogue' => 'BADA_BUSINESS_LINK_REGISTRY', 'mode' => 'READ_ONLY'];
    }
}
