<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link bb_community_app_download. */
final class BadaBusinessCoreLinkBbCommunityAppDownloadManager {
    public static function getLinkId(): string { return 'bb_community_app_download'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
