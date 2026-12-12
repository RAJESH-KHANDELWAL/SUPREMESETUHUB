<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link app_download_page. */
final class BadaBusinessCoreLinkAppDownloadPageManager {
    public static function getLinkId(): string { return 'app_download_page'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
