<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link lfp_digital_ref. */
final class BadaBusinessCoreLinkLfpDigitalRefManager {
    public static function getLinkId(): string { return 'lfp_digital_ref'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
