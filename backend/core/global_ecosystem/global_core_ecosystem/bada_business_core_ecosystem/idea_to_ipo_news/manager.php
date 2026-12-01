<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link idea_to_ipo_news. */
final class BadaBusinessCoreLinkIdeaToIpoNewsManager {
    public static function getLinkId(): string { return 'idea_to_ipo_news'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
