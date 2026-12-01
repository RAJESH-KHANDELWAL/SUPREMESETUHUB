<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link community_135_lfp_digital. */
final class BadaBusinessCoreLinkCommunity135LfpDigitalManager {
    public static function getLinkId(): string { return 'community_135_lfp_digital'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
